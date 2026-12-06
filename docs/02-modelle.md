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


## Alle Qwen4-Dateien auf dem Rechner (LM Studio `lms ls --json`, 05.12.2026)

| Hugging-Face-Pfad (Ordner in LM Studio) | LM-Studio-Schlüssel | Ersteller | Architektur | Parameter | Quant. | Format | GB | max. Kontext | Hinweis |
|---|---|---|---|---|---|---|---|---|---|
| `Chungulus/Qwen4-35B-A3B-MLX-MXFP4` | `qwen4-35b-a3b-mlx` | Chungulus | qwen4_moe | 35B | MXFP4 | safetensors | 30.4 | 1048576 |  |
| `Chungulus/Qwen4-35B-A3B-Uncensored-MLX-MXFP4` | `qwen4-35b-a3b-uncensored-mlx` | Chungulus | qwen4_moe | 35B | MXFP4 | safetensors | 30.4 | 1048576 |  |
| `DevQuasar/Qwen.Qwen4-35B-A3B-GGUF/Qwen.Qwen4-35B-A3B.f16.gguf.Q6_K.gguf` | `qwen.qwen4-35b-a3b` | DevQuasar | qwen4exp | 35B-A3B | Q6_K | gguf | 51.5 | 1048576 |  |
| `mlx-community/Qwen4-35B-A3B-4bit` | `qwen4-35b-a3b@4bit` | mlx-community | qwen4_moe | 35B | 4bit | safetensors | 32.2 | 1048576 |  |
| `mlx-community/Qwen4-35B-A3B-6bit` | `qwen4-35b-a3b@6bit` | mlx-community | qwen4_moe | 35B | 6bit | safetensors | 46.1 | 1048576 |  |
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` | `qwen4-35b-a3b-oq4e-mtp` | mlx-community | qwen4_moe | 35B | 4bit | safetensors | 35.2 | 1048576 |  |
| `mlx-community/Qwen4-35B-A3B-oQ6e-mtp` | `qwen4-35b-a3b-oq6e-mtp` | mlx-community | qwen4_moe | 35B | 6bit | safetensors | 48.7 | 1048576 |  |
| `orcarouter/Qwen4-35B-A3B-abliterated-GGUF/Qwen4-35B-A3B-abliterated-Mix-33G.gguf` | `qwen4-35b-a3b-abliterated` | orcarouter | qwen4exp | 256x23B |  | gguf | 33.1 | 1048576 |  |
| `unsloth/Qwen4-35B-A3B-GGUF/Qwen4-35B-A3B-UD-Q4_K_XL-00001-of-00002.gguf` | `unsloth/qwen4-35b-a3b` | unsloth | qwen4exp | 256x23B | Q4_K_XL | gguf | 38.0 | 1048576 |  |

## Vollständige LM-Studio-Modellliste zu Beginn (03.12.2026, 106 Einträge)

Spalte „Stufe 1“: Ergebnis des einfachen Tests (bestandene Prüfungen von 11), „–“ = nicht getestet (kein Sprachmodell für Code, Ladefehler oder Embedding/OCR).

| Hugging-Face-Pfad (Ordner in LM Studio) | LM-Studio-Schlüssel | Ersteller | Architektur | Parameter | Quant. | Format | GB | max. Kontext | Stufe 1 |
|---|---|---|---|---|---|---|---|---|---|
| `ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit` | `gemma-4-26b-a4b-it-qat-uncensored-heretic-mlx-vlm` | ailexleon | gemma4 | 26B | 4bit | safetensors | 15.4 | 262144 | – |
| `alexgusevski/GLM-4.6V-Flash-q6-mlx` | `alexgusevski/glm-4.6v-flash-mlx` | alexgusevski | glm4v |  | 6bit | safetensors | 9.4 | 131072 | – |
| `AtomicChat/Inkling-2-Mini-Uncensored-GGUF/Inkling-2-Mini-Uncensored-AD-Q4_K.gguf` | `inkling-2-mini-uncensored` | AtomicChat | inkling2_loop | 128x1.8B | Q4_K | gguf | 17.2 | 1048576 | no_file |
| `bartowski/DeepSeek-R1-Distill-Llama-70B-GGUF/DeepSeek-R1-Distill-Llama-70B-IQ2_XXS.gguf` | `deepseek-r1-distill-llama-70b` | bartowski | llama | 70B | IQ2_XXS | gguf | 19.1 | 131072 | – |
| `c4tdr0ut/grok-oss-Q6_K-GGUF/grok-oss-q6_k.gguf` | `grok-oss` | c4tdr0ut | llama | 12B | Q6_K | gguf | 10.1 | 131072 | – |
| `CompendiumLabs/bge-m3-gguf/bge-m3-f16.gguf` | `text-embedding-bge-m3` | CompendiumLabs | bert | 567M | F16 | gguf | 1.2 | 8192 | – |
| `csolares2/Qwythos-9B-v2-MLX-oQ8` | `qwythos-9b-v2-mlx-oq8` | csolares2 | qwen3_5 | 9B | 8bit | safetensors | 10.4 | 1048576 | – |
| `DavidAU/OpenAi-GPT-oss-20b-LIGHT-uncensored-NEO-Imatrix-gguf/OpenAI-20B-MAO-uncensored-NEO-Q5_1.gguf` | `openai-gpt-oss-20b-light-uncensored-neo-imatrix` | DavidAU | gpt-oss | 20B | Q5_1 | gguf | 15.9 | 131072 | – |
| `DevQuasar/Qwen.Qwen2.5-Coder-32B-Instruct-GGUF/Qwen.Qwen2.5-Coder-32B-Instruct.Q2_K.gguf` | `qwen.qwen2.5-coder-32b-instruct` | DevQuasar | qwen2 | 32B | Q2_K | gguf | 12.3 | 32768 | no_file |
| `EZCon/GLM-OCR-4bit-g32-mxfp4-mixed_4_8-mlx` | `glm-ocr-g32-mixed_4_8-mlx` | EZCon | glm_ocr |  | MXFP4 | safetensors | 1.4 | 131072 | – |
| `ggml-org/GLM-4.6V-Flash-GGUF/GLM-4.6V-Flash-Q4_K_M.gguf` | `glm-4.6v-flash` | ggml-org | glm4 | 9.4B | Q4_K_M | gguf | 7.1 | 131072 | – |
| `HaberstrohSystems/Qwen3.8-Flash-Next-int2-mixed-AutoRound-24GB-SGLang` | `qwen3.8-flash-next-mixed-autoround-24gb-sglang` | HaberstrohSystems | qwen4_exp |  | 2bit | torch_safetensors | 90.0 | 262144 | load_failed |
| `incoai/Qwen3.8-27B-Splash` | `qwen3.8-27b-splash` | incoai | qwen3_5 | 27B | 4bit | yuzu | 17.4 | 262144 | load_failed |
| `ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF/Qwen3.8-Flash-Next-GSQ-RCO-IQ1_M-00001-of-00002.gguf` | `qwen3.8-flash-next-gsq-rco-coder` | ISTA-DASLab | qwen4exp | 512x56B | IQ1_M | gguf | 59.3 | 262144 | 11/11 |
| `keXjos/Qwen3.8-9B-Distill-mlx-5Bit` | `qwen3.8-9b-distill-mlx` | keXjos | qwen3_5 | 9B | 5bit | safetensors | 6.2 | 262144 | 5/11 |
| `keXjos/Qwen3.8-9B-mlx-4Bit` | `qwen3.8-9b-mlx` | keXjos | qwen3_5 | 9B | 4bit | safetensors | 5.1 | 262144 | 2/11 |
| `leafspark/Llama-3.2-11B-Vision-Instruct-GGUF/Llama-3.2-11B-Vision-Instruct.Q4_K_M.gguf` | `llama-3.2-11b-vision-instruct` | leafspark | mllama | 10B | Q4_K_M | gguf | 6.0 | 131072 | – |
| `lllyasviel/FLUX.1-schnell-gguf/flux1-schnell-Q4_K_S.gguf` | `flux.1-schnell` | lllyasviel | flux |  | Q4_K_S | gguf | 6.8 | 4096 | – |
| `lmstudio-community/DeepSeek-Coder-V2-Lite-Instruct-GGUF/DeepSeek-Coder-V2-Lite-Instruct-Q4_K_M.gguf` | `deepseek-coder-v2-lite-instruct` | lmstudio-community | deepseek2 | 16B | Q4_K_M | gguf | 10.4 | 163840 | – |
| `lmstudio-community/DeepSeek-R1-0528-Qwen3-8B-MLX-4bit` | `deepseek-r1-0528-qwen3-8b-mlx` | lmstudio-community | qwen3 | 8B | 4bit | safetensors | 4.6 | 131072 | no_file |
| `lmstudio-community/DeepSeek-R1-Distill-Qwen-7B-GGUF/DeepSeek-R1-Distill-Qwen-7B-Q4_K_M.gguf` | `deepseek-r1-distill-qwen-7b` | lmstudio-community | qwen2 | 7B | Q4_K_M | gguf | 4.7 | 131072 | no_file |
| `lmstudio-community/Devstral-Small-2507-MLX-4bit` | `devstral-small-2507-mlx` | lmstudio-community | mistral |  | 4bit | safetensors | 13.3 | 131072 | – |
| `lmstudio-community/ERNIE-4.5-21B-A3B-MLX-4bit` | `ernie-4.5-21b-a3b-mlx` | lmstudio-community | ernie4_5_moe | 21B | 4bit | safetensors | 12.3 | 131072 | – |
| `lmstudio-community/gemma-3-12B-it-qat-GGUF/gemma-3-12B-it-QAT-Q4_0.gguf` | `gemma-3-12b-it-qat` | lmstudio-community | gemma3 | 12B | Q4_0 | gguf | 7.7 | 131072 | – |
| `lmstudio-community/gemma-3-27b-it-GGUF/gemma-3-27b-it-Q3_K_L.gguf` | `gemma-3-27b-it` | lmstudio-community | gemma3 | 27B | Q3_K_L | gguf | 15.4 | 131072 | – |
| `lmstudio-community/gemma-3-27B-it-qat-GGUF/gemma-3-27B-it-QAT-Q4_0.gguf` | `gemma-3-27b-it-qat` | lmstudio-community | gemma3 | 27B | Q4_0 | gguf | 16.4 | 131072 | – |
| `lmstudio-community/gemma-3n-E4B-it-MLX-4bit` | `gemma-3n-e4b-it-mlx` | lmstudio-community | gemma3n | 4B | 4bit | safetensors | 5.9 | 32768 | – |
| `lmstudio-community/gemma-4-12B-it-MLX-4bit` | `gemma-4-12b-it-mlx` | lmstudio-community | gemma4_unified | 12B | 4bit | safetensors | 6.8 | 262144 | – |
| `lmstudio-community/gemma-4-26B-A4B-it-GGUF/gemma-4-26B-A4B-it-Q4_K_M.gguf` | `lmstudio-community/gemma-4-26b-a4b-it` | lmstudio-community | gemma4 | 26B-A4B | Q4_K_M | gguf | 18.0 | 262144 | – |
| `lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit` | `gemma-4-26b-a4b-it-mlx` | lmstudio-community | gemma4 | 26B | 8bit | safetensors | 28.0 | 262144 | – |
| `lmstudio-community/gemma-4-31B-it-MLX-8bit` | `gemma-4-31b-it-mlx` | lmstudio-community | gemma4 | 31B | 8bit | safetensors | 33.8 | 262144 | – |
| `lmstudio-community/gemma-4-E4B-it-GGUF/gemma-4-E4B-it-Q4_K_M.gguf` | `lmstudio-community/gemma-4-e4b-it` | lmstudio-community | gemma4 | 7.5B | Q4_K_M | gguf | 6.3 | 131072 | – |
| `lmstudio-community/GLM-4.6V-Flash-MLX-4bit` | `lmstudio-community/glm-4.6v-flash-mlx` | lmstudio-community | glm4v |  | 4bit | safetensors | 7.1 | 131072 | – |
| `lmstudio-community/gpt-oss-20b-GGUF/gpt-oss-20b-MXFP4.gguf` | `lmstudio-community/gpt-oss-20b` | lmstudio-community | gpt-oss | 20B | MXFP4 | gguf | 12.1 | 131072 | – |
| `lmstudio-community/Magistral-Small-2506-MLX-4bit` | `magistral-small-2506-mlx` | lmstudio-community | mistral |  | 4bit | safetensors | 13.3 | 49152 | – |
| `lmstudio-community/Magistral-Small-2509-MLX-4bit` | `magistral-small-2509-mlx` | lmstudio-community | mistral3 |  | 4bit | safetensors | 14.1 | 131072 | – |
| `lmstudio-community/Ministral-3-14B-Reasoning-2512-GGUF/Ministral-3-14B-Reasoning-2512-Q4_K_M.gguf` | `ministral-3-14b-reasoning-2512` | lmstudio-community | mistral3 | 14B | Q4_K_M | gguf | 9.1 | 262144 | – |
| `lmstudio-community/Mistral-Small-3.2-24B-Instruct-2506-GGUF/Mistral-Small-3.2-24B-Instruct-2506-Q4_K_M.gguf` | `mistral-small-3.2-24b-instruct-2506` | lmstudio-community | llama | 24B | Q4_K_M | gguf | 15.2 | 131072 | – |
| `lmstudio-community/Mistral-Small-3.2-24B-Instruct-2506-MLX-4bit` | `mistral-small-3.2-24b-instruct-2506-mlx` | lmstudio-community | mistral3 | 24B | 4bit | safetensors | 13.5 | 131072 | – |
| `lmstudio-community/Olmo-3-32B-Think-MLX-4bit` | `olmo-3-32b-think-mlx` | lmstudio-community | olmo3 | 32B | 4bit | safetensors | 18.1 | 65536 | – |
| `lmstudio-community/olmOCR-2-7B-1025-GGUF/olmOCR-2-7B-1025-Q4_K_M.gguf` | `olmocr-2-7b-1025` | lmstudio-community | qwen2vl | 7B | Q4_K_M | gguf | 6.0 | 128000 | – |
| `lmstudio-community/phi-4-GGUF/phi-4-Q4_K_M.gguf` | `phi-4` | lmstudio-community | phi3 | 15B | Q4_K_M | gguf | 9.1 | 16384 | – |
| `lmstudio-community/Phi-4-reasoning-plus-MLX-4bit` | `phi-4-reasoning-plus-mlx` | lmstudio-community | phi3 |  | 4bit | safetensors | 8.3 | 32768 | – |
| `lmstudio-community/Qwen3-14B-GGUF/Qwen3-14B-Q4_K_M.gguf` | `lmstudio-community/qwen3-14b` | lmstudio-community | qwen3 | 14B | Q4_K_M | gguf | 9.0 | 32768 | 2/11 |
| `lmstudio-community/Qwen3-30B-A3B-Instruct-2507-MLX-4bit` | `qwen3-30b-a3b-instruct-2507-mlx` | lmstudio-community | qwen3_moe | 30B | 4bit | safetensors | 17.2 | 262144 | 10/11 |
| `lmstudio-community/Qwen3-32B-MLX-4bit` | `qwen3-32b-mlx` | lmstudio-community | qwen3 | 32B | 4bit | safetensors | 18.4 | 40960 | 4/11 |
| `lmstudio-community/Qwen3-4B-Thinking-2507-MLX-4bit` | `qwen3-4b-thinking-2507-mlx` | lmstudio-community | qwen3 | 4B | 4bit | safetensors | 2.3 | 262144 | 4/11 |
| `lmstudio-community/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit` | `lmstudio-community/qwen3-coder-30b-a3b-instruct-mlx` | lmstudio-community | qwen3_moe | 30B | 4bit | safetensors | 17.2 | 262144 | 10/11 |
| `lmstudio-community/Qwen3-VL-4B-Instruct-MLX-4bit` | `qwen3-vl-4b-instruct-mlx` | lmstudio-community | qwen3_vl | 4B | 4bit | safetensors | 3.1 | 262144 | 2/11 |
| `lmstudio-community/Qwen3-VL-8B-Instruct-MLX-4bit` | `qwen3-vl-8b-instruct-mlx` | lmstudio-community | qwen3_vl | 8B | 4bit | safetensors | 5.8 | 262144 | 3/11 |
| `lmstudio-community/Qwen3.5-9B-MLX-4bit` | `qwen3.5-9b-mlx` | lmstudio-community | qwen3_5 | 9B | 4bit | safetensors | 6.0 | 262144 | 4/11 |
| `lmstudio-community/Qwen3.6-27B-MLX-4bit` | `qwen3.6-27b-mlx` | lmstudio-community | qwen3_5 | 27B | 4bit | safetensors | 16.1 | 262144 | 11/11 |
| `lmstudio-community/QwQ-32B-MLX-4bit` | `qwq-32b-mlx` | lmstudio-community | qwen2 | 32B | 4bit | safetensors | 18.4 | 131072 | – |
| `lmstudio-community/Seed-OSS-36B-Instruct-GGUF/Seed-OSS-36B-Instruct-Q4_K_M.gguf` | `seed-oss-36b-instruct` | lmstudio-community | seed_oss | 36B | Q4_K_M | gguf | 21.8 | 524288 | – |
| `LoJexLLM/Unlimited-OCR-MLX` | `unlimited-ocr-mlx@fp16` | LoJexLLM | unlimited-ocr-mlx |  | fp16 | safetensors | 6.7 | 32768 | – |
| `mavis-ai/Qwen3.6-35B-MoE-Q4` | `qwen3.6-35b-moe` | mavis-ai | qwen3_5_moe | 35B | 4bit | safetensors | 20.7 | 262144 | 11/11 |
| `mlx-community/CodeLlama-13b-Instruct-hf-8bit-mlx` | `codellama-13b-instruct-hf-mlx` | mlx-community | llama | 13B | 8bit | safetensors | 13.8 | 16384 | – |
| `mlx-community/Devstral-Small-2-24B-Instruct-2512-4bit` | `devstral-small-2-24b-instruct-2512` | mlx-community | mistral3 | 24B | 4bit | safetensors | 14.1 | 393216 | – |
| `mlx-community/gemma-4-12B-mxfp4` | `gemma-4-12b@mxfp4` | mlx-community | gemma4_unified | 12B | MXFP4 | safetensors | 10.9 | 131072 | – |
| `mlx-community/gemma-4-12B-mxfp8` | `gemma-4-12b@mxfp8` | mlx-community | gemma4_unified | 12B | MXFP8 | safetensors | 12.6 | 131072 | – |
| `mlx-community/gemma-4-26b-a4b-it-4bit` | `gemma-4-26b-a4b-it@4bit` | mlx-community | gemma4 | 26B | 4bit | safetensors | 15.4 | 262144 | – |
| `mlx-community/gemma-4-26B-A4B-it-qat-4bit` | `gemma-4-26b-a4b-it-qat` | mlx-community | gemma4 | 26B | 4bit | safetensors | 15.6 | 262144 | – |
| `mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned` | `gemma-4-26b-a4b-it-qat-mlx-aligned` | mlx-community | gemma4 | 26B | 4bit | safetensors | 15.8 | 262144 | – |
| `mlx-community/gemma-4-e4b-it-mxfp4` | `mlx-community/gemma-4-e4b-it` | mlx-community | gemma4 | 4B | MXFP4 | safetensors | 6.8 | 131072 | – |
| `mlx-community/gpt-oss-20b-MXFP4-Q8` | `mlx-community/gpt-oss-20b` | mlx-community | gpt_oss | 20B | MXFP4 | safetensors | 12.1 | 131072 | – |
| `mlx-community/Inkling-2-Mini-4bit` | `mlx-community/inkling-2-mini` | mlx-community | inkling2_loop |  | 4bit | safetensors | 17.3 | 1048576 | 11/11 |
| `mlx-community/Mistral-Nemo-Instruct-2407-4bit` | `mistral-nemo-instruct-2407` | mlx-community | mistral |  | 4bit | safetensors | 6.9 | 1024000 | – |
| `mlx-community/Ornith-1.5-9B-oQ6e-mtp` | `ornith-1.5-9b-oq6e-mtp` | mlx-community | qwen3_5 | 9B | 6bit | safetensors | 8.5 | 262144 | 2/11 |
| `mlx-community/Phi-3-vision-128k-instruct-4bit` | `phi-3-vision-128k-instruct@4bit` | mlx-community | phi3_v |  | 4bit | safetensors | 2.3 | 131072 | – |
| `mlx-community/Phi-3-vision-128k-instruct-8bit` | `phi-3-vision-128k-instruct@8bit` | mlx-community | phi3_v |  | 8bit | safetensors | 4.4 | 131072 | – |
| `mlx-community/Phi-3.5-vision-instruct-8bit` | `phi-3.5-vision-instruct@8bit` | mlx-community | phi3_v |  | 8bit | safetensors | 4.4 | 131072 | – |
| `mlx-community/Phi-3.5-vision-instruct-bf16` | `phi-3.5-vision-instruct@bf16` | mlx-community | phi3_v |  | BF16 | safetensors | 8.3 | 131072 | – |
| `mlx-community/Qwen3.6-27B-mxfp4` | `qwen3.6-27b@mxfp4` | mlx-community | qwen3_5 | 27B | MXFP4 | safetensors | 15.2 | 262144 | 10/11 |
| `mlx-community/Qwen3.6-27B-nvfp4` | `qwen3.6-27b@nvfp4` | mlx-community | qwen3_5 | 27B | NVFP4 | safetensors | 16.1 | 262144 | 11/11 |
| `mlx-community/Qwen3.8-27B-4bit` | `qwen3.8-27b@4bit` | mlx-community | qwen3_5 | 27B | 4bit | safetensors | 16.1 | 262144 | 11/11 |
| `mlx-community/Qwen3.8-27B-mxfp4` | `qwen3.8-27b@mxfp4` | mlx-community | qwen3_5 | 27B | MXFP4 | safetensors | 15.2 | 262144 | 11/11 |
| `mlx-works/Qwen3.8-27B-oQ3e-mtp` | `qwen3.8-27b-oq3e-mtp` | mlx-works | qwen3_5 | 27B | 3bit | safetensors | 13.8 | 262144 | 11/11 |
| `mradermacher/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B.Q4_K_S.gguf` | `mradermacher/nvidia-nemotron-3.5-transcribe-30b-a4b` | mradermacher | nemotron_h_moe | 30B-A4B | Q4_K_S | gguf | 24.3 | 1048576 | – |
| `mradermacher/Ornith-1.5-27B-A3B-CoderX-GGUF/Ornith-1.5-27B-A3B-CoderX.Q6_K.gguf` | `ornith-1.5-27b-a3b-coderx@q6_k` | mradermacher | qwen35moe | 27B-A3B | Q6_K | gguf | 21.6 | 262144 | 8/11 |
| `mradermacher/Ornith-1.5-27B-A3B-CoderX-GGUF/Ornith-1.5-27B-A3B-CoderX.Q8_0.gguf` | `ornith-1.5-27b-a3b-coderx@q8_0` | mradermacher | qwen35moe | 27B-A3B | Q8_0 | gguf | 27.9 | 262144 | 1/11 |
| `nathansutton/Qwen3.8-27B-UD-Q3_K_XL-DFlash2-MLX` | `qwen3.8-27b-ud-dflash2-mlx` | nathansutton | qwen3_5 | 27B | 3bit | safetensors | 12.1 | 262144 | no_file |
| `nicolasramos/Qwen3.8-9B-Distill-MLX-oQ4e-fp16-mtp` | `qwen3.8-9b-distill-mlx-oq4e-mtp` | nicolasramos | qwen3_5 | 9B | 4bit | safetensors | 5.5 | 262144 | 2/11 |
| `nightmedia/Qwen3.6-27B-Architect-Polaris2-Fable-B-mxfp4-mlx` | `qwen3.6-27b-architect-polaris2-fable-b-mlx` | nightmedia | qwen3_5 | 27B | MXFP4 | safetensors | 15.2 | 262144 | 9/11 |
| `nomic-ai/nomic-embed-text-v1.5-GGUF/nomic-embed-text-v1.5.Q4_K_M.gguf` | `text-embedding-nomic-embed-text-v1.5` | nomic-ai | nomic-bert |  | Q4_K_M | gguf | 0.1 | 2048 | – |
| `nvidia/nemotron-3.5-super-vl` | `nvidia/nemotron-3.5-super-vl` | nvidia | nemotron_h_moe | 120B | Q4_K_M | gguf | 71.8 | 1048576 | – |
| `nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-NVFP4.gguf` | `nvidia-nemotron-3.5-transcribe-30b-a4b@?` | nvidia | nemotron_h_moe | 128x2.5B |  | gguf | 22.8 | 1048576 | – |
| `openai/gpt-oss-120b` | `openai/gpt-oss-120b` | openai | gpt-oss | 120B | MXFP4 | gguf | 63.4 | 131072 | – |
| `orcarouter/Qwen3.8-27B-Uncensored-MLX` | `qwen3.8-27b-uncensored-mlx` | orcarouter | qwen3_5 | 27B | 4bit | safetensors | 16.1 | 262144 | 11/11 |
| `ornith-ai/Ornith-1.5-35B-A3B-MLX-4bit` | `ornith-1.5-35b-a3b-mlx` | ornith-ai | qwen3_5_moe | 35B | 4bit | safetensors | 19.5 | 262144 | 0/7 |
| `peculiar-ragdoll/Tiel-Coder-35B-A3B-MLX-oQ4e-MTP` | `tiel-coder-35b-a3b-mlx-oq4e-mtp` | peculiar-ragdoll | qwen3_5_moe | 35B | 4bit | safetensors | 22.2 | 262144 | – |
| `prism-ml/bonsai-27b` | `prism-ml/bonsai-27b` | prism-ml | qwen3_5 | 27B | 2bit | safetensors | 8.5 | 262144 | 3/11 |
| `prism-ml/Ternary-Bonsai-2-27B-mlx-2bit` | `ternary-bonsai-2-27b-mlx` | prism-ml | prism_hadamard_qwen35 | 27B | 2bit | safetensors | 8.6 | 262144 | no_file |
| `Qwen/Qwen3-14B-GGUF/Qwen3-14B-Q4_K_M.gguf` | `qwen/qwen3-14b` | Qwen | qwen3 | 14B | Q4_K_M | gguf | 9.0 | 40960 | 0/7 |
| `qwen/qwen3.8-27b` | `qwen/qwen3.8-27b` | qwen | qwen3_5 | 27B | 4bit | safetensors | 16.1 | 262144 | 11/11 |
| `sahilchachra/unlimited-ocr-mxfp8-mlx` | `sahilchachra/unlimited-ocr-mlx` | sahilchachra | deepseekocr |  | MXFP8 | safetensors | 3.8 | 32768 | – |
| `Shiftedx/ornith-1.0-35b-mxfp4-mlx` | `ornith-1.0-35b-mlx` | Shiftedx | qwen3_5_moe | 35B | MXFP4 | safetensors | 19.3 | 262144 | 7/11 |
| `Shiftedx/qwopus3.8-27b-flash-mxfp4-vision-mtplx` | `qwopus3.8-27b-flash-vision-mtplx` | Shiftedx | qwen3_5 | 27B | MXFP4 | safetensors | 16.1 | 262144 | – |
| `stamsam/Gemma-4-12B-a4B-MoE` | `gemma-4-12b-a4b-moe` | stamsam | gemma4_moe_unified | 12B | 4bit | safetensors | 11.3 | 262144 | – |
| `TheBloke/deepseek-coder-33B-instruct-GGUF/deepseek-coder-33b-instruct.Q2_K.gguf` | `deepseek-coder-33b-instruct` | TheBloke | llama | 33B | Q2_K | gguf | 14.0 | 16384 | – |
| `thinkingmachines/inkling-2-mini` | `thinkingmachines/inkling-2-mini` | thinkingmachines | inkling2_loop | 26.4B | Q6_K | gguf | 24.1 | 1048576 | no_file |
| `TokenAI-zer/Inkling-2-Mini-Uncensored-oQ4-mtp` | `inkling-2-mini-uncensored-oq4-mtp` | TokenAI-zer | inkling2_loop |  | 4bit | safetensors | 16.9 | 1048576 | 11/11 |
| `unsloth/gpt-oss-20b-GGUF/gpt-oss-20b-Q4_K_S.gguf` | `unsloth/gpt-oss-20b` | unsloth | gpt-oss | 20B | Q4_K_S | gguf | 11.6 | 131072 | – |
| `unsloth/Qwen3-Coder-30B-A3B-Instruct-1M-GGUF/Qwen3-Coder-30B-A3B-Instruct-1M-Q3_K_S.gguf` | `qwen3-coder-30b-a3b-instruct-1m` | unsloth | qwen3moe | 30B-A3B | Q3_K_S | gguf | 13.3 | 1048576 | 9/11 |
| `unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF/Qwen3-Coder-30B-A3B-Instruct-Q3_K_S.gguf` | `qwen3-coder-30b-a3b-instruct` | unsloth | qwen3moe | 30B-A3B | Q3_K_S | gguf | 13.3 | 262144 | 9/11 |
| `Youssofal/Inkling-2-Mini-MTPLX-Optimized-Speed-FP16` | `inkling-2-mini-mtplx-optimized-speed` | Youssofal | inkling2_loop |  | NVFP4 | safetensors | 17.2 | 1048576 | load_failed |
| `zhanlarr/Qwen3-Coder-30B-A3B-Instruct-mlx-4Bit` | `zhanlarr/qwen3-coder-30b-a3b-instruct-mlx` | zhanlarr | qwen3_moe | 30B | 4bit | safetensors | 17.2 | 262144 | 9/11 |

## LM-Studio-Modellliste am 05.12.2026 (nach dem Aufräumen, 60 Einträge)

53 nicht funktionierende oder durchgefallene Modelle wurden am 03.12. nach `/Volumes/T7minimac/non-working/` verschoben, danach kamen die Qwen4-Modelle dazu.

| Hugging-Face-Pfad (Ordner in LM Studio) | LM-Studio-Schlüssel | Ersteller | Architektur | Parameter | Quant. | Format | GB | max. Kontext |  |
|---|---|---|---|---|---|---|---|---|---|
| `ailexleon/gemma-4-26B-A4B-it-qat-uncensored-heretic-mlx-vlm-4Bit` | `gemma-4-26b-a4b-it-qat-uncensored-heretic-mlx-vlm` | ailexleon | gemma4 | 26B | 4bit | safetensors | 15.4 | 262144 |  |
| `Chungulus/Qwen4-35B-A3B-MLX-MXFP4` | `qwen4-35b-a3b-mlx` | Chungulus | qwen4_moe | 35B | MXFP4 | safetensors | 30.4 | 1048576 |  |
| `Chungulus/Qwen4-35B-A3B-Uncensored-MLX-MXFP4` | `qwen4-35b-a3b-uncensored-mlx` | Chungulus | qwen4_moe | 35B | MXFP4 | safetensors | 30.4 | 1048576 |  |
| `CompendiumLabs/bge-m3-gguf/bge-m3-f16.gguf` | `text-embedding-bge-m3` | CompendiumLabs | bert | 567M | F16 | gguf | 1.2 | 8192 |  |
| `DavidAU/OpenAi-GPT-oss-20b-LIGHT-uncensored-NEO-Imatrix-gguf/OpenAI-20B-MAO-uncensored-NEO-Q5_1.gguf` | `openai-gpt-oss-20b-light-uncensored-neo-imatrix` | DavidAU | gpt-oss | 20B | Q5_1 | gguf | 15.9 | 131072 |  |
| `DevQuasar/Qwen.Qwen4-35B-A3B-GGUF/Qwen.Qwen4-35B-A3B.f16.gguf.Q6_K.gguf` | `qwen.qwen4-35b-a3b` | DevQuasar | qwen4exp | 35B-A3B | Q6_K | gguf | 51.5 | 1048576 |  |
| `HaberstrohSystems/Qwen3.8-Flash-Next-int2-mixed-AutoRound-24GB-SGLang` | `qwen3.8-flash-next-mixed-autoround-24gb-sglang` | HaberstrohSystems | qwen4_exp |  | 2bit | torch_safetensors | 90.0 | 262144 |  |
| `incoai/Qwen3.8-27B-Splash` | `qwen3.8-27b-splash` | incoai | qwen3_5 | 27B | 4bit | yuzu | 17.4 | 262144 |  |
| `ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF/Qwen3.8-Flash-Next-GSQ-RCO-IQ1_M-00001-of-00002.gguf` | `qwen3.8-flash-next-gsq-rco-coder` | ISTA-DASLab | qwen4exp | 512x56B | IQ1_M | gguf | 59.3 | 262144 |  |
| `lmstudio-community/DeepSeek-Coder-V2-Lite-Instruct-GGUF/DeepSeek-Coder-V2-Lite-Instruct-Q4_K_M.gguf` | `deepseek-coder-v2-lite-instruct` | lmstudio-community | deepseek2 | 16B | Q4_K_M | gguf | 10.4 | 163840 |  |
| `lmstudio-community/Devstral-Small-2507-MLX-4bit` | `devstral-small-2507-mlx` | lmstudio-community | mistral |  | 4bit | safetensors | 13.3 | 131072 |  |
| `lmstudio-community/ERNIE-4.5-21B-A3B-MLX-4bit` | `ernie-4.5-21b-a3b-mlx` | lmstudio-community | ernie4_5_moe | 21B | 4bit | safetensors | 12.3 | 131072 |  |
| `lmstudio-community/gemma-3-27b-it-GGUF/gemma-3-27b-it-Q3_K_L.gguf` | `gemma-3-27b-it` | lmstudio-community | gemma3 | 27B | Q3_K_L | gguf | 15.4 | 131072 |  |
| `lmstudio-community/gemma-3-27B-it-qat-GGUF/gemma-3-27B-it-QAT-Q4_0.gguf` | `gemma-3-27b-it-qat` | lmstudio-community | gemma3 | 27B | Q4_0 | gguf | 16.4 | 131072 |  |
| `lmstudio-community/gemma-4-26B-A4B-it-GGUF/gemma-4-26B-A4B-it-Q4_K_M.gguf` | `lmstudio-community/gemma-4-26b-a4b-it` | lmstudio-community | gemma4 | 26B-A4B | Q4_K_M | gguf | 18.0 | 262144 |  |
| `lmstudio-community/gemma-4-26B-A4B-it-MLX-8bit` | `gemma-4-26b-a4b-it-mlx` | lmstudio-community | gemma4 | 26B | 8bit | safetensors | 28.0 | 262144 |  |
| `lmstudio-community/gemma-4-31B-it-MLX-8bit` | `gemma-4-31b-it-mlx` | lmstudio-community | gemma4 | 31B | 8bit | safetensors | 33.8 | 262144 |  |
| `lmstudio-community/gpt-oss-20b-GGUF/gpt-oss-20b-MXFP4.gguf` | `lmstudio-community/gpt-oss-20b` | lmstudio-community | gpt-oss | 20B | MXFP4 | gguf | 12.1 | 131072 |  |
| `lmstudio-community/Magistral-Small-2506-MLX-4bit` | `magistral-small-2506-mlx` | lmstudio-community | mistral |  | 4bit | safetensors | 13.3 | 49152 |  |
| `lmstudio-community/Magistral-Small-2509-MLX-4bit` | `magistral-small-2509-mlx` | lmstudio-community | mistral3 |  | 4bit | safetensors | 14.1 | 131072 |  |
| `lmstudio-community/Ministral-3-14B-Reasoning-2512-GGUF/Ministral-3-14B-Reasoning-2512-Q4_K_M.gguf` | `ministral-3-14b-reasoning-2512` | lmstudio-community | mistral3 | 14B | Q4_K_M | gguf | 9.1 | 262144 |  |
| `lmstudio-community/Mistral-Small-3.2-24B-Instruct-2506-GGUF/Mistral-Small-3.2-24B-Instruct-2506-Q4_K_M.gguf` | `mistral-small-3.2-24b-instruct-2506` | lmstudio-community | llama | 24B | Q4_K_M | gguf | 15.2 | 131072 |  |
| `lmstudio-community/Mistral-Small-3.2-24B-Instruct-2506-MLX-4bit` | `mistral-small-3.2-24b-instruct-2506-mlx` | lmstudio-community | mistral3 | 24B | 4bit | safetensors | 13.5 | 131072 |  |
| `lmstudio-community/Olmo-3-32B-Think-MLX-4bit` | `olmo-3-32b-think-mlx` | lmstudio-community | olmo3 | 32B | 4bit | safetensors | 18.1 | 65536 |  |
| `lmstudio-community/phi-4-GGUF/phi-4-Q4_K_M.gguf` | `phi-4` | lmstudio-community | phi3 | 15B | Q4_K_M | gguf | 9.1 | 16384 |  |
| `lmstudio-community/Phi-4-reasoning-plus-MLX-4bit` | `phi-4-reasoning-plus-mlx` | lmstudio-community | phi3 |  | 4bit | safetensors | 8.3 | 32768 |  |
| `lmstudio-community/Qwen3.6-27B-MLX-4bit` | `qwen3.6-27b-mlx` | lmstudio-community | qwen3_5 | 27B | 4bit | safetensors | 16.1 | 262144 |  |
| `lmstudio-community/QwQ-32B-MLX-4bit` | `qwq-32b-mlx` | lmstudio-community | qwen2 | 32B | 4bit | safetensors | 18.4 | 131072 |  |
| `lmstudio-community/Seed-OSS-36B-Instruct-GGUF/Seed-OSS-36B-Instruct-Q4_K_M.gguf` | `seed-oss-36b-instruct` | lmstudio-community | seed_oss | 36B | Q4_K_M | gguf | 21.8 | 524288 |  |
| `mavis-ai/Qwen3.6-35B-MoE-Q4` | `qwen3.6-35b-moe` | mavis-ai | qwen3_5_moe | 35B | 4bit | safetensors | 20.7 | 262144 |  |
| `mlx-community/CodeLlama-13b-Instruct-hf-8bit-mlx` | `codellama-13b-instruct-hf-mlx` | mlx-community | llama | 13B | 8bit | safetensors | 13.8 | 16384 |  |
| `mlx-community/Devstral-Small-2-24B-Instruct-2512-4bit` | `devstral-small-2-24b-instruct-2512` | mlx-community | mistral3 | 24B | 4bit | safetensors | 14.1 | 393216 |  |
| `mlx-community/gemma-4-26b-a4b-it-4bit` | `gemma-4-26b-a4b-it@4bit` | mlx-community | gemma4 | 26B | 4bit | safetensors | 15.4 | 262144 |  |
| `mlx-community/gemma-4-26B-A4B-it-qat-4bit` | `gemma-4-26b-a4b-it-qat` | mlx-community | gemma4 | 26B | 4bit | safetensors | 15.6 | 262144 |  |
| `mlx-community/gemma-4-26B-A4B-it-qat-q4_0-mlx-aligned` | `gemma-4-26b-a4b-it-qat-mlx-aligned` | mlx-community | gemma4 | 26B | 4bit | safetensors | 15.8 | 262144 |  |
| `mlx-community/gpt-oss-20b-MXFP4-Q8` | `mlx-community/gpt-oss-20b` | mlx-community | gpt_oss | 20B | MXFP4 | safetensors | 12.1 | 131072 |  |
| `mlx-community/Inkling-2-Mini-4bit` | `inkling-2-mini` | mlx-community | inkling2_loop |  | 4bit | safetensors | 17.3 | 1048576 |  |
| `mlx-community/Qwen3.6-27B-nvfp4` | `qwen3.6-27b` | mlx-community | qwen3_5 | 27B | NVFP4 | safetensors | 16.1 | 262144 |  |
| `mlx-community/Qwen3.8-27B-4bit` | `qwen3.8-27b@4bit` | mlx-community | qwen3_5 | 27B | 4bit | safetensors | 16.1 | 262144 |  |
| `mlx-community/Qwen3.8-27B-mxfp4` | `qwen3.8-27b@mxfp4` | mlx-community | qwen3_5 | 27B | MXFP4 | safetensors | 15.2 | 262144 |  |
| `mlx-community/Qwen4-35B-A3B-4bit` | `qwen4-35b-a3b@4bit` | mlx-community | qwen4_moe | 35B | 4bit | safetensors | 32.2 | 1048576 |  |
| `mlx-community/Qwen4-35B-A3B-6bit` | `qwen4-35b-a3b@6bit` | mlx-community | qwen4_moe | 35B | 6bit | safetensors | 46.1 | 1048576 |  |
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` | `qwen4-35b-a3b-oq4e-mtp` | mlx-community | qwen4_moe | 35B | 4bit | safetensors | 35.2 | 1048576 |  |
| `mlx-community/Qwen4-35B-A3B-oQ6e-mtp` | `qwen4-35b-a3b-oq6e-mtp` | mlx-community | qwen4_moe | 35B | 6bit | safetensors | 48.7 | 1048576 |  |
| `mlx-works/Qwen3.8-27B-oQ3e-mtp` | `qwen3.8-27b-oq3e-mtp` | mlx-works | qwen3_5 | 27B | 3bit | safetensors | 13.8 | 262144 |  |
| `mradermacher/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B.Q4_K_S.gguf` | `mradermacher/nvidia-nemotron-3.5-transcribe-30b-a4b` | mradermacher | nemotron_h_moe | 30B-A4B | Q4_K_S | gguf | 24.3 | 1048576 |  |
| `nomic-ai/nomic-embed-text-v1.5-GGUF/nomic-embed-text-v1.5.Q4_K_M.gguf` | `text-embedding-nomic-embed-text-v1.5` | nomic-ai | nomic-bert |  | Q4_K_M | gguf | 0.1 | 2048 |  |
| `nvidia/nemotron-3.5-super-vl` | `nvidia/nemotron-3.5-super-vl` | nvidia | nemotron_h_moe | 120B | Q4_K_M | gguf | 71.8 | 1048576 |  |
| `nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-NVFP4.gguf` | `nvidia-nemotron-3.5-transcribe-30b-a4b@?` | nvidia | nemotron_h_moe | 128x2.5B |  | gguf | 22.8 | 1048576 |  |
| `openai/gpt-oss-120b` | `openai/gpt-oss-120b` | openai | gpt-oss | 120B | MXFP4 | gguf | 63.4 | 131072 |  |
| `orcarouter/Qwen3.8-27B-Uncensored-MLX` | `qwen3.8-27b-uncensored-mlx` | orcarouter | qwen3_5 | 27B | 4bit | safetensors | 16.1 | 262144 |  |
| `orcarouter/Qwen4-35B-A3B-abliterated-GGUF/Qwen4-35B-A3B-abliterated-Mix-33G.gguf` | `qwen4-35b-a3b-abliterated` | orcarouter | qwen4exp | 256x23B |  | gguf | 33.1 | 1048576 |  |
| `prism-ml/bonsai-27b` | `prism-ml/bonsai-27b` | prism-ml | qwen3_5 | 27B | 1bit | safetensors | 5.2 | 262144 |  |
| `qwen/qwen3.8-27b` | `qwen/qwen3.8-27b` | qwen | qwen3_5 | 27B | 4bit | safetensors | 16.1 | 262144 |  |
| `Shiftedx/qwopus3.8-27b-flash-mxfp4-vision-mtplx` | `qwopus3.8-27b-flash-vision-mtplx` | Shiftedx | qwen3_5 | 27B | MXFP4 | safetensors | 16.1 | 262144 |  |
| `TheBloke/deepseek-coder-33B-instruct-GGUF/deepseek-coder-33b-instruct.Q2_K.gguf` | `deepseek-coder-33b-instruct` | TheBloke | llama | 33B | Q2_K | gguf | 14.0 | 16384 |  |
| `TokenAI-zer/Inkling-2-Mini-Uncensored-oQ4-mtp` | `inkling-2-mini-uncensored-oq4-mtp` | TokenAI-zer | inkling2_loop |  | 4bit | safetensors | 16.9 | 1048576 |  |
| `unsloth/gpt-oss-20b-GGUF/gpt-oss-20b-Q4_K_S.gguf` | `unsloth/gpt-oss-20b` | unsloth | gpt-oss | 20B | Q4_K_S | gguf | 11.6 | 131072 |  |
| `unsloth/Qwen4-35B-A3B-GGUF/Qwen4-35B-A3B-UD-Q4_K_XL-00001-of-00002.gguf` | `unsloth/qwen4-35b-a3b` | unsloth | qwen4exp | 256x23B | Q4_K_XL | gguf | 38.0 | 1048576 |  |
| `Youssofal/Inkling-2-Mini-MTPLX-Optimized-Speed-FP16` | `inkling-2-mini-mtplx-optimized-speed` | Youssofal | inkling2_loop |  | NVFP4 | safetensors | 17.2 | 1048576 |  |
