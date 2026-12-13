#!/bin/bash
# Qwen4-35B-A3B, methods 2 and 3 in one job: distillation (SFT on DeepSeek-V4.1-Flash's verified
# answers, sft/distill-ds41-v1, reused from the 27B runs), then GRPO from the distillation model.
# Both stages score the benchmarks on the job's last node while they train.
#   scripts/submit.sh --nodes 17 --gpus 4 --time 3-00:00:00 --name q4-distill -- \
#       scripts/pipelines/qwen4-35b-a3b-distill-grpo.sh
# If the time limit cuts it, resubmit the same command: a finished distillation is skipped
# (its final model exists) and an interrupted stage resumes from its newest checkpoint.
set -euo pipefail
cd "$T2C_REPO"
if [ -f "$T2C_OUTPUT_DIR/train/sft-qwen4-35b-a3b-distill-v1/final/READY" ]; then
    echo "[pipeline] distillation already finished: $T2C_OUTPUT_DIR/train/sft-qwen4-35b-a3b-distill-v1/final"
else
    scripts/train_multinode.sh sft configs/sft/qwen4-35b-a3b-distill.yaml
fi
scripts/train_multinode.sh grpo configs/grpo/qwen4-35b-a3b-distill.yaml
