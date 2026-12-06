#!/usr/bin/env python3
"""Erzeugt ~/lmstudio-bench/RUNDE5.md aus results-r5.jsonl und den Ereignisprotokollen. Nach jedem Lauf neu ausführen."""
import json, os, glob, time
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(os.path.dirname(H), 'RUNDE5.md')
L = 'M5 Max'
# key -> (Anzeigename, Engine, Einstellungen, Preis-Platzhalter, Notiz)
META = {
 'strata/qwen3.8-flash-next-iq3_s': ('Qwen3.8-Flash-Next IQ3_S [ISTA-DASLab, Strata]', 'Strata', 'Denkstufe Standard, 64k', L, 'D-Limit verlängert (29 min)'),
 'splash/inkling-2-mini-4bit-low': ('Inkling-2-Mini 4bit [mlx-community]', 'Splash 1.7.5', 'low, 64k, KV int8', L, ''),
 'splash/inkling-2-mini-4bit-low-kvbf16': ('Inkling-2-Mini 4bit [mlx-community]', 'Splash 1.7.6', 'low, 64k, **KV bf16**, cached-states exact', L, 'C/D-Limit 30 min, aber innerhalb der alten Limits fertig'),
 'omlx/qwen4-35b-a3b-4bit': ('Qwen4 4bit [mlx-community]', 'oMLX 0.8.5', 'low, 128k, Ausgabe 64k', L, 'früher Stand am Tag der Veröffentlichung; C/D ohne Limit'),
 'llamacpp/qwen4-35b-a3b-q6_k': ('Qwen4 Q6_K GGUF [DevQuasar]', 'llama.cpp b12974', 'low, 128k, Ausgabe 64k', L, ''),
 'llamacpp/qwen4-35b-a3b-abliterated-mix33g': ('Qwen4 abliterated Mix-33G GGUF [orcarouter]', 'llama.cpp b12974', 'low, 128k, Ausgabe 64k', L, ''),
 'splash/qwen4-35b-a3b-4bit-low': ('Qwen4 4bit [mlx-community]', 'Splash 1.7.6', 'low, 128k, KV int8', L, ''),
 'splash/qwen4-35b-a3b-abliterated': ('Qwen4 abliterated Mix-33G GGUF [orcarouter]', 'Splash 1.7.6', 'low, 128k, KV int8', L, ''),
 'splash/qwen4-35b-a3b-4bit-high': ('Qwen4 4bit [mlx-community]', 'Splash 1.7.6', '**high**, presence 0, 256k, Ausgabe 128k, KV int8', L, 'Qwen-Empfehlung'),
 'splash/qwen4-35b-a3b-4bit-high-kvbf16': ('Qwen4 4bit [mlx-community]', 'Splash 1.7.6', '**high**, presence 0, 256k, Ausgabe 128k, **KV bf16**', L, 'Qwen-Empfehlung + genauer KV-Cache'),
 'splash/qwen4-35b-a3b-4bit-low-kvbf16': ('Qwen4 4bit [mlx-community]', 'Splash 1.7.6', 'low, 128k, **KV bf16**, cached-states exact', L, ''),
 'openrouter/claude-sonnet-4.6': ('Claude Sonnet 4.6', 'OpenRouter', 'Standard', None, '+0,66 $ für einen verworfenen ersten Lauf'),
 'openrouter/claude-sonnet-5': ('Claude Sonnet 5', 'OpenRouter', 'Standard', None, ''),
 'openrouter/gpt-5.6-luna': ('GPT-5.6-luna', 'OpenRouter', 'Standard', None, ''),
 'openrouter/glm-5.3-flash': ('GLM-5.3-flash', 'OpenRouter', 'Standard', None, ''),
 'openrouter/inkling-2-mini-low': ('Inkling-2-Mini FP4/NVFP4 [OpenRouter]', 'OpenRouter', 'low', None, ''),
}
NOT_RUN = [
 ('Qwen4 Uncensored MLX-6bit [dealign]', 'Splash 1.7.6', 'lädt nicht: „missing source tensor: language_model.model.layers.1.ple.conv1d.weight“. Das Modell ist für vMLX gebaut (eigener Modelltyp `qwen4_exp`, Tensornamen wie `ple.conv1d_weight`, N-Gramm-Tabelle in `ple-*.safetensors`). Nicht umgebaut, da dafür 47 GB Gewichte umgeschrieben werden müssten.'),
 ('Qwen4 4bit [mlx-community]', 'LM Studio (mlx-llm 1.15.2)', 'lädt nicht: „Model type qwen4_moe not supported“'),
 ('Qwen4 Q6_K GGUF [DevQuasar]', 'Splash 1.7.6', 'lädt nicht: Q6_K-Tensoren `hc_*_inject` nicht unterstützt'),
 ('Qwen4 MXFP4 [Chungulus]', 'Splash 1.7.6', 'ohne presence-Strafe: Denkschleife in A (65.536 Tokens), keine Datei; mit der T14-Einstellung (presence 1,0, Budget 32k) läuft es durch: 107/128'),
 ('Qwen4 4bit [mlx-community], Denkstufe **high**, presence 0', 'Splash 1.7.6, KV int8', 'Denkschleife in A: eine Antwort mit 131.072 Tokens (441 tok/s, 8,3 Tokens/Zyklus = sich wiederholender Text), keine Datei'),
 ('Qwen4 4bit [mlx-community], Denkstufe **high**, presence 0', 'Splash 1.7.6, KV bf16', 'A: erster Entwurf (21.611 Tokens), danach Denkschleife mit 131.072 Tokens (518 tok/s, 8,9 Tokens/Zyklus), keine Datei'),
 ('Qwen4 4bit [mlx-community], Denkstufe low', 'Splash 1.7.6, KV bf16', 'Denkschleife gleich in der ersten Antwort von A (65.536 Tokens, 278 tok/s), keine Datei. Derselbe Aufbau mit KV int8 lief vorher sauber (117/128): Qwen4 4bit gerät zufällig in Schleifen'),
]
def tps(model):
    d = os.path.join(H, 'runs-r5', model.replace('/', '_'), 'r5'); tot = dur = 0
    for f in glob.glob(os.path.join(d, 'events-[abcd].jsonl')):
        st = None
        for l in open(f):
            try: e = json.loads(l)
            except Exception: continue
            if e.get('type') == 'step_start': st = e['timestamp']
            elif e.get('type') == 'step_finish' and st:
                tk = e['part'].get('tokens', {}); tot += tk.get('output', 0) + tk.get('reasoning', 0); dur += (e['timestamp'] - st) / 1000
    return round(tot / dur) if dur else None
SHORT = {'mlx-community/Qwen4-35B-A3B-4bit': 'Qwen4 4bit [mlx-community]', 'mlx-community/Qwen4-35B-A3B-oQ4e-mtp': 'Qwen4 oQ4e [mlx-community]',
         'mlx-community/Qwen4-35B-A3B-oQ6e-mtp': 'Qwen4 oQ6e [mlx-community]', 'mlx-community/Qwen4-35B-A3B-6bit': 'Qwen4 6bit [mlx-community]',
         'local/qwen4-35b-a3b-abliterated': 'Qwen4 abliterated Mix-33G GGUF [orcarouter]', 'orcarouter/Qwen4-35B-A3B-abliterated-MLX-43GB': 'Qwen4 abliterated MLX-43GB [orcarouter]',
         'Chungulus/Qwen4-35B-A3B-Uncensored-MLX-MXFP4': 'Qwen4 Uncensored MXFP4 [Chungulus]', 'Chungulus/Qwen4-35B-A3B-MLX-MXFP4': 'Qwen4 MXFP4 [Chungulus]',
         'dealign/Qwen4-35B-A3B-UNCENSORED-MLX-6bit': 'Qwen4 Uncensored MLX-6bit [dealign]', 'local/qwen4-35b-a3b-uncensored-dealignai-q8_0': 'Qwen4 Uncensored Q8_0 GGUF [dealignai]', 'Chungulus/Qwen4-35B-A3B-Uncensored-MLX-6bit': 'Qwen4 Uncensored 6bit [Chungulus]', 'mlx-community/Qwen4-35B-A3B-8bit': 'Qwen4 8bit [mlx-community]'}
