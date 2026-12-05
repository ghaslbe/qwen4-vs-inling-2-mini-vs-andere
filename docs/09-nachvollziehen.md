# Nachvollziehen und selbst testen

## Was liegt wo

| Ordner | Inhalt |
|---|---|
| `docs/` | Protokoll, Modelle, Tests, Ergebnisse, Erkenntnisse |
| `scripts/stufe1/` | Testlauf für alle LM-Studio-Modelle (`bench.py`), Basisprüfung (`test_game.mjs`), Auftrag (`prompt.txt`) |
| `scripts/stufe2/` | Testlauf A bis D (`bench2.py`), Logikprüfung (`test_logic.mjs`), Aufträge (`prompt-a.txt` bis `prompt-d.txt`, `prompt-fix.txt`), Cloud-Ablauf (`stepwise.py`), Tuning (`tune_run.py`, `tune_series*.sh`), Testreihe mit Parametervariationen (`tune_matrix.py`, `tune_plan_phase2.json`), Auswertung (`make_r5_md.py`, `live_tps.py`) |
| `data/stufe1/` | Ergebnisse Stufe 1 (`results.jsonl`), Screenshot-Übersicht |
| `data/stufe2/` | Ergebnisse Stufe 2 (`results.jsonl`, `results-ext.jsonl`), Runde 4 (`results-r4.jsonl`), Runde 5 und Tuning (`results-r5.jsonl`) |
| `data/lmstudio/` | Modelllisten aus LM Studio (`lms ls --json`) an drei Zeitpunkten, Listen der verschobenen Modelle |
| `runs/` | je Lauf: die erzeugten Spiele (`index-a.html` … `work/index.html`), das vollständige opencode-Ereignisprotokoll (`events-*.jsonl`) und die opencode-Konfiguration |
| `logs/` | Konsolenausgaben der Testläufe |

Entfernt wurden nur: API-Schlüssel, Benutzername und Netzadresse des Testrechners (ersetzt durch `REDACTED`, `USER`, `m5max.local`).

## Ein vorhandenes Ergebnis nachprüfen

Jedes erzeugte Spiel lässt sich ohne Modell neu bewerten:

```
npm install playwright && npx playwright install chromium
cp runs/runs-r5/<lauf>/r5/work/index.html /tmp/spiel/index.html

node scripts/stufe1/test_game.mjs /tmp/spiel/index.html                 # 11 Basisprüfungen
node scripts/stufe2/test_logic.mjs /tmp/spiel/index.html                # Aufgabe A: 15 Logikprüfungen
node scripts/stufe2/test_logic.mjs /tmp/spiel/index.html --followup     # Stand B: 17
node scripts/stufe2/test_logic.mjs /tmp/spiel/index.html --hard         # Stand C: 22
node scripts/stufe2/test_logic.mjs /tmp/spiel/index.html --hard2        # Stand D: 30
```

Die Ausgabe ist JSON mit `passed`, `total` und dem Ergebnis jeder einzelnen Prüfung. Punkte = Logikprüfungen + Basisprüfungen.

Spiel ansehen: `index.html` im Browser öffnen.

## Einen Lauf selbst durchführen

Voraussetzungen: opencode, Node.js mit Playwright, ein OpenAI-kompatibler Modellserver.

```
cd scripts/stufe2
BENCH_SERIES=r5 BENCH_URL=http://<server>:<port>/v1 BENCH_MODEL_ID=<modell-id> \
BENCH_EFFORT=low BENCH_CTX=131072 BENCH_OUT=65536 \
BENCH_TA=1800 BENCH_TB=1200 BENCH_TC=21600 BENCH_TD=21600 \
python3 -u bench2.py 5 <engine>/<bezeichnung>
```

- Ergebnis: eine Zeile in `results-r5.jsonl`, Laufordner unter `runs-r5/`.
- `bench2.py` importiert Hilfsfunktionen aus `bench.py` (Stufe 1); die Ordnerstruktur im Repository ist dafür umsortiert, im Original liegt `bench.py` eine Ebene über `stage2/`.
- Übersicht neu erzeugen: `python3 make_r5_md.py`.
- Cloud-Modell mit Kostenerfassung: `stepwise.py` (Aufruf im Kopf der Datei und in `08-engines-und-einstellungen.md`).

## Aufbau eines Ergebniseintrags

```
{"model": "splash/…", "status": "ok", "ts": "…", "effort": "low",
 "a": {"wall_s": …, "steps": …, "tokens": …, "peak": …, "tools": {…},
       "test": {"score": "26/26", "pct": 100, "logic": {"checks": {…}}, "basic": {"checks": {…}}}},
 "b": {…}, "c": {…}, "d": {…},
 "tune": {"model": "…", "desc": "…", "splash_args": "…", "ctx": …, "out": …},   // nur Tuning-Läufe
 "cost_total": …}                                                              // nur Cloud-Läufe
```

`status`: `ok`, `no_file` (kein Spiel entstanden), `load_failed`, `timeout`.
