# Testreihe mit Parametervariationen: Methode und Plan

Ziel: die beste Einstellung für Qwen4-35B-A3B als lokalen Programmier-Agenten finden, und zwar so, dass das Ergebnis belastbar und für andere nachprüfbar ist.

## Was fest bleibt

| | |
|---|---|
| Aufgabe | Runde 5: A, B, C, D in einer Sitzung, 128 Punkte (`04-tests-und-prompts.md`) |
| Agent | opencode 1.19.6, nur Datei-Werkzeuge |
| Rechner | Mac Studio M5 Max, 128 GB |
| Engine | Splash 1.7.6 mit DFlash2-Draft `RadixArk/Qwen4-35B-A3B-Dflash2` |
| Limits | A 30 min, B 20 min, C und D ohne Limit; Kontext 128k, Ausgabe 64k |
| Bewertung | automatische Prüfungen, keine Handbewertung |

## Was variiert wird (Faktoren)

| Faktor | Stufen | Stellgröße |
|---|---|---|
| Modell / Quantisierung | 4bit, oQ4e, oQ6e, 6bit (MLX); abliterated Mix-33G (GGUF) | `--model`, `--model-dir` |
| Denkstufe | low, high | `--default-reasoning-effort` |
| Wiederholungsstrafe | 0 / 0,25 / 0,5 / 1,0 / 1,5 | `--sampling-default presence_penalty=` |
| Denk-Budget | ohne / 16k / 32k | `--thinking-token-budget` |
| Genauigkeit Kontextspeicher | int8 / bf16 | `--kv-format`, `--cached-states` |
| (später) Engine | Splash, llama.cpp, oMLX | – |

Alle Kombinationen wären 5 × 2 × 5 × 3 × 2 = 300 Läufe zu je 5 bis 50 Minuten. Deshalb in drei Phasen.

## Was gemessen wird

| Messgröße | Warum |
|---|---|
| Punkte (0–128), einzeln für A, B, C, D | Qualität |
| durchgelaufen ja/nein | Stabilität: Denkschleife, kein Spiel, Abbruch |
| Dauer und Tokens | Aufwand |
| Ø tok/s | Tempo der Engine |
| leere oder abgebrochene Tool-Aufrufe, stille Abbrüche (Schritt endet ohne Antwort) | versteckte Fehlerbilder |
| nicht bestandene Prüfungen | wo das Modell scheitert |

## Phase 1: Vorauswahl, je ein Lauf (läuft, T1–T14)

Ein Faktor wird verändert, die anderen bleiben auf einem Ausgangswert (low, KV bf16, presence 1,0, Budget 16k). Zweck: unbrauchbare Bereiche schnell ausschließen.

Bisherige Befunde:

- presence 0 → Denkschleife bei jeder MLX-Variante (4 von 4 Läufen). Ausgeschlossen.
- presence 1,5 → wortkarg, leere `write`-Aufrufe. Ausgeschlossen.
- oQ4e statt 4bit → gleiche Punkte, 3,5-mal schneller. oQ4e wird Hauptmodell.
- presence 0,5 → bisher bester Lauf (123/128 in 4,2 min).
- high → beste Logik in C, aber stille Abbrüche.
- Denk-Budget 32k statt 16k (bei presence 1,0, KV bf16) → 128/128 in 13,7 min, erster fehlerfreier Lauf.
- oQ6e mit derselben Einstellung (Phase 2, erster Lauf) → ebenfalls 128/128 in 14,7 min.
- 6bit mit derselben Einstellung → 128/128 in 7,4 min.
- erste Wiederholung oQ4e mit derselben Einstellung → 122/128 in 38 min. Streuung zwischen Läufen derselben Einstellung: 6 Punkte und Faktor 3 bei der Dauer.
- KV int8 statt bf16 (bei presence 1,0) → 126/128 in 6,5 min, bisher bester Lauf. Der genaue Kontextspeicher scheint bei oQ4e nicht nötig; beide Varianten gehen in Phase 2.

Ein einzelner Lauf beweist wenig: Dasselbe Modell mit denselben Einstellungen hat einmal 117 Punkte geliefert und einmal eine Denkschleife.

## Phase 2: Wiederholungen der besten Einstellungen

- Die 3 bis 4 besten Einstellungen aus Phase 1, **je 3 Läufe** (bei knappem Abstand 5).
- Reihenfolge verschachtelt: erst alle Einstellungen einmal, dann die zweite Runde usw. So bevorzugen Tageszeit und Gerätetemperatur keine Einstellung.
- Auswertung je Einstellung: Anteil durchgelaufener Läufe, Median der Punkte mit kleinstem und größtem Wert, Median der Dauer.
- **Entscheidungsregel:** Zuerst zählt Stabilität (alle Läufe durchgelaufen), dann der Median der Punkte, bei Gleichstand die Dauer.

