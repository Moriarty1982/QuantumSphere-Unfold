# Deutscher Preprint, Fassung 0.8.0: Release-Paket

**Veröffentlicht am 2.12.2026 mit Freigabe des Autors** (Entscheidungskarte 12:38 UTC). Record https://zenodo.org/records/24749856, Version-DOI 10.5281/zenodo.24749856 (Workflow „Zenodo Release“, Upload Lauf 46888942345, Veröffentlichung Lauf 46890742715). Dateien: `Quantum_Sphaera_Preprint_0.8.0.pdf` und `SHA256SUMS.txt`. Vorschau danach geprüft (`zenodo-fix-preview.yml`, Lauf 46894706439): `Quantum_Sphaera_Preprint_0.8.0.pdf`, nichts zu korrigieren.

**Status (2.12.2026): Version-DOI reserviert, 10.5281/zenodo.24749856 (Deposition 24749856), Freigabe des Autors vom 2.12.2026
(„Reservieren und veröffentlichen“).** DOIs gestempelt; endgültiger Bau: 99 Seiten, 0 Overfull, keine undefinierten Verweise.
Upload und Veröffentlichung folgen nach dem Merge. Concept-DOI 10.5281/zenodo.24405552; Vorgänger 0.7.0 vom 30.11.2026,
[Record 24685192](https://zenodo.org/records/24685192), DOI 10.5281/zenodo.24685192 (86 Seiten). Ältere Fassungen bleiben sichtbar.

- Quelle: `paper/preprint-de/` (Fassung 0.8.0, Entwurf; `\versiondoi`, `\companionvdoi`, `\oneobjectvdoi` und `\qampapervdoi` leer bis zur
  Reservierung, dann erscheint auf Titelseite, Zusammenfassung und Literatur jeweils die DOI statt „Version-DOI wird reserviert“). Prüfbau des
  Entwurfs (2.12.2026, pdfLaTeX, drei Läufe): 99 Seiten, 0 Overfull, keine undefinierten Verweise; nach dem endgültigen Bau bestätigen.
- Grundlage: Companion v5.9.0 (Runden v5-r01 bis v5-r04 und Register v5-r05, Stand 2.12.2026; Version-DOI noch nicht reserviert;
  Vorgänger v5.8.0, 10.5281/zenodo.24685167). Auf demselben Stand: „One Object, Three Frames“ 1.5.0 (Vorgänger 1.4.0, 10.5281/zenodo.24685199) und
  das QAM-Paper 1.2.0 (Vorgänger 1.1.0, 10.5281/zenodo.24685175; Concept-DOI 10.5281/zenodo.24655029), beide noch nicht reserviert.
- Metadaten: `release/zenodo/metadata_preprint_de_0_8_0.json` (isVersionOf 24405552, isNewVersionOf 0.7.0 24685192, isSupplementTo Companion
  v5.9.0, references Companion v5.8.0, „One Object, Three Frames“ 1.5.0, QAM-Paper 1.2.0 und Repository). Die drei noch nicht reservierten DOIs
  stehen dort als Platzhalter `10.5281/zenodo.RESERVE-COMPANION-V5.9.0`, `10.5281/zenodo.RESERVE-OOTF-1.5.0` und
  `10.5281/zenodo.RESERVE-QAM-PAPER-1.2.0`; vor dem Upload ersetzen, sonst lehnt Zenodo die Metadaten ab.
- Payload: `Quantum_Sphaera_Preprint_0.8.0.pdf` (noch zu bauen, nach der Reservierung mit Version-DOI auf der Titelseite) und `SHA256SUMS.txt`.
- Beschreibung, Kurzfassung und Prüfliste: `paper/preprint-de/ZENODO.md`.

## Änderungen gegenüber 0.7.0

Quelle jeder Änderung ist eine Companion-Runde (`sources/research/parts/v5-research-layers.tex`, v5-r01 bis v5-r05); der Artikel gibt sie
verkürzt wieder, der Companion ist maßgeblich. Kein offenes Problem ist geschlossen, kein Guard aufgehoben, keine Vorhersage entschieden. Die
Änderungen stehen mit Begründung im Anhang D.1 des Artikels.

- **Runden v5-r01 bis v5-r04** (eingearbeitet im Entwurf nach 0.7.0, PR #588): 5.4 die Zwei in K = 2 aus der Projektoreigenschaft des
  Kompensators (H311–H316), „t = it“ als Tausch, Grenzfälle und Lauf von β_sym (H317–H323, Strang angehalten, Ausweg a); 5.7 Vorzeichen von
  δ_CP relativ zur Zeitrichtung unter drei Setzungen und die zwei Wörterbücher (H324–H327, H341–H343, H345; H125 unverändert); 5.8 Koide-Werte der
  Quarks ohne Mechanismus (H328–H338; Vermutung H333 festgehalten, nicht registriert), keine vierte Generation (H339–H342); 4.5 Gedankenexperiment
  mit zwei Sonden (H344, H346, H348–H354) mit Abbildung `figures/ring-klebungen.pdf`.
- **Register v5-r05** (Stand 2.12.2026): Abschnitt 5.11 „Vorhersagen dieser Fassung (Stand 2. Dezember 2026)“, Label `sec:predictions-0-8`. Alle
  27 Zeilen und Werte unverändert, keine neue Vorhersage, keine Messung nach dem 30.11.2026. Beschreibung von fünf Zeilen geschärft: m_W
  (γ_L als gegenseitiger Lorentz-Faktor von M und M̄; Fehler der Benennung, v5-r01), δ_CP volles Modell (H324, H325, zwei Wörterbücher; H125 ruht
  auf dem Dixon-Wörterbuch), Ω_m (nur heute, H323), m_τ/K = 2/3 (fest unter dem Tausch, H317, H322), Massenordnung H227 (H339, H340), jeweils
  Modellfortschritt. Eingabetabelle: K mit H317/H322, Vorzeichen von sin δ_CP mit H324/H325. Nicht registriert festgehalten: Lesart ½ ln 3
  (m_W = 80,3572 GeV; H312, H322), Nähe β_sym ≈ ½ ln 3 (H316, nachträglich), Vermutung H333 (Frist 31.12.2030).
- **Anhang D:** D.1 „Fassung 0.8.0 gegenüber Fassung 0.7.0“ (aus dem bisherigen Abschnitt „Nächste Fassung“; Neu / Korrigiert: zwei Stellen,
  Modellfortschritt / Zurückgezogen: keine Aussage / Register mit den fünf Beschreibungen und Begründungen); D.2 und D.3 unverändert; D.4 neu:
  Register der Fassung 0.7.0 im Wortlaut des Tags `preprint-de-v0.7.0` (`501ea112`) mit Hinweis auf die DOI 10.5281/zenodo.24685192 (ohne die
  beiden Absätze zu k525/k526/H305 und H306–H308, die in 5.11 stehen bleiben); D.5 und D.6 die Register 0.6.0 und 0.5.0; D.7 frühere Fassungen,
  neu mit 0.7.0.
- Titelseite „Fassung 0.8.0 (Entwurf) · 2. Dezember 2026“; Zusammenfassung nennt v5-r01 bis v5-r04, das Register v5.9.0, den Vorgänger 0.7.0,
  Companion v5.9.0, „One Object, Three Frames“ 1.5.0 und den QAM-Artikel 1.2.0. Literatur: `oneobject` auf 1.5.0, `qampaper` auf 1.2.0;
  `layerr82` bis `layerr86` tragen die DOI von v5.8.0 jetzt fest; `layerv5r01` bis `layerv5r04` „erscheint mit Companion v5.9.0“; neu
  `layerv5r05` (Links auf `main`, vor dem Release pinnen).

## Nächste Schritte mit Freigabe des Autors

1. Merge der Vorbereitung (Dauerauftrag: bei grüner CI).
2. Reservierung als neue Fassung von 24685192, danach nur noch `deposition_id`. Companion v5.9.0, „One Object, Three Frames“ 1.5.0 und das
   QAM-Paper 1.2.0 reservieren (eigene Records) und die DOIs in `\companionvdoi`, `\oneobjectvdoi`, `\qampapervdoi` und in der Metadaten-Datei
   eintragen.
3. `\versiondoi` setzen, `layerv5r01` bis `layerv5r05` und die SOURCES-Zeile zu v5-r01 bis v5-r05 auf den Merge-Commit pinnen, „(Entwurf)“
   entfernen, PDF bauen (0 Overfull, besonders die Tabellen in 5.11 und D.4), Prüfsumme.
4. Upload, Prüfung des Entwurfs und der Vorschau, Veröffentlichung mit endgültigem Datum, Vorschau erneut prüfen.
