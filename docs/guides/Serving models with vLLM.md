---
tags: [guide, inference]
aliases: [vLLM setup, multi-node serving, DeepSeek setup, Qwen3.8-27B setup]
---
# Serving models with vLLM

How each model in `configs/models/` is run with [[vLLM]], which setup a new model needs,
and what went wrong before each setup worked. Versions are pinned in `uv.lock`: vLLM 0.33.0,
torch 2.14.0, TRL 1.18.0. Every problem below was found with these versions; newer ones may
fix some of the bugs.

## Pick the setup from the model's size
Count the weights first: bf16 needs 2 bytes per parameter; quantised checkpoints (FP8,
FP4) need about their size on disk. vLLM then wants room for the **KV cache** (the attention
keys and values of every token in flight) on top, so plan on the weights filling at most
~75 % of the GPU memory you give them.

| Model (config) | Weights | Fits on | Setup | Full evaluation, 5 benchmarks |
|---|---|---|---|---|
| Qwen3 0.6B–8B (`qwen3-*.yaml`), our fine-tuned checkpoints | 1.2–16 GB | 1 GPU | in-process (`backend: vllm`) | minutes |
| Qwen3.8-27B (`qwen3.8-27b*.yaml`) | 56 GB | 2× H100 64 GB, or 1× H200 141 GB | in-process, tensor parallel 2 (automatic with `--gpus 2`) | 19.5 min on 2 H100 |
| DeepSeek-V4.1-Flash (`deepseek-v4.1-flash.yaml`) | 510 GB (476 GiB) | 2 nodes × 4 H100 | `vllm serve` across nodes + `backend: openai` | 32 min on 8 H100, startup included |
| Frontier API models (`api-example.yaml`) | — | — | `backend: openai` against the provider | depends on the API |
| GRPO rollouts ([[train.grpo]]) | the model being trained | the training GPU | vLLM inside the trainer (TRL `colocate`) | — |

Two ways of splitting a model over GPUs come up below:
- **Tensor parallel (TP)** splits *every layer* across N GPUs; they exchange partial results
  (an all-reduce) after every layer. Cheap inside a node (NVLink), costlier across nodes.
- **Pipeline parallel (PP)** gives each GPU group a *block of consecutive layers* (a
  "stage"); only activations travel from one stage to the next. Less traffic, but the
  model code has to support being cut, and with DeepSeek-V4.1 it does not (below).

## 1. In-process: `backend: vllm` (one node)
`t2c eval` builds a `vllm.LLM` inside its own process (`VLLMBackend` in [[infer.backends]]),
renders the prompts itself and hands vLLM token ids, so a fine-tuned model sees exactly
its training format. Defaults: `dtype bfloat16`, `max_model_len 8192`,
`gpu_memory_utilization 0.85`, `seed 0`, and `tensor_parallel_size` = every GPU the job
has. Anything under `engine:` in the model config is passed to `vllm.LLM` as is and wins
over the defaults.

```bash
scripts/submit.sh --gpus 1 -- t2c eval --model configs/models/qwen3-8b.yaml
scripts/submit.sh --gpus 2 --name base-q38 -- t2c eval --model configs/models/qwen3.8-27b.yaml   # MareNostrum 5
scripts/submit.sh --gpus 1 --name base-q38 -- t2c eval --model configs/models/qwen3.8-27b.yaml   # nibbler (H200; not tried yet)
```

What a model config may need:

| Setting | When | Example |
|---|---|---|
| `chat_template_kwargs: {enable_thinking: false}` | models that reason before answering by default ([[Qwen3]], Qwen3.8, DeepSeek-V4.1) | every base config; the `-think` variants turn it on |
| larger `sampling.max_tokens` and `engine.max_model_len` | thinking variants: the reasoning comes before the code | `qwen3.8-27b-think.yaml`: 12,288 new tokens, 20,480 context |
| `engine.limit_mm_per_prompt: {image: 0, video: 0}` | vision-language checkpoints used for text only | Qwen3.8-27B: vLLM then reserves no memory for the vision encoder |
| `engine.tensor_parallel_size: N` | to use fewer GPUs than the job has | rarely needed |
| `engine.gpu_memory_utilization` | a GPU shared with something else | lower it; the default takes 85 % |

The first start of a model compiles it (torch.compile and CUDA graphs, ~3 min for
Qwen3.8-27B); the result is cached under `$XDG_CACHE_HOME` (MareNostrum 5:
`/gpfs/scratch/upm106/david/cache`) and later starts skip it.

## 2. Server across nodes: `scripts/serve_multinode.sh` + `backend: openai`
A model that does not fit on one node is served by `vllm serve` on every node of a
multi-node job. The model config uses the `openai` backend and points it at the server.
`t2c eval` then sends chat messages, and the server renders them with the model's chat
template. Script details: [[Scripts and clusters]], section `serve_multinode.sh`.

