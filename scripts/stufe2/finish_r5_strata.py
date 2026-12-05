import json, os, time, signal, subprocess, importlib.util
H = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('b2', os.path.join(H, 'bench2.py')); b2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(b2)
d = os.path.join(H, 'runs-r5/strata_qwen3.8-flash-next-iq3_s/r5'); PID = 17701; DEADLINE = time.time() + 15 * 60
to = False
while True:
    try: os.kill(PID, 0)
    except OSError: break
    if time.time() > DEADLINE:
        os.killpg(os.getpgid(PID), 9); to = True; break
    time.sleep(5)
def stats(ph):
    o = {"steps": 0, "tokens": 0, "peak": 0, "tools": {}}; ts = []
    for l in open(os.path.join(d, f'events-{ph}.jsonl')):
        try: e = json.loads(l)
        except Exception: continue
        ts.append(e.get('timestamp', 0))
        if e.get('type') == 'step_finish':
            tk = e['part'].get('tokens', {}); o['steps'] += 1
            o['tokens'] += tk.get('output', 0) + tk.get('reasoning', 0); o['peak'] = max(o['peak'], tk.get('total', 0))
        elif e.get('type') == 'tool_use':
            tn = e['part'].get('tool'); o['tools'][tn] = o['tools'].get(tn, 0) + 1
    o['wall_s'] = round((max(ts) - min(ts)) / 1000 + 5, 1) if ts else None; o['timeout'] = False
    o['tps_total'] = round(o['tokens'] / o['wall_s'], 1) if o['wall_s'] else None
    return o
r = {"model": "strata/qwen3.8-flash-next-iq3_s", "round": 5, "ts": time.strftime("%F %T"), "ta": 720, "tb": 720, "tc": 1200, "td": "1500+900 (verlängert)",
     "server": "http://m5max.local:47832/v1", "status": "ok", "note": "D-Limit auf Wunsch verlängert; Dauer aus Event-Zeitstempeln"}
for ph, f, fl in (('a', 'index-a.html', (False,)), ('b', 'index-b.html', (True,)), ('c', 'index-c.html', (True, True)), ('d', 'work/index.html', (True, True, True))):
    r[ph] = stats(ph); r[ph]['test'] = b2.test(os.path.join(d, f), *fl)
r['d']['timeout'] = to
with open(os.path.join(H, 'results-r5.jsonl'), 'a') as fo: fo.write(json.dumps(r, ensure_ascii=False) + "\n")
print('DONE', 'timeout' if to else 'fertig', ' '.join(f"{p.upper()}={r[p]['test']['score']} ({r[p]['wall_s']}s)" for p in 'abcd'))
