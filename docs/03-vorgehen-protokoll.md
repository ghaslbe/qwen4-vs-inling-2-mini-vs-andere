# Vorgehen: Protokoll in zeitlicher Reihenfolge

Dieses Protokoll beschreibt, was wann getestet wurde, welche Entscheidungen gefallen sind und was schiefging. Zahlen zu jedem Lauf stehen in `05-ergebnisse-stufe1-bis-runde5.md` und `06-runde5-alle-laeufe.md`, die Rohdaten in `data/` und `runs/`.

## Grundprinzip

- Jedes Modell arbeitet als **Agent in opencode** (`opencode run --auto --format json`). Es bekommt einen Auftrag in deutscher Sprache und baut ein Spiel als einzelne Datei `index.html`.
- Der Agent darf **nur Dateien lesen und schreiben**. Bash, Webzugriff und fremde Verzeichnisse sind gesperrt. Das Modell kann seinen Code also nicht selbst ausführen oder testen.
- Das Ergebnis wird **automatisch** geprüft: Playwright startet das Spiel in Chromium und ruft eine vorgeschriebene Test-Schnittstelle auf (`window.game`, `window.gameTest`). Jede Prüfung ist bestanden oder nicht bestanden, es gibt keine Bewertung nach Gefühl. Ausnahme: In Stufe 1 wurde die Optik zusätzlich von Hand am Screenshot beurteilt.
- Aufgaben bauen aufeinander auf und laufen **in derselben Sitzung** (A, dann B, C, D). So wird auch geprüft, ob ein Modell eigenen, älteren Code weiterentwickeln kann.
- Pro Lauf werden Punkte, Dauer, Schritte, Tokens (Ausgabe + Denken), Kontextspitze und tok/s festgehalten.

Aufgaben, Prompts im Wortlaut und alle Prüfkriterien: `04-tests-und-prompts.md`.

## 02.12.2026 – Stufe 1: alle LM-Studio-Modelle, einfaches Spiel

- **Ziel:** herausfinden, welche der rund 100 in LM Studio vorhandenen Modelle als Programmier-Agent überhaupt taugen.
- **Aufgabe:** Fallblock-Spiel im Gameboy-Stil, 11 Prüfungen, Zeitlimit 20 Minuten, Kontext 64k.
- **Ablauf je Modell** (`scripts/stufe1/bench.py`): alle anderen Modelle entladen, Modell laden, Generierungstempo messen (300 Tokens), opencode-Lauf, Spiel prüfen, Screenshot.
- **Ergebnis:** 44 Modelle getestet. 11 erreichten 11/11. Alle Modelle bis 9B und die meisten stark gestauchten fielen durch. Mehrere Modelle ließen sich nicht laden.
- **Aufräumen:** 53 Modelle (501 GB), die nicht luden oder durchfielen, wurden nach `/Volumes/T7minimac/non-working/` verschoben (Listen in `data/lmstudio/`).

## 03.12.2026 – Stufe 2: Regeln, Folgeaufgabe, K.-o.-Runden

- **Aufgabe A** (26 Punkte): echtes Regelwerk mit 7er-Beutel, SRS-Drehung mit Wall Kicks, Geisterstein, Hold, Punkte- und Levelsystem.
- **Aufgabe B** (28 Punkte), gleiche Sitzung: Pause, Blinken gelöschter Reihen, Highscore.
- **Regel:** Wer kein Spiel liefert, zu lange braucht oder in B unter 80 % liegt, scheidet aus. Wer besteht, muss in Runde 2 und 3 wiederholen, um Glückstreffer auszuschließen.
- **Runde 1 in LM Studio:** Nur `qwen3.8-flash-next-gsq-rco-coder` (IQ1_M) bestand, brauchte aber 24 Minuten. Die Qwen3.8-27B-Varianten lieferten nach 25 Minuten kein Spiel.
- **Wechsel der Engine:** Dieselben Modellfamilien wurden auf **Splash** (mit DFlash2-Draft) und **Strata** getestet. Das brachte den entscheidenden Sprung: Qwen3.8-Flash-Next IQ3_S auf Strata schaffte A+B in 5 Minuten fehlerfrei.
- **Denkstufe:** Inkling-2-Mini geriet mit Standard-Denkstufe in eine Denkschleife (30 Minuten, 206k Tokens). Mit `--default-reasoning-effort low` dasselbe Ergebnis in 5 Minuten. Ab hier liefen lokale Modelle mit Denkstufe low.
- **Runden 2 und 3:** Qwen3.8-Flash-Next auf Strata dreimal fehlerfrei. Inkling-2-Mini dreimal bestanden mit kleinen Fehlern. Qwen3.8-27B (Syntaxfehler) und Ternary Bonsai 2.5 (zu langsam) schieden aus.