Plan: `scripts/stufe2/tune_plan_phase2.json`, Ausführung: `python3 tune_matrix.py tune_plan_phase2.json`. Bereits vorhandene Wiederholungen werden übersprungen, die Reihe lässt sich also jederzeit fortsetzen. Die Zusammenfassung je Einstellung entsteht automatisch in `06-runde5-alle-laeufe.md`.

## Gezielter 2×2-Vergleich: Quantisierung × Denk-Budget (abgeschlossen 05.12.)

Anlass: `mlx-community/Qwen4-35B-A3B-6bit` erreichte 128/128 in 7,4 min mit 71k Tokens, oQ4e und oQ6e mit denselben Einstellungen brauchten 123k bis 129k Tokens. Frage: Findet 6bit wirklich kürzere Lösungswege, oder war das ein glücklicher Lauf?

| | Budget 16k | Budget 32k |
|---|---|---|
| Qwen4 6bit | 3 Läufe | 3 Läufe |
| Qwen4 oQ4e | 3 Läufe | 3 Läufe |

Fest: Splash 1.7.6, Denkstufe low, KV bf16, presence 1,0, Kontext 128k, gleiche Aufgaben und Prompts. Plan: `scripts/stufe2/tune_plan_2x2.json`.

Was die Aufschlüsselung der bisherigen Läufe schon zeigt (Tabelle „Auswertung je Aufgabe“ in `06-runde5-alle-laeufe.md`):

- **Die geschriebenen Tokens sind bei allen Läufen fast gleich** (27k bis 35k für alle vier Aufgaben). Der Unterschied liegt fast nur im **Nachdenken**: 6bit 43k, oQ6e 90k, oQ4e 98k bzw. 114k.
- **Kurzes Nachdenken ist nicht 6bit-spezifisch.** oQ4e kam in T13 mit 37k Denk-Tokens auf 126 Punkte, in T12 mit 24k auf 123.
- **Mehr Bits erklären es nicht allein:** oQ6e hat mehr Bits als 6bit und dachte doppelt so lange.
- **Das Budget 32k wurde nie erreicht** (längster Denkblock 27,6k). Im 6bit-Lauf war der längste Block 11,7k – dieser Lauf wäre mit Budget 16k identisch verlaufen. Das Budget wirkt nur, wenn das Modell in einen langen Denkblock gerät; mit 16k wurde dann zweimal abgeschnitten (T8, 119 Punkte).
- **Was die Dauer bestimmt**, ist vor allem, ob das Modell gleich in Aufgabe A einen langen Denkblock von 20k bis 28k Tokens einlegt (2 bis 3 Minuten) oder nach 1k bis 5k losschreibt.

Auswertung des 2×2 auf Aufgabenebene:

1. Beide Varianten lösen die Aufgabe → wer braucht weniger Denk-Tokens, Schritte und Zeit?
2. Nur eine löst sie → welche Aufgabe profitiert von Quantisierung oder Budget?
3. Ein Lauf eskaliert → erreichtes Budget (abgeschnittenes Denken), viele kleine Schritte, leere Tool-Aufrufe, stille Abbrüche.

Offene Punkte zur Methode:

- **Seeds:** Ein fester Seed lässt 16k und 32k beim selben Modell bis zum ersten abgeschnittenen Denkblock identisch verlaufen (sauberer Paarvergleich). Über Quantisierungen hinweg hilft er nicht, weil die Verläufe sofort auseinanderlaufen. Umsetzung:
  - Der Seed wird über die opencode-Modelloptionen an jede Anfrage gehängt (`BENCH_SEED`), Splash läuft mit `--verify-rows all` (reproduzierbares Dekodieren).
  - opencode nennt Arbeitsordner und Modellnamen im Systemprompt. Seed-Läufe nutzen deshalb immer denselben Arbeitsordner (`BENCH_FIXED_WORK`) und denselben Modellnamen; das Ergebnis wird danach in den Laufordner kopiert.
  - **Seed-Test vorab:** zweimal Aufgabe A mit Seed 42 und gleichen Einstellungen (`seed_verdict.py`). Sind Datei und Token-Zahlen identisch, läuft das 2×2 mit der Seed-Liste 1, 2, 3 für alle Zellen (`tune_plan_2x2_seed.json`), sonst ohne Seed (`tune_plan_2x2.json`).
  - **Ergebnis Seed-Test (05.12., 15 Uhr): nicht reproduzierbar.** Zweimal Aufgabe A mit Seed 42, `--verify-rows all`, festem Arbeitsordner und Modellnamen: erster Schritt einmal 13k, einmal 26,7k Tokens, unterschiedliche Dateien. Direkte Anfragen an Splash (ohne opencode, ohne `--verify-rows all`, parallel zu einem laufenden Test): gleicher Seed → unterschiedliche Antworten. Splash ignoriert den Seed in dieser Konfiguration offenbar. Offen: ein sauberer Test mit `--verify-rows all` auf einem sonst unbelasteten Server.
  - **Folge:** Seeds werden nicht weiter verfolgt. Das 2×2 und alle weiteren Läufe laufen ohne Seed, mit Wiederholungen (`tune_plan_2x2.json`). Die Streuung zwischen Läufen wird so gemessen statt ausgeschaltet. Der Seed-Code in den Skripten bleibt, ist aber nicht aktiv.
  - Einschränkung: `--verify-rows all` kann das Tempo ändern; tok/s der Seed-Läufe sind mit früheren Läufen nicht direkt vergleichbar. Das Datum steht ebenfalls im Systemprompt, Läufe über Mitternacht sind nicht paarweise vergleichbar.
