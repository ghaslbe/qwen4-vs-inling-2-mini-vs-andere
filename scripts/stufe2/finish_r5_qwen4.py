import json, os, time, shutil, tempfile, importlib.util
H = os.path.dirname(os.path.abspath(__file__))
os.environ.update(BENCH_URL="http://m5max.local:8000/v1", BENCH_MODEL_ID="Qwen4-35B-A3B-4bit", BENCH_KEY_FILE="~/lmstudio-bench/.omlx-key", BENCH_CTX="131072", BENCH_OUT="65536")
spec = importlib.util.spec_from_file_location('b2', os.path.join(H, 'bench2.py')); b2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(b2)
d = os.path.join(H, 'runs-r5/omlx_qwen4-35b-a3b-4bit/r5'); work = os.path.join(d, 'work'); html = os.path.join(work, 'index.html')
PID = 39461
while True:
    try: os.kill(PID, 0)
    except OSError: break
    time.sleep(5)
print('C fertig', time.strftime('%T'), flush=True)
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
def t(src, *fl):
    tmp = tempfile.mkdtemp(); shutil.copy(src, tmp + '/index.html'); return b2.test(tmp + '/index.html', *fl)
r = {"model": "omlx/qwen4-35b-a3b-4bit", "round": 5, "ts": time.strftime("%F %T"), "server": "http://m5max.local:8000/v1 (oMLX 0.8.5)",
     "ctx": 131072, "out": 65536, "ta": 1800, "tb": 1200, "tc": "ohne Limit", "td": "ohne Limit", "status": "ok"}
r['a'] = stats('a'); r['a']['test'] = t(os.path.join(d, 'index-a.html'), False)
r['b'] = stats('b'); r['b']['test'] = t(os.path.join(d, 'index-b.html'), True)
r['c'] = stats('c'); r['c']['test'] = t(html, True, True)
print('C', r['c']['test']['score'], flush=True)
shutil.copy(html, os.path.join(d, 'index-c.html'))
sid = next(json.loads(l).get('sessionID') for l in open(os.path.join(d, 'events-a.jsonl')) if '"sessionID"' in l)
r['d'], _ = b2.oc(work, os.path.join(d, 'opencode-bench.json'), b2.PD, 6 * 3600, os.path.join(d, 'events-d.jsonl'), sid)
r['d']['test'] = t(html, True, True, True)
with open(os.path.join(H, 'results-r5.jsonl'), 'a') as fo: fo.write(json.dumps(r, ensure_ascii=False) + "\n")
print('DONE', ' '.join(f"{p.upper()}={r[p]['test']['score']} ({round(r[p]['wall_s']/60,1)} min)" for p in 'abcd'), flush=True)
