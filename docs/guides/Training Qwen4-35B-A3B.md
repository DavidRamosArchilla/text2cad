---
tags: [guide, training]
aliases: [Qwen4 training, Qwen4-35B-A3B, MoE training]
---
# Training Qwen4-35B-A3B

Qwen4-35B-A3B (released 2026-12-03): a mixture-of-experts model, 35B parameters of which 3B are
used per token, plus a 20.5B **n-gram table** and a 2B MTP head. Same pipeline as
[[Training Qwen3.8-27B]] (FSDP2 on 16 nodes + 1 scoring node, MareNostrum 5); this note lists
what is different. Code: [[train.qwen4]].

## The runs
| Method | Run | Data | Starts from |
|---|---|---|---|
| SFT | `sft-qwen4-35b-a3b-v1` | `sft/v1` | Qwen4-35B-A3B |
| Distillation | `sft-qwen4-35b-a3b-distill-v1` | `sft/distill-ds41-v1` (DeepSeek's verified answers, reused from the 27B runs) | Qwen4-35B-A3B |
| GRPO from distillation | `grpo-qwen4-35b-a3b-distill-v1` | `rl/v1`, **600 steps** (27B: 300), scored every 50 | the distillation model |

GRPO starts from the distillation model because that gave the best 27B model
([[Results and conclusions]]). Two jobs of 17 nodes:

```bash
scripts/submit.sh --nodes 17 --gpus 4 --time 3-00:00:00 --name q4-sft     -- scripts/pipelines/qwen4-35b-a3b-sft.sh
scripts/submit.sh --nodes 17 --gpus 4 --time 3-00:00:00 --name q4-distill -- scripts/pipelines/qwen4-35b-a3b-distill-grpo.sh
```

## Results (2026-12-13)
| Model | t2cb IR ↓ | cqe pass ↑ | cadprompt IoU ↑ | deepcad IoU ↑ | synth IoU ↑ |
|---|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B, untrained | 11.6 % | 44 % | 0.337 | 0.279 | 0.864 |
| SFT | 11.3 % | 20 % | 0.222 | **0.632** | **1.000** |
| Distillation | 14.9 % | **52 %** | **0.350** | 0.313 | 0.996 |
| **Distillation, then GRPO** | **7.3 %** | 48 % | 0.338 | 0.372 | 0.997 |
| Qwen3.8-27B, distillation then GRPO | 8.3 % | 52 % | 0.336 | 0.415 | 0.997 |

The same patterns as the 27B (SFT wins deepcad and loses the general prompts; distillation
keeps them), and GRPO from the distillation model gives the fewest invalid outputs of any
model but improves deepcad more slowly than on the 27B. Discussion: [[Results and conclusions]];
curves: `results/figures/qwen4-sft-vs-distillation.png`, `results/figures/grpo-qwen4-vs-27b.png`.

| Run | Training time | Step time | Job |
|---|---:|---:|---|
| SFT, 2,276 steps | 17.2 h | 27 s | 49929526 (17 nodes, 17.5 h) |
| Distillation, 618 steps | 3.7 h | 21 s | 49929527 (17 nodes, 9.5 h with GRPO) |
| GRPO, 600 steps | 5.0 h | 30 s | (same job) |

The smoke test's 31.5 s/step on 16 GPUs suggested ~8 s on 64; it was 27 s. Not profiled; the
likely cause is work that does not shrink with more GPUs (FSDP gathers all 35B parameters
for every micro-batch; transformers' PyTorch fallback for the linear-attention layers, with
`USE_HUB_KERNELS=NO`). Profiling one step would be the first thing to do before another run.

## The untrained model is already strong
| Model | t2cb IR ↓ | cqe pass ↑ | cadprompt IoU ↑ | deepcad IoU ↑ | synth IoU ↑ |
|---|---:|---:|---:|---:|---:|
| Qwen3.8-27B, untrained | 29.1 % | 44 % | 0.259 | 0.197 | 0.565 |
| DeepSeek-V4.1-Flash (the teacher) | 10.9 % | 44 % | 0.341 | 0.234 | 0.873 |
| Qwen4-35B-A3B, untrained | 11.6 % | 44 % | 0.337 | 0.279 | 0.864 |

It already matches the teacher, so distillation can add less on cadprompt and cqe than it did
for the 27B; it should still teach the dataset's conventions before GRPO.

## What is different from the 27B
- **Software**: transformers 5.27, TRL 1.20 and a **vLLM nightly** (Qwen4 needs vLLM ≥ 0.36,
  not released yet), pinned by URL in `pyproject.toml`. torch stays 2.14.
- **N-gram table**: frozen and memory-mapped from the checkpoint, outside FSDP (one 41 GB
  tensor cannot be gathered onto a 64 GB GPU). The 35B other weights, every expert included,
  are trained.
- **Saved models** use the released checkpoint's layout (vLLM knows only that one); the n-gram
  files are hard-linked, the vision encoder and MTP head copied.
- **Tokenizer**: the standard one in `tokenizer-compat/` (same token ids on our prompts as Qwen's
  remote-code tokenizer, and a correct end of answer).
- **vLLM**: text only (`language_model_only`), and on MareNostrum the Triton MoE kernels
  (`T2C_VLLM_MOE_BACKEND=triton`).

## Smoke tests (2026-12-09, `acc_debug`)
| Test | Result |
|---|---|
| Base model, all benchmarks (1 node) | table above; vLLM loads in ~6 min (114 GB from GPFS), generation fast (77 s for t2cb) |
| SFT, 12 steps on 16 GPUs | 31.5 s/step (8 micro-batches per GPU; ~8 s expected on 64 GPUs), peak 47.8 GB GPU; checkpoint (392 GB) and export (29 s) work; cqe 36 % → 64 % after 12 steps |
| GRPO, 6 steps on 16 GPUs | works end to end (vLLM in the training processes, weight sync, checkpoint, export); 33–41 s/step; reward 0.56–0.77 |

**vLLM and the trainer agree less than for the 27B** (TRL's importance-sampling ratio 0.86
on average vs 1.00; largest |Δ log p| 0.98 vs 0.39). A direct comparison on base Qwen4
(48 vLLM samples, 14,677 tokens, log-probs recomputed with transformers) found **no bug**:

| transformers run | mean Δ log p | mean \|Δ\| | max \|Δ\| | tokens with \|Δ\| > 0.5 |
|---|---:|---:|---:|---:|
| one sequence at a time | −0.008 | 0.043 | 4.4 | 1.6 % |
| left-padded batch, as TRL does | −0.008 | 0.044 | 5.0 | 1.8 % |

Padding changes nothing; the difference is a tail of tokens on which the two implementations
disagree strongly, the usual mixture-of-experts effect (a token routed to different experts).
TRL's importance-sampling correction down-weights those tokens, so GRPO is correct but may
learn more slowly; the benchmark curve shows whether it helps.

## What had to be fixed first
| Symptom | Cause | Fix |
|---|---|---|
| Environment update hung for 2 h, then failed | uv's 30 s network timeout and 50 parallel downloads through the single tunnel; slow logins on `transfer1` | run on `alogin1` with `UV_HTTP_TIMEOUT=600 UV_CONCURRENT_DOWNLOADS=4` ([[Scripts and clusters]]) |
| vLLM died at start-up: "Download failed" | its default MoE kernels on H100 (FlashInfer CuTe-DSL) download precompiled code from NVIDIA at first use | `T2C_VLLM_MOE_BACKEND=triton` in the MareNostrum profile |
| Training died at the first step: `kernels-community/fla` not in the cache | transformers ≥ 5.26 fetches Hub kernels when a model trains, whenever the `kernels` package is installed | `USE_HUB_KERNELS=NO` in both cluster profiles: transformers' own PyTorch code, as for the 27B |
| GRPO died at start: empty repo id | on ranks that build the model without reading weights, TRL's vLLM engine reads `model.name_or_path`, which transformers 5.27 copies from the config when the model is built | `common.load_model` sets it too (tested) |
| (warning only) "Error parsing config for …/tokenizer-compat", "qwen4 tokenizer mode requires native chat encoding" | vLLM's own Qwen4 tokenizer mode probing the tokenizer folder and warming up its chat renderer, which we do not use (we pass token ids) | none needed |

Related: [[Training Qwen3.8-27B]] · [[train.qwen4]] · [[Serving models with vLLM]]
