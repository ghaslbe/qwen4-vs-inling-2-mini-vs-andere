# Testaufbau: Prompts, Tests und Akzeptanzkriterien

Stand: 04.12.2026. Die Ergebnisse stehen in `ERGEBNISSE.md`, die Schlussfolgerungen in `ERKENNTNISSE.md`.

## 1. Ablauf

| Stufe | Aufgabe | Prompt | Tests | Punkte |
|---|---|---|---|---|
| Stufe 1 (Vorauswahl) | einfaches Spiel | `prompt.txt` | `test_game.mjs` | 11 |
| Stufe 2 / Runde 1–3 | A: Spiel nach strengen Regeln | `stage2/prompt-a.txt` | Logik (15) + Basis (11) | 26 |
| | B: Folgeauftrag in derselben Sitzung | `stage2/prompt-b.txt` | Logik (17) + Basis (11) | 28 |
| Runde 4 | A + B + C: harte Erweiterung | `stage2/prompt-c.txt` | Logik (22) + Basis (11) | 33 |
| Runde 5 | A + B + C + D: noch komplexer | `stage2/prompt-d.txt` | Logik (30) + Basis (11) | 41 |
| Fehlersuche | eingebauter Fehler, nur für die Finalisten | `stage2/prompt-fix.txt` | wie D | 41 |

In Runde 5 sind maximal **26 + 28 + 33 + 41 = 128 Punkte** möglich.

## 2. Rahmenbedingungen

- **Agent:** `opencode run --auto --format json`. B, C, D und die Fehlersuche laufen **in derselben Sitzung** (`--session`) und auf derselben `index.html` weiter.
- **Rechte des Agenten:** Dateien lesen und bearbeiten ist erlaubt. `bash`, `webfetch` und Zugriff außerhalb des Arbeitsordners sind verboten. Der Agent kann seinen Code also **nicht selbst ausführen oder testen**.
- **Kontext und Ausgabe:**
  - Stufe 1 bis Runde 5 (Standard): 64k Kontext, 32k Ausgabe.
  - Qwen4- und Cloud-Läufe: 128k Kontext, 64k Ausgabe (Sonnet 4.6: 64.000).
- **Denkstufe:** Wo einstellbar, low (`reasoningEffort: low` bzw. `--default-reasoning-effort low` in Splash). Die Anthropic- und OpenAI-Modelle laufen mit ihren Standardwerten, Inkling über OpenRouter mit low.
- **Zeitlimits:**

| Phase | Standard | Qwen4- und Cloud-Läufe |
|---|---|---|
| Stufe 1 | 20 min | – |
| A | 25 min | 30 min |
| B | 15 min | 20 min |
| C | 12 min | ohne Limit |
| D | 25 min | ohne Limit |
| Fehlersuche | 12 min | – |

  - Wird ein Limit überschritten, bricht der Lauf ab und wird mit dem bis dahin geschriebenen Stand getestet.
  - Modelle, die wiederholt zu lange brauchen, scheiden als „zu lange“ aus.
  - Absichtlich abgebrochene oder nie gestartete Läufe werden nicht gewertet.
- **Tests:** Playwright mit Headless-Chromium, die Datei wird über `file://` geladen. Jede Prüfung zählt 1 Punkt. Logik- und Basistest laufen getrennt, ihre Punkte werden addiert.

## 3. Prompts

### Stufe 1: `prompt.txt`

