"""Shared plumbing for the trainers: config loading, run directories, lineage metadata."""

from __future__ import annotations

import json
import time
from pathlib import Path

import yaml

from .. import paths, prompts
from ..infer.backends import META_FILE, find_meta
from ..results.store import git_state


def load_config(path: str, overrides: list[str] | None = None) -> dict:
    cfg = yaml.safe_load(Path(path).read_text())
    for item in overrides or []:
        key, _, raw = item.partition("=")
        node = cfg
        parts = key.split(".")
        for p in parts[:-1]:
            node = node.setdefault(p, {})
        node[parts[-1]] = _parse_value(raw)
    cfg["_config_path"] = str(path)
    return cfg


def _parse_value(raw: str):
    """YAML, except that numbers YAML 1.1 reads as strings (``2e-6``, without a dot) become floats."""
    value = yaml.safe_load(raw)
    if isinstance(value, str):
        try:
            return float(value)
        except ValueError:
            pass
    return value


def run_dir(cfg: dict) -> Path:
    return paths.ensure(paths.output_dir() / "train" / cfg["run_name"])


def resolve_init(cfg: dict) -> tuple[str, str, dict | None]:
    """Where training starts from.

    Returns (path_or_id to load, base model id for lineage, meta of the parent run or None).
    ``init_from`` may be a HF model id or a checkpoint directory of an earlier t2c run.
    """
    init = cfg.get("init_from") or cfg["base_model"]
    p = Path(init)
    if not p.is_absolute() and not p.exists() and (paths.output_dir() / init).exists():
        p = paths.output_dir() / init
    if p.is_dir():
        meta = find_meta(p)
        base = (meta or {}).get("base_model") or cfg.get("base_model") or str(p)
        return str(p.resolve()), base, meta
    return init, init, None


def write_meta(out: Path, cfg: dict, stage: str, base_model: str, parent: str | None, chat_template_kwargs: dict, extra: dict | None = None) -> dict:
    """``t2c_meta.json`` makes a checkpoint self-describing: `t2c eval --model <checkpoint>`
    reads it to render prompts exactly as in training and to record lineage with the results."""
    meta = {
        "train_run": cfg["run_name"],
        "stage": stage,
        "base_model": base_model,
        "parent": parent,
        "chat_template_kwargs": chat_template_kwargs,
        "system_prompt": prompts.NATIVE_SYSTEM,
        "created": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "git": git_state(),
        "config": {k: v for k, v in cfg.items() if not k.startswith("_")},
        **(extra or {}),
    }
    (out / META_FILE).write_text(json.dumps(meta, indent=1, default=str))
    (out / "config.yaml").write_text(yaml.safe_dump({k: v for k, v in cfg.items() if not k.startswith("_")}, sort_keys=False))
    return meta


def is_main_process() -> bool:
    """True on rank 0 (or when not running distributed)."""
    import os

    return int(os.environ.get("RANK", os.environ.get("LOCAL_RANK", "0"))) == 0


def bench_eval_enabled(cfg: dict) -> bool:
    """Is in-training benchmark scoring (train/callbacks.py) switched on in this config?"""
    return int((cfg.get("eval_during_training") or {}).get("every_steps") or 0) > 0


def is_sharded(cfg: dict, section: str = "train") -> bool:
    """Does this run shard the model with FSDP (``fsdp`` in the trainer arguments)?"""
    return bool((cfg.get(section) or {}).get("fsdp"))


def prepare_fsdp_loading(cfg: dict, section: str = "train") -> None:
    """Under FSDP, make ``from_pretrained`` read the weights on rank 0 only.

    Every other rank builds the model on the meta device and receives its shard from rank 0
    when the trainer wraps the model (``cpu_ram_efficient_loading``). Without this, each of
    the 4 processes of a node would hold a full fp32 copy in CPU memory (4 x 108 GB for a
    27B model). transformers checks these variables plus an initialised process group.
    """
    import os

    if not is_sharded(cfg, section):
        return
    fsdp_config = (cfg.get(section) or {}).get("fsdp_config") or {}
    if str(fsdp_config.get("cpu_ram_efficient_loading", "false")).lower() != "true":
        return
    os.environ["ACCELERATE_USE_FSDP"] = "true"
    os.environ["FSDP_CPU_RAM_EFFICIENT_LOADING"] = "true"
    from accelerate import PartialState

    PartialState()  # initialises the process group from the torchrun environment


