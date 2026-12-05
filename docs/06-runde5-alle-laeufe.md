# Runde 5: alle Läufe

Automatisch erzeugt von `stage2/make_r5_md.py`, Stand 05.12.2026 22:22. Aufgaben und Prüfkriterien: `TESTS.md`.

Maximal 128 Punkte (A 26 + B 28 + C 33 + D 41). „M5 Max“ = lokal auf m5max.local (M5 Max, 128 GB). tok/s = Ø über alle Schritte (Ausgabe- und Denk-Tokens geteilt durch Schrittzeit).

## Gesamttabelle

Alle durchgelaufenen Läufe, sortiert nach Punkten und Dauer. Tuning-Läufe tragen ihre Nummer (T…), Wiederholungen der Testreihe „Wdh. n“. Die vollständigen Modellnamen mit Link stehen unten unter „Modelle: Kurzname → vollständiger Name“. Jede Zeile ist **ein** Lauf; wie stark dieselbe Einstellung streut, zeigt der Abschnitt „Zusammenfassung je Einstellung“ weiter unten.

| Modell | Engine | Punkte | Dauer | Tokens | Ø tok/s | Preis |
|---|---|---|---|---|---|---|
| Qwen4 6bit [mlx-community] (low, KV bf16, presence 1,0, Budget 32k) · Wdh. 3 | Splash 1.7.6 | 128/128 | 7,4 min | 46k | 106 | M5 Max |
| Qwen4 6bit [mlx-community] (low, KV bf16, presence 1,0, Budget 32k) · Wdh. 1 | Splash 1.7.6 | 128/128 | 7,5 min | 71k | 161 | M5 Max |
| Qwen4 oQ4e [mlx-community] (low, KV bf16, presence 1,0, Budget 16k) · Wdh. 2 | Splash 1.7.6 | 128/128 | 8,0 min | 58k | 124 | M5 Max |
| Qwen4 oQ4e [mlx-community] (low, KV bf16, presence 0,25, Budget 16k) · Wdh. 1 | Splash 1.7.6 | 128/128 | 8,7 min | 75k | 146 | M5 Max |
| Qwen4 oQ4e [mlx-community] (low, KV bf16, presence 1,0, Budget 32k) · T14 | Splash 1.7.6 | 128/128 | 13,7 min | 129k | 159 | M5 Max |
| Qwen4 oQ6e [mlx-community] (low, KV bf16, presence 1,0, Budget 32k) · Wdh. 1 | Splash 1.7.6 | 128/128 | 14,8 min | 123k | 140 | M5 Max |
| Qwen4 6bit [mlx-community] (low, KV bf16, presence 1,0, Budget 16k) · Wdh. 1 | Splash 1.7.6 | 128/128 | 23,8 min | 106k | 75 | M5 Max |
| Qwen3.8-Flash-Next IQ3_S [ISTA-DASLab, Strata] | Strata | 127/128 | 41,4 min | 184k | 83 | M5 Max |
| Qwen4 abliterated Mix-33G GGUF [orcarouter] (low, KV bf16, presence 1,0, Budget 16k) · T7 | Splash 1.7.6 | 126/128 | 5,6 min | 48k | 146 | M5 Max |
| Inkling-2-Mini FP4/NVFP4 [OpenRouter] | OpenRouter | 126/128 | 5,8 min | 85k | 298 | 0,07 $ |
| Qwen4 Uncensored Q8_0 GGUF [dealignai] (low, KV bf16, presence 1,0, Budget 32k) · Wdh. 2 | Splash 1.7.6 | 126/128 | 5,9 min | 56k | 159 | M5 Max |
| Qwen4 oQ4e [mlx-community] (low, KV int8, presence 1,0, Budget 16k) · T13 | Splash 1.7.6 | 126/128 | 6,5 min | 66k | 175 | M5 Max |
| Qwen4 oQ4e [mlx-community] (low, KV int8, presence 0,5, Budget 16k) · Wdh. 1 | Splash 1.7.6 | 126/128 | 10,7 min | 102k | 161 | M5 Max |
| Qwen4 Q6_K GGUF [DevQuasar] | llama.cpp b12974 | 126/128 | 49,3 min | 174k | 64 | M5 Max |
| Qwen4 abliterated Mix-33G GGUF [orcarouter] | Splash 1.7.6 | 126/128 | 55,5 min | 270k | 82 | M5 Max |
| Qwen4 abliterated Mix-33G GGUF [orcarouter] (low, KV bf16, presence 0) · T6 | Splash 1.7.6 | 125/128 | 8,5 min | 77k | 154 | M5 Max |
| Qwen4 oQ4e [mlx-community] (low, KV int8, presence 1,0, Budget 32k) · Wdh. 1 | Splash 1.7.6 | 125/128 | 20,6 min | 144k | 118 | M5 Max |
| Claude Sonnet 5 | OpenRouter | 125/128 | 68,7 min | 368k | 98 | 6,30 $ |
| Qwen4 6bit [mlx-community] (low, KV bf16, presence 1,0, Budget 32k, Temp 0,6) · Wdh. 1 | Splash 1.7.6 | 124/128 | 7,3 min | 63k | 147 | M5 Max |
| Qwen4 6bit [mlx-community] (low, KV bf16, presence 1,0, Budget 32k, Temp 0,6) · Wdh. 2 | Splash 1.7.6 | 124/128 | 8,0 min | 62k | 131 | M5 Max |
| Qwen4 oQ4e [mlx-community] (low, KV bf16, presence 1,0, Budget 32k) · Wdh. 3 | Splash 1.7.6 | 124/128 | 14,1 min | 110k | 133 | M5 Max |
| Qwen4 6bit [mlx-community] (low, KV bf16, presence 1,0, Budget 24k) · Wdh. 1 | Splash 1.7.6 | 124/128 | 16,5 min | 133k | 137 | M5 Max |
| Qwen4 oQ4e [mlx-community] (high, KV bf16, presence 0,5, Budget 32k) · Wdh. 1 | Splash 1.7.6 | 124/128 | 16,5 min | 144k | 147 | M5 Max |
| GLM-5.3-flash | OpenRouter | 124/128 | 19,9 min | 124k | 181 | 0,27 $ |
| Qwen4 oQ4e [mlx-community] (low, KV bf16, presence 0,5, Budget 16k) · T12 | Splash 1.7.6 | 123/128 | 4,2 min | 51k | 210 | M5 Max |
| Qwen4 oQ4e [mlx-community] (low, KV bf16, presence 1,0, Budget 32k) · Wdh. 2 | Splash 1.7.6 | 123/128 | 12,4 min | 92k | 126 | M5 Max |
| Inkling-2-Mini 4bit [mlx-community] | Splash 1.7.6 | 123/128 | 24,0 min | 195k | 139 | M5 Max |
| Qwen4 abliterated Mix-33G GGUF [orcarouter] | llama.cpp b12974 | 123/128 | 38,1 min | 149k | 72 | M5 Max |
| Qwen4 oQ4e [mlx-community] (low, KV bf16, presence 1,0, Budget 16k) · Wdh. 3 | Splash 1.7.6 | 122/128 | 12,8 min | 106k | 142 | M5 Max |
| Qwen4 abliterated MLX-43GB [orcarouter] (low, KV bf16, presence 1,0, Budget 32k) · Wdh. 1 | Splash 1.7.6 | 122/128 | 14,2 min | 107k | 128 | M5 Max |
| Qwen4 oQ4e [mlx-community] (low, KV bf16, presence 1,0, Budget 32k) · Wdh. 1 | Splash 1.7.6 | 122/128 | 38,2 min | 149k | 66 | M5 Max |
| Qwen4 oQ4e [mlx-community] (low, KV bf16, presence 0,5, Budget 16k) · Wdh. 1 | Splash 1.7.6 | 120/128 | 15,9 min | 130k | 139 | M5 Max |
| Qwen4 oQ4e [mlx-community] (low, KV int8, presence 1,0, Budget 16k) · Wdh. 1 | Splash 1.7.6 | 120/128 | 17,8 min | 145k | 137 | M5 Max |
| Qwen4 6bit [mlx-community] (low, KV bf16, presence 1,0, Budget 16k) · Wdh. 2 | Splash 1.7.6 | 120/128 | 19,3 min | 115k | 101 | M5 Max |
| Qwen4 oQ4e [mlx-community] (low, KV bf16, presence 1,5, Budget 16k) · T10 | Splash 1.7.6 | 120/128 | 48,7 min | 59k | 197 | M5 Max |
| Qwen4 oQ4e [mlx-community] (low, KV bf16, presence 1,0, Budget 16k) · T8 | Splash 1.7.6 | 119/128 | 13,4 min | 102k | 128 | M5 Max |
| Qwen4 4bit [mlx-community] (low, KV bf16, presence 1,0, Budget 16k) · T1 | Splash 1.7.6 | 119/128 | 47,5 min | 424k | 151 | M5 Max |
| Qwen4 oQ4e [mlx-community] (high, KV bf16, presence 1,0, Budget 32k) · T11 | Splash 1.7.6 | 118/128 | 15,2 min | 172k | 190 | M5 Max |
| Qwen4 4bit [mlx-community] | Splash 1.7.6 | 117/128 | 21,8 min | 374k | 289 | M5 Max |
| Qwen4 Uncensored Q8_0 GGUF [dealignai] (low, KV bf16, presence 1,0, Budget 32k) · Wdh. 1 | Splash 1.7.6 | 116/128 | 6,6 min | 47k | 122 | M5 Max |
| GPT-5.6-luna | OpenRouter | 116/128 | 10,0 min | 33k | 123 | 0,10 $ |
| Qwen4 6bit [mlx-community] (low, KV bf16, presence 1,0, Budget 16k) · Wdh. 3 | Splash 1.7.6 | 111/128 | 17,1 min | 128k | 127 | M5 Max |
| Inkling-2-Mini 4bit [mlx-community] | Splash 1.7.5 | 110/128 | 24,8 min | 172k | 119 | M5 Max |
| Qwen4 MXFP4 [Chungulus] (low, KV bf16, presence 1,0, Budget 32k) · Wdh. 1 | Splash 1.7.6 | 107/128 | 20,4 min | 193k | 160 | M5 Max |
| Claude Sonnet 4.6 | OpenRouter | 97/128 | 11,4 min | 47k | 75 | 2,04 $ |
| Qwen4 4bit [mlx-community] | oMLX 0.8.5 | 95/128 | 85,1 min | 572k | 113 | M5 Max |
| Qwen4 6bit [mlx-community] (low, KV bf16, presence 1,0, Budget 32k, ohne Unteragenten) · Wdh. 1 | Splash 1.7.6 | 81/128 | 15,5 min | 120k | 131 | M5 Max |
| Qwen4 Uncensored MXFP4 [Chungulus] (low, KV bf16, presence 1,0, Budget 32k) · Wdh. 1 | Splash 1.7.6 | 43/128 | 19,3 min | 130k | 114 | M5 Max |
| Qwen4 6bit [mlx-community] (low, KV bf16, presence 1,0, Budget 32k) · Wdh. 2 | Splash 1.7.6 | 39/128 | 9,1 min | 63k | 117 | M5 Max |
| Qwen4 oQ4e [mlx-community] (low, KV bf16, presence 1,0, Budget 16k) · Wdh. 1 | Splash 1.7.6 | 0/128 | 16,2 min | 107k | 111 | M5 Max |

