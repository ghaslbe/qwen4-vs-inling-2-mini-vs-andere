# Lokale LLMs als Programmier-Agent: Benchmark auf einem Mac Studio M5 Max

> Mehr Content: [www.guentherhaslbeck.de](https://www.guentherhaslbeck.de)

Lokale und Cloud-Sprachmodelle bauen als Agent (opencode) ein Fallblock-Spiel im Gameboy-Stil, in vier aufeinander aufbauenden Aufgaben. Jedes Ergebnis wird automatisch im Browser geprüft. Dieses Repository enthält das vollständige Protokoll: Aufgaben, Prüfungen, Skripte, alle Einstellungen, alle Rohdaten und jedes erzeugte Spiel.

Zeitraum: 02.–06.12.2026. Testrechner: Mac Studio, Apple M5 Max, 128 GB.

## Bitte vorab lesen

- **Das ist ein privater Test, keine wissenschaftliche Untersuchung.** Die Zahlen sind nicht statistisch abgesichert, die meisten Einstellungen liefen nur einmal, und es gibt nur eine Aufgabenfamilie.
- **Die Modelle wurden anfangs danach ausgewählt, was am schnellsten heruntergeladen war**, nicht nach einem System. Welche Quantisierung oder welcher Ersteller getestet wurde, ist deshalb teilweise Zufall.
- **Die Tests werden von Claude Code orchestriert und überwacht**, dem KI-Agenten von Anthropic. Claude Code hat die Testskripte und Prüfungen geschrieben, startet die Läufe, wertet sie aus und hat auch dieses Protokoll verfasst. Die Richtung (welche Modelle, welche Fragen) gibt ein Mensch vor. Zur Einordnung: Unter den getesteten Cloud-Modellen sind auch Claude-Modelle von Anthropic.
- Die Ergebnisse zeigen, was auf diesem einen Rechner mit diesen Einstellungen passiert ist. Wer daraus allgemeine Aussagen ableitet, sollte selbst nachtesten.

## Das beste Rezept (Stand 06.12.2026)

**Modell und Engine:** `mlx-community/Qwen4-35B-A3B-8bit` (56 GB Dateien) oder `mlx-community/Qwen4-35B-A3B-6bit` (43 GB) auf Splash 1.7.6 mit dem DFlash2-Draft `RadixArk/Qwen4-35B-A3B-Dflash2`, Agent opencode 1.19.6.

**Grundeinstellungen (gelten für alle Varianten unten):**

```
--default-reasoning-effort low        # Denkstufe low; "high" führt in Denkschleifen, "none" in Wiederholungsschleifen
--kv-format bf16 --cached-states exact
--sampling-default presence_penalty=1.0
--thinking-token-budget 32768         # 24k–32k; 16k und vor allem 4k schneiden zu viel ab
--max-context 131072
--draft-model <DFlash2-Draft>
```

Unteragenten in opencode erlaubt lassen (sperren kostete Punkte).

**Drei Varianten, je nach Ziel:**

| Ziel | Variante | Läufe (Punkte von 128) | Dauer je Lauf | RAM-Spitze Modellprozess |
|---|---|---|---|---|
| **schnell und gleichmäßig** | **8bit**, ohne Werkzeug, Denk-Budget 24k | **126 · 126 · 124** | **5–8 min** | 43–45 GB |
| schnell | 6bit, ohne Werkzeug, Denk-Budget 24k | 127 · 124 · 126 | 8–17 min | 35–39 GB |
| **verlässlich** | **8bit** mit Browser-Werkzeug, ohne Budget | 126 · 124 · **128** | 20–26 min Arbeitszeit (+ gelegentlich opencode-Hänger) | 53–56 GB |
| verlässlich, langsamer | 6bit mit Browser-Werkzeug, ohne Budget | 127 · 128 · 124 | 40–46 min | 51–60 GB |
| **Kompromiss, aber noch nicht reif** | 6bit mit Browser-Werkzeug und **sichtbarem Budget** (10 Checks je Aufgabe, Countdown in jeder Antwort) | 127 · 123 · **0** · **119** | 12–23 min | 31–41 GB |

- **8bit** war in drei Läufen die gleichmäßigste und schnellste Einstellung ohne Werkzeug und braucht trotz größerer Datei kaum mehr RAM als 6bit (Splash lässt die N-Gramm-Tabelle auf der SSD). Mit Werkzeug testet 8bit sparsamer als 6bit (13–48 Checks statt 52–87) und ist etwa doppelt so schnell; ein sichtbares Budget (Countdown) bringt bei 8bit nichts (127 · 126). In zwei von fünf 8bit-Werkzeug-Läufen blieb opencode nach einer abgebrochenen Anfrage 18 bzw. 75 Minuten stehen – ein Fehler von opencode, nicht des Modells.
- **Ohne Werkzeug** liegt das Risiko in Spielen, die beim Start abstürzen, ohne dass das Modell es merkt (Ausreißer auf 39, 19, 0 Punkte bei verwandten Einstellungen).
- **Das Browser-Werkzeug** (ein eigener, schlanker MCP-Server: Seite öffnen, Tasten drücken, JavaScript-Ausdruck auswerten, ohne Shell und Netz) beseitigt genau diese Abstürze: 8 Läufe ohne einen einzigen. Dafür testen die Modelle ohne Grenze sehr ausgiebig (50–170 Schritte) und brauchen drei- bis sechsmal so lange.
- **Das sichtbare Budget** (nach dem Prinzip der Task-Budgets bei Claude-Modellen: das Modell kennt die Grenze vorher und sieht einen Countdown, statt hart abgeschnitten zu werden) halbiert die Zeit bei gleicher Qualität. **Aber:** In 2 von 4 Läufen beendete das Modell einmal eine Aufgabe nach langem Nachdenken mit einer **leeren Antwort** (ohne Text, ohne Werkzeugaufruf). In 75 durchsuchten Läufen kam das sonst nur bei Denkstufe high vor. Ohne die Aufforderung „finish once the important things are verified“ in der Werkzeugbeschreibung gab es zwar keine leere Antwort mehr, der Lauf dauerte aber über 59 Minuten (abgebrochen) – die Formulierung schwankt zwischen „schnell, aber gelegentlich leer“ und „gründlich, aber langsam“. Ein Agent, der bei leerer Antwort nachhakt, würde diesen Fehler abfangen; opencode tut das nicht.

**Unzensierte Alternative:** `Chungulus/Qwen4-35B-A3B-Uncensored-MLX-6bit` mit denselben Einstellungen (126 Punkte in 11,4 min, ein Lauf) oder `dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF` Q8_0 (126 · 116 · 122).
**Wenig RAM:** `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`, presence 0,25, Denk-Budget 16k (128 · 120 · 128, ≈ 13 min).

**Nicht empfehlenswert:** MXFP4-Quantisierungen, Denkstufe high, Denken ganz aus, kurze Denk-Budgets (4k), Unteragenten sperren.

Details: [docs/10, Testreihe mit Parametervariation](docs/10-testreihe-parametervariation.md).

## Ergebnis Runde 5 (A+B+C+D, maximal 128 Punkte)

Die **vollständige, laufend aktualisierte Rangliste aller Läufe** (Modell, Engine, Punkte, Dauer, Tokens, tok/s, Preis) steht in [`docs/06-runde5-alle-laeufe.md`](docs/06-runde5-alle-laeufe.md#gesamttabelle), dort auch die gescheiterten Läufe und die Streuung je Einstellung. Hier eine Auswahl:

| Modell | Engine | Punkte | Dauer | Tokens | Preis |
|---|---|---|---|---|---|
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`, presence 1,0, Denk-Budget 16k | Splash 1.7.6 | **128** (andere Läufe: 0, 119, 122) | 8,0 min | 58k | M5 Max |
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`, presence 1,0, Denk-Budget 32k | Splash 1.7.6 | **128** (Wiederholung: 122) | 13,7 min (38,1) | 129k (149k) | M5 Max |
| `mlx-community/Qwen4-35B-A3B-6bit`, presence 1,0, Denk-Budget 32k | Splash 1.7.6 | **128** (Wiederholungen: 39 mit Absturz in A–C, 128) | 7,4 min (9,1 / 7,4) | 71k (63k / 46k) | M5 Max |
| `mlx-community/Qwen4-35B-A3B-6bit`, presence 1,0, Denk-Budget 16k | Splash 1.7.6 | **128** (Wiederholungen: 120, 111) | 23,8 min (19,3 / 17,1) | 106k (115k / 128k) | M5 Max |
| `mlx-community/Qwen4-35B-A3B-oQ6e-mtp`, presence 1,0, Denk-Budget 32k | Splash 1.7.6 | **128** | 14,7 min | 123k | M5 Max |
| Qwen3.8-Flash-Next IQ3_S | Strata | 127 | 41,4 min | 184k | M5 Max |
| `thinkingmachines/inkling-2-mini` | OpenRouter | 126 | 5,8 min | 85k | 0,07 $ |
| Qwen4 Q6_K (`DevQuasar/Qwen.Qwen4-35B-A3B-GGUF`) | llama.cpp b12974 | 126 | 49,3 min | 174k | M5 Max |
| Qwen4 abliterated (`orcarouter/Qwen4-35B-A3B-abliterated-GGUF`), KV bf16, presence 1,0 | Splash 1.7.6 | 126 | 5,6 min | 48k | M5 Max |
| Qwen4 abliterated MLX (`orcarouter/Qwen4-35B-A3B-abliterated-MLX-43GB`), presence 1,0, Denk-Budget 32k | Splash 1.7.6 | 122 | 14,2 min | 107k | M5 Max |
| `mlx-community/Qwen4-35B-A3B-6bit`, presence 1,0, Denk-Budget 24k | Splash 1.7.6 | **127** (weitere Läufe: 124, 126) | 8,8 min (16,5 / 7,6) | 61k (133k / 58k) | M5 Max |
| `mlx-community/Qwen4-35B-A3B-6bit`, presence 1,0, **Temperatur 0,6**, Denk-Budget 32k | Splash 1.7.6 | **128** (weitere Läufe: 124, 124) | 12,4 min (7,3 / 8,0) | 99k (63k / 62k) | M5 Max |
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`, presence 0,25, Denk-Budget 16k | Splash 1.7.6 | **128** (Wiederholungen: 120, 128) | 8,7 min (28,1 / 8,3) | 75k (188k / 70k) | M5 Max |
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`, KV int8, presence 0,5, Denk-Budget 16k | Splash 1.7.6 | **127** (Wiederholungen: 19 mit Absturz beim Start, 116) | 10,7 min | 102k | M5 Max |
| Qwen4 Uncensored Q8_0 (`dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF`), presence 1,0, Denk-Budget 32k | Splash 1.7.6 | **126** (weitere Läufe: 116, 122) | **5,9 min** (6,6 / 13,4) | 56k (47k / 106k) | M5 Max |
| Qwen4 Uncensored 6bit (`Chungulus/Qwen4-35B-A3B-Uncensored-MLX-6bit`), presence 1,0, Denk-Budget 32k | Splash 1.7.6 | **126** | 11,4 min | 60k | M5 Max |
| Qwen4 MXFP4 (`Chungulus/Qwen4-35B-A3B-MLX-MXFP4`), presence 1,0, Denk-Budget 32k | Splash 1.7.6 | 107 | 20,4 min | 193k | M5 Max |
| Qwen4 Uncensored MXFP4 (`Chungulus/Qwen4-35B-A3B-Uncensored-MLX-MXFP4`), presence 1,0, Denk-Budget 32k | Splash 1.7.6 | 43 | 19,3 min | 130k | M5 Max |
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`, presence 1,0, KV int8 | Splash 1.7.6 | 126 | 6,5 min | 66k | M5 Max |
| `anthropic/claude-sonnet-5` | OpenRouter | 125 | 68,7 min | 368k | 6,30 $ |
| `z-ai/glm-5.3-flash` | OpenRouter | 124 | 19,9 min | 124k | 0,27 $ |
| `mlx-community/Inkling-2-Mini-4bit`, KV bf16 | Splash 1.7.6 | 123 | 24,0 min | 195k | M5 Max |
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`, presence 0,5 | Splash 1.7.6 | 123 | 4,2 min | 51k | M5 Max |
| `openai/gpt-5.6-luna` | OpenRouter | 116 | 10,0 min | 33k | 0,10 $ |
| `anthropic/claude-sonnet-4.6` | OpenRouter | 97 | 11,4 min | 47k | 2,04 $ |
| `mlx-community/Qwen4-35B-A3B-4bit` | oMLX 0.8.5 | 95 | 85,1 min | 572k | M5 Max |

„M5 Max“ = lokal gerechnet. Die meisten Zeilen sind Einzelläufe, siehe Abschnitt „Grenzen“ im Protokoll.

Alle Modellnamen vollständig mit Link zu Hugging Face bzw. OpenRouter: [docs/06, Abschnitt „Modelle: Kurzname → vollständiger Name“](docs/06-runde5-alle-laeufe.md#modelle-kurzname--vollständiger-name).

## Die wichtigsten Erkenntnisse

1. **Die Engine zählt so viel wie das Modell.** Dasselbe Qwen4 kam je nach Engine auf 95, 117 oder 126 Punkte.
2. **Die Denkstufe ist der wichtigste Regler.** Standard- oder hohe Denkstufe führt lokal oft in Denkschleifen.
3. **Qwen4 auf MLX braucht eine Wiederholungsstrafe und genug Denkraum.** Ohne `presence_penalty` endete jeder Lauf in einer Schleife. Mit presence 1,0 und Denk-Budget 32k erreichten oQ4e, oQ6e und 6bit alle 128/128, in 7 bis 15 Minuten.
3a. **Mit genug Denkraum ist 6bit am schnellsten, mit wenig Denkraum verlieren alle.** Im kontrollierten Vergleich (6bit/oQ4e × Denk-Budget 16k/32k, je 3–4 Läufe) lieferte 6bit mit 32k zweimal 128 Punkte in 7,4 Minuten, oQ4e mit 32k war gleichmäßiger (122–128), aber fast doppelt so langsam. Budget 16k schnitt das Denken fast immer ab und machte beide langsamer und fehleranfälliger. Details: [docs/10](docs/10-testreihe-parametervariation.md#ergebnis-des-2×2).
4. **Die Genauigkeit des Kontextspeichers (KV-Cache) kann 13 Punkte ausmachen** (Inkling-2-Mini: int8 110, bf16 123).
5. **Ein einzelner Lauf sagt wenig.** Dieselbe Einstellung lieferte einmal 117 Punkte und einmal kein Spiel.
6. **Kleine Cloud-Modelle sind sehr günstig und sehr gut:** 126 Punkte für 0,07 $.
7. **Selbsttest im Browser beseitigt das Hauptproblem.** Mit einem Browser-Werkzeug gab es in 8 vollen Läufen keinen Absturz mehr, die Modelle fanden und behoben eigene Fehler. Der Preis: drei- bis sechsmal so lange, weil sie ohne Grenze Test um Test schreiben. Inkling-2-Mini nutzte das Werkzeug kaum und profitierte nicht.
8. **Abschneiden hilft nicht, Ansagen schon.** Ein hartes Denk-Budget von 4k sparte keine Zeit (52 statt 42 min, das Modell arbeitete in mehr, kleineren Schritten weiter). Ein vorher angekündigtes Werkzeug-Budget mit Countdown halbierte die Zeit, das Modell plante seine Tests und hörte von selbst auf – zeigte aber in 2 von 4 Läufen leere Antworten nach langem Nachdenken.
9. **Denken ganz aus ist für Qwen4 als Agent untauglich**, auch mit den von Qwen empfohlenen Sampling-Werten: Das Modell wiederholt dann denselben Werkzeugaufruf dutzendfach.

## Dokumente

| Datei | Inhalt |
|---|---|
| [`docs/01-hardware-und-software.md`](docs/01-hardware-und-software.md) | Rechner, Engines, Versionen |
| [`docs/02-modelle.md`](docs/02-modelle.md) | alle Modelle mit genauem Namen, Daten aus LM Studio |
| [`docs/03-vorgehen-protokoll.md`](docs/03-vorgehen-protokoll.md) | was wann getestet wurde, Entscheidungen, Pannen, Grenzen |
| [`docs/04-tests-und-prompts.md`](docs/04-tests-und-prompts.md) | Aufgaben im Wortlaut und alle Prüfkriterien |
| [`docs/05-ergebnisse-stufe1-bis-runde5.md`](docs/05-ergebnisse-stufe1-bis-runde5.md) | Ergebnisse Stufe 1, Stufe 2, Runde 4, Runde 5, Fehlersuche (Stand 03.12.) |
| [`docs/06-runde5-alle-laeufe.md`](docs/06-runde5-alle-laeufe.md) | alle Läufe der Runde 5 inkl. Qwen4, Cloud und Tuning (laufend aktualisiert) |
| [`docs/07-erkenntnisse-stufe1-bis-runde5.md`](docs/07-erkenntnisse-stufe1-bis-runde5.md) | Erkenntnisse im Detail (Stand 03.12.) |
| [`docs/08-engines-und-einstellungen.md`](docs/08-engines-und-einstellungen.md) | Startbefehle und Optionen aller Engines |
| [`docs/09-nachvollziehen.md`](docs/09-nachvollziehen.md) | Aufbau des Repositorys, Ergebnisse nachprüfen, selbst testen |
| [`docs/10-testreihe-parametervariation.md`](docs/10-testreihe-parametervariation.md) | Methode und Plan der Testreihe mit Parametervariationen, Mitmachen |

Daten: `data/`, Skripte und Tests: `scripts/`, erzeugte Spiele und Ereignisprotokolle: `runs/`, Konsolenausgaben: `logs/`.

## Hinweise

- Sprache der Aufträge und Dokumente: Deutsch.
- Entfernt wurden nur API-Schlüssel, Benutzername und Netzadresse (`REDACTED`, `USER`, `m5max.local`).
- In älteren Dokumenten (05, 07) steht der Stand vom 03.12.; spätere Läufe haben einzelne Aussagen überholt, maßgeblich ist dann Dokument 06.

## Wie viel RAM bräuchte ein Mac dafür? (Schätzung)

Annahmen: Es gäbe den Mac in jeder RAM-Größe in 1-GB-Schritten, immer mit M5 Max und derselben Speichergeschwindigkeit wie im Testrechner (laut Apple bis zu **614 GB/s** Speicherbandbreite mit 40-Kern-GPU, 460 GB/s mit 32-Kern-GPU). Das Tempo (tok/s) bliebe dann wie gemessen.

Rechnung: **Speicher des Modellprozesses + 8 GB für macOS, opencode und Browser + 10 % Reserve**, aufgerundet. Aufgeführt sind nur Kombinationen, die noch im Rennen sind (ab etwa 123 Punkten).

| Modell | Engine | Kontext | Speicher Modellprozess | RAM gesamt nötig | Grundlage |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next IQ3_S | Strata | 64k | 10,4 GB (Engine 9,4 + Zusatzprozess 1,0) | **≈ 21 GB** | gemessen (Spitzenwert); 78 GB Modelldateien bleiben auf der SSD |
| `mlx-community/Inkling-2-Mini-4bit` | Splash + DFlash2 | 64k | 21,3 GB | **≈ 33 GB** | gemessen |
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`, KV int8 | Splash + DFlash2 | 128k | 29 GB | **≈ 41 GB** | gemessen (Spitzenwert, 125/128 in diesem Lauf) |
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` | Splash + DFlash2 | 128k | 36 GB | **≈ 48 GB** | gemessen (Spitzenwert über einen ganzen Lauf, KV bf16); im Normalbetrieb 24 GB |
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` (KV int8, presence 0,5) | Splash + DFlash2 | 128k | 26 GB | **≈ 37 GB** | gemessen (Spitzenwert eines Laufs, 127 Punkte) |
| `mlx-community/Qwen4-35B-A3B-6bit` | Splash + DFlash2 | 128k | 36–43 GB | **≈ 48–56 GB** | gemessen (Spitzenwert je Lauf, drei Läufe, KV bf16) |
| `mlx-community/Qwen4-35B-A3B-oQ6e-mtp` | Splash + DFlash2 | 128k | 41 GB | **≈ 54 GB** | gemessen (Spitzenwert über einen ganzen Lauf, KV bf16) |
| Qwen4 abliterated Mix-33G (`orcarouter/Qwen4-35B-A3B-abliterated-GGUF`) | Splash + DFlash2 | 128k | 27 GB | **≈ 39 GB** | gemessen (Spitzenwert über einen ganzen Lauf, KV bf16) |
| `orcarouter/Qwen4-35B-A3B-abliterated-MLX-43GB` | Splash + DFlash2 | 128k | 44 GB | **≈ 57 GB** | gemessen (Spitzenwert eines Laufs, KV bf16) |
| `Chungulus/Qwen4-35B-A3B-Uncensored-MLX-MXFP4` | Splash + DFlash2 | 128k | 65 GB | **≈ 80 GB** | gemessen (Spitzenwert eines Laufs, KV bf16; auffällig hoch für 30 GB Gewichte) |
| `dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF` (Q8_0) | Splash + DFlash2 | 128k | 44–47 GB | **≈ 58–60 GB** | gemessen (Spitzenwert je Lauf, drei Läufe, KV bf16) |
| `Chungulus/Qwen4-35B-A3B-Uncensored-MLX-6bit` | Splash + DFlash2 | 128k | 46 GB | **≈ 59 GB** | gemessen (Spitzenwert eines Laufs, KV bf16) |
| Qwen4 abliterated Mix-33G | llama.cpp | 128k | ≈ 37 GB | **≈ 50 GB** | geschätzt: Datei 33,1 GB vollständig im Speicher + Kontext |
| Qwen4 Q6_K (`DevQuasar/Qwen.Qwen4-35B-A3B-GGUF`) | llama.cpp | 128k | ≈ 56 GB | **≈ 71 GB** | geschätzt: Datei 51,5 GB vollständig im Speicher + Kontext |

Was man dazu wissen muss:

- **Splash und Strata lassen große Teile des Modells auf der SSD** (N-Gramm-Tabelle bzw. selten gebrauchte Experten) und lesen nur, was gerade gebraucht wird. Deshalb liegt der Bedarf weit unter der Dateigröße. Dafür muss die SSD schnell sein; im Test lagen die Modelle auf einer externen SSD.
- **Splash legt zusätzlich bis zu 32 GB Zwischenspeicher auf der SSD an** (kein RAM).
- **Mit knappem RAM wurde nichts getestet.** Der Testrechner hat 128 GB, macOS nutzt freien Speicher als Dateicache. Ob die Engines bei genau der genannten Größe gleich schnell bleiben, ist offen, vor allem bei Strata.
- **Der Kontext kostet Speicher.** Die Werte gelten für die angegebene Kontextgröße; ein kleinerer Kontext spart einige GB, ein genauer KV-Cache (bf16 statt int8) kostet etwas mehr.
- Ab jetzt wird der Spitzenwert des Speichers bei jedem Tuning-Lauf mitgeschrieben (Spalte „RAM Spitze“ in [`docs/06-runde5-alle-laeufe.md`](docs/06-runde5-alle-laeufe.md)). Die Schätzwerte werden dann durch Messwerte ersetzt.

Quellen zur Speicherbandbreite: [Apple Newsroom](https://apple.com/newsroom/2026/03/apple-debuts-m5-pro-and-m5-max-to-supercharge-the-most-demanding-pro-workflows/), [Notebookcheck M5 Max 40-Core GPU](https://www.notebookcheck.net/Apple-M5-Max-40-Core-GPU-Benchmarks-and-Specs.1245824.0.html).
