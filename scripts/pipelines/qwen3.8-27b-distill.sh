#!/bin/bash
# Qwen3.8-27B, method 3 in one job:
#   1. distillation data from DeepSeek-V4.1-Flash (8 servers of 2 nodes answer the sft/v1 prompts;
#      only answers that build the reference part are kept)       -> data/sft/distill-ds41-v1
#   2. SFT on the teacher's verified answers                       -> sft-qwen3.8-27b-distill-v1
#   3. control: SFT on the same prompts with the dataset's scripts -> sft-qwen3.8-27b-distill-control-v1
# Steps 2 and 3 differ only in who wrote the target code, so their comparison measures the
# distillation itself; both score the benchmarks on the last node while they train.
#   scripts/submit.sh --nodes 17 --gpus 4 --time 3-00:00:00 --name q38-distill -- \
#       scripts/pipelines/qwen3.8-27b-distill.sh
# Resubmitting continues the unfinished part: finished steps are skipped (their output exists)
# and an interrupted training resumes from its newest checkpoint.
set -euo pipefail
cd "$T2C_REPO"
data="$T2C_DATA_DIR/sft/distill-ds41-v1"
if [ -f "$data/train.jsonl" ]; then
    echo "[pipeline] distillation data already merged: $data ($(wc -l < "$data/train.jsonl") samples)"
else
    # 16 of the 17 nodes serve DeepSeek (8 x 2); 256 requests in flight per server.
    scripts/distill_multinode.sh --out sft/distill-ds41-v1 --source sft/v1 --set api.concurrency=256
fi
[ -f "$T2C_DATA_DIR/sft/distill-ds41-v1-control/train.jsonl" ] || \
    t2c data distill --out sft/distill-ds41-v1 --source sft/v1 --control

for config in configs/sft/qwen3.8-27b-distill.yaml configs/sft/qwen3.8-27b-distill-control.yaml; do
    run="$(python -c 'import sys; from t2c.train import common; print(common.run_dir(common.load_config(sys.argv[1])))' "$config")"
    if [ -f "$run/final/READY" ]; then
        echo "[pipeline] $config already finished: $run/final"
    else
        scripts/train_multinode.sh sft "$config"
    fi
done
