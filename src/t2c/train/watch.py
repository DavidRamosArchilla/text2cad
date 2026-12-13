"""Score a training run's model exports on the benchmarks while it trains (sidecar evaluation).

    t2c train watch <config> [key=value ...]     # the training config

Started by scripts/train_multinode.sh on a node of its own. It waits for the exports that
the trainer writes every ``eval_during_training.every_steps`` steps (train/export.py),
evaluates each one with ``t2c eval`` -- vLLM on this node's GPUs, the full benchmarks, the
same protocol as any reported result -- and then

* logs one headline metric per benchmark (t2cb ``ir``, cqe ``pass_rate``, ``iou_all``
  elsewhere) to TensorBoard under ``<run>/runs/bench`` as ``bench/<benchmark>_<metric>``
  against the training step, next to the trainer's own loss curves in ``<run>/runs``;
* appends the same numbers to ``<run>/bench_log.jsonl``;
* deletes the export (``keep_exports: true`` keeps them). The evaluation itself is stored
  like every other in ``results/runs/`` (model ``<run>@<step>``), so ``t2c report`` shows
  the progress curve too.

It stops once ``<run>/final`` has been scored, or when ``<run>/WATCH_STOP`` appears (the
launcher writes it if training fails). Already scored steps are skipped, so a resumed job
simply continues the curve.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

from . import common
from .export import EXPORTS, READY

STOP = "WATCH_STOP"


def _step(d: Path) -> int:
    m = re.search(r"checkpoint-(\d+)$", d.name)
    if m:
        return int(m.group(1))
    return int(json.loads((d / "trainer_state.json").read_text())["global_step"])


def _scored(log_path: Path) -> set[str]:
    if not log_path.exists():
        return set()
    return {json.loads(line)["export"] for line in log_path.read_text().splitlines() if line.strip()}


def _pending(run: Path, scored: set[str]) -> list[Path]:
    ready = [d for d in (run / EXPORTS).glob("checkpoint-*") if (d / READY).exists()]
    ready.sort(key=_step)
    if (run / "final" / READY).exists():
        ready.append(run / "final")
    return [d for d in ready if str(d.relative_to(run)) not in scored]


def _headlines(train_run: str, step: int, since: str) -> dict[str, float]:
    from ..results import store
    from .callbacks import headline

    out = {}
    for s in store.list_runs():  # oldest first: a re-evaluation overwrites
        m = s.get("model") or {}
        if m.get("train_run") == train_run and m.get("step") == step and s["created"] >= since:
            h = headline(s["benchmark"], s["metrics"]["overall"])
            if h is not None:
                out[h[0]] = h[1]
    return out


def score(run: Path, export: Path, cfg: dict, writer) -> dict:
    ec = cfg.get("eval_during_training") or {}
    benches = [str(b) for b in (ec.get("benchmarks") or ["all"])]
    step = _step(export)
    since = time.strftime("%Y-%m-%dT%H:%M:%S")
    t0 = time.time()
    cmd = ["t2c", "eval", "--model", str(export), "--bench", *benches, "--tag", "during-training"]
    print(f"[watch] step {step}: {' '.join(cmd)}", flush=True)
    rc = subprocess.run(cmd, check=False).returncode
    metrics = _headlines(cfg["run_name"], step, since)
    record = {"step": step, "export": str(export.relative_to(run)), "rc": rc, "eval_s": round(time.time() - t0), **metrics}
    with (run / "bench_log.jsonl").open("a") as fh:
        fh.write(json.dumps(record) + "\n")
    for tag, value in metrics.items():
        writer.add_scalar(f"bench/{tag}", value, step)
    writer.flush()
    shown = "  ".join(f"{k}={v:.3f}" for k, v in metrics.items())
    print(f"[watch] step {step}: {shown or 'no metrics (see the t2c eval output above)'}  ({record['eval_s']}s)", flush=True)
    if export.parent.name == EXPORTS and not ec.get("keep_exports"):
        shutil.rmtree(export, ignore_errors=True)
    return record


def main(config_path: str, overrides: list[str] | None = None, poll_s: int = 60) -> int:
    from torch.utils.tensorboard import SummaryWriter

    cfg = common.load_config(config_path, overrides)
    run = common.run_dir(cfg)
    writer = SummaryWriter(log_dir=str(run / "runs" / "bench"))
    print(f"[watch] run {run}; waiting for exports in {run / EXPORTS} (host {os.uname().nodename})", flush=True)
    while True:
        todo = _pending(run, _scored(run / "bench_log.jsonl"))
        if todo:
            score(run, todo[0], cfg, writer)  # oldest first; re-scan afterwards
            continue
        if str(Path("final")) in _scored(run / "bench_log.jsonl"):
            print("[watch] final model scored; done", flush=True)
            return 0
        if (run / STOP).exists():
            print(f"[watch] {run / STOP} found; stopping", flush=True)
            return 0
        time.sleep(poll_s)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2:]))
