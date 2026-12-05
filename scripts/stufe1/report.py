#!/usr/bin/env python3
"""Zusammenfassung der Benchmark-Ergebnisse als Markdown-Tabelle (auch -> report.md)."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
optik = json.load(open(os.path.join(H, "optik.json"))) if os.path.exists(os.path.join(H, "optik.json")) else {}
meta = {m["key"]: m for m in json.load(open(os.path.join(H, "models-v1.json")))["models"]} if os.path.exists(os.path.join(H, "models-v1.json")) else {}
rows = [json.loads(l) for l in open(os.path.join(H, "results.jsonl")) if l.strip()]
out = ["| Modell | Ersteller | Quant | Format | Status | Test | Optik | Schritte | tok/s | tok/s gesamt | Kontext | Peak | Dauer |",
       "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
for r in sorted(rows, key=lambda r: (-(r.get("test") or {}).get("passed", -1), -((r.get("decode") or {}).get("tps") or 0))):
    t = r.get("test") or {}; d = r.get("decode") or {}
    tok = (r.get("tokens_out") or 0) + (r.get("tokens_reasoning") or 0)
    eff = round(tok / r["wall_s"], 1) if r.get("wall_s") and tok else "-"
    if t and any("timed out" in e or "hängt" in e for e in t.get("errors", [])): t = dict(t, passed=0, total=11); r = dict(r, status="Browser hängt")
    tps = d.get("tps"); tps = f"{tps:.1f}" if isinstance(tps, (int, float)) else "-"
    mm = meta.get(r["model"], {})
    out.append(f"| {r['model']} | {mm.get('publisher','-')} | {(mm.get('quantization') or {}).get('name','-')} | {mm.get('format','-')} | {r['status']}{' (timeout)' if r.get('timeout') else ''} | "
               f"{str(t.get('passed'))+'/'+str(t.get('total')) if t else '-'} | {optik.get(r['model'], '-')} | {r.get('steps','-')} | {tps} | "
               f"{eff} | {r.get('ctx_loaded') or r.get('ctx','-')} | {r.get('ctx_peak_used','-')} | "
               f"{round(r['wall_s']/60,1) if r.get('wall_s') else '-'} min |")
s = "\n".join(out); print(s); open(os.path.join(H, "report.md"), "w").write(s + "\n")
