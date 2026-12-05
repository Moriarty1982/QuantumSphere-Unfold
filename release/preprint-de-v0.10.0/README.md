# Deutscher Preprint, Fassung 0.10.0: Release-Paket

**Status (5.12.2026): vorbereitet (Entwurf); nicht reserviert, nicht hochgeladen, nicht veröffentlicht.** Es gibt keinen Zenodo-Entwurf und keine
Version-DOI. Jeder Zenodo-Schritt braucht die ausdrückliche Freigabe des Autors. Concept-DOI 10.5281/zenodo.24405552; Vorgänger 0.9.0 vom
4.12.2026, [Record 24830838](https://zenodo.org/records/24830838), DOI 10.5281/zenodo.24830838 (117 Seiten). Ältere Fassungen bleiben sichtbar.

- Quelle: `paper/preprint-de/` (Fassung 0.10.0, Entwurf; `\versiondoi`, `\companionvdoi`, `\oneobjectvdoi` und `\qampapervdoi` leer bis zur
  Reservierung, dann erscheint auf Titelseite, Zusammenfassung und Literatur jeweils die DOI statt „Version-DOI wird reserviert“). Prüfbau des Entwurfs
  mit pdfLaTeX am 5.12.2026 (drei Läufe, Kopie nach /tmp, nicht im Repository): 136 Seiten, 0 Overfull, keine undefinierten Verweise.
- Grundlage: Companion v5.11.0 (Runden v5-r19 bis v5-r27 und Register v5-r28, Stand 5.12.2026; Version-DOI noch nicht reserviert; Vorgänger
  v5.10.0, 10.5281/zenodo.24830837). Auf demselben Stand: „One Object, Three Frames“ 1.7.0 (Vorgänger 1.6.0, 10.5281/zenodo.24830839) und das
  QAM-Paper 1.4.0 (Vorgänger 1.3.0, 10.5281/zenodo.24830842; Concept-DOI 10.5281/zenodo.24655029).
- Metadaten: `release/zenodo/metadata_preprint_de_0_10_0.json` (isVersionOf 24405552, isNewVersionOf 0.9.0 24830838, isSupplementTo Companion
  v5.11.0 [Platzhalter `10.5281/zenodo.RESERVE-COMPANION-V5.11.0`], references Companion v5.10.0 [24830837], „One Object, Three Frames“ 1.7.0
  [Platzhalter `10.5281/zenodo.RESERVE-OOTF-1.7.0`], QAM-Paper 1.4.0 [Platzhalter `10.5281/zenodo.RESERVE-QAM-PAPER-1.4.0`] und Repository). Die Platzhalter
  vor dem Upload durch die reservierten DOIs ersetzen, sonst lehnt Zenodo die Metadaten ab; die drei anderen Records verweisen auf den Preprint
  (Platzhalter `10.5281/zenodo.RESERVE-PREPRINT-DE-0.10.0`).
- Payload (nach dem Bau): `Quantum_Sphaera_Preprint_0.10.0.pdf` (mit Version-DOI auf der Titelseite) und `SHA256SUMS.txt`; keine LLM-Dateien und kein Begleitarchiv in der Zenodo-Dateiliste.
- Beschreibung, Kurzfassung und Prüfliste: `paper/preprint-de/ZENODO.md`.

## Änderungen gegenüber 0.9.0

Quelle jeder Änderung ist eine Companion-Runde (`sources/research/parts/v5-research-layers.tex`, v5-r19 bis v5-r28; v5-r28 bei der Vorbereitung noch Quellstand);
der Artikel gibt sie verkürzt wieder, der Companion ist maßgeblich. Kein offenes Problem ist geschlossen, kein Guard aufgehoben, keine Vorhersage entschieden. Die
Änderungen stehen mit Begründung im Anhang D.1 des Artikels; hergeleitet, gesetzt, gemessen und nachträglich gefunden sind im Haupttext getrennt.

- **Runden v5-r19 bis v5-r27** (in den Haupttext eingearbeitet, bereits im Entwurf nach 0.9.0; hier abgeglichen): vierter Bereich und Energie-Leck M–T, Leck auf Spinor-Ebene (H421 bis H445);
  Reihenfolge der Re-Phasen, Prüfgleichung im Re-Sektor, B2 gestrichen (H446 bis H449); Ebene der θ₁₂-Störung, B1 gestrichen (H450, H451); Z5 als Bit B4, Lesart C1 (H452 bis H454);
  Lesarten und relative Orientierung hinter B4 (H455 bis H467); S9 gestrichen, Ein-Feld-Zeile H176 abgelöst, Berichtigung zum Quadranten (H468, H469); Zählregel als Gewicht w,
  Koide in der Ebene (1, J), Zeitpfeil und Generationen (H470 bis H477). Seed-Liste von 7 Zahlen, 2 Bits, 9 Setzungen auf 6 Zahlen, 1 Bit (B4), 8 Setzungen
  (Entscheidungen des Autors vom 5.12.2026). Das Vorzeichen von δ_CP folgt im vollen Modell aus S6, S8, B4 (sin δ_CP = −0,97989; 258,49°; rückwärts geprüft, nicht blind).
- **Register v5-r28** (Stand 5.12.2026): Abschnitt 5.11 „Vorhersagen dieser Fassung (Stand 5. Dezember 2026)“, Label `sec:predictions-0-10`. 26 von 27 Zeilen und alle
  Abhängigkeitszeilen unverändert, keine neue Vorhersage, keine Messung nach dem 2.12.2026. **Eine Zeile berichtigt, Grund Fehler:** H125, gedrucktes „etwa 282°“ war
  360° − 77,7° (Arkussinus-Quadrant), der Modellwert der Ein-Feld-Form ist 257,71° (gefunden in Runde v5-r26, H469); sin δ < 0, Kriterium und Datum unverändert. Übrige
  Änderungen nur beschreibend, Grund Modellfortschritt (Vorzeichen von sin δ_CP, Seed-Liste, Zählregel, K = 2/3, N̂ reell, SÂ und B4, Erkundungen v5-r19/v5-r20). Nicht registriert festgehalten:
  Vorzeichen im vollen Modell ohne S9, Ein-Feld-Zeile H176 als abgelöster Kandidat, Leck M–T, rückwärts bestimmte Werte (H347, H358), Seed-Landschaft (H417), masseloses Graviton
  (H412), Vermutung H333 (Frist 31.12.2030).
- **Anhang D:** D.1 „Fassung 0.10.0 gegenüber Fassung 0.9.0“ (aus dem bisherigen Abschnitt „Nächste Fassung (in Vorbereitung)“; Neu / Korrigiert mit Begründung / Zurückgezogen: keine Aussage /
  Register und Seed-Liste); D.2 bis D.5 die Änderungen gegenüber 0.8.0, 0.7.0, 0.6.0 und 0.5.0; D.6 neu: Register der Fassung 0.9.0 im Wortlaut der veröffentlichten Fassung mit Hinweis auf die DOI
  10.5281/zenodo.24830838 (ohne die beiden Absätze zu k525/k526/H305 und H306–H308, die in 5.11 stehen bleiben); D.7 bis D.10 die Register 0.8.0 bis 0.5.0, jeweils mit Hinweis auf die berichtigte
  Quadrantenangabe; D.11 frühere Fassungen, neu mit 0.9.0.
- Titelseite „Fassung 0.10.0 (Entwurf) · 5. Dezember 2026“; Zusammenfassung nennt v5-r19 bis v5-r27, das Register v5.11.0, den Vorgänger 0.9.0, Companion v5.11.0, „One Object, Three Frames“ 1.7.0 und den
  QAM-Artikel 1.4.0. Literatur: `oneobject` auf 1.7.0 (Vorgänger 1.6.0), `qampaper` auf 1.4.0 (Vorgänger 1.3.0); `layerv5r06` bis `layerv5r18` „veröffentlicht mit Companion v5.10.0“ (DOI fest);
  `layerv5r19` bis `layerv5r27` „erscheint mit Companion v5.11.0“; neu `layerv5r28` (Link auf `main`, vor dem Release pinnen).

## Nächste Schritte mit Freigabe des Autors

1. Merge der Vorbereitung (Dauerauftrag: bei grüner CI).
2. Reservierung als neue Fassung von 24830838, danach nur noch `deposition_id`. Companion v5.11.0, „One Object, Three Frames“ 1.7.0 und das
   QAM-Paper 1.4.0 reservieren (eigene Records) und die DOIs in `\companionvdoi`, `\oneobjectvdoi`, `\qampapervdoi` und in der Metadaten-Datei
   eintragen.
3. `\versiondoi` setzen, `layerv5r28` und die SOURCES-Zeile zu v5-r28 auf den Merge-Commit pinnen, „(Entwurf)“ entfernen, PDF bauen (0 Overfull, besonders die Tabellen in 5.11 und D.6), Prüfsumme.
4. Upload, Prüfung des Entwurfs und der Vorschau, Veröffentlichung mit endgültigem Datum, Vorschau erneut prüfen.
