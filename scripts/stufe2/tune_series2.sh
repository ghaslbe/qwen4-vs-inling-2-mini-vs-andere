#!/bin/bash
cd "$(dirname "$0")"
true
KV="--kv-format bf16 --cached-states exact"
OQ="TUNE_MODEL_DIR=/Volumes/T7minimac/lm-studio-models/mlx-community/Qwen4-35B-A3B-oQ4e-mtp TUNE_MODEL_ID=mlx-community/Qwen4-35B-A3B-oQ4e-mtp"
env $OQ python3 -u tune_run.py tune-t8-oq4e-low-kv16-pp10-b16k low "--default-reasoning-effort low $KV --sampling-default presence_penalty=1.0 --thinking-token-budget 16384" "oQ4e: low, KV bf16, presence 1,0, Denk-Budget 16k"
env $OQ python3 -u tune_run.py tune-t9-oq4e-low-kv16 low "--default-reasoning-effort low $KV" "oQ4e: low, KV bf16, presence 0, ohne Budget"
python3 -u tune_run.py tune-t2-low-kv16-pp15-b16k low "--default-reasoning-effort low $KV --sampling-default presence_penalty=1.5 --thinking-token-budget 16384" "low, KV bf16, presence 1,5, Denk-Budget 16k"
python3 -u tune_run.py tune-t3-low-kv8-pp10-b16k low "--default-reasoning-effort low --sampling-default presence_penalty=1.0 --thinking-token-budget 16384" "low, KV int8, presence 1,0, Denk-Budget 16k"
python3 -u tune_run.py tune-t4-high-kv16-pp10-b32k high "--default-reasoning-effort high $KV --sampling-default presence_penalty=1.0 --thinking-token-budget 32768" "high, KV bf16, presence 1,0, Denk-Budget 32k"
python3 -u tune_run.py tune-t5-low-kv16-pp05-b16k low "--default-reasoning-effort low $KV --sampling-default presence_penalty=0.5 --thinking-token-budget 16384" "low, KV bf16, presence 0,5, Denk-Budget 16k"
AB="TUNE_MODEL_DIR=/Volumes/T7minimac/lm-studio-models/orcarouter/Qwen4-35B-A3B-abliterated-GGUF/Qwen4-35B-A3B-abliterated-Mix-33G.gguf TUNE_MODEL_ID=local/qwen4-35b-a3b-abliterated"
env $AB python3 -u tune_run.py tune-t6-abl-low-kv16 low "--default-reasoning-effort low $KV" "abliterated: low, KV bf16 (sonst wie gestern, 126/128)"
env $AB python3 -u tune_run.py tune-t7-abl-low-kv16-pp10-b16k low "--default-reasoning-effort low $KV --sampling-default presence_penalty=1.0 --thinking-token-budget 16384" "abliterated: low, KV bf16, presence 1,0, Denk-Budget 16k"
echo SERIES_DONE