## Einzelergebnisse

| Modell | Engine | Einstellungen | A | B | C | D | nicht bestanden | Notiz |
|---|---|---|---|---|---|---|---|---|
| Qwen4 6bit [mlx-community] (low, KV bf16, presence 1,0, Budget 32k) · Wdh. 3 | Splash 1.7.6 | low, KV bf16, presence 1,0, Budget 32k | 26/26 | 28/28 | 33/33 | 41/41 | – | 6bit: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 3) |
| Qwen4 6bit [mlx-community] (low, KV bf16, presence 1,0, Budget 32k) · Wdh. 1 | Splash 1.7.6 | low, KV bf16, presence 1,0, Budget 32k | 26/26 | 28/28 | 33/33 | 41/41 | – | 6bit: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 1) |
| Qwen4 oQ4e [mlx-community] (low, KV bf16, presence 1,0, Budget 16k) · Wdh. 2 | Splash 1.7.6 | low, KV bf16, presence 1,0, Budget 16k | 26/26 | 28/28 | 33/33 | 41/41 | – | oQ4e: low, KV bf16, presence 1.0, Budget 16384 (Wdh. 2) |
| Qwen4 oQ4e [mlx-community] (low, KV bf16, presence 0,25, Budget 16k) · Wdh. 1 | Splash 1.7.6 | low, KV bf16, presence 0,25, Budget 16k | 26/26 | 28/28 | 33/33 | 41/41 | – | oQ4e: low, KV bf16, presence 0.25, Budget 16384 (Wdh. 1) |
| Qwen4 oQ4e [mlx-community] (low, KV bf16, presence 1,0, Budget 32k) · T14 | Splash 1.7.6 | low, KV bf16, presence 1,0, Budget 32k | 26/26 | 28/28 | 33/33 | 41/41 | – | oQ4e: low, KV bf16, presence 1,0, Denk-Budget 32k |
| Qwen4 oQ6e [mlx-community] (low, KV bf16, presence 1,0, Budget 32k) · Wdh. 1 | Splash 1.7.6 | low, KV bf16, presence 1,0, Budget 32k | 26/26 | 28/28 | 33/33 | 41/41 | – | oQ6e: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 1) |
| Qwen4 6bit [mlx-community] (low, KV bf16, presence 1,0, Budget 16k) · Wdh. 1 | Splash 1.7.6 | low, KV bf16, presence 1,0, Budget 16k | 26/26 | 28/28 | 33/33 | 41/41 | – | 6bit: low, KV bf16, presence 1.0, Budget 16384 (Wdh. 1) |
| Qwen3.8-Flash-Next IQ3_S [ISTA-DASLab, Strata] | Strata | Denkstufe Standard, 64k | 26/26 | 28/28 | 33/33 | 40/41 | board_drawn | D-Limit verlängert (29 min) |
| Qwen4 abliterated Mix-33G GGUF [orcarouter] (low, KV bf16, presence 1,0, Budget 16k) · T7 | Splash 1.7.6 | low, KV bf16, presence 1,0, Budget 16k | 26/26 | 28/28 | 32/33 | 40/41 | tspin_double | abliterated: low, KV bf16, presence 1,0, Denk-Budget 16k |
| Inkling-2-Mini FP4/NVFP4 [OpenRouter] | OpenRouter | low | 26/26 | 28/28 | 32/33 | 40/41 | tspin_double |  |
| Qwen4 Uncensored Q8_0 GGUF [dealignai] (low, KV bf16, presence 1,0, Budget 32k) · Wdh. 2 | Splash 1.7.6 | low, KV bf16, presence 1,0, Budget 32k | 26/26 | 28/28 | 32/33 | 40/41 | tspin_double | dealignai-q8: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 2) |
| Qwen4 oQ4e [mlx-community] (low, KV int8, presence 1,0, Budget 16k) · T13 | Splash 1.7.6 | low, KV int8, presence 1,0, Budget 16k | 26/26 | 28/28 | 32/33 | 40/41 | tspin_double | oQ4e: low, KV int8, presence 1,0, Denk-Budget 16k |
| Qwen4 oQ4e [mlx-community] (low, KV int8, presence 0,5, Budget 16k) · Wdh. 1 | Splash 1.7.6 | low, KV int8, presence 0,5, Budget 16k | 26/26 | 28/28 | 32/33 | 40/41 | tspin_double | oQ4e: low, KV int8, presence 0.5, Budget 16384 (Wdh. 1) |
| Qwen4 Q6_K GGUF [DevQuasar] | llama.cpp b12974 | low, 128k, Ausgabe 64k | 26/26 | 28/28 | 32/33 | 40/41 | tspin_double |  |
| Qwen4 abliterated Mix-33G GGUF [orcarouter] | Splash 1.7.6 | low, 128k, KV int8 | 26/26 | 28/28 | 32/33 | 40/41 | tspin_double |  |
| Qwen4 abliterated Mix-33G GGUF [orcarouter] (low, KV bf16, presence 0) · T6 | Splash 1.7.6 | low, KV bf16, presence 0 | 25/26 | 27/28 | 32/33 | 41/41 | hold | abliterated: low, KV bf16 (sonst wie gestern, 126/128) |
| Qwen4 oQ4e [mlx-community] (low, KV int8, presence 1,0, Budget 32k) · Wdh. 1 | Splash 1.7.6 | low, KV int8, presence 1,0, Budget 32k | 26/26 | 28/28 | 32/33 | 39/41 | tspin_double, save_load | oQ4e: low, KV int8, presence 1.0, Budget 32768 (Wdh. 1) |
| Claude Sonnet 5 | OpenRouter | Standard | 26/26 | 28/28 | 32/33 | 39/41 | combo, board_drawn |  |
| Qwen4 6bit [mlx-community] (low, KV bf16, presence 1,0, Budget 32k, Temp 0,6) · Wdh. 1 | Splash 1.7.6 | low, KV bf16, presence 1,0, Budget 32k, Temp 0,6 | 26/26 | 28/28 | 31/33 | 39/41 | combo, back_to_back | 6bit: low, KV bf16, presence 1.0, Budget 32768, Temp 0.6 (Wdh. 1) |
| Qwen4 6bit [mlx-community] (low, KV bf16, presence 1,0, Budget 32k, Temp 0,6) · Wdh. 2 | Splash 1.7.6 | low, KV bf16, presence 1,0, Budget 32k, Temp 0,6 | 26/26 | 28/28 | 31/33 | 39/41 | tspin_double, garbage | 6bit: low, KV bf16, presence 1.0, Budget 32768, Temp 0.6 (Wdh. 2) |
| Qwen4 oQ4e [mlx-community] (low, KV bf16, presence 1,0, Budget 32k) · Wdh. 3 | Splash 1.7.6 | low, KV bf16, presence 1,0, Budget 32k | 26/26 | 28/28 | 32/33 | 38/41 | combo, undo, save_load | oQ4e: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 3) |
| Qwen4 6bit [mlx-community] (low, KV bf16, presence 1,0, Budget 24k) · Wdh. 1 | Splash 1.7.6 | low, KV bf16, presence 1,0, Budget 24k | 26/26 | 28/28 | 33/33 | 37/41 | seed, save_load, bot_tetris, autoplay | 6bit: low, KV bf16, presence 1.0, Budget 24576 (Wdh. 1) |
| Qwen4 oQ4e [mlx-community] (high, KV bf16, presence 0,5, Budget 32k) · Wdh. 1 | Splash 1.7.6 | high, KV bf16, presence 0,5, Budget 32k | 26/26 | 28/28 | 31/33 | 39/41 | tspin_double, board_drawn | oQ4e: high, KV bf16, presence 0.5, Budget 32768 (Wdh. 1) |
| GLM-5.3-flash | OpenRouter | Standard | 22/26 | 28/28 | 33/33 | 41/41 | single_clear_score, tetris_score, level_up, level_multiplier |  |
| Qwen4 oQ4e [mlx-community] (low, KV bf16, presence 0,5, Budget 16k) · T12 | Splash 1.7.6 | low, KV bf16, presence 0,5, Budget 16k | 25/26 | 27/28 | 32/33 | 39/41 | wall_kick, autoplay | oQ4e: low, KV bf16, presence 0,5, Denk-Budget 16k |
| Qwen4 oQ4e [mlx-community] (low, KV bf16, presence 1,0, Budget 32k) · Wdh. 2 | Splash 1.7.6 | low, KV bf16, presence 1,0, Budget 32k | 26/26 | 28/28 | 32/33 | 37/41 | tspin_double, undo, save_load, bot_tetris | oQ4e: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 2) |
| Inkling-2-Mini 4bit [mlx-community] | Splash 1.7.6 | low, 64k, **KV bf16**, cached-states exact | 26/26 | 28/28 | 32/33 | 37/41 | tspin_double, bot_tetris, bot_fit, autoplay | C/D-Limit 30 min, aber innerhalb der alten Limits fertig |
| Qwen4 abliterated Mix-33G GGUF [orcarouter] | llama.cpp b12974 | low, 128k, Ausgabe 64k | 23/26 | 28/28 | 33/33 | 39/41 | tetris_score, level_up, level_multiplier, bot_tetris, bot_fit |  |
| Qwen4 oQ4e [mlx-community] (low, KV bf16, presence 1,0, Budget 16k) · Wdh. 3 | Splash 1.7.6 | low, KV bf16, presence 1,0, Budget 16k | 25/26 | 27/28 | 31/33 | 39/41 | wall_kick, tspin_double | oQ4e: low, KV bf16, presence 1.0, Budget 16384 (Wdh. 3) |
| Qwen4 abliterated MLX-43GB [orcarouter] (low, KV bf16, presence 1,0, Budget 32k) · Wdh. 1 | Splash 1.7.6 | low, KV bf16, presence 1,0, Budget 32k | 25/26 | 27/28 | 31/33 | 39/41 | hold, tspin_double | abliterated-MLX-43GB: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 1) |
| Qwen4 oQ4e [mlx-community] (low, KV bf16, presence 1,0, Budget 32k) · Wdh. 1 | Splash 1.7.6 | low, KV bf16, presence 1,0, Budget 32k | 25/26 | 27/28 | 32/33 | 38/41 | board_drawn, save_load, bot_tetris | oQ4e: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 1) |
| Qwen4 oQ4e [mlx-community] (low, KV bf16, presence 0,5, Budget 16k) · Wdh. 1 | Splash 1.7.6 | low, KV bf16, presence 0,5, Budget 16k | 25/26 | 28/28 | 30/33 | 37/41 | board_drawn, combo, back_to_back, tspin_double, undo | oQ4e: low, KV bf16, presence 0.5, Budget 16384 (Wdh. 1) |
| Qwen4 oQ4e [mlx-community] (low, KV int8, presence 1,0, Budget 16k) · Wdh. 1 | Splash 1.7.6 | low, KV int8, presence 1,0, Budget 16k | 25/26 | 27/28 | 30/33 | 38/41 | wall_kick, tspin_double, garbage | oQ4e: low, KV int8, presence 1.0, Budget 16384 (Wdh. 1) |
| Qwen4 6bit [mlx-community] (low, KV bf16, presence 1,0, Budget 16k) · Wdh. 2 | Splash 1.7.6 | low, KV bf16, presence 1,0, Budget 16k | 26/26 | 28/28 | 30/33 | 36/41 | queue, combo, tspin_double, save_load, bot_fit | 6bit: low, KV bf16, presence 1.0, Budget 16384 (Wdh. 2) |
| Qwen4 oQ4e [mlx-community] (low, KV bf16, presence 1,5, Budget 16k) · T10 | Splash 1.7.6 | low, KV bf16, presence 1,5, Budget 16k | 24/26 | 26/28 | 31/33 | 39/41 | wall_kick, seven_bag, tspin_double | oQ4e: low, KV bf16, presence 1,5, Denk-Budget 16k |
| Qwen4 oQ4e [mlx-community] (low, KV bf16, presence 1,0, Budget 16k) · T8 | Splash 1.7.6 | low, KV bf16, presence 1,0, Budget 16k | 26/26 | 28/28 | 29/33 | 36/41 | level_multiplier, combo, back_to_back, tspin_double, stats | oQ4e: low, KV bf16, presence 1,0, Denk-Budget 16k |
| Qwen4 4bit [mlx-community] (low, KV bf16, presence 1,0, Budget 16k) · T1 | Splash 1.7.6 | low, KV bf16, presence 1,0, Budget 16k | 25/26 | 27/28 | 29/33 | 38/41 | size, combo, back_to_back, tspin_double, save_load | low, KV bf16, presence 1,0, Denk-Budget 16k |
| Qwen4 oQ4e [mlx-community] (high, KV bf16, presence 1,0, Budget 32k) · T11 | Splash 1.7.6 | high, KV bf16, presence 1,0, Budget 32k | 26/26 | 26/28 | 33/33 | 33/41 | pause, highscore, seed, undo, save_load, bot_tetris, bot_fit, autoplay, rot180, stats | oQ4e: high, KV bf16, presence 1,0, Denk-Budget 32k |
| Qwen4 4bit [mlx-community] | Splash 1.7.6 | low, 128k, KV int8 | 26/26 | 28/28 | 29/33 | 34/41 | queue, combo, back_to_back, tspin_double, save_load, bot_tetris, bot_fit |  |
| Qwen4 Uncensored Q8_0 GGUF [dealignai] (low, KV bf16, presence 1,0, Budget 32k) · Wdh. 1 | Splash 1.7.6 | low, KV bf16, presence 1,0, Budget 32k | 23/26 | 25/28 | 30/33 | 38/41 | animates, input, board_drawn | dealignai-q8: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 1) |
| GPT-5.6-luna | OpenRouter | Standard | 25/26 | 27/28 | 28/33 | 36/41 | wall_kick, restart, pause, queue, tspin_double |  |
| Qwen4 6bit [mlx-community] (low, KV bf16, presence 1,0, Budget 16k) · Wdh. 3 | Splash 1.7.6 | low, KV bf16, presence 1,0, Budget 16k | 25/26 | 27/28 | 28/33 | 31/41 | hold, queue, combo, back_to_back, tspin_double, seed, undo, save_load, bot_tetris, autoplay | 6bit: low, KV bf16, presence 1.0, Budget 16384 (Wdh. 3) |
| Inkling-2-Mini 4bit [mlx-community] | Splash 1.7.5 | low, 64k, KV int8 | 24/26 | 26/28 | 26/33 | 34/41 | rotation, no_js_errors, tspin_double, animates, input, hard_drop, board_drawn |  |
| Qwen4 MXFP4 [Chungulus] (low, KV bf16, presence 1,0, Budget 32k) · Wdh. 1 | Splash 1.7.6 | low, KV bf16, presence 1,0, Budget 32k | 25/26 | 25/28 | 27/33 | 30/41 | wall_kick, game_over, restart, level_multiplier, back_to_back, tspin_double, save_load, bot_tetris, bot_fit, autoplay, rot180 | MXFP4: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 1) |
| Claude Sonnet 4.6 | OpenRouter | Standard | 21/26 | 22/28 | 24/33 | 30/41 | wall_kick, single_clear_score, tetris_score, level_up, level_multiplier, highscore, combo, back_to_back, tspin_double, undo, stats | +0,66 $ für einen verworfenen ersten Lauf |
| Qwen4 4bit [mlx-community] | oMLX 0.8.5 | low, 128k, Ausgabe 64k | 22/26 | 25/28 | 24/33 | 24/41 | ghost, hold, seven_bag, size, level_multiplier, queue, combo, back_to_back, tspin_double, garbage, seed, undo, save_load, bot_tetris, bot_fit, autoplay, rot180, stats | früher Stand am Tag der Veröffentlichung; C/D ohne Limit |
| Qwen4 6bit [mlx-community] (low, KV bf16, presence 1,0, Budget 32k, ohne Unteragenten) · Wdh. 1 | Splash 1.7.6 | low, KV bf16, presence 1,0, Budget 32k, ohne Unteragenten | 18/26 | 18/28 | 20/33 | 25/41 | walls, rotation, wall_kick, tetris_score, level_up, level_multiplier, restart, input, pause, highscore, combo, back_to_back, tspin_double, undo, rot180, stats | 6bit: low, KV bf16, presence 1.0, Budget 32768, ohne Unteragenten (Wdh. 1) |
| Qwen4 Uncensored MXFP4 [Chungulus] (low, KV bf16, presence 1,0, Budget 32k) · Wdh. 1 | Splash 1.7.6 | low, KV bf16, presence 1,0, Budget 32k | 20/26 | 21/28 | 1/33 | 1/41 | seven_bag, no_js_errors, animates, input, board_drawn, single_clear_score, api, renders, state_api, hard_drop, palette, size, game_over | MXFP4-uncensored: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 1) |
| Qwen4 6bit [mlx-community] (low, KV bf16, presence 1,0, Budget 32k) · Wdh. 2 | Splash 1.7.6 | low, KV bf16, presence 1,0, Budget 32k | 1/26 | 1/28 | 1/33 | 36/41 | api, no_js_errors, renders, animates, state_api, input, hard_drop, board_drawn, palette, size, game_over, hold, pause, combo, undo | 6bit: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 2) |
| Qwen4 oQ4e [mlx-community] (low, KV bf16, presence 1,0, Budget 16k) · Wdh. 1 | Splash 1.7.6 | low, KV bf16, presence 1,0, Budget 16k | 0/26 | 0/28 | 0/33 | 0/41 | – | oQ4e: low, KV bf16, presence 1.0, Budget 16384 (Wdh. 1) |