## 03.12.2026 – Runde 4 und 5: harte Erweiterungen und Fehlersuche

- **Aufgabe C** (33 Punkte): 5er-Vorschau, T-Spin nach 3-Ecken-Regel, Back-to-Back, Kombo, Lock Delay, Müllreihen.
- **Aufgabe D** (41 Punkte): Zufall mit Seed, Undo, Speichern/Laden, Bot mit Autoplay, 180°-Drehung, Statistik.
- **Runde 5** = A+B+C+D in einer Sitzung, maximal **128 Punkte**. Das ist seitdem der Standardtest.
- **Fehlersuche:** Beide Finalisten bekamen denselben Fehler (TypeError beim Drehen) mit der Fehlermeldung als einzigem Hinweis.
- **Korrekturen an den Tests:** Der Müllreihen-Test hatte einen Zeilenbereichsfehler und wurde korrigiert, das betroffene Ergebnis neu bewertet. Neue Tests werden seitdem von Hand gegengeprüft, wenn ein Modell daran scheitert.
- **Zwischenstand:** Qwen3.8-Flash-Next IQ3_S auf Strata 127/128, Inkling-2-Mini auf Splash 110/128.

## 04.12.2026 – Qwen4 erscheint: derselbe Test auf vier Engines

Qwen4-35B-A3B wurde an diesem Tag veröffentlicht. Getestet wurde in der Reihenfolge, in der die Engines das Modell unterstützten.

| Schritt | Was | Ergebnis |
|---|---|---|
| 1 | LM Studio | lädt nicht: „Model type qwen4_moe not supported“ |
| 2 | oMLX 0.8.5, `mlx-community/Qwen4-35B-A3B-4bit` | 95/128, Aufgabe C überschritt das Zeitlimit. Auf Wunsch wurde das Limit für C und D aufgehoben und der Lauf zu Ende geführt (85 min) |
| 3 | llama.cpp b12974, DevQuasar Q6_K | 126/128 in 49 min |
| 4 | llama.cpp, orcarouter abliterated Mix-33G | 123/128 in 38 min |
| 5 | llama.cpp, unsloth UD-Q4_K_XL | Denkschleife, abgebrochen und ausgelassen |
| 6 | Splash 1.7.6 (Update wegen Qwen4-Unterstützung), 4bit MLX, low | 117/128 in 22 min |
| 7 | Splash, abliterated GGUF | 126/128 in 55 min |
| 8 | Splash, DevQuasar Q6_K | lädt nicht (Q6_K für `hc_*_inject`-Tensoren nicht unterstützt) |

**Zeitlimits für Qwen4:** A 30 min, B 20 min, C und D praktisch ohne Limit (6 Stunden). Kontext 128k, Ausgabelimit 64k.

**Beobachtung zur Arbeitsweise:** Gute Läufe ändern die Datei in vielen kleinen Edits und lesen zwischendurch nach. Schwache Läufe schreiben die Datei in C/D komplett neu oder ändern kaum etwas.

## 04.12.2026 – Cloud-Vergleich über OpenRouter

- Gleicher Test, gleiche Prompts, gleiche Werkzeuge. Kontext 128k, Ausgabelimit 64k.
- Die Kosten wurden je Aufgabe aus dem Verbrauch des OpenRouter-Schlüssels abgelesen (`scripts/stufe2/stepwise.py`).
- Zuerst mit Halt nach jeder Aufgabe (Zwischenergebnis und Kosten), später ohne Halt.
- **Panne:** Beim ersten Lauf von Claude Sonnet 4.6 liefen die Aufgaben in getrennten Prozessen. Diagnose-Aufrufe in derselben Sitzung haben den Lauf verfälscht. Er wurde verworfen (0,66 $) und sauber in einem Prozess wiederholt.
- **Ergebnisse:** Inkling-2-Mini 126/128 für 0,07 $ in 5,8 min; GLM-5.3-flash 124 für 0,27 $; Claude Sonnet 5 125 für 6,30 $; GPT-5.6-luna 116 für 0,10 $; Claude Sonnet 4.6 97 für 2,04 $.

