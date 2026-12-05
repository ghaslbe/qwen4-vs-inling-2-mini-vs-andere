# LLM-Benchmark auf m5max.local (Apple M5 Max, 128 GB)

Stand: 03.12.2026. Alle Modelle wurden mit opencode als Agent getestet (`opencode run`, nur Datei-Werkzeuge, kein Bash/Web), Kontext 64k, das erzeugte Spiel automatisch per Playwright/Chromium geprüft.

Nicht aufgeführt: Modelle, die nie gestartet sind (Ladefehler, nicht mehr getestet).

## Ergebnis auf einen Blick

| Platz | Modell | Engine | Runden | Punkte gesamt | Dauer je Runde (A+B) | RAM |
|---|---|---|---|---|---|---|
| 🥇 | Qwen3.8-Flash-Next IQ3_S | Strata | 3/3 bestanden | 162/162 (fehlerfrei) | 4,8–5,5 min | 78 GB Modelldateien, Experten teils von SSD |
| 🥈 | `mlx-community/Inkling-2-Mini-4bit` (Denkstufe low) | Splash + DFlash2 | 3/3 bestanden | 155/162 | 4,9–5,4 min | 21 GB |
| 🥉 | qwen3.8-flash-next-gsq-rco-coder IQ1_M | LM Studio | 1 Runde | 54/54 | 24,4 min | – |

**Fazit:** Qwen3.8-Flash-Next auf Strata ist schnell *und* fehlerfrei. Inkling-2-Mini über Splash ist gleich schnell bei einem Viertel des Speichers, macht aber gelegentlich kleine Fehler (Hold, Wall Kick, Pause). Inkling nur mit niedriger Denkstufe verwenden – mit Standard-Denkstufe gerät es in Denkschleifen und ist ~6× langsamer.

## Stufe 1: einfaches Tetris (11 Prüfungen)

Aufgabe: Tetris im Gameboy-Stil, eine Datei `index.html`, Test-API `window.game`. Zeitlimit 20 min. Engine: LM Studio (MLX/omlx bzw. llama.cpp). Prüfungen: canvas, renders, animates, state_api, input, hard_drop, board_drawn, palette, size, game_over, no_js_errors. Optik per Screenshot von Hand bewertet.

