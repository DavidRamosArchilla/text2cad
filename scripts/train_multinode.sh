#!/bin/bash
# Fine-tune with FSDP over several nodes of a Slurm job, and score the model on the benchmarks
# while it trains on one extra node. For models too big for one GPU (configs/sft/qwen3.8-27b.yaml).
#
#   scripts/submit.sh --nodes 9 --gpus 4 --time 3-00:00:00 --name sft-q38 -- \
#       scripts/train_multinode.sh sft configs/sft/qwen3.8-27b.yaml [key=value ...]
#
# All nodes but the last train: torchrun, one process per GPU, FSDP as configured under the
# config's `train` (or `grpo`) block. The last node runs `t2c train watch` (T2C_EVAL_NODES=0:
# none): it evaluates each model export the training writes (eval_during_training.mode:
# sidecar) with vLLM and logs one headline metric per benchmark to <run>/runs/bench
# (TensorBoard) and <run>/bench_log.jsonl. Logs: outputs/slurm/<name>-<id>.train-node<N>.log
# and .watch.log. A job that hits its time limit is resubmitted unchanged: with
# `resume_from_checkpoint: auto` training continues from the newest checkpoint and the
# watcher skips what it already scored.
set -euo pipefail

if [ "${1:-}" = "--node-worker" ]; then   # one training node, started by srun below
    # torchrun keeps an inherited OMP_NUM_THREADS for every process (MareNostrum 5 exports one
    # thread per core of the job): give each GPU process its share of the cores instead.
    export OMP_NUM_THREADS=$(( ${SLURM_CPUS_PER_TASK:-4} / T2C_GPUS_PER_NODE ))
    # GRPO runs vLLM inside the training processes: give it this node's address (nodes without a
    # default route make vLLM's own lookup fail; see scripts/serve_multinode.sh).
    VLLM_HOST_IP="$(getent ahostsv4 "$(hostname)" | awk '{print $1; exit}')" && export VLLM_HOST_IP
    eval "train_args=($T2C_TRAIN_ARGS)"
    # GPU memory and load once a minute, per node: the first thing to look at when tuning batch sizes.
    nvidia-smi --query-gpu=timestamp,index,memory.used,utilization.gpu --format=csv,noheader -l 60 \
        >> "$T2C_TRAIN_LOG.gpu-node$SLURM_PROCID.csv" 2>/dev/null &
    # Host memory too: loading a large model is where a node runs out of RAM.
    (while sleep 60; do echo "$(date +%FT%T) $(free -g | awk '/^Mem/ {print "used_gb=" $3, "available_gb=" $7}')"; done) \
        >> "$T2C_TRAIN_LOG.mem-node$SLURM_PROCID.log" 2>/dev/null &
    set +e
    torchrun --nnodes="$T2C_TRAIN_NODES" --nproc-per-node="$T2C_GPUS_PER_NODE" \
        --node-rank="$SLURM_PROCID" --master-addr="$T2C_TRAIN_HEAD" --master-port="$T2C_TRAIN_PORT" \
        -m t2c.cli train "${train_args[@]}"
    rc=$?
    kill %1 %2 2>/dev/null
    exit $rc
fi
if [ "${1:-}" = "--watch-worker" ]; then  # the evaluation node
    unset OMP_NUM_THREADS
    # vLLM finds its own address by routing towards 8.8.8.8, which fails on nodes without a
    # default route (see scripts/serve_multinode.sh).
    VLLM_HOST_IP="$(getent ahostsv4 "$(hostname)" | awk '{print $1; exit}')" && export VLLM_HOST_IP
    eval "watch_args=($T2C_WATCH_ARGS)"
    exec t2c train watch "${watch_args[@]}"
fi

[ -n "${SLURM_JOB_ID:-}" ] || { echo "run inside a Slurm job (scripts/submit.sh ... -- $0 ...)" >&2; exit 2; }
[ $# -ge 2 ] || { sed -n '2,17p' "$0" >&2; exit 2; }
stage="$1"; config="$2"; shift 2

nnodes="${SLURM_JOB_NUM_NODES:-1}"
eval_nodes="${T2C_EVAL_NODES:-1}"
train_nodes=$(( nnodes - eval_nodes ))
[ "$train_nodes" -ge 1 ] || { echo "need at least $(( eval_nodes + 1 )) nodes (T2C_EVAL_NODES=$eval_nodes)" >&2; exit 2; }
mapfile -t hosts < <(scontrol show hostnames "$SLURM_JOB_NODELIST")
train_hosts="$(IFS=,; echo "${hosts[*]:0:$train_nodes}")"
gpus_per_node="$(nvidia-smi -L | wc -l)"
gpu_flag="$(printf -- "${T2C_GPU_FLAG:---gres=gpu:%d}" "$gpus_per_node")"
run="$(python -c 'import sys; from t2c.train import common; print(common.run_dir(common.load_config(sys.argv[1], sys.argv[2:])))' "$config" "$@")"
rm -f "$run/WATCH_STOP"

export T2C_TRAIN_NODES="$train_nodes" T2C_GPUS_PER_NODE="$gpus_per_node" T2C_TRAIN_HEAD="${hosts[0]}"
export T2C_TRAIN_PORT="${T2C_TRAIN_PORT:-29500}"
export T2C_TRAIN_ARGS; T2C_TRAIN_ARGS="$(printf '%q ' "$stage" "$config" "$@")"
export T2C_WATCH_ARGS; T2C_WATCH_ARGS="$(printf '%q ' "$config" "$@")"
log="$T2C_OUTPUT_DIR/slurm/${SLURM_JOB_NAME:-train}-$SLURM_JOB_ID"
export T2C_TRAIN_LOG="$log"
echo "[train] $stage $config on $train_nodes node(s) x $gpus_per_node GPU(s) (${train_hosts}); run $run"
echo "[train] logs ${log}.train-node<N>.log, GPU memory ${log}.gpu-node<N>.csv"

watcher=""
if [ "$eval_nodes" -gt 0 ]; then
    echo "[train] benchmark scoring on ${hosts[-1]}: ${log}.watch.log"
    srun --overlap --nodes=1 --ntasks=1 -w "${hosts[-1]}" --cpus-per-task="${SLURM_CPUS_PER_TASK:-1}" "$gpu_flag" \
        --output="${log}.watch.log" "$0" --watch-worker &
    watcher=$!
fi

set +e
srun --overlap --nodes="$train_nodes" --ntasks="$train_nodes" --ntasks-per-node=1 -w "$train_hosts" \
    --kill-on-bad-exit=1 --cpus-per-task="${SLURM_CPUS_PER_TASK:-1}" "$gpu_flag" \
    --output="${log}.train-node%t.log" "$0" --node-worker
rc=$?
set -e
echo "[train] training finished with exit code $rc"

if [ -n "$watcher" ]; then
    if [ "$rc" -ne 0 ]; then
        touch "$run/WATCH_STOP"   # no final model is coming: score what is exported, then stop
    fi
    echo "[train] waiting for the benchmark scoring to finish"
    wait "$watcher" || echo "[train] benchmark scoring exited with an error (see ${log}.watch.log)"
fi
exit "$rc"