def sname(mid):  # eindeutiger Kurzname; unbekannte Modelle erscheinen mit vollem Namen
    return SHORT.get(mid) or mid

# Kurzname -> vollständiger Name / Link (für die Liste am Ende)
HF = 'https://huggingface.co/'
FULLNAMES = [
 ('Qwen4 6bit [mlx-community]', 'mlx-community/Qwen4-35B-A3B-6bit', 'MLX, 6 Bit', HF + 'mlx-community/Qwen4-35B-A3B-6bit'),
('Qwen4 8bit [mlx-community]', 'mlx-community/Qwen4-35B-A3B-8bit', 'MLX, 8 Bit', HF + 'mlx-community/Qwen4-35B-A3B-8bit'),
 ('Qwen4 oQ4e [mlx-community]', 'mlx-community/Qwen4-35B-A3B-oQ4e-mtp', 'MLX, oQ4e (gemischt, Ø 4,8 Bit)', HF + 'mlx-community/Qwen4-35B-A3B-oQ4e-mtp'),
 ('Qwen4 oQ6e [mlx-community]', 'mlx-community/Qwen4-35B-A3B-oQ6e-mtp', 'MLX, oQ6e (gemischt)', HF + 'mlx-community/Qwen4-35B-A3B-oQ6e-mtp'),
 ('Qwen4 4bit [mlx-community]', 'mlx-community/Qwen4-35B-A3B-4bit', 'MLX, 4 Bit', HF + 'mlx-community/Qwen4-35B-A3B-4bit'),
 ('Qwen4 MXFP4 [Chungulus]', 'Chungulus/Qwen4-35B-A3B-MLX-MXFP4', 'MLX, MXFP4', HF + 'Chungulus/Qwen4-35B-A3B-MLX-MXFP4'),
 ('Qwen4 Uncensored 6bit [Chungulus]', 'Chungulus/Qwen4-35B-A3B-Uncensored-MLX-6bit', 'MLX, 6 Bit', HF + 'Chungulus/Qwen4-35B-A3B-Uncensored-MLX-6bit'),
 ('Qwen4 Uncensored MXFP4 [Chungulus]', 'Chungulus/Qwen4-35B-A3B-Uncensored-MLX-MXFP4', 'MLX, MXFP4', HF + 'Chungulus/Qwen4-35B-A3B-Uncensored-MLX-MXFP4'),
 ('Qwen4 abliterated MLX-43GB [orcarouter]', 'orcarouter/Qwen4-35B-A3B-abliterated-MLX-43GB', 'MLX, gemischt', HF + 'orcarouter/Qwen4-35B-A3B-abliterated-MLX-43GB'),
 ('Qwen4 abliterated Mix-33G GGUF [orcarouter]', 'orcarouter/Qwen4-35B-A3B-abliterated-GGUF, Datei Qwen4-35B-A3B-abliterated-Mix-33G.gguf', 'GGUF, gemischt', HF + 'orcarouter/Qwen4-35B-A3B-abliterated-GGUF'),
 ('Qwen4 Uncensored Q8_0 GGUF [dealignai]', 'dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF, Datei Qwen4-35B-A3B-Q8_0.gguf', 'GGUF, Q8_0 (kritische Tensoren BF16)', HF + 'dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF'),
 ('Qwen4 Uncensored MLX-6bit [dealign]', 'dealign/Qwen4-35B-A3B-UNCENSORED-MLX-6bit', 'MLX für vMLX, lädt in Splash nicht', HF + 'dealign/Qwen4-35B-A3B-UNCENSORED-MLX-6bit'),
 ('Qwen4 Q6_K GGUF [DevQuasar]', 'DevQuasar/Qwen.Qwen4-35B-A3B-GGUF, Datei Qwen.Qwen4-35B-A3B.f16.gguf.Q6_K.gguf', 'GGUF, Q6_K', HF + 'DevQuasar/Qwen.Qwen4-35B-A3B-GGUF'),
 ('Qwen4 UD-Q4_K_XL GGUF [unsloth]', 'unsloth/Qwen4-35B-A3B-GGUF, Datei Qwen4-35B-A3B-UD-Q4_K_XL', 'GGUF, UD-Q4_K_XL', HF + 'unsloth/Qwen4-35B-A3B-GGUF'),
 ('DFlash2-Draft (alle Qwen4-Läufe in Splash)', 'RadixArk/Qwen4-35B-A3B-Dflash2', 'MLX, Draft-Modell für spekulatives Dekodieren', HF + 'RadixArk/Qwen4-35B-A3B-Dflash2'),
 ('Inkling-2-Mini 4bit [mlx-community]', 'mlx-community/Inkling-2-Mini-4bit', 'MLX, 4 Bit', HF + 'mlx-community/Inkling-2-Mini-4bit'),
 ('Qwen3.8-Flash-Next IQ3_S [ISTA-DASLab, Strata]', 'Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S (GSQ-RCO-Reihe von ISTA-DASLab, über die Strata-App geladen)', 'GGUF, IQ3_S', HF + 'ISTA-DASLab'),
 ('Inkling-2-Mini FP4/NVFP4 [OpenRouter]', 'thinkingmachines/inkling-2-mini', 'Cloud, FP4/NVFP4', 'https://openrouter.ai/thinkingmachines/inkling-2-mini'),
 ('Claude Sonnet 4.6', 'anthropic/claude-sonnet-4.6', 'Cloud', 'https://openrouter.ai/anthropic/claude-sonnet-4.6'),
 ('Claude Sonnet 5', 'anthropic/claude-sonnet-5', 'Cloud', 'https://openrouter.ai/anthropic/claude-sonnet-5'),
 ('GPT-5.6-luna', 'openai/gpt-5.6-luna', 'Cloud', 'https://openrouter.ai/openai/gpt-5.6-luna'),
 ('GLM-5.3-flash', 'z-ai/glm-5.3-flash', 'Cloud', 'https://openrouter.ai/z-ai/glm-5.3-flash'),
]

def runlab(model):
    lab = model.split('/', 1)[1]
    return ('T' + lab.split('-')[1][1:]) if lab.startswith('tune-') else ('Seed ' + lab.rsplit('-seed', 1)[1]) if '-seed' in lab else ('Wdh. ' + lab.rsplit('-w', 1)[1]) if lab.startswith('m-') else lab
def sc(x): return int(x.split('/')[0]) if x else 0
sc_ = sc
rows = []
for l in open(os.path.join(H, 'results-r5.jsonl')):
    r = json.loads(l); m = r['model']
    if not all((r.get(p) or {}).get('test') for p in 'abcd'): continue
    if m not in META and 'tune' in r:
        t = r['tune']; mid = t.get('model', 'mlx-community/Qwen4-35B-A3B-4bit')
        a = t['splash_args']; kv = 'KV bf16' if 'bf16' in a else 'KV int8'
        import re as _re
        pp = _re.search(r'presence_penalty=([0-9.]+)', a); bd = _re.search(r'budget (\d+)', a)
        tp = _re.search(r'temperature=([0-9.]+)', a)
        cfg = f"{t['effort']}, {kv}, presence {pp.group(1).replace('.', ',') if pp else '0'}" + (f", Budget {int(bd.group(1))//1024}k" if bd else '') + (f", Temp {tp.group(1).replace('.', ',')}" if tp else '') + (', ohne Unteragenten' if t.get('deny_task') else '') + (', **mit Browser-Werkzeug**' if t.get('browser_tool') else '')
        lab = m.split('/', 1)[1]; tag = runlab(m)
        META[m] = (f"{sname(mid)} ({cfg}){' · ' + tag if tag else ''}", 'Splash 1.7.6', cfg, L, t.get('desc', ''))
    if m not in META: continue
    rows.append(r)
