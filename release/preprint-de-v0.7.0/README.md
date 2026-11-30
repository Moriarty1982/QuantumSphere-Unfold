# Deutscher Preprint, Fassung 0.7.0: Release-Paket

**Veröffentlicht am 30.11.2026 mit Freigabe des Autors** (Entscheidungskarte 13:13 UTC). Record https://zenodo.org/records/24685192, Version-DOI 10.5281/zenodo.24685192 (Workflow „Zenodo Release“, Upload Lauf 46427626767, Veröffentlichung Lauf 46430752903). Vorschau danach geprüft (`zenodo-fix-preview.yml`, Lauf 46431832631): `Quantum_Sphaera_Preprint_0.7.0.pdf`, nichts zu korrigieren.


**Reserviert am 30.11.2026 (Freigabe des Autors, Entscheidungskarte 14:13 MEZ „Reservieren und veröffentlichen“):** Zenodo-Entwurf 24685192, Version-DOI 10.5281/zenodo.24685192 (Workflow „Zenodo Release“, Lauf 46426554320, neue Fassung von 24648449). Ab jetzt `deposition_id=24685192`. `\versiondoi`, `\companionvdoi` (10.5281/zenodo.24685167), `\oneobjectvdoi` (10.5281/zenodo.24685199) und `\qampapervdoi` (10.5281/zenodo.24685175) gesetzt, Literaturlinks auf den Merge-Commit 2f3e4f5 von PR #526 gepinnt, „(Entwurf)“ entfernt. Payload: `Quantum_Sphaera_Preprint_0.7.0.pdf` (TeX Live im Container, 86 Seiten, 0 overfull, 0 undefinierte Verweise; SHA-256 `913120527f9836c3813e9a832d532947f6e14c76db57afd22afec91fcb27c9b3`) und `SHA256SUMS.txt`. Der Text unten ist der Stand der Vorbereitung.


