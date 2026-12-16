# Deutscher Preprint, Fassung 0.14.0: Release-Paket

**Status (16.12.2026): Version-DOI 10.5281/zenodo.25303951 am 16.12.2026 reserviert (Deposition 25303951), endgültig gebaut; Upload und Veröffentlichung nur mit Freigabe des Autors.**
Gemeinsam und gegenseitig verlinkt: Companion v5.15.0 10.5281/zenodo.25303952, „One Object, Three Frames“ 1.11.0 10.5281/zenodo.25303954 und QAM-Paper 1.8.0 10.5281/zenodo.25303953.
Concept-DOI 10.5281/zenodo.24405552; Vorgänger 0.13.0 vom 15.12.2026, [Record 25220579](https://zenodo.org/records/25220579), DOI 10.5281/zenodo.25220579 (188 Seiten). Ältere Fassungen bleiben sichtbar. Weiter nur `deposition_id`.

- Quelle: `paper/preprint-de/` (Fassung 0.14.0; `\versiondoi`, `\companionvdoi`, `\oneobjectvdoi` und `\qampapervdoi` gesetzt, Titelseite „Fassung 0.14.0 · 16. Dezember 2026“; Literatur-Links
  `layerv5r114` bis `layerv5r135` auf den Merge-Commit c8e03f5f9c04cdc9e97e548183b8caaea63856ba von PR #1003 gepinnt). Endgültiger Bau mit pdfLaTeX am 16.12.2026 (drei Läufe): **199 Seiten**,
  0 Fehler, 0 Overfull, keine undefinierten Verweise, keine undefinierten Zitate. PDF `Quantum_Sphaera_Preprint_0.14.0.pdf` in diesem Ordner (SHA-256 in `SHA256SUMS.txt`).
- Grundlage: Companion v5.15.0 (Runden v5-r114 bis v5-r134, Register v5-r135; Stand 16.12.2026; DOI 10.5281/zenodo.25303952; Vorgänger v5.14.0, 10.5281/zenodo.25220578). Auf demselben Stand:
  „One Object, Three Frames“ 1.11.0 (10.5281/zenodo.25303954; Vorgänger 1.10.0, 10.5281/zenodo.25220585) und das QAM-Paper 1.8.0 (10.5281/zenodo.25303953; Vorgänger 1.7.0, 10.5281/zenodo.25220584; Concept-DOI 10.5281/zenodo.24655029).
- Metadaten: `release/zenodo/metadata_preprint_de_0_14_0.json` (isVersionOf 24405552, isNewVersionOf 0.13.0 25220579, references Companion v5.14.0 25220578 als Vorgänger der Basis,
  isSupplementTo Companion v5.15.0 25303952, references „One Object, Three Frames“ 1.11.0 25303954 und QAM-Paper 1.8.0 25303953, Repository).
  `publication_date` 2026-12-16.
- Payload: `Quantum_Sphaera_Preprint_0.14.0.pdf` und `SHA256SUMS.txt`; keine LLM-Dateien und kein Begleitarchiv in der Zenodo-Dateiliste.
- Beschreibung, Kurzfassung und Prüfliste: `paper/preprint-de/ZENODO.md`.

## Änderungen gegenüber 0.13.0

Quelle jeder Änderung ist eine Companion-Runde (`sources/research/parts/v5-research-layers.tex`, v5-r114 bis v5-r135); der Artikel gibt sie verkürzt wieder, der Companion ist
maßgeblich. Kein offenes Problem ist geschlossen, kein Guard aufgehoben, keine Vorhersage entschieden. Die Änderungen stehen mit Begründung im Anhang D.1 des Artikels.

- **Stärke der Strafe, Zeitumkehr und Lichtpunkt** (v5-r114 bis v5-r118, H604 bis H608; `08-tests.tex`, Abschnitt 5.4).
- **Koch-Flocke, Koch-Kräuselung und Julia-Mengen** (v5-r119 bis v5-r123, H609 bis H613; `08-tests.tex`).
- **Zählung am Lichtpunkt, zwei Nähen und d = 2** (v5-r124 bis v5-r128, H614 bis H618; `08-tests.tex`).
- **Quasikristall aus Zeit und Licht** (v5-r129, H619; `06-geometry.tex`).
- **Kompensator auf einer Scheibe, um die Fano-Linien und bis zum ersten Wechsel der Portpräferenz** (v5-r130 bis v5-r134, rückblickende Erkundungen, nicht registriert; `08-tests.tex`).
- **Register v5-r135** (Stand 16.12.2026): Abschnitt 5.11 „Vorhersagen dieser Fassung (Stand 16. Dezember 2026)“, Label `sec:predictions-0-14`; alle 27 Zeilen und alle Abhängigkeitszeilen
  unverändert, Z4 bei ⅔. Seed-Liste: 6 Zahlen, 1 Bit (B4), 8 Setzungen.
- **Anhang D:** D.1 neu „Fassung 0.14.0 gegenüber Fassung 0.13.0“ (Label `app:changes-0-14`); D.10 neu: Register der Fassung 0.13.0 im Wortlaut der veröffentlichten Fassung (Label `sec:predictions-0-13`).
- Titelseite, Zusammenfassung, Literatur: `oneobject` auf 1.11.0, `qampaper` auf 1.8.0; `layerv5r114` bis `layerv5r135` neu, „erschienen mit Companion v5.15.0“ (DOI fest).

## Stand der Schritte

1. Pins: `layerv5r114` bis `layerv5r135` und die SOURCES-Zeilen auf den Merge-Commit c8e03f5f9c04cdc9e97e548183b8caaea63856ba von PR #1003 gepinnt.
2. Reservierung der vier DOIs erledigt (16.12.2026), DOIs in Metadaten und Artikel eingetragen, endgültig gebaut (199 Seiten).
3. Upload, Prüfung des Entwurfs und der Vorschau, Veröffentlichung, Vorschau erneut prüfen: steht noch aus (nur mit Freigabe des Autors).