- **Stufenstrategie „erst 16k, bei Misserfolg 32k“:** lässt sich aus den Einzelergebnissen je Aufgabe abschätzen. Im echten Einsatz setzt sie eine automatische Erfolgskontrolle voraus, die der Agent hier nicht hat.

### Ergebnis des 2×2

Je Zelle 3 bis 4 Läufe (bei oQ4e zählen die Vorläufe T8 bzw. T14 mit derselben Einstellung, nur Kontext-Cache-Bezeichnung anders, mit).

| | Budget 16k | Budget 32k |
|---|---|---|
| **6bit** | 128 · 120 · 111 → Median **120**, 1 von 3 ≥ 126, Median **19,3 min** | 128 · 39 · 128 → Median **128**, 2 von 3 ≥ 126, Median **7,5 min** |
| **oQ4e** | 119 · 0 · 128 · 122 → Median **120**, 1 von 4 ≥ 126, Median **13,1 min** | 128 · 122 · 123 · 124 → Median **124**, 1 von 4 ≥ 126, Median **13,9 min** |

Auf Aufgabenebene:

| | 6bit 16k | 6bit 32k | oQ4e 16k | oQ4e 32k |
|---|---|---|---|---|
| abgeschnittene Denkblöcke je Lauf | 1, 3, 4 | 0, 0, 0 | 2, 2, 0, 1 | 0, 0, 0, 0 |
| Läufe mit Unteragent (`task`) | 3 von 3 | 0 von 3 | 2 von 4 | 2 von 4 |
| Abstürze beim Start (Spiel läuft nicht) | 0 | 1 (A bis C, `TypeError`) | 1 (A bis D, Browser blockiert) | 0 |
| Dauer A / B / C / D (Median, min) | 3,1 / 1,2 / 6,6 / 6,5 | 1,8 / 0,8 / 1,8 / 3,6 | 3,2 / 0,9 / 3,2 / 3,5 | 3,7 / 1,6 / 3,6 / 5,2 |

**Fazit:**

1. **Budget 16k schadet bei beiden Modellen.** Das Denken wird in fast jedem Lauf abgeschnitten (bei 6bit in jedem), danach folgen mehr Schritte, Unteragenten und Fehler. Mit 32k wurde das Budget in keinem einzigen Lauf erreicht – es wirkt dort nur als Notbremse.
2. **6bit mit 32k ist die beste Kombination:** zweimal 128 Punkte in 7,4 Minuten mit 46k bis 71k Tokens, keine Unteragenten, Aufgaben C und D doppelt so schnell wie bei oQ4e. Die Vermutung „6bit findet kürzere Lösungswege“ bestätigt sich hier – aber nur mit genug Denkraum.
3. **oQ4e mit 32k ist die gleichmäßigste:** alle vier Läufe zwischen 122 und 128, aber fast doppelt so langsam und meist knapp unter 126 (fehlen typischerweise Kombo, Undo, Speichern/Laden).
4. **Das verbleibende Risiko sind Abstürze, die das Modell nicht sieht:** je ein Lauf von 6bit 32k und oQ4e 16k lieferte ein Spiel, das schon beim Start abstürzt oder den Browser blockiert. Der Fehler wurde in den folgenden Aufgaben nicht bemerkt. Dagegen helfen weder Budget noch Quantisierung (→ Phase 4, Selbsttest).
5. **Stufenstrategie „erst 16k, bei Misserfolg 32k“ lohnt sich nicht:** 16k ist nicht schneller (bei 6bit sogar deutlich langsamer), und ohne Ausführung kann der Agent den Misserfolg nicht selbst erkennen.
6. **Drei bis vier Läufe je Zelle reichen für eine Richtung, nicht für feste Zahlen.** Ein einziger Absturz verschiebt einen Median um bis zu 90 Punkte.

