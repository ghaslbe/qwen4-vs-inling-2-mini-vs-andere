#!/bin/zsh
cd ~/lmstudio-bench/stage2
until grep -q MATRIX_DONE tune-matrix-phase4.log 2>/dev/null; do sleep 60; done
pkill -f after_phase3.sh
python3 -u tune_matrix.py tune_plan_phase5.json > tune-matrix-phase5.log 2>&1
