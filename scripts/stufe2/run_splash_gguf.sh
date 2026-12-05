#!/bin/bash
# usage: run_splash_gguf.sh LABEL GGUF_PATH
LABEL=$1; GG=$2
SSH="ssh -o IdentitiesOnly=yes -i $HOME/.ssh/id_ed25519 USER@m5max.local"
$SSH 'for p in $(pgrep -f "server.server|install.launcher serve"); do kill -INT $p; done; for i in $(seq 1 30); do pgrep -f "server.server|install.launcher serve" >/dev/null || break; sleep 2; done; pgrep -f "server.server|install.launcher serve" && echo STILL_RUNNING'
$SSH "cd ~/splash-176/splash-1.7.6-arm64-macos26 && nohup python/bin/python3 -m install.launcher serve --model local/$LABEL --model-dir '$GG' --draft-model ~/splash-176/draft-qwen4 --default-reasoning-effort low --host 0.0.0.0 --port 8013 --max-context 131072 --language-only --no-webui > ~/splash-176/serve-$LABEL.log 2>&1 < /dev/null &"
for i in $(seq 1 120); do curl -s -m 3 http://m5max.local:8013/v1/models | grep -q '"id"' && { echo READY; break; }; sleep 5; done
curl -s -m 3 http://m5max.local:8013/v1/models | grep -q '"id"' || { echo LOAD_FAILED; $SSH "tail -15 ~/splash-176/serve-$LABEL.log"; exit 1; }
cd "$(dirname "$0")" && BENCH_SERIES=r5 BENCH_URL=http://m5max.local:8013/v1 BENCH_MODEL_ID=local/$LABEL BENCH_EFFORT=low BENCH_CTX=131072 BENCH_OUT=65536 BENCH_TA=1800 BENCH_TB=1200 BENCH_TC=21600 BENCH_TD=21600 python3 -u bench2.py 5 splash/$LABEL
