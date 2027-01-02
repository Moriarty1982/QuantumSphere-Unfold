# Menü für Agents

Kurze Übersicht über alle Abläufe, Methoden, Werkzeuge und MCP-Server des Repos, nach Zweck gruppiert. **Nur ein Verzeichnis:** Regeln
stehen in `AGENTS.md` und `notes/agents/`, Schritte in `notes/anleitungen/`. Neue Einträge hier ergänzen; `python tools/release_check.py`
(CI „Docs and release check“) schlägt fehl, wenn ein Ablauf, eine Methode, ein Werkzeug oder ein MCP-Server fehlt oder hier etwas steht, das es
nicht gibt. Format je Zeile: `Pfad` – Zweck. Start: Befehl (aus der Repo-Wurzel, wo nichts anderes steht).

## 1. Einstieg und Übergabe
- `notes/anleitungen/weitermachen.md` – Sitzungsstart, Stand aus Übergabe und Repo rekonstruieren.
- `notes/anleitungen/sitzung-uebergeben.md` – Ende eines Arbeitsblocks: Übergabe neu schreiben.
- `notes/anleitungen/llm-cache-optimieren.md` – Kontext sparsam nutzen.
- `notes/anleitungen/mistral-vibe.md` – Arbeiten mit Mistral (Vibe), Kompaktregeln.
- `notes/anleitungen/github-einstellungen.md` – GitHub- und Copilot-Einstellungen für Releases.

## 2. Hypothesen testen und Runden schreiben
- `notes/anleitungen/hypothese-testen.md` – Test HNN von der Vorab-Notiz bis zur Ergebnis-Notiz.
- `notes/anleitungen/qsc-runde-einbauen.md` – neue Runde v5-rNN schreiben und einbauen.
- `notes/anleitungen/op5-vergleichsmodell-rechnen.md` – Rechnungen am OP5-Vergleichsmodell.
- `notes/anleitungen/frame-werkzeug-matrix.md` – Frame und Versatz je Werkzeug (Pflicht in jeder Vorab-Notiz).
- `notes/anleitungen/wiki-nachziehen.md` – `wiki/` im selben PR nachziehen.
- `notes/anleitungen/qs-werkzeug.md` – Querverweise, Guards, Ledger, Audit, Manifest.

## 3. Methoden (Prüfschritte, je eine `SKILL.md`, direkt lesen)
- `skills/backward-model-check` – vom Ziel rückwärts auf notwendige Modellbedingungen schließen.
- `skills/physical-readout-matching` – mathematischen Zustand einer Messgröße zuordnen.
- `skills/mediator-causality-check` – Vermittler, Pole, Stabilität, Lichtkegel.
- `skills/octonion-sedenion-check` – Produkte, Assoziatoren, Unterräume in Cayley–Dickson-Algebren.
- `skills/finite-weyl-representations` – Weyl-Relation, CCR, Stone–von Neumann, endliche Zyklen.
- `skills/wick-rotation-check` – Zeitentwicklung analytisch fortsetzen.
- `skills/gravitational-scale-check` – Planck-Skalen, Vakuumenergie, gravitative Kopplung.
- `skills/symmetry-protection-check` – Auswahlregeln, Feinabstimmung, Schleifenkorrekturen.
- `skills/finite-jet-compatibility` – höhere Ableitungen eliminieren, Quelle prüfen.
- `skills/noether-identity-check` – Noether-Identitäten, Quellen und Randflüsse.
- `skills/eft-threshold-matching` – schwere Felder eliminieren, Kopplungen abgleichen.
- `skills/orientation-sign-audit` – Händigkeit und Vorzeichen bis zur Messgröße.
- `skills/quantum-protocol-verification` – Schaltkreise, Messstatistik, klassische Auswertung.
- `skills/state-counting-audit` – Zählregeln, Entartungen, Zustandssummen.
- `skills/parameter-identifiability` – messbare Parameterkombinationen, Entartungen.
- `skills/chance-look-elsewhere` – Treffer gegen Zufall und durchsuchte Lesarten abwägen.
- `skills/crypto-pattern-scan` – Folgen auf Wiederholung, Periode, Übergänge prüfen (Werkzeug: `tools/krypto`).
- `skills/persistence-analysis` – Periode in Strom oder Schwingung finden und nachschärfen.
- `skills/qam-mma-mml` – QAM-Aussagen, MML-Anfragen, MMA-Quittungen.
- `skills/qsc-qam-evidence` – gespeicherte QAM/MMA-Belege per Hash prüfen.
- `skills/qsc-prediction-register` – Vorhersagen festschreiben, neue Messung auswerten.

