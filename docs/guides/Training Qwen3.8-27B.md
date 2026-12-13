---
tags: [guide, training]
aliases: [Qwen3.8-27B training, FSDP training, multi-node training, three methods]
---
# Training Qwen3.8-27B

How the 27B model is fine-tuned on MareNostrum 5 with three methods, how to follow a run,
and what had to be fixed before it worked. Commands assume `source scripts/env.sh` on
`alogin1`.

## The three methods
| Method | Run | Data | Starts from |
|---|---|---|---|
| SFT | `sft-qwen3.8-27b-v1` | `sft/v1`: 146k prompts, the dataset's own scripts as targets | Qwen3.8-27B |
| GRPO | `grpo-qwen3.8-27b-v1` | `rl/v1`: 6,000 prompts, reward from the CAD verifier | the SFT model |
| Distillation | `sft-qwen3.8-27b-distill-v1` | `sft/distill-ds41-v1`: DeepSeek-V4.1-Flash's answers that build the reference part ([[data.distill]]) | Qwen3.8-27B |
| Distillation control | `sft-qwen3.8-27b-distill-control-v1` | `sft/distill-ds41-v1-control`: the same 39.5k prompts, the dataset's own scripts | Qwen3.8-27B |
| GRPO from distillation | `grpo-qwen3.8-27b-distill-v1` | `rl/v1`, as GRPO | the distillation model |
| Mixed SFT | `sft-qwen3.8-27b-distill-mix-v1` | `sft/distill-ds41-v1-mix`: all 146k `sft/v1` prompts, the teacher's code for the 39.5k it solved | Qwen3.8-27B |

