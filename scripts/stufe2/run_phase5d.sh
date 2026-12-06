#!/bin/zsh
cd ~/lmstudio-bench/stage2
while pgrep -f "run_phase5b.sh|run_phase5c.sh" >/dev/null; do sleep 30; done
python3 -u tune_matrix.py tune_plan_phase5d.json >> tune-matrix-phase5.log 2>&1