| Modell | Ersteller | Quant | Format | Ergebnis | Test | Optik | Schritte | tok/s | tok/s gesamt | Kontext-Peak | Dauer (min) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| qwen3.6-35b-moe | mavis-ai | 4bit | mlx | ok | 11/11 | ok (klein, schlicht) | 2 | 113.7 | 71.8 | 14645 | 1.0 |
| inkling-2-mini-uncensored-oq4-mtp | TokenAI-zer | 4bit | mlx | ok | 11/11 | gut | 10 | 77.3 | 34.6 | 40328 | 10.6 |
| mlx-community/inkling-2-mini | mlx-community | 4bit | mlx | ok | 11/11 | gut | 12 | 56.9 | 42.0 | 39161 | 19.1 |
| qwen3.8-flash-next-gsq-rco-coder | ISTA-DASLab | IQ1_M | gguf | ok | 11/11 | gut | 6 | 35.8 | 35.1 | 22868 | 4.8 |
| qwen/qwen3.8-27b | qwen | 4bit | mlx | ok | 11/11 | gut | 2 | 32.6 | 23.8 | 23407 | 9.1 |
| qwen3.6-27b@nvfp4 | mlx-community | NVFP4 | mlx | ok | 11/11 | fehlerhaft (Steine nur halb gezeichnet) | 5 | 29.9 | 16.1 | 19401 | 4.4 |
| qwen3.8-27b-oq3e-mtp | mlx-works | 3bit | mlx | ok | 11/11 | gut | 2 | 28.8 | 36.7 | 26473 | 7.2 |
| qwen3.8-27b-uncensored-mlx | orcarouter | 4bit | mlx | ok (Zeitlimit erreicht) | 11/11 | gut | 3 | 28.2 | 21.1 | 33820 | 20.0 |
| qwen3.8-27b@mxfp4 | mlx-community | MXFP4 | mlx | ok | 11/11 | gut | 2 | 27.9 | 23.0 | 26774 | 11.9 |
| qwen3.8-27b@4bit | mlx-community | 4bit | mlx | ok | 11/11 | gut (klein) | 3 | 27.9 | 20.6 | 30800 | 15.5 |
| qwen3.6-27b-mlx | lmstudio-community | 4bit | mlx | ok | 11/11 | gut | 2 | 27.5 | 18.1 | 15199 | 4.4 |
| lmstudio-community/qwen3-coder-30b-a3b-instruct-mlx | lmstudio-community | 4bit | mlx | ok | 10/11 | ok (schlicht) | 2 | 144.1 | 56.7 | 13843 | 1.0 |
| qwen3-30b-a3b-instruct-2507-mlx | lmstudio-community | 4bit | mlx | ok | 10/11 | ok (schlicht) | 2 | 93.0 | 57.6 | 13619 | 1.0 |
| qwen3.6-27b@mxfp4 | mlx-community | MXFP4 | mlx | ok | 10/11 | ok (klein) | 2 | 34.3 | 17.0 | 13698 | 3.3 |
| zhanlarr/qwen3-coder-30b-a3b-instruct-mlx | zhanlarr | 4bit | mlx | ok | 9/11 | ok (schwarzer Rand) | 3 | 142.3 | 55.6 | 13662 | 1.0 |
| qwen3-coder-30b-a3b-instruct-1m | unsloth | Q3_K_S | gguf | ok | 9/11 | ok (schlicht) | 4 | 131.1 | 48.3 | 17462 | 1.1 |
| qwen3-coder-30b-a3b-instruct | unsloth | Q3_K_S | gguf | ok | 9/11 | schwach (grau statt grün) | 3 | 87.7 | 53.7 | 13639 | 1.0 |
| qwen3.6-27b-architect-polaris2-fable-b-mlx | nightmedia | MXFP4 | mlx | ok | 9/11 | fehlerhaft (zweites leeres Spielfeld) | 2 | 31.1 | 15.8 | 14874 | 4.7 |
| ornith-1.5-27b-a3b-coderx@q6_k | mradermacher | Q6_K | gguf | ok | 8/11 | - | 39 | 92.6 | 68.3 | 35866 | 10.9 |
| ornith-1.0-35b-mlx | Shiftedx | MXFP4 | mlx | ok | 7/11 | - | 2 | 124.9 | 69.3 | 14379 | 1.0 |
| qwen3.8-9b-distill-mlx | keXjos | 5bit | mlx | ok | 5/11 | - | 2 | 66.3 | 52.3 | 16722 | 2.0 |
| qwen3-4b-thinking-2507-mlx | lmstudio-community | 4bit | mlx | ok | 4/11 | - | 2 | 134.3 | 50.5 | 15994 | 2.0 |
| qwen3.5-9b-mlx | lmstudio-community | 4bit | mlx | ok | 4/11 | - | 2 | 72.2 | 52.0 | 17181 | 2.2 |
| qwen3-32b-mlx | lmstudio-community | 4bit | mlx | ok | 4/11 | - | 2 | 24.0 | 8.3 | 11600 | 2.9 |
| qwen3-vl-8b-instruct-mlx | lmstudio-community | 4bit | mlx | ok | 3/11 | - | 2 | 73.9 | 50.2 | 14821 | 1.5 |
| prism-ml/bonsai-27b | prism-ml | 2bit | mlx | ok | 3/11 | - | 2 | 56.0 | 22.2 | 14351 | 3.0 |
| qwen3-vl-4b-instruct-mlx | lmstudio-community | 4bit | mlx | ok | 2/11 | - | 2 | 127.0 | 47.6 | 11333 | 0.4 |
| qwen3.8-9b-mlx | keXjos | 4bit | mlx | ok | 2/11 | - | 3 | 98.3 | 58.9 | 19048 | 2.5 |
| qwen3.8-9b-distill-mlx-oq4e-mtp | nicolasramos | 4bit | mlx | ok | 2/11 | - | 2 | 55.8 | 49.4 | 14863 | 1.5 |
| ornith-1.5-9b-oq6e-mtp | mlx-community | 6bit | mlx | ok | 2/11 | - | 2 | 48.9 | 78.2 | 14718 | 0.9 |
| lmstudio-community/qwen3-14b | lmstudio-community | Q4_K_M | gguf | ok | 2/11 | - | 2 | 45.6 | 32.1 | 13649 | 1.8 |
| ornith-1.5-27b-a3b-coderx@q8_0 | mradermacher | Q8_0 | gguf | ok | 1/11 | - | 17 | 69.9 | 55.6 | 35041 | 14.5 |
| ornith-1.5-35b-a3b-mlx | ornith-ai | 4bit | mlx | Spiel hängt | 0/11 | - | 3 | 153.3 | 87.1 | 18507 | 1.6 |
| qwen/qwen3-14b | Qwen | Q4_K_M | gguf | Spiel hängt | 0/11 | - | 2 | 45.5 | 32.2 | 13292 | 1.6 |
| deepseek-r1-0528-qwen3-8b-mlx | lmstudio-community | 4bit | mlx | ausgeschieden: kein Spiel | - | - | 1 | 81.6 | 46.5 | 9566 | 1.0 |
| deepseek-r1-distill-qwen-7b | lmstudio-community | Q4_K_M | gguf | ausgeschieden: kein Spiel | - | - | 1 | 79.0 | 62.8 | 9048 | 0.6 |
| ternary-bonsai-2-27b-mlx | prism-ml | 2bit | mlx | ausgeschieden: kein Spiel (zu lange) | - | - | 0 | 32.8 | - | 0 | 20.0 |
| qwen3.8-27b-ud-dflash2-mlx | nathansutton | 3bit | mlx | ausgeschieden: kein Spiel (zu lange) | - | - | 1 | 32.4 | 26.7 | 42366 | 20.0 |
| qwen.qwen2.5-coder-32b-instruct | DevQuasar | Q2_K | gguf | ausgeschieden: kein Spiel | - | - | 1 | 28.6 | 16.4 | 11274 | 1.1 |
| inkling-2-mini-uncensored | AtomicChat | Q4_K | gguf | ausgeschieden: kein Spiel (zu lange) | - | - | 2 | 25.0 | 0.1 | 11172 | 20.0 |
| thinkingmachines/inkling-2-mini | thinkingmachines | Q6_K | gguf | ausgeschieden: kein Spiel (zu lange) | - | - | 2 | 22.4 | 0.1 | 11222 | 20.0 |