## Tuning: Qwen4 4bit auf Splash 1.7.6

Ziel: optimale Einstellung für Qwen4-35B-A3B 4bit (mlx-community) auf Splash. Alle Läufe Runde 5, Limits A 30 / B 20 / C, D ohne.

| # | Modell | Einstellung | Splash-Argumente | A | B | C | D | Punkte | Dauer | Tokens | Ø tok/s | RAM Spitze | Ergebnis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | Qwen4 4bit [mlx-community] | low, KV bf16, presence 1,0, Denk-Budget 16k | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 16384` | 25/26 | 27/28 | 29/33 | 38/41 | 119/128 | 47,5 min | 424k | 151 | – | komplett |
| T8 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV bf16, presence 1,0, Denk-Budget 16k | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 16384` | 26/26 | 28/28 | 29/33 | 36/41 | 119/128 | 13,4 min | 102k | 128 | – | komplett |
| T9 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV bf16, presence 0, ohne Budget | `--default-reasoning-effort low --kv-format bf16 --cached-states exact` | – | – | – | – | 0/128 | 5,4 min | 66k | 204 | – | Abbruch (no_file) |
| T10 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV bf16, presence 1,5, Denk-Budget 16k | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.5 --thinking-token-budget 16384` | 24/26 | 26/28 | 31/33 | 39/41 | 120/128 | 48,7 min | 59k | 197 | – | komplett |
| T11 | Qwen4 oQ4e [mlx-community] | oQ4e: high, KV bf16, presence 1,0, Denk-Budget 32k | `--default-reasoning-effort high --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768` | 26/26 | 26/28 | 33/33 | 33/41 | 118/128 | 15,2 min | 172k | 190 | – | komplett |
| T12 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV bf16, presence 0,5, Denk-Budget 16k | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=0.5 --thinking-token-budget 16384` | 25/26 | 27/28 | 32/33 | 39/41 | 123/128 | 4,2 min | 51k | 210 | – | komplett |
| T13 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV int8, presence 1,0, Denk-Budget 16k | `--default-reasoning-effort low --sampling-default presence_penalty=1.0 --thinking-token-budget 16384` | 26/26 | 28/28 | 32/33 | 40/41 | 126/128 | 6,5 min | 66k | 175 | – | komplett |
| T14 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV bf16, presence 1,0, Denk-Budget 32k | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768` | 26/26 | 28/28 | 33/33 | 41/41 | 128/128 | 13,7 min | 129k | 159 | – | komplett |
| T6 | Qwen4 abliterated Mix-33G GGUF [orcarouter] | abliterated: low, KV bf16 (sonst wie gestern, 126/128) | `--default-reasoning-effort low --kv-format bf16 --cached-states exact` | 25/26 | 27/28 | 32/33 | 41/41 | 125/128 | 8,5 min | 77k | 154 | – | komplett |
| T7 | Qwen4 abliterated Mix-33G GGUF [orcarouter] | abliterated: low, KV bf16, presence 1,0, Denk-Budget 16k | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 16384` | 26/26 | 28/28 | 32/33 | 40/41 | 126/128 | 5,6 min | 48k | 146 | 27 GB | komplett |
| Wdh. 1 | Qwen4 oQ6e [mlx-community] | oQ6e: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 1) | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768` | 26/26 | 28/28 | 33/33 | 41/41 | 128/128 | 14,8 min | 123k | 140 | 41 GB | komplett |
| Wdh. 1 | Qwen4 6bit [mlx-community] | 6bit: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 1) | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768` | 26/26 | 28/28 | 33/33 | 41/41 | 128/128 | 7,5 min | 71k | 161 | 36 GB | komplett |
| Wdh. 1 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 1) | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768` | 25/26 | 27/28 | 32/33 | 38/41 | 122/128 | 38,2 min | 149k | 66 | 36 GB | komplett |
| Wdh. 1 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV int8, presence 1.0, Budget 32768 (Wdh. 1) | `--default-reasoning-effort low --sampling-default presence_penalty=1.0 --thinking-token-budget 32768` | 26/26 | 28/28 | 32/33 | 39/41 | 125/128 | 20,6 min | 144k | 118 | 29 GB | komplett |
| Wdh. 1 | Qwen4 6bit [mlx-community] | 6bit: low, KV bf16, presence 1.0, Budget 16384 (Wdh. 1) | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 16384` | 26/26 | 28/28 | 33/33 | 41/41 | 128/128 | 23,8 min | 106k | 75 | 43 GB | komplett |
| Wdh. 1 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV bf16, presence 1.0, Budget 16384 (Wdh. 1) | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 16384` | 0/26 | 0/28 | 0/33 | 0/41 | 0/128 | 16,2 min | 107k | 111 | 32 GB | komplett |
| Wdh. 2 | Qwen4 6bit [mlx-community] | 6bit: low, KV bf16, presence 1.0, Budget 16384 (Wdh. 2) | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 16384` | 26/26 | 28/28 | 30/33 | 36/41 | 120/128 | 19,3 min | 115k | 101 | 41 GB | komplett |
| Wdh. 2 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV bf16, presence 1.0, Budget 16384 (Wdh. 2) | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 16384` | 26/26 | 28/28 | 33/33 | 41/41 | 128/128 | 8,0 min | 58k | 124 | 27 GB | komplett |
| Wdh. 2 | Qwen4 6bit [mlx-community] | 6bit: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 2) | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768` | 1/26 | 1/28 | 1/33 | 36/41 | 39/128 | 9,1 min | 63k | 117 | 36 GB | komplett |
| Wdh. 2 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 2) | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768` | 26/26 | 28/28 | 32/33 | 37/41 | 123/128 | 12,4 min | 92k | 126 | 31 GB | komplett |
| Wdh. 3 | Qwen4 6bit [mlx-community] | 6bit: low, KV bf16, presence 1.0, Budget 16384 (Wdh. 3) | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 16384` | 25/26 | 27/28 | 28/33 | 31/41 | 111/128 | 17,1 min | 128k | 127 | 43 GB | komplett |
| Wdh. 3 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV bf16, presence 1.0, Budget 16384 (Wdh. 3) | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 16384` | 25/26 | 27/28 | 31/33 | 39/41 | 122/128 | 12,8 min | 106k | 142 | 34 GB | komplett |
| Wdh. 3 | Qwen4 6bit [mlx-community] | 6bit: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 3) | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768` | 26/26 | 28/28 | 33/33 | 41/41 | 128/128 | 7,4 min | 46k | 106 | 34 GB | komplett |
| Wdh. 3 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 3) | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768` | 26/26 | 28/28 | 32/33 | 38/41 | 124/128 | 14,1 min | 110k | 133 | 37 GB | komplett |
| Wdh. 1 | Qwen4 6bit [mlx-community] | 6bit: low, KV bf16, presence 1.0, Budget 32768, ohne Unteragenten (Wdh. 1) | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768` | 18/26 | 18/28 | 20/33 | 25/41 | 81/128 | 15,5 min | 120k | 131 | 41 GB | komplett |
| Wdh. 1 | Qwen4 6bit [mlx-community] | 6bit: low, KV bf16, presence 1.0, Budget 32768, Temp 0.6 (Wdh. 1) | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768 --sampling-default temperature=0.6` | 26/26 | 28/28 | 31/33 | 39/41 | 124/128 | 7,3 min | 63k | 147 | 34 GB | komplett |
| Wdh. 1 | Qwen4 6bit [mlx-community] | 6bit: low, KV bf16, presence 1.0, Budget 24576 (Wdh. 1) | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 24576` | 26/26 | 28/28 | 33/33 | 37/41 | 124/128 | 16,5 min | 133k | 137 | 39 GB | komplett |
| Wdh. 1 | Qwen4 abliterated MLX-43GB [orcarouter] | abliterated-MLX-43GB: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 1) | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768` | 25/26 | 27/28 | 31/33 | 39/41 | 122/128 | 14,2 min | 107k | 128 | 44 GB | komplett |
| Wdh. 1 | Qwen4 Uncensored MXFP4 [Chungulus] | MXFP4-uncensored: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 1) | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768` | 20/26 | 21/28 | 1/33 | 1/41 | 43/128 | 19,3 min | 130k | 114 | 65 GB | komplett |
| Wdh. 1 | Qwen4 MXFP4 [Chungulus] | MXFP4: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 1) | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768` | 25/26 | 25/28 | 27/33 | 30/41 | 107/128 | 20,4 min | 193k | 160 | 36 GB | komplett |
| Wdh. 1 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV int8, presence 1.0, Budget 16384 (Wdh. 1) | `--default-reasoning-effort low --sampling-default presence_penalty=1.0 --thinking-token-budget 16384` | 25/26 | 27/28 | 30/33 | 38/41 | 120/128 | 17,8 min | 145k | 137 | 29 GB | komplett |
| Wdh. 1 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV int8, presence 0.5, Budget 16384 (Wdh. 1) | `--default-reasoning-effort low --sampling-default presence_penalty=0.5 --thinking-token-budget 16384` | 26/26 | 28/28 | 32/33 | 40/41 | 126/128 | 10,7 min | 102k | 161 | 26 GB | komplett |
| Wdh. 1 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV bf16, presence 0.5, Budget 16384 (Wdh. 1) | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=0.5 --thinking-token-budget 16384` | 25/26 | 28/28 | 30/33 | 37/41 | 120/128 | 15,9 min | 130k | 139 | 34 GB | komplett |
| Wdh. 1 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV bf16, presence 0.25, Budget 16384 (Wdh. 1) | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=0.25 --thinking-token-budget 16384` | 26/26 | 28/28 | 33/33 | 41/41 | 128/128 | 8,7 min | 75k | 146 | 30 GB | komplett |
| Wdh. 1 | Qwen4 oQ4e [mlx-community] | oQ4e: high, KV bf16, presence 0.5, Budget 32768 (Wdh. 1) | `--default-reasoning-effort high --kv-format bf16 --cached-states exact --sampling-default presence_penalty=0.5 --thinking-token-budget 32768` | 26/26 | 28/28 | 31/33 | 39/41 | 124/128 | 16,5 min | 144k | 147 | 33 GB | komplett |
| Wdh. 1 | Qwen4 Uncensored Q8_0 GGUF [dealignai] | dealignai-q8: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 1) | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768` | 23/26 | 25/28 | 30/33 | 38/41 | 116/128 | 6,6 min | 47k | 122 | 45 GB | komplett |
| Wdh. 2 | Qwen4 Uncensored Q8_0 GGUF [dealignai] | dealignai-q8: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 2) | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768` | 26/26 | 28/28 | 32/33 | 40/41 | 126/128 | 5,9 min | 56k | 159 | 44 GB | komplett |
| Wdh. 2 | Qwen4 6bit [mlx-community] | 6bit: low, KV bf16, presence 1.0, Budget 32768, Temp 0.6 (Wdh. 2) | `--default-reasoning-effort low --kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768 --sampling-default temperature=0.6` | 26/26 | 28/28 | 31/33 | 39/41 | 124/128 | 8,0 min | 62k | 131 | 35 GB | komplett |

