# QAM-Paper „What a Conclusion Rests On“, Fassung 1.4.0

**Status (05.12.2026): Version-DOI 10.5281/zenodo.24867382 reserviert (Deposition 24867382), gestempelt mit `paper_release.py stamp`; Upload und Veröffentlichung folgen.** DOIs reserviert am 5.12.2026: Companion v5.11.0 10.5281/zenodo.24867351, Preprint 0.10.0 10.5281/zenodo.24867366, „One Object, Three Frames“ 1.7.0 10.5281/zenodo.24867378, QAM-Paper 1.4.0 10.5281/zenodo.24867382. Ab jetzt nur `deposition_id`. Die Platzhalter sind ersetzt; die Tabelle beschreibt den Stand der Vorbereitung. Vorfassung: 1.3.0, Record 24830842, Version-DOI 10.5281/zenodo.24830842 (veröffentlicht 04.12.2026, Tag `qam-paper-v1.3.0`), Concept-DOI 10.5281/zenodo.24655029 (in den Metadaten `isVersionOf`). Ablauf: `notes/anleitungen/paper-release.md`, Abschnitt „Spätere Fassungen“.

Vorbereitet zusammen mit Companion v5.11.0 (Vorgänger v5.10.0, 10.5281/zenodo.24830837), dem deutschen Artikel 0.10.0 (Vorgänger 0.9.0,
10.5281/zenodo.24830838) und „One Object, Three Frames“ 1.7.0 (Vorgänger 1.6.0, 10.5281/zenodo.24830839); Regel des Autors: bei jedem
Release alle vier Werke nachziehen und gegenseitig verlinken.

## Begründung einer neuen Fassung

Kleine Fassung nur auf der Werkzeugseite (Muster 1.3.0); Kern (Teil I), Schaltungen (Faszikel 2) und Physik unverändert. Seit 1.3.0:

- Register v5.11.0 (Companion-Runde v5-r28, 05.12.2026): 26 Zeilen unverändert, eine Zeile (`H125-sign-delta`) im Wortlaut berichtigt
  (Quadrant „etwa 282°“ → „etwa 258° (257,71° für die Ein-Feld-Form)“, Grund „error“, Korrektur-Eintrag `C-v5r26-quadrant` in
  `qam/recipes/data/register_corrections.json`), keine Abhängigkeitszeile bewegt; `LATEST` und MCP-Standard v5.11.0
  (`qam/recipes/prediction_register.py`, `mcp/`).
- Secure Boot: Kernel v5 bleibt versiegelt; v5.11.0 wird per Hash und QAM-Record geprüft (`qam/boot/README.md`).
- Zählerstand: `s8_graph.tex` nennt nach der Reservierung 400 (on 5 December 2026), neu gemessen mit `python -m qam.tools.readout_db --db <tmp> index` (292 + 54 + 54 für die Register v5.10.0 und v5.11.0); Eintrag in `a_changes.tex`.

## Was geändert ist (gegenüber 1.3.0)

| Datei | Änderung |
|---|---|
| `f1_register.tex` | sechs Registerversionen; v5.11.0 beschrieben (26 unverändert, 1 berichtigt, Grund error); Einfrier-Satz um 5.11.0; Satz in 4.x zu Registern ohne neue Setzung (Kernel v5 bleibt) |
| `f3_bindings.tex` | Vergleich v5.10.0 → v5.11.0 und „latest = Standard“; Tabelle `tab:bindings` Stand 5. Dezember 2026; `ex:f3-compare510` fragt nicht mehr nach dem Standard; neue Übung `ex:f3-compare511` vor `ex:f3-typed` |
| `a_answers.tex` | Datum der Prüfungen; Lösung zu `ex:f3-compare510` gekürzt; Lösung der neuen Übung mit Befehl und Ergebnis |
| `a_reproduction.tex` | Befehl `compare-registers` v5.10.0 → v5.11.0 |
| `references.tex` | Companion v5.11.0, deutscher Artikel 0.10.0, OOTF 1.7.0, je mit Version-DOI, Vorfassung und Concept-DOI |
| `a_changes.tex` | neuer Abschnitt „Version 1.4.0 (5 December 2026; Version DOI 10.5281/zenodo.24867382)“ mit new / changed with reason (inkl. Berichtigung des Quadranten, Grund error) / withdrawn: nothing; Verweis auf 1.3.0 unter ihrer DOI |
| `release-info.tex` | von `stamp` geschrieben (Titelseite zeigt die Version-DOI) |
| `README.md` | 1.3.0 als veröffentlicht, 1.4.0 in Vorbereitung |
| `release/papers/qam-standalone.json` | 1.4.0: Dateinamen, `payload_dir` `release/qam-standalone-v1.4.0`, `tag` `qam-paper-v1.4.0`, Metadaten neu, `new_version_of` 24830842; `deposition_id`, `version_doi` leer; `release_date` 2026-12-05 (vorläufig) |
| `release/zenodo/metadata_qam_standalone_1_4_0.json` | neu: Absatz „New in version 1.4.0“, Begleitabsatz; `isNewVersionOf` 24830842, `isVersionOf` 24655029, `isSupplementTo`/`references` Companion-Concept-DOI, `references` v5.10.0, Artikel 0.9.0, OOTF 1.6.0, Repository; `isSupplementTo` auf die neuen Version-DOIs nach deren Reservierung |

`record_snapshot.qam` und `main.qam` unverändert (keine `qam`-Deklaration geändert).

## Geprüft (05.12.2026)

- `python -m qam.recipes.prediction_register verify`: „register files, frozen hashes and QAM records agree“.
- `python -m pytest qam/recipes qam/boot -q`: 112 passed, 52 subtests passed.
- `python mcp/check_research_stdio.py` (nach `pip install -r qam/store/requirements.txt`): läuft durch; v5.10.0 → v5.11.0 `{'unchanged': 26, 'changed': 1}`, Kernel v5 passed, Kernel v4 4 Rejections, Vollserver-Vergleich mit Beleg `continue`.
- `python -m qam.tools.research_mcp compare-registers '{"previous": "v5.10.0", "current": "v5.11.0"}'`: 26 unverändert, 1 geändert, `dependency_rows_changed` leer, `consistent: true`, beide `frozen_ok`; Tabelle der Änderungen mit 8 Zeilen (7 „model progress“, 1 „error“).
- `python -m qam.tools.research_mcp boot '{"kernel": "kernel-v5"}'`: passed, 67 Aussagen, keine Rejections.
- Probebau nach /tmp (`sh build.sh`, dreimal): 60 Seiten, 0 Overfull, keine undefinierten Verweise; `main.qam` Hashes stimmen.

## Nicht geprüft / offen

- `python tools/paper_release.py check --paper qam-standalone` nicht ausgeführt (vor der Reservierung ausführen).
- Version-DOIs von Companion v5.11.0, Preprint 0.10.0 und OOTF 1.7.0 fehlen bis zur Reservierung (Metadaten, `references.tex`).

**Veröffentlicht am 5.12.2026** (Freigabe des Autors, Vorschau des veröffentlichten Records geprüft): Version-DOI 10.5281/zenodo.24867382.