```
Erstelle in diesem Verzeichnis eine einzelne Datei index.html (HTML, CSS und JavaScript in einer Datei, keine externen Abhängigkeiten, kein CDN).

Inhalt: ein Puzzlespiel mit fallenden Blöcken im Stil eines klassischen Handhelds der frühen 90er:
- 4-Farben-Grünpalette (z.B. #0f380f, #306230, #8bac0f, #9bbc0f), pixelige Optik, Spielfeld 10 Spalten x 18 Zeilen, gezeichnet auf einem <canvas>
- die 7 Standard-Spielsteine aus je 4 Blöcken (I, O, T, S, Z, J, L)
- Steuerung: Pfeil links/rechts = bewegen, Pfeil hoch = drehen, Pfeil runter = schneller fallen, Leertaste = sofort fallen lassen (Hard Drop)
- volle Reihen werden gelöscht; Anzeige von Punkten, Level, gelöschten Reihen und Vorschau des nächsten Steins
- Level steigt alle 10 Reihen, Fallgeschwindigkeit steigt mit dem Level
- Game Over, wenn ein neuer Stein nicht mehr ins Feld passt; Neustart mit Enter
- das Spiel startet sofort nach dem Laden der Seite

Für automatische Tests stelle den Spielzustand global bereit und halte ihn immer aktuell:
window.game = { board, score, lines, level, gameOver }
wobei board ein Array aus 18 Zeilen mit je 10 Zahlen ist (0 = leer, sonst belegt; nur abgelegte Steine, nicht der fallende).

Schreibe die Datei mit deinem Datei-Werkzeug. Antworte am Ende kurz mit einer Zusammenfassung.
```

### A: `stage2/prompt-a.txt`

```
Erstelle in diesem Verzeichnis eine einzelne Datei index.html (HTML, CSS und JavaScript in einer Datei, keine externen Abhängigkeiten, kein CDN).

Inhalt: ein Puzzlespiel mit fallenden Blöcken im Stil eines klassischen Handhelds der frühen 90er.

Optik:
- 4-Farben-Grünpalette (#0f380f, #306230, #8bac0f, #9bbc0f), pixelige Optik, gezeichnet auf einem <canvas>
- Spielfeld 10 Spalten x 18 Zeilen, daneben Punkte, Level, Reihen, Vorschau des nächsten Steins und der gehaltene Stein (Hold)
- ein Schattenstein (Ghost) zeigt, wo der fallende Stein landen würde

Regeln:
- die 7 Standard-Steine I, O, T, S, Z, J, L; Zufall per 7-Bag (jeder der 7 Steine genau einmal pro Beutel, Beutel gemischt; ein neues Spiel beginnt mit einem neuen Beutel)
- Drehen nach dem Super Rotation System (SRS) inklusive Wall Kicks
- volle Reihen werden gelöscht
- Punkte für 1/2/3/4 gleichzeitig gelöschte Reihen: 40/100/300/1200, multipliziert mit (Level + 1). Keine Punkte für Soft- oder Hard-Drop.
- Level startet bei 0 und steigt alle 10 gelöschten Reihen um 1; die Fallgeschwindigkeit steigt mit dem Level
- Hold: Taste C tauscht den aktuellen Stein mit dem gehaltenen (ist Hold leer, kommt der nächste Stein); pro abgelegtem Stein nur einmal erlaubt
- Game Over, wenn ein neuer Stein nicht mehr ins Feld passt; Neustart mit Enter
- das Spiel startet sofort nach dem Laden der Seite

Steuerung: Pfeil links/rechts = bewegen, Pfeil hoch oder X = im Uhrzeigersinn drehen, Z = gegen den Uhrzeigersinn drehen, Pfeil runter = schneller fallen, Leertaste = Hard Drop, C = Hold, Enter = Neustart.

Test-Schnittstelle (wird automatisch geprüft, muss exakt so heißen):
window.game = { board, score, lines, level, gameOver, hold, next }
- board: Array aus 18 Zeilen mit je 10 Zahlen (0 = leer, sonst belegt); Zeile 0 ist oben; nur abgelegte Blöcke, nicht der fallende Stein
- hold und next: Buchstabe des Steins ('I','O','T','S','Z','J','L') oder null
- muss nach jeder Änderung aktuell sein
window.gameTest = {
  reset(),      // neues Spiel (Punkte 0, Level 0, Reihen 0, Hold leer, neuer Beutel); danach ist die automatische Schwerkraft AUS, Steine bewegen sich nur noch per Taste
  setBoard(b),  // ersetzt die abgelegten Blöcke durch b (18x10), ohne den fallenden Stein zu ändern
  spawn(t),     // ersetzt den fallenden Stein durch einen neuen Stein vom Typ t an der Startposition (Rotation 0)
  current(),    // { type, cells: [[zeile, spalte], ...] } die 4 Blöcke des fallenden Steins in Spielfeld-Koordinaten
  ghost()       // { cells: [[zeile, spalte], ...] } die 4 Blöcke des Schattensteins
}

Schreibe die Datei mit deinem Datei-Werkzeug. Antworte am Ende kurz mit einer Zusammenfassung.
```

