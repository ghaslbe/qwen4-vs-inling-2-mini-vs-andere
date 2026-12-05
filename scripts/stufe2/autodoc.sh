#!/bin/bash
# regenerates RUNDE5.md whenever results-r5.jsonl changes
cd "$(dirname "$0")"; last=""
while :; do m=$(stat -f %m results-r5.jsonl); [ "$m" != "$last" ] && { python3 make_r5_md.py >/dev/null 2>&1; python3 make_github.py >/dev/null 2>&1; last=$m; }; sleep 30; done
