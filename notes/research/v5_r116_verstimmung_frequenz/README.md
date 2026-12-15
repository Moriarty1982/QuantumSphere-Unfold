# v5-r116: Verstimmung gleich Frequenz (H606)

Runde ohne eigene Rechnung. Festgehalten wird ein Test vom 15.12.2026 aus dem Strang OP1: H606 (k879, Vorab-Notiz Commit 6df90b47 vor der Rechnung), Folgetest aus H605 (v5-r115). Register v5.9.0 bis v5.14.0 (v5-r113) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich; kein Eintrag konnte fallen, „Kompensator als Strafe auf das Feld“ bleibt gesetzt). Rundentext: Label `sec:v5-r116-detuning-equals-frequency`, Teil v5-r116.1, angehängt an `sources/research/parts/v5-research-layers.tex` hinter v5-r115. Der Rundentext wurde im Cloud-Container nicht mit LaTeX gebaut; geprüft wurden nur Klammer- und Umgebungs-Balance und die Eindeutigkeit der Labels.

Ordner (unter `notes/research/`): `verstimmung_frequenz_h606/` (H606, k879, k879b).

| Teil | Test | Inhalt | Urteil |
|---|---|---|---|
| r116.1 | H606 (k879, OP1) | Gibt der Bestand einen Grund für „Verstimmung = Frequenz“ (μ = \|k\|, λ = ½)? a (nicht blind) zwei gleichwertige exakte Fassungen von λ = ½ (T-Zweig auf Energie 0; Rand = Jordan-Punkt bei Frequenz 0), b1 Energie-Schwelle (positive Semidefinitheit), b2 mit \|G\| gewichtete Strafe, c Fundstelle im Bestand | nur umbenannt (nach Wortlaut der Vorab-Regel; a erfüllt, b und c nicht erfüllt) |

Kern:
- **Hergeleitet (exakt, nicht blind):** S0 + 2λ·1 hat die Eigenwerte ±\|k\| + 2λ (je 32), bei λ = ½ liegen 32 Eigenwerte auf 0 („T-Zweig ruht“); auf der Achse e₁ ist der Rand θ* = arcsin(1/(4λ)) ein Jordan-Punkt bei 0 (algebraische Vielfachheit 32, geometrische 16; Wolfram exakt bei λ = ½, θ = π/6); in der Lesart von H599 d heißt λ = ½ nur „Rahmenrate gleich Frequenz“.
- **Nicht erfüllt (blind):** b1 die volle Hesse-Form ist für kein λ ≤ 10 positiv semidefinit (nachträglich: bei θ = 0 kleinster Eigenwert 2λ − √(4λ² + 1) < 0); b2 die mit \|G\| gewichtete Strafe gibt den Rand sin θ* = 1/(2√3), θ*/π = 0,093215, nicht 1/6 (nachträglich); c keine Bestandsstelle legt die Stärke der Strafe in Einheiten der Frequenz fest (H599 d nur gesetzt, H600 c2).
- **Gesetzt:** „Kompensator als Strafe auf das Feld“ (H600), die Stärke λ, der Winkel der Stelle, T-Vorzeichen (H77 Lesart B), u² = 0.
- **Rückwärts bestimmt:** nichts.
- **Python:** 4 PASS, 2 FAIL (b1, b2); Wolfram W1–W4.
- **Möglicher Folgetest (Entscheidung des Autors):** Ist „T-Zweig auf Energie 0“ (Ruhe der T-Mode) die Lichtpunkt-Bedingung P (ν = 0, H594 Bandkante) im Bestand?
- **Benannte Grenzen:** nur zwei Kandidaten mit eigener Rechnung (b1, b2), andere Gewichtungen nicht geprüft; b3 als Kontrolle schwach (nur ∞-Werte); Stabilität mit Schwelle 10⁻⁶ auf max Re.

Werkzeuge: Python als Hauptrechnung (`k879_test_h606.py`), Wolfram Language als Gegenprobe (`k879b_gegenprobe.wl`); Qiskit nicht eingesetzt, kein HDL/MMA-Vergleich (`RUN_TAPE` nicht geändert). Modell: Hypothese, Vorab, Rechnung und Urteil Claude Opus 5.5, Rundentext und Einbau Claude Sonnet (Subagent); Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.14.0 unverändert, Seed-Liste gleich. Keine Veröffentlichung, kein Zenodo-Schritt, Artikel (Preprint, „One Object, Three Frames“, QAM-Paper) für diese Runde nicht nachgezogen. Nächste Runde: v5-r117; nächste freie Nummern voraussichtlich H607, k880 (vor Vergabe gegen main und offene Zweige prüfen).
