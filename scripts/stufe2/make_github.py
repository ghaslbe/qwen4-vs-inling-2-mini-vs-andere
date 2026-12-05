#!/usr/bin/env python3
"""Baut ~/lmstudio-bench/github neu auf: bereinigte Kopien aller Skripte, Tests, Prompts, Daten, Logs und Läufe.
Die handgeschriebenen Dokumente (README.md, docs/*.md außer den kopierten) bleiben unberührt.
Bereinigung: API-Schlüssel, Benutzername, Heimnetz-Adresse."""
import os, re, sys, json, glob, shutil
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(H); G = os.path.join(ROOT, 'github')
USER = os.path.basename(os.path.expanduser('~'))
SECRETS = []
kf = os.path.join(ROOT, '.openrouter-key')
if os.path.exists(kf): SECRETS.append(open(kf).read().strip())
SUBS = [(re.compile(r'sk-or-[A-Za-z0-9_-]{8,}'), 'REDACTED'), (re.compile(r'("apiKey"\s*:\s*")[^"]*(")'), r'\1REDACTED\2'),
        (re.compile(r'192\.168\.178\.191'), 'm5max.local'), (re.compile(r'192\.168\.\d+\.\d+'), 'lan-host'),
        (re.compile(r'/Users/' + re.escape(USER) + r'\b'), '/Users/USER'), (re.compile(r'\b' + re.escape(USER) + r'@'), 'USER@'),
        (re.compile(r'[A-Za-z0-9._-]+@gmail\.com'), 'REDACTED')]
def clean(s):
    for k in SECRETS:
        if k: s = s.replace(k, 'REDACTED')
    for rx, rep in SUBS: s = rx.sub(rep, s)
    return s
