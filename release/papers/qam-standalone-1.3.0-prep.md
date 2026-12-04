# QAM-Paper „What a Conclusion Rests On“, Fassung 1.3.0

**Veröffentlicht am 4.12.2026 mit Freigabe des Autors** (Entscheidungskarte „Reservieren und veröffentlichen“). Record https://zenodo.org/records/24830842, Version-DOI 10.5281/zenodo.24830842, Concept-DOI 10.5281/zenodo.24655029 (Workflow „Paper release“, Upload Lauf 47336193231, Veröffentlichung Lauf 47337067440, Paketquellstand `d55a57a7990ffb8adcd7872af9f51e539a8f782a`). Dateien: PDF (59 Seiten), Quellarchiv des Papers, QAM-Record, `SHA256SUMS.txt`. Vorschau im Veröffentlichungslauf geprüft: `QAM_What_a_Conclusion_Rests_On_v1.3.0.pdf`, nichts zu korrigieren. Der Text unten ist der Stand der Vorbereitung.

**Status (04.12.2026): Version-DOI 10.5281/zenodo.24830842 reserviert (Deposition 24830842), gestempelt mit `paper_release.py stamp`; Upload und Veröffentlichung folgen.** DOIs reserviert am 4.12.2026 mit Freigabe des Autors (Karte „Reservieren und veröffentlichen“): Companion v5.10.0 10.5281/zenodo.24830837, Preprint 0.9.0 10.5281/zenodo.24830838, „One Object, Three Frames“ 1.6.0 10.5281/zenodo.24830839, QAM-Paper 1.3.0 10.5281/zenodo.24830842. Ab jetzt nur `deposition_id`. Die Platzhalter sind ersetzt; die Tabelle beschreibt den Stand der Vorbereitung. Vorfassung: 1.2.0, Record 24749832, Version-DOI 10.5281/zenodo.24749832
(veröffentlicht 02.12.2026, Tag `qam-paper-v1.2.0`), Concept-DOI 10.5281/zenodo.24655029 (in den Metadaten `isVersionOf`). Ablauf:
`notes/anleitungen/paper-release.md`, Abschnitt „Spätere Fassungen“; Reservierung mit `new_version_of=24749832`, danach nur `deposition_id`.

Vorbereitet zusammen mit Companion v5.10.0 (Vorgänger v5.9.0, 10.5281/zenodo.24749833), dem deutschen Artikel 0.9.0 (Vorgänger 0.8.0,
10.5281/zenodo.24749856) und „One Object, Three Frames“ 1.6.0 (Vorgänger 1.5.0, 10.5281/zenodo.24749857); Regel des Autors: bei jedem
Release alle vier Werke nachziehen und gegenseitig verlinken.

## Begründung einer neuen Fassung

Kleine Fassung nur auf der Werkzeugseite (Muster 1.2.0); Kern (Teil I), Schaltungen (Faszikel 2) und Physik unverändert. Seit 1.2.0:

- Register v5.10.0 (Companion-Runde v5-r18, 4.12.2026): alle 27 Zeilen und alle Abhängigkeitszeilen unverändert, nur beschreibende
  Änderungen (Spezifikation `notes/research/v5_r18_vorhersage_register_v5_10_0/register_v5_10_0.md`); Maschinenform
  `qam/recipes/data/register_v5_10_0.json` wird vom Hauptagenten angelegt.
- Zählerstand (Vorbehalt): `s8_graph.tex` nennt unverändert „292 (on 2 December 2026)“. Kommt der QAM-Record von v5.10.0 (vermutlich 54
  Einträge) in die Record-Ordner, meldet die Indexierung einen höheren Wert; dann Zahl und Datum nachziehen.
- Gegenterm-Register: CT-003 neu gefasst (`notes/research/counterterms/register_ct003_2026_12_03.py`, Lebenszyklus
  `partially_constrained`). Der Artikel nennt keine Gegenterme einzeln; keine Änderung.
