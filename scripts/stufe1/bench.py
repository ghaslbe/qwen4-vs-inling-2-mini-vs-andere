#!/usr/bin/env python3
"""Benchmark all LM Studio models on .191 with an opencode coding task."""
import json, os, subprocess, sys, time, urllib.request, re
B = "http://m5max.local:1234"
HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, "runs"); os.makedirs(RUNS, exist_ok=True)
RES = os.path.join(HERE, "results.jsonl")
PROMPT = open(os.path.join(HERE, "prompt.txt")).read()
TIMEOUT = int(os.environ.get("BENCH_TIMEOUT", 1200))
CTX = 65536
KEEP = {"gemma-4-26b-a4b-it@mxfp4"}  # in use by someone else: never unload

def api(path, data=None, timeout=900):
    req = urllib.request.Request(B + path, data=json.dumps(data).encode() if data is not None else None,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())

def unload_all():
    for m in api("/api/v1/models")["models"]:
        for inst in m.get("loaded_instances") or []:
            iid = inst.get("id") or inst.get("instance_id")
            if iid in KEEP: continue
            try: api("/api/v1/models/unload", {"instance_id": iid}, 120)
            except Exception as e: print("unload fail", iid, e, flush=True)
    # v0 view sometimes shows instances v1 does not
    for m in api("/api/v0/models")["data"]:
        if m.get("state") == "loaded" and m["id"] not in KEEP:
            try: api("/api/v1/models/unload", {"instance_id": m["id"]}, 120)
            except Exception: pass

def safe(s): return re.sub(r"[^A-Za-z0-9._-]+", "_", s)

def decode_speed(iid):
    t = time.time()
    r = api("/api/v0/chat/completions", {"model": iid, "max_tokens": 300, "temperature": 0.2,
            "messages": [{"role": "user", "content": "Schreibe einen kurzen Absatz über Gameboy-Spiele."}]}, 600)
    st = r.get("stats") or {}
    return {"tps": st.get("tokens_per_second"), "ttft": st.get("time_to_first_token"),
            "gen_tokens": (r.get("usage") or {}).get("completion_tokens"), "wall": round(time.time() - t, 1)}