## 4. Rechenwerkzeuge
- `tools/qs.py` – Querverweise, Guards, Ledger, Audit. Start: `python tools/qs.py <kommando>`.
- `tools/framematrix` – Frames R/M/T/P als Gruppoid, Transport, Holonomie. Start: `cd tools/framematrix && python -m framematrix erzeuger`.
- `tools/wortsuche` – kürzeste Nullteiler-Wörter der Sedenionen. Start: `cd tools/wortsuche && python -m wortsuche info`.
- `tools/krypto` – Krypto-/Zufallscheck für Symbolströme (nur diagnostisch). Start: `python tools/krypto/krypto_scan.py report <strom.txt>`.
- `tools/hs_partition.py` – HS-Turm: Aufteilung von Stufen, Generationszustände. Start: `python tools/hs_partition.py --help`.
- `tools/generate_op5_figures.py` – OP5-Abbildungen neu erzeugen. Start: `python tools/generate_op5_figures.py --help`.
- `tools/batch_pruefung` – Ergebnis-Notizen per Batch-API prüfen (Hinweise, braucht API-Schlüssel). Start: siehe `tools/batch_pruefung/README.md`.
- `tools/wolfram-mcp` – Wolfram|Alpha als MCP-Server (stdio). Start: `python tools/wolfram-mcp/wolfram_mcp_server.py`, braucht `WOLFRAM_APP_ID`.
- QAM-Aktenwerkzeug je H-Test (kein eigener Ordner unter `tools/`): `python -m qam.tools.htest_record make|verify|backfill`; Rezepte in `qam/recipes/`.

## 5. MCP-Server (Details `mcp/README.md`)
- `mcp/qsc_mcp_server.py` – Audit-Werkzeuge, Guard-Lint, Schichtenliste. Start: `claude mcp add qsc-audit -- python mcp/qsc_mcp_server.py`.
- `mcp/qam_research_server.py` – Vorhersage-Register, Secure Boot, typisierte Frame-Karten (nur lesen). Start: `python mcp/qam_research_server.py`.
- `mcp/qam_readonly_server.py` – QAM-Snapshot abfragen (nur lesen). Start: `python mcp/qam_readonly_server.py`.
- `mcp/qam_typed_server.py` – typisierte Werkzeuge für eingefrorene Companion-Quellen. Start: `python mcp/qam_typed_server.py`.
- `mcp/qam_batch_server.py` – MML-Paar-Stapel und HDL-Referenzvergleich. Start: `python mcp/qam_batch_server.py`.

## 6. Veröffentlichung (nur mit Freigabe des Autors)
- `notes/anleitungen/zenodo-datenbank-vorbereiten.md` – Aussagen-Datenbank und LLM-Kontext abgleichen.
- `notes/anleitungen/zenodo-release.md` – neue Version auf Zenodo.
- `notes/anleitungen/zenodo-release-uebergabe.md` – Release-Vorbereitung an ein LLM übergeben.
- `notes/anleitungen/paper-release.md` – eigenständige Papers als eigene Zenodo-Records.
- `tools/release_check.py` – Release-Vollständigkeit, Links und dieses Menü prüfen. Start: `python tools/release_check.py`.
- `tools/wiki_release_sync.py` – Wiki-Abgleich mit dem Release-Stand: `--check` ist CI-Gate vor jeder Veröffentlichung (Baseline-Seiten, Release-Blöcke, Wiki-Pflege, Sidebar, Links, Guard-Regel), `--apply` aktualisiert die mechanischen Felder. Start: `python tools/wiki_release_sync.py --check`.
- `tools/issue_sync.py` – OP-Issues (#10–#16, #131, #189, Register #17) mit dem Forschungsstand abgleichen: `--apply` postet Fortschrittskommentare und läuft automatisch nach jedem Merge auf main via `issue-sync.yml` (dort direkt mit `--check` verifiziert; auf Research-PRs selbst nicht als Gate, weil das Wiki dort um die neue Runde voraus ist). Zukunftsnennungen wie „nächste freie Nummern“ zählen nicht als erledigte Runde. Start: `python tools/issue_sync.py --check`; Regressionstest: `python -m unittest discover -s tools -p 'test_issue_sync.py' -v`.
- `tools/test_issue_sync.py` – Regressionstests für `tools/issue_sync.py`, insbesondere Zukunftsnennungen versus tatsächlich kommentierte Runden. Start: `python -m unittest discover -s tools -p 'test_issue_sync.py' -v`.
- `tools/paper_release.py` – Release-Pipeline der Einzelpapers. Start: `python tools/paper_release.py --help`.
- `tools/zenodo_publish.py` – Zenodo-Hilfe (nie Token ausgeben). Start: `python tools/zenodo_publish.py --help`.
- `tools/zenodo_fix_preview.py` – Standardvorschau eines Records setzen. Start: `python tools/zenodo_fix_preview.py --record <id> --file <name>`.