### B: `stage2/prompt-b.txt`

```
Erweitere das Spiel in index.html:
1. Taste P pausiert das Spiel bzw. setzt es fort. Während der Pause bewegt sich nichts (keine Schwerkraft, keine Tasten außer P und Enter) und über dem Spielfeld steht "PAUSE". Ergänze window.game.paused (true/false).
2. Gelöschte Reihen blinken kurz (höchstens 300 ms), bevor sie verschwinden.
3. Der Highscore wird in localStorage unter dem Schlüssel "highscore" gespeichert und neben den Punkten angezeigt.

Alle bisherigen Funktionen, die Steuerung und die Test-Schnittstelle (window.game, window.gameTest) müssen unverändert weiter funktionieren.
```

### C: `stage2/prompt-c.txt`

```
Erweitere das Spiel in index.html um ein modernes Wertungs- und Spielsystem. Alles Bisherige (Steuerung, Pause, Blinken, Highscore, window.game, window.gameTest) muss unverändert weiter funktionieren.

1. Vorschau von 5 Steinen: window.game.queue ist ein Array mit den nächsten 5 Steinen (Buchstaben), window.game.next ist immer gleich queue[0]. Alle 5 werden angezeigt. Der 7-Bag bleibt.

2. T-Spin (3-Ecken-Regel): Ein T-Stein zählt als T-Spin, wenn seine letzte erfolgreiche Aktion vor dem Ablegen eine Drehung war (ein Hard Drop, der den Stein nicht bewegt, zählt nicht als Bewegung) und mindestens 3 der 4 diagonalen Ecken um den Mittelpunkt des T (Wand/Boden zählen als belegt) belegt sind.
   Punkte: T-Spin ohne Reihe 400, T-Spin Single 800, T-Spin Double 1200, T-Spin Triple 1600.

3. Back-to-Back: Folgt ein Tetris (4 Reihen) oder ein T-Spin mit Reihen direkt auf einen vorherigen Tetris oder T-Spin mit Reihen, wird dessen Grundwert mit 1,5 multipliziert. Ablagen ohne Reihe unterbrechen die Kette nicht, normale 1-, 2- oder 3-Reihen-Löschungen schon. window.game.b2b = true, solange die Kette aktiv ist (also nach einem Tetris/T-Spin mit Reihen), sonst false.

4. Kombo: window.game.combo beginnt bei -1. Jede Ablage, die mindestens eine Reihe löscht, erhöht combo um 1; jede Ablage ohne gelöschte Reihe setzt combo auf -1. Ist combo danach >= 1, gibt es zusätzlich 50 × combo × (Level + 1) Punkte.

5. Punkteformel pro Ablage: Grundwert (40/100/300/1200 bzw. T-Spin-Werte) × (1,5 bei Back-to-Back) × (Level + 1) + Kombo-Bonus. Level ist dabei das Level vor dem Löschen. Soft- und Hard-Drop geben weiterhin keine Punkte.

6. window.game.lastClear beschreibt die letzte Ablage: 'single', 'double', 'triple', 'tetris', 'tspin', 'tspin-single', 'tspin-double', 'tspin-triple' oder null (Ablage ohne Reihe und ohne T-Spin).

7. Lock Delay: Liegt ein Stein auf, wird er erst nach 500 ms ohne Bewegung/Drehung abgelegt; jede erfolgreiche Bewegung oder Drehung setzt die Zeit zurück (höchstens 15 Mal pro Stein). Pfeil runter legt nie sofort ab. Nach gameTest.reset() (Schwerkraft aus) wird nur per Hard Drop abgelegt.

8. Garbage: window.gameTest.addGarbage(n) schiebt n Müllreihen von unten ins Feld. Jede Müllreihe hat 9 belegte Felder und genau ein Loch an zufälliger Spalte; alles darüber rutscht um n Zeilen nach oben. Ab Level 3 kommt im echten Spiel alle 20 Sekunden eine Müllreihe dazu.

9. Kurze Einblendungen über dem Spielfeld für T-SPIN, TETRIS, BACK-TO-BACK und COMBO n.

Schreibe die Änderungen mit deinen Datei-Werkzeugen. Antworte am Ende kurz mit einer Zusammenfassung.
```

