import json, sys, glob, os, time
d = sys.argv[1]
for f in sorted(glob.glob(os.path.join(d, 'events-*.jsonl'))):
    st = None; rows = []
    for l in open(f):
        try: e = json.loads(l)
        except Exception: continue
        if e.get('type') == 'step_start': st = e['timestamp']
        elif e.get('type') == 'step_finish' and st:
            tk = e['part'].get('tokens', {}); n = tk.get('output', 0) + tk.get('reasoning', 0); dt = (e['timestamp'] - st) / 1000
            rows.append((n, dt, tk.get('input', 0)))
    tot = sum(r[0] for r in rows); dur = sum(r[1] for r in rows)
    big = [r for r in rows if r[0] > 300]
    print(f"{os.path.basename(f)}: {len(rows)} Schritte, {tot} Tokens, Ø {tot/dur:.0f} tok/s" + (f", größte Schritte: " + ", ".join(f"{r[0]} tok in {r[1]:.0f}s = {r[0]/r[1]:.0f} tok/s" for r in big[-3:]) if big else "") if dur else f"{os.path.basename(f)}: noch kein Schritt fertig")
