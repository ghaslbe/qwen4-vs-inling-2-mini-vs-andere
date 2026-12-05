# Hardware und Software

## Testrechner (hier laufen alle lokalen Modelle)

| | |
|---|---|
| Gerät | Mac Studio (`Mac17,14`) |
| Chip | Apple M5 Max, 18 Kerne (6 Super + 12 Performance), GPU mit 40 Kernen |
| Arbeitsspeicher | 128 GB |
| Betriebssystem | macOS 27.2 (Build 26B118) |
| Modellspeicher | externe SSD, `/Volumes/T7minimac/lm-studio-models` |
| Name im Protokoll | „M5 Max“, in Skripten `m5max.local` |

Auf dem Rechner lief während aller Tests ein weiteres Modell in LM Studio mit (`gemma-4-26b-a4b-it@mxfp4`, 14,6 GB). Es wurde nie entladen.

## Steuerrechner (hier laufen opencode und die Prüfungen)

| | |
|---|---|
| Chip | Apple M1 Max |
| Betriebssystem | macOS 26.5.1 |
| opencode | 1.19.6 |
| Node.js | v25.3.0 |
| Prüfungen | Playwright mit Chromium (headless) |

Der Steuerrechner spricht die Modelle über das lokale Netz an (OpenAI-kompatible Schnittstelle), die Cloud-Modelle über OpenRouter.

## Engines

| Engine | Version | Port | Verwendet für |
|---|---|---|---|
| LM Studio | 0.4.29+2 (MLX-Laufzeit `mlx-llm` 1.15.2, llama.cpp-Laufzeit) | 1234 | Stufe 1 (alle Modelle), Stufe 2 Runde 1 |
| Strata | App 0.2.23, Engine 0.1.72 (macos-arm64-metal) | 47832, später 8080 | Qwen3.8-Flash-Next IQ3_S |
| Splash | 1.7.5, ab 04.12. 1.7.6 (`splash-1.7.6-arm64-macos26`) | 8013 | Inkling-2-Mini, Qwen3.8-27B, Ternary Bonsai, Qwen4 (MLX und GGUF), jeweils mit DFlash2-Draft |
| llama.cpp | b12974 (`1.1.0-dev`, Commit 72a780e6a) | 8014 (nur lokal, per SSH-Tunnel) | Qwen4 GGUF |
| oMLX | 0.8.5 | 8000 | Qwen4 4bit am Veröffentlichungstag |
| OpenRouter | – | – | Cloud-Modelle |

Startbefehle und alle Einstellungen: `08-engines-und-einstellungen.md`.
