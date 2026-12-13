#!/bin/bash
# Qwen3.8-27B, methods 1 and 2 in one job: SFT on sft/v1, then GRPO from the SFT model.
# Both stages score the benchmarks on the job's last node while they train (train_multinode.sh).
# Queue waits on MareNostrum 5 are days long, so the stages share one allocation:
#   scripts/submit.sh --nodes 17 --gpus 4 --time 3-00:00:00 --name q38-sft-grpo -- \
#       scripts/pipelines/qwen3.8-27b-sft-grpo.sh
# If the time limit cuts it, resubmit the same command: a finished SFT is skipped
# (its final model exists) and an interrupted stage resumes from its newest checkpoint.
set -euo pipefail
cd "$T2C_REPO"
if [ -f "$T2C_OUTPUT_DIR/train/sft-qwen3.8-27b-v1/final/READY" ]; then
    echo "[pipeline] SFT already finished: $T2C_OUTPUT_DIR/train/sft-qwen3.8-27b-v1/final"
else
    scripts/train_multinode.sh sft configs/sft/qwen3.8-27b.yaml
fi
scripts/train_multinode.sh grpo configs/grpo/qwen3.8-27b.yaml
