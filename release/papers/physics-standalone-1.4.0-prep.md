# Physik-Artikel „One Object, Three Frames“, nächste Fassung (Arbeitstitel 1.4.0)

**Status (29.11.2026): in Vorbereitung, nicht reserviert, nicht veröffentlicht.** Kein Zenodo-Schritt ist erfolgt, keine DOI.
Ob und wann eine neue Fassung erscheint, entscheidet der Autor. Vorfassung: 1.3.0, Record 24648450, Version-DOI 10.5281/zenodo.24648450
(veröffentlicht 29.11.2026); Concept-DOI des Records 10.5281/zenodo.24539643. Ablauf: `notes/anleitungen/paper-release.md`.

Grundlage: Companion v5.7.0 (10.5281/zenodo.24648448) und die danach nur in der Quelle angelegten Runden v4.10.0-r82 (H281–H295, Nachtrag
r82.16 = H283; Label `sec:v4100-r82-wall-language-position`) und v4.10.0-r83 (H296, H297; Label `sec:v4100-r83-axis-electric-magnetic`).
Das Register v5.7.0 (r80 mit r81.8) und Tabelle `tab:open-predictions` bleiben unverändert; `release-info.tex`, Versionsnummer und DOIs sind
nicht angefasst (Titelseite zeigt weiter 1.3.0, bis `stamp` nach einer Reservierung läuft).

## Was geändert ist (gegenüber 1.3.0)

| Datei | Änderung |
|---|---|
| `sections/03-frames` | Convention F in der Sprache V1 (r83): Port der Frames ist ½(1+ϑ) (Companion: C_T), p₊ = elektrischer Energieanteil; neuer Absatz „The frames as field states“ (R reines E-Feld, M mit \|B\|/\|E\| = β_sym, P Nullfeld, T magnetisch dominiert; R und M ein Zustand für zwei Beobachter; keine Funktion von s legt β_sym fest; Konvention des Autors, C_HC kein Port, ½:½ an allen Frames; J_B tauscht M und T; Preis: zwei Lesarten verlieren Inhalt); Kaskaden-Satz und Zusammenfassungstabelle angepasst |
| `sections/02-carrier` | Bild des Kompensators liegt auf dem Rand bei E = B, unter r83 das Dualitätsbild von R um 45°, nicht R; Frames auf der E/B-Achse |
| `sections/04-particles` | neuer Absatz „The bit as a position of the generations“ (H293, H295, r82.15): SÂ unter zwei Prämissen äquivalent zu Lage (N), selbst gesetzt und an dieselben Daten angepasst; H242-Spannung mit Lesart, nicht gelöst |
| `sections/05-koide` | Absatz „Neither a phase sum nor a spread“ (H289–H292, H294): ℂ⊕ℂ⁷, Sichtbarkeitssatz, φ keine Streuung, bleibt Messzahl |
| `sections/06-beta` | Absatz zu H281–H288 (fünf Umformulierungen von u² = 0, Eingabe ½ = Gewicht des Spin-Lifts in G); „What the reading rests on“ mit zweiter Setzung „Wand zu M trägt die Rapidität von G“ |
| `sections/08-lambda-op5` | ein Satz zu H283 (Ganghöhe keine Skala, r56 steht) |
| `sections/09-open` | OP1 (Feldsprache, H296), OP3 (φ keine Streuung), OP4 (Lage N), C5 (Anteile unter V1 je ½), Guards „bis r83“ |
| `sections/01-introduction`, `10-conclusion` | Stand v5.7.0 plus r82, r83; Sätze zu Lage N, u² = 0, Frames als Feldzustände |
| `sections/A-ledger`, `B-reproduction` | vier Ledger-Zeilen r82/r83; Runden bis r83, Ordner H213–H297, k426–k514 |
| `sections/C-changes` | neuer Unterabschnitt „Next version (in preparation, not yet published)“ (`sec:changes-next`): neu, korrigiert (V1-Sprache, Bild des Kompensators, C5-Anteile: Grund „Konvention des Autors, r83/H297“; Lesart ½ ln 3 geschärft: Modellfortschritt), nichts zurückgezogen |

## Geprüft (29.11.2026, Container, tatsächliche Ausgaben)

- `python tools/paper_release.py build --paper physics-standalone` (ohne `--final`): 55 Seiten (1.3.0-Quelle im selben Container: 52),
  0 overfull, 3 underfull (wie vorher), keine undefinierten Verweise oder doppelten Labels; die Warnung „Float too large … line 57“
  (`tab:ledger`, 84.9 pt) bestand schon vorher unverändert.
- `tools/qs.py guards` auf allen Abschnitten: 0 Kandidaten.

## Offen

- Datierter Vorhersage-Abschnitt der neuen Fassung (Abschnitt 9.3 nennt noch „this version (1.3.0)“): erst mit einem neuen Register bzw. der
  Entscheidung des Autors über eine neue Fassung anpassen.
- Zusammenfassung (`00-abstract`) unverändert; keine Aussage dort ist durch r82/r83 falsch geworden.
