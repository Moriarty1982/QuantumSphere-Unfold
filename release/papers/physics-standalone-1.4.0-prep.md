# Physik-Artikel „One Object, Three Frames“, Fassung 1.4.0

**Status (30.11.2026): vorbereitet, nicht reserviert, nicht veröffentlicht.** Kein Zenodo-Schritt ist erfolgt, keine DOI. Ob und wann
die Fassung erscheint, entscheidet der Autor; jeder Zenodo-Schritt nur mit seiner ausdrücklichen Freigabe. Vorfassung: 1.3.0, Record
24648450, Version-DOI 10.5281/zenodo.24648450 (veröffentlicht 29.11.2026); Concept-DOI des Records 10.5281/zenodo.24539643.
Ablauf: `notes/anleitungen/paper-release.md`, Abschnitt „Spätere Fassungen“.

Grundlage: Companion v5.8.0 (in Vorbereitung, Version-DOI noch nicht reserviert; Vorgänger v5.7.0, 10.5281/zenodo.24648448) mit den
Runden v4.10.0-r82 (H281–H295, Nachtrag r82.16 = H283; `sec:v4100-r82-wall-language-position`), r83 (H296, H297;
`sec:v4100-r83-axis-electric-magnetic`), r84 (H298–H300; `sec:v4100-r84-position-orbit`) und r85 (datiertes Register v5.8.0, Stand
30.11.2026; `sec:v4100-r85-register`; Notizen `notes/research/v4_10_0_r85_vorhersage_register_v5_8_0/`). Zusammen vorgesehen:
deutscher Preprint 0.7.0 (Vorgänger 0.6.0, 10.5281/zenodo.24648449) und QAM-Paper 1.1.0 (Vorgänger 1.0.0, 10.5281/zenodo.24655030);
beide DOIs noch nicht reserviert, im Artikel „to be reserved“.

## Was geändert ist (gegenüber 1.3.0)

### Stand r82/r83 (PR #506, 29.11.2026)

| Datei | Änderung |
|---|---|
| `sections/03-frames` | Convention F in der Sprache V1 (r83): Port der Frames ½(1+ϑ), p₊ = elektrischer Energieanteil; Absatz „The frames as field states“ (R reines E-Feld, M mit \|B\|/\|E\| = β_sym, P Nullfeld, T magnetisch dominiert; R und M ein Zustand für zwei Beobachter; keine Funktion von s legt β_sym fest; Konvention des Autors, C_HC kein Port; J_B tauscht M und T); Kaskaden-Satz und Zusammenfassungstabelle |
| `sections/02-carrier` | Bild des Kompensators auf dem Rand bei E = B (Dualitätsbild von R um 45°) |
| `sections/04-particles` | Absatz „The bit as a position of the generations“ (H293, H295, r82.15) |
| `sections/05-koide` | Absatz „Neither a phase sum nor a spread“ (H289–H292, H294) |
| `sections/06-beta` | H281–H288; zweite Setzung „Wand zu M trägt die Rapidität von G“; r83.7 (Einheit σ_z) |
| `sections/08-lambda-op5` | ein Satz zu H283 |
| `sections/09-open` | OP1, OP3, OP4, C5 nach r82/r83 |

### Stand r84/r85 (30.11.2026, diese Vorbereitung)

