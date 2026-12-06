#!/usr/bin/env python3
"""Stage 2: harder task + follow-up, knockout rounds. usage: bench2.py ROUND model1 model2 ..."""
import json, os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bench import api, unload_all, decode_speed, safe, B
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(H)
SERIES = os.environ.get("BENCH_SERIES", "")
RES = os.path.join(H, f"results{SERIES and '-'+SERIES}.jsonl")
RUNS = os.path.join(H, f"runs{SERIES and '-'+SERIES}")
EFFORT = os.environ.get("BENCH_EFFORT")  # e.g. low
EXT_URL = os.environ.get("BENCH_URL")      # external OpenAI-compatible server, e.g. http://host:47832/v1
EXT_ID = os.environ.get("BENCH_MODEL_ID")  # model id on that server
KEYF = os.environ.get("BENCH_KEY_FILE")
EXT_KEY = open(os.path.expanduser(KEYF)).read().strip() if KEYF else None

def ext_speed():
    import urllib.request
    t = time.time(); first = None; n = 0
    req = urllib.request.Request(EXT_URL + "/chat/completions", data=json.dumps({"model": EXT_ID, "stream": True, "max_tokens": 300,
        "messages": [{"role": "user", "content": "Schreibe einen kurzen Absatz über Gameboy-Spiele."}]}).encode(), headers={"Content-Type": "application/json", **({"Authorization": "Bearer " + EXT_KEY} if EXT_KEY else {})})
    with urllib.request.urlopen(req, timeout=600) as r:
        for line in r:
            line = line.decode().strip()
            if not line.startswith("data:") or line.endswith("[DONE]"): continue
            ch = (json.loads(line[5:]).get("choices") or [{}])[0].get("delta", {})
            if ch.get("content") or ch.get("reasoning_content") or ch.get("reasoning"): n += 1; first = first or time.time()
    return {"tps": round(n / (time.time() - first), 1) if first else None, "ttft": round(first - t, 2) if first else None, "note": "stream chunks/s"}
PA = open(os.path.join(H, "prompt-a.txt")).read(); PB = open(os.path.join(H, "prompt-b.txt")).read(); PC = open(os.path.join(H, "prompt-c.txt")).read()
PD = open(os.path.join(H, "prompt-d.txt")).read()
TD = int(os.environ.get("BENCH_TD", 0))
TC = int(os.environ.get("BENCH_TC", 0))  # >0: run hard phase C
TA, TB, CTX = int(os.environ.get("BENCH_TA", 1500)), int(os.environ.get("BENCH_TB", 900)), int(os.environ.get("BENCH_CTX", 65536))
OUTMAX = int(os.environ.get("BENCH_OUT", 32768))

def oc(work, cfg, prompt, timeout, ev, session=None):
    cmd = ["opencode", "run", "--auto", "--format", "json", "--dir", work, "-m", "bench/m"]
    if session: cmd += ["--session", session]
    t = time.time()
    with open(ev, "w") as fo, open(ev + ".err", "w") as fe:
        p = subprocess.Popen(cmd + [prompt], cwd=work, env=dict(os.environ, OPENCODE_CONFIG=cfg, **({"OPENCODE_EXPERIMENTAL_OUTPUT_TOKEN_MAX": str(OUTMAX)} if OUTMAX > 32768 else {})), stdout=fo, stderr=fe,
                             stdin=subprocess.DEVNULL, start_new_session=True)
        try: p.wait(timeout); to = False
        except subprocess.TimeoutExpired: os.killpg(p.pid, 9); p.wait(); to = True
    o = {"wall_s": round(time.time() - t, 1), "timeout": to, "steps": 0, "tokens": 0, "peak": 0, "tools": {}}
    sid = None
    for line in open(ev):
        try: e = json.loads(line)
        except Exception: continue
        sid = sid or e.get("sessionID")
        if e.get("type") == "step_finish":
            tk = e["part"].get("tokens", {}); o["steps"] += 1
            o["tokens"] += tk.get("output", 0) + tk.get("reasoning", 0); o["peak"] = max(o["peak"], tk.get("total", 0))
        elif e.get("type") == "tool_use":
            tn = e["part"].get("tool"); o["tools"][tn] = o["tools"].get(tn, 0) + 1
    o["tps_total"] = round(o["tokens"] / o["wall_s"], 1) if o["wall_s"] else None
    return o, sid

