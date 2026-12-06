#!/bin/zsh
# Nach dem laufenden Lauf die Phase-5-Matrix mit erweitertem Plan neu starten (fertige Läufe werden übersprungen).
cd ~/lmstudio-bench/stage2
n0=$(grep -c -E -- "->|LOAD_FAILED" tune-matrix-phase5.log)
until [ $(grep -c -E -- "->|LOAD_FAILED" tune-matrix-phase5.log) -gt $n0 ]; do sleep 5; done
sleep 2; pkill -f "tune_matrix.py tune_plan_phase5.json"; sleep 1; pkill -f "tune_run.py"; pkill -f "opencode run"; sleep 5
echo "Neustart $(date +%T)" >> tune-matrix-phase5.log
python3 -u tune_matrix.py tune_plan_phase5.json >> tune-matrix-phase5.log 2>&1
