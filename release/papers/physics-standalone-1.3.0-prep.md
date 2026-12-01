# Physik-Artikel „One Object, Three Frames“, Fassung 1.3.0

**Veröffentlicht am 29.11.2026 (Freigabe des Autors, Entscheidungskarte 15:41 UTC):** [Record 24648450](https://zenodo.org/records/24648450), Version-DOI 10.5281/zenodo.24648450, Concept-DOI des Records 10.5281/zenodo.24539643 (Workflow „Paper release (standalone papers)“, stage publish, Lauf 46279836830; 52 Seiten, Payload `release/physics-standalone-v1.3.0/`, umgebaut nach der Regel „Haupttext zeigt den aktuellen Stand“ mit Anhang C „Changes by version“). Vorschau nach dem Veröffentlichen geprüft: `Quantum_Sphaera_One_Object_Three_Frames_v1.3.0.pdf`. Zusammen veröffentlicht mit Companion v5.7.0 (10.5281/zenodo.24648448), Preprint 0.6.0 (10.5281/zenodo.24648449) und QAM-Paper 1.0.0 (10.5281/zenodo.24655030). Tag `physics-paper-v1.3.0` auf `bd7f54b3`. Die Vorbereitungsnotizen unten bleiben stehen.

**Reserviert am 29.11.2026 (Freigabe des Autors):** Zenodo-Entwurf 24648450, Version-DOI 10.5281/zenodo.24648450 (Workflow „Zenodo Release“, Lauf 46248616992, neue Version von 24632621). Gestempelt mit `tools/paper_release.py stamp`; Payload mit `build --final` (48 Seiten, 0 overfull) unter `release/physics-standalone-v1.3.0/`. Ab jetzt nur `deposition_id=24648450`. DOIs gegenseitig verlinkt: Companion v5.7.0 (10.5281/zenodo.24648448) `isSupplementedBy` diesen Artikel und den Preprint 0.6.0 (10.5281/zenodo.24648449); dieser Artikel `isSupplementTo` den Companion und `references` den Preprint.


**Status (29.11.2026): Entwurf, nicht reserviert, nicht veröffentlicht.** Kein Zenodo-Schritt ist erfolgt. Vorfassung: 1.2.0, Record 24632621,
Version-DOI 10.5281/zenodo.24632621 (veröffentlicht 28.11.2026); Concept-DOI des Records 10.5281/zenodo.24539643.
Ablauf: `notes/anleitungen/paper-release.md`, Abschnitt „Spätere Fassungen“.

Grundlage: Companion v5.7.0 (in Vorbereitung, Version-DOI noch nicht reserviert; Schichten v4.10.0-r76 bis r80, davon r77/r78 θ₁₂-Strang
H246–H269 mit der Korrektur zu H208, r79 OP2-Erkundung H270, r80 datiertes Vorhersage-Register v5.7.0); Vorgänger v5.6.0
(10.5281/zenodo.24632437). Der deutsche Preprint 0.6.0 (Version-DOI noch nicht reserviert; Vorgänger 0.5.0, 10.5281/zenodo.24632440) beruht
auf derselben Companion-Version und wird im Artikel und in den Metadaten genannt (Dauerauftrag vom 28.11.2026, gegenseitige Verlinkung).
Ab v5.7.0 wird die Physik-Ausgabe des Companion-Pakets nicht mehr gebaut; der Artikel nennt sie nicht als Teil von v5.7.0.

## Nachtrag r81 (29.11.2026, nach der Reservierung, vor der Veröffentlichung)

Grundlage jetzt Companion v5.7.0 mit den Runden v4.10.0-r76 bis **r81** (r81: H271–H280 und Register-Nachtrag r81.8, Label
`sec:v4100-r81-addendum`; maßgeblich ist die Runde). Keine DOI geändert, kein Zenodo-Schritt.

| Datei | Änderung |
|---|---|
| `sections/04-particles` | Absatz „The sign bit“: H272 (Spektrum blind, kein Spiegel, Kopienprodukt = Kernphase, Â = Wörterbuchvorzeichen), Bit als **Setzung SÂ** (Â = +1; Entscheidung des Autors 29.11.2026), gesetzt und nachträglich, Spannung zu H242 offen, messbare Form \|U_e1\|² = 0,68078 (0,64902), kein neuer Test; Zusammenfassung angepasst |
| `sections/05-koide` | neuer Absatz „Drifting sectors (H273)“: Minima π/12, π/6, Mittel π/8; gemeinsamer Versatz Setzung; heute höchstens Re-Sektor driftbar; keine Vorhersage |
| `sections/06-beta` | neuer Unterabschnitt `sec:beta-rapidity` (H271 Fehlerkorridor, ½ ln 3 im 1σ-Fenster, nicht blind; H275 Wand = Schub, Rapidität additiv; H276 Feldregel tanh/tan, u² = 0 Verhältnis = Tiefe; gesetzt: u² = 0 an der Wand zu M und Spiegel-Lesart ½); Status-Absatz ergänzt |
| `sections/09-open` | OP1 (Verweis Rapiditätslesart), OP2 (H274: J = −G² − 5/4 einzige Involution aus G, ±k₈ unphysikalisch, Versatz ½), OP4 (Bit als SÂ); Register = r80 mit r81.8; Tabellenzeile θ₁₂ „sign bit set (SÂ)“; m_W-Zeile unverändert (80,3615 GeV, Zählpostulat) mit Alternativlesart 80,3572 GeV „recorded, not registered“; „Changes“ Punkt (iv); Guards/Tests „bis r81“ |
| `00-abstract`, `01-introduction`, `10-conclusion` | Vorzeichenbit „als benannte Setzung, aus den Daten abgelesen“ statt „offen“; Runden r76–r81; Rapiditätslesart in einem Satz |
| `A-ledger`, `B-reproduction`, `refs/references` | Ledger-Zeile Vorzeichenbit (H272 etabliert, Bit gesetzt) und zwei neue Zeilen r81; Runden bis r81, H213–H276, k426–k493 |

Probe-Build (Container, `build --paper physics-standalone` ohne `--final`): 50 Seiten (vorher 48; inhaltlich etwa +1,45 Seiten, letzte Seite
13 Zeilen), 0 overfull, 3 underfull (wie vorher), 0 undefinierte Verweise; die Warnung „Float too large … line 57“ (`tab:ledger`) bestand schon
vorher. Guard-Linter (`tools/qs.py guards`) auf allen Abschnitten: 0 Kandidaten. `check`: „Result: ok“.
**Payload unter `release/physics-standalone-v1.3.0/` ist noch der Stand vor r81:** `build --final` verlangt committete Quellen
(`git status` sauber in `paper/physics-standalone/`) und nimmt das Quellarchiv aus dem letzten Commit. Nach dem Commit:
`python tools/paper_release.py build --paper physics-standalone --final`, dann `check --paper physics-standalone --final`, Payload committen.

## Was neu ist (1.2.0 → 1.3.0)

| Datei | Änderung |
|---|---|
| `sections/09-open` | **gekürzt:** Testtabelle (1.2.0 Tab. 6, 10 Einzeltests) entfällt; die offenen Einzeltests stehen in einem Absatz mit Runde, Werte in der datierten Tabelle, Kriterien und Fristen in den Registern r75/r80. OP-Absätze gestrafft. OP2 um H270 (r79) ergänzt (ohne Riemann-Erwähnung), OP4 um die H208-Korrektur und den θ₁₂-Strang. Neuer Unterabschnitt „Predictions of this version (as of 29 November 2026)“ nach Register r80; Absatz „Changes against version 1.2.0“ (1.2.0 bleibt mit DOI 10.5281/zenodo.24632621 sichtbar; Weggabel zurückgezogen als Fehler, Modellwerte neu als Modellfortschritt, Zweigvorzeichen als Folge); Guards „bis r80“ |
| `sections/04-particles` | neuer Unterabschnitt „The solar angle on the circle of copies“ (`sec:B-theta12`): Spinor auf dem Kopienkreis (H237, H247), Korrektur zu H208 (H246), Lage −30° − φ/2 (Z01, Wörterbuch, H258, H263–H265), Stärke aus Kopien-Anteil 2/3 gesetzt (H261), Vollmodell V1, Vorzeichenbit offen (H256, H266–H269); Beweise zu Kommutante und Albert-Algebra verkürzt, Route A und Dixon-Kopien gestrafft |
| `sections/05-koide` | Zweigvorzeichen als Folge von √m ≥ 0 und N̂ reell (H245, r76; N̂ reell bleibt Setzung H173), φ > 0 folgt; Testtabelle (1.2.0 Tab. 3) durch Absatz ersetzt; H115–H117 und H228–H235 zusammengefasst; zwei kurze Beweise in Klammern |
| `sections/06-beta` | gekürzt: Abhängigkeitstabelle als Absatz, H98-Grenzen als Absatz, Versuche und No-go-Ergebnisse in einem Unterabschnitt ohne Beweise (Verweis r10, r17, r24, r29, r30, r31, r52, r53), H123 ohne Proposition, Postulat-Beweis entfällt, Zwei-Lesarten-Teil gestrafft |
| `sections/07-action` | gekürzt: Entscheidungen und Eigenschaften als Fließtext, Prüfbeschreibung, Vorzeichenkorrektur, zweite Lesart und Urknall-Liste gestrafft, Tabelle der drei Lesarten als Satz |
| `sections/08-lambda-op5` | gekürzt: Proposition „compact ordinary response“ und No-go-Proposition als Text (Theoremlet-Nummern genannt), Mediator-Linie gestrafft, Beweise in 8.5/8.6 entfallen; Abbildung F9 nicht mehr eingebunden (Satz mit Verweis auf 1.0.0–1.2.0 und Companion; Datei bleibt in `figures/`) |
| `sections/03-frames` | Orientierungs-Unterabschnitt auf Verweis gekürzt, Beweisskizze und Kaskaden-Absatz gestrafft |
| `sections/00-abstract`, `01-introduction`, `10-conclusion` | Stand v5.7.0, Zweigvorzeichen als Folge, θ₁₂-Strang und Korrektur, Datum 29.11.2026, Preprint 0.6.0 genannt |
| `sections/A-ledger` | Verweise auf entfallene Tabellen entfernt; Zweigzeile korrigiert; neue Tabelle `tab:ledger-new` mit acht Zeilen r76–r80 |
| `sections/B-reproduction` | Quellstand v5.7.0, Runden bis r80, Ordner H213–H270 (k426–k487); Skripttabelle zu Abschnitt 7 entfällt (Verweis auf Runden und 1.2.0) |
| `refs/references.tex` | QSC auf v5.7.0 (Version-DOI nach Reservierung; Concept 10.5281/zenodo.19210728; Vorgänger v5.6.0 10.5281/zenodo.24632437); Preprint 0.6.0 (Version-DOI nach Reservierung; Vorgänger 0.5.0 10.5281/zenodo.24632440) |
| `release-info.tex` | entfernt (Titelseite zeigt die Entwurfszeile); `stamp` schreibt die Datei nach der Reservierung neu |
| `release/papers/physics-standalone.json` | 1.3.0: `pdf_name`, `source_archive`, `payload_dir` `release/physics-standalone-v1.3.0`, `tag` `physics-paper-v1.3.0`, `metadata` neue Datei, `new_version_of` 24632621; `deposition_id`, `version_doi`, `release_date` leer |
| `release/zenodo/metadata_physics_standalone_1_3_0.json` | neu: „New in 1.3.0“, „Scope“; `isNewVersionOf` 24632621, `isVersionOf` 24539643, `isSupplementTo`/`references` Companion v5.7.0 (Platzhalter), `references` v5.6.0, Concept-DOI, Preprint 0.6.0 (Platzhalter); „Version DOI: to be reserved“ |

Vorhersagewerte aus `notes/research/v4_10_0_r80_vorhersage_register/register_v5_7_0.md` übernommen und gegen `k478_out.txt` (H261 V1:
sin²θ₁₃ 0.02180, sin²θ₁₂ 0.30405, sin²θ₂₃ 0.49449, δ_CP +101.51°) geprüft. Kein offenes Problem ist geschlossen, kein Guard verbraucht.

## Platzhalter (vor der Reservierung bzw. nach ihr ersetzen)

- Metadaten: `10.5281/zenodo.RESERVE-COMPANION-V5.7.0` (isSupplementTo, references) und `10.5281/zenodo.RESERVE-PREPRINT-DE-0.6.0` (references);
  gleiche Namen wie in `metadata_preprint_de_0_6_0.json`. Zenodo nimmt sie nicht an: vor dem Reservierungsaufruf durch die reservierten DOIs
  ersetzen oder die beiden Einträge bis dahin entfernen.
- Text: `refs/references.tex` (QSC, QS-preprint-de) und `sections/B-reproduction.tex` („Version DOI to be entered after the reservation“).
- `publication_date` 2026-11-29 vorläufig; `stamp` setzt das Datum.

## Geprüft (29.11.2026, Cloud-Container, tatsächliche Ausgaben)

- Kein `pdflatex` im Container: **kein Build, keine Seitenzahl gemessen.** Schätzung aus dem 1.2.0-PDF (Seiten je Abschnitt) und der
  Änderung der Quelllänge (−22,5 kB über `sections/`, Tabellen 6, 3 und Skripttabelle entfallen, F9 entfällt, neue Tabelle `tab:ledger-new`):
  etwa 46 bis 47 Seiten gegenüber 54.
- Skriptprüfung der LaTeX-Quellen: Klammern und Umgebungen paarig (bis auf die unveränderte, schon in 1.2.0 so gebaute `figures/F8-action.tex`),
  keine doppelten Labels, alle `\ref`/`\eqref` mit Label, alle `\cite` mit `\bibitem`, kein ungenutzter Eintrag.
- Guard-Linter auf allen Abschnitten, `refs/references.tex` und den Metadaten: je „0 Treffer“. Kein „Riemann“ außer „Riemann–Silberstein vector“.
- `python tools/paper_release.py check --paper physics-standalone`: „Result: ok“ (v1.3.0, Payload „not built yet“, „Deposition: not reserved“).

## Nächste Schritte (jeder Zenodo-Schritt nur mit ausdrücklicher Freigabe des Autors)

1. Probe-Build in der CI (Seitenzahl, Log auf Overfull/Float-Warnungen, besonders `tab:open-predictions` und `tab:ledger`).
2. Platzhalter in den Metadaten ersetzen oder entfernen; **Reservieren** (`stage=reserve`, `execute=true`, neue Version von 24632621), dann
   `stamp --deposition-id <id>`; Companion- und Preprint-DOI in `refs/references.tex` und `B-reproduction` eintragen.
3. `build --final`, Payload committen, `check --final`.
4. **Upload**, Vorschau prüfen; **Veröffentlichen** zusammen mit oder nach Companion v5.7.0.
5. Release-Notiz, Tag `physics-paper-v1.3.0`, Wiki „Versionen und Quellen“, `AGENTS.md`, Übergabe, Register #17.