| Datei | Änderung |
|---|---|
| `sections/04-particles` | neuer Absatz „No reason for the position (r84)“ nach „The bit as a position of the generations“: Orthonormalität numerisch aus der Prüfgleichung (600/600, r84.1, kein Beweis); (N) ⇔ gemeinsame Parität Automorphismus ⇔ keine Kernwörter ungerader Ordnung ⇔ FJ = 0, Abschluss wählt (G) (r84.2); gerade Vorzeichenmuster in jeder Lage frei, (N) unterscheidet nur die gemeinsame Parität (r84.3, im Haupttext nur das korrigierte Ergebnis); Parität keine Symmetrie der Ablesungen (m₁/m₃ = 0,0375, m₂/m₃ = 0,525 gegen 2,876·10⁻⁴, 0,0595; r84.4); x_ν = 2φ widerlegt (r84.5); Θ = ψ∘g, U_k = Θ^k U₀, H247 = Fall g = 1 (r84.6); Massenoperator aus Θ mit Spektrum 1 + √2 cos(d + 2πk/3), Verhältnisse 0,016958, 0,243844 (gemessen 0,016958, 0,243847), ein Vorzeichen gesetzt (r84.7); Kreisstrom erzeugt den Shift nicht, keine Auswahl der Lage (r84.8); Lesart nachträglich; Strang am 30.11.2026 vom Autor angehalten. Zusammenfassung des Abschnitts ergänzt |
| `sections/05-koide` | ein Satz: Brannen-Klammer lesbar als Spektrum eines Operators aus Θ (H300, r84.7); Testliste um H299, H300 |
| `sections/09-open` | OP4 um r84 (kein Grund, Strang angehalten; ein Orbit, Lage = Wahl von g); Guards „bis r85“, Tests „bis r84“, Register r75, r80/r81.8, r85. Datierter Abschnitt jetzt „Predictions of this version (as of 30 November 2026)“ nach r85: Fassung 1.4.0, Companion v5.8.0, Preprint 0.7.0; alle Zeilen und Werte wie r80.3/r81.8; geänderte Beschreibungen (SÂ ⇔ Lage (N) ohne Grund; Orthonormalität numerisch; Achse per Konvention; φ gemessen, vier Ursprünge ausgeschlossen); Tabelle `tab:open-predictions` nur in der θ₁₂-Zeile (Spalte „rests on“) und in der m_W-Zeile (Alternativlesart aus der Zelle in den Text) geändert; neuer Absatz „Recorded, not registered“ (m_W 80,3572 GeV; r82.2-Ablesungen β = 0,548959 → m_W 80,3421 GeV und β = 0,537511; r82.3-Schranke kein Test; \|U_e1\|² = 0,68078 Bemerkung); „Earlier registers“ mit 1.3.0 und 1.2.0 |
| `sections/C-changes` | „Next version (in preparation)“ → „Version 1.4.0 against 1.3.0“ (`sec:changes-140`): (a) neu um r84 und r85, mit Hinweis auf die Korrektur r84.3 (Lesart von H298, nie im Artikel gedruckt); (b)(v) neu „Re-described, model progress“ (r85.4, kein Wert), (vi) „Not changed“; (d) Darstellung. Neuer Unterabschnitt „The prediction register of version 1.3.0“ (`sec:changes-register130`, Tabelle `tab:changes-pred130`, wörtlich aus dem veröffentlichten 1.3.0, geprüft gegen `bd7f54b`); Absatz 1.3.0 unter „Earlier versions“; Verweise im 1.2.0-Register angepasst |
| `sections/00-abstract`, `01-introduction`, `10-conclusion` | Companion v5.8.0 (bis r85), Preprint 0.7.0, Stand 30.11.2026, Register 1.3.0 und 1.2.0 im Anhang; Satz zu r84; Zitat des QAM-Papers |
| `sections/A-ledger` | vier neue Zeilen (r84 dreimal, Register r85); Bildunterschriften „r76–r85“ |
| `sections/B-reproduction` | Quellstand v5.8.0 (DOI zu reservieren), Runden bis r85, H213–H300, k426–k517, Ordner `bilder_zusammen_h300/`, Schichtordner r84, r85 |
| `refs/references.tex` | QSC v5.8.0 (DOI zu reservieren; Vorgänger v5.7.0, v5.6.0); Preprint 0.7.0 (DOI zu reservieren; Vorgänger 0.6.0); neu `QAM-paper` 1.1.0 (DOI zu reservieren; Vorgänger 1.0.0, 10.5281/zenodo.24655030) |
| `sections/03-frames` | Verweis auf `sec:changes-140` statt `sec:changes-next` |
| `release-info.tex` | entfernt (Titelseite zeigt die Entwurfszeile); `stamp` schreibt die Datei nach der Reservierung neu |
| `release/papers/physics-standalone.json` | 1.4.0: `pdf_name`, `source_archive`, `payload_dir` `release/physics-standalone-v1.4.0`, `tag` `physics-paper-v1.4.0`, `metadata` neue Datei, `new_version_of` 24648450; `deposition_id`, `version_doi`, `release_date` leer |
| `release/zenodo/metadata_physics_standalone_1_4_0.json` | neu: erster Absatz wie 1.3.0, „New in 1.4.0“ (1)–(4), „Scope“; `isNewVersionOf` 24648450, `isVersionOf` 24539643, `isSupplementTo`/`references` Companion v5.8.0 (Platzhalter), `references` v5.7.0 (24648448), Concept-DOI, Preprint 0.7.0 (Platzhalter), QAM-Paper 1.1.0 (Platzhalter) und 1.0.0 (24655030); „Version DOI: to be reserved“; `publication_date` 2026-11-30 vorläufig |

