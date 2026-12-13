---
tags: [guide]
aliases: [scripts, Slurm usage, Second cluster]
---
# Scripts and clusters

Shell scripts in `scripts/` that make the same commands work on any cluster. Background:
[[Slurm]], [[Reproducible environments]].

## `scripts/bootstrap.sh` — create the environment (once per cluster)
1. Installs a pinned version of **uv** into `~/.local/bin` (your shell profile is not touched).
2. `uv sync --frozen --extra gpu --extra dev`: creates `.venv/` with *exactly* the package
   versions in `uv.lock` and uv's own standalone Python 3.12 (`python-preference =
   "only-managed"` in `pyproject.toml`), so both clusters run identical software.
   `--cpu` skips the GPU packages.
3. Runs `t2c doctor`.

## `scripts/env.sh` — source it in every shell and job
`source scripts/env.sh`:
- picks a **cluster profile** from `configs/clusters/`: the one named by `T2C_CLUSTER`, or
  the one whose `# T2C_HOST_PATTERN=` regex matches `hostname -f`;
- exports `T2C_DATA_DIR`, `T2C_OUTPUT_DIR`, `T2C_RESULTS_DIR` (defaults under the repo; see [[paths]]);
- activates `.venv`, so `t2c` is on the `PATH`.

## `configs/clusters/<name>.env` — what differs between clusters
| Variable | Example | Meaning |
|---|---|---|
| `T2C_SLURM_PARTITION` | `gpu` | partition |
| `T2C_SLURM_ACCOUNT` | (empty) | account, if the cluster uses them |
| `T2C_SLURM_QOS` | `acc_ehpc` | default QoS (`submit.sh --qos` overrides it) |
| `T2C_SLURM_EXTRA` | `--exclusive` | any extra `sbatch` flags |
| `T2C_GPU_FLAG` | `--gres=gpu:%d` | how this cluster asks for N GPUs |
| `T2C_CPUS_PER_GPU`, `T2C_MEM_PER_GPU_GB` | 24, 120 | default resources per GPU (memory 0 = never pass `--mem`) |
| `T2C_DATA_DIR`, `T2C_OUTPUT_DIR`, `HF_HOME` | `/scratch/$USER/…` | big storage |
| `HF_HUB_OFFLINE=1` | | for compute nodes without internet |

The profiles are tracked in git, so a clone on any cluster already has all of them.

`TEMPLATE.env.example` is the starting point for a new cluster.

## `scripts/submit.sh` — run any command as a Slurm job
```bash
scripts/submit.sh [--nodes N] [--gpus N] [--cpus N] [--mem GB] [--time D-HH:MM:SS] [--name NAME]
                  [--qos QOS] [--account ACCOUNT] [--after JOBID] -- <command …>
```
It builds the `sbatch` flags from the profile (CPU and memory default to *per-GPU values ×
GPUs*), writes the log to `outputs/slurm/<name>-<jobid>.out` and submits
`scripts/slurm/job.sbatch`, which sources `env.sh`, sets `T2C_CAD_WORKERS` from the
allocated cores and runs the command. `--after` chains jobs (`--dependency=afterok`), so a
whole pipeline can be queued at once:

```bash
sft=$(scripts/submit.sh --gpus 1 --name sft -- t2c train sft configs/sft/qwen3-1.7b.yaml | awk '{print $4}')
scripts/submit.sh --gpus 1 --after $sft --name eval -- t2c eval --model outputs/train/sft-qwen3-1.7b-v1/final
```

**CPU cores matter**: every evaluation and every GRPO step runs CadQuery scripts on the
CPU, one process per core. Ask for 48+ cores per GPU for GRPO.

## `scripts/eval_checkpoints.sh` — progress curve of a training run
Runs `t2c eval` on every `checkpoint-*` of a run and on `final`, so the report gets a
"Training runs" table. Extra arguments go to `t2c eval` (e.g. `--bench cqe deepcad`).

## `scripts/smoke_test.sh` — does this cluster work end to end?
One GPU job (~30 min): `t2c doctor`, the unit tests, a vLLM evaluation of two benchmarks
(16 samples each), 20 SFT steps and 4 GRPO steps with the real 1.7B configs, and a summary
with the peak GPU memory of each stage. A training stage that runs out of memory is retried
with half the per-device batch and twice the accumulation, so the summary also tells you
which batch size fits the GPU. Nothing is recorded in `results/`.

