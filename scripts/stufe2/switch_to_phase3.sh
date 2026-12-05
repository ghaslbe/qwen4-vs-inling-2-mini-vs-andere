#!/bin/zsh
# Wartet, bis die erste Runde von Phase 2 durch ist (letzte Konfiguration oq4e-high), beendet dann Phase 2 und startet Phase 3.
cd ~/lmstudio-bench/stage2
until grep -A1 "m-oq4e-high-bf16-pp05-b32k-w1" tune-matrix-phase2.log | grep -q -E -- "->|LOAD_FAILED"; do sleep 20; done
pkill -f "run_seed_then_2x2.sh"; pkill -f "tune_matrix.py tune_plan_phase2.json"; sleep 3; pkill -f "tune_run.py" 
python3 -u tune_matrix.py tune_plan_phase3.json > tune-matrix-phase3.log 2>&1
