#!/bin/bash
# usage: run_splash_qwen4_high.sh LABEL [extra splash args...]
LABEL=$1; shift; EXTRA="$*"
SSH="ssh -o IdentitiesOnly=yes -i $HOME/.ssh/id_ed25519 USER@m5max.local"
cd "$(dirname "$0")"
$SSH 'for p in $(pgrep -f "server.server|install.launcher serve"); do kill -INT $p; done; for i in $(seq 1 30); do pgrep -f "server.server|install.launcher serve" >/dev/null || break; sleep 2; done'
$SSH "cd ~/splash-176/splash-1.7.6-arm64-macos26 && nohup python/bin/python3 -m install.launcher serve --model mlx-community/Qwen4-35B-A3B-4bit --model-dir /Volumes/T7minimac/lm-studio-models/mlx-community/Qwen4-35B-A3B-4bit --draft-model ~/splash-176/draft-qwen4 --default-reasoning-effort high --sampling-default presence_penalty=0 $EXTRA --host 0.0.0.0 --port 8013 --max-context 262144 --language-only --no-webui > ~/splash-176/serve-$LABEL.log 2>&1 < /dev/null &"
for i in $(seq 1 120); do curl -s -m 3 http://m5max.local:8013/v1/models | grep -q '"id"' && { echo READY; break; }; sleep 5; done
curl -s -m 3 http://m5max.local:8013/v1/models | grep -q '"id"' || { echo LOAD_FAILED; exit 1; }
$SSH "grep -a 'Runtime precision' ~/splash-176/serve-$LABEL.log | cut -c1-220"
BENCH_SERIES=r5 BENCH_URL=http://m5max.local:8013/v1 BENCH_MODEL_ID=mlx-community/Qwen4-35B-A3B-4bit BENCH_EFFORT=high BENCH_CTX=262144 BENCH_OUT=131072 BENCH_TA=1800 BENCH_TB=1200 BENCH_TC=21600 BENCH_TD=21600 python3 -u bench2.py 5 splash/$LABEL
