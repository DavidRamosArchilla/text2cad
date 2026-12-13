"""Model exports for evaluation on another node ("sidecar" benchmark scoring).

A model sharded over many GPUs (FSDP) cannot answer benchmark prompts from inside the
training loop: generation would need every rank, and plain ``generate`` on a 27B model is
far slower than vLLM. Instead, every ``every_steps`` steps all ranks gather the weights,
rank 0 writes them as an ordinary bf16 Hugging Face model to

    <run>/eval_exports/checkpoint-<step>/      (+ t2c_meta.json, tokenizer, READY)

and goes on training. ``t2c train watch`` (train/watch.py), running on a node of its own,
evaluates each export with vLLM on the full benchmarks, logs one headline metric per
benchmark next to the loss, and deletes the export. The final model is written the same way
to ``<run>/final``.

Config (``eval_during_training`` with ``mode: sidecar``; launch with
scripts/train_multinode.sh, which starts the watcher):

    eval_during_training:
      mode: sidecar
      every_steps: 200
      at_start: true          # export the untouched model too (the curve's step 0)
      benchmarks: [all]
"""

from __future__ import annotations

import json
import shutil
import time
from pathlib import Path

from transformers import TrainerCallback

from . import common

READY = "READY"  # written last: the watcher only touches complete exports
EXPORTS = "eval_exports"


def export_dir(run: Path, step: int) -> Path:
    return run / EXPORTS / f"checkpoint-{step}"


def gpu_memory(tag: str) -> None:
    """One line per node (local rank 0): GPU memory in use, for tuning batch sizes on 64 GB GPUs."""
    import os

    import torch

    if torch.cuda.is_available() and os.environ.get("LOCAL_RANK", "0") == "0":
        gb = 1 << 30
        print(f"[mem] {tag}: rank {os.environ.get('RANK', '0')} allocated {torch.cuda.memory_allocated() / gb:.1f} GB, "
              f"peak {torch.cuda.max_memory_allocated() / gb:.1f} GB, reserved {torch.cuda.memory_reserved() / gb:.1f} GB", flush=True)  # fmt: skip


def save_full_model(trainer, out: Path, cfg: dict, stage: str, base_model: str, parent: str | None, chat_kwargs: dict, step: int) -> None:
    """Gather the (possibly sharded) model and write it as bf16 safetensors. Every rank must call this."""
    import gc

    import torch

    gpu_memory(f"before export at step {step}")
    acc = trainer.accelerator
    state = acc.get_state_dict(trainer.model)  # FSDP: full state dict on rank 0's CPU, empty elsewhere
    if acc.is_main_process:
        t0 = time.time()
        tmp = out.with_name(out.name + ".tmp")
        shutil.rmtree(tmp, ignore_errors=True)
        tmp.mkdir(parents=True)
        for k, v in state.items():
            if torch.is_floating_point(v):
                state[k] = v.to(torch.bfloat16)
        model = acc.unwrap_model(trainer.model)
        from . import qwen4

        if qwen4.is_qwen4(model.config):  # the starting checkpoint's layout, untrained parts linked from it
            qwen4.write_checkpoint(state, tmp, model.config._name_or_path)
        else:
            model.save_pretrained(tmp, state_dict=state, safe_serialization=True, max_shard_size="5GB")
            cfg_file = tmp / "config.json"  # the weights are bf16 now; say so (vLLM reads it as the default dtype)
            c = json.loads(cfg_file.read_text())
            c["dtype"] = "bfloat16"
            c.pop("torch_dtype", None)
            cfg_file.write_text(json.dumps(c, indent=2))
        trainer.processing_class.save_pretrained(tmp)
        common.write_meta(tmp, cfg, stage, base_model, parent=parent, chat_template_kwargs=chat_kwargs)
        (tmp / "trainer_state.json").write_text(json.dumps({"global_step": step}))
        (tmp / READY).write_text(time.strftime("%Y-%m-%dT%H:%M:%S"))
        shutil.rmtree(out, ignore_errors=True)
        tmp.rename(out)
        print(f"\n[export] step {step}: {out} ({time.time() - t0:.0f}s)", flush=True)
    del state
    gc.collect()
    torch.cuda.empty_cache()
    acc.wait_for_everyone()
    gpu_memory(f"after export at step {step}")


class ExportForEvalCallback(TrainerCallback):
    def __init__(self, cfg: dict, run: Path, stage: str, base_model: str, parent: str | None, chat_kwargs: dict):
        ec = cfg.get("eval_during_training") or {}
        self.cfg, self.run, self.stage, self.base_model, self.parent, self.chat_kwargs = cfg, run, stage, base_model, parent, chat_kwargs
        self.every = int(ec.get("every_steps") or 0)
        # A resumed run starts at step 0 too before the trainer restores its counter: no step-0 export then.
        self.at_start = bool(ec.get("at_start", True)) and common.resume_arg(cfg, run) is None
        self.trainer = None
        self._last: int | None = None

    def _export(self, step: int) -> None:
        if self.trainer is None or step == self._last:
            return
        self._last = step
        if export_dir(self.run, step).joinpath(READY).exists():  # resumed run: already exported
            return
        save_full_model(self.trainer, export_dir(self.run, step), self.cfg, self.stage, self.base_model, self.parent, self.chat_kwargs, step)

    def on_train_begin(self, args, state, control, **kwargs):
        gpu_memory("model sharded, before the first step")
        if self.at_start and state.global_step == 0:
            self._export(0)

    def on_step_begin(self, args, state, control, **kwargs):
        if state.global_step < 3 or state.global_step % 100 == 0:
            gpu_memory(f"start of step {state.global_step + 1}")

    def on_step_end(self, args, state, control, **kwargs):
        if state.max_steps and state.global_step >= state.max_steps:
            return  # the last step is exported as <run>/final by finish()
        if self.every > 0 and state.global_step % self.every == 0:
            self._export(state.global_step)


def sidecar_mode(cfg: dict) -> bool:
    return common.bench_eval_enabled(cfg) and (cfg.get("eval_during_training") or {}).get("mode") == "sidecar"


def finish(trainer, out: Path, cfg: dict, stage: str, base_model: str, parent: str | None, chat_kwargs: dict) -> None:
    """Write ``<run>/final`` (bf16, loadable by vLLM) from a multi-GPU run. Every rank must call this."""
    step = trainer.state.global_step
    save_full_model(trainer, out / "final", cfg, stage, base_model, parent, chat_kwargs, step)
    if trainer.accelerator.is_main_process:
        (out / "final" / "trainer_state.json").write_text(
            json.dumps({"global_step": step, "log_history": trainer.state.log_history}, indent=1, default=str)
        )