**Status (30.11.2026): Entwurf; vorbereitet, nicht reserviert, nicht hochgeladen, nicht veröffentlicht.** Es gibt keinen Zenodo-Entwurf und
keine Version-DOI für 0.7.0. Jeder Zenodo-Schritt (Reservierung, Upload, Veröffentlichung) und die Entscheidung, dass diese Fassung erscheint,
brauchen die ausdrückliche Freigabe des Autors (`AGENTS.md`). Concept-DOI 10.5281/zenodo.24405552; Vorgänger 0.6.0 vom 29.11.2026,
[Record 24648449](https://zenodo.org/records/24648449), DOI 10.5281/zenodo.24648449 (75 Seiten). Ältere Fassungen bleiben sichtbar.

- Quelle: `paper/preprint-de/` (Fassung 0.7.0, Entwurf; `\versiondoi`, `\companionvdoi`, `\oneobjectvdoi` und `\qampapervdoi` leer bis zur
  Reservierung, dann erscheint auf Titelseite, Zusammenfassung und Literatur jeweils die DOI statt „Version-DOI wird reserviert“). Prüfbau des
  Entwurfs mit r86 (30.11.2026, pdfLaTeX, drei Läufe): 86 Seiten, 0 Overfull, keine undefinierten Verweise; nach dem endgültigen Bau bestätigen.
- Grundlage: Companion v5.8.0 (Runden v4.10.0-r82 bis r84, H281–H300, Register r85, Stand 30.11.2026, und Runde r86, H301–H310 mit den
  Erkundungen k525–k527 und dem Nachtrag r86.14 ohne geänderte Zeile; Version-DOI noch nicht reserviert;
  Vorgänger v5.7.0, 10.5281/zenodo.24648448). Auf demselben Stand: „One Object, Three Frames“ 1.4.0 (Vorgänger 1.3.0, 10.5281/zenodo.24648450) und
  das QAM-Paper 1.1.0 (Vorgänger 1.0.0, 10.5281/zenodo.24655030), beide noch nicht reserviert.
- Metadaten: `release/zenodo/metadata_preprint_de_0_7_0.json` (isVersionOf 24405552, isNewVersionOf 0.6.0 24648449, isSupplementTo Companion
  v5.8.0, references Companion v5.7.0, „One Object, Three Frames“ 1.4.0, QAM-Paper 1.1.0 und Repository). Die drei noch nicht reservierten DOIs
  stehen dort als Platzhalter `10.5281/zenodo.RESERVE-COMPANION-V5.8.0`, `10.5281/zenodo.RESERVE-OOTF-1.4.0` und
  `10.5281/zenodo.RESERVE-QAM-PAPER-1.1.0`; vor dem Upload ersetzen, sonst lehnt Zenodo die Metadaten ab.
- Payload: `Quantum_Sphaera_Preprint_0.7.0.pdf` (noch zu bauen, nach der Reservierung mit Version-DOI auf der Titelseite) und `SHA256SUMS.txt`.
- Beschreibung, Kurzfassung und Prüfliste: `paper/preprint-de/ZENODO.md`.

## Änderungen gegenüber 0.6.0

Quelle jeder Änderung ist eine Companion-Runde (`sources/research/parts/v4100-post-release-layers.tex`, r82 bis r86); der Artikel gibt sie
verkürzt wieder, der Companion ist maßgeblich. Kein offenes Problem ist geschlossen, kein Guard aufgehoben, keine Vorhersage entschieden. Die
Änderungen stehen mit Begründung im Anhang D.1 des Artikels.

- **Runden r82 und r83** (H281–H297; bereits im Entwurf nach PR #506 eingearbeitet): Gründe für u² = 0 gesucht (fünf Umbenennungen, kein Grund;
  Eingabe ½ = Gewicht des Spin-Lifts in G, H288); komplexe Sprache ℂ ⊕ ℂ⁷, Sichtbarkeitssatz, φ keine Streuung; Vorzeichenbit SÂ ⇔ Lage N der
  Generationen (r82.15); Ganghöhe der gekräuselten Wand keine Skala (H283); Frames auf der Achse b_S nach Konvention des Autors (r83, H297).
- **Runde r84** (H298–H300, je trägt teilweise), neu in 5.10 als Absatz „Kein Grund für die Lage; zwei Bilder, eine Bahn“ und kurz in 5.9:
  Orthonormalität der Generationsrichtungen folgt numerisch (600 von 600 Suchläufen); Lage N ⇔ gemeinsame Parität als Automorphismus ⇔ keine
  Kernanteile ungerader Wörter ⇔ FJ = 0, Abgeschlossenheit wählt G; die Paritäten sind als Symmetrie mit den Auslesen unverträglich (Spiegelspektrum
  0,0375 / 0,525, R = 0,05332, kein Bild des vollen Modells im Fenster); x_ν = 2φ widerlegt; Θ = ψ∘g erzeugt die drei Felder als Bahn, C(d) hat das
  Spektrum der zirkulanten Massenmatrix (0,016958 / 0,243844 gegen gemessen 0,016958 / 0,243847), ein Vorzeichen bleibt gesetzt; umlaufender Strom
  als Erzeuger widerlegt; keine Auswahl der Lage (Rest sin 6φ = 0,2352 in beiden Lagen); Strang am 30.11.2026 vom Autor angehalten. Die in r84.3
  berichtigte Lesart im Urteil von H298 erscheint nicht im Text (nur in D.1 unter „Zurückgezogen“ als Forschungsnotiz genannt).
- **Register r85** (Stand 30.11.2026): Abschnitt 5.11 „Vorhersagen dieser Fassung (Stand 30. November 2026)“, Label `sec:predictions-0-7`. Alle
  Zeilen und Werte unverändert, keine neue Vorhersage; Eingabetabelle mit drei neuen Zeilen (Orthonormalität: Folge, numerisch; Bahn unter Θ:
  gleichwertige Lesart; Achse der Konvention F: Konvention des Autors), Vorzeichenbit ⇔ Lage N ohne Grund, φ mit vier ausgeschlossenen Ursprüngen;
  Alternativlesart m_W = 80,3572 GeV weiter nicht registriert, Ablesungen aus r82.2 (β = 0,548959, m_W = 80,3421 GeV; β = 0,537511) festgehalten,
  nicht registriert; Schranke m_W ≥ 80,3572 GeV kein Test.
- **Runde r86** (H301–H310, Erkundungen k525–k527; nach dem Register auf Wunsch des Autors in v5.8.0 aufgenommen; Label
  `sec:v4100-r86-higgs-map-qubit`): 5.4 „Die Planck-Länge der Frames aus der Zählung (H304)“ (r86.7, trägt, überwiegend nicht blind: Exponent
  γ_L^(±1/2), ℓ_T = 1,18·10⁻³⁵ m als Flächenlücke oder 2,21·10⁻³⁵ m als Entropie-Zelle; der ältere Exponent γ_L^(−3/2) des Companion stand nie im
  Preprint, die Berichtigung ist in D.1 vermerkt) und „Ein Higgs-Bild der Zahl (H301 bis H303)“ (r86.1–r86.3: H301 widerlegt als Quelle der Zahlen,
  m_H = √γ_L · m_Z = 124,52 GeV nicht blind und auf Zufallsniveau; H302 widerlegt, 119,58 GeV an M_Z, Laufen um 10,8 GeV; H303 trägt teilweise,
  Listentreffer γ_L = 1 + √3/2 nicht geführt); 5.5 „β_sym aus den Messwerten zurückgerechnet (k527, Erkundung)“ (r86.6: m_W allein
  0,549429 ± 0,000182, ohne Planck gemeinsam 0,549276 ± 0,000062, Zug zu ½ ln 3 allein aus H102); 5.10 „Die Lage als Richtung von Linien (H309)“
  (r86.12, trägt teilweise); 5.11 Hinweis auf r86.14 (Stand 30.11.2026 und alle Werte unverändert; festgehalten, nicht registriert) sowie „Wie die
  Zeilen voneinander abhängen (k525, k526, H305)“ (r86.4, r86.5, r86.8; H305 widerlegt) und „Das Register gegen die heutigen Daten (H306 bis H308;
  Erkundungen, nicht blind)“ (r86.9–r86.11: χ² = 9,14 bei acht Größen, p = 0,33); D.1 Neu mit fünf Punkten, H309 Teil b und H310 (r86.13) nur dort.
  Zusammenfassung um einen Satz ergänzt; neuer Literatureintrag `layerr86` (Link auf `main`, vor dem Release pinnen).
- **Anhang D:** D.1 „Fassung 0.7.0 gegenüber Fassung 0.6.0“ (Neu / Korrigiert mit Begründung: Lage der Frames und Port-Einheit nach Konvention
  des Autors, Beschreibung der Eingaben nach r85.4 / Zurückgezogen: keine Aussage); D.2 unverändert (0.6.0 gegenüber 0.5.0); D.3 neu: Register der
  Fassung 0.6.0 im Wortlaut des Tags `preprint-de-v0.6.0` (`bd7f54b3`) mit Hinweis auf die DOI 10.5281/zenodo.24648449; D.4 Register der Fassung
  0.5.0; D.5 frühere Fassungen, neu mit 0.6.0.
- Titelseite „Fassung 0.7.0 (Entwurf) · 30. November 2026“; Zusammenfassung nennt r84, das Register r85, den Vorgänger 0.6.0, Companion v5.8.0,
  „One Object, Three Frames“ 1.4.0 und den QAM-Artikel 1.1.0. Abschnitt 1.4 verweist auf den QAM-Artikel. Neue Literatureinträge `layerr84`
  (gepinnt auf 891c072c), `layerr85` (Link auf `main`, vor dem Release pinnen) und `qampaper`; `oneobject` auf 1.4.0; `layersr76r80` und `layerr81`
  tragen die DOI von v5.7.0 jetzt fest; `layerr82` und `layerr83` „erscheint mit Companion v5.8.0“.

## Nächste Schritte mit Freigabe des Autors

1. Merge der Vorbereitung (Dauerauftrag: bei grüner CI).
2. Reservierung als neue Fassung von 24648449, danach nur noch `deposition_id`. Companion v5.8.0, „One Object, Three Frames“ 1.4.0 und das
   QAM-Paper 1.1.0 reservieren (eigene Records) und die DOIs in `\companionvdoi`, `\oneobjectvdoi`, `\qampapervdoi` und in der Metadaten-Datei
   eintragen.
3. `\versiondoi` setzen, `layerr85`, `layerr86` und die SOURCES-Zeilen zu r85 und r86 auf den Merge-Commit pinnen, „(Entwurf)“ entfernen, PDF bauen (0 Overfull,
   besonders die Tabellen in 5.11 und D.3), Prüfsumme.
4. Upload, Prüfung des Entwurfs und der Vorschau, Veröffentlichung mit endgültigem Datum, Vorschau erneut prüfen.