## Stufe 2: Tetris mit Regeln + Folgeaufgabe (K.-o.)

- **Aufgabe A (26 Punkte):** 7-Bag, SRS-Drehung mit Wall Kicks, Ghost, Hold (C), Punkte 40/100/300/1200 × (Level+1), Level alle 10 Reihen, ausführliche Test-API (`window.game`, `window.gameTest`). 15 Logik- + 11 Basisprüfungen.
- **Folgeaufgabe B (28 Punkte), gleiche Sitzung:** Pause mit P (`game.paused`), Blinken gelöschter Reihen ≤ 300 ms, Highscore in localStorage. 17 Logik- + 11 Basisprüfungen.
- **Regel:** wer kein Spiel liefert, zu lange braucht oder in B unter 80 % liegt, ist raus. Wer besteht, wird wiederholt (Runde 2, 3), um Glückstreffer auszuschließen.
- tok/s = gemessene Generierungsgeschwindigkeit; tok/s gesamt = Tokens / Laufzeit inkl. Prompt-Verarbeitung und Werkzeugen.

### Alle Läufe

| Runde | Modell | Engine | Limit A/B (min) | A | B | Dauer A + B (min) | Schritte A + B | Tokens A + B | Kontext-Peak | tok/s | tok/s gesamt A | fehlgeschlagene Prüfungen (B) | Urteil |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | qwen/qwen3.8-27b | LM Studio | 25 / 15 | - | - | 25.0 + - | 1 + - | 32.000 + - | 42.820 | 30 | 21.3 | – | ❌ raus: zu lange, kein Spiel |
| 1 | qwen3.6-27b-mlx | LM Studio | 25 / 15 | - | - | 25.0 + - | 1 + - | 1.126 + - | 11.908 | 27 | 0.8 | – | ❌ raus: zu lange, kein Spiel |
| 1 | qwen3.6-27b@nvfp4 | LM Studio | 25 / 15 | 24/26 | 22/28 | 25.0 + 9.3 | 4 + 26 | 16.899 + 10.174 | 34.300 | 28 | 11.3 | single_clear_score, tetris_score, level_up, level_multiplier, hold, seven_bag | ❌ raus (79 %) |
| 1 | qwen3.6-35b-moe | LM Studio | 25 / 15 | 13/26 | 13/28 | 7.5 + 2.0 | 6 + 15 | 39.462 + 9.195 | 42.782 | 104 | 87.8 | spawn_current, walls, rotation, wall_kick, ghost, single_clear_score, tetris_score, level_up, level_multiplier, hold, seven_bag, game_over, pause, highscore, animates | ❌ raus (46 %) |
| 1 | qwen3.8-27b-oq3e-mtp | LM Studio | 25 / 15 | - | - | 25.0 + - | 4 + - | 67.968 + - | 43.549 | 34 | 45.3 | – | ❌ raus: zu lange, kein Spiel |
| 1 | qwen3.8-flash-next-gsq-rco-coder | LM Studio | 25 / 15 | 26/26 | 28/28 | 13.0 + 11.4 | 11 + 20 | 26.579 + 24.229 | 38.548 | 52 | 34.0 | – | ✅ weiter |
| 1 | Inkling-2-Mini 4bit · Denkstufe Standard | Splash + DFlash2 | 120 / 60 | 25/26 | 28/28 | 21.2 + 9.0 | 22 + 31 | 150.139 + 55.959 | 52.722 | 132 | 118.3 | – | ✅ weiter |
| 1 | Inkling-2-Mini 4bit · Denkstufe low | Splash + DFlash2 | 120 / 60 | 26/26 | 28/28 | 3.0 + 1.9 | 7 + 18 | 23.790 + 11.937 | 34.015 | 101 | 132.5 | – | ✅ weiter |
| 1 | Qwen3.8-27B 4bit · Denkstufe low | Splash + DFlash2 | 120 / 60 | 25/26 | 27/28 | 17.2 + 3.4 | 48 + 23 | 96.825 + 17.676 | 48.962 | 65 | 93.6 | seven_bag | ✅ weiter |
| 1 | Ternary Bonsai 2.5 27B PQ2_0 | Splash + DFlash2 | 120 / 60 | 23/26 | 25/28 | 15.4 + 12.1 | 8 + 11 | 96.220 + 62.221 | 60.800 | 88 | 104.0 | rotation, hold, no_js_errors (TypeError: Cannot read properties of und) | ✅ weiter |
| 1 | Qwen3.8-Flash-Next IQ3_S | Strata | 120 / 60 | 26/26 | 28/28 | 3.4 + 1.7 | 5 + 7 | 14.835 + 7.319 | 34.003 | 91 | 72.4 | – | ✅ weiter |
| 2 | Inkling-2-Mini 4bit · Denkstufe low | Splash + DFlash2 | 120 / 60 | 26/26 | 27/28 | 2.2 + 3.1 | 4 + 25 | 17.706 + 17.102 | 42.522 | 88 | 135.4 | pause | ✅ weiter |
| 2 | Qwen3.8-27B 4bit · Denkstufe low | Splash + DFlash2 | 120 / 60 | 2/26 | 2/28 | 11.8 + 3.7 | 14 + 33 | 61.382 + 19.112 | 44.869 | 77 | 86.4 | api, no_js_errors, renders, animates, state_api, input, hard_drop, board_drawn, palette, game_over, no_js_errors (SyntaxError: Unexpected token ',') | ❌ raus (7 %) |
| 2 | Qwen3.8-Flash-Next IQ3_S | Strata | 12 / 12 | 26/26 | 28/28 | 3.6 + 1.9 | 6 + 14 | 17.713 + 10.775 | 34.675 | 90 | 82.5 | – | ✅ weiter |
| 3 | Inkling-2-Mini 4bit · Denkstufe low | Splash + DFlash2 | 120 / 60 | 23/26 | 25/28 | 3.9 + 1.5 | 12 + 18 | 31.617 + 10.880 | 37.928 | 79 | 135.8 | wall_kick, hold, animates | ✅ weiter |
| 3 | Qwen3.8-Flash-Next IQ3_S | Strata | 12 / 12 | 26/26 | 28/28 | 3.2 + 1.7 | 4 + 9 | 17.123 + 8.899 | 34.197 | 88 | 90.0 | – | ✅ weiter |
| 2 | Ternary Bonsai 2.5 27B PQ2_0 | Splash + DFlash2 | 120 / 60 | – | – | > 22 + > 7 | 21 + 3 | – | – | – | – | – | ❌ raus: zu lange |
| 1 | `peculiar-ragdoll/Tiel-Coder-35B-A3B-MLX-oQ4e-MTP` | LM Studio | 12 / 12 | – | – | > 10 | 2 | 66.469 | – | – | – | – | ❌ raus: zu lange, kein Spiel |