- Windows-CI-Beschleunigung (#621): im Artikel stehen keine Testlaufzeiten; keine Änderung.
- Krypto-/Zufallswerkzeuge `tools/krypto` (#677, #678, #680): ein Satz in `f3_bindings.tex` (Python-Abschnitt), ausdrücklich diagnostisch,
  außerhalb von QAM, ohne Beleg und ohne Statusänderung; keine neue Zeile in `tab:bindings`.

## Was geändert ist (gegenüber 1.2.0)

| Datei | Änderung |
|---|---|
| `f1_register.tex` | fünf Registerversionen; v5.10.0 beschrieben; Einfrier-Satz (5.9.0 und 5.10.0 im datierten Stand) |
| `f3_bindings.tex` | Vergleich v5.9.0 → v5.10.0 und „latest = default“; Tabelle `tab:bindings` Stand 4. Dezember 2026; neue Übung `ex:f3-compare510` vor `ex:f3-typed` (diese rückt um eins); Satz zu `tools/krypto` |
| `a_answers.tex` | Datum der Prüfungen; Lösung der neuen Übung (Erwartung, Befehl noch nicht gegen die Maschinenform gelaufen) |
| `a_reproduction.tex` | Befehl `compare-registers` v5.9.0 → v5.10.0 |
| `references.tex` | Companion v5.10.0, deutscher Artikel 0.9.0, OOTF 1.6.0, je „Version DOI to be reserved“ mit Vorfassung und Concept-DOI |
| `a_changes.tex` | neuer Abschnitt „Version 1.3.0 (4 December 2026; Version DOI to be reserved)“; nichts zurückgezogen |
| `release-info.tex` | entfernt (Titelseite zeigt die Entwurfszeile); `stamp` schreibt die Datei nach der Reservierung neu |
| `README.md` | 1.2.0 als veröffentlicht, 1.3.0 in Vorbereitung |
| `release/papers/qam-standalone.json` | 1.3.0: Dateinamen, `payload_dir` `release/qam-standalone-v1.3.0`, `tag` `qam-paper-v1.3.0`, Metadaten neu, `new_version_of` 24749832; `deposition_id`, `version_doi` leer; `release_date` 2026-12-04 (vorläufig) |
| `release/zenodo/metadata_qam_standalone_1_3_0.json` | neu: Absatz „New in version 1.3.0“, Begleitabsatz, Scope; `isNewVersionOf` 24749832, `isVersionOf` 24655029, `isSupplementTo`/`references` Companion-Concept-DOI, `references` v5.9.0, Artikel 0.8.0, OOTF 1.5.0, Repository; `isSupplementTo` auf die neuen Version-DOIs nach deren Reservierung |

`record_snapshot.qam` unverändert (keine `qam`-Deklaration geändert). Es gab keine neue Zählerkennung für Übungen außer `ex:f3-compare510`.

## Geprüft (04.12.2026)

- Nur Textprüfung: Verweise (`\ref`/`\label`) per `grep` gegen die Quellen abgeglichen; JSON mit `json.loads` geladen.
- Kein TeX im Container: kein Probebau, keine Seitenzahl, keine Overfull-Prüfung. Vor der Reservierung `sh build.sh` und
  `python tools/paper_release.py check --paper qam-standalone` ausführen.

## Nicht geprüft / offen

- `python -m qam.tools.research_mcp compare-registers '{"previous":"v5.9.0","current":"v5.10.0"}'` erst nach Einchecken der
  Registerdateien ausführen; die Lösung der neuen Übung nennt nur die Erwartung (27 unverändert, keine Abhängigkeitszeile, `consistent: true`).
- Die Aussage „latest = Standard der Abfragen“ hängt an der Umstellung der MCP-Standardwerte (v5.9.0 → v5.10.0) durch den Hauptagenten.
- Zählerstand der Indexierung (siehe oben).