**Why a control.** DeepSeek's answers passed for 90 % of the synthetic prompts, 37.5 % of the
CAD-Coder ones and 0.7 % of the DeepCAD-style ones (their descriptions leave out geometry the
reference script has; 87 % of DeepSeek's answers there built a valid but different part). So
the distilled set (39.5k, 91 % synthetic) differs from `sft/v1` (146k, 27 % synthetic) in *which
prompts* it has as well as in *who wrote the code*. The control has the same prompts with the
dataset's scripts: distillation vs. control measures the teacher's code alone, control vs.
SFT measures the prompt mix.

All three use the same recipe where it applies: full fine-tuning, fp32 master weights and
bf16 compute, 128 sequences (GRPO: completions) per optimiser step, 2 epochs for SFT.
Configs: `configs/sft/qwen3.8-27b.yaml`, `configs/grpo/qwen3.8-27b.yaml`,
`configs/sft/qwen3.8-27b-distill.yaml`, `-distill-control.yaml`, `-distill-mix.yaml` and
`configs/grpo/qwen3.8-27b-distill.yaml` ([[Configs]]). The last two were added after the first
round of results (below).

## How it runs
Queue waits on `acc_ehpc` are days, so consecutive stages share one job
(`scripts/pipelines/`, [[Scripts and clusters]]):

```bash
scripts/submit.sh --nodes 17 --gpus 4 --time 3-00:00:00 --name q38-sft-grpo -- scripts/pipelines/qwen3.8-27b-sft-grpo.sh
scripts/submit.sh --nodes 17 --gpus 4 --time 3-00:00:00 --name q38-distill  -- scripts/pipelines/qwen3.8-27b-distill.sh
scripts/submit.sh --nodes 17 --gpus 4 --time 3-00:00:00 --name q38-grpo-distill -- scripts/train_multinode.sh grpo configs/grpo/qwen3.8-27b-distill.yaml
scripts/submit.sh --nodes 17 --gpus 4 --time 3-00:00:00 --name q38-distill-mix  -- scripts/pipelines/qwen3.8-27b-distill-mix.sh
```

Each stage runs `scripts/train_multinode.sh` on the 17 nodes:
- **16 nodes train** (64 H100): the model is sharded with FSDP2 — every GPU holds 1/64 of the
  weights, gradients and optimiser state (430 GB in total) and gathers one layer at a time
  for the forward and backward passes ([[Multi-GPU training]]). 1 sequence per GPU per
  micro-batch, 2 micro-batches per step.
- **1 node scores**: every 250 SFT steps (25 GRPO steps) the trainer writes a bf16 copy of
  the model; `t2c train watch` evaluates it with vLLM on the full benchmarks and logs one
  headline metric per benchmark next to the loss ([[train.export]], [[train.watch]]).
- **GRPO** also generates inside the training processes: one vLLM engine per node (tensor
  parallel 4), asleep during the backward pass, refilled with the new weights every step.

Measured in the smoke test (2026-11-30, 4 training nodes): ~10 s per step at 2
micro-batches per GPU, peak 36 GB of GPU memory, 25 s per export, ~4–6 min to score an
export on one benchmark. Expected for the full SFT run: 2,275 steps, about 6–7 h.

## First round of results (2026-12-03)
Final models, headline metric per benchmark (`results/REPORT.md` has every step):

| Model | t2cb IR ↓ | cqe pass ↑ | cadprompt IoU ↑ | deepcad IoU ↑ | synth IoU ↑ |
|---|---:|---:|---:|---:|---:|
| Qwen3.8-27B, untrained | 29.1 % | 44 % | 0.259 | 0.197 | 0.565 |
| DeepSeek-V4.1-Flash (teacher) | 10.9 % | 44 % | 0.341 | 0.234 | 0.873 |
| SFT | 9.9 % | 20 % | 0.218 | 0.641 | 1.000 |
| GRPO (from SFT) | 7.6 % | 36 % | 0.235 | 0.619 | 1.000 |
| Distillation control | 23.5 % | 40 % | 0.312 | 0.486 | 1.000 |
| Distillation | 16.9 % | 48 % | 0.326 | 0.309 | 0.995 |

cqe has 25 problems (one problem = 4 points), so its differences under ~15 points are noise.

- **No single winner.** The dataset's scripts make the model good at DeepCAD-style prompts
  (deepcad, synth) and worse than untrained at the others: after SFT, 99 % of cadprompt answers
  run but the shapes are wrong (IoU of valid answers 0.22, untrained 0.37). The drop is
  there from step 250 on, so it comes from the data, not from training too long.
- **GRPO** added a little everywhere except deepcad. Its reward was ~0.9 from the first step:
  in 44 % of prompt groups all 8 answers scored the same, which gives no gradient.
- **Distillation** gets close to the teacher on cadprompt and cqe, and inherits its limit on
  deepcad (0.31; the teacher solved 0.7 % of the DeepCAD-style training prompts).
- **Teacher's code vs dataset's code** (distillation vs control, same prompts): the teacher's
  code is better on general descriptions (cadprompt, cqe IoU, t2cb validity), the dataset's
  carries the DeepCAD conventions (deepcad 0.486 vs 0.309).
- The distillation run's validation loss *rises* (0.63 → 0.70): the validation targets are the
  dataset's scripts, and the model moves towards the teacher's style. Use the benchmark
  curves, not that loss, to judge it.

## Following a run
- Progress and losses: `outputs/slurm/<name>-<id>.train-node0.log`.
- Benchmark curves: `tensorboard --logdir outputs/train/<run>/runs` (tags `bench/*`), or
  `outputs/train/<run>/bench_log.jsonl`, or `t2c report` (training-run section).
- GPU and host memory per node: `.gpu-node<N>.csv`, `.mem-node<N>.log`.
- If the job hits its 72 h limit, resubmit the same command: the pipeline skips finished
  stages, training resumes from its newest checkpoint and the curve continues.

## What had to be fixed first
Every item cost at least one debug job; all of them are handled in the code now.

| Symptom | Cause | Fix |
|---|---|---|
| Nodes died loading the model (host out of memory, then `NODE_FAIL`) | with "rank 0 only" loading, transformers 5.20 still gives the other 3 processes of each node a full fp32 copy filled with zeros: 4 × 108 GB per node | `common.load_model`: only global rank 0 reads the weights; the others get uninitialised CPU tensors, which the OS never commits |
| Training refused to start | TRL turns `gradient_checkpointing` on by default, which conflicts with FSDP's `activation_checkpointing` | `gradient_checkpointing: false` in the configs |
| GPU out of memory at the 2nd micro-batch, with 50 GB more in use than expected | with gradient accumulation, accelerate skips the gradient reduce-scatter between micro-batches, so FSDP keeps full-size gradients (2 bytes × 27B) | `accelerator_config.gradient_accumulation_kwargs.sync_each_batch: true` |
| After 6 steps the model answered nothing valid (0 % on cqe) and saving a checkpoint failed (`KeyError` in `get_optimizer_state_dict`) | the first loading fix put the other ranks' parameters on the meta device. accelerate maps the optimizer onto the sharded parameters **by memory address**, and every meta tensor has address 0: on 63 of 64 GPUs the optimizer updated one tensor over and over | real (uninitialised) CPU tensors instead of meta ones: distinct addresses, still no memory. Found by the benchmark curve, not by the loss |
| GPU out of memory on the first, longest batch (2 × 2,048 tokens) | the logits over a 248k-token vocabulary | 1 sequence per GPU per micro-batch, gradient accumulation for the rest |
| A smoke test crashed comparing the learning rate with a string | YAML 1.1 reads `2e-6` (no dot) as text | `key=value` overrides now turn number-like strings into numbers |

## Why not DeepSeek-V4.1-Flash itself
About 760B parameters: weights, gradients and Adam state come to ~12 TB, the combined memory
of 50 MareNostrum 5 nodes before any activation, and transformers has no training code for
its architecture (`deepseek_v41`), only vLLM can run it. It is used as the teacher instead.

Related: [[Serving models with vLLM]] · [[Supervised fine-tuning]] · [[GRPO]] · [[Slurm]]
