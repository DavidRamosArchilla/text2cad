"""Qwen4 (``model_type: qwen4_moe``) during training: its n-gram table and its checkpoint layout.

Qwen4-35B-A3B has, next to its 35B transformer weights, a 20.5B-parameter **n-gram embedding**:
a lookup table of hashed token bigrams and trigrams, read at one layer. transformers holds it
as one ``nn.Embedding`` of 41 GB in bf16 (82 GB in fp32). Sharded training (FSDP) gathers every
parameter whole onto each GPU for the forward pass, which a 64 GB GPU cannot do, and saving the
model or syncing it to vLLM would gather it again. So, for training:

* the table is **frozen and kept out of the model's parameters** (``detach_ngram_tables``): it
  is replaced by a read-only, memory-mapped view of the checkpoint's own shards. Lookups run
  on the CPU (a 2,048-token sequence reads 32k rows of 256 bytes); the operating system's page
  cache keeps one copy per node for all its training processes. Everything else (35B,
  including every expert) trains as usual. FSDP, the optimizer and state dicts never see it.
* a trained model is saved **in the layout of the checkpoint it started from**
  (``write_checkpoint``). vLLM knows Qwen4 only as ``Qwen4MoeForConditionalGeneration``, whose
  tensors are named ``model.language_model.*``; transformers' text-only model calls them
  ``model.*``, and its own ``save_pretrained`` would also split the fused expert tensors per
  expert. The parts that are not trained (vision encoder, MTP head, n-gram shards) are
  hard-linked from the starting checkpoint, not copied.
"""

from __future__ import annotations

import json
import os
import shutil
import struct
import threading
import warnings
from collections import defaultdict
from contextlib import contextmanager
from functools import lru_cache
from pathlib import Path

import torch  # this module is only imported by training code, which has torch

INDEX = "model.safetensors.index.json"
_DTYPES = {"BF16": ("uint16", "bfloat16"), "F16": ("float16", "float16"), "F32": ("float32", "float32")}
# Files of the starting checkpoint that a saved model does not take over: weights (written or
# linked separately) and everything the trainer writes itself.
_NOT_COPIED = {INDEX, "t2c_meta.json", "trainer_state.json", "READY", "config.yaml", "README.md"}


def is_qwen4(config) -> bool:
    return str(getattr(config, "model_type", "") or "").startswith("qwen4_moe")


def _checkpoint_dir(checkpoint) -> Path:
    from ..infer.backends import local_model_dir

    d = local_model_dir(str(checkpoint))
    if d is None:
        raise FileNotFoundError(f"{checkpoint}: not a directory and not in the local Hugging Face cache")
    return d


@lru_cache(maxsize=256)
def _header(path: str) -> tuple[dict, int]:
    """A safetensors file's header (tensor name -> dtype, shape, byte range) and where its data starts."""
    with open(path, "rb") as fh:
        n = struct.unpack("<Q", fh.read(8))[0]
        return json.loads(fh.read(n)), 8 + n


def _index(ckpt: Path) -> dict[str, str]:
    """Tensor name -> file name, for a sharded or a single-file checkpoint."""
    if (ckpt / INDEX).exists():
        return json.loads((ckpt / INDEX).read_text())["weight_map"]
    single = ckpt / "model.safetensors"
    return {k: single.name for k in _header(str(single))[0] if k != "__metadata__"}


def _mmap(path: Path, key: str):
    """A tensor of a safetensors file, memory-mapped: nothing is read until a row is used."""
    import numpy as np

    header, start = _header(str(path))
    info = header[key]
    begin, _ = info["data_offsets"]
    np_dtype, torch_dtype = _DTYPES[info["dtype"]]
    arr = np.memmap(path, dtype=np_dtype, mode="r", offset=start + begin, shape=tuple(info["shape"]))
    with warnings.catch_warnings():  # read-only memory: torch warns, and we never write to it
        warnings.simplefilter("ignore")
        t = torch.from_numpy(arr)
    return t.view(getattr(torch, torch_dtype))


class FrozenNgramTable(torch.nn.Module):
    """Stands in for the n-gram ``nn.Embedding``: the same lookup, from memory-mapped shards.

    Holds no parameter and no buffer. ``weight`` is an empty CPU tensor: the model reads its
    device to decide where to run the lookup (the CPU), then moves the result to the GPU.
    """

    def __init__(self, shards: list, keys: list[str]):
        super().__init__()
        sizes = torch.tensor([s.shape[0] for s in shards])
        self._shards = shards
        self._ends = torch.cumsum(sizes, 0)
        self._starts = self._ends - sizes
        self.keys = keys
        self.num_embeddings = int(sizes.sum())
        self.embedding_dim = int(shards[0].shape[1])
        self.weight = torch.empty(0, dtype=shards[0].dtype)

    def forward(self, ids):
        flat = ids.reshape(-1).to("cpu", torch.long)
        shard = torch.searchsorted(self._ends, flat, right=True)
        out = torch.empty(flat.numel(), self.embedding_dim, dtype=self.weight.dtype)
        for s in torch.unique(shard).tolist():
            rows = shard == s
            out[rows] = self._shards[s].index_select(0, flat[rows] - self._starts[s])
        return out.view(*ids.shape, self.embedding_dim)

    def extra_repr(self) -> str:
        return f"{self.num_embeddings}, {self.embedding_dim}, frozen, {len(self._shards)} memory-mapped shards"


