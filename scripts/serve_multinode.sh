#!/bin/bash
# Serve one model with vLLM across every node of this Slurm job, run a command against its
# OpenAI-compatible API on the first node, then stop the server. For models too big for one
# node (configs/models/deepseek-v4.1-flash.yaml); works on a single node too.
#
#   scripts/submit.sh --nodes 2 --gpus 4 --time 02:00:00 --name base-ds41 -- \
#       scripts/serve_multinode.sh <model> [vllm serve options ...] -- <command ...>
#
# The vLLM options must make tensor-parallel x pipeline-parallel = all GPUs of the job, e.g.
# 2 nodes x 4 GPUs: --tensor-parallel-size 8, or --tensor-parallel-size 4
# --pipeline-parallel-size 2 (tensor parallel inside a node, pipeline stages across nodes;
# less traffic between nodes, but not every model supports it). The server listens on
# localhost:$T2C_SERVE_PORT (default 8000) of the first node; vLLM's logs go to
# outputs/slurm/<job>-<id>.vllm-node<N>.log. T2C_SERVE_HOSTS=<host,host,...> serves on those
# nodes of the job only and runs the command on the first of them (scripts/distill_multinode.sh
# runs several servers side by side this way; T2C_SERVE_TAG keeps their logs apart). Tested on MareNostrum 5: Qwen3-8B with TP 4 x PP 2
# (2026-11-21, ready in ~4 min) and DeepSeek-V4.1-Flash with TP 8 (2026-11-23, ready in 23 min,
# configs/models/deepseek-v4.1-flash.yaml). The "srun: ... Killed" lines at the end are the
# server being stopped after the command finished.
set -euo pipefail

if [ "${1:-}" = "--node-worker" ]; then   # one node's share, started by srun below
    eval "serve_args=($T2C_SERVE_ARGS)"
    rank="${SLURM_PROCID:?}"   # one task per node; task 0 runs on the first (head) node
    extra=(); [ "$rank" -gt 0 ] && extra=(--headless)   # only the first node runs the API server
    # Some clusters export OMP_NUM_THREADS=<all cores of the job> (MareNostrum 5: 80), which every
    # GPU worker would then use; unset, vLLM splits the cores between workers and serves with 1.
    unset OMP_NUM_THREADS
    # vLLM finds its own address by routing towards 8.8.8.8. On nodes without a default route (no
    # internet) that fails, the other nodes' workers advertise 0.0.0.0 and the first node waits
    # for them forever. Use the address the node's hostname resolves to instead.
    if [ -z "${VLLM_HOST_IP:-}" ]; then
        VLLM_HOST_IP="$(getent ahostsv4 "$(hostname)" | awk '{print $1; exit}')"
        [ -n "$VLLM_HOST_IP" ] && export VLLM_HOST_IP || unset VLLM_HOST_IP
    fi
    # HUMMING (vLLM's MXFP4 MoE kernels, e.g. DeepSeek-V4.1) compiles kernels into ~/.humming, and
    # its file locks do not hold across nodes: two nodes building the same kernel break each other
    # ("kernel_tmp.cubin -> kernel.cubin: No such file"). Each node builds its own, in job-local
    # temporary storage (~1-2 min for DeepSeek).
    if [ -z "${HUMMING_CACHE_DIR:-}" ]; then
        export HUMMING_CACHE_DIR="${TMPDIR:-/tmp}/t2c-humming-$SLURM_JOB_ID/cache"
        export HUMMING_TMP_DIR="${TMPDIR:-/tmp}/t2c-humming-$SLURM_JOB_ID/tmp"
        mkdir -p "$HUMMING_CACHE_DIR" "$HUMMING_TMP_DIR"
    fi
    exec vllm serve "$T2C_SERVE_MODEL" --served-model-name "$T2C_SERVE_MODEL" --port "$T2C_SERVE_PORT" \
        --nnodes "$T2C_SERVE_NNODES" --node-rank "$rank" --master-addr "$T2C_SERVE_HEAD" \
        "${extra[@]}" "${serve_args[@]}"
fi

