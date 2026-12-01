# QAM-Paper „What a Conclusion Rests On“, Fassung 1.1.0

**Veröffentlicht am 30.11.2026 mit Freigabe des Autors** (Entscheidungskarte 13:13 UTC). Record https://zenodo.org/records/24685175, Version-DOI 10.5281/zenodo.24685175, Concept-DOI 10.5281/zenodo.24655029 (Workflow „Paper release“, Reservierung 46426405602, Upload 46427436275, Veröffentlichung 46430769176; Vorschau danach geprüft: `QAM_What_a_Conclusion_Rests_On_v1.1.0.pdf`). 54 Seiten, 0 overfull. Der Status unten ist der Stand der Vorbereitung.


**Status (30.11.2026): vorbereitet, nicht reserviert, nicht veröffentlicht.** Kein Zenodo-Schritt ist erfolgt, keine DOI. Reservierung,
Upload und Veröffentlichung nur mit ausdrücklicher Freigabe des Autors. Vorfassung: 1.0.0, Record 24655030, Version-DOI
10.5281/zenodo.24655030 (veröffentlicht 29.11.2026, Tag `qam-paper-v1.0.0`). Die Concept-DOI des Records steht nicht im Repo; vor der
Reservierung aus dem Record ablesen und als `isVersionOf` ergänzen. Ablauf: `notes/anleitungen/paper-release.md`, Abschnitt „Spätere Fassungen“;
Reservierung mit `new_version_of=24655030`, danach nur `deposition_id`.

Vorbereitet zusammen mit Companion v5.8.0 (`release/v5.8.0/README.md`), Preprint 0.7.0 und „One Object, Three Frames“ 1.4.0
(`release/papers/physics-standalone-1.4.0-prep.md`); Regel des Autors: bei jedem Release alle vier Werke nachziehen und gegenseitig verlinken.

## Begründung einer neuen Fassung

Seit 1.0.0 hat sich am QAM-Werkzeug inhaltlich geändert: der lesende Forschungsserver mit elf MCP-Werkzeugen für Vorhersage-Register,
Secure Boot und typisierte Frame-Abbildungen (PR #487, Stdio-Prüfung in der CI) und das dritte eingefrorene Register v5.8.0 (Runde
v4.10.0-r85, alle Zeilen unverändert). Die übrigen Commits seit 1.0.0 betreffen nur `qam/editions/v5_research_notes.json` (Companion-Daten),
nicht die QAM. Der Umfang ist klein; die Fassung ist durch den neuen Server und das neue Register gedeckt, nicht durch neue Theorie.

## Was geändert ist (gegenüber 1.0.0)

| Datei | Änderung |
|---|---|
| `f3_bindings.tex` | Abschnitt `sec:llm` (vier Server, Absatz „Registers, boot and frame maps“) war schon mit PR #487 im Haupttext; jetzt zusätzlich Vergleich v5.7.0 → v5.8.0 (27 unverändert, eine Abhängigkeitszeile bewegt, keine Abweichung), Kommandozeile `python -m qam.tools.research_mcp`; Tabelle `tab:bindings` (Stand 30.11.2026, MCP-Zeile mit Forschungswerkzeugen); zwei neue Übungen (Registervergleich, Vierteldrehung zweimal) |
| `f1_register.tex` | drei Registerversionen statt zwei; v5.8.0 beschrieben (kein Wert geändert, Eingaben umbeschrieben, nicht registrierte Ablesungen; warum eine Version ohne Wertänderung eine eigene Version ist; Einfrieren mit DOI-Nachtrag bei der Reservierung); Verweise auf die lesenden Werkzeuge in Register- und Boot-Abschnitt; zwei neue Übungen (Kern v4 booten, Testversion eines unveränderten Registers) |
| `f1_register.tex` (Nachtrag 30.11.) | Absatz zur Abhängigkeitskarte des Registers v5.7.0 (Forschungsnotiz k525, `notes/research/abhaengigkeiten_modellgroessen_k525/`): 25 Zahlen aus 13 stetigen Eingaben nachgerechnet, gemessene Eingaben verschieben höchstens 22 ppm (außer Neutrino-Skala und Mischungsmittel), empfindlichster Stellwert ist ein gesetztes Verhältnis (Elastizität ≈ 24); ausdrücklich außerhalb der QAM, Eintrag ohne Quittung |
| `f2_circuits.tex` (Nachtrag 30.11.) | in `sec:f2-codes` Absatz zum Prüf-Qubit (SWAP-Test, χ² = −4 ln F; H306–H308, `notes/research/swap_test_h306/`) mit drei Grenzen (kein Rechenvorteil; Summe χ² = 9,1 ist Lagebild, kein Test; nicht Teil der QAM, kein Rezept, keine Quittung, Coprozessor nicht benutzt); neue Übung `ex:f2-chi2` vor der letzten Übung (diese rückt von 12.7 auf 12.8); `\cite{buhrman01}` neu in `references.tex`; Lösung in `a_answers.tex`; Befehl in `a_reproduction.tex` (Absatz Fascicle 2); Eintrag in `a_changes.tex` |
| `s8_graph.tex` | Indexierung meldet 238 statt 184 hash-geprüfte Einträge (Stand 30.11.2026; +54 aus `register_v5_8_0.qam`) |
| `a_answers.tex` | Datum der Prüfungen; Lösungen der vier neuen Übungen mit tatsächlichen Ausgaben; Lösung zur Boot-Werkzeug-Übung nennt `run_secure_boot` |
| `a_reproduction.tex` | `secure_boot --kernel kernel-v4`; neuer Absatz „Fascicle 3“ mit `research_mcp`, `test_research_mcp.py`, `mcp/check_research_stdio.py` |
| `references.tex` | Companion v5.8.0, Preprint 0.7.0, OOTF 1.4.0 mit „Version DOI to be reserved“, Vorfassungen und Concept-DOIs |
| `a_changes.tex` | „Next version“ → „Version 1.1.0 (prepared 30 November 2026; Version DOI to be reserved)“: neu, geändert mit Grund, nichts zurückgezogen; Verweis auf 1.0.0-DOI |
| `release-info.tex` | entfernt (Titelseite zeigt die Entwurfszeile); `stamp` schreibt die Datei nach der Reservierung neu |
| `README.md` | Stand 1.1.0 in Vorbereitung |
| `release/papers/qam-standalone.json` | 1.1.0: `pdf_name`, `source_archive`, Akte, `payload_dir` `release/qam-standalone-v1.1.0`, `tag` `qam-paper-v1.1.0`, Metadaten neu, `new_version_of` 24655030; `deposition_id`, `version_doi`, `release_date` leer |
| `release/zenodo/metadata_qam_standalone_1_1_0.json` | neu nach 1.0.0: Absätze „New in version 1.1.0“ und „Scope“ (kein OP gelöst); `isNewVersionOf` 24655030, `isSupplementTo`/`references` Companion-Concept-DOI, `references` v5.7.0, Preprint 0.6.0, OOTF 1.3.0, Repository; keine Platzhalter-Identifier (wie bei v5.8.0), die nach der Reservierung zu ergänzenden Relationen stehen in `notes` |

