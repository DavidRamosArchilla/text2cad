"""Distillation data: a teacher model's verified answers to the prompts of an SFT set.

    t2c data distill --teacher configs/models/deepseek-v4.1-flash.yaml --source sft/v1 \
        --out sft/distill-ds41-v1 --shard 0/4        # one of 4 parallel jobs
    t2c data distill --out sft/distill-ds41-v1 --source sft/v1 --merge

For every prompt of ``--source`` (its ``train`` split) the teacher writes a CadQuery script
with the same system prompt the student is trained with (prompts.NATIVE_SYSTEM). The script
is executed in the sandbox and compared with the part built by the dataset's own reference
script; it is kept only if it builds a solid of the same shape (IoU >= ``--min-iou`` after
scaling both to a unit box) *and* the same size (``dim_err`` <= ``--max-dim-err``: mean
|log(size ratio)| over the three axes). Prompts the teacher misses with its greedy answer
get ``--resample`` more tries at ``--temperature``; the best passing answer is kept.

The result is an ordinary SFT dataset (``{id, text, code}``) whose targets are the teacher's
code instead of the dataset's: training on it is the "distillation" method, compared with
SFT on the original targets. Its validation split is the source's, unchanged, so the
validation losses of the two methods are comparable.

Work is saved per chunk under ``<out>/work/shard-<i>/`` (``done.jsonl``), so a job that hits
its time limit continues where it stopped when resubmitted.

The teacher solves some kinds of prompts far more often than others, so the distilled set
differs from the source in *which prompts* it has as well as in *who wrote the code*.
``--control`` writes ``<out>-control``: exactly the distilled prompts, with the source's own
scripts as targets. Training on both and comparing separates the two effects.
``--mix`` writes ``<out>-mix``: all of the source's prompts, with the teacher's code where it
passed and the source's scripts elsewhere.
"""

from __future__ import annotations

import hashlib
import json
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from .. import paths, prompts
from ..cad.codeutil import extract_code
from ..cad.sandbox import CadExecutor
from .build import read_built

FORBIDDEN = ("show_object(", "exporters.export(", "display(")  # outside the training format's contract


def _work(out: Path, shard: int) -> Path:
    return paths.ensure(out / "work" / f"shard-{shard}")


def _safe_generate(backend, convs: list[list[dict]], params: dict) -> list[str]:
    """Teacher answers; a request that still fails after the backend's retries gives ""."""

    def one(conv):
        try:
            resp = backend.client.chat.completions.create(model=backend.spec.model, messages=conv, **params)
            return resp.choices[0].message.content or ""
        except Exception as e:  # noqa: BLE001 - one lost answer must not stop a 10-hour job
            print(f"[distill] request failed: {type(e).__name__}: {str(e)[:200]}", flush=True)
            return ""

    with ThreadPoolExecutor(max_workers=backend.concurrency) as pool:
        return list(pool.map(one, convs))


def _verify(executor: CadExecutor, codes: list[str | None], gts: list[str], args) -> list[dict]:
    jobs, idx = [], []
    for i, (code, gt) in enumerate(zip(codes, gts, strict=True)):
        if code and not any(f in code for f in FORBIDDEN):
            jobs.append({"code": code, "gt": gt, "res": args.res, "n_points": args.n_points, "timeout": args.timeout})
            idx.append(i)
    results = [{"ok": False, "error_type": "no_code"} for _ in codes]
    for i, res in zip(idx, executor.run(jobs), strict=True):
        results[i] = res
    return results


def _passes(res: dict, args) -> bool:
    return bool(res.get("ok")) and (res.get("iou") or 0) >= args.min_iou and (res.get("dim_err") if res.get("dim_err") is not None else 9) <= args.max_dim_err


