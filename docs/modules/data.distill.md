---
tags: [module, data]
aliases: [distill.py, t2c data distill, distillation data, teacher data]
---
# data.distill
**File:** `src/t2c/data/distill.py` · **Libraries:** [[Libraries#openai|openai]] (the teacher's API)
**Concepts:** [[Supervised fine-tuning]] · [[Comparing 3D shapes]] · [[Sandboxing untrusted code]]

Training data written by a **teacher model** instead of the dataset: the third training
method, next to SFT on the dataset's scripts and GRPO. The teacher is DeepSeek-V4.1-Flash,
served by vLLM ([[Serving models with vLLM]]); its answers are kept only when they build
the right part.

```bash
# inside a job that serves the teacher (scripts/distill_multinode.sh does all of this)
t2c data distill --source sft/v1 --out sft/distill-ds41-v1 --shard 0/8
t2c data distill --source sft/v1 --out sft/distill-ds41-v1 --merge
```

## For each prompt of the source's `train` split
1. **Reference part**: run the dataset's own script once and save its mesh (cached per
   script in the shard's work directory).
2. **Greedy answer**: the teacher gets the same system prompt the student is trained with
   (`NATIVE_SYSTEM`, [[prompts]]).
3. **Verify** in the sandbox ([[cad.sandbox]]): the answer must build a solid with
   - IoU ≥ 0.9 against the reference, both scaled to a unit box (the shape), and
   - `dim_err` ≤ 0.05, the mean |log(size ratio)| over x, y, z (the size: within ~5 %).
   ([[cad.metrics]]). Scripts that export files or call `show_object()` are rejected.
4. **More tries** for prompts the greedy answer missed: `--resample 4` samples at
   temperature 0.8; the best passing one is kept.
5. Write `{id, text, code, teacher_iou, teacher_dim_err, try}` to the shard's
   `train.jsonl`, and the outcome of every prompt to `done.jsonl`.

Work is saved per chunk of 2 048 prompts, so a resubmitted job continues where it stopped.
`--merge` combines the shards into `<out>/train.jsonl`, copies the source's `val.jsonl`
unchanged (so the two methods' validation losses are comparable) and writes `info.json`
with the share of prompts kept per source.

## What this does and does not compare
Training on `sft/distill-ds41-v1` versus `sft/v1` changes **who wrote the targets**, but
also **which prompts are trained on**: only those the teacher solved (vague descriptions the
dataset's script answers with details the text does not contain are mostly lost). The
kept-per-source rates in `info.json` show how big that shift is.

`--control` writes `<out>-control`: the distilled prompts with the source's own scripts, for
a control run that separates the two effects (`sft/distill-ds41-v1-control`,
[[Training Qwen3.8-27B]]). `--mix` writes `<out>-mix`: every prompt of the source, with the teacher's
code where it passed and the source's script elsewhere (`sft/distill-ds41-v1-mix`: 146k
prompts, 39.5k with the teacher's code), to see whether the two kinds of targets combine.

First run (2026-11-28, 8 servers, ~2 h): 39,481 of 145,948 prompts kept — synthetic 90 %,
CAD-Coder 37.5 %, DeepCAD-style 0.7 % (87 % of those got a valid solid, 4 % the right shape,
0.7 % also the right size).

**Tested in:** `tests/test_distill.py` (a scripted teacher: right part, right shape at the
wrong size, no code, right only when sampled; then the control and mixed sets).