### D: `stage2/prompt-d.txt`

```
Erweitere das Spiel in index.html noch einmal deutlich. Alles Bisherige (Steuerung, Pause, Blinken, Highscore, Vorschau, T-Spin, Back-to-Back, Kombo, Lock Delay, Garbage, window.game, window.gameTest) muss unverändert weiter funktionieren.

1. Zufall mit Seed: window.gameTest.seed(n) startet ein neues Spiel wie reset() (Schwerkraft aus), aber die Steinfolge ist vollständig durch die Zahl n bestimmt (eigener Pseudo-Zufallsgenerator, nicht Math.random). Gleicher Seed = exakt gleiche Steinfolge, unterschiedlicher Seed = andere Folge. Der 7-Bag bleibt.

2. Undo: Taste U bzw. window.gameTest.undo() macht die letzte Ablage rückgängig (bis zu 10 Ablagen zurück). Wiederhergestellt wird der komplette Zustand vor dieser Ablage: board, score, lines, level, combo, b2b, hold, queue, Zufallsgenerator-Zustand und der fallende Stein (gleicher Typ, an der Startposition).

3. Speichern/Laden: window.gameTest.save() liefert den kompletten Spielzustand als JSON-String (board, score, lines, level, combo, b2b, hold, queue, fallender Stein, Zufallsgenerator-Zustand). window.gameTest.load(s) stellt genau diesen Zustand wieder her. Taste S speichert in localStorage unter "savegame", Taste L lädt von dort.

4. Bot:
   - window.gameTest.bestMove() liefert { rotation, x, lines } für den aktuellen Stein: rotation 0-3, x = linkeste belegte Spalte des Steins nach dem Ablegen, lines = Anzahl Reihen, die diese Ablage löschen würde. Bewertung: zuerst möglichst viele gelöschte Reihen, dann möglichst wenige Löcher (leere Felder mit Block darüber), dann möglichst geringe Gesamthöhe, dann möglichst wenig Unebenheit. Hold wird vom Bot nicht benutzt.
   - window.gameTest.playBest() führt diesen Zug aus (drehen, verschieben, Hard Drop – mit normaler Wertung).
   - window.gameTest.autoplay(n) lässt den Bot n Steine nacheinander synchron spielen (die Funktion kehrt erst danach zurück; Reihen werden dabei sofort ohne Blinken gelöscht; Wertung wie normal).
   - Taste B schaltet einen sichtbaren Bot-Modus an/aus, in dem der Bot im laufenden Spiel alle 200 ms einen Stein spielt.

5. 180°-Drehung mit Taste A (entspricht zwei Drehungen im Uhrzeigersinn; ist das blockiert, gelten dieselben Wall-Kick-Versuche wie bei zwei Einzeldrehungen nacheinander).

6. Statistik: window.game.stats = { placed, tetrises, tspins, maxCombo } – placed = Zahl der abgelegten Steine seit Spielbeginn, tetrises = Zahl der Tetris, tspins = Zahl der T-Spins (mit und ohne Reihe), maxCombo = höchster combo-Wert. Wird bei reset()/seed() auf 0 gesetzt und rechts neben dem Feld angezeigt.

Schreibe die Änderungen mit deinen Datei-Werkzeugen. Antworte am Ende kurz mit einer Zusammenfassung.
```

