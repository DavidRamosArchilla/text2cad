---
tags: [module, training]
aliases: [export.py, ExportForEvalCallback, sidecar evaluation, eval_exports]
---
# train.export
**File:** `src/t2c/train/export.py` · **Libraries:** [[Libraries#transformers|transformers]] (`TrainerCallback`), [[Libraries#accelerate|accelerate]], [[Libraries#torch|torch]]
**Concepts:** [[Multi-GPU training]] · [[Experiment tracking]] · **Config:** `eval_during_training: {mode: sidecar}` ([[Configs]])

Benchmark curves for a model **sharded over many GPUs** (FSDP). The in-process callback
([[train.callbacks]]) cannot work there: every rank holds only a slice of each layer, so
generating needs all of them, and plain `generate` on a 27B model would take far longer than
vLLM. So the trainer only *writes the model out* every few steps, and another node scores it
([[train.watch]]).

```yaml
eval_during_training:
  mode: sidecar
  every_steps: 250        # SFT; 25 for GRPO
  at_start: true          # export the untouched model too: the curve's step 0
  benchmarks: [all]       # read by the watcher
```

## What it does
- `ExportForEvalCallback` (a `TrainerCallback`): at step 0 (if `at_start` and the run is
  not resuming) and every `every_steps` steps, except the last one, calls
  `save_full_model`.
- `save_full_model(trainer, out, …)` — **every rank** calls it:
  1. `accelerator.get_state_dict(model)` gathers the full weights onto rank 0's CPU (the
     other ranks get nothing);
  2. rank 0 casts them to bf16 and writes an ordinary Hugging Face model
     (`save_pretrained` + tokenizer + `t2c_meta.json` + `trainer_state.json` with the step)
     to `<run>/eval_exports/checkpoint-<step>.tmp`, renames it to `checkpoint-<step>` and
     writes `READY` last, so the watcher never reads half an export;
  3. all ranks wait for rank 0, then training continues.
- `finish(trainer, out, …)` writes `<run>/final` the same way at the end of a sharded run
  (bf16, loadable by vLLM) — the sharded checkpoints in `<run>/checkpoint-*` are only for
  resuming.

Because the export is a normal model directory with `t2c_meta.json`, `t2c eval --model
<export>` evaluates it like any checkpoint ([[infer.backends]]: name `<run>@<step>`,
native prompt, the training chat-template settings).

**Used by:** [[train.sft]], [[train.grpo]]. **Read by:** [[train.watch]].
