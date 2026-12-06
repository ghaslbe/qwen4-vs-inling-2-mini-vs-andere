#!/usr/bin/env python3
"""Ein Tuning-Lauf: Splash mit gegebenen Argumenten starten, Runde 5 laufen lassen, Ergebnis mit Einstellungen speichern.
usage: tune_run.py LABEL EFFORT "SPLASH_ARGS" "BESCHREIBUNG"   (env: TUNE_CTX, TUNE_OUT)"""
import json, os, sys, time, subprocess, urllib.request, importlib.util
H = os.path.dirname(os.path.abspath(__file__))
label, effort, sargs, desc = sys.argv[1:5]
MDIR = os.environ.get('TUNE_MODEL_DIR', '/Volumes/T7minimac/lm-studio-models/mlx-community/Qwen4-35B-A3B-4bit'); MID = os.environ.get('TUNE_MODEL_ID', 'mlx-community/Qwen4-35B-A3B-4bit')
ctx = int(os.environ.get('TUNE_CTX', 131072)); out = int(os.environ.get('TUNE_OUT', 65536))
SEEDV = os.environ.get('TUNE_SEED')
if SEEDV: sargs += ' --verify-rows all'; os.environ.update(BENCH_SEED=SEEDV, BENCH_FIXED_WORK=os.path.join(H, 'seedwork', 'work'))
os.environ.update(BENCH_SERIES=os.environ.get('TUNE_SERIES', 'r5'), BENCH_URL='http://m5max.local:8013/v1', BENCH_MODEL_ID=MID,
                  BENCH_EFFORT=effort, BENCH_CTX=str(ctx), BENCH_OUT=str(out), BENCH_TA='1800', BENCH_TB='1200', BENCH_TC=os.environ.get('TUNE_TC', '21600'), BENCH_TD=os.environ.get('TUNE_TD', '21600'))
SSH = ['ssh', '-o', 'IdentitiesOnly=yes', '-i', os.path.expanduser('~/.ssh/id_ed25519'), 'USER@m5max.local']
subprocess.run(SSH + ['for p in $(pgrep -f "server.server|install.launcher serve"); do kill -INT $p; done; for i in $(seq 1 30); do pgrep -f "server.server|install.launcher serve" >/dev/null || break; sleep 2; done'])
subprocess.run(SSH + [f'cd ~/splash-176/splash-1.7.6-arm64-macos26 && nohup python/bin/python3 -m install.launcher serve --model {MID} '
    f"--model-dir '{MDIR}' --draft-model" f' {os.environ.get("TUNE_DRAFT", "~/splash-176/draft-qwen4")} {sargs} '
    f'--host 0.0.0.0 --port 8013 --max-context {ctx} --language-only --no-webui > ~/splash-176/serve-{label}.log 2>&1 < /dev/null &'])
for _ in range(120):
    try:
        if '"id"' in urllib.request.urlopen('http://m5max.local:8013/v1/models', timeout=3).read().decode(): break
    except Exception: pass
    time.sleep(5)
else:
    print('LOAD_FAILED', flush=True); sys.exit(1)
spec = importlib.util.spec_from_file_location('b2', os.path.join(H, 'bench2.py')); b2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(b2)
model = 'splash/' + label
print(f'[TUNE] {model}: {desc}', flush=True)
r = b2.run(model, 5); r['tune'] = {'model': MID, **({'deny_task': True} if os.environ.get('BENCH_DENY_TASK') else {}), **({'browser_tool': True} if os.environ.get('BENCH_BROWSER_TOOL') else {}), **({'browser_limit': int(os.environ['BENCH_BROWSER_LIMIT'])} if os.environ.get('BENCH_BROWSER_LIMIT') else {}), **({'countdown': os.environ['BENCH_BROWSER_COUNTDOWN']} if os.environ.get('BENCH_BROWSER_COUNTDOWN') else {}), **({'seed': int(SEEDV)} if SEEDV else {}), 'desc': desc, 'effort': effort, 'splash_args': sargs, 'ctx': ctx, 'out': out, **({'tasks': 'ab'} if os.environ.get('TUNE_TC') == '0' else {}), **({'steps': int(os.environ['BENCH_STEPS'])} if os.environ.get('BENCH_STEPS') else {})}
try:  # Speicherbedarf des Splash-Prozesses am Ende des Laufs (Spitzenwert seit Start)
    fp = subprocess.run(SSH + ['footprint $(pgrep -x splash | head -1) | grep -i phys_footprint'], capture_output=True, text=True, timeout=60).stdout
    r['tune']['mem'] = {l.split(':')[0].strip(): l.split(':')[1].strip() for l in fp.strip().splitlines() if ':' in l}
except Exception as e: r['tune']['mem'] = {'error': str(e)}
with open(b2.RES, 'a') as f: f.write(json.dumps(r, ensure_ascii=False) + '\n')
sc = [((r.get(p) or {}).get('test') or {}).get('score') for p in 'abcd']
print(f"   -> {r['status']} A={sc[0]} B={sc[1]} C={sc[2]} D={sc[3]}", flush=True)
subprocess.run(['python3', os.path.join(H, 'make_r5_md.py')], capture_output=True)
print('DONE', flush=True)
