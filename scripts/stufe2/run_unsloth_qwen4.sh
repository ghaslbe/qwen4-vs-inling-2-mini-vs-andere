#!/bin/bash
SSH="ssh -o IdentitiesOnly=yes -i $HOME/.ssh/id_ed25519 USER@m5max.local"
D=/Volumes/T7minimac/lm-studio-models/unsloth/Qwen4-35B-A3B-GGUF
while pgrep -f "bench2[.]py 5 llamacpp/qwen4-35b-a3b-abl" >/dev/null; do sleep 30; done
echo "abliterated fertig $(date +%T)"
until $SSH "test -f $D/Qwen4-35B-A3B-UD-Q4_K_XL-00001-of-00002.gguf && ! ls $D | grep -q downloading_"; do sleep 30; done
echo "download fertig $(date +%T)"
$SSH 'P=$(lsof -tiTCP:8014 -sTCP:LISTEN); [ -n "$P" ] && kill $P; for i in $(seq 1 15); do lsof -tiTCP:8014 -sTCP:LISTEN >/dev/null || break; sleep 2; done
cd ~/llama-b12974/llama-b12974 && nohup ./llama-server -m '$D'/Qwen4-35B-A3B-UD-Q4_K_XL-00001-of-00002.gguf --alias qwen4-35b-a3b-ud-q4_k_xl --host 127.0.0.1 --port 8014 -c 131072 -ngl 999 -fa on --jinja -np 1 > ~/llama-b12974/serve-qwen4-unsloth.log 2>&1 < /dev/null &
for i in $(seq 1 60); do curl -s -m 3 http://127.0.0.1:8014/health | grep -q ok && { echo READY; break; }; sleep 5; done'
pgrep -f "8014:127.0.0.1:8014" >/dev/null || { nohup ssh -o IdentitiesOnly=yes -o ExitOnForwardFailure=yes -o ServerAliveInterval=30 -i $HOME/.ssh/id_ed25519 -N -L 8014:127.0.0.1:8014 USER@m5max.local >/dev/null 2>&1 & sleep 3; }
cd "$(dirname "$0")" && BENCH_SERIES=r5 BENCH_URL=http://127.0.0.1:8014/v1 BENCH_MODEL_ID=qwen4-35b-a3b-ud-q4_k_xl BENCH_EFFORT=low BENCH_CTX=131072 BENCH_OUT=65536 BENCH_TA=1800 BENCH_TB=1200 BENCH_TC=21600 BENCH_TD=21600 python3 -u bench2.py 5 llamacpp/qwen4-35b-a3b-unsloth-ud-q4_k_xl