rows = {r['model']: r for r in rows}.values()  # letzter Eintrag pro Modell
tab = []
for r in rows:
    name, eng, cfg, price, note = META[r['model']]
    pts = sum(sc(r[p]['test']['score']) for p in 'abcd'); wall = sum(r[p].get('wall_s') or 0 for p in 'abcd'); tok = sum(r[p].get('tokens') or 0 for p in 'abcd')
    cost = price or (f"{r['cost_total']:.2f} $".replace('.', ',') if r.get('cost_total') is not None else '?')
    tab.append(dict(m=r['model'], name=name, eng=eng, cfg=cfg, pts=pts, wall=wall, tok=tok, tps=tps(r['model']), price=cost, note=note, r=r))
tab.sort(key=lambda x: (-x['pts'], x['wall']))
o = [f"# Runde 5: alle Läufe\n\nAutomatisch erzeugt von `stage2/make_r5_md.py`, Stand {time.strftime('%d.%m.%Y %H:%M')}. Aufgaben und Prüfkriterien: `TESTS.md`.\n",
     "Maximal 128 Punkte (A 26 + B 28 + C 33 + D 41). „M5 Max“ = lokal auf m5max.local (M5 Max, 128 GB). tok/s = Ø über alle Schritte (Ausgabe- und Denk-Tokens geteilt durch Schrittzeit).\n",
     "## Gesamttabelle\n", "Alle durchgelaufenen Läufe, sortiert nach Punkten und Dauer. Tuning-Läufe tragen ihre Nummer (T…), Wiederholungen der Testreihe „Wdh. n“. Die vollständigen Modellnamen mit Link stehen unten unter „Modelle: Kurzname → vollständiger Name“. Jede Zeile ist **ein** Lauf; wie stark dieselbe Einstellung streut, zeigt der Abschnitt „Zusammenfassung je Einstellung“ weiter unten.\n", "| Modell | Engine | Punkte | Dauer | Tokens | Ø tok/s | Preis |", "|---|---|---|---|---|---|---|"]
for t in tab:
    o.append(f"| {t['name']} | {t['eng']} | {t['pts']}/128 | {str(round(t['wall']/60, 1)).replace('.', ',')} min | {t['tok']/1000:.0f}k | {t['tps'] or '–'} | {t['price']} |")
o += ["\n## Einzelergebnisse\n", "| Modell | Engine | Einstellungen | A | B | C | D | nicht bestanden | Notiz |", "|---|---|---|---|---|---|---|---|---|"]
for t in tab:
    r = t['r']; fails = []
    for p in 'abcd':
        for n in ('logic', 'basic'):
            for k, v in ((r[p]['test'].get(n) or {}).get('checks') or {}).items():
                if not v and k not in fails: fails.append(k)
    o.append(f"| {t['name']} | {t['eng']} | {t['cfg']} | " + ' | '.join(r[p]['test']['score'] for p in 'abcd') + f" | {', '.join(fails) or '–'} | {t['note']} |")