### Zusammenfassung je Modell

- **Qwen3.8-Flash-Next IQ3_S auf Strata (🥇):** Drei Runden, jedes Mal 26/26 und 28/28, keine einzige fehlgeschlagene Prüfung. ~90 tok/s, nur 15–18k Tokens für A – das Modell denkt kurz und schreibt zielgerichtet. Runden 2 und 3 liefen mit 12-min-Limit, beide in unter 6 min fertig.
- **Inkling-2-Mini 4bit · Splash, Denkstufe low (🥈):** Drei Runden bestanden (54, 53, 48 von 54 Punkten), jeweils ~5 min. Generierung 79–101 tok/s, mit DFlash2 4–5 Tokens pro Rechenschritt. Fehler: Runde 2 Pause, Runde 3 Hold, Wall Kick und ein Animationstest. 21 GB RAM (Modell 16,1 GB + Draft + KV-Cache).
- **Inkling-2-Mini 4bit · Splash, Denkstufe Standard:** Bestanden (25/26, 28/28), aber 30 min und 206k Tokens: eine Anfrage lief bis zum 32k-Ausgabelimit (Denkschleife). Mit Denkstufe low dasselbe Ergebnis in 5 min – deshalb nur die low-Variante wiederholt. Höchste Generierung im Test: 132 tok/s.
- **qwen3.8-flash-next-gsq-rco-coder IQ1_M · LM Studio:** 26/26 und 28/28, aber 24 min bei 52 tok/s. Dasselbe Grundmodell wie der Sieger, nur stärker quantisiert und ohne Strata-Engine.
- **Qwen3.8-27B 4bit · Splash, Denkstufe low:** Runde 1 gut (25/26, 27/28, nur 7-Bag falsch) in 20,6 min, 65 tok/s (Spitzen 210 tok/s, bis 9 Tokens/Schritt), 37 GB RAM. Runde 2: Syntaxfehler im Spiel, auch in der Folgeaufgabe nicht behoben → raus. In LM Studio dasselbe Modell: nach 25 min kein Spiel.
- **Ternary Bonsai 2.5 27B PQ2_0 · Splash:** Kleinstes Modell (7,25 GB). Runde 1 bestanden (23/26, 25/28; Drehen, Hold und ein JS-Fehler falsch), 27,5 min, 96k + 62k Tokens. Runde 2 zu lange (A allein > 22 min) → raus.
- **qwen3.6-27b@nvfp4 · LM Studio:** 24/26 in A (Zeitlimit erreicht), B 22/28 = 79 % → knapp raus.
- **qwen3.6-35b-moe · LM Studio:** Schnell (104 tok/s, 7,5 min), aber Test-Schnittstelle nicht eingehalten: 13/26, 13/28 → raus.
- **qwen3.8-27b-oq3e-mtp, qwen/qwen3.8-27b, qwen3.6-27b-mlx · LM Studio:** Nach 25 min kein Spiel → raus. qwen3.8-27b-oq3e-mtp lief zweimal ins Ausgabelimit, qwen/qwen3.8-27b denkt in LM Studio standardmäßig mit Stufe xhigh.
- **Tiel-Coder-35B-A3B oQ4e-MTP · LM Studio:** Erster Schritt ~30k Tokens am Stück (am 32k-Ausgabelimit, Datei abgeschnitten), danach Neuanlauf; nach 12 min kein Spiel → raus.

