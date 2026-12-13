#!/bin/bash
# Qwen4-35B-A3B, method 1: SFT on sft/v1. Scores the benchmarks on the job's last node while it
# trains (train_multinode.sh).
#   scripts/submit.sh --nodes 17 --gpus 4 --time 3-00:00:00 --name q4-sft -- \
#       scripts/pipelines/qwen4-35b-a3b-sft.sh
# If the time limit cuts it, resubmit the same command: training resumes from its newest checkpoint.
set -euo pipefail
cd "$T2C_REPO"
if [ -f "$T2C_OUTPUT_DIR/train/sft-qwen4-35b-a3b-v1/final/READY" ]; then
    echo "[pipeline] SFT already finished: $T2C_OUTPUT_DIR/train/sft-qwen4-35b-a3b-v1/final"
else
    scripts/train_multinode.sh sft configs/sft/qwen4-35b-a3b.yaml
fi