tun = [json.loads(l) for l in open(os.path.join(H, 'results-r5.jsonl')) if '"tune"' in l]
if tun:
    o += ["\n## Tuning: Qwen4 4bit auf Splash 1.7.6\n", "Ziel: optimale Einstellung für Qwen4-35B-A3B 4bit (mlx-community) auf Splash. Alle Läufe Runde 5, Limits A 30 / B 20 / C, D ohne.\n",
          "| # | Modell | Einstellung | Splash-Argumente | A | B | C | D | Punkte | Dauer | Tokens | Ø tok/s | RAM Spitze | Ergebnis |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for i, r in enumerate(tun, 1):
        t = r['tune']; sc = [((r.get(p) or {}).get('test') or {}).get('score') or '–' for p in 'abcd']
        pts = sum(sc_(x) for x in sc if x != '–'); wall = sum((r.get(p) or {}).get('wall_s') or 0 for p in 'abcd'); tok = sum((r.get(p) or {}).get('tokens') or 0 for p in 'abcd')
        ok = 'komplett' if r.get('status') == 'ok' and '–' not in sc else 'Abbruch (' + (r.get('status') or '?') + ')'
        o.append(f"| {runlab(r['model'])} | {sname(t.get('model', 'mlx-community/Qwen4-35B-A3B-4bit'))} | {t['desc']} | `{t['splash_args']}` | " + ' | '.join(sc) + f" | {pts}/128 | {str(round(wall/60,1)).replace('.', ',')} min | {tok/1000:.0f}k | {tps(r['model']) or '–'} | {(t.get('mem') or {}).get('phys_footprint_peak', '–')} | {ok} |")
    def phase_tok(model):
        d = os.path.join(H, 'runs-r5', model.replace('/', '_'), 'r5'); res = {}
        for ph in 'abcd':
            out = rea = mx = st_ = 0; f = os.path.join(d, f'events-{ph}.jsonl')
            if not os.path.exists(f): continue
            for l in open(f):
                try: e = json.loads(l)
                except Exception: continue
                if e.get('type') == 'step_finish':
                    tk = e['part'].get('tokens', {}); out += tk.get('output', 0); rea += tk.get('reasoning', 0); mx = max(mx, tk.get('reasoning', 0)); st_ += 1
            res[ph] = (out, rea, mx, st_)
        return res
    o += ["\n### Auswertung je Aufgabe: geschriebene Tokens und Denk-Tokens\n", "Je Aufgabe: Punkte · Ausgabe-Tokens / Denk-Tokens (in Tausend) · Schritte. „Größter Denkblock“ = längstes Nachdenken in einer einzelnen Antwort; **fett**, wenn es das Denk-Budget erreicht hat (Denken wurde abgeschnitten).\n",
          "| # | Modell | Einstellung | A | B | C | D | Ausgabe gesamt | Denken gesamt | größter Denkblock |", "|---|---|---|---|---|---|---|---|---|---|"]
    import re as _re2
    for i, r in enumerate(tun, 1):
        t = r['tune']; pt = phase_tok(r['model'])
        if len(pt) < 4 or not all(((r.get(p) or {}).get('test') or {}).get('score') for p in 'abcd'): continue
        bd = _re2.search(r'budget (\d+)', t['splash_args']); bd = int(bd.group(1)) if bd else None; mx = max(v[2] for v in pt.values())
        mdl = sname(t.get('model', 'mlx-community/Qwen4-35B-A3B-4bit'))
        cells = ' | '.join(f"{r[p]['test']['score'].split('/')[0]} · {pt[p][0]/1000:.0f}k / {pt[p][1]/1000:.0f}k · {pt[p][3]}" for p in 'abcd')
        o.append(f"| {runlab(r['model'])} | {mdl} | {t['desc']} | {cells} | {sum(v[0] for v in pt.values())/1000:.0f}k | {sum(v[1] for v in pt.values())/1000:.0f}k | " + (f"**{mx/1000:.1f}k**" if bd and mx >= bd - 8 else f"{mx/1000:.1f}k").replace('.', ',') + " |")
    import statistics as st
    grp = {}
    for r in tun:
        t = r['tune']; grp.setdefault((t.get('model', 'mlx-community/Qwen4-35B-A3B-4bit'), t['effort'], t['splash_args'] + (' [task: deny]' if t.get('deny_task') else '') + (' [Browser-Werkzeug]' if t.get('browser_tool') else '')), []).append(r)
    o += ["\n### Zusammenfassung je Einstellung (alle Wiederholungen)\n", "„Durchgelaufen“ = alle vier Aufgaben mit Ergebnis, ohne Denkschleife. Punkte und Dauer als Median (kleinster–größter Wert) der durchgelaufenen Läufe.\n",
          "| Modell | Denkstufe | Splash-Argumente | Läufe | durchgelaufen | Punkte | Dauer (min) | Tokens |", "|---|---|---|---|---|---|---|---|"]
    def stat(v, f): return '–' if not v else f(st.median(v)) + (f" ({f(min(v))}–{f(max(v))})" if len(v) > 1 else '')
    for (m, e, a), rs in sorted(grp.items(), key=lambda kv: -max([sum(sc_(((r.get(p) or {}).get('test') or {}).get('score')) for p in 'abcd') for r in kv[1]])):
        ok = [r for r in rs if r.get('status') == 'ok' and all(((r.get(p) or {}).get('test') or {}).get('score') for p in 'abcd')]
        pts = [sum(sc_(r[p]['test']['score']) for p in 'abcd') for r in ok]; wl = [sum(r[p].get('wall_s') or 0 for p in 'abcd') / 60 for r in ok]; tk = [sum(r[p].get('tokens') or 0 for p in 'abcd') / 1000 for r in ok]
        o.append(f"| `{m}` | {e} | `{a.replace('--default-reasoning-effort ' + e, '').strip() or '(Standard)'}` | {len(rs)} | {len(ok)}/{len(rs)} | {stat(pts, lambda x: f'{x:.0f}')} | {stat(wl, lambda x: f'{x:.1f}'.replace('.', ','))} | {stat(tk, lambda x: f'{x:.0f}k')} |")
o += ["\n## Modelle: Kurzname → vollständiger Name\n", "Die Tabellen oben verwenden Kurznamen. Hier die genauen Namen (Hugging-Face-Repository bzw. OpenRouter-Modell-ID) mit Link. Weitere Angaben aus LM Studio: [02-modelle.md](02-modelle.md).\n", "| Kurzname | vollständiger Name | Format | Link |", "|---|---|---|---|"] + [f"| {a} | `{b}` | {c} | [{d.replace('https://', '')}]({d}) |" for a, b, c, d in FULLNAMES]
o += ["\n## Nicht lauffähig\n", "| Modell | Engine | Grund |", "|---|---|---|"] + [f"| {a} | {b} | {c} |" for a, b, c in NOT_RUN]
o += ["\n## Laufende Erkenntnisse\n",
 "- **KV-Cache-Genauigkeit in Splash ist entscheidend:** Inkling-2-Mini 4bit lokal kam mit KV int8 auf 110/128, mit `--kv-format bf16 --cached-states exact` auf 123/128 bei gleichem Tempo. Die Cloud-Version (FP4) erreichte 126.",
 "- **Engine vor Quantisierung:** Qwen4 erreichte je nach Engine 95 (oMLX 0.8.5), 117 (Splash, low, int8) oder 126 (llama.cpp Q6_K).",
 "- **Splash-Standard für Claude Code:** `--default-reasoning-effort` gilt nur für Chat/Responses, nicht für die Anthropic-Messages-API. Für Claude Code `--reasoning-effort` setzen, sonst läuft Qwen4 mit high.",
 "- **Qwen4-Modellkarte:** Standard ist Denkstufe high mit `presence_penalty=0`; Qwen rät bei Agenten von low ab und sieht bis 256k Denk-Tokens vor. Unsere frühen Qwen4-Läufe nutzten low und 64k.",
 "- **Qwen4 mit Denkstufe high läuft lokal weg:** Mit der Qwen-Empfehlung (high, presence 0, 128k Ausgabe) erzeugte Qwen4 4bit auf Splash in A Antworten mit 131.072 Tokens, sowohl mit KV int8 als auch bf16. Das Denken prüft dieselben SRS-Tabellen immer wieder. Mit low lief derselbe Aufbau einmal sauber (117/128), ein zweiter Versuch mit KV bf16 hing aber ebenfalls in einer Schleife – Qwen4 4bit auf Splash ist nicht stabil.",
 "- **oQ4e (oMLX-Mischquantisierung, Ø 4,8 Bit) ist schnell und stabil:** Mit low, KV bf16, presence 1,0, Budget 16k 119/128 in 13,5 min und 102k Tokens – gleiche Punkte wie 4bit (T1), aber 3,5× schneller und mit einem Viertel der Tokens. Benötigt die chat_template.jinja und den Tokenizer aus dem 4bit-Modell (Original braucht trust_remote_code).",
 "- **Ohne presence_penalty geraten alle Qwen4-MLX-Varianten in Denkschleifen:** oQ4e mit presence 0 und ohne Budget (T9) erzeugte in A eine Antwort mit 65.536 Tokens. Mit presence 1,0 + Budget 16k lief dasselbe Modell sauber (T8). Der Schleifenschutz ist für Qwen4 auf Splash Pflicht.",
 "- **presence 1,5 macht oQ4e wortkarg und stört Tool-Aufrufe:** T10 (presence 1,5) kam auf 120/128 mit nur 59k Tokens (A in 2 Schritten), aber 49 min Laufzeit: Dreimal kam ein `write`-Aufruf ohne Inhalt an, opencode wartete jeweils ~15 min und brach dann ab (\"Tool execution aborted\"). Reine Rechenzeit unter 10 min. Vermutung: die starke Penalty verzerrt die JSON-Argumente großer Tool-Aufrufe.",
 "- **high bei oQ4e: beste Logik, aber stille Abbrüche:** T11 (high, presence 1,0, Budget 32k) schaffte als erster Qwen4-Lauf C mit 33/33. In B und D dachte das Modell aber 21k bzw. 27k Tokens lang und beendete den Schritt dann ohne Antwort und ohne Edit (finish=stop, Ausgabe 0) – D blieb dadurch auf dem Stand von C (33/41). Ergebnis 118/128 in 15 min, ~190 tok/s.",
 "- **presence 0,5 ist bisher der beste Wert für oQ4e:** T12 (low, KV bf16, presence 0,5, Budget 16k) kam auf 123/128 in 4,2 min mit 51k Tokens (~230 tok/s) – ohne Schleife, ohne leere Tool-Aufrufe. Fehler nur wall_kick und autoplay. Schnellster lokaler Lauf der ganzen Runde 5.",
 "- **KV int8 schadet oQ4e nicht – bisher bester Lauf:** T13 (low, KV int8, presence 1,0, Budget 16k) kam auf 126/128 in 6,5 min mit 66k Tokens; nur tspin_double fehlt. Gleichauf mit llama.cpp Q6_K (126 in 49 min). Anders als bei Inkling ist der genaue KV-Cache bei Qwen4 oQ4e also nicht nötig – wegen Einzelläufen aber erst nach den Wiederholungen gesichert.",
 "- **Erster fehlerfreier Lauf: 128/128.** T14 (oQ4e, low, KV bf16, presence 1,0, Denk-Budget 32k) bestand alle Prüfungen in 13,7 min mit 129k Tokens (~160 tok/s), auch tspin_double, an dem fast alle anderen Läufe scheitern. Einziger Unterschied zu T8 (119): Denk-Budget 32k statt 16k. Einzellauf – Bestätigung durch Wiederholungen steht aus.",
 "- **abliterated GGUF auf Splash mit KV bf16: 125/128 in 8,6 min.** T6 (low, KV bf16, ohne Penalty, ohne Budget) lief ohne Denkschleife, D fehlerfrei (41/41), ~150 tok/s, 77k Tokens. Gestern mit KV int8: 126 Punkte, aber 55 min und 270k Tokens. Das abliterated-Modell braucht als einzige Qwen4-Variante keinen Schleifenschutz.",
 "- **abliterated GGUF mit Schleifenschutz: 126/128 in 5,6 min.** T7 (low, KV bf16, presence 1,0, Budget 16k) brauchte nur 48k Tokens (~145 tok/s), einziger Fehler tspin_double. Penalty und Budget schaden dem abliterated-Modell also nicht, sie machen es eher noch knapper. Speicher-Spitzenwert des Splash-Prozesses: 27 GB.",
 "- **oQ6e mit den T14-Einstellungen: ebenfalls 128/128.** `mlx-community/Qwen4-35B-A3B-oQ6e-mtp` (low, KV bf16, presence 1,0, Budget 32k) in 14,7 min, 123k Tokens, ~140 tok/s, RAM-Spitze 41 GB. Damit zwei fehlerfreie Läufe mit derselben Einstellung auf zwei Quantisierungen – das Budget 32k ist der Schlüssel.",
 "- **6bit ebenfalls 128/128 – und am schnellsten:** `mlx-community/Qwen4-35B-A3B-6bit` mit den T14-Einstellungen (low, KV bf16, presence 1,0, Budget 32k) in 7,4 min, 71k Tokens, ~165 tok/s, RAM-Spitze 36 GB. Damit drei fehlerfreie Läufe auf drei Quantisierungen (oQ4e, oQ6e, 6bit) mit derselben Einstellung.",
 "- **Erste Wiederholung von T14 (oQ4e): 122/128.** Logik bis C fehlerfrei, aber abgelegte Steine werden nur als winzige Punkte gezeichnet (board_drawn, am Screenshot geprüft: echter Darstellungsfehler, kein Testfehler). D zog sich über 27 min und 57 Schritte, Speichern/Laden und Bot-Tetris fehlen. Gesamt 38,1 min, 149k Tokens, RAM-Spitze 36 GB. Die Einstellung ist also stark, aber nicht jedes Mal fehlerfrei.",
 "- **oQ4e mit KV int8 und Budget 32k: 125/128** in 20,5 min, 144k Tokens; einmal wurde das Budget von 32k voll ausgeschöpft. RAM-Spitze 29 GB statt 36 GB mit KV bf16 – int8 spart rund 7 GB.",
 "- **2×2, 6bit mit Budget 16k: 128/128** in 23,8 min. Das Denken in A wurde bei 16.384 Tokens abgeschnitten, A trotzdem fehlerfrei. Dauer verlängert, weil das Modell in C einen Unteragenten (opencode-Werkzeug `task`) zum Testen startete: 8,4 min, ohne Ergebnis, da der Agent nichts ausführen darf. RAM-Spitze 43 GB (erster 6bit-Lauf: 36 GB).",
 "- **2×2, oQ4e mit Budget 16k: 0/128.** Das Denken in A wurde bei 16.384 Tokens abgeschnitten, danach schrieb das Modell ein Spiel, das beim Start den Browser blockiert (endlose Schleife zur Laufzeit, kein Syntaxfehler). Alle Prüfungen von A bis D brechen ab; eine Neubewertung nacheinander bestätigt das. Das Modell hat den Fehler in B, C und D nicht bemerkt, da es nichts ausführen kann. Gegenstück: 6bit hatte mit demselben abgeschnittenen Denken ein fehlerfreies A.",
 "- **2×2, 6bit mit Budget 16k, Wiederholung 2: 120/128** in 19,3 min. Das Budget griff in A und C (Denken abgeschnitten), A und B fehlerfrei, in C/D fehlen Kombo, T-Spin Double, Vorschau, Speichern/Laden und bot_fit. Erster 6bit-Lauf unter 128.",
 "- **2×2, oQ4e mit Budget 16k, Wiederholung 2: 128/128 in 8,0 min** mit nur 58k Tokens, RAM-Spitze 27 GB. Das Budget wurde nicht erreicht (längster Denkblock 12,3k). Dieselbe Einstellung lieferte zuvor 0 und 119 Punkte – die Streuung ist riesig, und sie hängt vor allem daran, ob das Modell in A kurz oder lang nachdenkt.",
 "- **2×2, 6bit mit Budget 32k, Wiederholung 2: 39/128** in 9,1 min. A bis C stürzten mit einem TypeError beim Start ab (je 1 Punkt), in D hat das Modell den Fehler nebenbei behoben (36/41). Das Budget wurde nicht erreicht. Auch 6bit liefert also nicht immer ein lauffähiges Spiel.",
 "- **2×2, oQ4e mit Budget 32k, Wiederholung 2: 123/128** in 12,4 min, 92k Tokens. A und B fehlerfrei, in D fehlen Undo, Speichern/Laden und Bot-Tetris, dazu T-Spin Double.",
 "- **2×2, 6bit mit Budget 16k, Wiederholung 3: 111/128** in 17,1 min, 128k Tokens. Das Budget griff in A und C; C brauchte danach 32 Schritte, D 19. Es fehlen u. a. Hold, Vorschau, Kombo, Back-to-Back, Undo, Speichern/Laden und Bot-Funktionen. 6bit mit 16k: 128, 120, 111 – klar schlechter als die guten 32k-Läufe.",
 "- **2×2, oQ4e mit Budget 16k, Wiederholung 3: 122/128** in 12,8 min. oQ4e mit 16k insgesamt: 119, 0, 128, 122.",
 "- **2×2, 6bit mit Budget 32k, Wiederholung 3: 128/128 in 7,4 min** mit nur 46k Tokens (bisher sparsamster Lauf), RAM-Spitze 34 GB. Längster Denkblock weit unter dem Budget. 6bit mit 32k: 128, 39, 128 – zweimal der schnellste Lauf überhaupt, einmal ein Absturz in A.",
 "- **Fazit 2×2 (6bit/oQ4e × Budget 16k/32k):** Median 6bit 16k 120 (19,3 min), 6bit 32k 128 (7,5 min), oQ4e 16k 120 (13,1 min), oQ4e 32k 124 (13,9 min). Budget 16k schneidet das Denken fast immer ab und schadet beiden; mit 32k wurde das Budget nie erreicht. 6bit 32k ist am schnellsten (2× 128 in 7,4 min), oQ4e 32k am gleichmäßigsten. Restrisiko: unbemerkte Abstürze beim Start (je ein Lauf). Empfehlung: 6bit, low, KV bf16, presence 1,0, Budget 32k.",
 "- **`dealign/Qwen4-35B-A3B-UNCENSORED-MLX-6bit` lädt in Splash nicht** (anderes Tensor-Layout für vMLX). Übersprungen; die Reihe geht mit dem Feinschliff weiter.",
 "- **Feinschliff, 6bit 32k ohne Unteragenten, Lauf 1: 81/128** in 15,5 min. Erstmals erreichte ein 6bit-Lauf das Budget von 32k (erster Denkblock in A, 32.768 Tokens, abgeschnitten). Danach funktionierte die Tastatursteuerung nicht (input, walls, rotation, wall_kick, restart, Punkte/Level fehlen) – der Fehler zog sich durch alle vier Aufgaben. Mit der Sperre der Unteragenten hat das nichts zu tun (Unteragenten tauchen erst nach dem Denken auf); es ist ein weiterer Ausreißer durch einen sehr langen Denkblock.",
 "- **Feinschliff, 6bit 32k mit Temperatur 0,6, Lauf 1: 124/128 in 7,3 min**, 63k Tokens, RAM-Spitze 34 GB. Längster Denkblock 14k, keine Unteragenten, nur je 2–4 Schritte pro Aufgabe. Es fehlen nur Kombo und Back-to-Back. (`--sampling-default` ist laut Splash-Hilfe wiederholbar; presence 1,0 und Temperatur 0,6 gelten beide.)",
 "- **Feinschliff, 6bit mit Budget 24k, Lauf 1: 124/128** in 16,5 min, 133k Tokens. A–C gut (C 33/33), in D erreichte ein Denkblock das Budget (24,5k), danach 15 Schritte, 8,9 min; es fehlen Autoplay, Bot-Tetris, Speichern/Laden und Seed.",
 "- **`orcarouter/Qwen4-35B-A3B-abliterated-MLX-43GB` (T14-Einstellung): 122/128** in 14,2 min, 107k Tokens, RAM-Spitze 44 GB. Kurze Denkblöcke (max. 10k), aber viele kleine Schritte (B 17, C 22, D 28) und in D zwei Unteragenten; Hold fehlt durchgehend, T-Spin Double ebenfalls. Lädt problemlos in Splash.",
 "- **`Chungulus/Qwen4-35B-A3B-Uncensored-MLX-MXFP4` (T14-Einstellung): 43/128** in 19,3 min. In A zwei Denkblöcke am Budget (je 32.768 Tokens), 12 min, trotzdem 20/26. In C schrieb das Modell einen Syntaxfehler (`Unexpected token ')'`), der auch in D blieb → je 1 Punkt. Viele Schritte ohne Inhalt (0–150 Tokens), 4 Unteragenten. RAM-Spitze 65 GB, ungewöhnlich hoch für ein 30-GB-Modell (MXFP4 wird von Splash vermutlich entpackt). Wie schon das zensierte MXFP4 neigt auch diese Variante zu Denkschleifen.",
 "- **`Chungulus/Qwen4-35B-A3B-MLX-MXFP4` (T14-Einstellung): 107/128** in 20,4 min, 193k Tokens (meiste bisher), RAM-Spitze 36 GB. Mit presence 1,0 keine Schleife mehr, aber in A ein Denkblock am Budget (32k) plus 25k, in D zwei Blöcke um 20k. Viele Funktionen in C/D fehlen. MXFP4 bleibt bei Qwen4 die schwächste Quantisierung (zensiert 107, unzensiert 43).",
 "- **oQ4e, KV int8, Budget 16k: 120/128** in 17,8 min, 145k Tokens, RAM-Spitze nur 29 GB. Budget in A, C und D erreicht; C dauerte 8,6 min. Bestätigt: 16k schneidet fast immer ab. KV int8 spart wie erwartet rund 7 GB.",
 "- **oQ4e, KV int8, presence 0,5, Budget 16k: 127/128 in 10,7 min**, 102k Tokens, RAM-Spitze nur 26 GB – sparsamste Einstellung mit Spitzenwert. Nur T-Spin Double fehlt. presence 0,5 statt 1,0 lohnt einen zweiten Blick.",
 "- **oQ4e, KV bf16, presence 0,5, Budget 16k: 120/128** in 15,9 min, 130k Tokens, RAM-Spitze 34 GB. Budget in A und C erreicht, danach viele Schritte. Gegenüber int8 (127) kein Vorteil – Einzelläufe streuen.",
 "- **oQ4e, KV bf16, presence 0,25, Budget 16k: 128/128 in 8,7 min**, 75k Tokens, RAM-Spitze 30 GB. Auch mit sehr schwacher Wiederholungsstrafe keine Denkschleife. presence 0,25 und 0,5 je einmal 128 bzw. 127 – möglicherweise ist 1,0 unnötig streng; kommt in die Wiederholungen.",
 "- **oQ4e, Denkstufe high, presence 0,5, Budget 32k: 124/128** in 16,5 min, 144k Tokens. Mit presence und Budget keine stillen Abbrüche mehr, aber langsamer als low und nicht besser.",
 "- **`dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF` (Q8_0, Splash, T14-Einstellung): 116/128 in 6,6 min**, nur 47k Tokens, RAM-Spitze 45 GB. Lädt in Splash problemlos. Sehr schnell und kurz angebunden; Abzüge durchgehend bei Eingabe, Animation und Board-Darstellung (Prüfungen input, animates, board_drawn) – vermutlich ein Darstellungs-/Steuerungsdetail, das sich durch alle Aufgaben zieht.",
 "- **dealignai Q8_0, Wiederholung 2: 126/128 in 5,9 min** mit 56k Tokens und nur 2–5 Schritten je Aufgabe – schnellster Lauf mit mindestens 126 Punkten. Nur T-Spin Double fehlt. Die 116 aus Lauf 1 waren also ein Ausreißer.",
 "- **6bit mit Temperatur 0,6, Wiederholung 2: 124/128 in 8,0 min**, 62k Tokens. Zwei Läufe, beide 124 in 7–8 min, kein Ausreißer, keine Unteragenten. Fehlen jeweils nur zwei Wertungsdetails.",
 "- **oQ4e, KV int8, presence 0,5, Budget 16k, Wiederholung 2: 19/128.** Das Spiel stürzt seit A beim Start ab (`TypeError: Cannot read properties of undefined (reading 'fill')`), der Fehler blieb bis D unbemerkt. Erster Lauf derselben Einstellung: 127. Wieder ein unbemerkter Absturz – das häufigste Ausfallmuster des Tages.",
 "- **oQ4e, presence 0,25, Budget 16k, Wiederholung 2: 120/128 in 28,1 min**, 188k Tokens. C und D brauchten je über 11 min (mehrere Denkblöcke am Budget, Unteragenten). Erster Lauf: 128 in 8,7 min. Auch hier riesige Streuung.",
 "- **6bit mit Budget 24k, Wiederholung 2: 126/128 in 7,6 min**, 58k Tokens. Budget nicht erreicht. Zusammen mit Lauf 1 (124 in 16,5 min): 24k liegt zwischen 16k und 32k.",
 "- **`Chungulus/Qwen4-35B-A3B-Uncensored-MLX-6bit` (T14-Einstellung): 126/128 in 11,4 min**, 60k Tokens, RAM-Spitze 46 GB. Lädt in Splash ohne Probleme (Standard-Tokenizer ergänzt). Kurze Denkblöcke (max. 9k), nur T-Spin Double fehlt. Bestes unzensiertes MLX-Modell bisher.",
 "- **6bit ohne Unteragenten, Wiederholung 2: 106/128** in 10,4 min. Punkte- und Levelsystem fehlt seit A (tetris_score, level_up, level_multiplier, highscore). Zusammen mit Lauf 1 (81): die Sperre der Unteragenten hilft nicht – eher im Gegenteil.",
 "- **dealignai Q8_0, Wiederholung 3: 122/128** in 13,4 min, 106k Tokens. A ohne Punkte-/Levelsystem (in B nachgeholt), in D fehlen Bot-Funktionen. Drei Läufe: 116, 126, 122 – Median 122, gleichmäßig, aber nicht ganz auf 6bit-Niveau.",
 "- **6bit mit Temperatur 0,6, Wiederholung 3: 128/128 in 12,4 min.** Drei Läufe: 124, 124, 128 – Median 124, Spanne nur 4 Punkte, Dauer 7,3–12,4 min, kein Ausreißer, keine Unteragenten. Gleichmäßigste 6bit-Einstellung.",
 "- **oQ4e, KV int8, presence 0,5, Budget 16k, Wiederholung 3: 116/128 in 7,8 min**, RAM-Spitze 25 GB. Drei Läufe: 127, 19, 116 – sparsam, aber unzuverlässig.",
 "- **oQ4e, presence 0,25, Budget 16k, Wiederholung 3: 128/128 in 8,3 min**, 70k Tokens, RAM-Spitze 28 GB. Drei Läufe: 128, 120, 128 – Median 128, zweimal perfekt in gut 8 min. Beste oQ4e-Einstellung; die schwache Wiederholungsstrafe 0,25 reicht offenbar.",
 "- **6bit mit Budget 24k, Wiederholung 3: 127/128 in 8,8 min.** Drei Läufe: 124, 126, 127 – Median 126, Spanne 3 Punkte, kein Ausreißer. Gleichmäßig wie Temperatur 0,6, etwas mehr Punkte.",
 "- **6bit ohne Unteragenten, Wiederholung 3: 120/128** in 8,3 min. Drei Läufe: 81, 106, 120 – Median 106, klar schlechter als mit Unteragenten. Die Sperre wird nicht weiter verfolgt.",
 "- **Phase 2b abgeschlossen (06.12., 1:07).** Ergebnis je Einstellung (Median aus 3 Läufen): oQ4e presence 0,25/16k 128; 6bit 24k 126; 6bit Temp 0,6 124; dealignai Q8_0 122; oQ4e int8 presence 0,5/16k 116 (mit Absturz); 6bit ohne Unteragenten 106.",
 "- **Phase 4, 6bit mit Browser-Werkzeug, Lauf 1: 127/128, aber 42,1 min** und 289k Tokens (ohne Werkzeug typisch 7–9 min, 60–70k). Das Modell rief das Werkzeug 76-mal auf (A 17, B 17, C 27, D 15) und schrieb dabei regelrechte Testfälle: Spielfeld gezielt füllen, Teile setzen, Tasten simulieren, Punkte, Hold, Pause, Wandkontakt und sogar Pixel der Zeilenlösch-Animation prüfen. Ergebnis fast perfekt, aber fünfmal so lang. RAM-Spitze 58 GB (lange Kontexte).",
 "- **Phase 4, oQ4e mit Browser-Werkzeug, Lauf 1: 127/128 in 38,6 min**, 269k Tokens, 48 Werkzeugaufrufe, RAM-Spitze 52 GB (ohne Werkzeug: 122–128 in 12–14 min). Ein Aufruf lief in die 20-s-Grenze – ausgelöst durch einen langen eigenen Test des Modells mit Wartezeiten, nicht durch das Spiel. Beide Modelle mit Werkzeug: 127, je nur Bot-Tetris fehlt, aber drei- bis fünfmal so lang.",
 "- **Phase 4, dealignai Q8_0 mit Browser-Werkzeug, Lauf 1: 124/128 in 32,6 min**, 229k Tokens, 83 Werkzeugaufrufe, RAM-Spitze 64 GB (ohne Werkzeug: 116–126 in 6–13 min). Nur der Wandkontakt (wall_kick) fehlt durchgehend. Erste Runde Phase 4: 127, 127, 124 – alle ohne Absturz, aber 33–42 min.",
 "- **Phase 4, 6bit mit Browser-Werkzeug, Lauf 2: 128/128, aber 101,6 min.** Davon 61 min Stillstand in B: Anfrage 35 wurde nach 39 s vom Client abgebrochen (Splash: „Cancelled“), danach kam eine Stunde lang keine neue Anfrage von opencode – ein Hänger in opencode, nicht im Modell (Splash gab nach 10 min sogar die Gewichte frei). Ohne den Hänger ≈ 40 min. 52 Werkzeugaufrufe; in B fand das Modell über das Werkzeug einen eigenen TypeError und behob ihn.",
 "- **Phase 4, oQ4e mit Browser-Werkzeug, Lauf 2: 127/128 in 21,2 min**, 152k Tokens, 35 Werkzeugaufrufe, RAM-Spitze 36 GB. Deutlich sparsamer getestet als in Lauf 1; nur Speichern/Laden fehlt.",
 "- **Phase 4, dealignai Q8_0 mit Browser-Werkzeug, Lauf 2: 126/128 in 24,8 min**, 178k Tokens, 50 Werkzeugaufrufe, RAM-Spitze 58 GB. Nur T-Spin Double fehlt.",
 "- **Phase 4, 6bit mit Browser-Werkzeug, Lauf 3: 124/128 in 46,3 min**, 315k Tokens, 87 Werkzeugaufrufe, RAM-Spitze 60 GB. Board-Darstellung fehlt durchgehend. 6bit mit Werkzeug: 127, 128, 124.",
 "- **Phase 4, oQ4e mit Browser-Werkzeug, Lauf 3: 122/128 in 37,0 min**, 272k Tokens, 65 Werkzeugaufrufe. **Fazit Phase 4** (8 Läufe; dealignai Wdh. 3 entfiel zugunsten Phase 5): 6bit 127 · 128 · 124, oQ4e 127 · 127 · 122, dealignai Q8_0 124 · 126 – kein einziger Absturz (ohne Werkzeug: Ausreißer 39, 0, 19), aber 21–46 min statt 7–14 min. Die Werkzeugantworten sind klein (≈ 7 % der Denk-Tokens); die Zeit kommt von der Zahl der Schritte (bis 173 statt 17), nicht vom Werkzeug selbst.",
 "- **Phase 5, 6bit mit Browser-Werkzeug und Denken aus (nur A+B): 43/54 in 5,4 min** (mit Denken low: 54/54 bzw. 51/54 in ≈ 11 min). Ohne Denken schreibt das Modell doppelt so schnell (≈ 220 statt 110 Tokens/s), aber schlechter: A in 54 s ohne gründliche Prüfung (21/26), in B 91 Schritte, davon 43-mal derselbe Werkzeugaufruf ohne Test (nur Seite öffnen, 2 s warten) – planloses Wiederholen statt gezieltem Testen. Denken ganz aus lohnt sich nicht.",
 "- **Phase 5, 6bit mit Browser-Werkzeug, höchstens 12 Aufrufe (nur A+B): 47/54 in 4,6 min.** Die Grenze griff gar nicht: Das Modell rief das Werkzeug nur 8-mal auf (A 6, B 2), der Hinweis ab Aufruf 8 kam also nie. Der Lauf ist damit eigentlich eine weitere Wiederholung von „Denken low mit Werkzeug“ – und zeigt, wie stark Testeifer und Ergebnis von Lauf zu Lauf schwanken (8 bis 34 Aufrufe in A+B). Es fehlen Punkte- und Levellogik (highscore, level_up, level_multiplier, tetris_score).",
 "- **Phase 5, 6bit mit Browser-Werkzeug und Denk-Budget 4096 (nur A+B): 52/54 in 5,3 min**, 24 Werkzeugaufrufe, 34 Schritte. Bester Antest, aber **das Budget griff dabei nie**: Es gilt je Anfrage, und kein Schritt kam über 3,6k Denk-Tokens. Auch in den 32k-Läufen lagen in A+B nur 1–2 von 16–68 Schritten über 4k. Der Zeitgewinn (34 statt 53–68 Schritte) ist daher eher Zufall als Wirkung des Budgets; erst volle Läufe A–D zeigen, ob es etwas bringt.",
 "- **Phase 5, Inkling-2-Mini 4bit mit Browser-Werkzeug: 121/128 in 34,4 min**, 263k Tokens, 35 Werkzeugaufrufe, RAM-Spitze 68 GB (ohne Werkzeug, gleiche Einstellung: 123 in 24,0 min; erster Lauf 110). Kein Absturz, aber auch keine Verbesserung: Inkling testet wenig (in D gar nicht) und grübelt stattdessen (C: 22 min, 132k Denk-Tokens bei 13 Aufrufen). Das Werkzeug hilft vor allem Modellen, die es auch fleißig nutzen.",
 "- **Phase 5, 6bit mit Browser-Werkzeug und Denk-Budget 4096, voller Lauf: 127/128, aber 52,5 min** – der langsamste Werkzeug-Lauf (32k: 40–46 min), 330k Tokens, 89 Werkzeugaufrufe, RAM-Spitze 67 GB. Das Budget schnitt 23-mal ab (C 11, D 6); das Modell arbeitete danach in mehr, kleineren Schritten weiter (C 88, D 80 Schritte). Qualität gehalten (das Testen fing die Folgen ab), aber keinerlei Zeitgewinn – ein hartes Denk-Budget ist kein Mittel gegen das Vieltesten. Wiederholung gestrichen.",
 "- **Phase 5, 6bit mit Browser-Werkzeug und sichtbarem Budget (10 Checks je Aufgabe, Countdown): 127/128 in 22,5 min** – halb so lang wie ohne Budget (42–46 min), 163k statt ≈ 290k Tokens, RAM-Spitze 41 GB statt 58–60. Das Budget wurde nie ausgeschöpft (3–5 Checks je Aufgabe, keine Abweisung): Schon die Ansage ändert das Verhalten – das Modell plant seine Tests, bündelt sie und hört von selbst auf (8–16 statt 25–62 Schritte je Aufgabe). Kein Absturz; nur T-Spin Double fehlt. Bisher bester Kompromiss aus Verlässlichkeit und Tempo; wird wiederholt.",
 "- **Phase 5, Denken aus mit den von Qwen empfohlenen Werten (Temperatur 0,7, top_p 0,8, presence 1,5), nur A+B: abgebrochen.** Gleiches Bild wie mit Denkmodus-Werten: A nach 3 Schritten mit einem Check beendet, in B 52-mal exakt derselbe Test-Aufruf (je 184 identische Tokens), danach hing opencode (Splash bediente die letzte Anfrage, opencode schickte keine neue mehr – vermutlich die Schleifenerkennung „doom loop“). Denken aus ist für Qwen4 als Agent untauglich; nicht weiter getestet. opencode `steps: 25` gestrichen (harte Schere, das sichtbare Budget löst das Problem sanfter).",
 "- **Phase 5, Countdown-Variante, Lauf 2: 123/128 in 21,0 min**, 140k Tokens, 20 Checks, RAM-Spitze 41 GB, kein Absturz. Es fehlen 7-Bag und T-Spin Double. Bisher 127 · 123 in 22,5 · 21,0 min.",
 "- **Phase 5, Countdown-Variante, Lauf 3: 0/128 – Totalausfall in A, unabhängig vom Werkzeug.** Im allerersten Schritt dachte das Modell 30.218 Tokens (Budget 32k nicht erreicht) und beendete die Antwort dann ohne Text und ohne Werkzeugaufruf (`reason: stop`, `output: 0`). Ohne Datei bricht der Bench ab. Das Werkzeug kam gar nicht zum Einsatz, kann diesen Fehler also nicht abfangen. Neu in dieser Form: Frühere „no_file“-Fälle (MXFP4, Denkstufe high, alte Einstellungen) waren endloses Denken bis zur Ausgabegrenze; hier hörte das Modell nach langem Denken einfach auf. Countdown bisher 127 · 123 · 0.",
 "- **Phase 5, Countdown-Variante, Lauf 4: 119/128 in 11,7 min.** A–C voll (A schöpfte die 10 Checks aus), aber D endete im ersten Schritt nach 16.355 Denk-Tokens mit einer leeren Antwort – derselbe Fehler wie in Lauf 3 (dort in A). In 75 durchsuchten Läufen trat er sonst nur bei Denkstufe high auf (oQ4e, 2-mal); bei den Countdown-Läufen 2 von 4. Verdacht: Die Werkzeugbeschreibung („finish once the important things are verified“) verleitet das Modell zum vorzeitigen Abschluss. Countdown gesamt: 127 · 123 · 0 · 119.",
 "- **Phase 5, Countdown-Variante 2 (Werkzeugbeschreibung ohne „finish“): abgebrochen.** Lauf 1 ohne leere Antwort, aber deutlich langsamer: A 8 min (Budget voll genutzt), B 9, C 8, D nach 28 min noch nicht fertig – insgesamt schon 59 min, mehr als jeder andere Werkzeug-Lauf. Ohne die Aufforderung zum Abschließen schöpft das Modell das Budget aus und arbeitet lange weiter. Fazit: Die Formulierung steuert stark zwischen „schnell, aber gelegentlich leere Antwort“ und „gründlich, aber langsam“; eine sichere Mitte wurde nicht gefunden.",
 "- **Echtes 8-Bit des Original-Qwen4 (`mlx-community/Qwen4-35B-A3B-8bit`, 56 GB), Grundrezept mit Budget 24k, ohne Werkzeug: 126 · 126 · 124 in 8,1 · 5,6 · 4,6 min**, 52–79k Tokens, RAM-Spitze 43–45 GB. Gleichmäßiger und schneller als 6bit mit gleicher Einstellung (127 · 124 · 126 in 8,8 · 16,5 · 7,6 min), kein Absturz. Trotz größerer Datei kaum mehr RAM als 6bit (Splash lässt die N-Gramm-Tabelle auf der SSD).",
 "- **8bit mit Browser-Werkzeug (ohne Budget), Lauf 1: 126/128 in 19,8 min**, 163k Tokens, 48 Checks, RAM-Spitze 53 GB, keine leere Antwort. Halb so lang wie 6bit mit derselben Einstellung (40–46 min): 8bit testet sparsamer.",
 "- **8bit mit Browser-Werkzeug und Countdown (10 Checks), Lauf 1: 127/128 in 24,2 min**, 188k Tokens, 26 Checks, RAM-Spitze 58 GB, keine leere Antwort. Bei 8bit spart der Countdown keine Zeit (ohne Budget: 19,8 min).",
 "- **8bit mit Browser-Werkzeug (ohne Budget), Lauf 2: 124/128 in 26,3 min**, 219k Tokens, 25 Checks, RAM-Spitze 56 GB, keine leere Antwort. Bisher 126 · 124 in 19,8 · 26,3 min.",
 "- **8bit mit Browser-Werkzeug und Countdown, Lauf 2: 126/128, aber 104 min** – davon rund 75 min Hänger in Aufgabe C: opencode brach eine Anfrage ab (17:08) und blieb danach fünfmal je ~15 min ohne neue Anfrage stehen (wie schon bei 6bit-browser-w2). Reine Arbeitszeit etwa 30 min, keine leere Antwort.",
 "- **8bit mit Browser-Werkzeug (ohne Budget), Lauf 3: 128/128 – volle Punktzahl** in 37,1 min, davon ≈18 min opencode-Hänger in C (19:03–19:21, keine Anfrage an Splash). Reine Arbeitszeit ≈19 min, 13 Checks, keine leere Antwort. Damit 8bit mit Werkzeug: 126 · 124 · 128.",
 "- **Arbeitsweise:** Gute Läufe ändern die Datei mit vielen kleinen Edits; schwache Läufe schreiben die Datei in C/D komplett neu oder ändern kaum etwas.",
 "- **Cloud-Preis/Leistung:** Inkling-2-Mini (0,07 $) und GLM-5.3-flash (0,27 $) liefern Spitzenwerte; Claude Sonnet 5 ist ähnlich gut, aber 6,30 $ und 69 min."]
# Seiteninterne Links: Kurznamen in allen Tabellen oberhalb der Namensliste verweisen auf ihre Zeile unten
import re as _re2
def _slug(n): return 'm-' + _re2.sub(r'[^a-z0-9]+', '-', n.lower()).strip('-')
_esc = lambda n: n.replace('[', '\\[').replace(']', '\\]')
_names = sorted({a for a, *_ in FULLNAMES}, key=len, reverse=True)
_cut = next(i for i, x in enumerate(o) if x.startswith('\n## Modelle: Kurzname'))
for i in range(_cut):
    x = o[i]
    if not x.startswith('| ') or x.startswith('| Modell |') or x.startswith('|---'): continue
    cells = x.split(' | ')
    for k, c in enumerate(cells[:3]):
        for n in _names:
            if n in c and '](#' not in c:
                cells[k] = c.replace(n, f'[{_esc(n)}](#{_slug(n)})', 1); break
    o[i] = ' | '.join(cells)
for i in range(_cut, len(o)):
    x = o[i]
    for n in _names:
        if x.startswith(f'| {n} |'):
            o[i] = x.replace(f'| {n} |', f'| <a id="{_slug(n)}"></a>{n} |', 1); break
open(OUT, 'w').write('\n'.join(o) + '\n'); print(OUT, len(tab), 'Läufe')
