#!/bin/bash
SSH="ssh -o IdentitiesOnly=yes -i $HOME/.ssh/id_ed25519 USER@m5max.local"
cd "$(dirname "$0")"
until grep -q DONE run-r5-qwen4-splash-mxfp4.log; do sleep 30; done
$SSH 'for p in $(pgrep -f "server.server|install.launcher serve"); do kill -INT $p; done; for i in $(seq 1 30); do pgrep -f "server.server|install.launcher serve" >/dev/null || break; sleep 2; done'
$SSH 'cd ~/splash-176/splash-1.7.6-arm64-macos26 && nohup python/bin/python3 -m install.launcher serve --model mlx-community/Inkling-2-Mini-4bit --model-dir /Volumes/T7minimac/lm-studio-models/mlx-community/Inkling-2-Mini-4bit --draft-model ~/.cache/huggingface/hub/models--incoai--Inkling-2-Mini-DFlash2/snapshots/4f9088ea66c21f2b99ed657d1941c306b03e84d2 --default-reasoning-effort low --kv-format bf16 --cached-states exact --host 0.0.0.0 --port 8013 --max-context 65536 --language-only --no-webui > ~/splash-176/serve-inkling-exact.log 2>&1 < /dev/null &'
for i in $(seq 1 120); do curl -s -m 3 http://m5max.local:8013/v1/models | grep -q '"id"' && { echo READY; break; }; sleep 5; done
curl -s -m 3 http://m5max.local:8013/v1/models | grep -q '"id"' || { echo LOAD_FAILED; $SSH 'tail -8 ~/splash-176/serve-inkling-exact.log'; exit 1; }
BENCH_SERIES=r5 BENCH_URL=http://m5max.local:8013/v1 BENCH_MODEL_ID=mlx-community/Inkling-2-Mini-4bit BENCH_EFFORT=low BENCH_TA=1500 BENCH_TB=900 BENCH_TC=720 BENCH_TD=1500 python3 -u bench2.py 5 splash/inkling-2-mini-4bit-low-kvbf16
