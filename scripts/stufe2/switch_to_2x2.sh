#!/bin/bash
# nach dem laufenden Lauf: Phase-2-Reihe anhalten, erst den 2x2-Vergleich fahren, danach Phase 2 fortsetzen
cd "$(dirname "$0")"
n0=$(grep -c -- "->" tune-matrix-phase2.log)
until [ $(grep -c -- "->" tune-matrix-phase2.log) -gt $n0 ]; do sleep 5; done
pkill -f "tune_matrix[.]py"; sleep 1; pkill -f "tune_run[.]py"; sleep 5
python3 -u tune_matrix.py tune_plan_2x2.json > tune-matrix-2x2.log 2>&1
python3 -u tune_matrix.py tune_plan_phase2.json >> tune-matrix-phase2.log 2>&1