## 05.12.2026 – Warum war Inkling in der Cloud besser? KV-Cache

- **Frage:** Lokal 110/128, in der Cloud 126/128, bei ähnlicher Quantisierung (4 Bit lokal, FP4 in der Cloud).
- **Vermutung:** Splash speichert den Kontext (KV-Cache) standardmäßig in int8.
- **Test:** Derselbe Lauf mit `--kv-format bf16 --cached-states exact`.
- **Ergebnis:** 123/128 statt 110/128 bei gleichem Tempo. Die Genauigkeit des Kontextspeichers ist bei Inkling entscheidend.

## 05.12.2026 – Qwen4 nach Modellkarte und Tuning

- **Modellkarte von Qwen:** Standard ist Denkstufe high mit `presence_penalty=0`, sehr lange Ausgaben, low wird für Agenten nicht empfohlen.
- **Test der Empfehlung** (high, presence 0, Kontext 256k, Ausgabe 128k): zweimal Denkschleife bis 131.072 Tokens, keine Datei, mit KV int8 wie mit bf16.
- **Gegenprobe** (low, KV bf16, presence 0): ebenfalls Denkschleife. Der frühere Lauf mit 117 Punkten war also teilweise Glück.
- **MXFP4-Variante:** Denkschleife in A.
- **Folge:** systematisches Tuning (`scripts/stufe2/tune_run.py`, Läufe T1 bis T14). Jeder Lauf startet Splash mit eigenen Argumenten und trägt Einstellungen und Ergebnis automatisch in die Ergebnisdatei ein.
- **Neues Modell:** `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` (gemischte Quantisierung, Ø 4,8 Bit). Es lädt erst, nachdem Tokenizer und Chat-Vorlage aus dem 4-Bit-Modell ergänzt wurden.

Stand der Tuning-Läufe: Tabelle „Tuning“ in `06-runde5-alle-laeufe.md`. Die wichtigsten Befunde bisher:

