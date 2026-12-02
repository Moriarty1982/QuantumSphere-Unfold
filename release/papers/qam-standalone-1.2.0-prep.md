# QAM-Paper „What a Conclusion Rests On“, Fassung 1.2.0

**Veröffentlicht am 2.12.2026 mit Freigabe des Autors** (Entscheidungskarte 12:38 UTC). Record https://zenodo.org/records/24749832, Version-DOI 10.5281/zenodo.24749832, Concept-DOI 10.5281/zenodo.24655029 (Workflow „Paper release“, Upload Lauf 46888917512, Veröffentlichung Lauf 46895545363, Paketquellstand `741d12c2731d41d08b8d69cb83d7d6bf16350785`). Dateien: PDF (57 Seiten), Quellarchiv des Papers, QAM-Record, `SHA256SUMS.txt`. Vorschau im Veröffentlichungslauf geprüft: `QAM_What_a_Conclusion_Rests_On_v1.2.0.pdf`, nichts zu korrigieren. Der Text unten ist der Stand der Vorbereitung.

**Status (02.12.2026): vorbereitet, nicht reserviert, nicht veröffentlicht.** Kein Zenodo-Schritt ist erfolgt, keine DOI. Reservierung,
Upload und Veröffentlichung nur mit ausdrücklicher Freigabe des Autors. Vorfassung: 1.1.0, Record 24685175, Version-DOI
10.5281/zenodo.24685175 (veröffentlicht 30.11.2026, Tag `qam-paper-v1.1.0`), Concept-DOI 10.5281/zenodo.24655029 (in den Metadaten als
`isVersionOf`). Ablauf: `notes/anleitungen/paper-release.md`, Abschnitt „Spätere Fassungen“; Reservierung mit `new_version_of=24685175`,
danach nur `deposition_id`.

Vorbereitet zusammen mit Companion v5.9.0, dem deutschen Artikel „Quantum Sphaera: Auf dem Weg zu einem gemeinsamen Rahmen für Materie,
Eichstruktur und Raumzeitgeometrie“ 0.8.0 und „One Object, Three Frames“ 1.5.0; Regel des Autors: bei jedem Release alle vier Werke
nachziehen und gegenseitig verlinken.

## Begründung einer neuen Fassung

Entscheidung des Autors vom 02.12.2026: „Ja, kleine Version 1.2.0“, nur Werkzeugseite, Register v5.9.0 und neue DOI-Querverweise; Physik
und Kern (Teil I: Regeln, Sätze, Beweise) unverändert. Seit 1.1.0 (Tag `qam-paper-v1.1.0` = 501ea112) hat sich am QAM-Werkzeug geändert
(`git log 501ea112..HEAD -- mcp qam/tools qam/examples/coprocessor`):

- #538 (01.12.2026): QStep2-Phasenguard und begrenzte Quanten-Bandmaschine `RUN_QTAPE` (Software-Modell `qam/tools/quantum_tape.py`,
  HDL-Treiber `qam/tools/quantum_tape_hdl.py`, Controller `qam/examples/coprocessor/hdl/qtape_core.sv` mit `qstep2_projected.sv`),
  `MEASURE` auf gewählten Zweig, `JUMP_IF`, Backends `software`/`hdl` mit SQLite-Beleg, Vergleich HDL/MMA, ECP5-Netzliste emuliert.
- #558/#559 (01.12.2026): lokales QAM-Sprachmodell über MCP (`ask_qam`, Ollama) am selben Abend durch den typisierten Server
  `mcp/qam_typed_server.py` ersetzt (drei Werkzeuge: `get_release_boot`, `get_release_entry`, `run_framework_operation`; Prüfung
  `mcp/check_typed_stdio.py` in der CI). Im Artikel steht nur der typisierte Server; das abgelöste `ask_qam` wird im Änderungsanhang genannt.
- Register v5.9.0 (Companion-Runde v5-r05): alle 27 Zeilen unverändert, keine Abhängigkeitszeile bewegt, fünf beschreibende Änderungen
  (`values_change: false`), sieben nicht registrierte Ablesungen.

## Was geändert ist (gegenüber 1.1.0)

