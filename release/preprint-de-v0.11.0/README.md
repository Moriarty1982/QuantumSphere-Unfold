# Deutscher Preprint, Fassung 0.11.0: Release-Paket

**Status (7.12.2026): reserviert (Version-DOI 10.5281/zenodo.24949073, deposition 24949073); Upload und Veröffentlichung laufen mit Freigabe des Autors.** Reserviert ebenso: Companion v5.12.0 10.5281/zenodo.24949080,
„One Object, Three Frames“ 1.8.0 10.5281/zenodo.24949078 und QAM-Paper 1.5.0 10.5281/zenodo.24949079. Concept-DOI 10.5281/zenodo.24405552; Vorgänger 0.10.0 vom 5.12.2026,
[Record 24867366](https://zenodo.org/records/24867366), DOI 10.5281/zenodo.24867366 (136 Seiten). Ältere Fassungen bleiben sichtbar. Später nur `deposition_id`.

- Quelle: `paper/preprint-de/` (Fassung 0.11.0; `\versiondoi`, `\companionvdoi`, `\oneobjectvdoi` und `\qampapervdoi` gesetzt, Titelseite „Fassung 0.11.0 · 7. Dezember 2026“).
  Prüfbau mit pdfLaTeX am 7.12.2026 (drei Läufe, Kopie nach /tmp; Entwurfs-PDF in `/mnt/project-files/release-v5-12-0-entwuerfe/preprint-de_0.11.0_entwurf.pdf`, nicht im Repository): **151 Seiten**,
  0 Overfull, keine undefinierten Verweise, keine doppelten Labels. Endgültiger Bau mit DOIs am 7.12.2026: 151 Seiten, 0 Overfull, PDF `Quantum_Sphaera_Preprint_0.11.0.pdf` in diesem Ordner (SHA-256 in `SHA256SUMS.txt`).
- Grundlage: Companion v5.12.0 (Runden v5-r29 bis v5-r42 und Register v5-r43, Stand 7.12.2026; Version-DOI noch nicht reserviert; Vorgänger v5.11.0, 10.5281/zenodo.24867351). Auf demselben Stand:
  „One Object, Three Frames“ 1.8.0 (Vorgänger 1.7.0, 10.5281/zenodo.24867378) und das QAM-Paper 1.5.0 (Vorgänger 1.4.0, 10.5281/zenodo.24867382; Concept-DOI 10.5281/zenodo.24655029).
- Metadaten: `release/zenodo/metadata_preprint_de_0_11_0.json` (isVersionOf 24405552, isNewVersionOf 0.10.0 24867366, isSupplementTo Companion v5.12.0 [Platzhalter
  `10.5281/zenodo.RESERVE-COMPANION-V5.12.0`], references Companion v5.11.0 [24867351], „One Object, Three Frames“ 1.8.0 [Platzhalter `10.5281/zenodo.RESERVE-OOTF-1.8.0`], QAM-Paper 1.5.0 [Platzhalter
  `10.5281/zenodo.RESERVE-QAM-PAPER-1.5.0`] und Repository). Die Platzhalter nach der Reservierung ersetzen; die anderen drei Records verweisen auf den Preprint (Platzhalter `10.5281/zenodo.RESERVE-PREPRINT-DE-0.11.0`).
  `publication_date` 2026-12-07, vorläufig (auf den Tag der Veröffentlichung setzen).
- Payload (nach dem endgültigen Bau): `Quantum_Sphaera_Preprint_0.11.0.pdf` und `SHA256SUMS.txt`; keine LLM-Dateien und kein Begleitarchiv in der Zenodo-Dateiliste. Das PDF liegt noch nicht in diesem Ordner.
- Beschreibung, Kurzfassung und Prüfliste: `paper/preprint-de/ZENODO.md`.

## Änderungen gegenüber 0.10.0

Quelle jeder Änderung ist eine Companion-Runde (`sources/research/parts/v5-research-layers.tex`, v5-r29 bis v5-r43; v5-r42 und v5-r43 bei der Vorbereitung noch Quellstand); der Artikel gibt sie verkürzt wieder, der Companion ist
maßgeblich. Kein offenes Problem ist geschlossen, kein Guard aufgehoben, keine Vorhersage entschieden. Die Änderungen stehen mit Begründung im Anhang D.1 des Artikels; hergeleitet, gesetzt, gemessen und
nachträglich gefunden sind im Haupttext getrennt. Der Haupttext hatte die Runden v5-r29 bis v5-r41 schon als „Quellstand“ eingearbeitet (Abschnitt „Nächste Fassung“); jetzt sind sie Teil der Fassung, die Quellstand-Vermerke entfallen.

- **Runden v5-r29 bis v5-r32** (H478 bis H511): Wand zu M, Einbahn-Wand, Zählung mit getragenen Zuständen; zwei Lesarten von β (½ ln 3), Tau-Beziehung, volles Modell der geladenen Leptonen; volle Massenmatrix, Strom als Drehung, „nur Ströme“;
  Rahmen, Wörterbuch, Produkt-Kern.
- **Runden v5-r33 bis v5-r41** (Erkundung „Frames im flachen Vier-Sektoren-Bild“, Punkte 39 bis 66, H512 bis H517, H524 bis H527, H529): OP5-Sonden-Lauf mit Kern-Sonde, Takt, Idee I3, Kopplungsfenster, Nullteiler-Kreise und -Wörter, Drehung durch die Zeit;
  zweite Zählung hinter γ_L (H518 bis H522, alle widerlegt); Strang μ ≈ ¾ in Schwarzschild–de Sitter (k754, H523, H525).
- **Runde v5-r42** (H528, trägt teilweise): Auftauen der S2-Leiter; Wortlaut von Z1 (γ_L = γ_M/γ_T mit Zählpunkt und eingefrorenem Zustand der S2-Leiter; nur umbenannt, kein Eintrag fällt).
- **Register v5-r43** (Stand 7.12.2026): Abschnitt 5.11 „Vorhersagen dieser Fassung (Stand 7. Dezember 2026)“, Label `sec:predictions-0-11`; alle 27 Zeilen und alle Abhängigkeitszeilen unverändert, keine neue Vorhersage, keine Berichtigung,
  keine Messung nach dem 5.12.2026; nachgezogen nur Eingaben (Z1-Wortlaut, Zählregel S2, OP5-Erkundung; Modellfortschritt). Seed-Liste unverändert: 6 Zahlen, 1 Bit (B4), 8 Setzungen.
- **Anhang D:** D.1 neu „Fassung 0.11.0 gegenüber Fassung 0.10.0“ (aus dem bisherigen Abschnitt „Nächste Fassung“, Label `app:changes-0-11`; Neu / Korrigiert und zurückgezogen / Register / Seed-Liste); D.2 bis D.6 die Änderungen
  gegenüber 0.9.0 bis 0.5.0; D.7 neu: Register der Fassung 0.10.0 im Wortlaut der veröffentlichten Fassung (Label `sec:predictions-0-10`, ohne die Nachträge zu H478 ff.); D.8 bis D.11 die Register 0.9.0 bis 0.6.0; D.12 das Register 0.5.0; D.13 frühere Fassungen, neu mit 0.10.0.
- Titelseite, Zusammenfassung (Fassung 0.11.0 nimmt v5-r29 bis v5-r42 und das Register v5-r43 auf), Literatur: `oneobject` auf 1.8.0 (Vorgänger 1.7.0), `qampaper` auf 1.5.0 (Vorgänger 1.4.0); `layerv5r19` bis `layerv5r28` „erschienen mit Companion v5.11.0“ (DOI fest);
  `layerv5r29` bis `layerv5r41` und neu `layerv5r42`, `layerv5r43` „erscheint mit Companion v5.12.0“. Nebenbei `\emergencystretch` gesetzt (0 Overfull).

## Stand der Schritte

1. Pins: `layerv5r29` bis `layerv5r43` auf Commits gepinnt; die Links, die vorher auf `main` zeigten, auf den Merge-Commit 368133ef von PR #862 (enthält alle Runden bis v5-r43); Labels der Runden v5-r42/r43 stehen in der Literatur.
2. Reservierung der vier DOIs erledigt (7.12.2026), DOIs in Metadaten und Artikel eingetragen, endgültig gebaut.
3. Upload, Prüfung des Entwurfs und der Vorschau, Veröffentlichung, Vorschau erneut prüfen: siehe Vermerk nach der Veröffentlichung.

**Veröffentlicht am 7.12.2026** (Freigabe des Autors, Vorschau des veröffentlichten Records geprüft): Version-DOI 10.5281/zenodo.24949073.
