#!/usr/bin/env python3
"""Knockout: run rounds, drop models with B < 80% (or no result)."""
import json, os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); SERIES = os.environ.get("BENCH_SERIES", "")
RES = os.path.join(H, f"results{SERIES and '-'+SERIES}.jsonl")
def passed(r):
    b = (r.get("b") or {}).get("test") or {}
    return r.get("status") == "ok" and b.get("pct", 0) >= 80
def results(rnd): return {r["model"]: r for r in map(json.loads, open(RES)) if r["round"] == rnd} if os.path.exists(RES) else {}
alive = sys.argv[2:]; start = int(sys.argv[1])
for rnd in range(start, 4):
    todo = [m for m in alive if m not in results(rnd)]
    if todo: subprocess.run([sys.executable, "-u", os.path.join(H, "bench2.py"), str(rnd)] + todo)
    res = results(rnd)
    out = [m for m in alive if not passed(res.get(m, {}))]
    alive = [m for m in alive if passed(res.get(m, {}))]
    print(f"=== Runde {rnd}: raus {out}; weiter {alive}", flush=True)
    if len(alive) <= 1: break
print("TOURNAMENT DONE", alive, flush=True)
