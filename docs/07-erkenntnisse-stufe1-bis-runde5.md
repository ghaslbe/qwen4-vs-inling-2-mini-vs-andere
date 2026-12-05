# Erkenntnisse aus dem LLM-Benchmark (m5max.local, M5 Max 128 GB)

Stand: 03.12.2026. Die Daten zu allen Runden stehen in `ERGEBNISSE.md`.

## Kurzfassung

- **Sieger:** **Qwen3.8-Flash-Next IQ3_S auf Strata**. Es war in den Runden 1 bis 3 fehlerfrei, kam in Runde 5 auf 127/128 und hat bei der Fehlersuche in 1,9 Minuten eine saubere Korrektur geliefert.
- **Schnelle und sparsame Alternative:** **`mlx-community/Inkling-2-Mini-4bit` auf Splash** mit DFlash2 und Denkstufe low. Es braucht 21 GB RAM und ist bei schweren Aufgaben fast dreimal so schnell, arbeitet aber ungenauer und findet eigene Fehler nicht.

## 1. Die Engine zählt mehr als das Modell

| Modell | Engine | Ergebnis |
|---|---|---|
| Qwen3.8-Flash-Next | LM Studio (IQ1_M) | 54/54 in **24,4 min** |
| Qwen3.8-Flash-Next | Strata (IQ3_S) | 54/54 in **5,1 min** |
| Qwen3.8-27B 4bit | LM Studio | **kein Spiel** nach 25 min |
| Qwen3.8-27B 4bit | Splash + DFlash2 | 52/54 in 20,6 min |

Bei denselben Gewichten macht die Laufzeitumgebung den Unterschied zwischen unbrauchbar und gut. Das Tempo beim Generieren hat sich mit Splash und Strata etwa verdoppelt, die Gesamtzeit ist um das Vier- bis Fünffache gesunken.

## 2. Die Denkstufe ist der wichtigste Regler

- **Inkling-2-Mini:** Mit der Standard-Denkstufe kam es auf 25/26 und 28/28 in 30 Minuten mit 206.000 Tokens, unterwegs gab es eine Denkschleife bis zum 32k-Ausgabelimit. **Mit `--default-reasoning-effort low` kam es auf 26/26 und 28/28 in 4,9 Minuten mit 36.000 Tokens.** Das ist sechsmal schneller und dabei sogar besser.
- **`qwen/qwen3.8-27b` in LM Studio:** Es denkt standardmäßig mit Stufe **xhigh** und ist deshalb in jeder Runde an der Zeit gescheitert.
- **Empfehlung:** Für Agenten-Programmieren die Denkstufe immer bewusst auf low setzen und nicht dem Standard überlassen.

## 3. Mehr tok/s heißt nicht schneller fertig

Entscheidend ist **tok/s × wie viele Tokens das Modell braucht**:

| Modell | Generierung | Tokens A+B | Dauer A+B |
|---|---|---|---|
| Inkling, Standard-Denkstufe | **132 tok/s** | 206.098 | 30,2 min |
| Ternary Bonsai 2.5 | 88 tok/s | 158.441 | 27,5 min |
| Qwen3.8-Flash-Next auf Strata | 91 tok/s | **22.154** | **5,1 min** |

Qwen3.8-Flash-Next denkt kurz und schreibt zielgerichtet. Das ist mehr wert als das höchste Generierungstempo.

## 4. Spekulatives Dekodieren (DFlash2) lohnt sich

- Bei Code werden **4 bis 9 Tokens pro Rechenschritt** akzeptiert, in der Spitze erreichte Qwen3.8-27B 210 tok/s.
- Das dichte 27B-Modell wurde von etwa 30 auf **65 bis 77 tok/s** schneller.
- **Kosten:** etwa 4 bis 5 GB zusätzlicher RAM für das Hilfsmodell und den Puffer. Dazu kommen bis zu 32 GB SSD-Cache, abschaltbar mit `--max-cache-disk 0`.