def test(html, followup, hard=False, hard2=False):
    out = {}
    for name, cmd in (("logic", ["node", os.path.join(H, "test_logic.mjs"), html] + (["--hard2"] if hard2 else ["--hard"] if hard else ["--followup"] if followup else [])),
                      ("basic", ["node", os.path.join(ROOT, "test_game.mjs"), html])):
        try:
            tr = subprocess.run(cmd, capture_output=True, text=True, timeout=240)
            out[name] = json.loads(tr.stdout.strip().splitlines()[-1])
        except subprocess.TimeoutExpired:
            subprocess.run(["pkill", "-f", "chrome-headless-shell"]); out[name] = {"passed": 0, "total": 0, "errors": ["Browser hängt"]}
        except Exception as e: out[name] = {"passed": 0, "total": 0, "errors": [str(e)[:150]]}
    p = out["logic"].get("passed", 0) + out["basic"].get("passed", 0)
    t = (30 if hard2 else 22 if hard else 17 if followup else 15) + 11
    out["score"] = f"{p}/{t}"; out["pct"] = round(100 * p / t)
    return out

SEED = os.environ.get("BENCH_SEED")            # fester Seed je Anfrage (für reproduzierbare Paarvergleiche)
FIXWORK = os.environ.get("BENCH_FIXED_WORK")   # fester Arbeitsordner: opencode nennt den Pfad im Systemprompt, er muss für gleiche Verläufe gleich sein
ONLY_A = os.environ.get("BENCH_ONLY_A")

def run(model, rnd):
    r = _run(model, rnd)
    if FIXWORK:
        d = os.path.join(RUNS, safe(model), f"r{rnd}"); subprocess.run(["rm", "-rf", os.path.join(d, "work")]); subprocess.run(["cp", "-R", FIXWORK, os.path.join(d, "work")])
    return r

