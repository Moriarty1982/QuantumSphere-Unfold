# Lokales Sphaera-LLM — Datensatz und Anleitung

Stand: Kernkarte v5.14.0 (2026-12-15, in Vorbereitung): Companion-Runden bis v5-r112, Tests bis H603, Register v5-r113 der Version v5.14.0
(noch keine DOI; öffentliche Baseline v5.13.0, Version-DOI 10.5281/zenodo.25072237). **Offen:** Der Frage-Antwort-Datensatz (`qa_v5_9_0.py`, `train.jsonl`, `eval.jsonl`) steht noch
auf Stand v5.9.0 (Runden bis v5-r04, Tests bis H354); einige Antworten sind durch v5-r06 bis v5-r113 überholt (u. a. Bit B2, Vorzeichen
von δ_CP, Quadrant ≈ 282°). Frühere Stände (Kernkarte v4.4 bis v9.7, Oktober 2026) in der Git-Historie
und als Kopien in älteren Rundenordnern (z. B. `v4_10_0_r32_r33/llm/`); maßgeblich ist nur `../Kernkarte_Quantum_Sphaera_v1.md`.

## Inhalt

| Datei | Zweck |
|---|---|
| `build_dataset.py` | erzeugt `train.jsonl` (211 Paare) und `eval.jsonl` (30 Paare) aus den historischen Paaren (gefiltert, aktualisiert) und `qa_v5_9_0.py` |
| `qa_v5_9_0.py` | 105 Paare zum Stand v5.9.0 (Begriffe, Zahlen, Register, Stand, Guard-Fallen je Runde, Offenes, Werkzeuge) |
| `pruefe_zahlen.py` | sucht jede Dezimalzahl der neuen Paare und der Kernkarte in Companion-Quellen, Notizen und Skriptausgaben |
| `train.jsonl`, `eval.jsonl` | Chat-Format (`system`/`user`/`assistant`), Antworten mit Ebenen-Tags [V]/[M]/[S]/[P] |
| `guard_linter.py` | findet verbotene Aussagen in LaTeX, Text oder Modellantworten |
| `eval_ollama.py` | bewertet ein lokales Modell auf `eval.jsonl` |
| `make_modelfile.py`, `Modelfile` | erzeugt das Ollama-Modell „sphaera“ mit der Kernkarte als Kontext (Stufe 1) |

Themen im Datensatz (241 Paare): Stand v5.9.0 mit Begriffen (15), Zahlen (18), Register (11), Stand (24), Guard-Fallen (28),
Offenes (5) und Werkzeugen (4); dazu die historischen Paare zu v4.8.0 (Definitionen 16, Lesart B 28, Zahlen 25, Status 24,
Guard-Fallen 35, Offenes 5, Riemann 3). 31 historische Paare sind ausgesondert (`VERALTET` in `build_dataset.py`: Riemann-Arbeit,
Zeta-Nullstellen, GUE, Primon-Gas, alte P1-Prüfung), 9 Antworten auf den Stand v5.9.0 gebracht (`AKTUALISIERT`, u. a. β_sym,
OP1, OP2, γ_L nach v5-r01). Alle Antworten bestehen den Guard-Linter, alle Dezimalzahlen der neuen Paare sind belegt.

## Stufe 1 — ohne Training (empfohlen zuerst)

Die Kernkarte (volle Fassung rund 24.000 Zeichen ≈ 7.500 Tokens, Kurzfassung Abschnitte 0–6 rund 12.000 Zeichen ≈ 3.900 Tokens)
wird als Systemkontext mitgegeben.

1. Ollama installieren: https://ollama.com
2. Modell holen. Auf der RTX 2060 mit 6 GB: `ollama pull qwen2.5:3b`.
   Mit mehr Speicher oder gemieteter GPU: `qwen2.5:7b`.
3. Im Ordner `llm/training` das Modelfile aus der aktuellen Kernkarte erzeugen und das Modell bauen:

   ```
   python make_modelfile.py qwen2.5:3b
   ollama create sphaera -f Modelfile
   ollama run sphaera
   ```

   `make_modelfile.py` schreibt die Kernkarte als Systemkontext ins Modelfile. Nach jeder neuen
   Kernkarte beide Befehle erneut ausführen.
4. Prüfen: `python eval_ollama.py sphaera`. Ausgegeben werden Tag-Disziplin, Guard-Verstöße und
   Stichwort-Abdeckung.

Hinweis zur 2060: `make_modelfile.py` berechnet `num_ctx` selbst aus der Kernkarte (nächste Zweierpotenz mit
2048 Tokens Antwortraum), damit der Anfang mit den Guard-Regeln nie abgeschnitten wird. Die volle Kernkarte
ergibt seit der Neufassung `num_ctx` 16384. Mit qwen2.5:3b (rund 2 GB Gewichte, Schätzung rund 0,6 GB KV-Cache bei 16384)
sollte das auch auf der 2060 laufen; die erste Antwort braucht dann länger, weil der ganze Kontext eingelesen wird. Wird es zu
langsam oder knapp, die Kurzfassung nehmen: `python make_modelfile.py qwen2.5:3b --kurz` (Abschnitte 0–6 mit Register v5.9.0 und
Kurzregister der Tests, `num_ctx` 8192; das Skript warnt, falls sie nicht mehr passt). Die Einzelheiten K1 ff. fehlen dann im
Kontext; das Feintuning (Stufe 2) gleicht das teilweise aus. Das mitgelieferte `Modelfile` ist die Kurzfassung.

