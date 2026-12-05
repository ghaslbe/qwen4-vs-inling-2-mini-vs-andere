#!/bin/bash
# erzeugt RUNDE5.md und das github-Verzeichnis neu, sobald sich results-r5.jsonl ändert, und pusht den Stand
cd "$(dirname "$0")"; last=""
while :; do m=$(stat -f %m results-r5.jsonl)
  if [ "$m" != "$last" ]; then last=$m
    python3 make_r5_md.py >/dev/null 2>&1
    if python3 make_github.py >/dev/null 2>&1; then   # nur pushen, wenn der Privat-Check OK ist
      (cd ../github && git add -A && git diff --cached --quiet || { git commit -q -m "Neue Ergebnisse $(date '+%d.%m.%Y %H:%M')

Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_017GYb3EF7CeQVMdVKuWvbtH" && git push -q; }) >/dev/null 2>&1
    fi
  fi; sleep 30; done
