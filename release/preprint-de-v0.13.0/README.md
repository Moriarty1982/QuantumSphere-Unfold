# Deutscher Preprint, Fassung 0.13.0: Release-Paket

**Status (15.12.2026): veröffentlicht am 15.12.2026 mit Freigabe des Autors** ([Record 25220579](https://zenodo.org/records/25220579), Version-DOI 10.5281/zenodo.25220579, 188 Seiten; Publish-Run 49458999059, Quellstand eaa00b849ba360ee4ea95705b4edd5fd792a1974).
Gemeinsam und gegenseitig verlinkt veröffentlicht: Companion v5.14.0 10.5281/zenodo.25220578, „One Object, Three Frames“ 1.10.0 10.5281/zenodo.25220585 und QAM-Paper 1.7.0 10.5281/zenodo.25220584.
Concept-DOI 10.5281/zenodo.24405552; Vorgänger 0.12.0 vom 11.12.2026, [Record 25072236](https://zenodo.org/records/25072236), DOI 10.5281/zenodo.25072236 (172 Seiten). Ältere Fassungen bleiben sichtbar. Weiter nur `deposition_id`.

- Quelle: `paper/preprint-de/` (Fassung 0.13.0; `\versiondoi`, `\companionvdoi`, `\oneobjectvdoi` und `\qampapervdoi` gesetzt, Titelseite „Fassung 0.13.0 · 15. Dezember 2026“; Literatur-Links
  `layerv5r79` bis `layerv5r113` auf den Merge-Commit 6645805ef72fc608d11bfcc0d1b720aa7b1a7020 von PR #984 gepinnt). Endgültiger Bau mit pdfLaTeX am 15.12.2026 (drei Läufe): **188 Seiten**,
  0 Fehler, 0 Overfull, keine undefinierten Verweise, keine undefinierten Zitate, keine LaTeX-Warnungen. PDF `Quantum_Sphaera_Preprint_0.13.0.pdf` in diesem Ordner (SHA-256 in `SHA256SUMS.txt`).
- Grundlage: Companion v5.14.0 (Runden v5-r79 bis v5-r112, Register v5-r113; Stand 15.12.2026; DOI 10.5281/zenodo.25220578; Vorgänger v5.13.0, 10.5281/zenodo.25072237). Auf demselben Stand:
  „One Object, Three Frames“ 1.10.0 (10.5281/zenodo.25220585; Vorgänger 1.9.0, 10.5281/zenodo.25072238) und das QAM-Paper 1.7.0 (10.5281/zenodo.25220584; Vorgänger 1.6.0, 10.5281/zenodo.25072241; Concept-DOI 10.5281/zenodo.24655029).
- Metadaten: `release/zenodo/metadata_preprint_de_0_13_0.json` (isVersionOf 24405552, isNewVersionOf 0.12.0 25072236, references Companion v5.13.0 25072237 als Vorgänger der Basis,
  isSupplementTo Companion v5.14.0 25220578, references „One Object, Three Frames“ 1.10.0 25220585 und QAM-Paper 1.7.0 25220584, Repository).
  `publication_date` 2026-12-15.
- Payload: `Quantum_Sphaera_Preprint_0.13.0.pdf` und `SHA256SUMS.txt`; keine LLM-Dateien und kein Begleitarchiv in der Zenodo-Dateiliste.
- Beschreibung, Kurzfassung und Prüfliste: `paper/preprint-de/ZENODO.md`.

## Änderungen gegenüber 0.12.0

Quelle jeder Änderung ist eine Companion-Runde (`sources/research/parts/v5-research-layers.tex`, v5-r79 bis v5-r113); der Artikel gibt sie verkürzt wieder, der Companion ist
maßgeblich. Kein offenes Problem ist geschlossen, kein Guard aufgehoben, keine Vorhersage entschieden. Die Änderungen stehen mit Begründung im Anhang D.1 des Artikels.

- **Wandkette** (v5-r79 bis v5-r82, v5-r84, v5-r86, v5-r93, v5-r97, v5-r98; `06-geometry.tex`): Restannahmen, Feldgleichung, Band, Köpfe, Automat, Schließzahl, Wandtiefe, k_eff.
- **Kompensator, Wörterbücher, Zeitumkehr** (v5-r85, v5-r87 bis v5-r92, v5-r101, v5-r103; `08-tests.tex`): Kompensator neu entworfen, Kernwörter, Wörterbücher, HC-Messung,
  Zeitumkehr an der Wand, Zustands-Wörterbuch, Meridian, Richtung der Kräuselung, Phasenformel in Grad 8.
- **Stelle** (v5-r100, v5-r102, v5-r104 bis v5-r111; `08-tests.tex`): HC-Potential, mitdrehender Rahmen, T-Vorzeichen, Zeit der Stelle, Paarkopplung, Mittelfeld, mitgedrehte Strafe, Winkel der Stelle.
- **Sedenionen und Lean** (v5-r94 bis v5-r96, v5-r99; `08-tests.tex`).
- **Seed-Liste und Stärke Z4** (v5-r83): Seed-Liste nach Art (k838); Z4 bleibt bei ⅔ (der erwogene Setzungstausch gegen λ = 1/√2 ist nicht angewandt, Entscheidung des Autors vom 15.12.2026; H569 als Befund).
- **Berichtigungen** (v5-r112): H219, H194, H466; Urteile unverändert.
- **Register v5-r113** (Stand 15.12.2026): Abschnitt 5.11 „Vorhersagen dieser Fassung (Stand 15. Dezember 2026)“, Label `sec:predictions-0-13`; alle 27 Zeilen und alle Abhängigkeitszeilen
  unverändert, Z4 bei ⅔; die Werte mit 1/√2 nur festgehalten, nicht registriert. Seed-Liste: 6 Zahlen, 1 Bit (B4), 8 Setzungen.
- **Anhang D:** D.1 neu „Fassung 0.13.0 gegenüber Fassung 0.12.0“ (Label `app:changes-0-13`); D.9 neu: Register der Fassung 0.12.0 im Wortlaut der veröffentlichten Fassung (Label `sec:predictions-0-12`).
- Titelseite, Zusammenfassung, Literatur: `oneobject` auf 1.10.0, `qampaper` auf 1.7.0; `layerv5r79` bis `layerv5r113` neu, „erschienen mit Companion v5.14.0“ (DOI fest).

## Stand der Schritte

1. Pins: `layerv5r79` bis `layerv5r113` und die SOURCES-Zeilen auf den Merge-Commit 6645805ef72fc608d11bfcc0d1b720aa7b1a7020 von PR #984 gepinnt.
2. Reservierung der vier DOIs erledigt (15.12.2026), DOIs in Metadaten und Artikel eingetragen, endgültig gebaut (188 Seiten).
3. Upload, Prüfung des Entwurfs und der Vorschau, Veröffentlichung, Vorschau erneut prüfen: steht noch aus (nur mit Freigabe des Autors).