Zahlen aus der Companion-Runde r84 (Theoremlets r84.1–r84.8) und r85 (r85.2–r85.4) übernommen; keine neue Zahl. Kein offenes Problem
ist geschlossen, kein Guard verbraucht.

## Platzhalter (vor der Reservierung bzw. nach ihr ersetzen)

- Metadaten: `10.5281/zenodo.RESERVE-COMPANION-V5.8.0` (isSupplementTo, references), `10.5281/zenodo.RESERVE-PREPRINT-DE-0.7.0` und
  `10.5281/zenodo.RESERVE-QAM-PAPER-1.1.0` (references). Zenodo nimmt sie nicht an: vor dem Reservierungsaufruf durch die reservierten DOIs
  ersetzen oder bis dahin entfernen. Namen mit den Metadaten von Preprint 0.7.0 und QAM-Paper 1.1.0 abgleichen.
- Text: `refs/references.tex` (QSC, QS-preprint-de, QAM-paper), `sections/B-reproduction.tex` und `sections/C-changes.tex` („Version DOI to be
  reserved“).
- `publication_date` 2026-11-30 vorläufig; `stamp` setzt das Datum.

## Geprüft (30.11.2026, Cloud-Container, tatsächliche Ausgaben)

- Kein `pdflatex` im Container: **kein Build, keine Seitenzahl gemessen.** Quelländerung unter `sections/` +13,9 kB gegenüber dem Stand
  r82/r83 (55 Seiten), davon etwa 3 kB die wiedergegebene Tabelle von 1.3.0; Schätzung etwa 58 Seiten.
- Skriptprüfung der LaTeX-Quellen: Klammern und Umgebungen paarig, keine doppelten Labels, alle `\ref`/`\eqref` mit Label, alle `\cite` mit
  `\bibitem`, kein ungenutzter Eintrag; ungerade `$`-Zahl nur in der unveränderten `figures/F8-action.tex` (bekannt, baut).
- Guard-Linter (`tools/qs.py guards`) auf allen Abschnitten und `refs/references.tex`: je „0 Kandidat(en)“.
- `python tools/paper_release.py check --paper physics-standalone`: „Result: ok“ (v1.4.0, Payload „not built yet“, „Deposition: not reserved“).

## Nächste Schritte (jeder Zenodo-Schritt nur mit ausdrücklicher Freigabe des Autors)

1. Probe-Build in der CI (Seitenzahl, Overfull/Float-Warnungen, besonders `tab:open-predictions`, `tab:changes-pred130`, `tab:ledger-new`).
2. Platzhalter ersetzen oder entfernen; **Reservieren** (`stage=reserve`, `execute=true`, neue Version von 24648450), dann
   `stamp --deposition-id <id>`; DOIs von Companion v5.8.0, Preprint 0.7.0 und QAM-Paper 1.1.0 in `refs/references.tex`, `B-reproduction`,
   `C-changes` und Metadaten eintragen.
3. `build --final`, Payload committen, `check --final`.
4. **Upload**, Vorschau prüfen; **Veröffentlichen** zusammen mit oder nach Companion v5.8.0.
5. Release-Notiz, Tag `physics-paper-v1.4.0`, Wiki „Versionen und Quellen“, `AGENTS.md`, Übergabe, Register #17.