### Auswertung je Aufgabe: geschriebene Tokens und Denk-Tokens

Je Aufgabe: Punkte · Ausgabe-Tokens / Denk-Tokens (in Tausend) · Schritte. „Größter Denkblock“ = längstes Nachdenken in einer einzelnen Antwort; **fett**, wenn es das Denk-Budget erreicht hat (Denken wurde abgeschnitten).

| # | Modell | Einstellung | A | B | C | D | Ausgabe gesamt | Denken gesamt | größter Denkblock |
|---|---|---|---|---|---|---|---|---|---|
| T1 | Qwen4 4bit [mlx-community] | low, KV bf16, presence 1,0, Denk-Budget 16k | 25 · 26k / 127k · 73 | 27 · 12k / 42k · 19 | 29 · 22k / 96k · 50 | 38 · 33k / 66k · 85 | 92k | 331k | **16,4k** |
| T8 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV bf16, presence 1,0, Denk-Budget 16k | 26 · 7k / 22k · 9 | 28 · 3k / 6k · 9 | 29 · 9k / 22k · 22 | 36 · 12k / 22k · 34 | 30k | 71k | **16,4k** |
| T10 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV bf16, presence 1,5, Denk-Budget 16k | 24 · 5k / 0k · 2 | 26 · 4k / 3k · 14 | 31 · 7k / 9k · 2 | 39 · 12k / 20k · 5 | 27k | 32k | 11,1k |
| T11 | Qwen4 oQ4e [mlx-community] | oQ4e: high, KV bf16, presence 1,0, Denk-Budget 32k | 26 · 23k / 50k · 10 | 26 · 0k / 21k · 1 | 33 · 17k / 33k · 14 | 33 · 0k / 27k · 1 | 40k | 131k | **32,8k** |
| T12 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV bf16, presence 0,5, Denk-Budget 16k | 25 · 6k / 0k · 2 | 27 · 3k / 1k · 6 | 32 · 8k / 6k · 9 | 39 · 10k / 17k · 15 | 27k | 24k | 13,7k |
| T13 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV int8, presence 1,0, Denk-Budget 16k | 26 · 6k / 1k · 2 | 28 · 4k / 5k · 9 | 32 · 9k / 14k · 17 | 40 · 11k / 17k · 20 | 30k | 37k | 10,5k |
| T14 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV bf16, presence 1,0, Denk-Budget 32k | 26 · 7k / 28k · 11 | 28 · 6k / 14k · 11 | 33 · 9k / 27k · 8 | 41 · 9k / 28k · 14 | 31k | 98k | 23,3k |
| T6 | Qwen4 abliterated Mix-33G GGUF [orcarouter] | abliterated: low, KV bf16 (sonst wie gestern, 126/128) | 25 · 4k / 13k · 3 | 27 · 3k / 3k · 6 | 32 · 8k / 18k · 7 | 41 · 6k / 22k · 6 | 21k | 56k | 13,1k |
| T7 | Qwen4 abliterated Mix-33G GGUF [orcarouter] | abliterated: low, KV bf16, presence 1,0, Denk-Budget 16k | 26 · 4k / 8k · 2 | 28 · 2k / 3k · 7 | 32 · 6k / 8k · 11 | 40 · 9k / 8k · 4 | 21k | 27k | 7,8k |
| Wdh. 1 | Qwen4 oQ6e [mlx-community] | oQ6e: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 1) | 26 · 6k / 28k · 3 | 28 · 6k / 10k · 13 | 33 · 9k / 28k · 11 | 41 · 12k / 25k · 11 | 33k | 90k | 27,6k |
| Wdh. 1 | Qwen4 6bit [mlx-community] | 6bit: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 1) | 26 · 5k / 6k · 5 | 28 · 5k / 3k · 6 | 33 · 8k / 10k · 3 | 41 · 10k / 23k · 13 | 28k | 43k | 11,7k |
| Wdh. 1 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 1) | 25 · 8k / 23k · 4 | 27 · 3k / 8k · 4 | 32 · 8k / 37k · 7 | 38 · 16k / 46k · 57 | 35k | 114k | 26,6k |
| Wdh. 1 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV int8, presence 1.0, Budget 32768 (Wdh. 1) | 26 · 6k / 34k · 5 | 28 · 5k / 11k · 8 | 32 · 10k / 30k · 13 | 39 · 11k / 37k · 30 | 32k | 112k | **32,8k** |
| Wdh. 1 | Qwen4 6bit [mlx-community] | 6bit: low, KV bf16, presence 1.0, Budget 16384 (Wdh. 1) | 26 · 6k / 17k · 2 | 28 · 5k / 4k · 10 | 33 · 8k / 15k · 17 | 41 · 10k / 41k · 15 | 29k | 77k | **16,4k** |
| Wdh. 1 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV bf16, presence 1.0, Budget 16384 (Wdh. 1) | 0 · 6k / 17k · 2 | 0 · 6k / 13k · 3 | 0 · 10k / 26k · 8 | 0 · 16k / 14k · 12 | 38k | 69k | **16,4k** |
| Wdh. 2 | Qwen4 6bit [mlx-community] | 6bit: low, KV bf16, presence 1.0, Budget 16384 (Wdh. 2) | 26 · 9k / 22k · 8 | 28 · 3k / 10k · 5 | 30 · 10k / 21k · 11 | 36 · 11k / 29k · 30 | 33k | 82k | **16,4k** |
| Wdh. 2 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV bf16, presence 1.0, Budget 16384 (Wdh. 2) | 26 · 5k / 9k · 2 | 28 · 3k / 3k · 5 | 33 · 7k / 8k · 2 | 41 · 11k / 13k · 5 | 25k | 33k | 12,3k |
| Wdh. 2 | Qwen4 6bit [mlx-community] | 6bit: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 2) | 1 · 8k / 7k · 12 | 1 · 3k / 4k · 5 | 1 · 7k / 9k · 7 | 36 · 9k / 15k · 13 | 27k | 36k | 13,5k |
| Wdh. 2 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 2) | 26 · 4k / 16k · 3 | 28 · 6k / 6k · 19 | 32 · 7k / 13k · 8 | 37 · 11k / 30k · 19 | 28k | 64k | 24,8k |
| Wdh. 3 | Qwen4 6bit [mlx-community] | 6bit: low, KV bf16, presence 1.0, Budget 16384 (Wdh. 3) | 25 · 7k / 17k · 3 | 27 · 3k / 4k · 6 | 28 · 10k / 34k · 32 | 31 · 14k / 40k · 19 | 34k | 94k | **16,4k** |
| Wdh. 3 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV bf16, presence 1.0, Budget 16384 (Wdh. 3) | 25 · 6k / 18k · 5 | 27 · 4k / 4k · 13 | 31 · 11k / 20k · 10 | 39 · 15k / 28k · 36 | 35k | 71k | **16,4k** |
| Wdh. 3 | Qwen4 6bit [mlx-community] | 6bit: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 3) | 26 · 5k / 7k · 3 | 28 · 3k / 3k · 7 | 33 · 6k / 6k · 4 | 41 · 10k / 6k · 3 | 24k | 22k | 6,9k |
| Wdh. 3 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 3) | 26 · 10k / 25k · 21 | 28 · 5k / 4k · 14 | 32 · 12k / 13k · 31 | 38 · 13k / 29k · 40 | 39k | 71k | 20,7k |
| Wdh. 1 | Qwen4 6bit [mlx-community] | 6bit: low, KV bf16, presence 1.0, Budget 32768, ohne Unteragenten (Wdh. 1) | 18 · 6k / 34k · 3 | 18 · 6k / 11k · 16 | 20 · 9k / 24k · 20 | 25 · 9k / 19k · 13 | 32k | 88k | **32,8k** |
| Wdh. 1 | Qwen4 6bit [mlx-community] | 6bit: low, KV bf16, presence 1.0, Budget 32768, Temp 0.6 (Wdh. 1) | 26 · 4k / 14k · 2 | 28 · 3k / 3k · 3 | 31 · 7k / 11k · 3 | 39 · 11k / 10k · 4 | 25k | 38k | 14,0k |
| Wdh. 1 | Qwen4 6bit [mlx-community] | 6bit: low, KV bf16, presence 1.0, Budget 24576 (Wdh. 1) | 26 · 5k / 14k · 2 | 28 · 4k / 3k · 9 | 33 · 10k / 24k · 14 | 37 · 11k / 62k · 15 | 30k | 103k | 24,5k |
| Wdh. 1 | Qwen4 abliterated MLX-43GB [orcarouter] | abliterated-MLX-43GB: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 1) | 25 · 7k / 11k · 4 | 27 · 5k / 9k · 17 | 31 · 9k / 23k · 22 | 39 · 16k / 26k · 28 | 38k | 70k | 10,0k |
| Wdh. 1 | Qwen4 Uncensored MXFP4 [Chungulus] | MXFP4-uncensored: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 1) | 20 · 8k / 67k · 15 | 21 · 5k / 6k · 24 | 1 · 9k / 10k · 10 | 1 · 11k / 13k · 39 | 34k | 96k | **32,8k** |
| Wdh. 1 | Qwen4 MXFP4 [Chungulus] | MXFP4: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 1) | 25 · 11k / 66k · 7 | 25 · 4k / 10k · 11 | 27 · 10k / 32k · 24 | 30 · 13k / 47k · 25 | 37k | 155k | **32,8k** |
| Wdh. 1 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV int8, presence 1.0, Budget 16384 (Wdh. 1) | 25 · 12k / 17k · 4 | 27 · 4k / 10k · 11 | 30 · 13k / 58k · 15 | 38 · 10k / 21k · 10 | 39k | 106k | **16,4k** |
| Wdh. 1 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV int8, presence 0.5, Budget 16384 (Wdh. 1) | 26 · 8k / 28k · 10 | 28 · 5k / 10k · 5 | 32 · 6k / 18k · 6 | 40 · 9k / 17k · 7 | 29k | 73k | **16,4k** |
| Wdh. 1 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV bf16, presence 0.5, Budget 16384 (Wdh. 1) | 25 · 5k / 18k · 4 | 28 · 4k / 7k · 13 | 30 · 9k / 36k · 23 | 37 · 11k / 38k · 20 | 30k | 100k | **16,4k** |
| Wdh. 1 | Qwen4 oQ4e [mlx-community] | oQ4e: low, KV bf16, presence 0.25, Budget 16384 (Wdh. 1) | 26 · 5k / 6k · 3 | 28 · 5k / 5k · 14 | 33 · 8k / 18k · 9 | 41 · 10k / 20k · 7 | 26k | 48k | **16,4k** |
| Wdh. 1 | Qwen4 oQ4e [mlx-community] | oQ4e: high, KV bf16, presence 0.5, Budget 32768 (Wdh. 1) | 26 · 6k / 18k · 2 | 28 · 5k / 6k · 9 | 31 · 10k / 28k · 9 | 39 · 14k / 56k · 12 | 36k | 108k | **32,8k** |
| Wdh. 1 | Qwen4 Uncensored Q8_0 GGUF [dealignai] | dealignai-q8: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 1) | 23 · 4k / 6k · 2 | 25 · 2k / 1k · 6 | 30 · 5k / 9k · 8 | 38 · 9k / 11k · 17 | 20k | 27k | 8,4k |
| Wdh. 2 | Qwen4 Uncensored Q8_0 GGUF [dealignai] | dealignai-q8: low, KV bf16, presence 1.0, Budget 32768 (Wdh. 2) | 26 · 5k / 6k · 2 | 28 · 3k / 2k · 4 | 32 · 7k / 8k · 2 | 40 · 12k / 13k · 5 | 27k | 29k | 10,5k |
| Wdh. 2 | Qwen4 6bit [mlx-community] | 6bit: low, KV bf16, presence 1.0, Budget 32768, Temp 0.6 (Wdh. 2) | 26 · 4k / 15k · 3 | 28 · 3k / 3k · 6 | 31 · 5k / 10k · 9 | 39 · 7k / 14k · 7 | 20k | 42k | 14,1k |

