#!/usr/bin/env python3
"""Knockout repeats for Splash models (rounds 2..3), using results-ext.jsonl."""
import json, os, subprocess
H = os.path.dirname(os.path.abspath(__file__)); RES = os.path.join(H, "results-ext.jsonl")
T7 = "/Volumes/T7minimac/lm-studio-models/mlx-community"; HF = "/Users/USER/.cache/huggingface/hub"
M = {
 "inkling-2-mini-4bit-low": ("mlx-community/Inkling-2-Mini-4bit", f"{T7}/Inkling-2-Mini-4bit", f"{HF}/models--incoai--Inkling-2-Mini-DFlash2/snapshots/4f9088ea66c21f2b99ed657d1941c306b03e84d2", "low"),
 "qwen3.8-27b-4bit-low": ("mlx-community/Qwen3.8-27B-4bit", f"{T7}/Qwen3.8-27B-4bit", f"{HF}/models--incoai--Qwen3.8-27B-DFlash2/snapshots/015e795645c74b1a0eeef3b570031fb62e769bc5", "low"),
 "ternary-bonsai-2.5-27b-pq2_0": ("prism-ml/Ternary-Bonsai-2.5-27B-GGUF:PQ2_0", "", "", ""),
}
def ok(rnd, label):
    for r in map(json.loads, open(RES)):
        if r["model"] == "splash/" + label and r["round"] == rnd:
            return r.get("status") == "ok" and ((r.get("b") or {}).get("test") or {}).get("pct", 0) >= 80
    return False
alive = [l for l in M if ok(1, l)]
for rnd in (2, 3):
    for l in alive:
        print(f"=== Runde {rnd}: {l}", flush=True)
        subprocess.run([os.path.join(H, "splash_rounds.sh"), str(rnd), l, *M[l]])
    out = [l for l in alive if not ok(rnd, l)]; alive = [l for l in alive if ok(rnd, l)]
    print(f"=== Runde {rnd} fertig: raus {out}; weiter {alive}", flush=True)
subprocess.run(["ssh", "-o", "IdentitiesOnly=yes", "-i", os.path.expanduser("~/.ssh/id_ed25519"), "USER@m5max.local",
                'P=$(pgrep -f server.server | head -1); [ -n "$P" ] && kill -INT $P'])
print("SPLASH TOURNAMENT DONE", alive, flush=True)