def _shard_keys(index: dict[str, str], module_name: str) -> list[str]:
    """The checkpoint's shards of one n-gram table, in order (text-only or vision-language names)."""
    for prefix in (f"{module_name}.ngram_embedding", f"{module_name}.ngram_embedding".replace("model.", "model.language_model.", 1)):
        keys = [k for k in index if k.startswith(prefix + ".shard_") and k.endswith(".weight")]
        if keys:
            return sorted(keys, key=lambda k: int(k[len(prefix) + len(".shard_") :].split(".")[0]))
    return []


def _warm(files: list[Path]) -> None:
    """Read the files once, in the background: the first lookups then hit memory, not the filesystem."""

    def run():
        buf = bytearray(64 << 20)
        for f in files:
            try:
                with open(f, "rb", buffering=0) as fh:
                    while fh.readinto(buf):
                        pass
            except OSError:
                pass

    threading.Thread(target=run, name="ngram-page-cache", daemon=True).start()


def detach_ngram_tables(model, checkpoint) -> int:
    """Replace every n-gram embedding of ``model`` by a frozen, memory-mapped view of ``checkpoint``'s shards."""
    ckpt = _checkpoint_dir(checkpoint)
    index = _index(ckpt)
    files: set[Path] = set()
    n = 0
    for name, module in list(model.named_modules()):
        emb = getattr(module, "ngram_embedding", None)
        if not isinstance(emb, torch.nn.Embedding):
            continue
        keys = _shard_keys(index, name)
        if not keys:
            raise KeyError(f"no shards of {name}.ngram_embedding in {ckpt}")
        shards = [_mmap(ckpt / index[k], k) for k in keys]
        rows = sum(s.shape[0] for s in shards)
        if rows != emb.num_embeddings or shards[0].shape[1] != emb.embedding_dim:
            raise ValueError(f"{name}: shards give {rows} x {shards[0].shape[1]}, the model expects {emb.num_embeddings} x {emb.embedding_dim}")
        module.ngram_embedding = FrozenNgramTable(shards, keys)  # the old Embedding and its memory go away
        files.update(ckpt / index[k] for k in keys)
        n += 1
    if n and int(os.environ.get("LOCAL_RANK", "0")) == 0:
        _warm(sorted(files))
    return n


def checkpoint_name(name: str) -> str:
    """transformers' text-only name of a tensor -> its name in the vision-language checkpoint."""
    return "model.language_model." + name[len("model.") :] if name.startswith("model.") else name


def _link(src: Path, dst: Path) -> None:
    src = src.resolve()  # Hugging Face cache files are symlinks into its blob store
    try:
        os.link(src, dst)
    except OSError:  # another filesystem: fall back to a symlink
        dst.symlink_to(src)


