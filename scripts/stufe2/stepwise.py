"""Run A-D in ONE process like bench2, but pause before B/C/D until RUNDIR/go-<phase> exists. Reports score + OpenRouter cost per phase."""
import json, os, sys, time, shutil, tempfile, subprocess, importlib.util, urllib.request
H = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('b2', os.path.join(H, 'bench2.py')); b2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(b2)
model = sys.argv[1]; d = os.path.join(b2.RUNS, b2.safe(model), 'r5'); work = os.path.join(d, 'work'); html = os.path.join(work, 'index.html')
os.makedirs(work); subprocess.run(['git', 'init', '-q', work])
def usage():
    req = urllib.request.Request('https://openrouter.ai/api/v1/key', headers={'Authorization': 'Bearer ' + b2.EXT_KEY})
    return json.load(urllib.request.urlopen(req, timeout=20))['data']['usage']
cfg = {"$schema": "https://opencode.ai/config.json", "permission": {"bash": "deny", "webfetch": "deny", "external_directory": "deny", "edit": "allow"},
       "provider": {"bench": {"npm": "@ai-sdk/openai-compatible", "name": "bench", "options": {"baseURL": b2.EXT_URL, "apiKey": b2.EXT_KEY},
           "models": {"m": {"id": b2.EXT_ID, "name": model, "limit": {"context": b2.CTX, "output": b2.OUTMAX}, **({"options": {"reasoningEffort": b2.EFFORT}} if b2.EFFORT else {})}}}}}
cp = os.path.join(d, 'opencode-bench.json'); json.dump(cfg, open(cp, 'w'))
r = {"model": model, "round": 5, "ts": time.strftime("%F %T"), "server": b2.EXT_URL, "ctx": b2.CTX, "out": b2.OUTMAX, "mode": "stepwise", "effort": b2.EFFORT}
u0 = usage(); last = u0; sid = None
for ph, prompt, to, flags in (('a', b2.PA, 1800, (False,)), ('b', b2.PB, 1200, (True,)), ('c', b2.PC, 21600, (True, True)), ('d', b2.PD, 21600, (True, True, True))):
    if ph != 'a':
        print(f"WAIT {ph.upper()}", flush=True)
        while not os.path.exists(os.path.join(d, f'go-{ph}')): time.sleep(3)
    o, s = b2.oc(work, cp, prompt, to, os.path.join(d, f'events-{ph}.jsonl'), sid); sid = sid or s
    if o['steps'] == 0:
        print(f"PHASE {ph.upper()} FEHLER: " + open(os.path.join(d, f'events-{ph}.jsonl')).read()[:300], flush=True); break
    shutil.copy(html, os.path.join(d, f'index-{ph}.html')); tmp = tempfile.mkdtemp(); shutil.copy(html, tmp + '/index.html')
    o['test'] = b2.test(tmp + '/index.html', *flags)
    time.sleep(20); u = usage(); o['cost'] = round(u - last, 3); last = u; r[ph] = o
    fails = [k for n in ('logic', 'basic') for k, v in ((o['test'].get(n) or {}).get('checks') or {}).items() if not v]
    print(f"PHASE {ph.upper()}: {o['test']['score']} | {o['wall_s']/60:.1f} min | {o['steps']} Schritte | {o['tokens']} Tokens | Kosten ${o['cost']} gesamt ${round(u-u0,3)} | Fehler {fails}", flush=True)
r['cost_total'] = round(last - u0, 3)
with open(b2.RES, 'a') as f: f.write(json.dumps(r, ensure_ascii=False) + "\n")
print("DONE", flush=True)
