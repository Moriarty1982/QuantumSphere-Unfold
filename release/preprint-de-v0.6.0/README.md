# Deutscher Preprint, Fassung 0.6.0: Release-Paket

**Veröffentlicht am 29.11.2026 (Freigabe des Autors, Entscheidungskarte 15:41 UTC):** [Record 24648449](https://zenodo.org/records/24648449), Version-DOI 10.5281/zenodo.24648449, Concept-DOI 10.5281/zenodo.24405552 (Workflow „Zenodo Release“, Lauf 46279834211; 75 Seiten, SHA-256 `41d488089caceb43e4c0a207e24b5dfe5862697fb1b094515e886fcf28e81912`). Vorschau nach dem Veröffentlichen geprüft (`zenodo-fix-preview.yml`, Lauf 46280031035): `Quantum_Sphaera_Preprint_0.6.0.pdf`, nichts zu korrigieren. Zusammen veröffentlicht mit Companion v5.7.0 (10.5281/zenodo.24648448), „One Object, Three Frames“ 1.3.0 (10.5281/zenodo.24648450) und dem QAM-Paper 1.0.0 (10.5281/zenodo.24655030). Tag `preprint-de-v0.6.0` auf `bd7f54b3`. Die Vorbereitungsnotizen unten bleiben unverändert stehen.

**Reserviert am 29.11.2026 (Freigabe des Autors):** Zenodo-Entwurf 24648449, Version-DOI 10.5281/zenodo.24648449 (Workflow „Zenodo Release“, Lauf 46248615157, neue Fassung von 24632440). Ab jetzt `deposition_id=24648449`, nie `new_version_of`. `\versiondoi`, `\companionvdoi` (10.5281/zenodo.24648448) und `\oneobjectvdoi` (10.5281/zenodo.24648450) gesetzt, Literaturlinks auf 9381927 gepinnt, „(Entwurf)“ entfernt. Payload: `Quantum_Sphaera_Preprint_0.6.0.pdf` (TeX Live 2023 im Container, 71 Seiten, 0 overfull, 0 undefinierte Verweise) und `SHA256SUMS.txt`.

**Neu gebaut am 29.11.2026 mit dem Nachtrag r81:** neuer Abschnitt 5.13 „Nachtrag r81: Vorzeichenbit, Involution J, Sektordrift, Rapidität“ (H271–H276), Nachtrag zum Register in 5.12 (Vorzeichenbit jetzt Setzung SÂ; m_W unverändert, ½ ln 3 nur Alternativlesart, nicht registriert), Literatureintrag `layerr81` (Link auf `main`, vor dem Upload pinnen). PDF: 74 Seiten, 0 overfull, 0 undefinierte Verweise; SHA-256 `c2cd0ad644f644298b1a8e7393d6f78374eb048ea2b3871e5f7eaa2a21c105c3` (`SHA256SUMS.txt`). Die Offene-Punkte-Tabelle ist jetzt 5.14.

**Neu gebaut am 29.11.2026 mit r81 bis H280:** Abschnitt 5.13 jetzt mit H271–H280 (H277 Wand ohne Rückweg widerlegt, H278 G erzwingt sie nicht, H279 HC-Schleife widerlegt, H280 gekräuselte Wand); Links auf die Schichtdatei und die Ergebnisordner auf Commit `123fa6a9f17ffcf358b7e49ed33fb5070ebe256c` gepinnt. PDF: 74 Seiten, 0 overfull, 0 undefinierte Verweise; SHA-256 `696f8b93f2466342fb1be32ca036f727aa232b7e4fe50d4c5ef95272b2f4e5d4` (`SHA256SUMS.txt`).

**Umgebaut am 29.11.2026 (Regel des Autors: Haupttext zeigt den aktuellen Stand):** Befunde in die passenden Abschnitte eingearbeitet, Korrekturen (H208 → H246, Vorzeichenbit → SÂ) und das Register von 0.5.0 in den neuen Anhang D „Änderungen je Version“. PDF: 75 Seiten, 0 overfull, 0 undefinierte Verweise; SHA-256 `41d488089caceb43e4c0a207e24b5dfe5862697fb1b094515e886fcf28e81912`.

**Status (29.11.2026): Entwurf; vorbereitet, nicht reserviert, nicht hochgeladen, nicht veröffentlicht.** Es gibt keinen Zenodo-Entwurf und keine
Version-DOI für 0.6.0. Jeder Zenodo-Schritt (Reservierung, Upload, Veröffentlichung) und die Entscheidung, dass diese Fassung erscheint, brauchen die
ausdrückliche Freigabe des Autors (`AGENTS.md`). Concept-DOI 10.5281/zenodo.24405552; Vorgänger 0.5.0 vom 28.11.2026,
[Record 24632440](https://zenodo.org/records/24632440), DOI 10.5281/zenodo.24632440 (66 Seiten). Ältere Fassungen bleiben sichtbar.

- Quelle: `paper/preprint-de/` (Fassung 0.6.0, Entwurf; `\versiondoi`, `\companionvdoi` und `\oneobjectvdoi` leer bis zur Reservierung, dann
  erscheint auf Titelseite, Zusammenfassung und Literatur jeweils die DOI statt „Version-DOI wird reserviert“). Seitenzahl nach dem ersten Build
  eintragen (in der Vorbereitung stand kein pdfLaTeX zur Verfügung).
- Grundlage: Companion v5.7.0 (Schichten v4.10.0-r76 bis r80; Version-DOI noch nicht reserviert; Vorgänger v5.6.0, 10.5281/zenodo.24632437).
  Das englische Physik-Paper ist ab v5.7.0 allein „One Object, Three Frames“ (eigener Record, Fassung 1.3.0, Version-DOI noch nicht reserviert;
  Vorgänger 1.2.0, 10.5281/zenodo.24632621). Die Physik-Ausgabe des Companion-Pakets wird ab v5.7.0 nicht mehr gebaut; der Preprint zitiert sie
  nur noch als Teil von v5.3.0.
- Metadaten: `release/zenodo/metadata_preprint_de_0_6_0.json` (isVersionOf 24405552, isNewVersionOf 0.5.0 24632440, isSupplementTo Companion
  v5.7.0, references „One Object, Three Frames“ 1.3.0 und Repository). Die beiden noch nicht reservierten DOIs stehen dort als Platzhalter
  `10.5281/zenodo.RESERVE-COMPANION-V5.7.0` und `10.5281/zenodo.RESERVE-OOTF-1.3.0`; vor dem Upload ersetzen, sonst lehnt Zenodo die Metadaten ab.
- Payload: `Quantum_Sphaera_Preprint_0.6.0.pdf` (noch zu bauen, nach der Reservierung mit Version-DOI auf der Titelseite) und `SHA256SUMS.txt`.
- Beschreibung, Kurzfassung und Prüfliste: `paper/preprint-de/ZENODO.md`.

## Änderungen gegenüber 0.5.0

Quelle jeder Änderung ist eine Companion-Schicht (`sources/research/parts/v4100-post-release-layers.tex`, r76 bis r80); der Artikel gibt sie
verkürzt wieder. Kein offenes Problem ist geschlossen, kein Guard aufgehoben, keine Vorhersage entschieden.

- **Korrektur zu H208 (H246, Runde r77):** Die in 0.5.0 (Abschnitt 5.10) genannte Weggabel „sin²θ₁₂ ≳ 0,315 mit |sin δ_CP| ≈ 1 oder
  ≈ 0,304 mit |sin δ_CP| ≈ 0,65“ und der Boden 0,3155 gelten nur für Einzelrichtungen und Paare; mit mehr als zwei Richtungen ist der zentrale
  Wert bei nahezu maximaler CP erreichbar. Die Korrelation ist keine Strukturvorhersage mehr (Begründung: Fehler, zu enger Suchraum in H208;
  kein Nachjustieren nach einer Messung). Es bleibt die Minimalvorhersage mit K₂ allein, sin²θ₁₂ = 0,3195. Überall als Korrektur benannt.
- **Neuer Abschnitt 5.11** „Die θ₁₂-Störung: eine Korrektur, Lage und Stärke, ein offenes Bit“: Zweigvorzeichen als Folge von √m ≥ 0 und N̂ reell
  (H245, Runde r76; N̂ reell bleibt Setzung H173; φ > 0 folgt); Korrektur zu H208 (H246); Lage −30° − x/2 aus Zuordnung Z01 und dem Wörterbuch
  Kopie↔Kante (H254, H263–H265), Stärke κ = 2√(2/3)·x aus dem gesetzten Kopien-Anteil 2/3 (H261, trägt), damit θ₁₃ wieder Vorhersage; Vorzeichenbit
  offen (H266–H269; H268 und H269 widerlegt); Erkundung H270 zu OP2 (Runde r79; Kompression des Dirac-Hamiltonians der Kopien auf die 14 Richtungen,
  selbstadjungiert, Versatz ½ statt β_sym; trägt teilweise, OP2 offen).
- **Neuer Abschnitt 5.12** „Vorhersagen dieser Fassung (Stand 29. November 2026)“ nach dem Register der Runde r80, mit den geänderten Zeilen und
  ihrer Begründung. Der Abschnitt der Fassung 0.5.0 bleibt als 5.10 unverändert sichtbar („Vorhersagen der Fassung 0.5.0“) mit einem Hinweis auf
  die korrigierten Zeilen.
- Abschnitt 5.9: Nachtrag zum Zweigvorzeichen (H245). Abschnitt 5.5 verweist auf 5.12; die OP-Tabelle (jetzt 5.13) nennt 5.11 bei OP2, OP3 und OP4.
- Titelseite „Fassung 0.6.0 (Entwurf) · 29. November 2026“; Zusammenfassung nennt die neuen Abschnitte, den Vorgänger 0.5.0, Companion v5.7.0 und
  „One Object, Three Frames“ 1.3.0. Neue Literatureinträge `layersr76r80`, `branchsign`, `theta12strand`, `op2dirac` (Links auf `main`, vor dem
  Release auf den Merge-Commit pinnen); `oneobject` auf 1.3.0.

## Nächste Schritte mit Freigabe des Autors

1. Merge der Vorbereitung (Dauerauftrag: bei grüner CI).
2. Reservierung (neue Fassung von 24632440), dann nur noch `deposition_id`. Companion v5.7.0 und „One Object, Three Frames“ 1.3.0 reservieren
   (eigene Records) und die DOIs in `\companionvdoi`, `\oneobjectvdoi` und in der Metadaten-Datei eintragen.
3. `\versiondoi` setzen, Literaturlinks auf den Merge-Commit pinnen, PDF bauen (0 Overfull, besonders die Tabellen in 5.12), Prüfsumme.
4. Upload, Prüfung des Entwurfs und der Vorschau, Veröffentlichung mit endgültigem Datum, Vorschau erneut prüfen.
