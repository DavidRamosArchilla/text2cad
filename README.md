# t2c — teaching open LLMs to write CAD

**t2c** fine-tunes open language models to turn a text description of a mechanical part into an
executable [CadQuery](https://cadquery.readthedocs.io) script, and measures the result on the
geometry it builds. The repository holds the whole loop: verified training data, a sandboxed
geometric verifier, five benchmarks, supervised fine-tuning, distillation from a large teacher,
and reinforcement learning (GRPO) with the verifier as reward, at the scale of 64 H100 GPUs.

<p align="center">
  <img src="results/figures/headline-results.png" alt="Benchmark results of the fine-tuned models against their base models and the teacher" width="100%">
</p>

## Highlights

- **Two fine-tuned open models match or beat their ~760B teacher on all five benchmarks.**
  `t2c-Qwen3.8-27B` (dense) and `t2c-Qwen4-35B-A3B` (mixture of experts, 3B parameters active
  per token) were distilled from DeepSeek-V4.1-Flash and refined with GRPO.
- **Large gains over the base models.** For Qwen3.8-27B, invalid code on Text2CAD-Bench falls
  from 29 % to 8 %, DeepCAD shape accuracy doubles (IoU 0.20 → 0.42) and CADPrompt rises by 30 %.
  `t2c-Qwen4-35B-A3B` has the fewest invalid outputs of any model tested (7.3 %).
- **The recipe matters more than the model.** Plain SFT on the public DeepCAD-style corpora makes
  a model *worse* than untrained on differently written prompts; distillation keeps those skills.
  Controlled ablations (on the 27B) separate the effect of the teacher's code from that of the
  prompt mix, and the main effects reproduced on both architectures.
- **Everything is verified by geometry.** One sandboxed verifier (IoU, Chamfer distance,
  dimensional error) scores the benchmarks, gives the RL reward and filters the distillation
  data, and every training run is scored on all benchmarks while it trains.

## Results

Headline metric per benchmark (zero-shot, greedy decoding):

| Model | Params (active) | Text2CAD-Bench<br>invalid ↓ | CadQueryEval<br>pass ↑ | CADPrompt<br>IoU ↑ | DeepCAD<br>IoU ↑ | Synthetic<br>IoU ↑ |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3.8-27B (base) | 27B | 29.1 % | 44 % | 0.259 | 0.197 | 0.565 |
| Qwen4-35B-A3B (base) | 35B (3B) | 11.6 % | 44 % | 0.337 | 0.279 | 0.864 |
| DeepSeek-V4.1-Flash (teacher) | ~760B | 10.9 % | 44 % | **0.341** | 0.234 | 0.873 |
| **t2c-Qwen3.8-27B** (distillation + GRPO) | 27B | 8.3 % | **52 %** | 0.336 | **0.415** | **0.997** |
| **t2c-Qwen4-35B-A3B** (distillation + GRPO) | 35B (3B) | **7.3 %** | 48 % | 0.338 | 0.372 | **0.997** |

<details>
<summary>All training variants</summary>

| Model | Text2CAD-Bench invalid ↓ | CadQueryEval pass ↑ | CADPrompt IoU ↑ | DeepCAD IoU ↑ | Synthetic IoU ↑ |
|---|---:|---:|---:|---:|---:|
| Qwen3.8-27B, SFT | 9.9 % | 20 % | 0.218 | 0.641 | 1.000 |
| Qwen3.8-27B, GRPO from SFT | 7.6 % | 36 % | 0.235 | 0.619 | 1.000 |
| Qwen3.8-27B, distillation | 16.9 % | 48 % | 0.326 | 0.309 | 0.995 |
| Qwen3.8-27B, distillation control | 23.5 % | 40 % | 0.312 | 0.486 | 1.000 |
| Qwen3.8-27B, mixed SFT | 10.9 % | 40 % | 0.214 | 0.635 | 0.995 |
| Qwen3.8-27B, distillation + GRPO | 8.3 % | 52 % | 0.336 | 0.415 | 0.997 |
| Qwen4-35B-A3B, SFT | 11.3 % | 20 % | 0.222 | 0.632 | 1.000 |
| Qwen4-35B-A3B, distillation | 14.9 % | 52 % | 0.350 | 0.313 | 0.996 |
| Qwen4-35B-A3B, distillation + GRPO | 7.3 % | 48 % | 0.338 | 0.372 | 0.997 |

*Distillation control*: the prompts the teacher solved, with the dataset's own scripts as targets.
*Mixed SFT*: every `sft/v1` prompt, the teacher's code where it passed verification.
</details>

What the experiments show (full discussion in [Results and conclusions](docs/guides/Results%20and%20conclusions.md)):

1. **Distil, then GRPO.** Distillation from a strong teacher keeps the model's general skills;
   GRPO then cuts invalid outputs and improves shape accuracy. For both models this was the best
   recipe, and their DeepCAD score was still rising when GRPO stopped.
2. **The style of the training targets decides how a model generalises.** SFT on the public
   DeepCAD-style scripts gives the best DeepCAD score (0.63–0.64) but drops CADPrompt from
   0.26–0.35 to 0.22: nearly every answer runs, but builds the wrong shape. The control and mixed
   runs show that the DeepCAD-style prompts cause it, not the length of training.
3. **Verified teacher code is better data for general descriptions, but the student inherits the
   teacher's blind spots**: the teacher solved only 0.7 % of the DeepCAD-style prompts, and the
   distilled models stay weak there until GRPO.
4. **GRPO needs something left to learn.** From an SFT model whose reward was already ~0.9 it
   added little; from the distillation model it halved invalid outputs. On the mixture-of-experts
   model it learned more slowly: vLLM and the trainer disagree on ~1.6 % of tokens (expert
   routing), which weakens the learning signal.
5. **Score benchmarks during training.** A silent optimizer corruption (normal-looking loss, 0 % on
   a benchmark) showed only in the benchmark curves, and the distillation runs' validation loss
   rose while every benchmark improved.

<p align="center">
  <img src="results/figures/grpo-qwen4-vs-27b.png" alt="Benchmark scores during GRPO for both models" width="100%">
</p>

**What the models build.** Four benchmark parts, built by each model from the same prompt, next to the
reference. Picked where the models differ, not at random; note the disc whose four small holes are missing
in two answers that still score IoU 0.97: IoU barely sees small features.

<p align="center">
  <img src="results/figures/cad-examples.png" alt="Parts built by each model next to the reference part" width="100%">
</p>

**Read the numbers with care.** CadQueryEval has 25 problems, so differences under ~15 points are
noise; each configuration was trained once. On CadQueryEval the best closed frontier models reach
96–100 %: these are strong open models for their size, not the frontier. DeepCAD and the synthetic
benchmark come from the same sources as the training data, which favours the fine-tuned models;
the fair comparisons with the teacher are the other three. Text2CAD-Bench is the public 151-part
sample, scored on validity only (its ground truth is not public).

## Models

| Model | Base | Recipe | Weights |
|---|---|---|---|
| `t2c-Qwen3.8-27B` | Qwen3.8-27B (dense, 27B) | distillation from DeepSeek-V4.1-Flash, then 300 GRPO steps | [davidramos/t2c-Qwen3.8-27B](https://huggingface.co/davidramos/t2c-Qwen3.8-27B) |
| `t2c-Qwen4-35B-A3B` | Qwen4-35B-A3B (MoE, 3B active) | distillation from DeepSeek-V4.1-Flash, then 600 GRPO steps | [davidramos/t2c-Qwen4-35B-A3B](https://huggingface.co/davidramos/t2c-Qwen4-35B-A3B) |

The model cards have a ready-to-run example with vLLM; `t2c eval --model <downloaded dir>` scores a
model on the five benchmarks.

## How it works

```
 pinned sources ──► verified corpora (146k) ──┬──► SFT ─────────────────────┐
                                              │                             ├──► GRPO (reward = verifier)
 teacher (DeepSeek-V4.1-Flash) ──► verified ──┴──► distillation SFT ────────┘          │
 answers, kept only if the part matches                                                │
                                                                                       ▼
 five benchmarks ◄────────── t2c eval (vLLM) ◄─────── every saved model, while it trains
        │
        └──► results registry (one JSON per run) ──► REPORT.md / report.html / figures
```

- **The verifier** (`src/t2c/cad/`) runs each script in a sandboxed process, tessellates the
  solid and compares it with the reference: voxel IoU, Chamfer distance, per-axis size error.
  The same code scores benchmarks, produces the GRPO reward and filters teacher answers.
- **Data**: `sft/v1` has 146k pairs — 98k DeepCAD-style descriptions (Text-to-CadQuery), 7.6k
  CAD-Coder, 40k procedural millimetre-scale parts with exact ground truth — each reference
  script executed and kept only if it builds a valid solid. `rl/v1` holds 6k prompts with
  ground-truth meshes.
- **Distillation**: DeepSeek-V4.1-Flash, served on 16 nodes, answered all 146k prompts in about
  two hours; an answer was kept only if it builds the right shape (IoU ≥ 0.9) at the right size
  (within ~5 %): 39.5k answers.
- **Training**: full fine-tuning (no LoRA), fp32 master weights, FSDP2 across 16 nodes
  (64 H100 64 GB). GRPO generates with vLLM inside the training processes and syncs the weights
  every step. One extra node scores every saved model on all five benchmarks while training runs.
- **Scale**: about 4,400 H100 GPU-hours on [MareNostrum 5](https://www.bsc.es/marenostrum/marenostrum-5),
  everything reproducible on a second cluster from one lockfile.

## Getting started

### Install

```bash
scripts/bootstrap.sh                 # pinned uv + .venv from uv.lock (identical on every cluster)
source scripts/env.sh                # paths + cluster profile; do this in every shell
t2c doctor                           # checks CAD kernel, sandbox, GPUs
```

Python 3.12 (uv's own build), Linux x86-64. The GPU extra pins torch 2.14, transformers 5.27,
TRL 1.20 and a vLLM nightly (needed for Qwen4).

### Data and benchmarks

```bash
t2c data download                    # 5 pinned sources (~950 MB) into data/raw/
scripts/submit.sh --cpus 96 --name prep -- t2c data prepare      # verify ~185k scripts (≈25 min on 96 cores)
t2c data synth                       # procedural mm-scale parts (train/val/test)
t2c bench prepare                    # 5 benchmarks + ground-truth meshes
t2c data build configs/data/sft_v1.yaml
t2c data build configs/data/rl_v1.yaml
```

### Evaluate a model

```bash
scripts/submit.sh --gpus 4 --name base -- t2c eval --model configs/models/qwen4-35b-a3b.yaml
scripts/submit.sh --gpus 2 --name eval -- t2c eval --model outputs/train/grpo-qwen3.8-27b-distill-v1/final
t2c report                           # results/REPORT.md, results/report.html, results/figures/
```

A model is a `configs/models/*.yaml` (base, API or local) or a checkpoint directory of a t2c
run, which carries its own prompt format. `configs/models/api-example.yaml` evaluates any
OpenAI-compatible endpoint.

### Train

Small models run on one GPU:

```bash
scripts/submit.sh --gpus 1 --name sft  -- t2c train sft  configs/sft/qwen3-1.7b.yaml
scripts/submit.sh --gpus 1 --cpus 48 --name grpo -- t2c train grpo configs/grpo/qwen3-1.7b.yaml
```

The 27B and 35B runs shard the model over 16 nodes and score it on a 17th
([Training Qwen3.8-27B](docs/guides/Training%20Qwen3.8-27B.md), [Training Qwen4-35B-A3B](docs/guides/Training%20Qwen4-35B-A3B.md)).
Consecutive stages share one Slurm job; a resubmitted job skips finished stages and resumes
from the newest checkpoint:

```bash
# teacher answers (8 servers x 2 nodes), then distillation SFT and its control run
scripts/submit.sh --nodes 17 --gpus 4 --time 3-00:00:00 --name q38-distill -- scripts/pipelines/qwen3.8-27b-distill.sh
# distillation, then GRPO from it: the recipe of the released models
scripts/submit.sh --nodes 17 --gpus 4 --time 3-00:00:00 --name q4-distill  -- scripts/pipelines/qwen4-35b-a3b-distill-grpo.sh
```

`scripts/submit.sh [--gpus N] [--cpus N] [--nodes N] [--time T] [--name X] [--qos Q] [--after JOBID] -- <command>`
wraps any command in a Slurm job using the current cluster profile; the same commands run
interactively without it.

**Training methods.** SFT uses TRL's `SFTTrainer` with the loss on the completion only.
Distillation is SFT on the teacher's verified answers (`t2c data distill`). GRPO uses TRL's
`GRPOTrainer` with 8 samples per prompt, each executed and compared with the ground-truth solid;
the reward is a ladder so that a group of weak answers still has a signal:

| outcome | reward |
|---|---|
| no code / syntax error | 0.0 |
| parses, but raises, times out or crashes the kernel | 0.1 |
| runs, but no solid in `result` | 0.2 |
| valid solid | 0.3 + 0.5·IoU + 0.1·(1 − CD/0.3) + 0.1·exp(−dim_err/0.25) |

**Benchmark curves while training.** With `eval_during_training.mode: sidecar`, the trainer
writes a bf16 copy of the model every N steps and `t2c train watch` scores it on the full
benchmarks on the extra node: one headline metric per benchmark, next to the loss in TensorBoard
(`bench/*`) and in `outputs/train/<run>/bench_log.jsonl`.

### A second cluster

1. `git clone`, `scripts/bootstrap.sh`.
2. Copy `configs/clusters/TEMPLATE.env.example` to `configs/clusters/<name>.env` (partition,
   account, GPU flag, storage); it is picked up when the hostname matches `T2C_HOST_PATTERN`.
3. Re-run the data commands. Sources are pinned and every random choice is seeded, so both
   clusters build identical datasets and benchmarks (content hashes in `data/bench/*/info.json`).
4. Clusters without internet: `scripts/tunnel_proxy.py` + `ssh -R` lend one for downloads; that
   is how MareNostrum 5 was set up ([Scripts and clusters](docs/guides/Scripts%20and%20clusters.md)).
5. `scripts/smoke_test.sh` checks the whole stack in ~30 min.

Results from another cluster merge by copying them over (`rsync -a <cluster>:<repo>/results/runs/ results/runs/`,
then `t2c report`): every evaluation is its own directory.

## Benchmarks

| name | what | n | ground truth | headline |
|---|---|---:|---|---|
| `t2cb` | Text2CAD-Bench public sample, L1–L3 × {geo, seq} prompts | 302 | **not public** | invalid rate |
| `cqe` | CadQueryEval: mm-scale parts, six pass/fail checks | 25 | reference STL | pass rate |
| `cadprompt` | CADPrompt: human-written prompts over DeepCAD objects | 400 | expert STL | IoU_all |
| `deepcad` | held-out Text2CAD descriptions (in-distribution for SFT) | 500 | executed reference script | IoU_all |
| `synth` | held-out procedural parts, geo + seq prompts | 800 | exact (generator) | IoU_all |

- **Invalid rate** — no code, syntax or runtime error, timeout (60 s), kernel crash, or no solid.
- **IoU_all** — voxel IoU at 256³ after normalising both shapes to a unit box, with invalid
  outputs counted as 0. Also reported: IoU of valid outputs, Chamfer distance (30k points), and
  per-axis size error in real units, which normalisation would hide.
- **CadQueryEval** adds its official pass rate (watertight, one component, bounding box ±1 mm,
  volume ±2 %, Chamfer and Hausdorff ≤ 1 mm). Our scorer reproduces the official verdict on
  300/300 published attempts (`t2c bench validate-cqe`), so these numbers compare directly with
  the public leaderboard, which `t2c report` shows alongside.
- **Prompts**: base and API models get each benchmark's own prompt; fine-tuned models the short
  system prompt they were trained with (`src/t2c/prompts.py`). The report never mixes them.
- **Leakage**: 95 of CADPrompt's 200 objects appear in the Text-to-CadQuery training split; the
  dataset builder holds benchmark objects out by DeepCAD id.

## Results tracking

```
results/runs/<timestamp>-<benchmark>-<model>/summary.json   # one per evaluation (+ per-sample answers)
results/REPORT.md, results/report.html                       # scoreboard, figures, leaderboards, training curves
results/figures/*.png                                        # rebuilt by `t2c report`
outputs/train/<run>/bench_log.jsonl, outputs/train/<run>/runs # benchmark curves + TensorBoard
```

Every summary records the model and its lineage (base model, stage, training run, step), the
protocol, per-group metrics, an error breakdown, timing, host and git commit. Nothing is
overwritten: a re-run is a new entry and the report takes the latest.

## The sandbox

Model-written code is executed hundreds of thousands of times, so each script runs in its own
short-lived process forked from a warm "zygote" (≈200 scripts/s on 8 cores): wall-clock
timeout with process-group kill, memory/CPU/file-size limits, a private scratch directory, an
empty network namespace where the kernel allows it, and a static check that refuses scripts
importing `subprocess`, `socket`, `shutil` and similar. It protects against accidents, not
against an adversary: do not feed it untrusted third-party code.

## Repository layout

```
src/t2c/cad/        verifier: sandbox, code extraction, voxel IoU / Chamfer, alignment, reward
src/t2c/data/       pinned sources, corpus verification, dataset recipes, procedural generator, distillation
src/t2c/bench/      benchmark adapters + CadQueryEval scorer validation
src/t2c/infer/      model specs and backends (vLLM, transformers, OpenAI-compatible API)
src/t2c/evalrun/    evaluation loop with error-feedback retries
src/t2c/results/    results registry, report and figures
src/t2c/train/      SFT, GRPO, sharded export, benchmark watcher, Qwen4 support
configs/            models, data recipes, training configs, cluster profiles, published references
scripts/            bootstrap, env, Slurm launcher, multi-node training/serving, pipelines
tests/              verifier, sandbox, eval loop, datasets, generator, distillation, Qwen4 (pytest)
docs/               every module, dataset, benchmark and guide explained (open as an Obsidian vault)
```

Start with [docs/Start here.md](docs/Start%20here.md).

## Data and licences

| source | role | size | licence |
|---|---|---|---|
| Text-to-CadQuery (`ricemonster/IEEE-T-ASE`) | train | 98k / 5.5k / 5.5k | unspecified; derived from Text2CAD (CC BY-NC-SA 4.0) |
| CAD-Coder (`gudo7208/CAD-Coder`) | train | 8.1k high-quality used | Apache-2.0 |
| procedural parts (this repo) | train + benchmark | 40k train prompts | this repository's licence |
| Text2CAD-Bench, CadQueryEval, CADPrompt | benchmark only | | CC BY 4.0 / MIT (with a do-not-train canary) / unspecified |

The DeepCAD-derived corpora carry a non-commercial licence, and models trained on them inherit
that restriction. CadQueryEval must never be used for training.

## License

- **Code**: [GNU Affero General Public License v3.0](LICENSE) (AGPL-3.0).
- **Model weights**: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) (non-commercial,
  share-alike), because part of the training data carries that licence.
- **Commercial licensing on request**, for the code or the models: contact the author through
  [GitHub](https://github.com/DavidRamosArchilla). What can be licensed for the models is limited by the
  training data's own licences.
- The bundled Inter font (`docs/assets/fonts/`) is under the SIL Open Font License; datasets and
  benchmarks keep their own licences (see above).

## Acknowledgements

Training and evaluation ran on MareNostrum 5 at the Barcelona Supercomputing Center.
Built on [CadQuery](https://github.com/CadQuery/cadquery), [vLLM](https://github.com/vllm-project/vllm),
[TRL](https://github.com/huggingface/trl) and [transformers](https://github.com/huggingface/transformers),
and on the datasets and benchmarks listed above.

## Citation

```bibtex
@software{ramos2026t2c,
  author       = {Ramos Archilla, David},
  title        = {t2c: Teaching Open {LLMs} to Write {CAD}},
  year         = {2026},
  organization = {Universidad Polit{\'e}cnica de Madrid},
  url          = {https://github.com/DavidRamosArchilla/text2cad}
}
```
