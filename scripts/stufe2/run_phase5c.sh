#!/bin/zsh
cd ~/lmstudio-bench/stage2
while pgrep -f run_phase5b.sh >/dev/null; do sleep 30; done
python3 -u tune_matrix.py tune_plan_phase5c.json >> tune-matrix-phase5.log 2>&1