def resume_arg(cfg: dict, out: Path):
    """``resume_from_checkpoint`` for ``trainer.train``: ``auto`` resumes from the newest
    checkpoint of this run if there is one (a job that hit its time limit is just resubmitted)."""
    r = cfg.get("resume_from_checkpoint")
    if r == "auto":
        return True if any(out.glob("checkpoint-*")) else None
    return r


def trainer_args(cfg: dict, section: str = "train") -> dict:
    """The config's trainer arguments, with ``global_batch_size`` turned into
    ``gradient_accumulation_steps`` for the number of processes of this run.

    A recipe then means the same thing on 16 GPUs or 64: ``global_batch_size`` sequences (GRPO:
    completions) per optimiser step, ``per_device_train_batch_size`` at a time per GPU.
    """
    import os

    args = dict(cfg.get(section) or {})
    total = args.pop("global_batch_size", None)
    if total is None:
        return args
    world = int(os.environ.get("WORLD_SIZE", "1"))
    per_device = int(args.get("per_device_train_batch_size", 8))
    if int(total) % (world * per_device):
        raise ValueError(f"{section}.global_batch_size={total} is not a multiple of {world} processes x {per_device} per device")
    args["gradient_accumulation_steps"] = int(total) // (world * per_device)
    return args


def load_model(init: str, cfg: dict, section: str = "train"):
    """The model to train, in ``weights_dtype``.

    Sharded runs with ``cpu_ram_efficient_loading``: only global rank 0 reads the weights;
    every other rank builds the same model with *uninitialised* CPU parameters
    (``torch.empty``: the memory is reserved but never written, so the OS never commits it)
    and receives its shard from rank 0 when accelerate wraps the model. Two traps, both hit
    on MareNostrum 5 with Qwen3.8-27B:

    * transformers' own version fills those ranks with zeros, i.e. a real fp32 copy each:
      4 x 108 GB per node, more RAM than a node has;
    * parameters on the meta device take no memory either, but they all have address 0, and
      accelerate (FSDP2) re-points the optimizer at the sharded parameters by address: every
      optimizer entry then ends up on the same tensor and training silently goes wrong.
    """
    import os

    import torch
    from transformers import AutoConfig, AutoModelForCausalLM

    dtype = getattr(torch, cfg.get("weights_dtype", "float32"))
    fsdp_config = (cfg.get(section) or {}).get("fsdp_config") or {}
    rank0_only = is_sharded(cfg, section) and str(fsdp_config.get("cpu_ram_efficient_loading", "false")).lower() == "true"
    if rank0_only and int(os.environ.get("RANK", "0")) != 0:
        from accelerate import init_empty_weights

        with init_empty_weights(include_buffers=False):  # no random init of 27B parameters
            model = AutoModelForCausalLM.from_config(AutoConfig.from_pretrained(init), dtype=dtype)
        buffers = {name: buf.detach().clone() for name, buf in model.named_buffers()}  # e.g. rotary tables
        model.to_empty(device="cpu")  # distinct addresses, untouched memory
        with torch.no_grad():
            for name, buf in buffers.items():
                model.get_buffer(name).copy_(buf)
        # GRPO's vLLM engines load the start model from this path (TRL reads `model.name_or_path`, which
        # transformers >= 5.2x copies from the config when the model is built, not later)
        model.config._name_or_path = str(init)
        model.name_or_path = str(init)
    else:
        model = AutoModelForCausalLM.from_pretrained(init, dtype=dtype)
    from . import qwen4

    if qwen4.is_qwen4(model.config):  # its 20.5B n-gram table stays frozen, outside FSDP (see qwen4.py)
        n = qwen4.detach_ngram_tables(model, init)
        if int(os.environ.get("RANK", "0")) == 0:
            print(f"[train] Qwen4: {n} n-gram table(s) frozen and memory-mapped from {init}", flush=True)
    return model