| Datei | Änderung |
|---|---|
| `f2_circuits.tex` | neuer Abschnitt `sec:f2-qtape` „A bounded quantum tape with a phase guard“ (Befehlswort, Stoppgründe, Phasenguard Im(ᾱβ) > 0 exakt über 2a² gegen d², Beispiele positiv/negativ, `MEASURE`/`JUMP_IF` mit gewähltem Zweig, Bell-Beispiel, zwei Backends und Beleg, 151 Bänder/1352 Zustände, Qiskit 9·10⁻¹⁶, Wolfram, ECP5-Netzliste; Grenzen); Eingangsnotiz (Pause 28.11., Integration 01.12.), Coprozessor-Absatz („kein MML-Befehl erreicht ihn“ entfällt), Grenzen-Absatz (Messung/Sprung nur noch auf dem Band; Satz zur Gleitkomma-Referenz ohne Schaltung entfällt); neue Übung `ex:f2-qtape` vor der letzten (diese rückt von 12.8 auf 12.9) |
| `f3_bindings.tex` | fünf statt vier Server, Aufzählungspunkt „typed server“, „at most add receipts“; neuer Absatz „Typed calls instead of free text“; Registervergleich v5.8.0 → v5.9.0 (27 unverändert, keine Abhängigkeitszeile, fünf Beschreibungen, keine Abweichung); Tabelle `tab:bindings` Stand 2. Dezember 2026, MCP-Zeile mit typisierten Aufrufen; zwei neue Übungen `ex:f3-compare59`, `ex:f3-typed` vor der letzten (diese rückt um zwei) |
| `f1_register.tex` | vier Registerversionen; v5.9.0 beschrieben; Einfrier-Satz (5.7.0 und 5.8.0 bei Reservierung, 5.9.0 im datierten Stand) |
| `s7_requests.tex` | sechs statt fünf Befehle (`RUN_QTAPE`); Hardwarevergleich für zwei Befehle |
| `s9_tape.tex` | Absatz mit Verweis auf `RUN_QTAPE` (Abschnitt 12.3) |
| `s8_graph.tex` | Indexierung meldet 292 statt 238 hash-geprüfte Einträge (Stand 02.12.2026; +54 aus `register_v5_9_0.qam`) |
| `s1_introduction.tex`, `main.tex` | deutscher Artikel mit Titel statt „German preprint“; Zusammenfassung nennt das Gatterband |
| `a_answers.tex` | Datum der Prüfungen; Lösungen der drei neuen Übungen mit tatsächlichen Ausgaben |
| `a_reproduction.tex` | Befehle für `RUN_QTAPE`, `check_qtape`, `test_quantum_tape.py`; Fascicle 3 mit Vergleich v5.8.0 → v5.9.0 und `mcp/check_typed_stdio.py` |
| `references.tex` | Companion v5.9.0, deutscher Artikel 0.8.0 (mit Titel), OOTF 1.5.0 mit „Version DOI to be reserved“, Vorfassungen und Concept-DOIs |
| `a_changes.tex` | neuer Abschnitt „Version 1.2.0 (prepared 2 December 2026; Version DOI to be reserved)“: neu, geändert mit Grund, nichts zurückgezogen; Verweis auf 1.1.0-DOI |
| `release-info.tex` | entfernt (Titelseite zeigt die Entwurfszeile); `stamp` schreibt die Datei nach der Reservierung neu |
| `README.md` | 1.1.0 als veröffentlicht, 1.2.0 in Vorbereitung; Tabelle f2/f3 |
| `release/papers/qam-standalone.json` | 1.2.0: `pdf_name`, `source_archive`, Akte, `payload_dir` `release/qam-standalone-v1.2.0`, `tag` `qam-paper-v1.2.0`, Metadaten neu, `new_version_of` 24685175; `deposition_id`, `version_doi` leer; `release_date` 2026-12-02 (vorläufig) |
| `release/zenodo/metadata_qam_standalone_1_2_0.json` | neu nach 1.1.0 (Stand vor Reservierung): Absatz „New in version 1.2.0“, Begleitabsatz v5.9.0/0.8.0/1.5.0, „Scope“ (Band mit gewähltem Zweig, kein OP gelöst); `isNewVersionOf` 24685175, `isVersionOf` 24655029, `isSupplementTo`/`references` Companion-Concept-DOI, `references` v5.8.0, Preprint 0.7.0, OOTF 1.4.0, Repository; keine Platzhalter-Identifier, die nach der Reservierung zu ergänzenden Relationen stehen in `notes` |