def put(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    try: s = open(src, encoding='utf-8').read()
    except UnicodeDecodeError: shutil.copyfile(src, dst); return
    open(dst, 'w', encoding='utf-8').write(clean(s))
    if os.access(src, os.X_OK): os.chmod(dst, 0o755)
for d in ('scripts', 'data', 'logs', 'runs'):
    shutil.rmtree(os.path.join(G, d), ignore_errors=True)
n = 0
# Skripte, Tests, Prompts
for f in ['bench.py', 'test_game.mjs', 'report.py', 'retest.py', 'make_md.py', 'prompt.txt', 'sheet.mjs', 'sheet.html']:
    put(os.path.join(ROOT, f), os.path.join(G, 'scripts', 'stufe1', f)); n += 1
for f in sorted(glob.glob(os.path.join(H, '*.py')) + glob.glob(os.path.join(H, '*.sh')) + glob.glob(os.path.join(H, '*.mjs')) + glob.glob(os.path.join(H, 'prompt-*.txt'))):
    put(f, os.path.join(G, 'scripts', 'stufe2', os.path.basename(f))); n += 1
# Daten
for f in ['results.jsonl', 'lms-ls.json', 'lms-ls-now.json', 'lms-ls-2026-12-05.json', 'models-v1.json', 'optik.json', 'failed-paths.txt', 'move-dirs.txt', 'move-small.txt']:
    if os.path.exists(os.path.join(ROOT, f)): put(os.path.join(ROOT, f), os.path.join(G, 'data', 'stufe1' if f == 'results.jsonl' else 'lmstudio', f)); n += 1
for f in glob.glob(os.path.join(H, 'results*.jsonl')): put(f, os.path.join(G, 'data', 'stufe2', os.path.basename(f))); n += 1
shutil.copyfile(os.path.join(ROOT, 'sheet.png'), os.path.join(G, 'data', 'stufe1', 'optik-uebersicht.png'))
# Logs
for f in glob.glob(os.path.join(ROOT, '*.log')): put(f, os.path.join(G, 'logs', 'stufe1', os.path.basename(f))); n += 1
for f in glob.glob(os.path.join(H, '*.log')): put(f, os.path.join(G, 'logs', 'stufe2', os.path.basename(f))); n += 1
# Läufe: erzeugte Spiele, Ereignisprotokolle, opencode-Konfiguration (ohne Schlüssel)
for rd in ('runs', 'runs-ext', 'runs-r4', 'runs-r5'):
    base = os.path.join(H, rd)
    for dp, dn, fn in os.walk(base):
        dn[:] = [x for x in dn if x not in ('node_modules', '.git', '__pycache__')]
        for f in fn:
            if f == '.DS_Store' or f.endswith('.png') and os.path.getsize(os.path.join(dp, f)) > 2_000_000: continue
            src = os.path.join(dp, f)
            if os.path.getsize(src) == 0: continue
            put(src, os.path.join(G, 'runs', rd, os.path.relpath(src, base))); n += 1
# kopierte Dokumente
for f, t in [('TESTS.md', '04-tests-und-prompts.md'), ('ERGEBNISSE.md', '05-ergebnisse-stufe1-bis-runde5.md'), ('RUNDE5.md', '06-runde5-alle-laeufe.md'), ('ERKENNTNISSE.md', '07-erkenntnisse-stufe1-bis-runde5.md')]:
    put(os.path.join(ROOT, f), os.path.join(G, 'docs', t)); n += 1

# docs/02-modelle.md aus den LM-Studio-Daten erzeugen
def lms(f):
    p = os.path.join(ROOT, f); return json.load(open(p)) if os.path.exists(p) else []
old, new = lms('lms-ls.json'), lms('lms-ls-2026-12-05.json')
s1 = {}
for l in open(os.path.join(ROOT, 'results.jsonl')):
    r = json.loads(l); t = r.get('test') or {}
    s1[r['model']] = (f"{t.get('passed', '–')}/{t.get('total', 11)}" if t else r.get('status', '–'))
def row(x, extra=''):
    q = x.get('quantization') or {}
    return f"| `{x['path']}` | `{x['modelKey']}` | {x.get('publisher','')} | {x.get('architecture') or ''} | {x.get('paramsString') or ''} | {q.get('name') or ''} | {x['format']} | {x['sizeBytes']/1e9:.1f} | {x.get('maxContextLength') or ''} | {extra} |"
HEAD = "| Hugging-Face-Pfad (Ordner in LM Studio) | LM-Studio-Schlüssel | Ersteller | Architektur | Parameter | Quant. | Format | GB | max. Kontext | {} |\n|---|---|---|---|---|---|---|---|---|---|"
static = open(os.path.join(G, 'docs', '_02-modelle-kopf.md'), encoding='utf-8').read() if os.path.exists(os.path.join(G, 'docs', '_02-modelle-kopf.md')) else ''
o = [static, "\n## Alle Qwen4-Dateien auf dem Rechner (LM Studio `lms ls --json`, 05.12.2026)\n", HEAD.format('Hinweis')]
for x in sorted(new, key=lambda x: x['path'].lower()):
    if 'wen4' in x['path']: o.append(row(x))
o += ["\n## Vollständige LM-Studio-Modellliste zu Beginn (03.12.2026, 106 Einträge)\n", "Spalte „Stufe 1“: Ergebnis des einfachen Tests (bestandene Prüfungen von 11), „–“ = nicht getestet (kein Sprachmodell für Code, Ladefehler oder Embedding/OCR).\n", HEAD.format('Stufe 1')]
for x in sorted(old, key=lambda x: x['path'].lower()):
    o.append(row(x, s1.get(x['modelKey'], '–')))
o += ["\n## LM-Studio-Modellliste am 05.12.2026 (nach dem Aufräumen, 60 Einträge)\n", "53 nicht funktionierende oder durchgefallene Modelle wurden am 03.12. nach `/Volumes/T7minimac/non-working/` verschoben, danach kamen die Qwen4-Modelle dazu.\n", HEAD.format('')]
for x in sorted(new, key=lambda x: x['path'].lower()): o.append(row(x))
open(os.path.join(G, 'docs', '02-modelle.md'), 'w', encoding='utf-8').write(clean('\n'.join(o)) + '\n')
# Prüfung: keine Geheimnisse / privaten Angaben mehr
bad = []
for dp, dn, fn in os.walk(G):
    for f in fn:
        p = os.path.join(dp, f)
        try: s = open(p, encoding='utf-8').read()
        except Exception: continue
        if any(k and k in s for k in SECRETS) or re.search(r'sk-or-[A-Za-z0-9]|192\.168\.|/Users/' + re.escape(USER) + r'\b|@gmail\.com|\b' + re.escape(USER) + '@', s): bad.append(os.path.relpath(p, G))
print(f'{n} Dateien kopiert nach {G}'); print('PRIVAT-CHECK:', 'OK' if not bad else 'FUNDE: ' + ', '.join(bad[:20]))
sys.exit(1 if bad else 0)
