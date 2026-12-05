#!/bin/zsh
# Wartet auf das Chungulus-6bit-Modell auf der T7 (Download fertig, Größe stabil), wartet dann auf das Ende von Phase 2b
# und testet es mit der T14-Einstellung (low, KV bf16, presence 1,0, Budget 32k).
cd ~/lmstudio-bench/stage2
SSH=(ssh -o IdentitiesOnly=yes -i ~/.ssh/id_ed25519 USER@m5max.local)
B=/Volumes/T7minimac/lm-studio-models/Chungulus
while true; do
  D=$($SSH "ls -d $B/*6bit* 2>/dev/null | grep -v '/\._' | head -1")
  if [ -n "$D" ]; then
    s1=$($SSH "du -sk '$D' | cut -f1; ls '$D' | grep -c -i -E 'downloading|\.part'" | tr '\n' ' ')
    sleep 120
    s2=$($SSH "du -sk '$D' | cut -f1; ls '$D' | grep -c -i -E 'downloading|\.part'" | tr '\n' ' ')
    if [ "$s1" = "$s2" ] && [ "$(echo $s2 | awk '{print $2}')" = "0" ]; then break; fi
  fi
  sleep 120
done
echo "Modell fertig: $D $(date +%T)"
ID="Chungulus/$(basename "$D")"
# Standard-Tokenizer ergänzen, falls er fehlt (kein trust_remote_code); Originale bleiben als .orig
$SSH "cd '$D'; R=/Volumes/T7minimac/lm-studio-models/mlx-community/Qwen4-35B-A3B-4bit; [ -f tokenizer.json ] || cp \$R/tokenizer.json .; [ -f chat_template.jinja ] || cp \$R/chat_template.jinja .; if grep -q auto_map tokenizer_config.json 2>/dev/null; then cp -n tokenizer_config.json tokenizer_config.json.orig; cp \$R/tokenizer_config.json .; fi; ls"
until grep -q MATRIX_DONE tune-matrix-phase3.log 2>/dev/null; do sleep 60; done
echo "Phase 2b fertig, starte $ID $(date +%T)"
TUNE_MODEL_DIR="$D" TUNE_MODEL_ID="$ID" python3 -u tune_run.py m-chungulus6-low-bf16-pp10-b32k-w1 low "--kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768" "Chungulus 6bit: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 1)"
