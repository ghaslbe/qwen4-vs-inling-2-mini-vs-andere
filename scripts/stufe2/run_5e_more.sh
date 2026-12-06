#!/bin/zsh
cd ~/lmstudio-bench/stage2
while pgrep -f switch_to_5e.sh >/dev/null; do sleep 30; done
python3 -u tune_matrix.py tune_plan_phase5e.json >> tune-matrix-phase5.log 2>&1
