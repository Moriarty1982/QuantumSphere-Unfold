**Reserviert am 29.11.2026:** Version-DOI 10.5281/zenodo.24648449; Companion v5.7.0 10.5281/zenodo.24648448 (isSupplementTo), „One Object, Three Frames“ 1.3.0 10.5281/zenodo.24648450 (references). Die Platzhalter weiter unten sind damit ersetzt; Links auf 9381927 gepinnt.

# Zenodo-Angaben zur Fassung 0.6.0

**Status:** vorbereitet am 29.11.2026 (Entwurf); nicht reserviert, nicht hochgeladen, nicht veröffentlicht. Es gibt keinen Zenodo-Entwurf und
keine Version-DOI für 0.6.0; die Titelseite zeigt bis zur Reservierung „wird bei der Reservierung auf Zenodo vergeben“, Zusammenfassung und
Literatur zeigen bei Companion v5.7.0 und „One Object, Three Frames“ 1.3.0 „Version-DOI wird reserviert“ (Makros `\companionvdoi`,
`\oneobjectvdoi` in `article.tex`). Eine neue Zenodo-Version entsteht nur mit ausdrücklicher Freigabe des Autors (`AGENTS.md`), und jeder einzelne
Zenodo-Schritt braucht sie ebenfalls. Die Fassung wird zusammen mit dem Companion v5.7.0 und „One Object, Three Frames“ 1.3.0 vorbereitet.
Concept-DOI 10.5281/zenodo.24405552; vorige Fassung 0.5.0 (28.11.2026, 66 Seiten), [Record 24632440](https://zenodo.org/records/24632440),
DOI 10.5281/zenodo.24632440; davor 0.4.0, DOI 10.5281/zenodo.24563916, 0.3.0, DOI 10.5281/zenodo.24497991, 0.2.0, DOI 10.5281/zenodo.24481107,
und 0.1.0, DOI 10.5281/zenodo.24405553. Alle älteren Fassungen bleiben sichtbar.

**Umsetzung:** Metadaten maschinenlesbar in `release/zenodo/metadata_preprint_de_0_6_0.json`, Paket, Änderungsliste und Schrittfolge in
`release/preprint-de-v0.6.0/README.md`. Seitenzahl nach dem ersten lokalen Build eintragen (in der Vorbereitungssitzung war kein pdfLaTeX verfügbar).

## Vorgeschlagene Metadaten
- **Titel:** Quantum Sphaera: Auf dem Weg zu einem gemeinsamen Rahmen für Materie, Eichstruktur und Raumzeitgeometrie
- **Version:** 0.6.0 (Vorschlag); **Datum:** 2026-11-29, vorläufig (auf den Tag der Veröffentlichung setzen)
- **Sprache:** Deutsch; **Typ:** Preprint; **Lizenz:** CC BY 4.0 (wie 0.1.0 bis 0.5.0)
- **Schlagwörter:** Quantum Sphaera; mathematische Physik; Heisenberg-Kompensator; Koide-Relation; Brannen-Phase; Neutrinomassen;
  Neutrinomischung; OP5; QAM; Barbero-Immirzi-Parameter; Horizontzählung; Cayley-Dickson-Turm; Sedenionen; CP-Verletzung; Vorhersageregister
- **Verwandte Werke** (Dauerauftrag des Autors vom 28.11.2026): isVersionOf Concept-DOI 10.5281/zenodo.24405552; isNewVersionOf
  10.5281/zenodo.24632440 (Fassung 0.5.0); isSupplementTo Quantum Sphaera Companion v5.7.0 (Version-DOI noch nicht reserviert, Platzhalter
  `10.5281/zenodo.RESERVE-COMPANION-V5.7.0`); references „One Object, Three Frames“ 1.3.0 (Platzhalter `10.5281/zenodo.RESERVE-OOTF-1.3.0`);
  references Companion v5.6.0 (10.5281/zenodo.24632437) als Vorgänger der Basis; Repository github.com/Moriarty1982/QuantumSphere-Unfold.
  Gegenstück: Companion `isSupplementedBy` Preprint, „One Object, Three Frames“ 1.3.0 `references` Preprint (Platzhalter
  `10.5281/zenodo.RESERVE-PREPRINT-DE-0.6.0`, gleiche Schreibweise in `metadata_physics_standalone_1_3_0.json`).

## Beschreibung (deutsch)
Dieser deutschsprachige Preprint fragt, was ein Heisenberg-Kompensator leisten müsste, und folgt dieser Frage vom Photon zu einem gemeinsamen mathematischen Träger für Materie, Eichstruktur und Raumzeitgeometrie. Ein Feldbeispiel präzisiert die Rolle der Projektion, die Biquaternionen dienen als Träger, und ein Vergleich mit der Dixon-Algebra grenzt ein, wo ein Generationsindex sitzen kann. Die Massenauslese wird an der Koide-Relation untersucht; das Vorzeichen des Oktantschritts erweist sich als Zeitorientierung der Auslese, die kein Baustein festlegt. Eine Fallstudie zu OP5 verfolgt eine präparierte Materiequelle bis zum geometrischen Achsenkontrast. Die bedingten Zahlenwerte hängen an einer einzigen Zahl β; die Zählregel, aus der sie folgt, ist ein Postulat und nicht hergeleitet. Das Bild der Leptonenmassen braucht daneben eine gemessene Zahl, einen gemeinsamen Drehwinkel der Phase.

Neu gegenüber Fassung 0.5.0 (doi:10.5281/zenodo.24632440), nach den Companion-Schichten v4.10.0-r76 bis r80 (erscheinen mit Companion v5.7.0): Abschnitt 5.11 zur θ₁₂-Störung. Er beginnt mit einer Korrektur: Die in Fassung 0.5.0 genannte Weggabel „sin²θ₁₂ ≳ 0,315 mit |sin δ_CP| ≈ 1 oder ≈ 0,304 mit |sin δ_CP| ≈ 0,65“ und der Boden 0,3155 (H208) gelten nur für einzelne Störrichtungen und Paare; mit Kombinationen aus mehr als zwei Richtungen ist der zentrale Wert bei erhaltenen Massen und nahezu maximaler CP erreichbar (H246). Die Korrelation ist keine Strukturvorhersage mehr (Fehler: zu enger Suchraum); die Minimalvorhersage mit K₂ allein, sin²θ₁₂ = 0,3195, bleibt. Das Zweigvorzeichen der Leptonphase ist keine Setzung mehr, sondern folgt aus √m ≥ 0 und der reellen neutralen Form N̂ (gesetzt, H173); φ > 0 folgt (H245). Die Lage der θ₁₂-Störung, −30° − x/2, folgt aus einer Zuordnung der drei Oktonion-Kopien zu den Kanten des Generationsdreiecks (Wörterbuch Kopie↔Kante, gesetzt; H263–H265), ihre Stärke κ = 2√(2/3)·x aus einem gesetzten Kopien-Anteil 2/3 (H261); damit ist θ₁₃ wieder eine Vorhersage. Ein Vorzeichenbit, die relative Orientierung der Kopien-Ströme, bleibt offen (H266–H269). Eine Erkundung zu OP2 (H270) baut einen selbstadjungierten Dirac-Operator auf dem antisymmetrischen Sektor ohne die zurückgezogene frühere Arbeit; sein Spektralversatz ist ½, nicht β. Neuer Abschnitt 5.12 hält die Vorhersagen dieser Fassung mit Datum (29. November 2026) nach dem Register der Runde r80 fest; der Abschnitt der Fassung 0.5.0 bleibt sichtbar. Unverändert: normale Ordnung; Σm_ν = 59,30 ± 0,24 meV; m_β = 8,87 meV; m_ββ = 1,29 bis 4,00 meV; R; die Lesarten H9 (0,30862) und H176 (0,3019); Ω_m = β² = 0,30185; m_W = 80,3615 GeV; m_τ. Geändert: die Strukturlesart von sin²θ₁₂ auf die Minimalvorhersage 0,3195 (Fehler). Zurückgezogen: die θ₁₂–CP-Korrelation mit Boden 0,3155 (Fehler). Neu (Modellfortschritt, nicht blind, zählt nur gegen künftige Daten): volles Mischungsmodell mit sin²θ₁₂ = 0,30405, sin²θ₁₃ = 0,02180, sin²θ₂₃ = 0,49449 und |δ_CP| = 101,5° (Vorzeichen vom Modell nicht festgelegt). Keine Zeile ist nach einer neuen Messung verschoben.

Geltungsbereich. Der Preprint beansprucht keine Lösung der offenen Probleme des Quantum Sphaera Companion (OP1–OP5, C5, C6/T2); keines ist geschlossen und keine gesperrte Aussage (Guard) aufgehoben. Keine Vorhersage ist entschieden. Maßgebliche Fassung der Herleitungen ist der Companion (v5.7.0, Version-DOI bei der Reservierung eintragen; Vorgänger v5.6.0, doi:10.5281/zenodo.24632437). Der englische Artikel „One Object, Three Frames“, Fassung 1.3.0 (Version-DOI bei der Reservierung eintragen), baut auf demselben Stand auf.

## Kurzfassung (englisch)
This German-language preprint asks what a Heisenberg compensator would have to do and follows the question from the photon to a common mathematical carrier for matter, gauge structure and spacetime geometry. The conditional numbers rest on a single number β, which follows from a counting rule adopted as a postulate (not derived); the lepton picture needs one measured rotation angle φ. New in version 0.6.0, following Companion layers v4.10.0-r76 to r80 (to appear with Companion v5.7.0): a correction — the θ₁₂–CP correlation and the floor 0.3155 stated in version 0.5.0 hold only for single perturbation directions and pairs and are withdrawn as a structural prediction (error: too small a search space); the minimal prediction sin²θ₁₂ = 0.3195 stays. The branch sign of the lepton phase now follows from √m ≥ 0 and a real neutral form (set); φ > 0 follows. The position of the θ₁₂ perturbation follows from a set copy–edge dictionary of the three octonion copies, its strength from a set copy share 2/3, so that θ₁₃ is again a prediction; one sign bit stays open. An exploration of OP2 constructs a self-adjoint Dirac operator on the antisymmetric sector whose spectral offset is ½, not β. A new dated section records the predictions as of 29 November 2026 (register r80): unchanged neutrino masses, R, H9, H176, Ω_m, m_W, m_τ; the full mixing model sin²θ₁₂ = 0.30405, sin²θ₁₃ = 0.02180, sin²θ₂₃ = 0.49449, |δ_CP| = 101.5° (sign not fixed) is new and not blind. The section of version 0.5.0 stays visible. All open problems (OP1–OP5, C5, C6/T2) remain open; no guard is lifted.

## Vor dem Release prüfen
- Literaturlinks pinnen: `layersr76r80`, `branchsign`, `theta12strand`, `op2dirac` und die neuen SOURCES-Zeilen (5.11, 5.12) zeigen auf `main`; nach dem
  Merge auf den Merge-Commit setzen. Die übrigen Pins (8ac762a9, 3fc66afd, c0657a6a, 73d6a5d7, 1f7318f5, d2020d17) bleiben.
- Abschnitte 5.11 und 5.12 gegen den gemergten Companion-Text der Runden r76 bis r80 abgleichen. Bei der Vorbereitung wurden sie gegen die
  Ergebnis-Notizen (H245–H270), `k478_out.txt` und den Entwurf von r80 (`rounds/v4100_r80_round.tex`, `register_v5_7_0.md`) geprüft; r77 bis r80
  entstanden parallel und können sich bis zum Merge noch ändern.
- Nach der Reservierung `\versiondoi`, `\companionvdoi` und `\oneobjectvdoi` setzen und die drei Platzhalter in der Metadaten-Datei ersetzen; PDF bauen
  (0 Overfull prüfen, besonders die beiden Tabellen in 5.12), Seitenzahl hier, im Release-README und in der Beschreibung eintragen.
- `publication_date` und das Datum der Titelseite vor dem Veröffentlichen auf den tatsächlichen Tag setzen, „(Entwurf)“ aus der Versionszeile
  entfernen; den Stand der Vorhersagen (29. November 2026) nicht ändern, außer der Modellstand ändert sich bis dahin (dann mit Begründung).
- Nach jedem Hochladen und nach dem Veröffentlichen die Vorschau auf Zenodo prüfen (Haupt-PDF `Quantum_Sphaera_Preprint_0.6.0.pdf` als
  Vorschau, keine Abbildung, keine geerbte Datei) und bei Bedarf mit `zenodo-fix-preview.yml` korrigieren.
