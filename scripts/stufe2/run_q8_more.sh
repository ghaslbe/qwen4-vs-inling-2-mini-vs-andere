#!/bin/zsh
# 8bit: mit Werkzeug je 3 Läufe (ohne Budget / Countdown), ohne Werkzeug auf 5 Läufe; danach Uncensored-Server wieder starten.
cd ~/lmstudio-bench/stage2
while pgrep -f "tune_matrix.py tune_plan_q8_tool.json" >/dev/null; do sleep 20; done
python3 -u tune_matrix.py tune_plan_q8_tool3.json >> tune-matrix-q8-tool.log 2>&1
python3 -u tune_matrix.py tune_plan_q8_5.json >> tune-matrix-q8-tool.log 2>&1
ssh -o IdentitiesOnly=yes -i ~/.ssh/id_ed25519 USER@m5max.local 'for p in $(pgrep -f "server.server|install.launcher serve"); do kill -INT $p; done; for i in $(seq 1 30); do pgrep -f "server.server|install.launcher serve" >/dev/null || break; sleep 1; done; cd ~/splash-176/splash-1.7.6-arm64-macos26 && nohup python/bin/python3 -m install.launcher serve --model Chungulus/Qwen4-35B-A3B-Uncensored-MLX-6bit --model-dir /Volumes/T7minimac/lm-studio-models/Chungulus/Qwen4-35B-A3B-Uncensored-MLX-6bit --draft-model ~/splash-176/draft-qwen4 --default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768 --host 0.0.0.0 --port 8013 --max-context 131072 --language-only > ~/splash-176/serve-uncensored-manuell.log 2>&1 < /dev/null &'
echo ENDE