```bash
scripts/submit.sh --gpus 1 --cpus 40 --time 01:30:00 --name smoke -- scripts/smoke_test.sh
```

## `scripts/serve_multinode.sh` — one model across several nodes
For models bigger than a node. Inside a multi-node job it starts `vllm serve` on every node
(`--nnodes/--node-rank`, the others `--headless`), waits until the API answers on the first
node, runs your command there, then stops the server. The model config points the `openai`
backend at `http://localhost:8000/v1` (example: `configs/models/deepseek-v4.1-flash.yaml`).

```bash
scripts/submit.sh --nodes 2 --gpus 4 --time 02:00:00 --name base-ds41 -- \
    scripts/serve_multinode.sh deepseek-ai/DeepSeek-V4.1-Flash-1017 \
    --tensor-parallel-size 8 --max-model-len 16384 \
    --model-loader-extra-config '{"enable_multithread_load": true, "num_threads": 4}' \
    -- t2c eval --model configs/models/deepseek-v4.1-flash.yaml
```

tensor-parallel × pipeline-parallel must equal the job's GPUs. Two layouts:
- **Tensor parallel over all GPUs** (`--tensor-parallel-size 8` on 2 nodes): every GPU holds a
  slice of every layer; the all-reduces between nodes go over InfiniBand. Works for any
  model; what DeepSeek-V4.1 uses (ready after 23 min, then ~1 s per prompt).
- **Tensor parallel inside a node, pipeline stages across nodes** (`--tensor-parallel-size 4
  --pipeline-parallel-size 2`): less traffic between nodes, fine for ordinary models (tested
  with Qwen3-8B), but vLLM 0.33 has three bugs with DeepSeek-V4.1 in this layout (listed in its
  model config).

On a network filesystem, load big checkpoints with several threads per GPU
(`enable_multithread_load` above): the default memory-mapped loading read DeepSeek's 476 GB from
GPFS in 36 min, 4 threads in 18 min.

What the script handles on its own, all found on MareNostrum 5:
- It unsets `OMP_NUM_THREADS`, which some clusters set to all cores of the job (every GPU
  worker would use all of them); vLLM then splits the cores itself.
- It sets `VLLM_HOST_IP` to the address of the node's hostname. vLLM otherwise finds its
  address by routing towards 8.8.8.8, which fails on nodes without internet; the other nodes'
  workers then advertise `0.0.0.0` and the server hangs right after loading the weights.
- When tensor parallel spans nodes it restricts vLLM to NCCL all-reduce
  (`VLLM_ALLREDUCE_USE_SYMM_MEM=0`, `VLLM_ALLREDUCE_USE_FLASHINFER=0`,
  `--disable-custom-all-reduce`, no fused all-reduce+RMSNorm pass). vLLM 0.33 otherwise sets up
  its single-node all-reduce paths too, and the nodes deadlock during startup.
- It gives each node its own HUMMING kernel cache (`HUMMING_CACHE_DIR` in the job's local
  temporary storage). HUMMING builds DeepSeek's FP4 expert kernels at startup in `~/.humming`,
  whose file locks do not work across nodes: two nodes building the same kernel crash.

How each model is set up, and the ten attempts it took to get DeepSeek-V4.1 running:
[[Serving models with vLLM]].

## `scripts/train_multinode.sh` — fine-tune one model across several nodes
For models too big for one GPU (Qwen3.8-27B). Inside a multi-node job it runs `torchrun` on
every node but the last (one process per GPU, FSDP as configured in the config's
`train:`/`grpo:` block) and `t2c train watch` on the last one, which scores each model
export on the benchmarks while training goes on ([[train.export]], [[train.watch]]).

```bash
scripts/submit.sh --nodes 17 --gpus 4 --time 3-00:00:00 --name sft-q38 -- \
    scripts/train_multinode.sh sft configs/sft/qwen3.8-27b.yaml [key=value …]
```

- `T2C_EVAL_NODES=0` trains on every node, without the scoring node.
- Logs: `outputs/slurm/<name>-<id>.train-node<N>.log` (node 0 has the progress bar and the
  losses), `.watch.log`, and once a minute per node `.gpu-node<N>.csv` (GPU memory and
  load) and `.mem-node<N>.log` (host memory).
