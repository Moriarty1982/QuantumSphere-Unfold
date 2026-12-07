# QAM-Paper „What a Conclusion Rests On“, Fassung 1.5.0

**Status (07.12.2026): reserviert (Version-DOI 10.5281/zenodo.24949079), Upload/Veröffentlichung laufen mit Freigabe des Autors.** (Platzhalter ersetzt.) Reservierung, Upload und Veröffentlichung nur mit ausdrücklicher Freigabe des Autors. Vorfassung: 1.4.0,
Record 24867382, Version-DOI 10.5281/zenodo.24867382 (veröffentlicht 05.12.2026), Concept-DOI 10.5281/zenodo.24655029 (in den Metadaten
`isVersionOf`). Ablauf: `notes/anleitungen/paper-release.md`, Abschnitt „Spätere Fassungen“; Reservierung mit `new_version_of=24867382`,
danach nur `deposition_id`.

Vorbereitet zusammen mit Companion v5.12.0 (Vorgänger v5.11.0, 10.5281/zenodo.24867351), dem deutschen Artikel 0.11.0 (Vorgänger 0.10.0,
10.5281/zenodo.24867366) und „One Object, Three Frames“ 1.8.0 (Vorgänger 1.7.0, 10.5281/zenodo.24867378).

## Begründung einer neuen Fassung

Kleine Fassung nur auf der Werkzeugseite (Muster 1.3.0/1.4.0); Kern (Teil I), Schaltungen (Faszikel 2) und Physik unverändert. Seit 1.4.0:

- Register v5.12.0 (Companion-Runde v5-r43, 07.12.2026): alle 27 Zeilen und alle Abhängigkeitszeilen unverändert, nichts neu, nichts
  entfallen, keine Berichtigung; nur beschriebene Eingaben nachgezogen (Wortlaut Z1, Zählregel, Erkundung der Vergleichsläufe), Seed-Liste
  unverändert (6 Zahlen, 1 Bit, 8 Setzungen); keine Messung nach 05.12.2026 benutzt. Der Text nennt keinen Hash, sondern den Befehl
  `python -m qam.recipes.prediction_register verify`.
- Neue Werkzeuge im Paper-Umfang seit 1.4.0: keine (in `qam/`, `mcp/`, `tools/krypto/` wurden seit dem 05.12. nur Rundenmaterial und
  Notizen ergänzt, keine Änderung an Rezepten, Kernel, MCP-Servern, die der Artikel beschreibt; nicht Zeile für Zeile geprüft).
- Zählerstand: `s8_graph.tex` nennt unverändert „400 (on 5 December 2026)“; nicht neu gezählt. `a_reproduction.tex`: nur zwei Befehle
  ergänzt (Vergleich v5.11.0 → v5.12.0, `verify`), keine Zahl geändert.

## Was geändert ist (gegenüber 1.4.0)

| Datei | Änderung |
|---|---|
| `f1_register.tex` | sieben Registerversionen; v5.12.0 beschrieben (27 unverändert, keine Berichtigung, keine Vorhersage); Einfrier-Satz „5.9.0 bis 5.12.0“; Boot-Satz „5.8.0 bis 5.12.0“ |
| `f3_bindings.tex` | Vergleich v5.11.0 → v5.12.0 und „latest = Standard“; Tabelle `tab:bindings` Stand 7. Dezember 2026; `ex:f3-compare511` fragt nicht mehr nach dem Standard; neue Übung `ex:f3-compare512` vor `ex:f3-typed` |
| `a_answers.tex` | Datum der Prüfungen; Lösung zu `ex:f3-compare511` gekürzt; Lösung der neuen Übung (als Erwartung formuliert, siehe offen) |
| `a_reproduction.tex` | Befehle `compare-registers` v5.11.0 → v5.12.0 und `prediction_register verify` |
| `references.tex` | Companion v5.12.0, deutscher Artikel 0.11.0, OOTF 1.8.0, je „Version DOI to be reserved“ mit Vorfassung und Concept-DOI |
| `a_changes.tex` | neuer Abschnitt „Version 1.5.0 (7 December 2026; Version DOI to be reserved)“: new / changed with reason / withdrawn: nothing; Verweis auf 1.4.0 unter ihrer DOI |
| `release-info.tex` | entfernt (Titelseite zeigt die Entwurfszeile); `stamp` schreibt die Datei nach der Reservierung neu |
| `README.md` | 1.4.0 als veröffentlicht, 1.5.0 in Vorbereitung |
| `release/papers/qam-standalone.json` | 1.5.0: Dateinamen, `payload_dir` `release/qam-standalone-v1.5.0`, `tag` `qam-paper-v1.5.0`, Metadaten neu, `new_version_of` 24867382; `deposition_id`, `version_doi` leer; `release_date` 2026-12-07 (vorläufig) |
| `release/zenodo/metadata_qam_standalone_1_5_0.json` | neu: Absatz „New in version 1.5.0“, Begleitabsatz; `isNewVersionOf` 24867382, `isVersionOf` 24655029, `isSupplementTo`/`references` Companion-Concept-DOI, `references` auf die Vorgängerversionen 5.11.0, 0.10.0, 1.7.0; `isSupplementTo` auf die neuen Version-DOIs nach deren Reservierung |

`record_snapshot.qam` und `main.qam` unverändert.

## Geprüft (07.12.2026)

- `python tools/paper_release.py build --paper qam-standalone`: 61 Seiten, Overfull 0, Underfull 12, keine Log-Fehler, keine
  undefinierten/doppelten Verweise (Log durchsucht), Hashes der eigenen Akte stimmen.
- Entwurfs-PDF: `/mnt/project-files/release-v5-12-0-entwuerfe/qam-paper_1.5.0_entwurf.pdf`.

## Nicht geprüft / offen

- Register-Datei `qam/recipes/data/register_v5_12_0.json/.qam` lag beim Bau noch nicht vor: die Befehle `compare-registers` v5.11.0 →
  v5.12.0 und `prediction_register verify` sind nicht ausgeführt; die Lösung der Übung `ex:f3-compare512` (27 unverändert, 0 geändert,
  keine Abhängigkeitszeile bewegt, `consistent: true`, Tabelle nur „model progress“) ist nach der Vorgabe formuliert und nach Anlegen des
  Registers zu prüfen (auch „Tabelle nur model progress“ und der Standard `LATEST`/Vergleichsstandard v5.12.0 in `qam/recipes/prediction_register.py` und `mcp/`).
- `python tools/paper_release.py check --paper qam-standalone` nicht ausgeführt (vor der Reservierung ausführen).
- Version-DOIs von Companion v5.12.0, Preprint 0.11.0 und OOTF 1.8.0 fehlen bis zur Reservierung (Metadaten, `references.tex`).
- Zahl „400“ in `s8_graph.tex` nicht neu gemessen.

**Veröffentlicht am 7.12.2026** (Freigabe des Autors, Vorschau des veröffentlichten Records geprüft): Version-DOI 10.5281/zenodo.24949079.