## 5. Das 32k-Ausgabelimit ist eine Falle

Modelle, die die ganze Datei in einem einzigen Aufruf schreiben wollen, laufen ins Ausgabelimit. Der Schreibvorgang wird abgeschnitten, opencode fasst den Verlauf zusammen, und das Modell fängt von vorn an. Daran sind gescheitert:
- **Tiel-Coder-35B:** 30.000 Tokens am Stück
- **qwen3.8-27b-oq3e-mtp:** zweimal ins Limit gelaufen
- **Inkling mit Standard-Denkstufe:** zeitweise

Erfolgreich waren dagegen Modelle, die in Schritten arbeiten: zuerst schreiben, dann gezielt mit `edit` ändern.

## 6. Ein einzelner Lauf sagt wenig

- **Qwen3.8-27B auf Splash:** In Runde 1 erreichte es 52/54, in Runde 2 lieferte es einen **Syntaxfehler**, sodass das Spiel gar nicht startete. Das ergab 4/54.
- **Inkling:** Über die Runden schwankte es zwischen 54, 53 und 48 von 54 Punkten.
- **Qwen3.8-Flash-Next auf Strata:** dreimal 54/54, also als einziges Modell stabil.
- **Folgerung:** Für eine belastbare Aussage braucht man mindestens 3 Wiederholungen.

## 7. Kleine und extrem gestauchte Modelle taugen nicht als Agent

- Alle Modelle **bis 9B** sind schon in Stufe 1 durchgefallen, mit 2 bis 5 von 11 Punkten. Die Ursachen waren falsche Test-Schnittstellen, fehlerhafte Spiele oder gar kein Spiel.
- **Extreme Quantisierung:** `prism-ml/bonsai-27b` mit 2 Bit kam nur auf 3/11. **Ternary Bonsai 2.5** (PQ2_0, 7,25 GB) hat Runde 1 von Stufe 2 dagegen geschafft. Wie gut eine Quantisierung ist, hängt also stark vom Verfahren ab, nicht nur von der Bitzahl.
- **Gute Untergrenze:** etwa **27B dicht oder 35B MoE mit 4 Bit**.

## 8. Vorgaben einhalten ist nicht selbstverständlich

- **Qwen3.8-Flash-Next** hat in Runde 4 die Punktetabelle eigenmächtig auf 100/300/500/800 geändert, obwohl 40/100/300/1200 vorgegeben war. Es ersetzt die Vorgabe also durch seine eigene Vorstellung davon, wie es richtig wäre.
- **Inkling** hatte über mehrere Runden immer wieder dieselben Kleinigkeiten falsch, etwa Hold und den 7-Bag.
- **Folgerung:** Exakte Vorgaben sollte man automatisch prüfen und nicht darauf vertrauen, dass das Modell sie einhält.

## 9. Ohne eigene Tests sieht ein Modell seine Fehler nicht

- Inkling hatte ab Aufgabe A einen JavaScript-Absturz beim Drehen mit Z und hat ihn **in B, C und D nie bemerkt**. Die Agenten hatten im Test weder Bash noch einen Browser und konnten ihren Code deshalb nicht ausführen.
- **Neue Funktionen bauen** können beide Modelle sehr gut. Inkling hat in D alle 8 neuen Funktionen richtig umgesetzt, Bot, Undo und Speichern eingeschlossen.
- **Folgerung:** Gibt man einem Agenten die Möglichkeit, selbst zu testen, etwa mit `node` oder einem Browser-Test, steigt die Qualität vermutlich deutlich. Das wäre der nächste Test.

## 10. Fehlersuche trennt die Modelle am deutlichsten

Beide bekamen denselben Fehler und denselben Auftrag:

| | Qwen3.8-Flash-Next auf Strata | Inkling-2-Mini auf Splash |
|---|---|---|
| Dauer | **1,9 min** | 12 min (am Limit) |
| Tokens | **8.827** | 87.694 |
| Korrektur | 7 von 8 Einträgen exakt nach der SRS-Regel berechnet | großteils kopierte, falsche Werte |

Fremden oder älteren Code zu verstehen und gezielt zu reparieren ist die Disziplin, die Modelle im Alltag am stärksten unterscheidet.

## 11. Speicherbedarf

| Modell | Engine | RAM |
|---|---|---|
| Inkling-2-Mini 4bit | Splash + DFlash2, 64k Kontext | **21 GB** |
| Qwen3.8-27B 4bit | Splash + DFlash2, 64k Kontext | 37 GB |
| Qwen3.8-Flash-Next IQ3_S | Strata | 78 GB Modelldateien, Experten werden teils von der SSD nachgeladen |
| gemma-4-26b-a4b-it@mxfp4 | LM Studio (läuft nebenbei) | 14,6 GB |

Inkling und gemma passen problemlos nebeneinander. Für Strata und Splash zusammen wird es eng.

## 12. Praktische Stolpersteine auf .191

- **Splash beenden:** Splash beendet sich nur mit **SIGINT** (`kill -INT`). Ein normales `kill` oder `pkill` lässt den Server weiterlaufen, und ein Neustart scheitert dann mit „already serving“.
- **Speicherort der Modelle:** Die LM-Studio-Modelle liegen auf der **T7-SSD** (`/Volumes/T7minimac/lm-studio-models`), nicht unter `~/.lmstudio/models`.
- **Xcode-Lizenz:** Sie ist nicht bestätigt, deshalb scheitern `/usr/bin/python3`, `git` und `make`. Splash und Strata bringen ihr eigenes Python mit.
- **Downloads über `lms get`:** Sie laufen im LM-Studio-Dienst weiter, auch wenn man das Kommando abbricht.
- **Ausgemusterte Modelle:** 53 Modelle (501 GB) liegen jetzt in `/Volumes/T7minimac/non-working/` und lassen sich mit `mv` zurückholen.

## 13. Was wir über das Testen gelernt haben

- **Strikte Test-Schnittstellen** (`window.game`, `window.gameTest`) machen Ergebnisse vergleichbar. Einige Modelle sind allein daran gescheitert, die Schnittstelle exakt einzuhalten.
- **Tests sind selbst fehleranfällig:** Den Garbage-Test und die Auswertung der Sicherungskopien musste ich korrigieren. Wenn ein neuer Test fehlschlägt, sollte man immer von Hand prüfen, ob der Fehler beim Modell oder beim Test liegt.
- **Zeitlimits verändern das Ergebnis:** Qwen3.8-Flash-Next hätte Aufgabe D mit dem strengen Limit von 25 Minuten nicht beendet, es brauchte 29 Minuten. Limits sollte man vorher festlegen und dann nicht mehr ändern.

## Nächste sinnvolle Schritte

1. **In opencode eintragen:** Qwen3.8-Flash-Next auf Strata und Inkling auf Splash als feste Anbieter, Inkling mit `reasoningEffort: low`. Dazu Splash als Autostart auf .191.
2. **Agenten mit Testmöglichkeit:** Mit `bash` und `node` erlaubt die Runden 4 und 5 wiederholen, um zu sehen, ob die Modelle ihre Fehler dann selbst finden.
3. **Weitere Modelle auf Strata:** Strata ist nicht auf Qwen beschränkt. Andere Modelle mit derselben Engine zu testen, wäre der fairste Vergleich.
4. **Fehlersuche als eigene Disziplin:** mehrere versteckte Fehler in fremdem Code und nur eine Fehlerbeschreibung aus Spielersicht.
5. **Inkling auf Englisch testen:** Laut Modellkarte arbeitet es auf Englisch am besten. Bisher lief alles auf Deutsch.