def run_shard(args) -> dict:
    from ..infer.backends import load_model_spec, make_backend

    rows, _ = read_built(args.source, "train")
    k, n = (int(x) for x in args.shard.split("/"))
    rows = [r for i, r in enumerate(rows) if i % n == k]
    if args.limit:
        rows = rows[: args.limit]
    out = paths.data_dir() / args.out
    work = _work(out, k)
    done_path = work / "done.jsonl"
    done = {json.loads(line)["id"] for line in done_path.open()} if done_path.exists() else set()
    todo = [r for r in rows if r["id"] not in done]
    print(f"[distill] shard {k}/{n}: {len(rows)} prompts, {len(done)} already done, {len(todo)} to go -> {work}", flush=True)

    spec = load_model_spec(args.teacher, overrides=args.set)
    backend = make_backend(spec)
    greedy = dict(backend.params)
    sampled = {**greedy, "temperature": args.temperature, "top_p": 0.95}
    gt_dir = paths.ensure(work / "gt")
    stats: Counter = Counter()
    t_start = time.time()
    with CadExecutor(workers=args.workers, timeout=args.timeout) as executor:
        for c0 in range(0, len(todo), args.chunk):
            chunk = todo[c0 : c0 + args.chunk]
            t0 = time.time()
            # 1. reference meshes from the dataset's own scripts
            gts = [str(gt_dir / f"{hashlib.sha1(r['code'].encode()).hexdigest()[:16]}.npz") for r in chunk]
            need = {g: r["code"] for g, r in zip(gts, chunk, strict=True) if not Path(g).exists()}
            ref = executor.run([{"code": c, "save_mesh": g} for g, c in need.items()])
            bad_ref = {g for g, res in zip(need, ref, strict=True) if not res.get("ok")}
            # 2. greedy answers for every prompt
            convs = [prompts.build_messages(r["text"]) for r in chunk]
            answers = [[(a, extract_code(a))] for a in _safe_generate(backend, convs, greedy)]
            results = [[res] for res in _verify(executor, [a[0][1] for a in answers], gts, args)]
            # 3. more tries, sampled, for the prompts the greedy answer missed
            miss = [i for i in range(len(chunk)) if gts[i] not in bad_ref and not _passes(results[i][0], args)]
            if miss and args.resample > 0:
                rep = [i for i in miss for _ in range(args.resample)]
                texts = _safe_generate(backend, [convs[i] for i in rep], sampled)
                codes = [extract_code(t) for t in texts]
                for i, text, code, res in zip(rep, texts, codes, _verify(executor, codes, [gts[i] for i in rep], args), strict=True):
                    answers[i].append((text, code))
                    results[i].append(res)
            # 4. keep the best passing answer per prompt
            with (work / "train.jsonl").open("a") as fh_train, done_path.open("a") as fh_done:
                for i, r in enumerate(chunk):
                    src = r["id"].split("/")[0]
                    stats[f"{src} prompts"] += 1
                    if gts[i] in bad_ref:
                        stats[f"{src} reference failed"] += 1
                        fh_done.write(json.dumps({"id": r["id"], "kept": False, "reason": "reference failed"}) + "\n")
                        continue
                    passing = [(res.get("iou") or 0, j) for j, res in enumerate(results[i]) if _passes(res, args)]
                    best = max((res.get("iou") or 0 for res in results[i] if res.get("ok")), default=None)
                    if passing:
                        iou, j = max(passing)
                        stats[f"{src} kept"] += 1
                        stats[f"{src} kept on try {j + 1}" if j else f"{src} kept greedy"] += 1
                        fh_train.write(json.dumps({"id": r["id"], "text": r["text"], "code": answers[i][j][1].strip() + "\n",
                                                   "teacher_iou": round(iou, 4), "teacher_dim_err": results[i][j].get("dim_err"),
                                                   "try": j + 1}, ensure_ascii=False) + "\n")  # fmt: skip
                    fh_done.write(json.dumps({"id": r["id"], "kept": bool(passing), "tries": len(results[i]), "best_iou": best}) + "\n")
            n_done = c0 + len(chunk)
            rate = n_done / max(time.time() - t_start, 1)
            kept = sum(v for key, v in stats.items() if key.endswith(" kept"))
            print(f"[distill] {n_done}/{len(todo)} prompts ({time.time() - t0:.0f}s for this chunk, {rate:.1f}/s), "
                  f"kept {kept} of {sum(v for key, v in stats.items() if key.endswith(' prompts'))} so far", flush=True)  # fmt: skip
    info = {"shard": args.shard, "this_job": dict(stats), "elapsed_s": round(time.time() - t_start)}
    (work / f"info-{time.strftime('%Y%m%d-%H%M%S')}.json").write_text(json.dumps(info, indent=1))
    return info