## Stufe 2 — Feintuning (QLoRA)

Nur, wenn Stufe 1 bei den Guard-Fallen oder der Tag-Disziplin versagt.

- Hardware: gemietete RTX 4090 (24 GB), etwa 0,35–0,70 $/Std. Ein Lauf über 211 Paare × 3 Epochen
  dauert Minuten, nicht Stunden.
- Werkzeug: Unsloth oder Hugging Face TRL (`SFTTrainer`) mit QLoRA (4-Bit), LoRA-Rang 16, Lernrate 2e-4,
  2–3 Epochen. Das Chat-Format von `train.jsonl` wird von beiden direkt gelesen.
- Ergebnis als GGUF exportieren und mit einem Modelfile (`FROM ./sphaera-lora.gguf`) in Ollama laden.
- Danach `eval_ollama.py` erneut laufen lassen und mit Stufe 1 vergleichen.

**211 Paare sind wenig.** Sie reichen, um Tag-Disziplin und Guard-Reflexe anzutrainieren. Fachwissen
liefert weiterhin die Kernkarte im Kontext. Am besten kombiniert man beides: feingetuntes Modell plus
Kernkarte.

## Regeln für neue Paare

- Jede Antwort beginnt mit einem Ebenen-Tag und trennt Vermutung, Mathematik und Stand.
- Zahlen nur aus nachgerechneten Skripten (`k*_out.txt` der Tests, Companion-Runden); `python pruefe_zahlen.py` muss alle
  Dezimalzahlen als belegt melden.
- Für jede neue Runde mindestens eine Guard-Falle: eine Frage, die eine verbotene Aussage voraussetzt,
  mit korrigierender Antwort.
- Hergeleitet, gesetzt, gemessene Eingabe und nachträglich getrennt nennen; Registerwerte nur aus dem gültigen Register
  (v5.9.0: Runde v5-r05); Vermutungen außerhalb des Registers (z. B. H333) als solche kennzeichnen.
- Vor dem Training: `python build_dataset.py`, dann `python guard_linter.py train.jsonl --jsonl` und
  `python guard_linter.py eval.jsonl --jsonl` müssen 0 Treffer melden.
- Guard-Linter: Der Treffer für W_all verlangt seit 2.12.2026 den Unterstrich, damit das englische Wort „wall“ kein falscher
  Treffer mehr ist.

## Wichtig

Ein kleines Modell bleibt eine Hilfe zum Nachschlagen und Formulieren. Mathematische Aussagen werden
weiterhin gerechnet (SymPy/NumPy-Skripte), und jede neue Runde läuft durch `qs.py guards` und den
Guard-Linter.

## Wofür das Modell taugt (Stand v5.9.0)

- **Nachschlagen:** Stand eines Tests (H-Nummer, Urteil), Registerwerte v5.9.0 mit ihrer Art (hergeleitet, gesetzt, gemessen,
  nachträglich), Namen der Frames, offene Probleme, angehaltene Stränge. Offline, ohne Internet, ohne Kosten pro Anfrage.
- **Formulieren:** Entwürfe für Notizen, Wiki-Absätze oder Antworten mit Ebenen-Tags, die die Trennung von Herleitung und
  Setzung schon mitbringen.
- **Guard-Reflexe:** Fragen, die eine verbotene Aussage voraussetzen („C6/T2 ist doch geschlossen …“), korrigieren; zusammen mit
  `guard_linter.py` als Vorprüfung eigener Texte.
- **Mit Werkzeugen:** Ein Ollama-Modell lässt sich in einem MCP-fähigen Client (z. B. einem Chat-Frontend mit MCP-Unterstützung)
  neben die lesenden QAM-Server (`qsc-qam`, `qsc-qam-typed`) hängen; die Zahlen kommen dann per Hash aus Register und Belegen, das
  Modell formuliert nur. Die MCP-Werkzeuge selbst brauchen kein Sprachmodell (`mcp/README.md`).

Nicht leisten kann es: neue Herleitungen, verlässliches Rechnen, Vorab-Notizen oder Urteile ersetzen. Ein 3B-Modell verwechselt
leicht ähnliche Zahlen und H-Nummern und erfindet Querbezüge; jede Zahl und jede Fundstelle ist an der Quelle (Runde, `k*_out.txt`,
Register-JSON) zu prüfen. Nach jeder neuen Runde Kernkarte und Paare nachziehen, sonst antwortet es mit altem Stand.