## Runde 4 (Finale): harte Erweiterung C

Beide Finalisten bauen A und B neu und bekommen dann in derselben Sitzung Aufgabe C (33 Prüfungen): 5er-Vorschau (`game.queue`), T-Spin nach 3-Ecken-Regel (400/800/1200/1600), Back-to-Back ×1,5 (`game.b2b`), Kombo-Bonus 50 × combo × (Level+1) (`game.combo`), `game.lastClear`, Lock Delay 500 ms, Müllreihen (`gameTest.addGarbage(n)`), Einblendungen. Limits: A 12, B 12, C 20 min.

| Modell | Engine | A | B | C | Gesamt | Dauer A + B + C (min) | Tokens A + B + C | Schritte C | fehlgeschlagene Prüfungen C |
|---|---|---|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next IQ3_S | Strata | 26/26 | 28/28 | 27/33 | **81/87** | 3.3 + 1.9 + 7.9 | 18.022 + 10.223 + 40.673 | 25 | single_clear_score, tetris_score, level_multiplier, combo, back_to_back, tspin_double |
| Inkling-2-Mini 4bit · Denkstufe low | Splash + DFlash2 | 25/26 | 26/28 | 32/33 | **83/87** | 4.5 + 1.4 + 9.2 | 37.530 + 9.948 + 74.241 | 53 | hold |

