---
name: qam-mma-mml
description: QAM (Aussagen mit Frame, Status, Prämissen, Hash), MML (Anfragen) und MMA (Ausführung mit Quittung) im Companion benutzen: Aufbau, welches MCP-Werkzeug wann, feste Append-only-Regeln.
---

# QAM, MML, MMA: Aufbau, Werkzeuge, feste Regeln

Dieser Skill spart das Neu-Zusammensuchen der QAM-Regeln in Test-Threads. Er ersetzt weder die MCP-Werkzeuge noch [QAM-Belegprüfung](../qsc-qam-evidence/SKILL.md) (reine Beleglese-Prüfung per Hash); er sagt, was wann zu benutzen ist. Maßgeblich bleiben `qam/README.md`, `qam/boot/README.md`, `mcp/README.md` und `qam/recipes/README_prediction_register.md`; bei Abweichung gilt die Datei im Repo.

## Aufbau in einem Satz je Teil
- **QAM**: jede Aussage trägt Frame (R/M/T/P oder `*`), Status (`open < reading < conditional < computed < proved`), Prämissen und Eingaben, dazu einen Hash. Drei Fehlerarten werden geprüft: Beförderung (Schluss stärker als schwächste Prämisse), Eingabe als Ergebnis gelesen, Frame-Mischung ohne deklarierte Abbildung. Träger: `qam/tex/qam.sty` (exportiert `.qam`), Lean-Prüfer `qam/lean` (`lake exe qamcheck x.qam`), `qam/tools/qamhash.py` (Hashkette).
- **MML**: begrenzte JSON-Anfrage gegen einen Kontext (z. B. `scripts/qsc_audit/examples/framework_context.json`). Dateien nur unter `qam/examples/`, `qam/recipes/examples/`, `scripts/qsc_audit/examples/`, `notes/research/`.
- **MMA**: führt die Anfrage mit Guards aus und gibt `continue`, `guard` oder `reject` samt Quittung (SHA-512, in SQLite). Lokal: `python -m qam.tools.readout_db mma <kontext.json> <anfrage.json> --summary`, Belege `receipts` / `receipt HASH --replay --summary`.
- **Secure Boot** (`python -m qam.boot.secure_boot`): versiegelter Kern der Setzungen; jede Aussage muss auf ihn zurückführen. Kerne v1–v5 sind versiegelt (SEALS in `secure_boot.py`).

## Welches Werkzeug wann
| Aufgabe | Werkzeug (MCP) |
|---|---|
| Gespeicherten Beleg prüfen, Prämissenspur | `get_qam_receipt(hash, summary=true)`, `list_qam_receipts`, schreibgeschützt `read_qam_receipt` (Server `qsc-qam`, Skill qsc-qam-evidence) |
| Aussage suchen | `find_qam_claims` (vorher ggf. `rebuild_qam_index`) |
| Neue Rechnung als Anfrage | `run_qam_mml(context, request, summary=true)`, Stapel `run_qam_mml_batch` |
| Eingefrorene Vorhersage-Register lesen/vergleichen | `list_prediction_registers`, `list_prediction_register_entries`, `read_prediction_register_entry`, `compare_prediction_registers`, `compare_register_measurement` (Server `qsc-qam-research`, schreibt nichts; `store=true` nur voller Server) |
| Kern und Start prüfen | `list_boot_kernels`, `read_boot_kernel_entries`, `run_secure_boot(kernel, statement)` |
| Frame-Abbildungen (Vierteldrehung z↦iz, Zeitumkehr z↦z̄, Tausch J) | `list_frame_maps`, `check_frame_maps`, `apply_frame_maps` |
| Release prüfen / einzelner Eintrag | `get_release_boot`, `get_release_entry`, `run_framework_operation` (Server `qsc-qam-typed`) |
| HDL-Vergleich nach Änderung an RUN_TAPE | `run_qam_hdl_check` / `qam/examples/zuse_machine/hdl/README.md` |
Ohne MCP: lokale Befehle aus `mcp/README.md`; `python -m qam.tools.research_mcp <befehl> '<json>'` ist dieselbe lesende Schicht. Nach einem Lauf angeben: Beleg- und Prämissenhash, MMA-Status, offene Guards, Reichweite.

## Feste Regeln (nie brechen)
1. **Register und Kerne sind append-only.** Eingefrorene Register (`qam/recipes/data/register_v5_*.json`, Hash `FROZEN` in `prediction_register.py`) und versiegelte Kerne (`qam/boot/kernel_v*.json`) nie ändern; Änderung = neue Version mit neuem Siegel.
2. **Neue Setzung braucht einen Kern-Eintrag.** Eine Aussage, die auf einer neuen Setzung ruht, wird vom Boot abgewiesen, solange kein (neuer) Kern sie enthält. Nachträglich Gefundenes mit `post_hoc: true` führen.
3. **Neues Rezept braucht eine Probe in `qam/boot/probes_v1.json`** (endet in `continue`, jede deklarierte `set_premises` bildet auf einen Kern-Eintrag ab), sonst schlägt der Boot fehl. Rezepte liegen in `qam/recipes/`, Beispielanfragen in `qam/recipes/examples/`.
4. **Korrekturen nur in `qam/recipes/data/register_corrections.json`** (append-only; gilt ab der nächsten Version, Grund: Modellfortschritt oder Fehler, nie Nachjustieren nach Messung).
5. **Forschungsnotizen am Ende von `qam/editions/v5_research_notes.json` anhängen** (eindeutige `id`, `path`, `excerpt` muss genau einmal wörtlich in der Notiz stehen, `assumptions`, `guard`, `obligation`); Import: `qam/tools/register_v5_research_notes.py`.
6. **Status nie anheben.** Übersetzung zwischen Frames nur über deklarierte Abbildung; Größen verschiedener Frames erst danach vergleichen. Eingaben (Messzahlen) bleiben als Eingaben sichtbar.
7. **Bestehen heißt Buchführung, nicht Herleitung.** Eine bestandene Prüfung schließt keinen Guard, OP1–OP5, C5, C6/T2 bleiben offen. Hergeleitet / gesetzt / gemessen / nachträglich getrennt nennen; Seed-Liste wie in AGENTS.md führen.
8. Nach Änderungen: `python -m qam.boot.secure_boot` (Exit 1 bei Abweisung), `python qam/tex/tests/run_tests.py` bei TeX-Änderungen, `python -B mcp/check_typed_stdio.py` und `mcp/check_research_stdio.py` bei MCP-Änderungen; Rechenausgaben mit dem Skript ablegen. Ältere Kerne weisen neuere Aussagen absichtlich ab (z. B. kernel-v4 die SÂ-Zeilen von v5.7.0).
9. Registerstand: v5.10.0 hat keinen eigenen Kern (Kern v5 versiegelt, Prüfung per Hash und QAM-Record, `register_only`); volles Prämissen-Tracing bräuchte Kern v6.