### Zusammenfassung je Einstellung (alle Wiederholungen)

„Durchgelaufen“ = alle vier Aufgaben mit Ergebnis, ohne Denkschleife. Punkte und Dauer als Median (kleinster–größter Wert) der durchgelaufenen Läufe.

| Modell | Denkstufe | Splash-Argumente | Läufe | durchgelaufen | Punkte | Dauer (min) | Tokens |
|---|---|---|---|---|---|---|---|
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` | low | `--kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 16384` | 4 | 4/4 | 120 (0–128) | 13,1 (8,0–16,2) | 104k (58k–107k) |
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` | low | `--kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768` | 4 | 4/4 | 124 (122–128) | 13,9 (12,4–38,2) | 119k (92k–149k) |
| `mlx-community/Qwen4-35B-A3B-oQ6e-mtp` | low | `--kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768` | 1 | 1/1 | 128 | 14,8 | 123k |
| `mlx-community/Qwen4-35B-A3B-6bit` | low | `--kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768` | 3 | 3/3 | 128 (39–128) | 7,5 (7,4–9,1) | 63k (46k–71k) |
| `mlx-community/Qwen4-35B-A3B-6bit` | low | `--kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 16384` | 3 | 3/3 | 120 (111–128) | 19,3 (17,1–23,8) | 115k (106k–128k) |
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` | low | `--kv-format bf16 --cached-states exact --sampling-default presence_penalty=0.25 --thinking-token-budget 16384` | 1 | 1/1 | 128 | 8,7 | 75k |
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` | low | `--sampling-default presence_penalty=1.0 --thinking-token-budget 16384` | 2 | 2/2 | 123 (120–126) | 12,2 (6,5–17,8) | 106k (66k–145k) |
| `local/qwen4-35b-a3b-abliterated` | low | `--kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 16384` | 1 | 1/1 | 126 | 5,6 | 48k |
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` | low | `--sampling-default presence_penalty=0.5 --thinking-token-budget 16384` | 1 | 1/1 | 126 | 10,7 | 102k |
| `local/qwen4-35b-a3b-uncensored-dealignai-q8_0` | low | `--kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768` | 2 | 2/2 | 121 (116–126) | 6,3 (5,9–6,6) | 52k (47k–56k) |
| `local/qwen4-35b-a3b-abliterated` | low | `--kv-format bf16 --cached-states exact` | 1 | 1/1 | 125 | 8,5 | 77k |
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` | low | `--sampling-default presence_penalty=1.0 --thinking-token-budget 32768` | 1 | 1/1 | 125 | 20,6 | 144k |
| `mlx-community/Qwen4-35B-A3B-6bit` | low | `--kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768 --sampling-default temperature=0.6` | 2 | 2/2 | 124 (124–124) | 7,7 (7,3–8,0) | 62k (62k–63k) |
| `mlx-community/Qwen4-35B-A3B-6bit` | low | `--kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 24576` | 1 | 1/1 | 124 | 16,5 | 133k |
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` | high | `--kv-format bf16 --cached-states exact --sampling-default presence_penalty=0.5 --thinking-token-budget 32768` | 1 | 1/1 | 124 | 16,5 | 144k |
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` | low | `--kv-format bf16 --cached-states exact --sampling-default presence_penalty=0.5 --thinking-token-budget 16384` | 2 | 2/2 | 122 (120–123) | 10,0 (4,2–15,9) | 90k (51k–130k) |
| `orcarouter/Qwen4-35B-A3B-abliterated-MLX-43GB` | low | `--kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768` | 1 | 1/1 | 122 | 14,2 | 107k |
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` | low | `--kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.5 --thinking-token-budget 16384` | 1 | 1/1 | 120 | 48,7 | 59k |
| `mlx-community/Qwen4-35B-A3B-4bit` | low | `--kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 16384` | 1 | 1/1 | 119 | 47,5 | 424k |
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` | high | `--kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768` | 1 | 1/1 | 118 | 15,2 | 172k |
| `Chungulus/Qwen4-35B-A3B-MLX-MXFP4` | low | `--kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768` | 1 | 1/1 | 107 | 20,4 | 193k |
| `mlx-community/Qwen4-35B-A3B-6bit` | low | `--kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768 [task: deny]` | 1 | 1/1 | 81 | 15,5 | 120k |
| `Chungulus/Qwen4-35B-A3B-Uncensored-MLX-MXFP4` | low | `--kv-format bf16 --cached-states exact --sampling-default presence_penalty=1.0 --thinking-token-budget 32768` | 1 | 1/1 | 43 | 19,3 | 130k |
| `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` | low | `--kv-format bf16 --cached-states exact` | 1 | 0/1 | – | – | – |