- Ohne `presence_penalty` gerät jede Qwen4-MLX-Variante auf Splash in Denkschleifen.
- Mit presence 1,0 und Denk-Budget 16k läuft das 4-Bit-Modell stabil (119/128), braucht aber 47 Minuten.
- oQ4e erreicht dieselben 119 Punkte in 13,5 Minuten.
- presence 1,5 macht das Modell wortkarg und führte dreimal zu leeren `write`-Aufrufen.
- Denkstufe high löst Aufgabe C erstmals fehlerfrei, bricht aber in B und D nach langem Denken ohne Änderung ab.
- presence 0,5 (Budget 16k): 123/128 in 4,2 Minuten.
- KV int8 statt bf16 bei oQ4e (presence 1,0, Budget 16k): 126/128 in 6,5 Minuten. Der genaue Kontextspeicher scheint bei oQ4e nicht nötig.
- **Denk-Budget 32k statt 16k bei oQ4e (presence 1,0, KV bf16): 128/128 in 13,7 Minuten, der erste fehlerfreie Lauf.**
- abliterated GGUF auf Splash mit KV bf16: 125/128 in 8,6 Minuten ohne jeden Schleifenschutz, mit presence 1,0 und Budget 16k 126/128 in 5,6 Minuten. Gestern mit KV int8 brauchte dasselbe Modell 55 Minuten.
- Alle diese Werte sind Einzelläufe. Seit dem Nachmittag des 05.12. läuft deshalb Phase 2 der Testreihe: zehn Einstellungen je dreimal, darunter die neuen Modelle `mlx-community/Qwen4-35B-A3B-oQ6e-mtp` und `mlx-community/Qwen4-35B-A3B-6bit` (`10-testreihe-parametervariation.md`).
- Erster Lauf der Phase 2: `mlx-community/Qwen4-35B-A3B-oQ6e-mtp` mit den T14-Einstellungen kam ebenfalls auf 128/128 (14,7 min, 41 GB). Für oQ6e wurden wie bei oQ4e Tokenizer und Chat-Vorlage ergänzt.
- Zweiter Lauf der Phase 2: `mlx-community/Qwen4-35B-A3B-6bit` mit denselben Einstellungen ebenfalls 128/128, in 7,4 min und mit 36 GB. Drei Quantisierungen, dreimal fehlerfrei.
- Erste Wiederholung von T14 (oQ4e): 122/128 in 38 Minuten. Logik bis C fehlerfrei, aber abgelegte Steine nur als winzige Punkte gezeichnet (am Screenshot geprüft, echter Fehler), in D fehlen Speichern/Laden und Bot-Tetris. Dieselbe Einstellung ist also stark, aber nicht in jedem Lauf fehlerfrei.
- oQ4e mit KV int8 und Budget 32k: 125/128 in 20,5 Minuten, RAM-Spitze 29 GB (KV bf16: 36 GB).
- 2×2, erster Lauf (6bit, Budget 16k): 128/128 in 23,8 Minuten. Das Denken in A wurde am Budget abgeschnitten, ohne Schaden. In C startete das Modell einen Unteragenten zum Testen (opencode-Werkzeug `task`), der nach 8,4 Minuten ohne Ergebnis endete, weil der Agent nichts ausführen darf. Dieses Werkzeug haben Modelle in 15 Aufgaben verschiedener Läufe benutzt.
- 2×2, zweiter Lauf (oQ4e, Budget 16k): 0/128. Das Denken in A wurde am Budget abgeschnitten, das danach geschriebene Spiel blockiert beim Start den Browser; alle Prüfungen brechen ab (Neubewertung bestätigt). Das Modell hat den Fehler in B bis D nicht bemerkt. Daraus entstand die Idee für Phase 4 mit Selbsttest.
- 2×2, dritter Lauf (6bit, Budget 16k, Wiederholung 2): 120/128 in 19,3 Minuten. Das Budget griff in A und C; Fehler nur in C und D. Erster 6bit-Lauf unter 128.
- 2×2, vierter Lauf (oQ4e, Budget 16k, Wiederholung 2): 128/128 in 8,0 Minuten mit 58k Tokens. Dieselbe Einstellung lieferte vorher 0 und 119 Punkte. Entscheidend war, dass das Modell kurz nachdachte (längster Denkblock 12,3k) und das Budget gar nicht erreichte.
- 2×2, fünfter Lauf (6bit, Budget 32k, Wiederholung 2): 39/128 in 9,1 Minuten. A bis C stürzten beim Start mit einem TypeError ab, in D behob das Modell den Fehler nebenbei.
- 2×2, sechster Lauf (oQ4e, Budget 32k, Wiederholung 2): 123/128 in 12,4 Minuten.
- 2×2, siebter Lauf (6bit, Budget 16k, Wiederholung 3): 111/128 in 17,1 Minuten. Das Budget griff in A und C, danach viele kleine Schritte und fehlende Funktionen in C und D.
- 2×2, achter Lauf (oQ4e, Budget 16k, Wiederholung 3): 122/128 in 12,8 Minuten.
- 2×2, neunter Lauf (6bit, Budget 32k, Wiederholung 3): 128/128 in 7,4 Minuten mit nur 46k Tokens, sparsamster Lauf bisher.
- `dealign/Qwen4-35B-A3B-UNCENSORED-MLX-6bit` lädt in Splash nicht: „missing source tensor … ple.conv1d.weight“. Das Modell ist laut Modellkarte für die Engine vMLX gebaut und benennt Tensoren anders. Nicht umgebaut, übersprungen.
- Feinschliff, erster Lauf (6bit, Budget 32k, ohne Unteragenten): 81/128 in 15,5 Minuten. Erster 6bit-Lauf, der das Budget von 32k erreichte; danach war die Tastatursteuerung kaputt, über alle vier Aufgaben.
- Feinschliff, zweiter Lauf (6bit, Budget 32k, Temperatur 0,6): 124/128 in 7,3 Minuten mit 63k Tokens, längster Denkblock 14k.
- Feinschliff, dritter Lauf (6bit, Budget 24k): 124/128 in 16,5 Minuten; in D wurde das Denken am Budget abgeschnitten, danach zähe Nacharbeit.
- `orcarouter/Qwen4-35B-A3B-abliterated-MLX-43GB` mit T14-Einstellung: 122/128 in 14,2 Minuten, RAM-Spitze 44 GB.
- `Chungulus/Qwen4-35B-A3B-Uncensored-MLX-MXFP4` mit T14-Einstellung: 43/128. In A zweimal das volle Budget gedacht, in C ein Syntaxfehler, der auch D lahmlegte. RAM-Spitze 65 GB.
- `Chungulus/Qwen4-35B-A3B-MLX-MXFP4` mit T14-Einstellung: 107/128 in 20,4 Minuten, 193k Tokens. Die Denkschleife vom Vormittag ist mit presence 1,0 weg, das Modell denkt aber sehr lange.
- oQ4e mit KV int8 und Budget 16k: 120/128 in 17,8 Minuten, RAM-Spitze 29 GB. Das Budget griff in drei von vier Aufgaben.
- oQ4e mit KV int8, presence 0,5 und Budget 16k: 127/128 in 10,7 Minuten, RAM-Spitze nur 26 GB.
- oQ4e mit KV bf16, presence 0,5 und Budget 16k: 120/128 in 15,9 Minuten.
- oQ4e mit KV bf16, presence 0,25 und Budget 16k: 128/128 in 8,7 Minuten, 75k Tokens.
- oQ4e mit Denkstufe high, presence 0,5, Budget 32k: 124/128 in 16,5 Minuten.
- `dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF` (Q8_0) in Splash mit T14-Einstellung: 116/128 in 6,6 Minuten, 47k Tokens; durchgehend fehlen Eingabe, Animation und Board-Darstellung.
- `dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF` (Q8_0), Wiederholung 2: 126/128 in 5,9 Minuten – schnellster Lauf mit mindestens 126 Punkten.
- Feinschliff, 6bit mit Temperatur 0,6, Wiederholung 2: 124/128 in 8,0 Minuten – zweimal 124 in 7–8 Minuten.
- oQ4e mit KV int8, presence 0,5, Budget 16k, Wiederholung 2: 19/128 – Absturz beim Start seit A (TypeError), bis D unbemerkt. Erster Lauf: 127.
- oQ4e mit presence 0,25, Budget 16k, Wiederholung 2: 120/128 in 28,1 Minuten (erster Lauf 128 in 8,7).
- 6bit mit Budget 24k, Wiederholung 2: 126/128 in 7,6 Minuten.
- `Chungulus/Qwen4-35B-A3B-Uncensored-MLX-6bit` mit T14-Einstellung: 126/128 in 11,4 Minuten, RAM-Spitze 46 GB.
- 6bit ohne Unteragenten, Wiederholung 2: 106/128 in 10,4 Minuten; Punkte- und Levelsystem fehlt von Anfang an.
- `dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF` (Q8_0), Wiederholung 3: 122/128 in 13,4 Minuten. Drei Läufe: 116, 126, 122.
- 6bit mit Temperatur 0,6, Wiederholung 3: 128/128 in 12,4 Minuten. Drei Läufe 124, 124, 128 – kein Ausreißer.
- oQ4e mit KV int8, presence 0,5, Budget 16k, Wiederholung 3: 116/128 in 7,8 Minuten. Drei Läufe: 127, 19, 116.
- oQ4e mit presence 0,25, Budget 16k, Wiederholung 3: 128/128 in 8,3 Minuten. Drei Läufe 128, 120, 128.
- 6bit mit Budget 24k, Wiederholung 3: 127/128 in 8,8 Minuten. Drei Läufe 124, 126, 127.
- 6bit ohne Unteragenten, Wiederholung 3: 120/128. Drei Läufe 81, 106, 120 – die Sperre hilft nicht.
- Phase 2b abgeschlossen am 06.12. um 1:07, Phase 4 (Browser-Werkzeug) gestartet.
- Phase 4, erster Lauf (6bit mit Browser-Werkzeug): 127/128 in 42,1 Minuten, 289k Tokens, 76 Werkzeugaufrufe. Das Modell testet sein Spiel gründlich (eigene Testfälle über `window.gameTest`), braucht dafür aber fünfmal so lange.
- Phase 4, zweiter Lauf (oQ4e mit Browser-Werkzeug): 127/128 in 38,6 Minuten, 48 Werkzeugaufrufe.
- Phase 4, dritter Lauf (dealignai Q8_0 mit Browser-Werkzeug): 124/128 in 32,6 Minuten, 83 Werkzeugaufrufe, RAM-Spitze 64 GB.
- Phase 4, vierter Lauf (6bit mit Browser-Werkzeug, Wiederholung 2): 128/128 in 101,6 Minuten – davon 61 Minuten Stillstand, weil opencode nach einer abgebrochenen Anfrage eine Stunde lang keine neue schickte. In B entdeckte das Modell über das Werkzeug einen eigenen TypeError und behob ihn.
- Phase 4, fünfter Lauf (oQ4e mit Browser-Werkzeug, Wiederholung 2): 127/128 in 21,2 Minuten, 35 Werkzeugaufrufe.
- Phase 4, sechster Lauf (dealignai Q8_0 mit Browser-Werkzeug, Wiederholung 2): 126/128 in 24,8 Minuten.
- Phase 4, siebter Lauf (6bit mit Browser-Werkzeug, Wiederholung 3): 124/128 in 46,3 Minuten, 87 Werkzeugaufrufe.
- Phase 4, achter Lauf (oQ4e mit Browser-Werkzeug, Wiederholung 3): 122/128 in 37 Minuten. Phase 4 damit beendet (die dritte dealignai-Wiederholung entfiel); alle 8 Läufe mit Werkzeug ohne Absturz, 122–128 Punkte, aber 21–46 Minuten. Danach Phase 5 gestartet (Inkling mit Werkzeug, Denken aus, Werkzeug-Obergrenze).
- Phase 5 als kurzer Antest umgestellt (je 1 Lauf, nur Aufgaben A+B; Inkling ans Ende). Erster Start scheiterte, weil Splash `--default-reasoning-effort` und `--reasoning-effort` nicht zusammen erlaubt (9 min verloren, korrigiert). Ergebnis Denken aus: 43/54 in 5,4 min – schneller, aber schlechter; in B rief das Modell 43-mal das Werkzeug ohne jeden Test auf.
- Phase 5, Obergrenze 12 (nur A+B): 47/54 in 4,6 min; die Grenze wurde nie erreicht (8 Aufrufe).
- Phase 5, Denk-Budget 4096 mit Werkzeug (nur A+B): 52/54 in 5,3 min – bester Antest. Danach Inkling mit Werkzeug (voller Lauf) und anschließend Budget 4096 mit Werkzeug über alle Aufgaben (2 Läufe, `tune_plan_phase5c.json`).
- Phase 5, Inkling-2-Mini mit Browser-Werkzeug: 121/128 in 34 Minuten (ohne Werkzeug 123 in 24 Minuten) – kaum Werkzeugnutzung, viel Grübeln in C.
- Phase 5, Budget 4096 mit Werkzeug, voller Lauf: 127/128 in 52,5 Minuten – Qualität gehalten, aber langsamer als mit 32k; 23-mal abgeschnitten, danach mehr kleine Schritte. Zweiter Lauf gestrichen; stattdessen ein sichtbares Werkzeug-Budget mit Countdown (10 Checks je Aufgabe, nach dem Prinzip der Claude-Task-Budgets).
- Phase 5, sichtbares Werkzeug-Budget mit Countdown (10 Checks je Aufgabe): 127/128 in 22,5 Minuten – halb so lang wie ohne Budget, Budget nie ausgeschöpft. Zwei Wiederholungen eingeplant.
- Denken aus mit Qwen-Sampling (A+B) abgebrochen: Endlosschleife aus 52 identischen Aufrufen, danach opencode-Hänger. Denken aus und opencode `steps` gestrichen; stattdessen drei Wiederholungen der Countdown-Variante.
- Countdown-Variante, Lauf 2: 123/128 in 21,0 Minuten, kein Absturz.
- Countdown-Variante, Lauf 3: 0/128. Im ersten Schritt von A dachte das Modell 30.218 Tokens und beendete die Antwort ohne Text und ohne Werkzeugaufruf; ohne Datei bricht der Bench ab. Unabhängig vom Werkzeug (das kam nie zum Einsatz).
- Countdown-Variante, Lauf 4: 119/128 in 11,7 Minuten; D endete mit einer leeren Antwort nach 16k Denk-Tokens (wie Lauf 3). Rezept oben ins README übernommen, mit Countdown als „noch nicht reif“.
- Countdown-Variante 2 (ohne „finish“) nach Lauf 1 abgebrochen: keine leere Antwort, aber nach 59 Minuten noch in D – langsamer als jede andere Werkzeug-Variante. Testreihe damit beendet. Auf der T7 gelöscht (auf Wunsch): `mlx-community/Qwen4-35B-A3B-4bit` und `unsloth/Qwen4-35B-A3B-GGUF`; die Standard-Tokenizer-Dateien wurden vorher gesichert.
- Zum Abschluss: echtes 8-Bit des Original-Qwen4 (`mlx-community/Qwen4-35B-A3B-8bit`) mit dem Grundrezept, Budget 24k, ohne Werkzeug: 126 · 126 · 124 in 8,1 · 5,6 · 4,6 Minuten, RAM-Spitze 43–45 GB. Ins Rezept im README übernommen.
- 8bit mit Browser-Werkzeug ohne Budget, Lauf 1: 126/128 in 19,8 Minuten (6bit gleiche Einstellung: 40–46 Minuten).
- 8bit mit Werkzeug und Countdown, Lauf 1: 127/128 in 24,2 Minuten, keine leere Antwort.
- 8bit mit Werkzeug ohne Budget, Lauf 2: 124/128 in 26,3 Minuten. Splash 1.7.6 unterstützt laut Programmdatei nur Qwen3.5/3.6/3.8, Qwen4 und Inkling-2 – kein Gemma 4.
- 8bit mit Werkzeug und Countdown, Lauf 2: 126/128, aber 104 Minuten wegen eines opencode-Hängers in C (≈75 min ohne Anfrage nach einer abgebrochenen Anfrage); Arbeitszeit ≈30 min.
- 8bit mit Werkzeug ohne Budget, Lauf 3: 128/128 in 37,1 Minuten (davon ≈18 min opencode-Hänger).
- 8bit-Reihe beendet (Countdown-Lauf 3 und die zusätzlichen Läufe ohne Werkzeug abgebrochen). README-Rezept: 8bit mit Werkzeug ohne Budget ist die neue verlässliche Variante.
- Aufschlüsselung nach Token-Art: Alle Läufe schreiben etwa gleich viel (27k bis 35k Tokens), der Unterschied in Dauer und Gesamt-Tokens liegt fast nur im Nachdenken. Daraus entstand der 2×2-Vergleich Quantisierung × Denk-Budget mit fester Seed-Liste (`10-testreihe-parametervariation.md`).
- Seit Lauf T7 wird der Speicher-Spitzenwert des Splash-Prozesses mitgeschrieben.