def write_checkpoint(state: dict, out: Path, start, max_shard_bytes: int = 5 * 2**30) -> dict:
    """Save a trained Qwen4 language model (``state``: transformers' names) in ``start``'s layout.

    Writes the trained tensors, takes the untrained ones over from ``start`` (whole files are
    hard-linked; tensors that share a file with trained ones are copied), and copies ``start``'s
    config and processor files. The tokenizer is the caller's job.
    """
    from safetensors import safe_open
    from safetensors.torch import save_file

    src = _checkpoint_dir(start)
    index = _index(src)
    trained = {checkpoint_name(k): v.contiguous() for k, v in state.items()}
    unknown = sorted(set(trained) - set(index))
    if unknown:
        raise KeyError(f"{len(unknown)} trained tensors have no place in {src}'s layout, e.g. {unknown[:3]}")

    weight_map: dict[str, str] = {}
    total = 0
    # 1. trained tensors, in files of ~5 GB
    groups, size = [[]], 0
    for k, v in trained.items():
        nbytes = v.numel() * v.element_size()
        if groups[-1] and size + nbytes > max_shard_bytes:
            groups.append([])
            size = 0
        groups[-1].append(k)
        size += nbytes
        total += nbytes
    for i, keys in enumerate(groups, 1):
        fname = f"model-trained-{i:05d}-of-{len(groups):05d}.safetensors"
        save_file({k: trained[k] for k in keys}, str(out / fname), metadata={"format": "pt"})
        weight_map.update(dict.fromkeys(keys, fname))
    # 2. untrained tensors (vision encoder, MTP head, n-gram shards), from the starting checkpoint
    by_file: dict[str, list[str]] = defaultdict(list)
    for k, f in index.items():
        by_file[f].append(k)
    copied = 0
    for fname, keys in sorted(by_file.items()):
        rest = [k for k in keys if k not in trained]
        if not rest:
            continue
        header, _ = _header(str(src / fname))
        total += sum(header[k]["data_offsets"][1] - header[k]["data_offsets"][0] for k in rest)
        if len(rest) == len(keys):  # nothing in this file was trained: link it
            _link(src / fname, out / fname)
            weight_map.update(dict.fromkeys(rest, fname))
        else:
            copied += 1
            new = f"model-untrained-{copied:05d}.safetensors"
            with safe_open(str(src / fname), "pt") as fh:
                save_file({k: fh.get_tensor(k) for k in rest}, str(out / new), metadata={"format": "pt"})
            weight_map.update(dict.fromkeys(rest, new))
    missing = sorted(set(index) - set(weight_map))
    if missing:
        raise KeyError(f"{len(missing)} tensors of {src} were not written, e.g. {missing[:3]}")
    (out / INDEX).write_text(json.dumps({"metadata": {"total_size": total}, "weight_map": dict(sorted(weight_map.items()))}, indent=2))
    # 3. config and processor files (not the weights, not the remote-code tokenizer's vocabulary)
    for f in src.iterdir():
        if f.is_file() and f.name not in _NOT_COPIED and not f.name.endswith(".safetensors") and f.stat().st_size < 64 << 20:
            shutil.copy(f, out / f.name)
    cfg_file = out / "config.json"
    c = json.loads(cfg_file.read_text())
    c["dtype"] = "bfloat16"
    c.pop("torch_dtype", None)
    cfg_file.write_text(json.dumps(c, indent=2))
    return {"trained_files": len(groups), "copied_files": copied, "linked_files": len({f for f in weight_map.values()}) - len(groups) - copied}


# --- GRPO: TRL's vLLM engine inside the training processes ("colocate") ------------------------

# vLLM parameters a level-2 sleep keeps (it discards every other weight) and that an update need
# not resend: the n-gram table, which the trainer never changes and does not even hold.
VLLM_KEEP_ACROSS_SLEEP = ["*ngram*"]


@contextmanager
def trl_vllm_engine(**engine_kwargs):
    """TRL builds its colocated vLLM engine itself, with fixed arguments: add ``engine_kwargs``
    to that one construction (Qwen4: text only, the standard tokenizer, keep the n-gram table)."""
    import trl.generation.vllm_generation as vg

    original = vg.LLM

    def llm(*args, **kwargs):
        return original(*args, **{**kwargs, **engine_kwargs})

    vg.LLM = llm
    try:
        yield
    finally:
        vg.LLM = original


def patch_trl_weight_sync(gen) -> None:
    """Make TRL's colocate weight sync a proper vLLM (>= 0.35) weight update for Qwen4.

    TRL writes each trained tensor straight into the engine (``model.load_weights``). vLLM's
    update protocol brackets that with ``start_reload`` / ``finish_reload``: the first lays the
    engine's tensors back out as in the checkpoint, the second re-runs its post-load
    processing (kernel-specific layouts) and checks that every tensor loaded at start-up was
    sent again. So: same names as the checkpoint, the persistent buffers too, inside the bracket.
    """
    from vllm.model_executor.model_loader.reload import finish_reload, start_reload

    original_fix = gen._fix_param_name_to_vllm

    def fix(name, extra_prefixes=None):
        return checkpoint_name(original_fix(name, extra_prefixes))

    def buffers():
        device = gen.accelerator.device
        for module_name, module in gen.model.named_modules():
            for name, buf in module._buffers.items():
                if buf is not None and name not in module._non_persistent_buffers_set:
                    yield fix(f"{module_name}.{name}" if module_name else name), buf.to(device)

    def sync_weights():
        if gen.enable_sleep_mode:
            torch.cuda.empty_cache()
            gen.llm.wake_up(tags=["weights"])
            gen._llm_weights_sleeping = False
        runner = gen.llm.llm_engine.model_executor.driver_worker.model_runner
        engine_model = runner.model
        start_reload(engine_model)
        for name, tensor in gen._iter_named_params():
            engine_model.load_weights([(name, tensor)])
        for name, tensor in buffers():
            engine_model.load_weights([(name, tensor)])
        finish_reload(engine_model, runner.model_config, runner.device)
        gen.llm.reset_prefix_cache()

    if gen.mode != "colocate":
        raise NotImplementedError("Qwen4 GRPO is set up for vllm_mode: colocate")
    gen._fix_param_name_to_vllm = fix
    gen.sync_weights = sync_weights