**Empfohlene Einstellung danach:** `mlx-community/Qwen4-35B-A3B-6bit`, Splash 1.7.6, Denkstufe low, `--kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768`. Wer Gleichmäßigkeit über Tempo stellt: dieselbe Einstellung mit `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`.

## Feinschliff (nach dem 2×2)

Ziel: weniger Ausreißer. Grundeinstellung 6bit, low, KV bf16, presence 1,0, Budget 32k; je ein Regler verändert, je 3 Läufe, verschachtelt mit den neuen Modellen:

| Variante | Änderung | wirkt gegen |
|---|---|---|
| ohne Unteragenten | opencode-Berechtigung `task: deny` | Unteragenten, die 5–9 min ohne Ergebnis testen wollen |
| Temperatur 0,6 | `--sampling-default temperature=0.6` (Standard laut Modellkarte 1,0) | Streuung, lange Denkblöcke |
| Budget 24k | `--thinking-token-budget 24576` | abgeschnittenes Denken bei 16k ohne die langen Läufe bei 32k |

Plan: `scripts/stufe2/tune_plan_feinschliff.json` (in `tune_plan_phase2.json` eingereiht).

**Bewertungsmaß ab hier:** Anteil der Läufe mit mindestens 126 Punkten und mittlere Dauer je Einstellung, nicht der beste Einzellauf.

## Phase 2b (ab 05.12. abends): nur noch aussichtsreiche Einstellungen wiederholen

Nach der ersten Runde von Phase 2 werden nicht mehr alle Einstellungen dreimal wiederholt, sondern nur die aussichtsreichen (Plan `scripts/stufe2/tune_plan_phase3.json`):

| Einstellung | Grund |
|---|---|
| `dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF` (`Qwen4-35B-A3B-Q8_0.gguf`), T14-Einstellung | neues Modell |
| Chungulus 6bit uncensored (MLX), T14-Einstellung | neues Modell, sobald der Download fertig ist |
| 6bit, Budget 32k, Temperatur 0,6 | 124 in 7,3 min, alle Denkblöcke kurz |
| oQ4e, KV int8, presence 0,5, Budget 16k | 127 in 10,7 min bei nur 26 GB RAM |
| 6bit, Budget 24k | 124, aber 16,5 min |
| 6bit, Budget 32k, ohne Unteragenten | 81 (Ausreißer), Wirkung noch offen |
| oQ4e, KV bf16, presence 0,25, Budget 16k | 128 in 8,7 min – schwache Wiederholungsstrafe reicht offenbar |

Klar schwächere Einstellungen (MXFP4, Budget 16k mit presence 1,0, nicht ladbare Modelle) werden nicht wiederholt.

## Phase 3: Übertragen

- Beste Einstellung auf die anderen Quantisierungen (oQ6e, 6bit, abliterated GGUF), je 3 Läufe.
- Neu dazugekommene Modelle mit derselben Einstellung: `dealign/Qwen4-35B-A3B-UNCENSORED-MLX-6bit`, `orcarouter/Qwen4-35B-A3B-abliterated-MLX-43GB`, `Chungulus/Qwen4-35B-A3B-Uncensored-MLX-MXFP4`, und `Chungulus/Qwen4-35B-A3B-MLX-MXFP4` noch einmal (ohne Wiederholungsstrafe war es in eine Denkschleife geraten).
- Beste Einstellung auf llama.cpp und eine neuere oMLX-Version, soweit die Engine die Stellgrößen anbietet.
- Gegenprobe mit einem zweiten Agenten (Claude Code über `/v1/messages`) und, wenn möglich, einer zweiten Aufgabe.

### Ergebnis Phase 2b (je 3 Läufe)

| Einstellung | Läufe | Median | Spanne | Dauer (Median) |
|---|---|---|---|---|
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`, KV bf16, presence 0,25, Budget 16k | 128 · 120 · 128 | **128** | 8 | 8,7 min |
| `mlx-community/Qwen4-35B-A3B-6bit`, presence 1,0, Budget 24k | 124 · 126 · 127 | **126** | 3 | 8,8 min |
| `mlx-community/Qwen4-35B-A3B-6bit`, presence 1,0, Budget 32k, Temperatur 0,6 | 124 · 124 · 128 | 124 | 4 | 8,0 min |
| `dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF` (Q8_0), presence 1,0, Budget 32k | 116 · 126 · 122 | 122 | 10 | 6,6 min |
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`, KV int8, presence 0,5, Budget 16k | 127 · 19 · 116 | 116 | 108 | 7,8 min |
| `mlx-community/Qwen4-35B-A3B-6bit`, Budget 32k, ohne Unteragenten | 81 · 106 · 120 | 106 | 39 | 10,4 min |