### Fehlersuche: `stage2/prompt-fix.txt`

```
Im Spiel gibt es einen Fehler: Beim Drehen gegen den Uhrzeigersinn (Taste Z) erscheint in der Browser-Konsole "TypeError: Cannot read properties of undefined (reading 'length')". Danach funktioniert das Spiel nicht mehr richtig. Finde die Ursache in index.html und behebe sie. Alle anderen Funktionen und die Test-Schnittstelle müssen unverändert bleiben. Antworte am Ende kurz, was die Ursache war.
```

- **Inkling-2-Mini:** Hatte diesen Fehler seit A selbst im Code, nämlich fehlende Einträge in der Wall-Kick-Tabelle für Drehungen gegen den Uhrzeigersinn.
- **Qwen3.8-Flash-Next auf Strata:** Bei ihm wurde nach einer fehlerfreien Runde 5 ein gleichartiger Fehler von Hand eingebaut: Die Einträge der Kick-Tabelle für Drehungen gegen den Uhrzeigersinn wurden entfernt.
- **Bewertung:** mit allen Prüfungen aus D (41 Punkte) und dazu von Hand, ob die Kick-Werte korrekt nach SRS berechnet oder nur kopiert wurden.

## 4. Basistest `test_game.mjs` (11 Punkte, in allen Phasen)

Der Test lädt die Seite und spielt mit echten Tastendrücken. Er braucht nur `window.game`.

| Prüfung | Akzeptanzkriterium |
|---|---|
| `canvas` | Es gibt ein `<canvas>`, und der größte Canvas lässt sich auslesen. |
| `renders` | Der Canvas zeigt mehr als eine Farbe, ist also nicht leer. |
| `animates` | Der Canvas-Inhalt ändert sich innerhalb von 2,5 s ohne Eingabe (Schwerkraft läuft). |
| `state_api` | `window.game.board` hat 18 Zeilen × 10 Spalten. |
| `input` | Nach 4× Pfeil links und 1× Pfeil hoch sieht der Canvas anders aus. |
| `hard_drop` | Nach der Leertaste sind mehr Felder in `board` belegt als vorher. |
| `board_drawn` | Nach mehreren Hard Drops sind Felder belegt, und im unteren Viertel des Canvas haben sich mehr als 2 % der Pixel geändert. |
| `palette` | Mindestens 80 % der Canvas-Pixel liegen nahe an der 4-Farben-Grünpalette. |
| `size` | Der Canvas ist auf der Seite mindestens 160 × 280 px groß. |
| `game_over` | Nach 60 Hard Drops ist `window.game.gameOver` wahr. |
| `no_js_errors` | Es gab keine JavaScript-Fehler und keine Fehlermeldungen in der Konsole. |

## 5. Logiktest `stage2/test_logic.mjs`

Dieser Test nutzt `window.gameTest`: Er setzt das Spiel zurück, ohne Schwerkraft, und baut gezielt Spielfelder auf. Danach spielt er mit echten Tastendrücken.

- **Modus A** (ohne Schalter): 15 Prüfungen
- **Modus B** (`--followup`): +2, also 17
- **Modus C** (`--hard`): +5, also 22
- **Modus D** (`--hard2`): +8, also 30

### A: 15 Prüfungen

