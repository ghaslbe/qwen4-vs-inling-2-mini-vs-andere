#!/usr/bin/env python3
import json, os
H = os.path.expanduser("~/lmstudio-bench")
def jl(p): return [json.loads(l) for l in open(os.path.join(H, p)) if l.strip()]
def m(s): return f"{s/60:.1f}" if isinstance(s, (int, float)) else "-"
def n(x): return f"{x:,}".replace(",", ".") if isinstance(x, int) else "-"
def fails(t):
    return [k for k in ("logic", "basic") for k, v in (((t or {}).get(k) or {}).get("checks") or {}).items() if not v] if False else \
           [c for g in ("logic", "basic") for c, v in (((t or {}).get(g) or {}).get("checks") or {}).items() if not v]

L = []; w = L.append
w("# LLM-Benchmark auf m5max.local (Apple M5 Max, 128 GB)\n")
w("Stand: 03.12.2026. Alle Modelle wurden mit opencode als Agent getestet (`opencode run`, nur Datei-Werkzeuge, kein Bash/Web), "
  "Kontext 64k, das erzeugte Spiel automatisch per Playwright/Chromium geprüft.\n")
w("Nicht aufgeführt: Modelle, die nie gestartet sind (Ladefehler, nicht mehr getestet).\n")

# ---------------- Ergebnis
w("## Ergebnis auf einen Blick\n")
w("| Platz | Modell | Engine | Runden | Punkte gesamt | Dauer je Runde (A+B) | RAM |")
w("|---|---|---|---|---|---|---|")
w("| 🥇 | Qwen3.8-Flash-Next IQ3_S | Strata | 3/3 bestanden | 162/162 (fehlerfrei) | 4,8–5,5 min | 78 GB Modelldateien, Experten teils von SSD |")
w("| 🥈 | `mlx-community/Inkling-2-Mini-4bit` (Denkstufe low) | Splash + DFlash2 | 3/3 bestanden | 155/162 | 4,9–5,4 min | 21 GB |")
w("| 🥉 | qwen3.8-flash-next-gsq-rco-coder IQ1_M | LM Studio | 1 Runde | 54/54 | 24,4 min | – |")
w("")
w("**Fazit:** Qwen3.8-Flash-Next auf Strata ist schnell *und* fehlerfrei. Inkling-2-Mini über Splash ist gleich schnell bei einem Viertel des Speichers, "
  "macht aber gelegentlich kleine Fehler (Hold, Wall Kick, Pause). Inkling nur mit niedriger Denkstufe verwenden – mit Standard-Denkstufe gerät es in Denkschleifen und ist ~6× langsamer.\n")

# ---------------- Stufe 1
w("## Stufe 1: einfaches Tetris (11 Prüfungen)\n")
w("Aufgabe: Tetris im Gameboy-Stil, eine Datei `index.html`, Test-API `window.game`. Zeitlimit 20 min. Engine: LM Studio (MLX/omlx bzw. llama.cpp). "
  "Prüfungen: canvas, renders, animates, state_api, input, hard_drop, board_drawn, palette, size, game_over, no_js_errors. "
  "Optik per Screenshot von Hand bewertet.\n")
w("| Modell | Ersteller | Quant | Format | Ergebnis | Test | Optik | Schritte | tok/s | tok/s gesamt | Kontext-Peak | Dauer (min) |")
w("|---|---|---|---|---|---|---|---|---|---|---|---|")
for line in open(os.path.join(H, "report.md")):
    if not line.startswith("| ") or line.startswith("| Modell") or "load_failed" in line: continue
    c = [x.strip() for x in line.strip().strip("|").split("|")]
    # Modell Ersteller Quant Format Status Test Optik Schritte tok/s tokges Kontext Peak Dauer
    st = c[4]
    if st.startswith("no_file"): st = "ausgeschieden: kein Spiel" + (" (zu lange)" if "timeout" in st else "")
    elif st == "Browser hängt": st = "Spiel hängt"
    elif st == "ok (timeout)": st = "ok (Zeitlimit erreicht)"
    w(f"| {c[0]} | {c[1]} | {c[2]} | {c[3]} | {st} | {c[5]} | {c[6]} | {c[7]} | {c[8]} | {c[9]} | {c[11]} | {c[12].replace(' min','')} |")
