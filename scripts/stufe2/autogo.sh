#!/bin/bash
# releases all WAIT phases automatically for the queued cloud runs
cd "$(dirname "$0")"
while :; do
  for pair in "stepwise-sonnet55.log:openrouter_claude-sonnet-5.5" "stepwise-luna.log:openrouter_gpt-5.6-luna" "stepwise-glm.log:openrouter_glm-5.3-flash" "stepwise-inkling.log:openrouter_inkling-2-mini-low"; do
    log=${pair%%:*}; dir=runs-r5/${pair#*:}/r5
    [ -d "$dir" ] && for ph in b c d; do touch "$dir/go-$ph"; done
  done
  grep -q DONE stepwise-inkling.log 2>/dev/null && exit 0
  sleep 10
done
