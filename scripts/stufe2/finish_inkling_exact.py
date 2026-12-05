import json, os, time, shutil, tempfile, signal, importlib.util
H = os.path.dirname(os.path.abspath(__file__))
os.environ.update(BENCH_URL="http://m5max.local:8013/v1", BENCH_MODEL_ID="mlx-community/Inkling-2-Mini-4bit", BENCH_EFFORT="low")
spec = importlib.util.spec_from_file_location('b2', os.path.join(H, 'bench2.py')); b2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(b2)
d = os.path.join(H, 'runs-r5/splash_inkling-2-mini-4bit-low-kvbf16/r5'); work = os.path.join(d, 'work'); html = os.path.join(work, 'index.html')
PID, C0 = 69152, 1796458174
to_c = False
while True:
    try: os.kill(PID, 0)
    except OSError: break
    if time.time() > C0 + 1800:
        os.killpg(os.getpgid(PID), 9); to_c = True; time.sleep(2); break
    time.sleep(5)
def stats(ph):
    o = {"steps": 0, "tokens": 0, "peak": 0}; ts = []
    for l in open(os.path.join(d, f'events-{ph}.jsonl')):
        try: e = json.loads(l)
        except Exception: continue
        ts.append(e.get('timestamp', 0))
        if e.get('type') == 'step_finish':
            tk = e['part'].get('tokens', {}); o['steps'] += 1; o['tokens'] += tk.get('output', 0) + tk.get('reasoning', 0); o['peak'] = max(o['peak'], tk.get('total', 0))
    o['wall_s'] = round((max(ts) - min(ts)) / 1000 + 5, 1) if ts else None
    return o
def t(src, *fl):
    tmp = tempfile.mkdtemp(); shutil.copy(src, tmp + '/index.html'); return b2.test(tmp + '/index.html', *fl)
r = {"model": "splash/inkling-2-mini-4bit-low-kvbf16", "round": 5, "ts": time.strftime("%F %T"), "server": os.environ['BENCH_URL'], "effort": "low", "ctx": 65536,
     "ta": 1500, "tb": 900, "tc": 1800, "td": 1800, "note": "Splash 1.7.6, --kv-format bf16 --cached-states exact; C/D-Limit 30 min", "status": "ok"}
r['a'] = stats('a'); r['a']['test'] = t(os.path.join(d, 'index-a.html'), False)
r['b'] = stats('b'); r['b']['test'] = t(os.path.join(d, 'index-b.html'), True)
r['c'] = stats('c'); r['c']['timeout'] = to_c; r['c']['test'] = t(html, True, True)
print('C', r['c']['test']['score'], 'timeout' if to_c else '', flush=True)
shutil.copy(html, os.path.join(d, 'index-c.html'))
sid = next(json.loads(l).get('sessionID') for l in open(os.path.join(d, 'events-a.jsonl')) if '"sessionID"' in l)
r['d'], _ = b2.oc(work, os.path.join(d, 'opencode-bench.json'), b2.PD, 1800, os.path.join(d, 'events-d.jsonl'), sid)
r['d']['test'] = t(html, True, True, True)
with open(os.path.join(H, 'results-r5.jsonl'), 'a') as fo: fo.write(json.dumps(r, ensure_ascii=False) + "\n")
print('   -> ok ' + ' '.join(f"{p.upper()}={r[p]['test']['score']}" for p in 'abcd'), flush=True)
print('DONE', flush=True)
