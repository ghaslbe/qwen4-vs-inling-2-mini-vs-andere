# Modelle

Alle Modelle mit genauem Namen. Die Tabellen unten stammen direkt aus LM Studio (`lms ls --json`), die Rohdaten liegen in `data/lmstudio/`.

Speicherort auf dem Rechner: externe SSD, `/Volumes/T7minimac/lm-studio-models/<Ersteller>/<Repository>/`. Der Ordnerpfad entspricht dem Hugging-Face-Repository.

## Die Modelle der Endrunden

### Lokal (Mac Studio M5 Max)

| Kurzname im Protokoll | Hugging-Face-Repository / Datei | Format | Quantisierung | Größe | Engine |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next IQ3_S | Datei `Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-*.gguf` (GSQ-RCO-Reihe von ISTA-DASLab, über die Strata-App geladen, Paket `iq3_s`) | GGUF | IQ3_S | ~78 GB | Strata |
| qwen3.8-flash-next-gsq-rco-coder IQ1_M | `ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF` (`Qwen3.8-Flash-Next-GSQ-RCO-IQ1_M-0000x-of-00002.gguf`) | GGUF | IQ1_M | 59,3 GB | LM Studio |
| Inkling-2-Mini 4bit | `mlx-community/Inkling-2-Mini-4bit` | MLX | 4 Bit | 17,3 GB | Splash, LM Studio |
| DFlash2-Draft für Inkling | `incoai/Inkling-2-Mini-DFlash2` | MLX | – | – | Splash |
| Qwen3.8-27B 4bit | `mlx-community/Qwen3.8-27B-4bit` (LM Studio: `qwen3.8-27b@4bit`) | MLX | 4 Bit | 16,1 GB | Splash, LM Studio |
| DFlash2-Draft für Qwen3.8-27B | `incoai/Qwen3.8-27B-DFlash2` | MLX | – | – | Splash |
| Ternary Bonsai 2.5 27B PQ2_0 | `prism-ml/Ternary-Bonsai-2.5-27B-GGUF` | GGUF | PQ2_0 | 7,25 GB | Splash |
| Tiel-Coder-35B | `peculiar-ragdoll/Tiel-Coder-35B-A3B-MLX-oQ4e-MTP` | MLX | oQ4e | 22,2 GB | LM Studio |
| Qwen4 4bit | `mlx-community/Qwen4-35B-A3B-4bit` | MLX | 4 Bit (affine) | 32,2 GB | oMLX, Splash |
| Qwen4 oQ4e | `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` | MLX | oQ4e, gemischt, Ø 4,8 Bit | 35,2 GB | Splash |
| Qwen4 oQ6e | `mlx-community/Qwen4-35B-A3B-oQ6e-mtp` | MLX | oQ6e, gemischt | 48,7 GB | Splash (128/128) |
| Qwen4 6bit | `mlx-community/Qwen4-35B-A3B-6bit` | MLX | 6 Bit | 46,1 GB | Splash (128/128) |
| Qwen4 8bit | `mlx-community/Qwen4-35B-A3B-8bit` | MLX | 8 Bit | 56 GB (auf der SSD) | Splash (126 · 126 · 124) |
| Qwen4 MXFP4 | `Chungulus/Qwen4-35B-A3B-MLX-MXFP4` | MLX | MXFP4 | 30,4 GB | Splash (ohne presence Denkschleife, mit T14-Einstellung 107/128) |
| Qwen4 abliterated MLX-43GB | `orcarouter/Qwen4-35B-A3B-abliterated-MLX-43GB` | MLX | gemischt (Basis 4 Bit, die meisten Tensoren 8 Bit, einige 6 und 5 Bit) | 43 GB | Splash (122/128) |
| Qwen4 Uncensored 6bit (dealign) | `dealign/Qwen4-35B-A3B-UNCENSORED-MLX-6bit` | MLX | 6 Bit (affine), N-Gramm-Tabelle in eigenen Dateien (`ple-*.safetensors`) | 47 GB | Splash: lädt nicht (für vMLX gebaut) |
| Qwen4 Uncensored 6bit (Chungulus) | `Chungulus/Qwen4-35B-A3B-Uncensored-MLX-6bit` | MLX | 6 Bit (affine), Modelltyp `qwen4_moe` | 45 GB | Splash (126/128) |
| Qwen4 Uncensored MXFP4 | `Chungulus/Qwen4-35B-A3B-Uncensored-MLX-MXFP4` | MLX | MXFP4 | 30,4 GB | Splash (43/128) |
| Qwen4 Uncensored Q8_0 (dealignai) | `dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF` (`Qwen4-35B-A3B-Q8_0.gguf`) | GGUF | Q8_0, kritische Tensoren BF16 | 59,4 GB | Splash (116/128) |
| Qwen4 Q6_K | `DevQuasar/Qwen.Qwen4-35B-A3B-GGUF` (`Qwen.Qwen4-35B-A3B.f16.gguf.Q6_K.gguf`) | GGUF | Q6_K | 51,5 GB | llama.cpp |
| Qwen4 abliterated Mix-33G | `orcarouter/Qwen4-35B-A3B-abliterated-GGUF` (`Qwen4-35B-A3B-abliterated-Mix-33G.gguf`) | GGUF | gemischt | 33,1 GB | llama.cpp, Splash |
| Qwen4 UD-Q4_K_XL | `unsloth/Qwen4-35B-A3B-GGUF` (`Qwen4-35B-A3B-UD-Q4_K_XL-0000x-of-00002.gguf`) | GGUF | UD-Q4_K_XL | 38,0 GB | llama.cpp (Denkschleife, abgebrochen) | – Dateien am 06.12. auf Wunsch gelöscht
| DFlash2-Draft für Qwen4 | `RadixArk/Qwen4-35B-A3B-Dflash2` | MLX | – | 0,79 GB | Splash |

