#!/bin/zsh
cd ~/lmstudio-bench/stage2
echo "Neustart ohne Inkling $(date +%T)" >> tune-matrix-phase5.log
python3 -u tune_matrix.py tune_plan_phase5.json >> tune-matrix-phase5.log 2>&1
python3 -u tune_matrix.py tune_plan_phase5_inkling.json >> tune-matrix-phase5.log 2>&1