def run_model(m):
    key = m["key"]; out = {"model": key, "size_gb": round(m.get("size_bytes", 0) / 2**30, 1), "ts": time.strftime("%F %T")}
    d = os.path.join(RUNS, safe(key)); os.makedirs(d, exist_ok=True)
    for f in os.listdir(d):
        if f not in ("events.jsonl",): pass
    ctx = min(CTX, m.get("max_context_length") or CTX); out["ctx"] = ctx
    try:
        unload_all()
        t = time.time()
        lr = api("/api/v1/models/load", {"model": key, "context_length": ctx}, 900)
        iid = lr.get("instance_id"); out["load_s"] = round(time.time() - t, 1)
        if not iid: raise RuntimeError(json.dumps(lr)[:200])
        try:
            out["ctx_loaded"] = next((x.get("loaded_context_length") for x in api("/api/v0/models")["data"] if x["id"] == iid), None)
        except Exception: pass
    except Exception as e:
        out["status"] = "load_failed"; out["error"] = str(e)[:300]; return out
    try: out["decode"] = decode_speed(iid)
    except Exception as e: out["decode"] = {"error": str(e)[:200]}
    cfg = {"$schema": "https://opencode.ai/config.json",
           "permission": {"bash": "deny", "webfetch": "deny", "external_directory": "deny", "edit": "allow"},
           "provider": {"bench": {"npm": "@ai-sdk/openai-compatible", "name": "bench",
               "options": {"baseURL": B + "/v1"},
               "models": {"m": {"id": iid, "name": key, "limit": {"context": ctx, "output": max(4096, min(32768, ctx - 14000))}}}}}}
    cp = os.path.join(d, "opencode-bench.json"); json.dump(cfg, open(cp, "w"))
    work = os.path.join(d, "work")
    if os.path.exists(work): subprocess.run(["rm", "-rf", work])
    os.makedirs(work)
    subprocess.run(["git", "init", "-q", work])
    ev = os.path.join(d, "events.jsonl")
    env = dict(os.environ, OPENCODE_CONFIG=cp)
    t = time.time()
    with open(ev, "w") as fo, open(os.path.join(d, "stderr.txt"), "w") as fe:
        p = subprocess.Popen(["opencode", "run", "--auto", "--format", "json", "--dir", work, "-m", "bench/m", PROMPT],
                             cwd=work, env=env, stdout=fo, stderr=fe, stdin=subprocess.DEVNULL, start_new_session=True)
        try: p.wait(TIMEOUT); out["timeout"] = False
        except subprocess.TimeoutExpired:
            os.killpg(p.pid, 9); p.wait(); out["timeout"] = True
    out["wall_s"] = round(time.time() - t, 1)
    written = []; peak = 0; steps = 0; tok_out = 0; tok_reason = 0; gen_time = 0.0; tools = {}; start = None; errs = []
    for line in open(ev):
        try: e = json.loads(line)
        except Exception: continue
        ty = e.get("type")
        if ty == "step_start": start = e["timestamp"]
        elif ty == "step_finish":
            steps += 1; tk = e["part"].get("tokens", {})
            tok_out += tk.get("output", 0); tok_reason += tk.get("reasoning", 0)
            peak = max(peak, tk.get("total", 0))
            if start: gen_time += (e["timestamp"] - start) / 1000
        elif ty == "tool_use":
            tn = e["part"].get("tool"); tools[tn] = tools.get(tn, 0) + 1
            fp = ((e["part"].get("state") or {}).get("input") or {}).get("filePath")
            if tn in ("write", "edit") and fp:
                fp = fp if os.path.isabs(fp) else os.path.join(work, fp)
                if fp not in written: written.append(fp)
        elif ty == "error": errs.append(json.dumps(e.get("error", e))[:200])
    out["written"] = written
    for fp in written:  # rescue files written outside work dir
        if fp.endswith(".html") and os.path.isfile(fp) and not fp.startswith(work):
            subprocess.run(["mv", fp, os.path.join(work, os.path.basename(fp))]); out["moved_from"] = fp
    out.update(ctx_peak_used=peak, steps=steps, tokens_out=tok_out, tokens_reasoning=tok_reason, tools=tools,
               agent_tps=round((tok_out + tok_reason) / gen_time, 1) if gen_time else None, oc_errors=errs[:3])
    html = os.path.join(work, "index.html")
    if not os.path.exists(html):
        cand = [os.path.join(r, f) for r, _, fs in os.walk(work) for f in fs if f.endswith(".html")]
        html = cand[0] if cand else None
    if html:
        out["html_bytes"] = os.path.getsize(html)
        try:
            tr = subprocess.run(["node", os.path.join(HERE, "test_game.mjs"), html], capture_output=True, text=True, timeout=120)
            out["test"] = json.loads(tr.stdout.strip().splitlines()[-1])
        except Exception as e: out["test"] = {"passed": 0, "total": 7, "errors": ["harness " + str(e)[:150]]}
        out["status"] = "ok"
    else:
        out["status"] = "no_file"
    return out

def main():
    models = [m for m in api("/api/v1/models")["models"] if m["type"] == "llm" and not m["key"].startswith("flux")]
    args = sys.argv[1:]; only = []
    if args and args[0] == "--match":
        subs = [x.lower() for x in args[1].split(",")]
        models = [m for m in models if any(x in m["key"].lower() for x in subs)]
    elif args:
        only = args; models = [m for m in models if m["key"] in only]
    done = set()
    if os.path.exists(RES) and not only:
        done = {json.loads(l)["model"] for l in open(RES) if l.strip()}
    todo = [m for m in models if m["key"] not in done]
    print(f"{len(todo)} models to run", flush=True)
    for i, m in enumerate(todo, 1):
        print(f"[{i}/{len(todo)}] {m['key']} ...", flush=True)
        r = run_model(m)
        with open(RES, "a") as f: f.write(json.dumps(r, ensure_ascii=False) + "\n")
        t = r.get("test", {})
        print(f"   -> {r['status']} ctx={r.get('ctx_loaded')} peak={r.get('ctx_peak_used')} steps={r.get('steps')} tps={r.get('decode',{}).get('tps')} agent_tps={r.get('agent_tps')} test={t.get('passed')}/{t.get('total')} wall={r.get('wall_s')}s", flush=True)
    unload_all()
    print("DONE", flush=True)

if __name__ == "__main__": main()