def merge(args) -> dict:
    """Concatenate the shards into ``<out>/train.jsonl`` + the source's ``val.jsonl``."""
    import shutil

    out = paths.data_dir() / args.out
    _, src_dir = read_built(args.source, "val")
    rows, stats, prompts_seen = [], Counter(), Counter()
    for shard in sorted((out / "work").glob("shard-*")):
        for line in (shard / "done.jsonl").open():
            d = json.loads(line)
            prompts_seen[d["id"].split("/")[0]] += 1
        for line in (shard / "train.jsonl").open() if (shard / "train.jsonl").exists() else []:
            r = json.loads(line)
            rows.append(r)
            stats[r["id"].split("/")[0]] += 1
    rows.sort(key=lambda r: r["id"])
    with (out / "train.jsonl").open("w") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    shutil.copy(src_dir / "val.jsonl", out / "val.jsonl")
    info = {
        "name": args.out,
        "kind": "sft",
        "distilled_from": args.source,
        "teacher": args.teacher,
        "criteria": {"min_iou": args.min_iou, "max_dim_err": args.max_dim_err, "res": args.res},
        "counts": {"train": len(rows), "val": sum(1 for _ in (out / "val.jsonl").open())},
        "kept_by_source": {s: {"kept": stats[s], "prompts": prompts_seen[s], "rate": round(stats[s] / max(prompts_seen[s], 1), 3)} for s in sorted(prompts_seen)},
    }
    (out / "info.json").write_text(json.dumps(info, indent=1))
    return info


def make_control(args) -> dict:
    """``<out>-control``: the distilled set's prompts with the source dataset's own scripts."""
    import shutil

    by_id = {r["id"]: r for r in read_built(args.source, "train")[0]}
    distilled, out = read_built(args.out, "train")
    name = args.out.rstrip("/") + "-control"
    ctrl = paths.ensure(paths.data_dir() / name)
    with (ctrl / "train.jsonl").open("w") as fh:
        for r in distilled:
            src = by_id[r["id"]]
            fh.write(json.dumps({"id": src["id"], "text": src["text"], "code": src["code"]}, ensure_ascii=False) + "\n")
    shutil.copy(out / "val.jsonl", ctrl / "val.jsonl")
    info = {
        "name": name,
        "kind": "sft",
        "control_for": args.out,
        "note": f"the prompts of {args.out}, with the targets of {args.source} instead of the teacher's",
        "counts": {"train": len(distilled), "val": sum(1 for _ in (ctrl / "val.jsonl").open())},
    }
    (ctrl / "info.json").write_text(json.dumps(info, indent=1))
    return info


def make_mix(args) -> dict:
    """``<out>-mix``: every prompt of the source, with the teacher's code where it passed and the
    source's own script everywhere else (same prompts as the source, so it compares with plain SFT)."""
    import shutil

    teacher = {r["id"]: r["code"] for r in read_built(args.out, "train")[0]}
    rows, src_dir = read_built(args.source, "train")
    name = args.out.rstrip("/") + "-mix"
    mix = paths.ensure(paths.data_dir() / name)
    total, replaced = Counter(), Counter()
    with (mix / "train.jsonl").open("w") as fh:
        for r in rows:
            src = r["id"].split("/")[0]
            total[src] += 1
            code = teacher.get(r["id"])
            replaced[src] += code is not None
            fh.write(json.dumps({"id": r["id"], "text": r["text"], "code": r["code"] if code is None else code}, ensure_ascii=False) + "\n")
    shutil.copy(src_dir / "val.jsonl", mix / "val.jsonl")
    info = {
        "name": name,
        "kind": "sft",
        "mix_of": [args.source, args.out],
        "note": f"the prompts of {args.source}; the teacher's code from {args.out} where it passed, the source's elsewhere",
        "counts": {"train": len(rows), "val": sum(1 for _ in (mix / "val.jsonl").open())},
        "teacher_code_by_source": {s: {"teacher": replaced[s], "prompts": total[s], "rate": round(replaced[s] / total[s], 3)} for s in sorted(total)},
    }
    (mix / "info.json").write_text(json.dumps(info, indent=1))
    return info