## Pannen und Korrekturen im Überblick

| Problem | Ursache | Lösung |
|---|---|---|
| Splash lässt sich nicht beenden | reagiert nur auf SIGINT, Prozess heißt `server.server` | `kill -INT`, Suchmuster angepasst |
| Datei wird abgeschnitten, Modell fängt neu an | Ausgabelimit 32k in opencode | `OPENCODE_EXPERIMENTAL_OUTPUT_TOKEN_MAX` erhöht |
| Müllreihen-Test schlägt fälschlich fehl | Zeilenbereichsfehler im Test | Test korrigiert, neu bewertet |
| Draft-Download hängt | Hugging-Face-Download blieb stehen | Download mit `curl` und Fortsetzen |
| Verfälschter Cloud-Lauf | Diagnose-Aufrufe in derselben Sitzung | Lauf verworfen, Ablauf in einem Prozess |
| Claude Code erzeugt 128k Tokens am Stück | Splash nutzt für die Anthropic-Schnittstelle Denkstufe high | `--reasoning-effort low`, presence 1,5, Denk-Budget 16k |
| MXFP4 und oQ4e laden nicht | fehlender Tokenizer bzw. fehlende Chat-Vorlage, Original verlangt eigenen Code | Standarddateien aus dem 4-Bit-Modell ergänzt |
| Lauf dauert 49 statt 10 Minuten | leere `write`-Aufrufe, opencode wartet je ~15 min | als Befund festgehalten (presence 1,5) |

## Grenzen der Aussagekraft

- Die meisten Einstellungen wurden **einmal** getestet. Qwen4 schwankt stark zwischen Läufen. Eine Einstellung gilt erst als gesichert, wenn sie mehrfach hintereinander gut abschneidet.
- Getestet wurde **eine** Aufgabenfamilie (ein Spiel in einer HTML-Datei) in deutscher Sprache.
- Die Agenten konnten ihren Code **nicht ausführen**. Mit Testmöglichkeit wären die Ergebnisse vermutlich besser.
- Zeitlimits wurden im Verlauf angepasst (siehe oben). Sie sind bei jedem Lauf angegeben.
- Cloud-Preise und -Anbieter gelten für den 04.12.2026.