[ -n "${SLURM_JOB_ID:-}" ] || { echo "run inside a Slurm job (scripts/submit.sh ... -- $0 ...)" >&2; exit 2; }
[ $# -gt 0 ] || { sed -n '2,17p' "$0" >&2; exit 2; }
model="$1"; shift
serve_args=()
while [ $# -gt 0 ] && [ "$1" != "--" ]; do serve_args+=("$1"); shift; done
[ "${1:-}" = "--" ] && shift
[ $# -gt 0 ] || { echo "no command after '--'" >&2; exit 2; }

if [ -n "${T2C_SERVE_HOSTS:-}" ]; then
    IFS=, read -r -a hosts <<< "$T2C_SERVE_HOSTS"
else
    mapfile -t hosts < <(scontrol show hostnames "$SLURM_JOB_NODELIST")
fi
nnodes="${#hosts[@]}"
gpus_per_node="$(nvidia-smi -L | wc -l)"

# Tensor parallel across nodes: vLLM 0.33 still sets up its single-node all-reduce paths (torch
# symmetric memory, FlashInfer, custom all-reduce, the fused all-reduce+RMSNorm compile pass),
# and the nodes then wait in different collectives forever. Use plain NCCL instead.
tp=1
for ((i = 0; i < ${#serve_args[@]}; i++)); do
    case "${serve_args[i]}" in
        --tensor-parallel-size|-tp) tp="${serve_args[i+1]:-1}" ;;
        --tensor-parallel-size=*|-tp=*) tp="${serve_args[i]#*=}" ;;
    esac
done
if [ "$tp" -gt "$gpus_per_node" ]; then
    echo "[serve] tensor parallel $tp spans nodes: NCCL all-reduce only"
    export VLLM_ALLREDUCE_USE_SYMM_MEM=0 VLLM_ALLREDUCE_USE_FLASHINFER=0
    serve_args+=(--disable-custom-all-reduce --compilation-config.pass_config.fuse_allreduce_rms false)
fi
export T2C_SERVE_MODEL="$model" T2C_SERVE_PORT="${T2C_SERVE_PORT:-8000}"
export T2C_SERVE_HEAD="${hosts[0]}" T2C_SERVE_NNODES="$nnodes"
export T2C_SERVE_ARGS; T2C_SERVE_ARGS="$(printf '%q ' "${serve_args[@]}")"
# Same defaults as the in-process backend (src/t2c/infer/backends.py: configure_vllm_env).
export VLLM_USE_FLASHINFER_SAMPLER="${VLLM_USE_FLASHINFER_SAMPLER:-0}" VLLM_NO_USAGE_STATS=1 DO_NOT_TRACK=1

log="$T2C_OUTPUT_DIR/slurm/${SLURM_JOB_NAME:-serve}-$SLURM_JOB_ID${T2C_SERVE_TAG:+.$T2C_SERVE_TAG}.vllm-node%t.log"
echo "[serve] $model on $nnodes node(s) x $gpus_per_node GPU(s), head $T2C_SERVE_HEAD:$T2C_SERVE_PORT, logs ${log/\%t/<N>}"
# shellcheck disable=SC2059
srun --overlap --nodes="$nnodes" --ntasks="$nnodes" --ntasks-per-node=1 -w "$(IFS=,; echo "${hosts[*]}")" --kill-on-bad-exit=1 \
    --cpus-per-task="${SLURM_CPUS_PER_TASK:-1}" "$(printf -- "${T2C_GPU_FLAG:---gres=gpu:%d}" "$gpus_per_node")" \
    --output="$log" "$0" --node-worker &
server=$!
trap 'kill "$server" 2>/dev/null; wait "$server" 2>/dev/null' EXIT

url="http://$T2C_SERVE_HEAD:$T2C_SERVE_PORT/v1/models"
deadline=$(( SECONDS + ${T2C_SERVE_TIMEOUT:-3600} ))
until curl -sf "$url" >/dev/null 2>&1; do
    if ! kill -0 "$server" 2>/dev/null; then
        echo "[serve] vLLM exited before it was ready; last lines of the first node's log:" >&2
        tail -40 "${log/\%t/0}" >&2; exit 1
    fi
    [ $SECONDS -lt $deadline ] || { echo "[serve] not ready after ${T2C_SERVE_TIMEOUT:-3600} s" >&2; exit 1; }
    sleep 10
done
echo "[serve] ready after ${SECONDS} s; running: $*"
export T2C_SERVE_URL="http://localhost:$T2C_SERVE_PORT/v1"
set +e
if [ -n "${T2C_SERVE_HOSTS:-}" ]; then   # on the server's first node, where localhost is the server
    srun --overlap --nodes=1 --ntasks=1 -w "$T2C_SERVE_HEAD" --cpus-per-task="${SLURM_CPUS_PER_TASK:-1}" "$@"
else
    "$@"
fi
rc=$?
echo "[serve] command finished with exit code $rc; stopping vLLM"
exit $rc
