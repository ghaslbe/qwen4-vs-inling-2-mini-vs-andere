#!/bin/bash
# nach dem laufenden Lauf: Reihe anhalten, Seed-Test (2x Aufgabe A mit gleichem Seed), dann 2x2 (mit Seeds, falls reproduzierbar), dann Phase 2 fortsetzen
cd "$(dirname "$0")"
n0=$(grep -c -- "->" tune-matrix-phase2.log)
until [ $(grep -c -- "->" tune-matrix-phase2.log) -gt $n0 ]; do sleep 5; done
pkill -f "tune_matrix[.]py"; sleep 1; pkill -f "tune_run[.]py"; sleep 5
OQ="TUNE_MODEL_DIR=/Volumes/T7minimac/lm-studio-models/mlx-community/Qwen4-35B-A3B-oQ4e-mtp TUNE_MODEL_ID=mlx-community/Qwen4-35B-A3B-oQ4e-mtp"
ARGS="--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768"
for n in 1 2; do env $OQ TUNE_SERIES=seedtest TUNE_SEED=42 BENCH_ONLY_A=1 python3 -u tune_run.py seedtest-$n low "$ARGS" "Seed-Test $n: oQ4e, Seed 42, nur Aufgabe A"; done > seed-test.log 2>&1
python3 seed_verdict.py >> seed-test.log 2>&1
if grep -q SEED_OK seed-test.log; then python3 -u tune_matrix.py tune_plan_2x2_seed.json > tune-matrix-2x2.log 2>&1
else python3 -u tune_matrix.py tune_plan_2x2.json > tune-matrix-2x2.log 2>&1; fi
python3 -u tune_matrix.py tune_plan_phase2.json >> tune-matrix-phase2.log 2>&1