- **Inkling-2-Mini:** C fast perfekt (32/33) – alle neuen Systeme korrekt (T-Spin, Kombo, Back-to-Back, Vorschau, Garbage). Einziger Dauerfehler: Hold (Taste C) reagiert nicht, dazu in B einmal der 7-Bag.
- **Qwen3.8-Flash-Next auf Strata:** A und B fehlerfrei, in C aber die Punktetabelle eigenmächtig auf 100/300/500/800 umgestellt (5 Prüfungen) und nach dem T-Spin die falschen Reihen gelöscht. Kombo- und Back-to-Back-Logik selbst richtig.
- Testkorrektur: Der Garbage-Test hatte zunächst einen Zeilenbereichsfehler; korrigiert und Qwen3.8-Flash-Next neu bewertet (26 → 27/33).

**Gesamt über alle 4 Runden:** Qwen3.8-Flash-Next auf Strata 243/249 Punkte, Inkling-2-Mini 238/249. In der harten Runde 4 gewinnt Inkling (83 vs. 81 von 87), Qwen3.8-Flash-Next ist in den Runden 1–3 fehlerfrei und etwas schneller (Runde 4: 13,1 vs. 15,1 min).

## Runde 5: noch komplexer (Aufgabe D) + Fehlersuche

Nach A, B und C kommt in derselben Sitzung Aufgabe D (41 Prüfungen): Zufall mit Seed, Undo (10 Schritte), Speichern/Laden als JSON, Bot (`bestMove`, `playBest`, `autoplay(n)` – 40 Steine ohne Game Over, mindestens 8 Reihen), 180°-Drehung, Statistik. Limits: 12 / 12 / 20 / 25 min.