- Same environment fixes as `serve_multinode.sh` (`OMP_NUM_THREADS` per process,
  `VLLM_HOST_IP` for GRPO's vLLM engines).
- If training fails, the scorer still scores what was exported, then stops. A job that hits
  its time limit is resubmitted unchanged: `resume_from_checkpoint: auto` continues from
  the newest checkpoint and the scorer skips what it already scored.

## `scripts/distill_multinode.sh` — teacher answers on many nodes
Splits the job into pairs of nodes, starts a DeepSeek-V4.1-Flash server on each pair
(`serve_multinode.sh` with `T2C_SERVE_HOSTS`), runs `t2c data distill --shard i/n` against
each, and merges the shards when all of them finished ([[data.distill]]). 16 nodes = 8
servers answered the 146k `sft/v1` prompts in about 2 h (2026-11-28). Resubmitting with the
same node count continues unfinished shards.

## `scripts/pipelines/` — stages that share one allocation
Jobs on MareNostrum 5's `acc_ehpc` wait days to start, so consecutive stages run in one job:
`qwen3.8-27b-sft-grpo.sh` (SFT, then GRPO from it) and `qwen3.8-27b-distill.sh`
(distillation data, SFT on it, then the control run on the same prompts), and
`qwen3.8-27b-distill-mix.sh` (builds the mixed set if missing, then SFT on it). Each skips a stage whose output already exists, so a
resubmitted job picks up where the last one stopped. See [[Training Qwen3.8-27B]].

## `scripts/tunnel_proxy.py` — internet for a cluster without it
A tiny HTTPS proxy (standard library only) that runs on a machine *with* internet; `ssh -R`
makes it reachable from the cluster. It only relays connections to an allowlist (PyPI,
GitHub releases, astral.sh, Hugging Face), because the forwarded port can be used by anyone
logged into the same node. Used for `bootstrap.sh`, `hf download` and `git pull`; jobs never
need it.

## Setting up the second cluster
1. `git clone` + `scripts/bootstrap.sh`.
2. Copy `configs/clusters/TEMPLATE.env.example` to `configs/clusters/<name>.env`, fill in
   partition, account, GPU flag, storage, `T2C_HOST_PATTERN`.
3. `t2c data download`, `t2c data prepare`, `t2c data synth`, `t2c bench prepare`,
   `t2c data build …` — sources are pinned and everything is seeded, so the result is
   identical (compare the `sha1` in `data/bench/*/info.json`).
4. Results travel through git: `results/runs/*/summary.json` is committed; per-sample
   files stay local.

## MareNostrum 5 (`configs/clusters/marenostrum5.env`)
What is different there, and how it was set up (2026-11-21).

| | |
|---|---|
| nodes | 4× H100 **64 GB**, 80 cores, 512 GB RAM per node |
| where to run what | `alogin1/alogin2.bsc.es`: submit jobs. `transfer1-4.bsc.es` (the `marenostrum` SSH alias): move data, downloads through the tunnel; it cannot submit GPU jobs and lacks `libGL`, so CadQuery does not import there |
| internet | none, on any node |
| accounts / QoS | `ehpc1040`: `acc_debug` (2 h, one job per user, starts soonest; for tests), `acc_ehpc` (3 days, the default; can wait days to start). `upm106`: `acc_resc` (1 day) |
| resources | ≥ 20 cores per GPU (the profile asks for exactly 20); `--mem` is rejected, memory comes at 8 GB per core |
| storage | `$HOME` has an 80 GB quota, so every cache (uv, Hugging Face, Triton, vLLM) lives in `/gpfs/scratch/upm106/david/cache` |
| sandbox | user namespaces are disabled, so generated code runs *without* network isolation (`t2c doctor` says so); the nodes have no internet anyway, and the static check, resource limits and timeouts still apply |
| stack limit | `ulimit -s` is 2 GB (nibbler: 8 MB); this deadlocked the CAD verifier until the zygote started lowering it (see [[cad.sandbox]]) |
| environment | the BSC environment exports `OMP_NUM_THREADS` = all cores of the job, and `CUDA_HOME` is unset while an old `nvcc` (CUDA 12.6, from a personal conda env) comes first on `PATH`; `scripts/env.sh` sets `CUDA_HOME=/usr/local/cuda` (CUDA 13.2 on every node, driver 595) when it is unset, and `serve_multinode.sh` unsets `OMP_NUM_THREADS` for vLLM |
| networking | some compute nodes have no default route, so vLLM cannot find its own IP (it routes towards 8.8.8.8); `serve_multinode.sh` sets `VLLM_HOST_IP` from the hostname |

**What fits on one H100 64 GB** (`scripts/smoke_test.sh`, 2026-11-21; nibbler's H200 has 141 GB):

| Stage, Qwen3-1.7B | Setting | Peak memory |
|---|---|---|
| vLLM evaluation | as configured | 55 GB (vLLM takes 85 % by design) |
| SFT | as configured (batch 32) | 59.7 GB, longest batch included |
| GRPO | as configured (batch 64) | out of memory |
| GRPO | batch 16 × 4 accumulation | 60 GB over 6 steps (too close for a long run) |
| GRPO | **batch 8 × 8 accumulation** | less than the above; use this |

The GRPO settings only split the same 64 completions (8 prompts × 8) into smaller pieces,
so the recipe is unchanged; most of the memory goes to the logits (32 completions ×
~1,500 tokens × 152k vocabulary ≈ 29 GB). Qwen3.8-27B (56 GB) evaluates on 2 GPUs;
the first start compiles for ~3 min (cached afterwards).

Typical commands (from `alogin1`, after `source scripts/env.sh`):

```bash
scripts/submit.sh --qos acc_debug --gpus 2 --time 02:00:00 --name base-q38 -- t2c eval --model configs/models/qwen3.8-27b.yaml
scripts/submit.sh --gpus 1 --time 1-00:00:00 --name sft -- t2c train sft configs/sft/qwen3-1.7b.yaml   # acc_ehpc
scripts/submit.sh --gpus 1 --cpus 40 --time 1-00:00:00 --name grpo -- t2c train grpo configs/grpo/qwen3-1.7b.yaml \
    grpo.per_device_train_batch_size=8 grpo.gradient_accumulation_steps=8
```

### How it was set up
Nothing needed internet except three downloads, all made on `transfer1` through the tunnel:

```bash
# on nibbler (two terminals, or background them)
python3 scripts/tunnel_proxy.py 18457
ssh -N -R 127.0.0.1:41873:127.0.0.1:18457 marenostrum

# on transfer1 (or alogin1: see below)
export HTTPS_PROXY=http://127.0.0.1:41873 https_proxy=http://127.0.0.1:41873
cd /gpfs/scratch/upm106/david/text2cad
scripts/bootstrap.sh                                  # uv + Python 3.12.16 + every package in uv.lock
source scripts/env.sh
HF_HUB_OFFLINE=0 hf download Qwen/Qwen3.8-27B         # one per model
```

**Updating the environment through the tunnel** (2026-12-09, for Qwen4): run it on `alogin1`
(`ssh -R` works there too; logging into `transfer1` sometimes took many minutes), with a long
network timeout and few parallel downloads — uv's defaults (30 s, 50 downloads at once) choke
the single tunnel, and the first attempt failed after two hours on a 2.5 MB package:

```bash
export UV_HTTP_TIMEOUT=600 UV_CONCURRENT_DOWNLOADS=4
uv sync --frozen --extra gpu --extra dev
```

The proxy's allowlist includes `wheels.vllm.ai` (vLLM nightly builds) and
`download.pytorch.org`. uv downloads everything before it installs anything, so a failed
download leaves `.venv` as it was.

- **Data** was not rebuilt: `data/` was copied from nibbler with `rsync` and checked file by file with SHA-256 (12,375 files,
  identical). Rebuilding works too (`t2c data download` through the tunnel, the rest as a
  CPU job), it just costs CPU hours for the same bytes.
- **Models**: Qwen3-0.6B/1.7B (smoke test, SFT) at the *same revisions* as on nibbler
  (`hf download --revision <sha>`; a `refs/main` file pointing at that revision was then
  written by hand, because offline loading asks for `main`); Qwen3.8-27B and
  DeepSeek-V4.1-Flash-1017 at their latest revision. Qwen3-4B/8B/14B/32B were downloaded
  too and deleted unused on 2026-11-23 (`hf cache rm model/Qwen/Qwen3-8B`).
- **Checkpoints**: `outputs/train/{sft,grpo}-qwen3-1.7b-v1/final` (+ configs, metadata,
  TensorBoard logs) copied and hash-checked, so GRPO can start from the SFT model there.

### Getting results back
`results/` on MareNostrum is a separate copy. Either `rsync -a marenostrum:/gpfs/scratch/upm106/david/text2cad/results/ results/`
on nibbler (summaries and samples merge: every run has its own directory), or commit on
MareNostrum and `git push` through the tunnel (needs GitHub credentials there).