Zum Vergleich ohne Feinschliff: 6bit, Budget 32k, Temperatur 1,0: 128 · 39 · 128.

Folgerungen:

- **Gleichmäßig wird 6bit durch Budget 24k oder Temperatur 0,6**, beide mit Spannen von nur 3–4 Punkten. Die Kombination beider ist noch nicht getestet.
- **oQ4e braucht weniger Wiederholungsstrafe als gedacht:** presence 0,25 schlägt 1,0.
- **Unteragenten zu sperren schadet eher.**
- **Unbemerkte Abstürze bleiben das Hauptrisiko** (19 Punkte bei oQ4e int8) → Phase 4.

## Phase 4: mit Selbsttest über ein Browser-Werkzeug (eingeplant nach Phase 2b)

Anlass: Der häufigste Ausfall des Tages ist ein Spiel, das schon beim Start abstürzt oder den Browser blockiert, und das Modell merkt es in den folgenden Aufgaben nicht (0, 19, 39 und 43 Punkte). Mehrere Modelle versuchten außerdem, über Unteragenten zu testen.

**Umsetzung ohne Shell:** Der Agent bekommt keine Shell und kein Netz, sondern genau ein zusätzliches Werkzeug über einen kleinen MCP-Server (`scripts/stufe2/browser_mcp.mjs`):

- `open_in_browser`: öffnet eine Datei aus dem Arbeitsordner in Headless-Chromium (800×900), drückt auf Wunsch Tasten und wertet auf Wunsch einen JavaScript-Ausdruck in der Seite aus.
- Rückgabe: ungefangene JavaScript-Fehler, Konsolen-Fehler und -Warnungen, Seitentitel, sichtbarer Text, wie viel jedes `<canvas>` bemalt ist, Ergebnis des Ausdrucks.
- Grenzen: nur Dateien im Arbeitsordner, alle Netzwerkzugriffe der Seite blockiert, 20 s je Aufruf (danach wird der Browser beendet und „TIMEOUT … endless loop“ gemeldet).
- Jeder Aufruf wird im Laufordner in `browser-tool.jsonl` protokolliert.

Der vom Modell geschriebene Code läuft damit nur im Browser-Sandkasten – so wie ohnehin bei den Prüfungen. Die Prüfskripte selbst bekommt der Agent nicht.

Prompts und Aufgaben bleiben unverändert. Plan `scripts/stufe2/tune_plan_phase4.json`, je 3 Läufe:

