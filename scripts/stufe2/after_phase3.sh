#!/bin/zsh
# Kette nach Phase 2b: (1) Chungulus-6bit, falls schon da, (2) Phase 4 (Selbsttest), (3) Chungulus-6bit, falls erst später fertig.
cd ~/lmstudio-bench/stage2
SSH=(ssh -o IdentitiesOnly=yes -i ~/.ssh/id_ed25519 USER@m5max.local)
B=/Volumes/T7minimac/lm-studio-models/Chungulus
ready() {   # gibt den Ordner aus, wenn ein Chungulus-6bit-Download vollständig und stabil ist
  local D=$($SSH "ls -d $B/*6bit* 2>/dev/null | grep -v '/\._' | head -1")
  [ -z "$D" ] && return 1
  local s1=$($SSH "du -sk '$D' | cut -f1; ls '$D' | grep -c -i -E 'downloading|\.part'" | tr '\n' ' ')
  sleep 90
  local s2=$($SSH "du -sk '$D' | cut -f1; ls '$D' | grep -c -i -E 'downloading|\.part'" | tr '\n' ' ')
  [ "$s1" = "$s2" ] && [ "$(echo $s2 | awk '{print $2}')" = "0" ] && echo "$D"
}
run_chungulus() {
  local D=$1; local ID="Chungulus/$(basename "$D")"
  grep -q '"splash/m-chungulus6-low-bf16-pp10-b32k-w1"' results-r5.jsonl && return
  $SSH "cd '$D'; R=/Volumes/T7minimac/lm-studio-models/mlx-community/Qwen4-35B-A3B-4bit; [ -f tokenizer.json ] || cp \$R/tokenizer.json .; [ -f chat_template.jinja ] || cp \$R/chat_template.jinja .; if grep -q auto_map tokenizer_config.json 2>/dev/null; then cp -n tokenizer_config.json tokenizer_config.json.orig; cp \$R/tokenizer_config.json .; fi"
  echo "starte $ID $(date +%T)"
  TUNE_MODEL_DIR="$D" TUNE_MODEL_ID="$ID" python3 -u tune_run.py m-chungulus6-low-bf16-pp10-b32k-w1 low "--kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768" "Chungulus 6bit: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 1)"
}
until grep -q MATRIX_DONE tune-matrix-phase3.log 2>/dev/null; do sleep 60; done
echo "Phase 2b fertig $(date +%T)"
D=$(ready) && run_chungulus "$D"
python3 -u tune_matrix.py tune_plan_phase4.json > tune-matrix-phase4.log 2>&1
echo "Phase 4 fertig $(date +%T)"
until D=$(ready); do sleep 120; done
run_chungulus "$D"
echo ENDE
