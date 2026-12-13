---
tags: [guide, results]
aliases: [conclusions, final results, summary of the work, TLDR]
---
# Results and conclusions

What the project built, what the experiments showed, and what to keep in mind when reading
the numbers. Written 2026-12-09 after the Qwen3.8-27B runs, updated 2026-12-13 with
Qwen4-35B-A3B (MareNostrum 5). Every number is in `results/REPORT.md` ([[Reading the report]]);
the figures below are in `results/figures/` (rebuilt by `t2c report`).

## What was built
- **Data**: `sft/v1`, 146k text → CadQuery pairs — 98k DeepCAD-style descriptions
  ([[Text-to-CadQuery dataset]]), 7.6k from [[CAD-Coder dataset|CAD-Coder]], 40k synthetic parts with exact
  dimensions ([[Synthetic parts]]) — and a pool of 6k RL prompts (`rl/v1`) ([[Data overview]]).
- **A geometric verifier**: generated code runs in a sandbox and the solid it builds is
  compared with the reference part (IoU, Chamfer distance, size error). The same verifier
  scores the benchmarks, gives the GRPO reward and filters the distillation data
  ([[cad.sandbox]], [[cad.metrics]], [[cad.reward]]).
- **Five benchmarks**, one headline metric each, next to published leaderboards where they
  exist ([[Benchmarks overview]]).
- **Three training methods, full fine-tuning (no LoRA)**: SFT, GRPO and distillation, on two
  model families: the dense **Qwen3.8-27B** and the mixture-of-experts **Qwen4-35B-A3B** (3B
  parameters active per token; brought up six days after its release). Each model is sharded
  with FSDP2 over 64 H100 GPUs, and one more node scores every saved model on all five
  benchmarks while training runs, so each run has a benchmark curve, not just a loss
  ([[Training Qwen3.8-27B]], [[Training Qwen4-35B-A3B]]).
- **Distillation data**: DeepSeek-V4.1-Flash (~760B parameters), served on 16 nodes, answered
  all 146k prompts in about 2 hours; only answers that build the right part at the right size
  were kept (39.5k) ([[data.distill]]).
- **Two clusters, one lockfile**: nibbler and MareNostrum 5 run the same code and package
  versions ([[Scripts and clusters]]).
- **Compute**: about 1,100 node-hours on MareNostrum 5 (≈ 4,400 H100 GPU-hours): 640 for the
  27B work (2026-11-21 to 12-06), 466 for Qwen4 (12-09 to 12-13), smoke tests included.

## Final scoreboard (Qwen3.8-27B)
| Model | t2cb IR ↓ | cqe pass ↑ | cadprompt IoU ↑ | deepcad IoU ↑ | synth IoU ↑ |
|---|---:|---:|---:|---:|---:|
| Qwen3.8-27B, untrained | 29.1 % | 44 % | 0.259 | 0.197 | 0.565 |
| DeepSeek-V4.1-Flash (teacher, ~760B) | 10.9 % | 44 % | **0.341** | 0.234 | 0.873 |
| SFT | 9.9 % | 20 % | 0.218 | **0.641** | 1.000 |
| GRPO from SFT | **7.6 %** | 36 % | 0.235 | 0.619 | 1.000 |
| Distillation | 16.9 % | 48 % | 0.326 | 0.309 | 0.995 |
| Distillation control | 23.5 % | 40 % | 0.312 | 0.486 | 1.000 |
| **Distillation, then GRPO** | 8.3 % | **52 %** | 0.336 | 0.415 | 0.997 |
| Mixed SFT | 10.9 % | 40 % | 0.214 | 0.635 | 0.995 |

## Final scoreboard (Qwen4-35B-A3B)
| Model | t2cb IR ↓ | cqe pass ↑ | cadprompt IoU ↑ | deepcad IoU ↑ | synth IoU ↑ |
|---|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B, untrained | 11.6 % | 44 % | 0.337 | 0.279 | 0.864 |
| DeepSeek-V4.1-Flash (teacher) | 10.9 % | 44 % | 0.341 | 0.234 | 0.873 |
| SFT | 11.3 % | 20 % | 0.222 | **0.632** | **1.000** |
| Distillation | 14.9 % | **52 %** | **0.350** | 0.313 | 0.996 |
| **Distillation, then GRPO** | **7.3 %** | 48 % | 0.338 | 0.372 | 0.997 |

![Headline results](../../results/figures/headline-results.png)
![Qwen4: SFT vs distillation while training](../../results/figures/qwen4-sft-vs-distillation.png)
![GRPO from the distillation model, Qwen4 vs 27B](../../results/figures/grpo-qwen4-vs-27b.png)
![Qwen3.8-27B: the four SFT variants](../../results/figures/qwen3.8-27b-sft-variants.png)

Four benchmark parts as each model built them (rebuilt from the stored answers by
`scripts/render_cad_examples.py`; chosen where the models differ, not at random):

![Parts built by each model](../../results/figures/cad-examples.png)

## Conclusions
1. **Best recipe: distil from a strong teacher, then GRPO**, for both models. The 27B
   student, with about 28× fewer parameters than its teacher, is better than the teacher on
   four benchmarks and level on cadprompt (0.336 vs 0.341); compared with the untrained model,
   invalid code on t2cb falls from 29 % to 8 %, deepcad IoU doubles (0.20 → 0.42), cadprompt
   IoU rises 30 %. Qwen4 trained the same way also beats the teacher on three benchmarks and
   is level on cqe and cadprompt, with the lowest invalid rate of any model (7.3 %).
