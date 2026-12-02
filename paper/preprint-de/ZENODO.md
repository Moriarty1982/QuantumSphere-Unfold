# Zenodo-Angaben zur Fassung 0.8.0

**Status:** vorbereitet am 2.12.2026 (Entwurf); nicht reserviert, nicht hochgeladen, nicht veröffentlicht. Es gibt keinen Zenodo-Entwurf und
keine Version-DOI für 0.8.0; die Titelseite zeigt bis zur Reservierung „wird bei der Reservierung auf Zenodo vergeben“, Zusammenfassung und
Literatur zeigen bei Companion v5.9.0, „One Object, Three Frames“ 1.5.0 und dem QAM-Paper 1.2.0 „Version-DOI wird reserviert“ (Makros
`\companionvdoi`, `\oneobjectvdoi`, `\qampapervdoi` in `article.tex`). Eine neue Zenodo-Version entsteht nur mit ausdrücklicher Freigabe des
Autors (`AGENTS.md`), und jeder einzelne Zenodo-Schritt braucht sie ebenfalls. Die Fassung wird zusammen mit dem Companion v5.9.0, „One Object,
Three Frames“ 1.5.0 und dem QAM-Paper 1.2.0 vorbereitet. Concept-DOI 10.5281/zenodo.24405552; vorige Fassung 0.7.0 (30.11.2026, 86 Seiten),
[Record 24685192](https://zenodo.org/records/24685192), DOI 10.5281/zenodo.24685192; davor 0.6.0, DOI 10.5281/zenodo.24648449, 0.5.0, DOI
10.5281/zenodo.24632440, 0.4.0, DOI 10.5281/zenodo.24563916, 0.3.0, DOI 10.5281/zenodo.24497991, 0.2.0, DOI 10.5281/zenodo.24481107, und 0.1.0,
DOI 10.5281/zenodo.24405553. Alle älteren Fassungen bleiben sichtbar. Die Zenodo-Angaben zur Fassung 0.7.0 stehen in der Versionsgeschichte
dieser Datei und in `release/zenodo/metadata_preprint_de_0_7_0.json`.

**Umsetzung:** Metadaten maschinenlesbar in `release/zenodo/metadata_preprint_de_0_8_0.json`, Paket, Änderungsliste und Schrittfolge in
`release/preprint-de-v0.8.0/README.md`. Lokaler Prüfbau des Entwurfs am 2.12.2026 (pdfLaTeX, drei Läufe): 99 Seiten, 0 Overfull, keine
undefinierten Verweise (Seitenzahl nach dem endgültigen Bau mit DOIs bestätigen).

## Vorgeschlagene Metadaten
- **Titel:** Quantum Sphaera: Auf dem Weg zu einem gemeinsamen Rahmen für Materie, Eichstruktur und Raumzeitgeometrie
- **Version:** 0.8.0 (Vorschlag); **Datum:** 2026-12-02, vorläufig (auf den Tag der Veröffentlichung setzen)
- **Sprache:** Deutsch; **Typ:** Preprint; **Lizenz:** CC BY 4.0 (wie 0.1.0 bis 0.7.0)
- **Schlagwörter:** Quantum Sphaera; mathematische Physik; Heisenberg-Kompensator; Koide-Relation; OP5; QAM; Barbero-Immirzi-Parameter; Horizontzählung; Cayley-Dickson-Turm; CP-Verletzung; Brannen-Phase; Neutrinomassen; Vorhersageregister; Neutrinomischung; Sedenionen; Fano-Ebene; Generationen; Lichtablenkung; Quark-Koide-Werte
- **Verwandte Werke** (Dauerauftrag des Autors vom 28.11.2026): isVersionOf Concept-DOI 10.5281/zenodo.24405552; isNewVersionOf
  10.5281/zenodo.24685192 (Fassung 0.7.0); isSupplementTo Quantum Sphaera Companion v5.9.0 (Version-DOI noch nicht reserviert, Platzhalter
  `10.5281/zenodo.RESERVE-COMPANION-V5.9.0`); references „One Object, Three Frames“ 1.5.0 (Platzhalter `10.5281/zenodo.RESERVE-OOTF-1.5.0`) und
  das QAM-Paper 1.2.0 (Platzhalter `10.5281/zenodo.RESERVE-QAM-PAPER-1.2.0`); references Companion v5.8.0 (10.5281/zenodo.24685167) als Vorgänger
  der Basis; Repository github.com/Moriarty1982/QuantumSphere-Unfold. Gegenstück: Companion `isSupplementedBy` Preprint (in
  `metadata_v5_9_0.json` nach der Reservierung nachtragen), „One Object, Three Frames“ 1.5.0 und QAM-Paper 1.2.0 `references` Preprint (Platzhalter
  `10.5281/zenodo.RESERVE-PREPRINT-DE-0.8.0`, gleiche Schreibweise in deren Metadaten verwenden).

## Beschreibung (deutsch)
Dieser deutschsprachige Preprint fragt, was ein Heisenberg-Kompensator leisten müsste, und folgt dieser Frage vom Photon zu einem gemeinsamen mathematischen Träger für Materie, Eichstruktur und Raumzeitgeometrie. Ein Feldbeispiel präzisiert die Rolle der Projektion, die Biquaternionen dienen als Träger, und ein Vergleich mit der Dixon-Algebra grenzt ein, wo ein Generationsindex sitzen kann. Die Massenauslese wird an der Koide-Relation untersucht; das Vorzeichen des Oktantschritts erweist sich als Zeitorientierung der Auslese, die kein Baustein festlegt. Eine Fallstudie zu OP5 verfolgt eine präparierte Materiequelle bis zum geometrischen Achsenkontrast. Die bedingten Zahlenwerte hängen an einer einzigen Zahl β; die Zählregel, aus der sie folgt, ist ein Postulat und nicht hergeleitet. Das Bild der Leptonenmassen braucht daneben eine gemessene Zahl, einen gemeinsamen Drehwinkel φ der Phase. Der Haupttext zeigt den aktuellen Stand; die Änderungen je Version mit Begründung und die früheren Vorhersage-Register stehen in Anhang D.

Neu gegenüber Fassung 0.7.0 (doi:10.5281/zenodo.24685192), nach den Companion-Runden v5-r01 bis v5-r04 und dem Register v5-r05 (erscheinen mit Companion v5.9.0): Die Zwei in K = 2 folgt aus der Projektoreigenschaft des Kompensators; u² = 0 an der Wand zu M und die Casimir-Fläche im Zählpostulat bleiben gesetzt, und die Nähe β_sym ≈ ½ ln 3 ist nachträglich bemerkt und folgt nicht aus der Zählregel (H311–H316). „t = it“ als Tausch: Koide-Kern und u² = 0 sind fest unter dem Tausch, die eingeschränkte Tauschform ist gesetzt; ein laufendes β kostet vier Setzungen und ist nicht übernommen, Ω_M = β² gilt nur heute (H317–H323). Das Vorzeichen von δ_CP lässt sich unter drei Setzungen relativ zur Zeitrichtung des eigenen Zweigs lesen (sin δ_CP < 0, 258,49°; H324–H327); es hängt an der Wahl zwischen dem Wörterbuch der Kopien und dem Dixon-Wörterbuch, die in den Sedenionen nicht zugleich gelten (H341–H343, H345); H125 bleibt unverändert. Für die Koide-Werte der Quarks findet sich kein Mechanismus (Spiegel Lepton/Quark, Frame-Tausch auf dem farbigen Block, H328–H338); die Vermutung K_Down = 3/4, K_Up = 8/9 bei M_Z (H333) ist festgehalten, nicht registriert, und steht in Spannung (p = 0,017). Eine vierte Generation ist widerlegt, ein steriles Singulett hat ohne neue Setzung keinen Platz (H339, H340). Ein Gedankenexperiment mit zwei Sonden gibt die Lichtablenkung der allgemeinen Relativitätstheorie wieder, mit gesetztem γ = 1 und ohne neue Zahl (H344, H346, H348–H354). Abschnitt 5.11 hält die Vorhersagen dieser Fassung mit Datum fest (Stand 2. Dezember 2026, Register v5-r05 des Companion v5.9.0): Alle 27 Zeilen der Fassung 0.7.0 bleiben, keine kommt hinzu, keine entfällt, kein Wert ändert sich, und keine Messung nach dem 30. November 2026 geht ein. Geschärft ist nur die Beschreibung von fünf Zeilen: m_W = 80,3615 GeV mit γ_L als gegenseitigem Lorentz-Faktor von M und M̄ (Fehler der Benennung, v5-r01); |δ_CP| = 101,5° (volles Modell) mit H324 und H325; Ω_m = β² = 0,30185 nur heute (H323); m_τ mit K = 2/3 fest unter dem Tausch (H317, H322); die normale Ordnung (H227) mit H339 und H340 (jeweils Modellfortschritt). Nicht registriert bleiben die Lesart β = ½ ln 3 (m_W = 80,3572 GeV; braucht s = 0 an der Wand zu M und die eingeschränkte Tauschform), die Nähe β_sym ≈ ½ ln 3 und die Vermutung H333 (Neuentscheidung, wenn eine Unsicherheit halbiert ist, spätestens 31.12.2030). Zurückgezogen: keine Aussage. Die Register der Fassungen 0.7.0, 0.6.0 und 0.5.0 bleiben im Anhang unverändert sichtbar.

Geltungsbereich. Der Preprint beansprucht keine Lösung der offenen Probleme des Quantum Sphaera Companion (OP1–OP5, C5, C6/T2); keines ist geschlossen und keine gesperrte Aussage (Guard) aufgehoben. Keine Vorhersage ist entschieden. Die Zählregel, die Gleichberechtigung der Frames und die Lage der Generationen sind gesetzt, nicht hergeleitet. Maßgebliche Fassung der Herleitungen ist der Companion (v5.9.0, Version-DOI wird reserviert; Vorgänger v5.8.0, doi:10.5281/zenodo.24685167). Auf demselben Stand bauen der englische Artikel „One Object, Three Frames“, Fassung 1.5.0, und der QAM-Artikel, Fassung 1.2.0, auf (Version-DOIs werden reserviert; Vorgänger 1.4.0, doi:10.5281/zenodo.24685199, und 1.1.0, doi:10.5281/zenodo.24685175).

## Kurzfassung (englisch)
English summary. This German-language preprint asks what a Heisenberg compensator would have to do and follows the question from the photon to a common mathematical carrier for matter, gauge structure and spacetime geometry. The conditional numbers rest on a single number β, which follows from a counting rule adopted as a postulate (not derived); the lepton picture needs one measured rotation angle φ. New in version 0.8.0, following Companion layers v5-r01 to v5-r04 and the register v5-r05 (to appear with Companion v5.9.0): the two in K = 2 follows from the projector property of the compensator, while u² = 0 at the wall to M stays a setting; the time swap fixes the Koide kernel, and a running β is not adopted (Ω_M = β² holds today only); the sign of δ_CP can be read relative to the time direction under three settings and depends on a choice between two dictionaries that cannot both hold in the sedenions; no mechanism fixes the quark Koide values, and the conjecture K_Down = 3/4, K_Up = 8/9 is recorded but not registered; a fourth generation is excluded; a two-probe thought experiment reproduces general-relativistic light bending without a new number. The dated predictions as of 2 December 2026 (register v5-r05) carry all 27 rows of version 0.7.0 unchanged; only the description of five rows is sharpened. The registers of versions 0.7.0, 0.6.0 and 0.5.0 stay visible in the appendix. All open problems (OP1–OP5, C5, C6/T2) remain open; no guard is lifted.

## Vor dem Release prüfen
- Literaturlinks `layerv5r01` bis `layerv5r05` und die SOURCES-Zeile zu v5-r01 bis v5-r05 zeigen auf `main`; nach dem Merge der Vorbereitung auf
  den Merge-Commit setzen und das PDF neu bauen. Die Pins der älteren Runden (2f3e4f5e, 891c072c, 705e7f1c, 123fa6a9, 93819275, 8ac762a9, 3fc66afd,
  c0657a6a, 73d6a5d7, 1f7318f5, d2020d17) bleiben.
- Abschnitt 5.11 und Anhang D.1 gegen den gemergten Companion-Text der Register-Runde v5-r05 (`sec:v5-r05-register`) abgleichen (bei der
  Vorbereitung lag v5-r05 noch nicht auf `main`; Inhalt nach der Vorgabe des Hauptauftrags: 27 Zeilen unverändert, fünf Beschreibungen,
  drei nicht registrierte Festhaltungen).
- Anhang D.4 gibt das Register der Fassung 0.7.0 im Wortlaut des Tags `preprint-de-v0.7.0` (`501ea112`) wieder; nicht nachträglich ändern.
- Nach der Reservierung `\versiondoi`, `\companionvdoi`, `\oneobjectvdoi` und `\qampapervdoi` setzen und die drei Platzhalter in der
  Metadaten-Datei ersetzen; PDF bauen (0 Overfull prüfen, besonders die Eingabetabelle in 5.11 und die Tabellen in D.4 bis D.6),
  Seitenzahl hier, im Release-README und in der Beschreibung eintragen.
- `publication_date` und das Datum der Titelseite vor dem Veröffentlichen auf den tatsächlichen Tag setzen, „(Entwurf)“ aus der Versionszeile
  entfernen; den Stand der Vorhersagen (2. Dezember 2026) nicht ändern, außer der Modellstand ändert sich bis dahin (dann mit Begründung).
- Nach jedem Hochladen und nach dem Veröffentlichen die Vorschau auf Zenodo prüfen (Haupt-PDF `Quantum_Sphaera_Preprint_0.8.0.pdf` als
  Vorschau, keine Abbildung, keine geerbte Datei) und bei Bedarf mit `zenodo-fix-preview.yml` korrigieren.