## Modelle: Kurzname → vollständiger Name

Die Tabellen oben verwenden Kurznamen. Hier die genauen Namen (Hugging-Face-Repository bzw. OpenRouter-Modell-ID) mit Link. Weitere Angaben aus LM Studio: [02-modelle.md](02-modelle.md).

| Kurzname | vollständiger Name | Format | Link |
|---|---|---|---|
| Qwen4 6bit [mlx-community] | `mlx-community/Qwen4-35B-A3B-6bit` | MLX, 6 Bit | [huggingface.co/mlx-community/Qwen4-35B-A3B-6bit](https://huggingface.co/mlx-community/Qwen4-35B-A3B-6bit) |
| Qwen4 oQ4e [mlx-community] | `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` | MLX, oQ4e (gemischt, Ø 4,8 Bit) | [huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp](https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp) |
| Qwen4 oQ6e [mlx-community] | `mlx-community/Qwen4-35B-A3B-oQ6e-mtp` | MLX, oQ6e (gemischt) | [huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp](https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp) |
| Qwen4 4bit [mlx-community] | `mlx-community/Qwen4-35B-A3B-4bit` | MLX, 4 Bit | [huggingface.co/mlx-community/Qwen4-35B-A3B-4bit](https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit) |
| Qwen4 MXFP4 [Chungulus] | `Chungulus/Qwen4-35B-A3B-MLX-MXFP4` | MLX, MXFP4 | [huggingface.co/Chungulus/Qwen4-35B-A3B-MLX-MXFP4](https://huggingface.co/Chungulus/Qwen4-35B-A3B-MLX-MXFP4) |
| Qwen4 Uncensored MXFP4 [Chungulus] | `Chungulus/Qwen4-35B-A3B-Uncensored-MLX-MXFP4` | MLX, MXFP4 | [huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-MLX-MXFP4](https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-MLX-MXFP4) |
| Qwen4 abliterated MLX-43GB [orcarouter] | `orcarouter/Qwen4-35B-A3B-abliterated-MLX-43GB` | MLX, gemischt | [huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-MLX-43GB](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-MLX-43GB) |
| Qwen4 abliterated Mix-33G GGUF [orcarouter] | `orcarouter/Qwen4-35B-A3B-abliterated-GGUF, Datei Qwen4-35B-A3B-abliterated-Mix-33G.gguf` | GGUF, gemischt | [huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF](https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF) |
| Qwen4 Uncensored Q8_0 GGUF [dealignai] | `dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF, Datei Qwen4-35B-A3B-Q8_0.gguf` | GGUF, Q8_0 (kritische Tensoren BF16) | [huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF](https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF) |
| Qwen4 Uncensored MLX-6bit [dealign] | `dealign/Qwen4-35B-A3B-UNCENSORED-MLX-6bit` | MLX für vMLX, lädt in Splash nicht | [huggingface.co/dealign/Qwen4-35B-A3B-UNCENSORED-MLX-6bit](https://huggingface.co/dealign/Qwen4-35B-A3B-UNCENSORED-MLX-6bit) |
| Qwen4 Q6_K GGUF [DevQuasar] | `DevQuasar/Qwen.Qwen4-35B-A3B-GGUF, Datei Qwen.Qwen4-35B-A3B.f16.gguf.Q6_K.gguf` | GGUF, Q6_K | [huggingface.co/DevQuasar/Qwen.Qwen4-35B-A3B-GGUF](https://huggingface.co/DevQuasar/Qwen.Qwen4-35B-A3B-GGUF) |
| Qwen4 UD-Q4_K_XL GGUF [unsloth] | `unsloth/Qwen4-35B-A3B-GGUF, Datei Qwen4-35B-A3B-UD-Q4_K_XL` | GGUF, UD-Q4_K_XL | [huggingface.co/unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF) |
| DFlash2-Draft (alle Qwen4-Läufe in Splash) | `RadixArk/Qwen4-35B-A3B-Dflash2` | MLX, Draft-Modell für spekulatives Dekodieren | [huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2) |
| Inkling-2-Mini 4bit [mlx-community] | `mlx-community/Inkling-2-Mini-4bit` | MLX, 4 Bit | [huggingface.co/mlx-community/Inkling-2-Mini-4bit](https://huggingface.co/mlx-community/Inkling-2-Mini-4bit) |
| Qwen3.8-Flash-Next IQ3_S [ISTA-DASLab, Strata] | `Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S (GSQ-RCO-Reihe von ISTA-DASLab, über die Strata-App geladen)` | GGUF, IQ3_S | [huggingface.co/ISTA-DASLab](https://huggingface.co/ISTA-DASLab) |
| Inkling-2-Mini FP4/NVFP4 [OpenRouter] | `thinkingmachines/inkling-2-mini` | Cloud, FP4/NVFP4 | [openrouter.ai/thinkingmachines/inkling-2-mini](https://openrouter.ai/thinkingmachines/inkling-2-mini) |
| Claude Sonnet 4.6 | `anthropic/claude-sonnet-4.6` | Cloud | [openrouter.ai/anthropic/claude-sonnet-4.6](https://openrouter.ai/anthropic/claude-sonnet-4.6) |
| Claude Sonnet 5 | `anthropic/claude-sonnet-5` | Cloud | [openrouter.ai/anthropic/claude-sonnet-5](https://openrouter.ai/anthropic/claude-sonnet-5) |
| GPT-5.6-luna | `openai/gpt-5.6-luna` | Cloud | [openrouter.ai/openai/gpt-5.6-luna](https://openrouter.ai/openai/gpt-5.6-luna) |
| GLM-5.3-flash | `z-ai/glm-5.3-flash` | Cloud | [openrouter.ai/z-ai/glm-5.3-flash](https://openrouter.ai/z-ai/glm-5.3-flash) |

## Nicht lauffähig

| Modell | Engine | Grund |
|---|---|---|
| Qwen4 Uncensored MLX-6bit [dealign] | Splash 1.7.6 | lädt nicht: „missing source tensor: language_model.model.layers.1.ple.conv1d.weight“. Das Modell ist für vMLX gebaut (eigener Modelltyp `qwen4_exp`, Tensornamen wie `ple.conv1d_weight`, N-Gramm-Tabelle in `ple-*.safetensors`). Nicht umgebaut, da dafür 47 GB Gewichte umgeschrieben werden müssten. |
| Qwen4 4bit [mlx-community] | LM Studio (mlx-llm 1.15.2) | lädt nicht: „Model type qwen4_moe not supported“ |
| Qwen4 Q6_K GGUF [DevQuasar] | Splash 1.7.6 | lädt nicht: Q6_K-Tensoren `hc_*_inject` nicht unterstützt |
| Qwen4 MXFP4 [Chungulus] | Splash 1.7.6 | ohne presence-Strafe: Denkschleife in A (65.536 Tokens), keine Datei; mit der T14-Einstellung (presence 1,0, Budget 32k) läuft es durch: 107/128 |
| Qwen4 4bit [mlx-community], Denkstufe **high**, presence 0 | Splash 1.7.6, KV int8 | Denkschleife in A: eine Antwort mit 131.072 Tokens (441 tok/s, 8,3 Tokens/Zyklus = sich wiederholender Text), keine Datei |
| Qwen4 4bit [mlx-community], Denkstufe **high**, presence 0 | Splash 1.7.6, KV bf16 | A: erster Entwurf (21.611 Tokens), danach Denkschleife mit 131.072 Tokens (518 tok/s, 8,9 Tokens/Zyklus), keine Datei |
| Qwen4 4bit [mlx-community], Denkstufe low | Splash 1.7.6, KV bf16 | Denkschleife gleich in der ersten Antwort von A (65.536 Tokens, 278 tok/s), keine Datei. Derselbe Aufbau mit KV int8 lief vorher sauber (117/128): Qwen4 4bit gerät zufällig in Schleifen |

## Laufende Erkenntnisse

- **KV-Cache-Genauigkeit in Splash ist entscheidend:** Inkling-2-Mini 4bit lokal kam mit KV int8 auf 110/128, mit `--kv-format bf16 --cached-states exact` auf 123/128 bei gleichem Tempo. Die Cloud-Version (FP4) erreichte 126.
- **Engine vor Quantisierung:** Qwen4 erreichte je nach Engine 95 (oMLX 0.8.5), 117 (Splash, low, int8) oder 126 (llama.cpp Q6_K).
- **Splash-Standard für Claude Code:** `--default-reasoning-effort` gilt nur für Chat/Responses, nicht für die Anthropic-Messages-API. Für Claude Code `--reasoning-effort` setzen, sonst läuft Qwen4 mit high.
- **Qwen4-Modellkarte:** Standard ist Denkstufe high mit `presence_penalty=0`; Qwen rät bei Agenten von low ab und sieht bis 256k Denk-Tokens vor. Unsere frühen Qwen4-Läufe nutzten low und 64k.
- **Qwen4 mit Denkstufe high läuft lokal weg:** Mit der Qwen-Empfehlung (high, presence 0, 128k Ausgabe) erzeugte Qwen4 4bit auf Splash in A Antworten mit 131.072 Tokens, sowohl mit KV int8 als auch bf16. Das Denken prüft dieselben SRS-Tabellen immer wieder. Mit low lief derselbe Aufbau einmal sauber (117/128), ein zweiter Versuch mit KV bf16 hing aber ebenfalls in einer Schleife – Qwen4 4bit auf Splash ist nicht stabil.
- **oQ4e (oMLX-Mischquantisierung, Ø 4,8 Bit) ist schnell und stabil:** Mit low, KV bf16, presence 1,0, Budget 16k 119/128 in 13,5 min und 102k Tokens – gleiche Punkte wie 4bit (T1), aber 3,5× schneller und mit einem Viertel der Tokens. Benötigt die chat_template.jinja und den Tokenizer aus dem 4bit-Modell (Original braucht trust_remote_code).
- **Ohne presence_penalty geraten alle Qwen4-MLX-Varianten in Denkschleifen:** oQ4e mit presence 0 und ohne Budget (T9) erzeugte in A eine Antwort mit 65.536 Tokens. Mit presence 1,0 + Budget 16k lief dasselbe Modell sauber (T8). Der Schleifenschutz ist für Qwen4 auf Splash Pflicht.
- **presence 1,5 macht oQ4e wortkarg und stört Tool-Aufrufe:** T10 (presence 1,5) kam auf 120/128 mit nur 59k Tokens (A in 2 Schritten), aber 49 min Laufzeit: Dreimal kam ein `write`-Aufruf ohne Inhalt an, opencode wartete jeweils ~15 min und brach dann ab ("Tool execution aborted"). Reine Rechenzeit unter 10 min. Vermutung: die starke Penalty verzerrt die JSON-Argumente großer Tool-Aufrufe.
- **high bei oQ4e: beste Logik, aber stille Abbrüche:** T11 (high, presence 1,0, Budget 32k) schaffte als erster Qwen4-Lauf C mit 33/33. In B und D dachte das Modell aber 21k bzw. 27k Tokens lang und beendete den Schritt dann ohne Antwort und ohne Edit (finish=stop, Ausgabe 0) – D blieb dadurch auf dem Stand von C (33/41). Ergebnis 118/128 in 15 min, ~190 tok/s.
- **presence 0,5 ist bisher der beste Wert für oQ4e:** T12 (low, KV bf16, presence 0,5, Budget 16k) kam auf 123/128 in 4,2 min mit 51k Tokens (~230 tok/s) – ohne Schleife, ohne leere Tool-Aufrufe. Fehler nur wall_kick und autoplay. Schnellster lokaler Lauf der ganzen Runde 5.
- **KV int8 schadet oQ4e nicht – bisher bester Lauf:** T13 (low, KV int8, presence 1,0, Budget 16k) kam auf 126/128 in 6,5 min mit 66k Tokens; nur tspin_double fehlt. Gleichauf mit llama.cpp Q6_K (126 in 49 min). Anders als bei Inkling ist der genaue KV-Cache bei Qwen4 oQ4e also nicht nötig – wegen Einzelläufen aber erst nach den Wiederholungen gesichert.
- **Erster fehlerfreier Lauf: 128/128.** T14 (oQ4e, low, KV bf16, presence 1,0, Denk-Budget 32k) bestand alle Prüfungen in 13,7 min mit 129k Tokens (~160 tok/s), auch tspin_double, an dem fast alle anderen Läufe scheitern. Einziger Unterschied zu T8 (119): Denk-Budget 32k statt 16k. Einzellauf – Bestätigung durch Wiederholungen steht aus.
- **abliterated GGUF auf Splash mit KV bf16: 125/128 in 8,6 min.** T6 (low, KV bf16, ohne Penalty, ohne Budget) lief ohne Denkschleife, D fehlerfrei (41/41), ~150 tok/s, 77k Tokens. Gestern mit KV int8: 126 Punkte, aber 55 min und 270k Tokens. Das abliterated-Modell braucht als einzige Qwen4-Variante keinen Schleifenschutz.
- **abliterated GGUF mit Schleifenschutz: 126/128 in 5,6 min.** T7 (low, KV bf16, presence 1,0, Budget 16k) brauchte nur 48k Tokens (~145 tok/s), einziger Fehler tspin_double. Penalty und Budget schaden dem abliterated-Modell also nicht, sie machen es eher noch knapper. Speicher-Spitzenwert des Splash-Prozesses: 27 GB.
- **oQ6e mit den T14-Einstellungen: ebenfalls 128/128.** `mlx-community/Qwen4-35B-A3B-oQ6e-mtp` (low, KV bf16, presence 1,0, Budget 32k) in 14,7 min, 123k Tokens, ~140 tok/s, RAM-Spitze 41 GB. Damit zwei fehlerfreie Läufe mit derselben Einstellung auf zwei Quantisierungen – das Budget 32k ist der Schlüssel.
- **6bit ebenfalls 128/128 – und am schnellsten:** `mlx-community/Qwen4-35B-A3B-6bit` mit den T14-Einstellungen (low, KV bf16, presence 1,0, Budget 32k) in 7,4 min, 71k Tokens, ~165 tok/s, RAM-Spitze 36 GB. Damit drei fehlerfreie Läufe auf drei Quantisierungen (oQ4e, oQ6e, 6bit) mit derselben Einstellung.
- **Erste Wiederholung von T14 (oQ4e): 122/128.** Logik bis C fehlerfrei, aber abgelegte Steine werden nur als winzige Punkte gezeichnet (board_drawn, am Screenshot geprüft: echter Darstellungsfehler, kein Testfehler). D zog sich über 27 min und 57 Schritte, Speichern/Laden und Bot-Tetris fehlen. Gesamt 38,1 min, 149k Tokens, RAM-Spitze 36 GB. Die Einstellung ist also stark, aber nicht jedes Mal fehlerfrei.
- **oQ4e mit KV int8 und Budget 32k: 125/128** in 20,5 min, 144k Tokens; einmal wurde das Budget von 32k voll ausgeschöpft. RAM-Spitze 29 GB statt 36 GB mit KV bf16 – int8 spart rund 7 GB.
- **2×2, 6bit mit Budget 16k: 128/128** in 23,8 min. Das Denken in A wurde bei 16.384 Tokens abgeschnitten, A trotzdem fehlerfrei. Dauer verlängert, weil das Modell in C einen Unteragenten (opencode-Werkzeug `task`) zum Testen startete: 8,4 min, ohne Ergebnis, da der Agent nichts ausführen darf. RAM-Spitze 43 GB (erster 6bit-Lauf: 36 GB).
- **2×2, oQ4e mit Budget 16k: 0/128.** Das Denken in A wurde bei 16.384 Tokens abgeschnitten, danach schrieb das Modell ein Spiel, das beim Start den Browser blockiert (endlose Schleife zur Laufzeit, kein Syntaxfehler). Alle Prüfungen von A bis D brechen ab; eine Neubewertung nacheinander bestätigt das. Das Modell hat den Fehler in B, C und D nicht bemerkt, da es nichts ausführen kann. Gegenstück: 6bit hatte mit demselben abgeschnittenen Denken ein fehlerfreies A.
- **2×2, 6bit mit Budget 16k, Wiederholung 2: 120/128** in 19,3 min. Das Budget griff in A und C (Denken abgeschnitten), A und B fehlerfrei, in C/D fehlen Kombo, T-Spin Double, Vorschau, Speichern/Laden und bot_fit. Erster 6bit-Lauf unter 128.
- **2×2, oQ4e mit Budget 16k, Wiederholung 2: 128/128 in 8,0 min** mit nur 58k Tokens, RAM-Spitze 27 GB. Das Budget wurde nicht erreicht (längster Denkblock 12,3k). Dieselbe Einstellung lieferte zuvor 0 und 119 Punkte – die Streuung ist riesig, und sie hängt vor allem daran, ob das Modell in A kurz oder lang nachdenkt.
- **2×2, 6bit mit Budget 32k, Wiederholung 2: 39/128** in 9,1 min. A bis C stürzten mit einem TypeError beim Start ab (je 1 Punkt), in D hat das Modell den Fehler nebenbei behoben (36/41). Das Budget wurde nicht erreicht. Auch 6bit liefert also nicht immer ein lauffähiges Spiel.
- **2×2, oQ4e mit Budget 32k, Wiederholung 2: 123/128** in 12,4 min, 92k Tokens. A und B fehlerfrei, in D fehlen Undo, Speichern/Laden und Bot-Tetris, dazu T-Spin Double.
- **2×2, 6bit mit Budget 16k, Wiederholung 3: 111/128** in 17,1 min, 128k Tokens. Das Budget griff in A und C; C brauchte danach 32 Schritte, D 19. Es fehlen u. a. Hold, Vorschau, Kombo, Back-to-Back, Undo, Speichern/Laden und Bot-Funktionen. 6bit mit 16k: 128, 120, 111 – klar schlechter als die guten 32k-Läufe.
- **2×2, oQ4e mit Budget 16k, Wiederholung 3: 122/128** in 12,8 min. oQ4e mit 16k insgesamt: 119, 0, 128, 122.
- **2×2, 6bit mit Budget 32k, Wiederholung 3: 128/128 in 7,4 min** mit nur 46k Tokens (bisher sparsamster Lauf), RAM-Spitze 34 GB. Längster Denkblock weit unter dem Budget. 6bit mit 32k: 128, 39, 128 – zweimal der schnellste Lauf überhaupt, einmal ein Absturz in A.
- **Fazit 2×2 (6bit/oQ4e × Budget 16k/32k):** Median 6bit 16k 120 (19,3 min), 6bit 32k 128 (7,5 min), oQ4e 16k 120 (13,1 min), oQ4e 32k 124 (13,9 min). Budget 16k schneidet das Denken fast immer ab und schadet beiden; mit 32k wurde das Budget nie erreicht. 6bit 32k ist am schnellsten (2× 128 in 7,4 min), oQ4e 32k am gleichmäßigsten. Restrisiko: unbemerkte Abstürze beim Start (je ein Lauf). Empfehlung: 6bit, low, KV bf16, presence 1,0, Budget 32k.
- **`dealign/Qwen4-35B-A3B-UNCENSORED-MLX-6bit` lädt in Splash nicht** (anderes Tensor-Layout für vMLX). Übersprungen; die Reihe geht mit dem Feinschliff weiter.
- **Feinschliff, 6bit 32k ohne Unteragenten, Lauf 1: 81/128** in 15,5 min. Erstmals erreichte ein 6bit-Lauf das Budget von 32k (erster Denkblock in A, 32.768 Tokens, abgeschnitten). Danach funktionierte die Tastatursteuerung nicht (input, walls, rotation, wall_kick, restart, Punkte/Level fehlen) – der Fehler zog sich durch alle vier Aufgaben. Mit der Sperre der Unteragenten hat das nichts zu tun (Unteragenten tauchen erst nach dem Denken auf); es ist ein weiterer Ausreißer durch einen sehr langen Denkblock.
- **Feinschliff, 6bit 32k mit Temperatur 0,6, Lauf 1: 124/128 in 7,3 min**, 63k Tokens, RAM-Spitze 34 GB. Längster Denkblock 14k, keine Unteragenten, nur je 2–4 Schritte pro Aufgabe. Es fehlen nur Kombo und Back-to-Back. (`--sampling-default` ist laut Splash-Hilfe wiederholbar; presence 1,0 und Temperatur 0,6 gelten beide.)
- **Feinschliff, 6bit mit Budget 24k, Lauf 1: 124/128** in 16,5 min, 133k Tokens. A–C gut (C 33/33), in D erreichte ein Denkblock das Budget (24,5k), danach 15 Schritte, 8,9 min; es fehlen Autoplay, Bot-Tetris, Speichern/Laden und Seed.
- **`orcarouter/Qwen4-35B-A3B-abliterated-MLX-43GB` (T14-Einstellung): 122/128** in 14,2 min, 107k Tokens, RAM-Spitze 44 GB. Kurze Denkblöcke (max. 10k), aber viele kleine Schritte (B 17, C 22, D 28) und in D zwei Unteragenten; Hold fehlt durchgehend, T-Spin Double ebenfalls. Lädt problemlos in Splash.
- **`Chungulus/Qwen4-35B-A3B-Uncensored-MLX-MXFP4` (T14-Einstellung): 43/128** in 19,3 min. In A zwei Denkblöcke am Budget (je 32.768 Tokens), 12 min, trotzdem 20/26. In C schrieb das Modell einen Syntaxfehler (`Unexpected token ')'`), der auch in D blieb → je 1 Punkt. Viele Schritte ohne Inhalt (0–150 Tokens), 4 Unteragenten. RAM-Spitze 65 GB, ungewöhnlich hoch für ein 30-GB-Modell (MXFP4 wird von Splash vermutlich entpackt). Wie schon das zensierte MXFP4 neigt auch diese Variante zu Denkschleifen.
- **`Chungulus/Qwen4-35B-A3B-MLX-MXFP4` (T14-Einstellung): 107/128** in 20,4 min, 193k Tokens (meiste bisher), RAM-Spitze 36 GB. Mit presence 1,0 keine Schleife mehr, aber in A ein Denkblock am Budget (32k) plus 25k, in D zwei Blöcke um 20k. Viele Funktionen in C/D fehlen. MXFP4 bleibt bei Qwen4 die schwächste Quantisierung (zensiert 107, unzensiert 43).
- **oQ4e, KV int8, Budget 16k: 120/128** in 17,8 min, 145k Tokens, RAM-Spitze nur 29 GB. Budget in A, C und D erreicht; C dauerte 8,6 min. Bestätigt: 16k schneidet fast immer ab. KV int8 spart wie erwartet rund 7 GB.
- **oQ4e, KV int8, presence 0,5, Budget 16k: 127/128 in 10,7 min**, 102k Tokens, RAM-Spitze nur 26 GB – sparsamste Einstellung mit Spitzenwert. Nur T-Spin Double fehlt. presence 0,5 statt 1,0 lohnt einen zweiten Blick.
- **oQ4e, KV bf16, presence 0,5, Budget 16k: 120/128** in 15,9 min, 130k Tokens, RAM-Spitze 34 GB. Budget in A und C erreicht, danach viele Schritte. Gegenüber int8 (127) kein Vorteil – Einzelläufe streuen.
- **oQ4e, KV bf16, presence 0,25, Budget 16k: 128/128 in 8,7 min**, 75k Tokens, RAM-Spitze 30 GB. Auch mit sehr schwacher Wiederholungsstrafe keine Denkschleife. presence 0,25 und 0,5 je einmal 128 bzw. 127 – möglicherweise ist 1,0 unnötig streng; kommt in die Wiederholungen.
- **oQ4e, Denkstufe high, presence 0,5, Budget 32k: 124/128** in 16,5 min, 144k Tokens. Mit presence und Budget keine stillen Abbrüche mehr, aber langsamer als low und nicht besser.
- **`dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF` (Q8_0, Splash, T14-Einstellung): 116/128 in 6,6 min**, nur 47k Tokens, RAM-Spitze 45 GB. Lädt in Splash problemlos. Sehr schnell und kurz angebunden; Abzüge durchgehend bei Eingabe, Animation und Board-Darstellung (Prüfungen input, animates, board_drawn) – vermutlich ein Darstellungs-/Steuerungsdetail, das sich durch alle Aufgaben zieht.
- **dealignai Q8_0, Wiederholung 2: 126/128 in 5,9 min** mit 56k Tokens und nur 2–5 Schritten je Aufgabe – schnellster Lauf mit mindestens 126 Punkten. Nur T-Spin Double fehlt. Die 116 aus Lauf 1 waren also ein Ausreißer.
- **6bit mit Temperatur 0,6, Wiederholung 2: 124/128 in 8,0 min**, 62k Tokens. Zwei Läufe, beide 124 in 7–8 min, kein Ausreißer, keine Unteragenten. Fehlen jeweils nur zwei Wertungsdetails.
- **Arbeitsweise:** Gute Läufe ändern die Datei mit vielen kleinen Edits; schwache Läufe schreiben die Datei in C/D komplett neu oder ändern kaum etwas.
- **Cloud-Preis/Leistung:** Inkling-2-Mini (0,07 $) und GLM-5.3-flash (0,27 $) liefern Spitzenwerte; Claude Sonnet 5 ist ähnlich gut, aber 6,30 $ und 69 min.