2. **The style of the training targets decides how the model generalises.** SFT on the
   dataset's DeepCAD-style scripts is the best at deepcad (0.64), but it is *worse than the
   untrained model* on prompts written differently (cadprompt 0.26 → 0.22): nearly all its
   answers run, but they build the wrong shape. The control and mixed runs show that the
   DeepCAD-style prompts are what causes this, not the length of training.
3. **Verified teacher code is better training data for general descriptions, but the student
   inherits the teacher's blind spots.** On the same prompts, the teacher's code beats the
   dataset's on cadprompt, cqe and t2cb, and loses badly on deepcad, where the teacher
   itself solved only 0.7 % of the training prompts.
4. **GRPO helps when the starting model still has something to learn.** From the SFT model
   the reward was ~0.9 from the first step and half the prompt groups gave no learning signal:
   small gains. From the distillation model it halved invalid outputs and raised deepcad from
   0.31 to 0.42, still rising when the run ended.
5. **Score benchmarks during training.** A silent optimizer corruption (correct-looking loss,
   0 % on a benchmark) was found by the benchmark curve; the distillation run's validation
   loss rose while every benchmark improved.
6. **The data effects hold across architectures.** Qwen4 repeats every 27B pattern: SFT on the
   dataset's scripts wins deepcad (0.63) and loses cadprompt (0.35 → 0.22) and cqe (48 → 20 %);
   distillation keeps the general skills (best cadprompt of all models, 0.350, above the
   teacher) but adds little on deepcad. Conclusions 2 and 3 are about the data, not the model.
7. **GRPO learns more slowly on the mixture-of-experts model.** From its distillation model,
   Qwen4's deepcad rose 0.31 → 0.37 in 600 steps; the 27B's rose 0.31 → 0.42 in 300. The
   learning signal was weaker: prompt groups without signal 33 → 52 % (27B: 33 → 40 %),
   entropy 0.10 → 0.03 (27B: 0.10 → 0.06), and vLLM and the trainer disagree on ~1.6 % of
   tokens (expert routing; checked, not a bug), which the importance-sampling correction
   down-weights. Both models' deepcad was still rising when GRPO stopped.
8. **Which model to use.** The two "distillation, then GRPO" models are level overall: Qwen4
   has the fewer invalid outputs (7.3 vs 8.3 %), the 27B the better deepcad (0.415 vs 0.372);
   cqe and cadprompt are within noise. Qwen4 computes with 3B parameters per token against
   27B, so it is the far cheaper one to serve.

## Caveats
- **Not the frontier.** On cqe, the published leaderboard has the best closed models at
  96–100 %; our best is 52 %. The claim that holds is that a fine-tuned 27B open model
  matches a ~760B open model on this task.
- **Noise**: cqe has 25 problems (one problem = 4 points; differences under ~15 points are
  noise). Each configuration was trained once (one seed).
- **Fair comparison with the teacher**: deepcad and synth come from the same sources as the
  training data, so they favour the fine-tuned models. On the other three the student is
  better on t2cb (8.3 % vs 10.9 % invalid), level on cqe (52 % vs 44 %, within noise; IoU
  0.636 vs 0.572) and level on cadprompt.
- **t2cb** is the public 151-part sample, scored on invalid rate only; the published numbers
  use the full 600-part set and another prompt, so they are not comparable.
- **synth** is saturated (≈ 1.0 for every fine-tuned model) and no longer separates them.

## If the work continued
- **Longer GRPO**: deepcad was still rising at the end for both models.
- **Fewer DeepCAD-style SFT prompts** (conclusion 2): the lever for keeping deepcad and the
  general skills in one model; the mixed SFT run changed only the targets, not this mix.
- **For Qwen4's GRPO**: handling the expert-routing mismatch (e.g. replaying the trainer's
  routing in vLLM), which mixture-of-experts RL work now does.

## TL;DR (for a CV)
> Designed and ran a complete LLM post-training pipeline for text-to-CAD generation on the
> MareNostrum 5 supercomputer: full fine-tuning of a 27-billion-parameter dense model and a
> 35-billion-parameter mixture-of-experts model on 64 NVIDIA H100 GPUs, knowledge distillation
> from a ~760-billion-parameter teacher, and reinforcement learning (GRPO) against a geometric
> verifier. Both resulting models match or beat their teacher on all five text-to-CAD
> benchmarks; the mixture-of-experts one does it computing with only 3B parameters per token.

- Built the end-to-end system: a 146k-example training corpus, a sandboxed geometric
  verifier (IoU, Chamfer distance, dimensional error) used as benchmark scorer, RL reward and
  data filter, five benchmarks tracked live during training, and a setup reproducible across
  two HPC clusters.
- Scaled full-parameter training of 27B and 35B LLMs to 64 H100 GPUs with FSDP2
  (~4,400 GPU-hours), diagnosing and fixing the failures that only appear at that scale,
  including a silent optimizer corruption caught through the live benchmark curves.
- Brought up a model released six days earlier (Qwen4-35B-A3B) on an offline supercomputer:
  pinned pre-release inference and training stacks, a 20.5B-parameter embedding kept frozen
  outside sharded training, checkpoint conversion for the inference engine, and a
  verified-correct RL weight sync, with every stage smoke-tested before the full runs.
- Served a ~760B-parameter teacher on 64 GPUs to generate and geometrically verify 146k CAD
  programs in two hours, then distilled it into the 27B model and refined it with GRPO.
- Results: invalid CAD code cut from 29 % to 8 % (27B) and to 7 % (Qwen4), DeepCAD shape
  accuracy doubled, CADPrompt accuracy +30 % over the base 27B; controlled ablations
  separated the effect of the teacher's code from the effect of the prompt mix, and the
  effects reproduced across both architectures.

Related: [[Training Qwen3.8-27B]] · [[Training Qwen4-35B-A3B]] · [[data.distill]] · [[Reading the report]]
