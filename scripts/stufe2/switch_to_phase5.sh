#!/bin/zsh
# Phase 4 nach dem laufenden oQ4e-Lauf beenden (dealignai Wdh. 3 entfällt) und die gekürzte Phase 5 starten.
cd ~/lmstudio-bench/stage2
n0=$(grep -c -E -- "->|LOAD_FAILED" tune-matrix-phase4.log)
until [ $(grep -c -E -- "->|LOAD_FAILED" tune-matrix-phase4.log) -gt $n0 ] || grep -q MATRIX_DONE tune-matrix-phase4.log; do sleep 5; done
sleep 2; pkill -f after_phase3.sh; pkill -f "tune_matrix.py tune_plan_phase4.json"; sleep 1; pkill -f "tune_run.py"; pkill -f "opencode run"
echo "Phase 4 beendet $(date +%T)"
python3 -u tune_matrix.py tune_plan_phase5.json > tune-matrix-phase5.log 2>&1
