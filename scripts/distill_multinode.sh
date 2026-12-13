#!/bin/bash
# Distillation data (t2c data distill) from DeepSeek-V4.1-Flash on many nodes at once: one
# vLLM server per pair of nodes (tensor parallel 8, as in configs/models/deepseek-v4.1-flash.yaml),
# each answering every n-th prompt and verifying the answers on its first node's cores; then
# the shards are merged into one SFT dataset.
#
#   scripts/submit.sh --nodes 16 --gpus 4 --time 12:00:00 --name distill-ds41 -- \
#       scripts/distill_multinode.sh --out sft/distill-ds41-v1 [t2c data distill options ...]
#
# 16 nodes = 8 servers. Each server's logs: outputs/slurm/<name>-<id>.s<i>.{out,vllm-node<N>.log}.
# Resubmitting continues where the shards stopped (each keeps its own done.jsonl), as long as
# the node count, hence the number of shards, stays the same.
set -euo pipefail
[ -n "${SLURM_JOB_ID:-}" ] || { echo "run inside a Slurm job (scripts/submit.sh ... -- $0 ...)" >&2; exit 2; }
[ $# -gt 0 ] || { sed -n '2,13p' "$0" >&2; exit 2; }

per_server="${T2C_DISTILL_SERVER_NODES:-2}"
model="${T2C_DISTILL_MODEL:-deepseek-ai/DeepSeek-V4.1-Flash-1017}"
serve_args=(--tensor-parallel-size $(( 4 * per_server )) --max-model-len 16384
            --model-loader-extra-config '{"enable_multithread_load": true, "num_threads": 4}')
mapfile -t hosts < <(scontrol show hostnames "$SLURM_JOB_NODELIST")
n=$(( ${#hosts[@]} / per_server ))
[ "$n" -ge 1 ] || { echo "need at least $per_server nodes" >&2; exit 2; }
log="$T2C_OUTPUT_DIR/slurm/${SLURM_JOB_NAME:-distill}-$SLURM_JOB_ID"
echo "[distill] $n server(s) of $per_server node(s): $model; logs ${log}.s<i>.out"

pids=()
for ((g = 0; g < n; g++)); do
    group="$(IFS=,; echo "${hosts[*]:$(( g * per_server )):$per_server}")"
    T2C_SERVE_HOSTS="$group" T2C_SERVE_TAG="s$g" \
        "$T2C_REPO/scripts/serve_multinode.sh" "$model" "${serve_args[@]}" -- \
        t2c data distill --shard "$g/$n" "$@" > "${log}.s$g.out" 2>&1 &
    pids+=($!)
done
failed=0
for g in "${!pids[@]}"; do
    if ! wait "${pids[$g]}"; then
        echo "[distill] server $g failed (see ${log}.s$g.out)"; failed=1
    fi
done
if [ "$failed" -ne 0 ]; then
    echo "[distill] not merging: resubmit to finish the shards"; exit 1
fi
echo "[distill] merging the shards"
t2c data distill --merge "$@"
