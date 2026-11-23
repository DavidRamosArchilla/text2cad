#!/bin/bash
# End-to-end check of a cluster on one GPU (~30 min): environment, unit tests, vLLM
# inference on two benchmarks, and a few steps of SFT and GRPO with the real configs, so it
# also tells you whether their batch sizes fit this GPU's memory.
#
#   scripts/submit.sh --gpus 1 --cpus 40 --time 01:30:00 --name smoke -- scripts/smoke_test.sh
#   MareNostrum 5: add --qos acc_debug (2 h limit, one job at a time)
#
# SMOKE_SIZE=0.6b|1.7b (default 1.7b) picks configs/{models,sft,grpo}/qwen3-<size>.yaml;
# SMOKE_STAGES="tests grpo" runs only some of: doctor tests eval sft grpo.
# A training stage that runs out of GPU memory is retried with half the per-device batch and
# twice the gradient accumulation (same effective batch) until it fits; the summary names the
# setting that worked (e.g. grpo-bs8-ga8 -> per_device_train_batch_size=8 gradient_accumulation_steps=8).
# Logs and GPU-memory traces stay in outputs/smoke/; the smoke training runs are deleted and
# nothing is recorded in results/.
set -uo pipefail
cd "${T2C_REPO:?source scripts/env.sh first}"
size="${SMOKE_SIZE:-1.7b}"
logdir="$T2C_OUTPUT_DIR/smoke"; mkdir -p "$logdir"
summary=()

stage() {  # stage <name> <command ...>
    local name="$1"; shift
    echo; echo "================ $name: $*"
    nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits -l 2 > "$logdir/$name.mem" 2>/dev/null &
    local mon=$! t0=$SECONDS
    "$@" 2>&1 | tee "$logdir/$name.log"
    local rc=${PIPESTATUS[0]}
    kill "$mon" 2>/dev/null; wait "$mon" 2>/dev/null
    local peak; peak=$(sort -n "$logdir/$name.mem" 2>/dev/null | tail -1)
    local status=ok; [ "$rc" -eq 0 ] || { status=FAIL; oom "$name" && status=OOM; }
    summary+=("$(printf '%-16s %-4s %5d s   peak GPU memory %6s MiB' "$name" "$status" $((SECONDS - t0)) "${peak:-?}")")
    return "$rc"
}

oom() { grep -q -E "OutOfMemoryError|CUDA out of memory" "$logdir/$1.log"; }

want() { [[ " ${SMOKE_STAGES:-doctor tests eval sft grpo} " == *" $1 "* ]]; }

# Train for a few steps; on out-of-memory halve the per-device batch and double the
# accumulation (same effective batch) until it fits or the batch is 1.
train_until_fits() {  # train_until_fits <sft|grpo> <config> <section> <overrides ...>
    local stage="$1" config="$2" section="$3"; shift 3
    local bs ga name="$stage" extra=()
    bs=$(sed -n 's/^ *per_device_train_batch_size: *\([0-9]*\).*/\1/p' "$config" | head -1)
    ga=$(sed -n 's/^ *gradient_accumulation_steps: *\([0-9]*\).*/\1/p' "$config" | head -1)
    while true; do
        rm -rf "$T2C_OUTPUT_DIR/train/smoke-$stage"
        stage "$name" t2c train "$stage" "$config" "$@" "${extra[@]}" && return 0
        oom "$name" || return 1
        [ "$bs" -gt 1 ] || { summary+=("$stage FAIL: out of GPU memory even with batch 1"); return 1; }
        bs=$((bs / 2)); ga=$((ga * 2)); name="$stage-bs$bs-ga$ga"
        extra=("$section.per_device_train_batch_size=$bs" "$section.gradient_accumulation_steps=$ga")
    done
}

# 1-3: environment, tests, inference
want doctor && stage doctor t2c doctor
want tests && stage tests pytest -q -p no:cacheprovider
want eval && stage eval t2c eval --model "configs/models/qwen3-$size.yaml" --bench cqe synth --limit 16

# 4: SFT. Full dataset so the length-grouped sampler starts with the longest batch (worst-case memory).
want sft && train_until_fits sft "configs/sft/qwen3-$size.yaml" train run_name=smoke-sft \
    train.max_steps=20 train.eval_steps=10 train.save_steps=20 train.logging_steps=5 \
    eval_during_training.every_steps=10 eval_during_training.limit=8

# 5: GRPO from our SFT checkpoint if this cluster has it, otherwise from the base model.
init="$T2C_OUTPUT_DIR/train/sft-qwen3-$size-v1/final"
[ -d "$init" ] || init="Qwen/Qwen3-${size^^}"
want grpo && train_until_fits grpo "configs/grpo/qwen3-$size.yaml" grpo run_name=smoke-grpo "init_from=$init" \
    grpo.max_steps=6 grpo.logging_steps=1 grpo.save_steps=6 \
    eval_during_training.every_steps=3 eval_during_training.limit=8

rm -rf "$T2C_OUTPUT_DIR/train/smoke-sft" "$T2C_OUTPUT_DIR/train/smoke-grpo"
echo; echo "================ summary ($(hostname), $(nvidia-smi --query-gpu=name,memory.total --format=csv,noheader | head -1))"
printf '%s\n' "${summary[@]}" | tee "$logdir/summary.txt"
! grep -q FAIL "$logdir/summary.txt"   # OOM lines are attempts that were retried smaller