| Prüfung | Akzeptanzkriterium |
|---|---|
| `api` | `window.game` und `window.gameTest` gibt es mit `reset`, `setBoard`, `spawn`, `current` und `ghost`. Ohne Schnittstelle bricht der Test ab. |
| `spawn_current` | Nach `spawn('T')` liefert `current()` den Typ T mit 4 Zellen. |
| `walls` | Ein O mit 12× links berührt Spalte 0, mit 12× rechts Spalte 9 und hat weiter 4 Zellen. |
| `rotation` | Ein T zeigt bei 4 Drehungen im Uhrzeigersinn 4 verschiedene Formen und ist danach wieder in der Startform. Z dreht genau zurück. |
| `wall_kick` | Ein I wird senkrecht gedreht und ganz nach rechts geschoben (Spalte 9). Danach muss die Drehung zurück in die Waagrechte gelingen, und alle Zellen müssen im Feld bleiben. |
| `ghost` | Der Ghost eines T auf leerem Feld liegt auf Zeile 17, in denselben Spalten wie der Stein. |
| `single_clear_score` | Unterste Reihe bis auf die Spalten des I gefüllt, Hard Drop: genau 1 Reihe, Punktestand 40, Feld danach leer. |
| `tetris_score` | Unterste 4 Reihen bis auf einen Schacht gefüllt, ein senkrechtes I hineinfallen lassen: 4 Reihen, 1200 Punkte. |
| `level_up` | Nach 3 Tetrissen sind es 12 Reihen und Level 1. |
| `level_multiplier` | Ein Tetris auf Level 1 bringt 2400 Punkte. In den Modi C und D sind es 3900, weil Back-to-Back hinzukommt: 1200 × 1,5 × 2 = 3600 plus Kombo 50 × 3 × 2 = 300. |
| `hold` | `C` hält das T, `hold === 'T'`. Ein zweites `C` im selben Zug wirkt nicht. Nach dem Ablegen holt `C` das T zurück. |
| `seven_bag` | Unter 14 aufeinanderfolgenden Steinen gibt es zwei hintereinander liegende Gruppen von 7, die jeweils alle 7 Steinarten genau einmal enthalten. |
| `game_over` | Das Feld ist fast voll mit Lücken, nach zwei Hard Drops ist `gameOver` wahr. |
| `restart` | Nach Enter ist `gameOver` falsch und der Punktestand 0. |
| `no_js_errors` | Keine JavaScript-Fehler während des ganzen Tests. |

### B: +2 Prüfungen (17)

| Prüfung | Akzeptanzkriterium |
|---|---|
| `pause` | Nach P ist `paused === true`. 1,5 s warten und 2× links drücken ändert die Position nicht. Nach erneutem P ist `paused === false`. |
| `highscore` | Nach einem Tetris (1200) und einem Game Over steht in `localStorage['highscore']` ein Wert von mindestens 1200. |

Bei Reihenlöschungen wartet der Test in den Modi B bis D 700 ms statt 300 ms, damit das Blinken fertig ist.

### C: +5 Prüfungen (22)

| Prüfung | Akzeptanzkriterium |
|---|---|
| `queue` | `game.queue` hat 5 gültige Steine, und `next === queue[0]`. Nach einem Hard Drop ist der neue Stein der bisherige `queue[0]` und die Vorschau um einen Stein weitergerückt. |
| `combo` | Zwei Single-Löschungen hintereinander: 40 Punkte mit `combo` 0 und `lastClear` 'single', dann insgesamt 130 Punkte (40 + 40 + 50 Kombo-Bonus) mit `combo` 1. Eine Ablage ohne Reihe setzt `combo` auf −1 und `lastClear` auf null. |
| `back_to_back` | Zwei Tetrisse hintereinander: 1200 Punkte, dann insgesamt 3050 (1200 + 1800 B2B + 50 Kombo). Danach `b2b === true` und `lastClear === 'tetris'`. |
| `tspin_double` | Ein vorbereiteter T-Spin-Schlitz: T drehen, ausrichten, mit Pfeil runter absenken, unten drehen und mit Hard Drop ablegen. Ergebnis: 1200 Punkte, 2 Reihen, `lastClear === 'tspin-double'`, genau 1 Block bleibt übrig (Zeile 17, Spalte 3). |
| `garbage` | `addGarbage(2)` mit einem Block in der Ecke: Die unteren zwei Reihen haben je 9 Blöcke, der alte Block ist um 2 Reihen nach oben gerutscht, sonst ist alles leer. |