w("")

# ---------------- Stufe 2
w("## Stufe 2: Tetris mit Regeln + Folgeaufgabe (K.-o.)\n")
w("- **Aufgabe A (26 Punkte):** 7-Bag, SRS-Drehung mit Wall Kicks, Ghost, Hold (C), Punkte 40/100/300/1200 × (Level+1), Level alle 10 Reihen, "
  "ausführliche Test-API (`window.game`, `window.gameTest`). 15 Logik- + 11 Basisprüfungen.")
w("- **Folgeaufgabe B (28 Punkte), gleiche Sitzung:** Pause mit P (`game.paused`), Blinken gelöschter Reihen ≤ 300 ms, Highscore in localStorage. 17 Logik- + 11 Basisprüfungen.")
w("- **Regel:** wer kein Spiel liefert, zu lange braucht oder in B unter 80 % liegt, ist raus. Wer besteht, wird wiederholt (Runde 2, 3), um Glückstreffer auszuschließen.")
w("- tok/s = gemessene Generierungsgeschwindigkeit; tok/s gesamt = Tokens / Laufzeit inkl. Prompt-Verarbeitung und Werkzeugen.\n")

runs = []
for r in jl("stage2/results.jsonl"):
    if r["model"] == "qwen3.8-flash-next-gsq-rco-coder" and r["round"] == 0: continue  # identisch mit R1
    runs.append(dict(r, engine="LM Studio", round=max(r["round"], 1), limit="25 / 15"))
for r in jl("stage2/results-ext.jsonl"):
    e = "Strata" if r["model"].startswith("strata/") else "Splash + DFlash2"
    runs.append(dict(r, engine=e, limit=f"{(r.get('ta') or 0)//60} / {(r.get('tb') or 0)//60}"))

NAMES = {
 "strata/qwen3.8-flash-next-iq3_s": "Qwen3.8-Flash-Next IQ3_S",
 "splash/inkling-2-mini-4bit-low": "Inkling-2-Mini 4bit · Denkstufe low",
 "splash/inkling-2-mini-4bit": "Inkling-2-Mini 4bit · Denkstufe Standard",
 "splash/qwen3.8-27b-4bit-low": "Qwen3.8-27B 4bit · Denkstufe low",
 "splash/ternary-bonsai-2.5-27b-pq2_0": "Ternary Bonsai 2.5 27B PQ2_0",
}
def verdict(r):
    a, b = r.get("a") or {}, r.get("b") or {}
    if r["status"] != "ok":
        return "❌ raus: zu lange, kein Spiel" if a.get("timeout") else "❌ raus: kein Spiel"
    p = ((b.get("test") or {}).get("pct") or 0)
    return "✅ weiter" if p >= 80 else f"❌ raus ({p:.0f} %)"