| Modell | A | B | C | D | Gesamt | Dauer A + B + C + D (min) | Tokens D | Schritte D |
|---|---|---|---|---|---|---|---|---|
| Inkling-2-Mini 4bit · Denkstufe low auf Splash | 24/26 | 26/28 | 26/33 | 34/41 | **110/128** | 3.6 + 2.4 + 7.6 + 11.2 | 76.925 | 47 |
| Qwen3.8-Flash-Next IQ3_S auf Strata | 26/26 | 28/28 | 33/33 | 40/41 | **127/128** | 2.8 + 2.7 + 6.6 + 29.3 | 129.186 | 51 |

- **Qwen3.8-Flash-Next auf Strata:** A–C fehlerfrei, D 40/41 (nur eine Basisprüfung). Für D aber 29,3 min – über dem 25-min-Limit, auf Wunsch verlängert.
- **Inkling:** Alle 8 neuen Funktionen aus D korrekt, aber schon in A ein Fehler: Drehen gegen den Uhrzeigersinn (Taste Z) wirft einen TypeError; dadurch auch T-Spin und ab C vier Basisprüfungen kaputt. In B–D nie selbst bemerkt.

### Fehlersuche (gleicher Auftrag, 12 min)

Auftrag: „Beim Drehen mit Z erscheint `TypeError: Cannot read properties of undefined (reading 'length')` – finde und behebe die Ursache.“ Bei Inkling war es der eigene Fehler; bei Qwen3.8-Flash-Next wurde derselbe Fehler künstlich eingebaut (Einträge für Drehen gegen den Uhrzeigersinn aus beiden Kick-Tabellen entfernt).

| Modell | Gefunden | Dauer | Schritte | Tokens | D danach | Qualität der Korrektur |
|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next auf Strata | ✅ | **1,9 min** | 8 | 8.827 | **41/41** | 7 von 8 Kick-Einträgen exakt nach SRS, einer (I, 3>2) mit falschem Vorzeichen |
| Inkling-2-Mini · Splash | ✅ | 12,0 min (Limit) | 11 | 87.694 | 36/41 | Einträge ergänzt, Werte aber großteils kopiert statt nach SRS – JS-Fehler weg, Wall Kicks gegen den Uhrzeigersinn falsch |

**Endergebnis:** Qwen3.8-Flash-Next IQ3_S auf Strata gewinnt – fehlerfrei in den Runden 1–3, Runde 5 mit 127/128 und die Fehlersuche sechsmal schneller und sauberer. Inkling-2-Mini auf Splash ist die schnelle, sparsame Alternative (21 GB statt ~78 GB), arbeitet aber ungenauer und findet eigene Fehler nicht.

## Engines und Speicher

| Engine | Modell | Generierung | RAM gemessen |
|---|---|---|---|
| Strata (Port 47832) | Qwen3.8-Flash-Next IQ3_S | ~90 tok/s | nicht gemessen (78 GB Dateien, Experten von SSD) |
| Splash 1.7.5 + DFlash2 (Port 8013) | Inkling-2-Mini 4bit | 79–132 tok/s | 21,3 GB |
| Splash 1.7.5 + DFlash2 | Qwen3.8-27B 4bit | 65–77 tok/s | 37 GB |
| Splash 1.7.5 + DFlash2 | Ternary Bonsai 2.5 PQ2_0 | ~88 tok/s | nicht gemessen (geschätzt 13–15 GB) |
| LM Studio (omlx) | Qwen3.8-27B 4bit | ~30 tok/s | – |

- Splash legt zusätzlich bis zu 32 GB SSD-Cache an (`--max-cache-disk 0` schaltet ihn ab).
- Splash unterstützt nur bestimmte Familien (Qwen3.8-27B, Qwen3.6-35B-A3B, Qwen3.5-122B-A10B, Qwen3.8-Flash-Next, Flint, Inkling-2-Mini) – kein Gemma.
- Daten: `~/lmstudio-bench/results.jsonl` (Stufe 1), `~/lmstudio-bench/stage2/results.jsonl` und `results-ext.jsonl` (Stufe 2).