```bash
scripts/submit.sh --qos acc_debug --nodes 2 --gpus 4 --time 02:00:00 --name base-ds41 -- \
    scripts/serve_multinode.sh deepseek-ai/DeepSeek-V4.1-Flash-1017 \
    --tensor-parallel-size 8 --max-model-len 16384 \
    --model-loader-extra-config '{"enable_multithread_load": true, "num_threads": 4}' \
    -- t2c eval --model configs/models/deepseek-v4.1-flash.yaml
```

The matching model config (`configs/models/deepseek-v4.1-flash.yaml`):
- `backend: openai`, `base_url: http://localhost:8000/v1`, no API key;
- `concurrency: 128`: requests in flight at once, which vLLM batches together;
- `timeout: 1800`, so long generations under load do not fail;
- `chat_template_kwargs` goes inside `params.extra_body`, because it travels in the HTTP
  request (`{enable_thinking: false}`: DeepSeek-V4.1 thinks by default).

**How the job's time is spent** (2026-11-23, MareNostrum 5): 21 min until the server
answers (18 of them reading the weights), then ~10 min for all 5 benchmarks, about 1 s per
prompt. Each GPU holds 48 GB of weights and 6 GB of KV cache, 775k tokens in total, so 47
conversations of the full 16,384 tokens fit at once. vLLM's logs are in
`outputs/slurm/<name>-<jobid>.vllm-node<N>.log`, one per node. The `srun: ... Killed` lines
at the end are the server being stopped after the evaluation, not an error.

**Choosing the layout.** tensor parallel × pipeline parallel must equal the job's GPUs:

| Layout | Traffic between nodes | Status |
|---|---|---|
| `--tensor-parallel-size 8` (TP over both nodes) | an all-reduce per layer over InfiniBand | works for any model; DeepSeek-V4.1 uses it |
| `--tensor-parallel-size 4 --pipeline-parallel-size 2` (TP in a node, one stage per node) | activations once per stage | works with ordinary models (Qwen3-8B, ready in ~4 min); three vLLM bugs with DeepSeek-V4.1 |

Try the pipeline layout first for a new model, and fall back to TP over all GPUs if it
fails. For an evaluation the speed difference does not matter much.

**Loading from a network filesystem.** The default loader reads safetensors through
memory mapping, which on GPFS ran at 0.1–0.2 GB/s per process (a plain sequential read
reaches 1.5 GB/s). `--model-loader-extra-config '{"enable_multithread_load": true,
"num_threads": 4}'` reads with 4 threads per GPU: 18 min instead of 36 for DeepSeek.

## 3. GRPO rollouts: vLLM inside the trainer
TRL starts vLLM inside the training process (`vllm_mode: colocate` in `configs/grpo/*.yaml`),
on the same GPU, with `vllm_gpu_memory_utilization: 0.25` and `vllm_max_model_length:
4096`. After each optimiser step it copies the new weights into vLLM. The other 75 % is
for training; on a 64 GB H100 that is why GRPO needs `per_device_train_batch_size=8
gradient_accumulation_steps=8` (MareNostrum 5 section of [[Scripts and clusters]]).
TRL's `server` mode, which gives generation its own GPU, would be the option for much
larger models.

## Environment settings, and why
Set by the code, so nothing needs exporting by hand:

| Setting | Where | Why |
|---|---|---|
| `VLLM_USE_FLASHINFER_SAMPLER=0` | `configure_vllm_env()`, `serve_multinode.sh` | that sampler compiles CUDA code on first use, which fails on nodes without a CUDA toolkit; PyTorch's sampler is used instead |
| `VLLM_NO_USAGE_STATS=1`, `DO_NOT_TRACK=1` | same | no telemetry from cluster jobs |
| `CUDA_HOME=/usr/local/cuda` when unset | `scripts/env.sh` | kernels compiled at startup (DeepGEMM, HUMMING) need a CUDA ≥ 12.9 toolkit; see attempts 5–6 below |
| `OMP_NUM_THREADS` unset | `serve_multinode.sh` workers | MareNostrum 5 sets it to all 80 cores of the job, for each of the 4 GPU workers |
| `VLLM_HOST_IP` = the hostname's address | `serve_multinode.sh` workers | nodes without a default route (attempt 4) |
| NCCL-only all-reduce when TP spans nodes | `serve_multinode.sh` | startup deadlock (attempt 8) |
| `HUMMING_CACHE_DIR`, `HUMMING_TMP_DIR` in `$TMPDIR` | `serve_multinode.sh` workers | cross-node race on the kernel cache (attempt 9) |

## How the DeepSeek-V4.1 setup was found
DeepSeek-V4.1-Flash took ten test jobs on MareNostrum 5 (2026-11-21 to 23), each in the 2 h
debug queue, each 16 prompts from two benchmarks. Every attempt kept the fixes of the
previous ones.

