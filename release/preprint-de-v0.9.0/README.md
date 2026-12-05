# Deutscher Preprint, Fassung 0.9.0: Release-Paket

**Veröffentlicht am 4.12.2026 mit Freigabe des Autors** (Entscheidungskarte „Reservieren und veröffentlichen“). Record https://zenodo.org/records/24830838, Version-DOI 10.5281/zenodo.24830838 (Workflow „Zenodo Release“, Upload Lauf 47336231362, Veröffentlichung Lauf 47337071152). Dateien: `Quantum_Sphaera_Preprint_0.9.0.pdf` (117 Seiten) und `SHA256SUMS.txt`. Vorschau danach geprüft (`zenodo-fix-preview.yml`, Lauf 47339496447): `Quantum_Sphaera_Preprint_0.9.0.pdf`, nichts zu korrigieren.

**Status (4.12.2026): Version-DOI 10.5281/zenodo.24830838 reserviert (Deposition 24830838); Upload und Veröffentlichung folgen.** DOIs reserviert am 4.12.2026 mit Freigabe des Autors (Karte „Reservieren und veröffentlichen“): Companion v5.10.0 10.5281/zenodo.24830837, Preprint 0.9.0 10.5281/zenodo.24830838, „One Object, Three Frames“ 1.6.0 10.5281/zenodo.24830839, QAM-Paper 1.3.0 10.5281/zenodo.24830842. Ab jetzt nur `deposition_id`. Concept-DOI 10.5281/zenodo.24405552; Vorgänger 0.8.0 vom
2.12.2026, [Record 24749856](https://zenodo.org/records/24749856), DOI 10.5281/zenodo.24749856 (99 Seiten). Ältere Fassungen bleiben sichtbar.

- Quelle: `paper/preprint-de/` (Fassung 0.9.0, Entwurf; `\versiondoi`, `\companionvdoi`, `\oneobjectvdoi` und `\qampapervdoi` seit der
  Reservierung gesetzt, Titelseite, Zusammenfassung und Literatur zeigen die DOIs). Prüfbau mit pdfLaTeX im Container: 0 Overfull, keine
  undefinierten Verweise.
- Grundlage: Companion v5.10.0 (Runden v5-r06 bis v5-r17 und Register v5-r18, Stand 4.12.2026; Version-DOI 10.5281/zenodo.24830837; Vorgänger
  v5.9.0, 10.5281/zenodo.24749833). Auf demselben Stand: „One Object, Three Frames“ 1.6.0 (10.5281/zenodo.24830839; Vorgänger 1.5.0, 10.5281/zenodo.24749857) und das
  QAM-Paper 1.3.0 (10.5281/zenodo.24830842; Vorgänger 1.2.0, 10.5281/zenodo.24749832; Concept-DOI 10.5281/zenodo.24655029).
- Metadaten: `release/zenodo/metadata_preprint_de_0_9_0.json` (isVersionOf 24405552, isNewVersionOf 0.8.0 24749856, isSupplementTo Companion
  v5.10.0, references Companion v5.9.0, „One Object, Three Frames“ 1.6.0, QAM-Paper 1.3.0 und Repository). Die Platzhalter sind am 4.12.2026 durch die reservierten DOIs
  ersetzt (24830837, 24830839, 24830842); die drei anderen Records verweisen auf 24830838.
- Payload: `Quantum_Sphaera_Preprint_0.9.0.pdf` (mit Version-DOI auf der Titelseite) und `SHA256SUMS.txt`.
- Beschreibung, Kurzfassung und Prüfliste: `paper/preprint-de/ZENODO.md`.

## Änderungen gegenüber 0.8.0

Quelle jeder Änderung ist eine Companion-Runde (`sources/research/parts/v5-research-layers.tex`, v5-r06 bis v5-r18); der Artikel gibt sie
verkürzt wieder, der Companion ist maßgeblich. Kein offenes Problem ist geschlossen, kein Guard aufgehoben, keine Vorhersage entschieden. Die
Änderungen stehen mit Begründung im Anhang D.1 des Artikels.

- **Runden v5-r06 bis v5-r17** (eingearbeitet in den Entwurf nach 0.8.0): Seed-Liste als Maßstab (H347), von elf auf neun strukturelle Setzungen
  (H404 bis H406); Ordnung der Neutrinomassen keine eigene Wahl (H357); Gewichte des Kompensators aus der Stromerhaltung (H359); Teile des
  Zählpostulats mit Trägern auf der Hopf-Sphäre (H355, H356, H358, H360 bis H367); Tiefe, Wand zu M und Massenwand von G (H368 bis H378);
  Kern als faire Hälfte, Viertelphasen-Operator W, Kompensator-Familie und Z2 (H379 bis H392, Strang Z2 angehalten), Strang W angehalten
  (H393 bis H403); Ladungsachse e8 aus der Uhr, CT-003 auf ein Bit (H407 bis H411); Graviton über dem Licht ausgeschlossen, Baum und Rand b = 0
  (H412, H413); N̂ reell als Wahl des Trägers s, Stromerhaltung gegen Zählregel (H414, H415); Selbststabilisierung widerlegt, Seed-Landschaft (H416,
  H417); vierte Richtung und vierter Bereich (H418 bis H420). Eingearbeitet in die Abschnitte 4.5, 5.4, 5.7, 5.8, 5.9, 5.10, 5.12 und die Hinweise.
- **Register v5-r18** (Stand 4.12.2026): Abschnitt 5.11 „Vorhersagen dieser Fassung (Stand 4. Dezember 2026)“, Label `sec:predictions-0-9`. Alle
  27 Zeilen und Werte unverändert, keine neue Vorhersage, keine Messung nach dem 2.12.2026. Beschreibung der Zeile Massenordnung (H227) auf den
  Wortlaut von H357 gebracht (folgt aus K = 2/3, der Größe von φ, den Bäumen mit gemeinsamem Versatz und N̂ reell; keine eigene Wahl) und von
  mehreren Eingaben geschärft (Zählregel, K = 2/3, N̂ reell, SÂ und Lage N, Vorzeichen von sin δ_CP, Ladungsachse und CT-003, neue Eingabezeile
  Seed-Liste), jeweils Modellfortschritt. Nicht registriert festgehalten: rückwärts bestimmte Werte (H347, H358), Seed-Landschaft (H417),
  masseloses Graviton (H412), Vermutung H333 (Frist 31.12.2030).
- **Anhang D:** D.1 „Fassung 0.9.0 gegenüber Fassung 0.8.0“ (aus dem bisherigen Abschnitt „Nächste Fassung (in Vorbereitung)“; Neu / Korrigiert mit
  Begründung / Zurückgezogen: keine Aussage / Register mit den Beschreibungsänderungen); D.2 bis D.4 die Änderungen gegenüber 0.7.0, 0.6.0 und
  0.5.0; D.5 neu: Register der Fassung 0.8.0 im Wortlaut des Tags `preprint-de-v0.8.0` mit Hinweis auf die DOI 10.5281/zenodo.24749856 (ohne die
  beiden Absätze zu k525/k526/H305 und H306–H308, die in 5.11 stehen bleiben); D.6 bis D.8 die Register 0.7.0, 0.6.0 und 0.5.0; D.9 frühere
  Fassungen, neu mit 0.8.0.
- Titelseite „Fassung 0.9.0 (Entwurf) · 4. Dezember 2026“; Zusammenfassung nennt v5-r06 bis v5-r17, das Register v5.10.0, den Vorgänger 0.8.0,
  Companion v5.10.0, „One Object, Three Frames“ 1.6.0 und den QAM-Artikel 1.3.0. Literatur: `oneobject` auf 1.6.0 (Vorgänger 1.5.0), `qampaper`
  auf 1.3.0 (Vorgänger 1.2.0); `layerv5r01` bis `layerv5r05` „veröffentlicht mit Companion v5.9.0“; `layerv5r06` bis `layerv5r17`
  „erscheint mit Companion v5.10.0“; neu `layerv5r18` (Link auf `main`, vor dem Release pinnen).

## Nächste Schritte mit Freigabe des Autors

1. Merge der Vorbereitung (Dauerauftrag: bei grüner CI).
2. Reservierung als neue Fassung von 24749856, danach nur noch `deposition_id`. Companion v5.10.0, „One Object, Three Frames“ 1.6.0 und das
   QAM-Paper 1.3.0 reservieren (eigene Records) und die DOIs in `\companionvdoi`, `\oneobjectvdoi`, `\qampapervdoi` und in der Metadaten-Datei
   eintragen.
3. `\versiondoi` setzen, `layerv5r06` bis `layerv5r18` und die SOURCES-Zeilen zu v5-r06 bis v5-r18 auf den Merge-Commit pinnen, „(Entwurf)“
   entfernen, PDF bauen (0 Overfull, besonders die Tabellen in 5.11 und D.5), Prüfsumme.
4. Upload, Prüfung des Entwurfs und der Vorschau, Veröffentlichung mit endgültigem Datum, Vorschau erneut prüfen.
