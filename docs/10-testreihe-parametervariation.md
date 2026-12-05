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

## Phase 3: Übertragen

- Beste Einstellung auf die anderen Quantisierungen (oQ6e, 6bit, abliterated GGUF), je 3 Läufe.
- Beste Einstellung auf llama.cpp und eine neuere oMLX-Version, soweit die Engine die Stellgrößen anbietet.
- Gegenprobe mit einem zweiten Agenten (Claude Code über `/v1/messages`) und, wenn möglich, einer zweiten Aufgabe.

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