def _run(model, rnd):
    r = {"model": model, "round": rnd, "ts": time.strftime("%F %T"), "effort": EFFORT, "ta": TA, "tb": TB, **({"seed": int(SEED)} if SEED else {})}
    d = os.path.join(RUNS, safe(model), f"r{rnd}"); subprocess.run(["rm", "-rf", d]); work = FIXWORK or os.path.join(d, "work"); subprocess.run(["rm", "-rf", work]); os.makedirs(work); os.makedirs(d, exist_ok=True)
    subprocess.run(["git", "init", "-q", work])
    if EXT_URL:
        ctx = CTX; r["ctx"] = ctx; r["server"] = EXT_URL; iid = EXT_ID; base = EXT_URL
        try: r["decode"] = ext_speed()
        except Exception as e: r["decode"] = {"error": str(e)[:150]}
    else:
        base = B + "/v1"
        meta = next((m for m in api("/api/v1/models")["models"] if m["key"] == model), {})
        ctx = min(CTX, meta.get("max_context_length") or CTX); r["ctx"] = ctx
        try:
            unload_all(); lr = api("/api/v1/models/load", {"model": model, "context_length": ctx}, 900); iid = lr["instance_id"]
        except Exception as e:
            r["status"] = "load_failed"; r["error"] = str(e)[:200]; return r
        try: r["decode"] = decode_speed(iid)
        except Exception as e: r["decode"] = {"error": str(e)[:150]}
    cfg = {"$schema": "https://opencode.ai/config.json",
           "permission": {"bash": "deny", "webfetch": "deny", "external_directory": "deny", "edit": "allow", **({"task": "deny"} if os.environ.get("BENCH_DENY_TASK") else {})},
           "provider": {"bench": {"npm": "@ai-sdk/openai-compatible", "name": "bench", "options": {"baseURL": base, **({"apiKey": EXT_KEY} if EXT_KEY else {})},
               "models": {"m": {"id": iid, "name": "bench-model" if SEED else model, "limit": {"context": ctx, "output": max(4096, min(OUTMAX, ctx - 14000))},
               **({"options": {**({"reasoningEffort": EFFORT} if EFFORT else {}), **({"seed": int(SEED)} if SEED else {})}} if EFFORT or SEED else {})}}}}}
    if os.environ.get("BENCH_STEPS"): cfg["agent"] = {"build": {"steps": int(os.environ["BENCH_STEPS"])}}   # Phase 5: opencode-Schrittgrenze je Auftrag
    if os.environ.get("BENCH_BROWSER_TOOL"):   # Phase 4: Selbsttest über ein Browser-Werkzeug (keine Shell)
        cfg["mcp"] = {"browser": {"type": "local", "command": ["node", os.path.join(H, "browser_mcp.mjs")], "enabled": True,
                                  "environment": {"WORK_DIR": work, "BROWSER_TOOL_LOG": os.path.join(d, "browser-tool.jsonl"), **({"BROWSER_TOOL_LIMIT": os.environ["BENCH_BROWSER_LIMIT"]} if os.environ.get("BENCH_BROWSER_LIMIT") else {}), **({"BROWSER_TOOL_COUNTDOWN": os.environ["BENCH_BROWSER_COUNTDOWN"]} if os.environ.get("BENCH_BROWSER_COUNTDOWN") else {})}}}
    cp = os.path.join(d, "opencode-bench.json"); json.dump(cfg, open(cp, "w"))
    html = os.path.join(work, "index.html")
    r["a"], sid = oc(work, cp, PA, TA, os.path.join(d, "events-a.jsonl"))
    if not os.path.exists(html): r["status"] = "no_file"; return r
    r["a"]["test"] = test(html, False)
    subprocess.run(["cp", html, os.path.join(d, "index-a.html")])
    if ONLY_A: r["status"] = "ok_a"; return r
    if sid:
        r["b"], _ = oc(work, cp, PB, TB, os.path.join(d, "events-b.jsonl"), sid)
        r["b"]["test"] = test(html, True)
        if TC:
            subprocess.run(["cp", html, os.path.join(d, "index-b.html")])
            r["c"], _ = oc(work, cp, PC, TC, os.path.join(d, "events-c.jsonl"), sid)
            r["c"]["test"] = test(html, True, True)
            if TD:
                subprocess.run(["cp", html, os.path.join(d, "index-c.html")])
                r["d"], _ = oc(work, cp, PD, TD, os.path.join(d, "events-d.jsonl"), sid)
                r["d"]["test"] = test(html, True, True, True)
    r["status"] = "ok"
    return r

if __name__ == "__main__":
    rnd = int(sys.argv[1])
    for i, m in enumerate(sys.argv[2:], 1):
        print(f"[R{rnd} {i}/{len(sys.argv)-2}] {m} ...", flush=True)
        res = run(m, rnd)
        with open(RES, "a") as f: f.write(json.dumps(res, ensure_ascii=False) + "\n")
        a = (res.get("a") or {}).get("test", {}); b = (res.get("b") or {}).get("test", {}); c = (res.get("c") or {}).get("test", {}); dd = (res.get("d") or {}).get("test", {})
        print(f"   -> {res['status']} A={a.get('score')} B={b.get('score')} C={c.get('score')} D={dd.get('score')} tps={(res.get('decode') or {}).get('tps')} "
              f"steps={(res.get('a') or {}).get('steps')}+{(res.get('b') or {}).get('steps')} "
              f"wall={(res.get('a') or {}).get('wall_s')}+{(res.get('b') or {}).get('wall_s')}+{(res.get('c') or {}).get('wall_s')}s", flush=True)
    (None if EXT_URL else unload_all()); print("DONE", flush=True)