| Einstellung | Vergleich ohne Werkzeug |
|---|---|
| `mlx-community/Qwen4-35B-A3B-6bit`, low, KV bf16, presence 1,0, Budget 32k | 128 · 39 · 128 |
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`, gleiche Einstellung | 128 · 122 · 123 · 124 |
| `dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF` (Q8_0), gleiche Einstellung | 116 · 126 · … |

Fragen: Gibt es weniger Abstürze? Wie oft und wofür ruft das Modell das Werkzeug auf? Wie viel Zeit kostet es?

## Ergebnis Phase 4

| Modell | ohne Werkzeug (gleiche Einstellung) | **mit Browser-Werkzeug** | Dauer mit Werkzeug | Werkzeugaufrufe |
|---|---|---|---|---|
| 6bit [mlx-community] | 128 · 39 · 128 | **127 · 128 · 124** | 42 · ≈ 40 (+61 min opencode-Hänger) · 46 min | 76 · 52 · 87 |
| oQ4e [mlx-community] | 128 · 122 · 123 · 124 | **127 · 127 · 122** | 39 · 21 · 37 min | 48 · 35 · 65 |
| Q8_0 [dealignai] | 116 · 126 · 122 | **124 · 126** | 33 · 25 min | 83 · 50 |

- **Kein einziger Absturz in 8 Läufen.** Ohne Werkzeug gab es bei denselben Modellen Ausreißer auf 39, 19 und 0 Punkte, weil das Spiel beim Start abstürzte oder hängte. Das Werkzeug beseitigt genau dieses Hauptproblem; die Modelle fanden und behoben eigene Fehler (z. B. einen TypeError in B).
- **Der Preis ist die Zeit:** drei- bis sechsmal so lang, rund viermal so viele Tokens, RAM-Spitzen bis 64 GB (längere Kontexte).
- **Woher die Zeit kommt:** Die Werkzeugantworten sind klein (Ø 500–800 Zeichen, zusammen ≈ 7 % der Denk-Tokens), der Browser selbst braucht 2–3 min je Lauf. Die Modelle machen aber 50–170 statt 15–20 Schritte, weil sie Test um Test schreiben und nicht wissen, wann es genug ist.

## Phase 5: schneller testen lassen (eingeplant nach Phase 4)

Beobachtung aus Phase 4: Mit Browser-Werkzeug dauern die Läufe drei- bis fünfmal so lange. Die Antworten des Werkzeugs sind dabei klein (Ø 500–800 Zeichen, zusammen nur ≈ 7 % der Denk-Tokens), und pro Schritt denkt das Modell nur ≈ 1.400 Tokens. Die Zeit kommt von der **Zahl der Schritte**: 6bit machte 173 statt 17, weil es Test um Test schreibt und nicht weiß, wann es genug ist. Ein kleineres Denk-Budget pro Anfrage hilft dagegen nicht (es greift bei 1.400 Tokens nie und würde nur die Planung im ersten Schritt abschneiden), und Splash kennt keine Grenze über mehrere Anfragen hinweg.

Drei Varianten, je 2 Läufe, abwechselnd (Plan `scripts/stufe2/tune_plan_phase5.json`); die letzte Wiederholung von dealignai mit Werkzeug entfällt dafür:

| Einstellung | Frage | Vergleich |
|---|---|---|
| `mlx-community/Inkling-2-Mini-4bit` mit Browser-Werkzeug (low, KV bf16, eigener Draft) | Hilft das Werkzeug auch dem anderen Modell? | Inkling ohne Werkzeug: 110 · 123 |
| 6bit mit Werkzeug, **Denken aus** (`--reasoning-effort none`, von Splash erzwungen) | Braucht ein Modell, das testen kann, noch das Nachdenken? | 6bit low mit Werkzeug: 127 · 128 · 124 (42–46 min) |
| 6bit mit Werkzeug, Denken low, **höchstens 12 Aufrufe je Aufgabe** | Bleibt der Nutzen bei weniger Testerei? | dito |

Die Obergrenze sitzt im Werkzeug (`BROWSER_TOOL_LIMIT`): Ab dem 8. Aufruf hängt es an die Antwort den Hinweis „Browser check 8 of 12 … only test what is still unverified, then finish“, nach dem 12. führt es nichts mehr aus und meldet nur „LIMIT: … finish the task with the information you have“.

## Ergebnis Phase 5 (Antest, nur Aufgaben A+B, je 1 Lauf)

Vergleich: 6bit low mit Browser-Werkzeug erreichte in A+B 54/54 (11,4 min) und 51/54 (11,5 min); ohne Werkzeug typisch 54/54 in 3–4 min.

| Variante | A+B | Dauer A+B | Werkzeugaufrufe | Beobachtung |
|---|---|---|---|---|
| Denken aus | 43/54 | 5,4 min | 66 | doppeltes Tempo (≈ 220 Tok/s), aber planlos: in B 43-mal nur „Seite öffnen, 2 s warten“ ohne Test; Punkte, Level, Highscore, Wandkontakt fehlen |
| Denken aus, Qwen-Sampling für Nicht-Denkmodus (0,7 / 0,8 / 1,5) | abgebrochen | – | 53 | gleiches Bild: A nach 3 Schritten fertig, in B 52-mal exakt derselbe Aufruf, danach opencode-Hänger. Denken aus ist untauglich und wird nicht weiter getestet |
| Denken low, höchstens 12 Aufrufe | 47/54 | 4,6 min | 8 | Grenze nie erreicht (A 6, B 2 Aufrufe) – faktisch eine weitere Wiederholung von „low mit Werkzeug“; Punkte- und Levellogik fehlen |
| **Denken low, Budget 4096** | **52/54** | **5,3 min** | 24 | bester Antest – **aber das Budget griff nie** (kein Schritt über 3,6k Denk-Tokens; es gilt je Anfrage, nicht für die ganze Aufgabe). Auch in den 32k-Läufen lagen in A+B nur 1–2 Schritte über 4k. Der Zeitgewinn ist daher eher Zufall; wird über alle Aufgaben nachgeprüft (2 Läufe) |

Folgerung: Denken ganz abzuschalten macht das Modell planlos; eine Obergrenze für Aufrufe greift bei A+B nicht. Ein kurzes Denk-Budget wirkt nur auf einzelne lange Grübelschritte (in A+B 1–2 je Lauf), nicht auf die Gesamtmenge; ob es in C und D (mehr lange Schritte) Zeit spart, prüfen die vollen Läufe. Einzelläufe A+B schwanken stark (4,6–11,5 min bei gleicher Einstellung).

### Denk-Budget 4096 mit Werkzeug, voller Lauf

| 6bit, Denken low, mit Werkzeug | A | B | C | D | Summe | Dauer | Schritte C / D | abgeschnitten |
|---|---|---|---|---|---|---|---|---|
| Budget 32k (Phase 4, Lauf 1) | 26 | 28 | 33 | 40 | 127 | 42,1 min | 62 / 45 | – |
| **Budget 4096** | 25 | 28 | 33 | 41 | **127** | **52,5 min** | 88 / 80 | 23-mal |

Die Qualität hielt (das Testen fing die Folgen der abgeschnittenen Gedanken ab), aber es gab **keinen Zeitgewinn**, sondern einen Verlust: Nach jedem Schnitt arbeitete das Modell in mehr, kleineren Schritten weiter. Ein hartes Denk-Budget ist damit kein Mittel gegen das Vieltesten. Die Wiederholung wurde gestrichen.

### Sichtbares Werkzeug-Budget mit Countdown (eingeplant)

Statt das Denken abzuschneiden, bekommt das Modell – nach dem Prinzip der Task-Budgets bei Claude-Modellen – ein **Budget, das es von Anfang an kennt**: Die Werkzeugbeschreibung nennt 10 Browser-Checks je Aufgabe und bittet, sie zu planen, das Wichtigste zu prüfen und mehrere Prüfungen in einem Ausdruck zu bündeln; jede Antwort zeigt „Browser check N of 10 used, M left“; nach dem 10. Check kommt nur noch „Budget aufgebraucht“. Das Denken bleibt unangetastet (low, 32k). Ein voller Lauf (`tune_plan_phase5e.json`).

**Ergebnis Lauf 1:**

| 6bit, Denken low, 32k, mit Werkzeug | A | B | C | D | Summe | Dauer | Schritte A/B/C/D | Checks A/B/C/D | Tokens | RAM-Spitze |
|---|---|---|---|---|---|---|---|---|---|---|
| ohne Budget (Phase 4, Lauf 1) | 26 | 28 | 33 | 40 | 127 | 42,1 min | 25/43/62/45 | 17/17/27/15 | 289k | 58 GB |
| **sichtbares Budget 10, Countdown** | 26 | 28 | 32 | 41 | **127** | **22,5 min** | 8/10/12/16 | 5/3/5/3 | 163k | 41 GB |
| sichtbares Budget 10, Countdown, Lauf 2 | 25 | 27 | 31 | 40 | **123** | **21,0 min** | 14/8/14/12 | 6/2/2/… | 140k | 41 GB |
| sichtbares Budget 10, Countdown, Lauf 3 | 0 | – | – | – | **0** | 4,1 min | 1/–/–/– | 0 | 41k | – |
| sichtbares Budget 10, Countdown, Lauf 4 | 25 | 28 | 33 | 33 | **119** | 11,7 min | 13/7/9/1 | 10/3/4/0 | 84k | 36 GB |

Lauf 3 ist ein Totalausfall, der mit dem Werkzeug nichts zu tun hat: Im allerersten Schritt dachte das Modell 30.218 Tokens (das 32k-Budget wurde nicht erreicht) und beendete die Antwort dann ohne Text und ohne Werkzeugaufruf. Ohne `index.html` bricht der Bench ab. Diese Form (langes Denken, dann leere Antwort) ist neu; frühere Ausfälle ohne Datei waren endloses Denken bis zur Ausgabegrenze.

Lauf 4: A–C voll, D endete im ersten Schritt nach 16.355 Denk-Tokens ebenfalls mit einer leeren Antwort (ohne Text und Werkzeugaufruf), die Spielstände aus C blieben. In 75 durchsuchten Läufen kam die leere Antwort nach langem Denken sonst nur bei Denkstufe high vor (oQ4e, 2-mal), bei den Countdown-Läufen aber in 2 von 4. **Verdacht:** Die Werkzeugbeschreibung („… and finish once the important things are verified“) verleitet das Modell, schon vor der Arbeit abzuschließen. **Fazit:** Das sichtbare Budget halbiert die Zeit bei gleicher Qualität, ist in dieser Form aber noch nicht verlässlich (127 · 123 · 0 · 119).

### Sichtbares Budget, Variante 2: ohne Aufforderung zum Abschließen (abgebrochen)

Gleiche Einstellung, aber die Werkzeugbeschreibung sagt nur noch: „You have a budget of 10 browser checks for this task. Spend them on what matters most (does the page load without errors, do the controls and the new features work) and combine several checks into one expression.“ Das „… and finish once the important things are verified“ und das „finish now“ beim letzten Check sind entfernt; nach dem Budget heißt es „continue without browser checks“. 3 Läufe (`tune_plan_phase5f.json`).

**Ergebnis:** Nach Lauf 1 abgebrochen. Keine leere Antwort, aber sehr langsam: A 8 min (Budget voll genutzt), B 9, C 8, D nach 28 min noch nicht fertig, insgesamt schon 59 min. Ohne die Aufforderung zum Abschließen schöpft das Modell das Budget aus und arbeitet lange weiter. Die Formulierung steuert also stark zwischen „schnell, aber gelegentlich leere Antwort“ (Variante 1) und „gründlich, aber langsam“ (Variante 2); eine sichere Mitte wurde nicht gefunden. Die Testreihe endet hier.

Das Budget wurde nie ausgeschöpft, kein Aufruf abgewiesen. Schon die Ansage ändert das Verhalten: Das Modell plant seine Prüfungen, bündelt sie in wenigen Ausdrücken und hört von selbst auf. Kein Absturz. Drei Wiederholungen folgen (alle anderen Phase-5-Varianten, auch opencode `steps`, wurden dafür gestrichen).

### Inkling-2-Mini mit Browser-Werkzeug (voller Lauf)

| `mlx-community/Inkling-2-Mini-4bit` (low, KV bf16) | A | B | C | D | Summe | Dauer |
|---|---|---|---|---|---|---|
| ohne Werkzeug | 26 | 28 | 32 | 37 | 123 | 24,0 min |
| **mit Werkzeug** | 25 | 27 | 32 | 37 | **121** | 34,4 min |

Kein Absturz, aber auch kein Gewinn. Inkling nutzt das Werkzeug wenig (35 Aufrufe, in D keiner) und grübelt stattdessen: In C 22 Minuten mit 132k Denk-Tokens bei nur 13 Aufrufen. RAM-Spitze 68 GB.

### Nachtrag aus der Recherche (Phase 5d, eingeplant)

- **Der Test „Denken aus“ war nicht fair:** Qwen empfiehlt ohne Denken andere Sampling-Werte (Temperatur 0,7, top_p 0,8, presence 1,5) als mit Denken (1,0 / 0,95 / 0). Unser Lauf nutzte die Werte des Denkmodus aus `generation_config.json` (1,0 / 0,95) mit presence 1,0. Das planlose Wiederholen kann daran liegen. Wiederholung mit den empfohlenen Werten, nur A+B.
- **opencode hat eine eingebaute Schrittgrenze:** `"agent": {"build": {"steps": N}}`. Ist sie erreicht, bekommt das Modell die Anweisung, nur noch zusammenzufassen. Anders als die Werkzeug-Obergrenze zählt sie alle Schritte (auch Edits). Test: 6bit low mit Werkzeug, `steps: 25` je Auftrag, alle Aufgaben. Risiko: Wird die Grenze mitten in der Arbeit erreicht, bleibt das Spiel unfertig.

## Was diese Testreihe abdeckt und was nicht

| Abgedeckt | Noch offen |
|---|---|
| feste Aufgabe, feste Umgebung, automatische Bewertung | nur eine Aufgabenfamilie (ein Spiel, eine HTML-Datei, deutsch) |
| alle Einstellungen und Rohdaten je Lauf gespeichert | Phase 1 mit je einem Lauf, Wiederholungen erst ab Phase 2 |
| planbare, fortsetzbare Matrix mit Wiederholungen | keine volle Kombination aller Faktoren, Wechselwirkungen nur punktuell |
| Fehlerbilder (Schleife, leere Aufrufe, stille Abbrüche) erfasst | Sampling-Werte Temperatur, top_p, top_k bisher unverändert (Standard der Engine) |
| ein Rechner | andere Hardware (weniger RAM, andere Chips) |

## Mitmachen

Wer unterstützen möchte, kann mit wenig Aufwand beitragen:

1. **Wiederholungen** einer bestehenden Einstellung auf eigener Hardware (`09-nachvollziehen.md`). Jede zusätzliche Wiederholung macht die Zahlen belastbarer.
2. **Weitere Faktoren:** Temperatur, top_p, top_k, andere Engines, andere Quantisierungen. Dafür eine Zeile im Plan ergänzen.
3. **Weitere Aufgaben** mit derselben Bauart: fester Auftrag, vorgeschriebene Test-Schnittstelle, automatische Prüfung.
4. **Ergebnisse zurückgeben:** die Zeile aus `results-r5.jsonl` und den Laufordner. Mit Angabe von Rechner, Engine-Version und Startbefehl.