w("### Alle Läufe\n")
w("| Runde | Modell | Engine | Limit A/B (min) | A | B | Dauer A + B (min) | Schritte A + B | Tokens A + B | Kontext-Peak | tok/s | tok/s gesamt A | fehlgeschlagene Prüfungen (B) | Urteil |")
w("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for r in sorted(runs, key=lambda r: (r["round"], r["engine"], r["model"])):
    a, b = r.get("a") or {}, r.get("b") or {}
    ta, tb = a.get("test") or {}, b.get("test") or {}
    f = fails(tb) if tb else fails(ta)
    errs = (((tb or ta).get("logic") or {}).get("errors") or [])[:1]
    fx = ", ".join(f) + (f" ({errs[0][:40]})" if errs and "HARNESS" not in errs[0] else "")
    w(f"| {r['round']} | {NAMES.get(r['model'], r['model'])} | {r['engine']} | {r['limit']} | {ta.get('score','-')} | {tb.get('score','-')} | "
      f"{m(a.get('wall_s'))} + {m(b.get('wall_s'))} | {a.get('steps','-')} + {b.get('steps','-')} | {n(a.get('tokens'))} + {n(b.get('tokens'))} | "
      f"{n(max(a.get('peak') or 0, b.get('peak') or 0) or None)} | {(r.get('decode') or {}).get('tps', 0):.0f} | {a.get('tps_total') or '-'} | {fx or '–'} | {verdict(r)} |")
w("| 2 | Ternary Bonsai 2.5 27B PQ2_0 | Splash + DFlash2 | 120 / 60 | – | – | > 22 + > 7 | 21 + 3 | – | – | – | – | – | ❌ raus: zu lange |")
w("| 1 | `peculiar-ragdoll/Tiel-Coder-35B-A3B-MLX-oQ4e-MTP` | LM Studio | 12 / 12 | – | – | > 10 | 2 | 66.469 | – | – | – | – | ❌ raus: zu lange, kein Spiel |")
w("")

# ---------------- Zusammenfassungen je Modell
w("### Zusammenfassung je Modell\n")
S = [
("Qwen3.8-Flash-Next IQ3_S auf Strata (🥇)",
 "Drei Runden, jedes Mal 26/26 und 28/28, keine einzige fehlgeschlagene Prüfung. ~90 tok/s, nur 15–18k Tokens für A – das Modell denkt kurz und schreibt zielgerichtet. "
 "Runden 2 und 3 liefen mit 12-min-Limit, beide in unter 6 min fertig."),
("Inkling-2-Mini 4bit · Splash, Denkstufe low (🥈)",
 "Drei Runden bestanden (54, 53, 48 von 54 Punkten), jeweils ~5 min. Generierung 79–101 tok/s, mit DFlash2 4–5 Tokens pro Rechenschritt. "
 "Fehler: Runde 2 Pause, Runde 3 Hold, Wall Kick und ein Animationstest. 21 GB RAM (Modell 16,1 GB + Draft + KV-Cache)."),
("Inkling-2-Mini 4bit · Splash, Denkstufe Standard",
 "Bestanden (25/26, 28/28), aber 30 min und 206k Tokens: eine Anfrage lief bis zum 32k-Ausgabelimit (Denkschleife). Mit Denkstufe low dasselbe Ergebnis in 5 min – "
 "deshalb nur die low-Variante wiederholt. Höchste Generierung im Test: 132 tok/s."),
("qwen3.8-flash-next-gsq-rco-coder IQ1_M · LM Studio",
 "26/26 und 28/28, aber 24 min bei 52 tok/s. Dasselbe Grundmodell wie der Sieger, nur stärker quantisiert und ohne Strata-Engine."),
("Qwen3.8-27B 4bit · Splash, Denkstufe low",
 "Runde 1 gut (25/26, 27/28, nur 7-Bag falsch) in 20,6 min, 65 tok/s (Spitzen 210 tok/s, bis 9 Tokens/Schritt), 37 GB RAM. "
 "Runde 2: Syntaxfehler im Spiel, auch in der Folgeaufgabe nicht behoben → raus. In LM Studio dasselbe Modell: nach 25 min kein Spiel."),
("Ternary Bonsai 2.5 27B PQ2_0 · Splash",
 "Kleinstes Modell (7,25 GB). Runde 1 bestanden (23/26, 25/28; Drehen, Hold und ein JS-Fehler falsch), 27,5 min, 96k + 62k Tokens. "
 "Runde 2 zu lange (A allein > 22 min) → raus."),
("qwen3.6-27b@nvfp4 · LM Studio", "24/26 in A (Zeitlimit erreicht), B 22/28 = 79 % → knapp raus."),
("qwen3.6-35b-moe · LM Studio", "Schnell (104 tok/s, 7,5 min), aber Test-Schnittstelle nicht eingehalten: 13/26, 13/28 → raus."),
("qwen3.8-27b-oq3e-mtp, qwen/qwen3.8-27b, qwen3.6-27b-mlx · LM Studio",
 "Nach 25 min kein Spiel → raus. qwen3.8-27b-oq3e-mtp lief zweimal ins Ausgabelimit, qwen/qwen3.8-27b denkt in LM Studio standardmäßig mit Stufe xhigh."),
("Tiel-Coder-35B-A3B oQ4e-MTP · LM Studio",
 "Erster Schritt ~30k Tokens am Stück (am 32k-Ausgabelimit, Datei abgeschnitten), danach Neuanlauf; nach 12 min kein Spiel → raus."),
]
for t, s in S: w(f"- **{t}:** {s}")
w("")


# ---------------- Runde 4
w("## Runde 4 (Finale): harte Erweiterung C\n")
w("Beide Finalisten bauen A und B neu und bekommen dann in derselben Sitzung Aufgabe C (33 Prüfungen): 5er-Vorschau (`game.queue`), "
  "T-Spin nach 3-Ecken-Regel (400/800/1200/1600), Back-to-Back ×1,5 (`game.b2b`), Kombo-Bonus 50 × combo × (Level+1) (`game.combo`), "
  "`game.lastClear`, Lock Delay 500 ms, Müllreihen (`gameTest.addGarbage(n)`), Einblendungen. Limits: A 12, B 12, C 20 min.\n")
w("| Modell | Engine | A | B | C | Gesamt | Dauer A + B + C (min) | Tokens A + B + C | Schritte C | fehlgeschlagene Prüfungen C |")
w("|---|---|---|---|---|---|---|---|---|---|")
for r in jl("stage2/results-r4.jsonl"):
    a, b, c = r["a"], r["b"], r["c"]; sc = [x["test"]["score"] for x in (a, b, c)]
    tot = sum(int(x.split("/")[0]) for x in sc)
    w(f"| {NAMES.get(r['model'], r['model'])} | {'Strata' if 'strata' in r['model'] else 'Splash + DFlash2'} | {sc[0]} | {sc[1]} | {sc[2]} | **{tot}/87** | "
      f"{m(a['wall_s'])} + {m(b['wall_s'])} + {m(c['wall_s'])} | {n(a['tokens'])} + {n(b['tokens'])} + {n(c['tokens'])} | {c['steps']} | {', '.join(fails(c['test'])) or '–'} |")
w("")
w("- **Inkling-2-Mini:** C fast perfekt (32/33) – alle neuen Systeme korrekt (T-Spin, Kombo, Back-to-Back, Vorschau, Garbage). Einziger Dauerfehler: Hold (Taste C) reagiert nicht, dazu in B einmal der 7-Bag.")
w("- **Qwen3.8-Flash-Next auf Strata:** A und B fehlerfrei, in C aber die Punktetabelle eigenmächtig auf 100/300/500/800 umgestellt (5 Prüfungen) und nach dem T-Spin die falschen Reihen gelöscht. Kombo- und Back-to-Back-Logik selbst richtig.")
w("- Testkorrektur: Der Garbage-Test hatte zunächst einen Zeilenbereichsfehler; korrigiert und Qwen3.8-Flash-Next neu bewertet (26 → 27/33).\n")
w("**Gesamt über alle 4 Runden:** Qwen3.8-Flash-Next auf Strata 243/249 Punkte, Inkling-2-Mini 238/249. In der harten Runde 4 gewinnt Inkling (83 vs. 81 von 87), "
  "Qwen3.8-Flash-Next ist in den Runden 1–3 fehlerfrei und etwas schneller (Runde 4: 13,1 vs. 15,1 min).\n")

# ---------------- Runde 5
w("## Runde 5: noch komplexer (Aufgabe D) + Fehlersuche\n")
w("Nach A, B und C kommt in derselben Sitzung Aufgabe D (41 Prüfungen): Zufall mit Seed, Undo (10 Schritte), Speichern/Laden als JSON, "
  "Bot (`bestMove`, `playBest`, `autoplay(n)` – 40 Steine ohne Game Over, mindestens 8 Reihen), 180°-Drehung, Statistik. Limits: 12 / 12 / 20 / 25 min.\n")
w("| Modell | A | B | C | D | Gesamt | Dauer A + B + C + D (min) | Tokens D | Schritte D |")
w("|---|---|---|---|---|---|---|---|---|")
for r in jl("stage2/results-r5.jsonl"):
    sc = [r[p]["test"]["score"] for p in "abcd"]; tot = sum(int(x.split("/")[0]) for x in sc)
    w(f"| {NAMES.get(r['model'], r['model'])} {'auf Strata' if 'strata' in r['model'] else 'auf Splash'} | " + " | ".join(sc) + f" | **{tot}/128** | "
      + " + ".join(m(r[p]['wall_s']) for p in "abcd") + f" | {n(r['d']['tokens'])} | {r['d']['steps']} |")
w("")
w("- **Qwen3.8-Flash-Next auf Strata:** A–C fehlerfrei, D 40/41 (nur eine Basisprüfung). Für D aber 29,3 min – über dem 25-min-Limit, auf Wunsch verlängert.")
w("- **Inkling:** Alle 8 neuen Funktionen aus D korrekt, aber schon in A ein Fehler: Drehen gegen den Uhrzeigersinn (Taste Z) wirft einen TypeError; dadurch auch T-Spin und ab C vier Basisprüfungen kaputt. In B–D nie selbst bemerkt.\n")
w("### Fehlersuche (gleicher Auftrag, 12 min)\n")
w("Auftrag: „Beim Drehen mit Z erscheint `TypeError: Cannot read properties of undefined (reading 'length')` – finde und behebe die Ursache.“ "
  "Bei Inkling war es der eigene Fehler; bei Qwen3.8-Flash-Next wurde derselbe Fehler künstlich eingebaut (Einträge für Drehen gegen den Uhrzeigersinn aus beiden Kick-Tabellen entfernt).\n")
w("| Modell | Gefunden | Dauer | Schritte | Tokens | D danach | Qualität der Korrektur |")
w("|---|---|---|---|---|---|---|")
w("| Qwen3.8-Flash-Next auf Strata | ✅ | **1,9 min** | 8 | 8.827 | **41/41** | 7 von 8 Kick-Einträgen exakt nach SRS, einer (I, 3>2) mit falschem Vorzeichen |")
w("| Inkling-2-Mini · Splash | ✅ | 12,0 min (Limit) | 11 | 87.694 | 36/41 | Einträge ergänzt, Werte aber großteils kopiert statt nach SRS – JS-Fehler weg, Wall Kicks gegen den Uhrzeigersinn falsch |")
w("")
w("**Endergebnis:** Qwen3.8-Flash-Next IQ3_S auf Strata gewinnt – fehlerfrei in den Runden 1–3, Runde 5 mit 127/128 und die Fehlersuche sechsmal schneller und sauberer. "
  "Inkling-2-Mini auf Splash ist die schnelle, sparsame Alternative (21 GB statt ~78 GB), arbeitet aber ungenauer und findet eigene Fehler nicht.\n")

# ---------------- Technik
w("## Engines und Speicher\n")
w("| Engine | Modell | Generierung | RAM gemessen |")
w("|---|---|---|---|")
w("| Strata (Port 47832) | Qwen3.8-Flash-Next IQ3_S | ~90 tok/s | nicht gemessen (78 GB Dateien, Experten von SSD) |")
w("| Splash 1.7.5 + DFlash2 (Port 8013) | Inkling-2-Mini 4bit | 79–132 tok/s | 21,3 GB |")
w("| Splash 1.7.5 + DFlash2 | Qwen3.8-27B 4bit | 65–77 tok/s | 37 GB |")
w("| Splash 1.7.5 + DFlash2 | Ternary Bonsai 2.5 PQ2_0 | ~88 tok/s | nicht gemessen (geschätzt 13–15 GB) |")
w("| LM Studio (omlx) | Qwen3.8-27B 4bit | ~30 tok/s | – |")
w("")
w("- Splash legt zusätzlich bis zu 32 GB SSD-Cache an (`--max-cache-disk 0` schaltet ihn ab).")
w("- Splash unterstützt nur bestimmte Familien (Qwen3.8-27B, Qwen3.6-35B-A3B, Qwen3.5-122B-A10B, Qwen3.8-Flash-Next, Flint, Inkling-2-Mini) – kein Gemma.")
w("- Daten: `~/lmstudio-bench/results.jsonl` (Stufe 1), `~/lmstudio-bench/stage2/results.jsonl` und `results-ext.jsonl` (Stufe 2).")
open(os.path.join(H, "ERGEBNISSE.md"), "w").write("\n".join(L) + "\n")
print("ok")
