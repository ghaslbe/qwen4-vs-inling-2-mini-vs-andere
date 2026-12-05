#!/bin/zsh
# Zieht den Chungulus-6bit-Lauf vor: sobald das Modell vollständig auf der T7 liegt, wird nach dem nächsten fertigen
# Phase-2b-Lauf unterbrochen, Chungulus getestet und Phase 2b danach fortgesetzt (fertige Läufe werden übersprungen).
cd ~/lmstudio-bench/stage2
source <(sed -n '/^SSH=/,/^}$/p' after_phase3.sh | sed -n '1,/^}$/p')   # SSH, B, ready()
B=/Volumes/T7minimac/lm-studio-models/Chungulus
until D=$(ready); do sleep 60; done
echo "Modell fertig: $D $(date +%T)"
grep -q MATRIX_DONE tune-matrix-phase3.log && { echo "Phase 2b schon fertig, after_phase3.sh übernimmt"; exit 0; }
n0=$(grep -c -E -- "->|LOAD_FAILED" tune-matrix-phase3.log)
until [ $(grep -c -E -- "->|LOAD_FAILED" tune-matrix-phase3.log) -gt $n0 ] || grep -q MATRIX_DONE tune-matrix-phase3.log; do sleep 5; done
grep -q MATRIX_DONE tune-matrix-phase3.log && { echo "Phase 2b fertig, after_phase3.sh übernimmt"; exit 0; }
sleep 2; pkill -f "switch_to_phase3.sh"; pkill -f "tune_matrix.py tune_plan_phase3.json"; sleep 1; pkill -f "tune_run.py"; pkill -f "opencode run"
echo "Phase 2b unterbrochen $(date +%T)"
ID="Chungulus/$(basename "$D")"
$SSH "cd '$D'; R=/Volumes/T7minimac/lm-studio-models/mlx-community/Qwen4-35B-A3B-4bit; [ -f tokenizer.json ] || cp \$R/tokenizer.json .; [ -f chat_template.jinja ] || cp \$R/chat_template.jinja .; if grep -q auto_map tokenizer_config.json 2>/dev/null; then cp -n tokenizer_config.json tokenizer_config.json.orig; cp \$R/tokenizer_config.json .; fi; ls"
TUNE_MODEL_DIR="$D" TUNE_MODEL_ID="$ID" python3 -u tune_run.py m-chungulus6-low-bf16-pp10-b32k-w1 low "--kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768" "Chungulus 6bit: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 1)" >> tune-matrix-phase3.log 2>&1
echo "Chungulus fertig, Phase 2b geht weiter $(date +%T)"
python3 -u tune_matrix.py tune_plan_phase3.json >> tune-matrix-phase3.log 2>&1
