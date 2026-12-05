"""usage: phase.py RUNDIR PHASE(a|b|c|d) [TIMEOUT]  - a: wait for running opencode (pid via --pid); b-d: run phase in same session; then test + cost"""
import json, os, sys, time, shutil, tempfile, importlib.util, urllib.request
H = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('b2', os.path.join(H, 'bench2.py')); b2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(b2)
d, ph = sys.argv[1], sys.argv[2]; to = int(sys.argv[3]) if len(sys.argv) > 3 else 21600
work = os.path.join(d, 'work'); html = os.path.join(work, 'index.html'); cfg = os.path.join(d, 'opencode-bench.json')
def usage():
    k = b2.EXT_KEY; req = urllib.request.Request('https://openrouter.ai/api/v1/key', headers={'Authorization': 'Bearer ' + k})
    return json.load(urllib.request.urlopen(req, timeout=20))['data']['usage']
def stats(ev):
    o = {"steps": 0, "tokens": 0, "input": 0, "cache_read": 0, "peak": 0}; ts = []
    for l in open(ev):
        try: e = json.loads(l)
        except Exception: continue
        ts.append(e.get('timestamp', 0))
        if e.get('type') == 'step_finish':
            tk = e['part'].get('tokens', {}); o['steps'] += 1
            o['tokens'] += tk.get('output', 0) + tk.get('reasoning', 0); o['input'] += tk.get('input', 0)
            o['cache_read'] += (tk.get('cache') or {}).get('read', 0); o['peak'] = max(o['peak'], tk.get('total', 0))
    o['wall_s'] = round((max(ts) - min(ts)) / 1000, 1) if ts else 0
    return o
state = os.path.join(d, 'cost-state.json'); st = json.load(open(state)) if os.path.exists(state) else {"start": 0.0}
if ph == 'a':
    pid = int(sys.argv[4])
    while True:
        try: os.kill(pid, 0)
        except OSError: break
        time.sleep(5)
else:
    sid = next(json.loads(l).get('sessionID') for l in open(os.path.join(d, 'events-a.jsonl')) if '"sessionID"' in l)
    b2.oc(work, cfg, {'b': b2.PB, 'c': b2.PC, 'd': b2.PD}[ph], to, os.path.join(d, f'events-{ph}.jsonl'), sid)
shutil.copy(html, os.path.join(d, f'index-{ph}.html'))
tmp = tempfile.mkdtemp(); shutil.copy(html, tmp + '/index.html')
t = b2.test(tmp + '/index.html', ph != 'a', ph in 'cd', ph == 'd')
s = stats(os.path.join(d, f'events-{ph}.jsonl')); u = usage()
s['cost_phase'] = round(u - st.get('last', st['start']), 3); s['cost_total'] = round(u - st['start'], 3); st['last'] = u; st[ph] = {**s, 'test': t}
json.dump(st, open(state, 'w'))
fails = [k for n in ('logic', 'basic') for k, v in ((t.get(n) or {}).get('checks') or {}).items() if not v]
print(f"PHASE {ph.upper()}: {t['score']} | {s['wall_s']/60:.1f} min | {s['steps']} Schritte | out {s['tokens']} | in {s['input']} (cache {s['cache_read']}) | Kosten Phase ${s['cost_phase']} gesamt ${s['cost_total']} | Fehler {fails}", flush=True)