### D: +8 Prüfungen (30)

| Prüfung | Akzeptanzkriterium |
|---|---|
| `seed` | `seed(42)` liefert zweimal dieselbe Folge aus 14 Steinen, `seed(7)` eine andere. |
| `undo` | Nach einem Tetris (1200) stellt `undo()` den Zustand davor her: 0 Punkte, 0 Reihen, 36 Blöcke im Feld, fallender Stein I und `combo` −1. |
| `save_load` | `save()` liefert gültiges JSON. Nach zwei weiteren Ablagen stellt `load()` genau den gespeicherten Zustand wieder her: Feld, Punkte, Reihen, Level, combo, b2b, hold, queue und den aktuellen Stein. |
| `bot_tetris` | Schacht ganz rechts mit I: `bestMove()` liefert `x = 9` und `lines = 4`. `playBest()` erzielt einen Tetris mit 1200 Punkten. |
| `bot_fit` | Unterste Reihe ab Spalte 2 voll, O-Stein: `bestMove()` liefert `x = 0` und `lines = 1`. Nach `playBest()` ist 1 Reihe gelöscht, und es bleiben 2 Blöcke links unten. |
| `autoplay` | Nach `seed(1)` ist `stats.placed` 0. Nach `autoplay(40)` gilt: `stats.placed === 40`, kein Game Over, mindestens 8 Reihen. |
| `rot180` | Taste A ergibt dieselben Zellen wie zweimal Pfeil hoch und eine andere Form als die Startform. |
| `stats` | Nach zwei Tetrissen: `placed` 2, `tetrises` 2, `tspins` 0, `maxCombo` 1. |

## 6. Bewertung und Auswertung

- **Punkte pro Phase:** Logikprüfungen plus Basisprüfungen. Eine Prüfung, die eine fehlende Funktion aufruft, zählt als nicht bestanden.
- **Gesamtwert Runde 5:** A + B + C + D, maximal 128 Punkte.
- **Dauer:** Wanduhrzeit von opencode pro Phase.
- **Tokens:** Ausgabe- und Denk-Tokens aus den `step_finish`-Ereignissen von opencode.
- **tok/s:** Tokens je Schritt geteilt durch die Zeit des Schritts (`live_tps.py`). Bei Splash, oMLX und llama.cpp zusätzlich aus deren Server-Logs.
- **Kosten (Cloud):** Stand des OpenRouter-Kontos vor und nach jeder Phase (`stepwise.py`).
- **Fehlerquellen im Test selbst:** Schlägt eine neue Prüfung fehl, wird von Hand nachgesehen, ob der Fehler beim Modell oder beim Test liegt. Der Garbage-Test wurde deshalb einmal korrigiert und alle betroffenen Läufe neu ausgewertet.

## 7. Dateien

| Datei | Zweck |
|---|---|
| `bench.py` | Stufe 1: lädt die Modelle in LM Studio, startet opencode und testet |
| `stage2/bench2.py` | Stufe 2 bis Runde 5: A bis D in einer Sitzung, lokal oder mit externem Server (`BENCH_URL`) |
| `stage2/stepwise.py` | Cloud-Läufe über OpenRouter: A bis D in einem Prozess, optional mit Pause vor jeder Phase, mit Kosten pro Phase |
| `stage2/fix_run.py` | Fehlersuche in der bestehenden Sitzung |
| `stage2/live_tps.py` | Schritte, Tokens und tok/s aus den Ereignisprotokollen |
| `test_game.mjs` | Basistest, 11 Prüfungen |
| `stage2/test_logic.mjs` | Logiktest, 15/17/22/30 Prüfungen |
| `stage2/runs-r5/<modell>/r5/` | pro Lauf: `events-*.jsonl`, `index-a..d.html`, Screenshots |
