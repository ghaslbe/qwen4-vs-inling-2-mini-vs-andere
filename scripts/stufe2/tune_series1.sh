#!/bin/bash
cd "$(dirname "$0")"
KV="--kv-format bf16 --cached-states exact"
python3 -u tune_run.py tune-t1-low-kv16-pp10-b16k low "--default-reasoning-effort low $KV --sampling-default presence_penalty=1.0 --thinking-token-budget 16384" "low, KV bf16, presence 1,0, Denk-Budget 16k"
python3 -u tune_run.py tune-t2-low-kv16-pp15-b16k low "--default-reasoning-effort low $KV --sampling-default presence_penalty=1.5 --thinking-token-budget 16384" "low, KV bf16, presence 1,5, Denk-Budget 16k"
python3 -u tune_run.py tune-t3-low-kv8-pp10-b16k low "--default-reasoning-effort low --sampling-default presence_penalty=1.0 --thinking-token-budget 16384" "low, KV int8, presence 1,0, Denk-Budget 16k"
python3 -u tune_run.py tune-t4-high-kv16-pp10-b32k high "--default-reasoning-effort high $KV --sampling-default presence_penalty=1.0 --thinking-token-budget 32768" "high, KV bf16, presence 1,0, Denk-Budget 32k"
python3 -u tune_run.py tune-t5-low-kv16-pp05-b16k low "--default-reasoning-effort low $KV --sampling-default presence_penalty=0.5 --thinking-token-budget 16384" "low, KV bf16, presence 0,5, Denk-Budget 16k"
echo SERIES_DONE