## Geprüft (30.11.2026, Container, tatsächliche Ausgaben)

- `python3 -m qam.recipes.prediction_register verify`: „register files, frozen hashes and QAM records agree“.
- `python3 -m qam.boot.secure_boot`: „kernel kernel-v5 cab318da88001fcb: 67 statements, 0 rejections“; mit `--kernel kernel-v4`:
  „67 statements, 4 rejections“ (Full-s12, Full-s13, Full-s23, Full-delta von v5.7.0).
- `python -m qam.tools.research_mcp compare-registers` v5.6.0 → v5.7.0: 22 unverändert, 5 neu, 1 zurückgezogen, konsistent, eine
  Abhängigkeitszeile; v5.7.0 → v5.8.0: 27 unverändert, konsistent, eine Abhängigkeitszeile (mit den noch nicht committeten Dateien des
  parallelen Register-Zweigs).
- `python -m pytest qam/tools/test_research_mcp.py`: 13 passed. `apply-frame-maps` über die Kommandozeile scheiterte im Container an
  fehlendem `sqlalchemy`; die Weigerung bei zweimaliger Vierteldrehung ist durch den Test belegt.
- `python -m qam.tools.readout_db --db <scratch> index`: „Indexed 238 hash-verified claims.“
- `python3 qam/tools/qamhash.py verify` auf `record_snapshot.qam`: Eintragshashes stimmen; die Akte des Artikels ist inhaltlich unverändert
  (keine `qam`-Deklaration geändert), daher kein neuer Snapshot nötig.
- `python tools/paper_release.py check --paper qam-standalone`: „Result: ok“.
- Nachtrag 30.11. (Abhängigkeitskarte, Prüf-Qubit): `python3 notes/research/swap_test_h306/k531_chi2_kodierung.py` (Qiskit 2.6.2) gibt
  `k531_out.txt` zeichengleich wieder; `k525_elastizitaeten.py` (Kopie im Scratch-Ordner) gibt `k525_out.txt` zeichengleich wieder.
  Nicht aufgenommen: k526 (PyTorch-Netz), H305 (Geometrie, widerlegt), H309/H310 (Drei-Kopf-Maschine) – keine Buchführungsaussage, kein
  Bezug zu QAM-Werkzeugen. Companion-Runde r86 wird im Artikel nicht genannt (Verweis über `\cite{repo}` mit H-/k-Nummern), weil sie beim
  Nachtrag noch nicht in `v4100-post-release-layers.tex` stand; nach dem Einbau kann ein Verweis ergänzt werden.
- pdflatex (Container, drei Läufe, `TEXINPUTS=.:../../qam//:`): 53 Seiten (vorher 52), 0 Overfull, keine undefinierten Verweise.
- Labels/Verweise: keine doppelten Labels, jeder `\ref` hat ein Ziel (Skriptprüfung).

## Nicht geprüft

- `build.sh` und `paper_release.py build` nicht gelaufen (nur der pdflatex-Prüfbau oben).
- `mcp/check_research_stdio.py` nicht gelaufen (MCP-SDK fehlt im Container); in der CI läuft er.
- Zahlen zu v5.8.0 (27 Einträge, 238 indexierte Einträge, Vergleich 5.7.0 → 5.8.0) hängen an `register_v5_8_0.json`/`.qam` des parallelen
  Zweigs; ändert sich dort etwas, die Stellen in `f1_register.tex`, `f3_bindings.tex`, `s8_graph.tex` und `a_changes.tex` nachziehen. Boot-Zahl
  „67 statements“ prüfen, falls der Secure Boot v5.8.0 mitzählt.
