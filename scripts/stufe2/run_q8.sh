#!/bin/zsh
# Wartet auf den 8-Bit-Download auf der T7, prüft Vollständigkeit, testet dann 3x mit dem Grundrezept (ohne Werkzeug, Budget 24k).
cd ~/lmstudio-bench/stage2
SSH=(ssh -o IdentitiesOnly=yes -i ~/.ssh/id_ed25519 USER@m5max.local)
while true; do
  D=$($SSH 'ls -d /Volumes/T7minimac/lm-studio-models/*/*[Qq]wen4-35[Bb]-[Aa]3[Bb]*8[Bb]it* 2>/dev/null | grep -v -i -E "uncensored|abliterat" | head -1')
  if [ -n "$D" ]; then
    OK=$($SSH "cd '$D' && python3 - <<'PY'
import json,os,glob
if glob.glob('*.part') or glob.glob('*.incomplete') or glob.glob('*downloading*'): print('no'); raise SystemExit
try: idx=json.load(open('model.safetensors.index.json'))
except Exception: print('no'); raise SystemExit
need=set(idx['weight_map'].values())
print('yes' if need and all(os.path.exists(f) for f in need) and os.path.exists('tokenizer.json') and os.path.exists('config.json') else 'no')
PY")
    if [ "$OK" = yes ]; then
      S1=$($SSH "du -sk '$D' | cut -f1"); sleep 120; S2=$($SSH "du -sk '$D' | cut -f1")
      [ "$S1" = "$S2" ] && break
    fi
  fi
  sleep 60
done
echo "Q8 bereit: $D $(date +%T)"
MID=${D#/Volumes/T7minimac/lm-studio-models/}
python3 - "$MID" "$D" <<'PY'
import json,sys
mid,d=sys.argv[1],sys.argv[2]
P={"_kommentar":"Echtes 8-Bit des Original-Qwen4 mit dem Grundrezept (low, KV bf16, presence 1.0, Denk-Budget 24k, ohne Werkzeug), 3 Läufe; Vergleich 6bit 24k: 127 · 124 · 126.",
   "repeats":3,"models":{"q8":{"id":mid,"dir":d}},
   "configs":[{"id":"q8-b24k","model":"q8","effort":"low","kv":"bf16","presence":1.0,"budget":24576}]}
json.dump(P,open('tune_plan_q8.json','w'),indent=2,ensure_ascii=False)
PY
python3 -u tune_matrix.py tune_plan_q8.json > tune-matrix-q8.log 2>&1
echo ENDE
