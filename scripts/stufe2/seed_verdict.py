#!/usr/bin/env python3
"""Vergleicht die beiden Seed-Testläufe (gleicher Seed, gleiche Einstellungen, nur Aufgabe A). Gleich = Seed wirkt und der Ablauf ist reproduzierbar."""
import json, os, hashlib
H = os.path.dirname(os.path.abspath(__file__)); out = []
def info(n):
    d = os.path.join(H, 'runs-seedtest', f'splash_seedtest-{n}', 'r5'); f = os.path.join(d, 'index-a.html')
    h = hashlib.sha256(open(f, 'rb').read()).hexdigest()[:16] if os.path.exists(f) else None
    steps = []
    for l in open(os.path.join(d, 'events-a.jsonl')):
        try: e = json.loads(l)
        except Exception: continue
        if e.get('type') == 'step_finish': tk = e['part'].get('tokens', {}); steps.append((tk.get('output', 0), tk.get('reasoning', 0)))
    return h, steps
a, b = info(1), info(2)
same = a[0] is not None and a[0] == b[0] and a[1] == b[1]
print('Lauf 1:', a[0], a[1]); print('Lauf 2:', b[0], b[1])
print('SEED_OK' if same else 'SEED_FAIL')
