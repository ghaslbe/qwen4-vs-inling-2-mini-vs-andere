#!/usr/bin/env python3
"""Re-run test_game.mjs on all finished models and update results.jsonl in place."""
import json, os, subprocess
H = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(H, "results.jsonl")
rows = [json.loads(l) for l in open(RES) if l.strip()]
for r in rows:
    d = os.path.join(H, "runs", __import__("re").sub(r"[^A-Za-z0-9._-]+", "_", r["model"]), "work")
    html = os.path.join(d, "index.html")
    if not os.path.exists(html): continue
    try:
        tr = subprocess.run(["node", os.path.join(H, "test_game.mjs"), html], capture_output=True, text=True, timeout=180)
    except subprocess.TimeoutExpired:
        subprocess.run(["pkill", "-f", "chrome-headless-shell"]); 
        r["test"] = {"passed": 0, "total": 11, "checks": {}, "errors": ["Browser hängt (Endlosschleife?)"]}; r["status"] = "ok"
        print(r["model"], "HANG", flush=True); continue
    try: r["test"] = json.loads(tr.stdout.strip().splitlines()[-1]); r["status"] = "ok"
    except Exception as e: print("fail", r["model"], e); continue
    print(r["model"], f'{r["test"]["passed"]}/{r["test"]["total"]}', flush=True)
# re-read to keep lines appended meanwhile by the running bench
cur = [json.loads(l) for l in open(RES) if l.strip()]
upd = {r["model"]: r for r in rows}
with open(RES, "w") as f:
    for r in cur: f.write(json.dumps(upd.get(r["model"], r), ensure_ascii=False) + "\n")
