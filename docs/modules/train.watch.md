---
tags: [module, training]
aliases: [watch.py, t2c train watch, bench_log.jsonl, runs/bench]
---
# train.watch
**File:** `src/t2c/train/watch.py` · **Libraries:** [[Libraries#torch|torch]] (`SummaryWriter`, TensorBoard), [[Libraries#vLLM|vLLM]] (through `t2c eval`)
**Concepts:** [[Experiment tracking]] · [[vLLM]]

The other half of sidecar evaluation ([[train.export]]): scores each model export of a
running training job on the benchmarks.

```bash
t2c train watch configs/sft/qwen3.8-27b.yaml [key=value …]   # the training config and overrides
```

`scripts/train_multinode.sh` starts it on the job's last node ([[Scripts and clusters]]);
you do not normally run it yourself.

## Loop
1. Look for exports with a `READY` file: `<run>/eval_exports/checkpoint-*` (oldest first),
   then `<run>/final`. Skip those already in `<run>/bench_log.jsonl`.
2. For the next one, run `t2c eval --model <export> --bench <benchmarks> --tag
   during-training` as a child process: vLLM on this node's 4 GPUs, the **full**
   benchmarks with their own protocols — the same numbers as any reported result, not a
   subset. The results are stored in `results/runs/` like every evaluation, so
   `t2c report` draws the progress curve ([[Reading the report]]).
3. Take one **headline metric per benchmark** (`t2cb` IR, `cqe` pass rate, IoU_all for the
   others; `headline()` in [[train.callbacks]]), and write it
   - to TensorBoard: `<run>/runs/bench`, tag `bench/<benchmark>_<metric>`, x = training step
     — open `tensorboard --logdir <run>/runs` to see it next to the loss;
   - to `<run>/bench_log.jsonl` (one line per export: step, metrics, exit code, seconds).
4. Delete the export (`keep_exports: true` keeps it) and go back to 1.

It stops when `final` has been scored, or when `<run>/WATCH_STOP` exists (the launcher
writes it when training fails; whatever was already exported is still scored first). A
resumed job continues the same curve, since scored exports are skipped.

**Used by:** `scripts/train_multinode.sh`.
