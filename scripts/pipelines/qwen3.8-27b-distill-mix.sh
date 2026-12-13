#!/bin/bash
# Qwen3.8-27B, SFT on the mixed set: every sft/v1 prompt, DeepSeek-V4.1-Flash's verified code
# where it passed and the dataset's scripts elsewhere (needs data/sft/distill-ds41-v1, made by
# scripts/pipelines/qwen3.8-27b-distill.sh).
#   scripts/submit.sh --nodes 17 --gpus 4 --time 3-00:00:00 --name q38-distill-mix -- \
#       scripts/pipelines/qwen3.8-27b-distill-mix.sh
# Resubmitting after a time limit resumes the training from its newest checkpoint.
set -euo pipefail
cd "$T2C_REPO"
[ -f "$T2C_DATA_DIR/sft/distill-ds41-v1-mix/train.jsonl" ] || \
    t2c data distill --out sft/distill-ds41-v1 --source sft/v1 --mix
config=configs/sft/qwen3.8-27b-distill-mix.yaml
run="$(python -c 'import sys; from t2c.train import common; print(common.run_dir(common.load_config(sys.argv[1])))' "$config")"
if [ -f "$run/final/READY" ]; then
    echo "[pipeline] $config already finished: $run/final"
else
    scripts/train_multinode.sh sft "$config"
fi
