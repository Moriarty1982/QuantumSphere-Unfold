# v5-r119: Strafe als Koch-Flocke (H609)

Runde ohne eigene Rechnung. Festgehalten wird ein Test vom 15.12.2026 aus dem Strang OP1: H609 (k882, Vorab-Notiz Commit a3f7b3f7 vor der Rechnung), Idee des Autors („Strafe als Koch-Flocke ausgedrückt“), Anschluss an H608 (v5-r118). Register v5.9.0 bis v5.14.0 (v5-r113) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich; kein Eintrag konnte fallen, „Kompensator als Strafe auf das Feld“ bleibt gesetzt). Rundentext: Label `sec:v5-r119-koch-flake-penalty`, Teil v5-r119.1, angehängt an `sources/research/parts/v5-research-layers.tex` hinter v5-r118. Der Rundentext wurde im Cloud-Container nicht mit LaTeX gebaut; geprüft wurden nur Klammer- und Umgebungs-Balance und die Eindeutigkeit der Labels.

Ordner (unter `notes/research/`): `koch_flocke_strafe_h609/` (H609, k882, k882b).

| Teil | Test | Inhalt | Urteil |
|---|---|---|---|
| r119.1 | H609 (k882, OP1) | Lässt sich die Strafe als Koch-Flocke ausdrücken? a (nicht blind) Koch-Wörterbuch bei λ = ¼, b1 Verhältnis 3 in allen Richtungen, b2 Jordan-Block beim Koch-Winkel π/3, c Koch- oder Moran-Struktur im Bestand | nur umbenannt (nach Wortlaut der Vorab-Regel; a erfüllt, b1, b2, c nicht erfüllt) |

Kern:
- **Hergeleitet (exakt, zwei Werkzeuge):** bei λ = ¼ Zweigenergien 3/2 und −½, Verhältnis (1 − 2λ)/(1 + 2λ) = 1/3 = Koch-Skalenfaktor, λ = 1/N mit N = 4, ½ ln 3 = ln 2/D_Koch; N = 4 einzige ganze Zahl mit r = 1/(N − 1); Koch-Winkel π/3 als J_B-Rand verlangt λ = 1/(2√3), als C-Rand λ = ½ (H606); Frequenzquadrat 1 ± 4λ sin θ auf den Achsen e₁…e₇ (Verhältnis 3 ⇔ λ sin θ = ⅛); H_S hat ½ vierzehnfach und 3/2 zweifach gegen 16 : 16 der Zweige in Z2; ein System linearer Ähnlichkeiten hat nur {0} als Attraktor.
- **Nicht erfüllt (blind):** b1 (nur die sieben Achsen haben das Verhältnis 3, 20 Zufallsrichtungen nicht; Kontrollen mit λ sin θ = ⅛ gleich); b2 (bei λ = ¼ kein Jordan-Block bei θ = π/3, 2π/3; bei λ = ½ der C-Rand aus H604/H605); c (keine Koch- oder Moran-Struktur mit vier Kopien auf Skala 1/3 im Bestand).
- **Gesetzt:** die Koch-Lesart (Gewicht = 1/N, Zweigverhältnis = Skalenfaktor), „Kompensator als Strafe auf das Feld“ (H600), die Stärke λ in Einheiten von |k|, der Winkel der Stelle, T-Vorzeichen (H77 Lesart B), u² = 0. **Nachträglich, kein Befund:** die vollen Spektren hängen nur von λ sin θ ab. **Rückwärts bestimmt:** nichts.
- **Python:** 10 PASS, 2 FAIL (b1, b2, die erwarteten negativen Befunde); Wolfram W1–W7.
- **Möglicher Folgetest (Entscheidung des Autors):** gibt es im Bestand eine Abbildung, die die Strafe auf die Achsen e₁…e₇ beschränkt (dort gilt die Koch-Bedingung λ sin θ = ⅛ exakt), etwa über die sieben Fano-Richtungen der Kopien?

Werkzeuge: Python als Hauptrechnung (`k882_test_h609.py`), Wolfram Language als Gegenprobe (`k882b_gegenprobe.wl`); Qiskit nicht eingesetzt, kein HDL/MMA-Vergleich (`RUN_TAPE` nicht geändert). Modell: Hypothese, Vorab, Rechnung und Urteil Claude Opus 5.5, Rundentext und Einbau Claude Sonnet (Subagent); Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.14.0 unverändert, Seed-Liste gleich. Keine Veröffentlichung, kein Zenodo-Schritt, Artikel (Preprint, „One Object, Three Frames“, QAM-Paper) für diese Runde nicht nachgezogen. Nächste Runde: v5-r120; nächste freie Nummern voraussichtlich H610, k883 (vor Vergabe gegen main und offene Zweige prüfen).
