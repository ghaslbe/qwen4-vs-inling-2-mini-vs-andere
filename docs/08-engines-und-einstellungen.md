# Engines und Einstellungen

Alle Startbefehle, wie sie verwendet wurden. `m5max.local` steht für den Testrechner, `USER` für das Benutzerkonto.

## opencode (auf dem Steuerrechner)

Aufruf je Aufgabe:

```
opencode run --auto --format json --dir work -m bench/m [--session <id>] "<Prompt>"
```

Konfiguration je Lauf (liegt bereinigt in jedem Laufordner als `opencode-bench.json`):

```json
{
  "permission": { "bash": "deny", "webfetch": "deny", "external_directory": "deny", "edit": "allow" },
  "provider": { "bench": {
    "npm": "@ai-sdk/openai-compatible",
    "options": { "baseURL": "http://m5max.local:8013/v1" },
    "models": { "m": {
      "id": "mlx-community/Qwen4-35B-A3B-oQ4e-mtp",
      "limit": { "context": 131072, "output": 65536 },
      "options": { "reasoningEffort": "low" }
    } }
  } }
}
```

- Ausgabelimit über 32k: Umgebungsvariable `OPENCODE_EXPERIMENTAL_OUTPUT_TOKEN_MAX`.
- Steuerung des Tests über Umgebungsvariablen von `bench2.py`: `BENCH_URL`, `BENCH_MODEL_ID`, `BENCH_EFFORT`, `BENCH_CTX`, `BENCH_OUT`, `BENCH_TA/TB/TC/TD` (Zeitlimits in Sekunden), `BENCH_SERIES`, `BENCH_KEY_FILE`.

## LM Studio 0.4.29

- Schnittstelle auf Port 1234. Laden und Entladen über `/api/v1/models/load` und `/unload`, Kontext 65.536.
- Vor jedem Test alle Modelle entladen, außer `gemma-4-26b-a4b-it@mxfp4`.

## Strata (App 0.2.23, Engine 0.1.72)

- Modell: Paket `iq3_s` (Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S), in der App gestartet.
- Schnittstelle `http://m5max.local:47832/v1`, Modell-ID `iq3_s`. Denkstufe: Standard der Engine.

## Splash 1.7.5 / 1.7.6

Grundform:

```
cd ~/splash-176/splash-1.7.6-arm64-macos26
python/bin/python3 -m install.launcher serve \
  --model <HF-ID> --model-dir <Ordner oder .gguf> --draft-model <DFlash2-Draft> \
  --default-reasoning-effort low \
  --host 0.0.0.0 --port 8013 --max-context 131072 --language-only --no-webui
```

Beenden nur mit `kill -INT` auf den Prozess `server.server`.

| Option | Bedeutung | Verwendet |
|---|---|---|
| `--default-reasoning-effort low/high` | Denkstufe für Chat- und Responses-Schnittstelle | immer |
| `--reasoning-effort low` | erzwingt die Denkstufe für alle Anfragen, auch `/v1/messages` (Claude Code) | Claude-Code-Betrieb |
| `--kv-format bf16` | Kontextspeicher in voller Genauigkeit (Standard: int8) | Inkling-Nachtest, Tuning |
| `--cached-states exact` | gespeicherte Zustände unverändert (Standard: int8) | zusammen mit `--kv-format bf16` |
| `--sampling-default presence_penalty=X` | Standardwert für die Wiederholungsstrafe | Tuning: 0 / 0,5 / 1,0 / 1,5 |
| `--thinking-token-budget N` | Obergrenze für Denk-Tokens je Antwort | Tuning: 16384 / 32768 |
| `--max-context N` | Kontextgröße | 65536 (Inkling), 131072 (Qwen4), 262144 (Qwen4 high) |
| `--draft-model` | DFlash2-Draft für spekulatives Dekodieren | immer |

Die genauen Argumente jedes Tuning-Laufs stehen in der Tuning-Tabelle in `06-runde5-alle-laeufe.md` und im Feld `tune.splash_args` in `data/stufe2/results-r5.jsonl`.

## llama.cpp b12974

```
./llama-server -m <Datei.gguf> --alias <name> --host 127.0.0.1 --port 8014 \
  -c 131072 -ngl 999 -fa on --jinja -np 1
```

Der Server lauscht nur lokal. Der Steuerrechner greift per SSH-Tunnel zu (`ssh -N -L 8014:127.0.0.1:8014 USER@m5max.local`). Denkstufe über opencode: `reasoningEffort: low`.

## oMLX 0.8.5

- App mit Schnittstelle `http://m5max.local:8000/v1`, Modell `mlx-community/Qwen4-35B-A3B-4bit`, Denkstufe low, Kontext 128k, Ausgabe 64k.

## OpenRouter

- Schnittstelle `https://openrouter.ai/api/v1`, Schlüssel in einer lokalen Datei (nicht im Repository).
- Kosten je Aufgabe: Verbrauch des Schlüssels vor und nach der Aufgabe (`/api/v1/key`), mit 20 s Wartezeit.

## Claude Code mit lokalem Qwen4 (Nebenprodukt)

Splash bietet die Anthropic-Schnittstelle `/v1/messages`. Damit läuft Claude Code gegen das lokale Modell:

```
ANTHROPIC_BASE_URL=http://m5max.local:8013
ANTHROPIC_MODEL=mlx-community/Qwen4-35B-A3B-4bit
CLAUDE_CODE_MAX_OUTPUT_TOKENS=32000
```

Wichtig: `--default-reasoning-effort` wirkt hier nicht. Ohne `--reasoning-effort low` antwortet Qwen4 mit Denkstufe high und läuft in eine Schleife bis zum Ausgabelimit von 128.000 Tokens. Verwendete Server-Einstellung: `--reasoning-effort low --sampling-default presence_penalty=1.5 --thinking-token-budget 16384`.
