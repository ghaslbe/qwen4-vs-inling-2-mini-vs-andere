#!/usr/bin/env python3
"""Testreihe mit Parametervariationen: führt jede Konfiguration aus einem Plan n-mal aus (bereits vorhandene Wiederholungen werden übersprungen).
usage: tune_matrix.py plan.json      Plan: {"repeats": 3, "models": {...}, "configs": [{"id": "...", "model": "...", "effort": "low", "kv": "bf16", "presence": 0.5, "budget": 16384}]}"""
import json, os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); plan = json.load(open(sys.argv[1])); N = plan.get('repeats', 3)
def done(label):
    return any(json.loads(l)['model'] == 'splash/' + label for l in open(os.path.join(H, 'results-r5.jsonl')))
SEEDS = plan.get('seeds')   # gleiche Seed-Liste für alle Konfigurationen: Wiederholung n nutzt seeds[n-1]
if SEEDS: N = len(SEEDS)
for rep in range(1, N + 1):          # erst alle Konfigurationen einmal, dann die zweite Wiederholung usw.
    for c in plan['configs']:
        m = plan['models'][c['model']]; label = f"m-{c['id']}-seed{SEEDS[rep-1]}" if SEEDS else f"m-{c['id']}-w{rep}"
        if done(label): continue
        args = f"--reasoning-effort {c['effort']}" if c.get('force_effort') else f"--default-reasoning-effort {c['effort']}"
        if c.get('kv', 'int8') == 'bf16': args += ' --kv-format bf16 --cached-states exact'
        if c.get('presence') is not None: args += f" --sampling-default presence_penalty={c['presence']}"
        if c.get('budget'): args += f" --thinking-token-budget {c['budget']}"
        if c.get('temperature') is not None: args += f" --sampling-default temperature={c['temperature']}"
        if c.get('top_p') is not None: args += f" --sampling-default top_p={c['top_p']}"
        desc = f"{c['model']}: {c['effort']}, KV {c.get('kv', 'int8')}, presence {c.get('presence', 'Standard')}, Budget {c.get('budget') or 'ohne'}{', Temp ' + str(c['temperature']) if c.get('temperature') is not None else ''}{', ohne Unteragenten' if c.get('deny_task') else ''}{', mit Browser-Werkzeug' if c.get('browser') else ''}{' (max. ' + str(c['browser_limit']) + ' Aufrufe' + ((', Countdown' + (' v' + str(c['countdown']) if c['countdown'] is not True else '')) if c.get('countdown') else '') + ')' if c.get('browser_limit') else ''}{', top_p ' + str(c['top_p']) if c.get('top_p') is not None else ''}{', opencode steps ' + str(c['steps']) if c.get('steps') else ''}{', nur A+B' if c.get('only_ab') else ''} ({'Seed ' + str(SEEDS[rep-1]) if SEEDS else 'Wdh. ' + str(rep)})"
        env = dict(os.environ, TUNE_MODEL_DIR=m['dir'], TUNE_MODEL_ID=m['id'], **({'TUNE_SEED': str(SEEDS[rep-1])} if SEEDS else {}), **({'TUNE_CTX': str(c['ctx'])} if c.get('ctx') else {}), **({'BENCH_DENY_TASK': '1'} if c.get('deny_task') else {}), **({'BENCH_BROWSER_TOOL': '1'} if c.get('browser') else {}), **({'TUNE_DRAFT': m['draft']} if m.get('draft') else {}), **({'BENCH_BROWSER_LIMIT': str(c['browser_limit'])} if c.get('browser_limit') else {}), **({'TUNE_TC': '0'} if c.get('only_ab') else {}), **({'BENCH_STEPS': str(c['steps'])} if c.get('steps') else {}), **({'BENCH_BROWSER_COUNTDOWN': str(c['countdown'] if c['countdown'] is not True else 1)} if c.get('countdown') else {}))
        subprocess.run([sys.executable, '-u', os.path.join(H, 'tune_run.py'), label, c['effort'], args, desc], env=env)
print('MATRIX_DONE', flush=True)