Basismodell von Qwen4: `Qwen/Qwen4-35B-A3B` (Mixture-of-Experts, 35 Mrd. Parameter, 3 Mrd. aktiv, dazu 20 Mrd. N-Gramm-Einbettung und 2 Mrd. MTP-Modul). Architektur in LM Studio: `qwen4_moe` (MLX) bzw. `qwen4exp` (GGUF).

### Cloud (über OpenRouter, 04.12.2026)

| OpenRouter-Modell-ID | Preis Eingabe / Ausgabe je 1 Mio. Tokens | Hinweis |
|---|---|---|
| `anthropic/claude-sonnet-4.6` | 3 $ / 15 $ | Ausgabelimit 64.000 gesetzt |
| `anthropic/claude-sonnet-5` | 2 $ / 10 $ | |
| `openai/gpt-5.6-luna` | 0,20 $ / 1,20 $ | |
| `z-ai/glm-5.3-flash` | 0,15 $ / 0,50 $ | |
| `thinkingmachines/inkling-2-mini` | 0,06 $ / 0,24 $ | alle Anbieter liefern FP4/NVFP4; Denkstufe low |

Nicht getestet (bewusst ausgelassen): `anthropic/claude-opus-4.8`, `anthropic/claude-sonnet-5.5`.

### Anpassungen an Modellordnern

Mehrere MLX-Modelle verlangen laut Modellkarte `trust_remote_code` (eigener Python-Code für Tokenizer und Chat-Vorlage). Fremder Code wurde nicht ausgeführt. Stattdessen wurden die Standarddateien aus `mlx-community/Qwen4-35B-A3B-4bit` in den Modellordner kopiert:

| Modell | ergänzt | ersetzt (Original als `.orig` aufbewahrt) |
|---|---|---|
| `Chungulus/Qwen4-35B-A3B-MLX-MXFP4` | `tokenizer.json` | `tokenizer_config.json` |
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` | `tokenizer.json`, `chat_template.jinja` | `tokenizer_config.json` |
| `mlx-community/Qwen4-35B-A3B-oQ6e-mtp` | `tokenizer.json`, `chat_template.jinja` | `tokenizer_config.json` |
| `Chungulus/Qwen4-35B-A3B-Uncensored-MLX-MXFP4` | `tokenizer.json` | `tokenizer_config.json` |
| `dealign/Qwen4-35B-A3B-UNCENSORED-MLX-6bit` | `tokenizer.json` | – |
| `Chungulus/Qwen4-35B-A3B-Uncensored-MLX-6bit` | – | `tokenizer_config.json` |
