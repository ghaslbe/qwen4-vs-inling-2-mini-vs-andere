#!/bin/zsh
# 4k-Lauf 1 fertig laufen lassen, 4k-Lauf 2 verhindern, dann Countdown-Variante und Phase 5d.
cd ~/lmstudio-bench/stage2
n0=$(grep -c -E -- "->|LOAD_FAILED" tune-matrix-phase5.log)
until [ $(grep -c -E -- "->|LOAD_FAILED" tune-matrix-phase5.log) -gt $n0 ]; do sleep 3; done
pkill -f run_phase5c.sh; pkill -f "tune_matrix.py tune_plan_phase5c.json"; sleep 1; pkill -f tune_run.py; pkill -f "opencode run"; pkill -f chrome-headless-shell; sleep 5
echo "4k Wdh. 2 gestrichen $(date +%T)" >> tune-matrix-phase5.log
python3 -u tune_matrix.py tune_plan_phase5e.json >> tune-matrix-phase5.log 2>&1
python3 -u tune_matrix.py tune_plan_phase5d.json >> tune-matrix-phase5.log 2>&1