| # | Layout | What happened | Cause | Fix |
|---|---|---|---|---|
| 1 | 4 nodes, TP 4 × PP 4 | failed while building the model: "Compressed-KV source layers.8.attn not found on this rank; PP splits inside a v4.1 kv-sharing group are not supported" | groups of layers share one compressed KV cache, filled by layers 2, 8, 14 and 20 (layers 20–39 are one group). A stage may only start at one of those layers; 4 stages of 10 layers cut through the groups | 2 nodes, PP 2, split at layer 20 |
| 2 | 2 nodes, TP 4 × PP 2 | loading took 36 min, then nothing for 21 min until the 1 h readiness timeout | loading: memory-mapped reads from GPFS. Hang: the address problem of attempt 4, found only then. Also suspected: `OMP_NUM_THREADS=80` in every worker | unset `OMP_NUM_THREADS`; try a faster loader |
| 3 | same, `--safetensors-load-strategy eager` | the loader crashed: `KeyError: F8_E8M0` | the eager loader cannot read the checkpoint's FP8-exponent scale tensors | `enable_multithread_load` with 4 threads: 12–18 min per node (the first node is slower: it also loads DeepSeek's Engram tables into host memory) |
| 4 | same | weights loaded, then hung | vLLM finds its own IP by opening a route towards 8.8.8.8. Some compute nodes have no default route, so the second node's workers announced `0.0.0.0` and the first node waited for itself. (The earlier Qwen3-8B 2-node test happened to get nodes with a route) | `VLLM_HOST_IP` from `getent ahostsv4 $(hostname)` |
| 5 | same | the first forward pass failed on both nodes, for two different reasons | second node (the stage starting at layer 20): an assertion (`kv_source_layer_id is not None`) in the "bounded replay" fast path for layers 20–39, which assumes the earlier layers are on the same node; vLLM's check that should turn it off uses `>` where `>=` is needed. First node: DeepGEMM compiles kernels at startup and needs `nvcc` ≥ 12.9; with `CUDA_HOME` unset it took the first `nvcc` on `PATH`, CUDA 12.6 from a personal conda env | `--no-swa-bounded-replay`; `CUDA_HOME` set to the CUDA 13 toolkit that pip installs inside `.venv` |
| 6 | same | failed while loading the weights | HUMMING (the MXFP4 expert kernels) compiles with NVRTC, and the `.venv` copy of `libnvrtc` cannot find its companion `libnvrtc-builtins.so.13.0` | `CUDA_HOME=/usr/local/cuda` instead: the system CUDA 13.2 on every compute node, found with a 1-minute job |
| 7 | same | loaded, captured CUDA graphs, sized the KV cache (1.7M tokens), then the second node failed allocating it: `StopIteration` in `allocate_kv_cache` | a third PP bug: when vLLM works out each stage's share of the KV cache groups, it keeps a group that has none of this stage's layers. No option avoids it | give up pipeline parallel: TP 8 over both nodes |
| 8 | 2 nodes, TP 8 | hung while the 8 GPUs set up communication, before loading; failed after the 30 min setup timeout | vLLM 0.33 still sets up its single-node all-reduce paths (torch symmetric memory, FlashInfer all-reduce, custom all-reduce, the fused all-reduce + RMSNorm compile pass) when TP spans nodes; the nodes waited in different collectives | when TP > GPUs per node: `VLLM_ALLREDUCE_USE_SYMM_MEM=0`, `VLLM_ALLREDUCE_USE_FLASHINFER=0`, `--disable-custom-all-reduce`, `--compilation-config.pass_config.fuse_allreduce_rms false` |
| 9 | same | weights loaded, then one node crashed compiling a kernel: "kernel_tmp.cubin -> kernel.cubin: No such file" | HUMMING caches compiled kernels in `~/.humming` (GPFS, shared by both nodes) behind file locks that do not hold across nodes. With TP 8 both nodes build the *same* kernels at the same moment (with PP they had built different ones) | each node compiles into its own directory in `$TMPDIR` (~1–2 min per job) |
| 10 | same | **works**: ready after 23 min, then ~1 s per prompt | | the full evaluation ran the next job |

Three more things learned along the way:
- **Read every node's log.** The failure was often on the second node while the first
  only showed a timeout. `serve_multinode.sh` writes one log per node and prints the first node's last
  lines if the server dies before it is ready.
- **For a silent hang, dump the stacks.** Python's `faulthandler.dump_traceback_later`,
  turned on in every vLLM process through a temporary `sitecustomize.py` on `PYTHONPATH`,
  showed where each process waited (py-spy could not be installed there).
- **Test vLLM options in a short job, not on the login node.** Importing vLLM on
  MareNostrum 5's login node took so long that the node killed it after 14 min.

## Adding a new model
1. Size it (table at the top) and check that vLLM 0.33 supports its architecture (the
   model card usually says which vLLM version it needs).
2. Download it on a node with internet (MareNostrum 5: a transfer node through the tunnel,
   `HF_HUB_OFFLINE=0 hf download <id>`; see [[Scripts and clusters]]).
3. Copy the closest config in `configs/models/`: thinking off, text-only limits for a
   vision-language checkpoint, the `openai` backend if it needs more than one node.
4. Run a short test first: `t2c eval --model <config> --bench cqe synth --limit 16` in the
   debug queue. Runs with `--limit` are marked partial and kept out of the report.
5. Then the full `t2c eval`, and `t2c report` ([[Reading the report]]).

Related: [[vLLM]] · [[infer.backends]] · [[Configs]] · [[Scripts and clusters]] · [[Slurm]]
