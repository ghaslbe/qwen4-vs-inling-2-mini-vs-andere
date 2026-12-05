#!/bin/bash
cd "$(dirname "$0")"
until grep -q SERIES_DONE tune-series1.log; do sleep 30; done
export TUNE_MODEL_DIR=/Volumes/T7minimac/lm-studio-models/orcarouter/Qwen4-35B-A3B-abliterated-GGUF/Qwen4-35B-A3B-abliterated-Mix-33G.gguf TUNE_MODEL_ID=local/qwen4-35b-a3b-abliterated
KV="--kv-format bf16 --cached-states exact"
python3 -u tune_run.py tune-t6-abl-low-kv16 low "--default-reasoning-effort low $KV" "abliterated: low, KV bf16 (sonst wie gestern, 126/128)"
python3 -u tune_run.py tune-t7-abl-low-kv16-pp10-b16k low "--default-reasoning-effort low $KV --sampling-default presence_penalty=1.0 --thinking-token-budget 16384" "abliterated: low, KV bf16, presence 1,0, Denk-Budget 16k"
echo SERIES_DONE