`record_snapshot.qam` unverändert (keine `qam`-Deklaration geändert; Probebau gibt ihn zeichengleich wieder). `main.pdf` im Repo wie bei
1.1.0 nicht neu eingecheckt.

## Geprüft (02.12.2026, Container, tatsächliche Ausgaben)

- `python -m qam.tools.readout_db --db <scratch> mma qam/examples/coprocessor/mma_context.json …/run_qtape_positive_phase.json --summary`:
  `continue`, `halted`, 3 Schritte, Kopf 3; mit `run_qtape_negative_phase.json`: `guard`, Obligation „Quantum tape blocked at cell 2“,
  2 Schritte, Kopf 2; `run_qtape_hdl.json` (Icarus 12.0): gleiches Ergebnis über `backend: hdl`.
- `measurement_context.json` mit `run_qtape_measure_0.json`/`_1.json` (Backend `hdl`): `continue`, `halted`, Kopf 5 bzw. 7,
  Messbit 0 bzw. 1, Endzustand Koeffizient +1 auf Index 2 bzw. −1 auf Index 3, k = 1.
- `python -m qam.examples.coprocessor.check_qtape`: „HDL and MMA matched exactly in 151 cases: {'halted': 29, 'boundary': 40,
  'step_limit': 18, 'guard': 16, 'reject': 48}“, „Compared 1352 initial and committed states.“ (ohne `--qiskit`, Qiskit fehlt im
  Container; der Wert 9,037·10⁻¹⁶ und die ECP5-Netzliste stammen aus `qam/examples/coprocessor/README.md`, nicht neu gelaufen).
- `iverilog`-Testbench `qstep2_guarded_tb` (W = 16): „phase guard, status latch, load and reset passed“.
- `python -m pytest qam/tools/test_quantum_tape.py`: 15 passed, 1 skipped.
- `python -B mcp/check_typed_stdio.py`: „typed QAM stdio: release verification, MMA receipts, and schema checks passed“ (vier
  Ablehnungen von `run_framework_operation`, u. a. `request.mask_union.right`).
- `python -m qam.tools.research_mcp compare-registers '{"previous":"v5.8.0","current":"v5.9.0"}'`: 27 unverändert, keine geänderte
  Abhängigkeitszeile, `consistent: true`, fünf Zeilen in der Änderungstabelle, alle `values_change: false` (eine `error`, vier
  `model progress`) – mit den noch nicht committeten Registerdateien des Hauptagenten.
- `python -m qam.recipes.prediction_register verify`: „register files, frozen hashes and QAM records agree“; `python -m qam.boot.secure_boot`:
  „kernel kernel-v5 cab318da88001fcb: 67 statements, 0 rejections“.
- `python -m qam.tools.readout_db --db <scratch> index`: „Indexed 292 hash-verified claims.“
- Probebau (Kopie unter `/tmp/qam-paper-build`, `sh build.sh`): 57 Seiten (vorher 54), 0 Overfull, keine LaTeX-Warnungen, keine
  undefinierten Verweise; `qamhash.py verify main.qam`: „12 claim hashes and the record hash F0F7EC24 recomputed, all match“.
- `python tools/paper_release.py check --paper qam-standalone`: „Result: ok“.

## Nicht geprüft / offen

- `mcp/qam_typed_server.py` kennt bisher die Releases v5.6.0–v5.8.0 (Standard v5.8.0). Der Artikel nennt deshalb keine Release-Liste,
  sondern die Regel (Kernel-Spur für 5.6.0/5.7.0, sonst `register_only`). Wird v5.9.0 im Server ergänzt, bleibt der Text richtig.
- Zahlen zu v5.9.0 (27 Einträge, 292 indexierte Einträge, fünf Beschreibungen, sieben nicht registrierte Ablesungen) hängen an
  `register_v5_9_0.json`/`.qam` des Hauptagenten; ändert sich dort etwas, `f1_register.tex`, `f3_bindings.tex`, `s8_graph.tex`,
  `a_answers.tex`, `a_changes.tex` und die Metadaten nachziehen.
- `check_qtape --qiskit`, ECP5-Netzlistenlauf und `mcp/check_research_stdio.py` nicht gelaufen.
