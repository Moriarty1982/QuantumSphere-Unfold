# Deutscher Preprint, Fassung 0.12.0: Release-Paket

**Status (11.12.2026): veröffentlicht am 11.12.2026 mit Freigabe des Autors** ([Record 25072236](https://zenodo.org/records/25072236), Version-DOI 10.5281/zenodo.25072236, 172 Seiten; Publish-Run 48675012579, Quellstand 4bfe72db7eb1813dbd4e644328e7332bda044675). Gemeinsam und gegenseitig verlinkt veröffentlicht: Companion v5.13.0 10.5281/zenodo.25072237, „One Object, Three Frames“ 1.9.0 10.5281/zenodo.25072238 und QAM-Paper 1.6.0 10.5281/zenodo.25072241. Concept-DOI 10.5281/zenodo.24405552; Vorgänger 0.11.0 vom 7.12.2026, [Record 24949073](https://zenodo.org/records/24949073), DOI 10.5281/zenodo.24949073 (151 Seiten). Ältere Fassungen bleiben sichtbar. Weiter nur `deposition_id`.

- Quelle: `paper/preprint-de/` (Fassung 0.12.0; `\versiondoi`, `\companionvdoi`, `\oneobjectvdoi` und `\qampapervdoi` gesetzt, Titelseite „Fassung 0.12.0 · 10. Dezember 2026“; Literatur-Links
  `layerv5r44` bis `layerv5r78` auf den Merge-Commit 87e05ac0b604dbe74fe25afb7593d62435cf2793 von PR #900 gepinnt). Endgültiger Bau mit pdfLaTeX am 11.12.2026 nach den Berichtigungen aus PR #905 (drei Läufe, Quellstand 4bfe72d): **172 Seiten**,
  0 Overfull, keine undefinierten Verweise, keine undefinierten Zitate, keine doppelten Labels. PDF `Quantum_Sphaera_Preprint_0.12.0.pdf` in diesem Ordner (SHA-256 in `SHA256SUMS.txt`).
- Grundlage: Companion v5.13.0 (Runden v5-r44 bis v5-r78, Register v5-r78; Stand 10.12.2026; DOI 10.5281/zenodo.25072237; Vorgänger v5.12.0, 10.5281/zenodo.24949080). Auf demselben Stand:
  „One Object, Three Frames“ 1.9.0 (10.5281/zenodo.25072238; Vorgänger 1.8.0, 10.5281/zenodo.24949078) und das QAM-Paper 1.6.0 (10.5281/zenodo.25072241; Vorgänger 1.5.0, 10.5281/zenodo.24949079; Concept-DOI 10.5281/zenodo.24655029).
- Metadaten: `release/zenodo/metadata_preprint_de_0_12_0.json` (isVersionOf 24405552, isNewVersionOf 0.11.0 24949073, references Companion v5.12.0 24949080 als Vorgänger der Basis,
  isSupplementTo Companion v5.13.0 25072237, references „One Object, Three Frames“ 1.9.0 25072238 und QAM-Paper 1.6.0 25072241, Repository).
  `publication_date` 2026-12-11.
- Payload (nach dem endgültigen Bau): `Quantum_Sphaera_Preprint_0.12.0.pdf` und `SHA256SUMS.txt`; keine LLM-Dateien und kein Begleitarchiv in der Zenodo-Dateiliste.
- Beschreibung, Kurzfassung und Prüfliste: `paper/preprint-de/ZENODO.md`.

## Änderungen gegenüber 0.11.0

Quelle jeder Änderung ist eine Companion-Runde (`sources/research/parts/v5-research-layers.tex`, v5-r44 bis v5-r78); der Artikel gibt sie verkürzt wieder, der Companion ist
maßgeblich. Kein offenes Problem ist geschlossen, kein Guard aufgehoben, keine Vorhersage entschieden. Die Änderungen stehen mit Begründung im Anhang D.1 des Artikels.

- **Runden v5-r44 bis v5-r59** (OP5-Sonden-Lauf und Wandtopologie; H530 bis H543): Wahlregeln und Zeitpfeil im OP5-Sonden-Lauf (v5-r44), Kegel m>0 mit gezieltem Takt und ohne Bounce
  (v5-r45), vorhersagbare Taktrichtung über das Vorzeichen des Kreuzterms X (v5-r46), Takt-Zeiten, Übertragung des Startvorzeichens und Rückwirkung λ mit ihrem Fenster (v5-r47),
  π-Sprung-Topologie der Wand mit Monodromie, Hopf-Band und Blatt-Schließung (v5-r48, k776 bis k784), Lesart A abgeleitet (v5-r49), Naht-Klasse (v5-r50), das letzte Bit als Vorhersage
  (H540, v5-r52), Exoten-Audit (v5-r59).
- **Runden v5-r60 bis v5-r67** (Stelle und Schließstruktur; k796 bis k804): Fall-Audit und Wand-Bedingungsprofil (v5-r60), H543 mit ihrer Berichtigung (v5-r61, v5-r66), Inventur,
  Schließstruktur, Gestalt-Kriterium mit Nullmodell, Wand-Kopplungsenergie (v5-r62 bis v5-r67).
- **Runden v5-r68 bis v5-r77** (Bombe, Gegenproben, Zielrouten; k805 bis k813): Bomben-Menü und -Waage pinnen nichts (v5-r68, v5-r69), SymPy-Gegenproben 23/23 PASS und 49/55 SAMPLED
  mit quantifiziertem O(√δ)-Bias (v5-r70, v5-r71), Ruhe am Ziel und Ruhekarte (v5-r72, v5-r73), Registerbreiten-Konditionierung: ε\* = 0,240736559995722 dreibeinig ohne dokumentierte
  Skala (k811, v5-r74), Extremalkondition am Ziel (k812) und Zielfüllung asymptotisch, 1 − g_n ≈ 1,010408·n^−0,9332 mit ill-definierter Rate (k813, v5-r76), Wolfram-Querverifikation
  check1 bis check5, 10/10 PASS (v5-r77).
- **Register v5-r78** (Stand 10.12.2026): Abschnitt 5.12 „Vorhersagen dieser Fassung (Stand 10. Dezember 2026)“, Label `sec:predictions-0-12`; alle 27 Zeilen und alle Abhängigkeitszeilen
  von Fassung 0.11.0 bleiben unverändert, keine Zeile kommt hinzu, entfällt oder wird berichtigt, keine Eingabe neu gefasst, keine Messung nach dem 7.12.2026 benutzt. Seed-Liste unverändert:
  6 Zahlen, 1 Bit (B4), 8 Setzungen.
- **Anhang D:** D.1 neu „Fassung 0.12.0 gegenüber Fassung 0.11.0“ (Label `app:changes-next`; Neu / Korrigiert und zurückgezogen / Register / Seed-Liste); D.8 neu: Register der Fassung 0.11.0
  im Wortlaut der veröffentlichten Fassung (Label `sec:predictions-0-11`); die Register 0.10.0 bis 0.6.0 rutschen entsprechend nach hinten.
- Titelseite, Zusammenfassung (Fassung 0.12.0 nimmt v5-r44 bis v5-r77 und das Register v5-r78 auf), Literatur: `oneobject` auf 1.9.0 (Vorgänger 1.8.0), `qampaper` auf 1.6.0 (Vorgänger 1.5.0);
  `layerv5r44` bis `layerv5r78` neu, „erschienen mit Companion v5.13.0“ (DOI fest); `layerv5r29` bis `layerv5r43` „erschienen mit Companion v5.12.0“ (DOI fest).

## Stand der Schritte

1. Pins: `layerv5r44` bis `layerv5r78` auf den Merge-Commit 87e05ac0b604dbe74fe25afb7593d62435cf2793 von PR #900 gepinnt (enthält alle Runden bis v5-r78); die Links, die vorher auf
   `main` zeigten, sind umgestellt.
2. Reservierung der vier DOIs erledigt (10.12.2026), DOIs in Metadaten und Artikel eingetragen, endgültig gebaut.
3. Upload, Prüfung des Entwurfs und der Vorschau durch den Autor, Veröffentlichung, Vorschau erneut prüfen: steht noch aus.
