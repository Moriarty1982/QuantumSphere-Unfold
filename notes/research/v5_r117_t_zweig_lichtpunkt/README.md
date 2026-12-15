# v5-r117: T-Zweig ruht = Lichtpunkt P (H607)

Runde ohne eigene Rechnung. Festgehalten wird ein Test vom 15.12.2026 aus dem Strang OP1: H607 (k880, Vorab-Notiz Commit 6f81e2d1 vor der Rechnung), Folgetest aus H606 (v5-r116). Register v5.9.0 bis v5.14.0 (v5-r113) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich; kein Eintrag konnte fallen, „Kompensator als Strafe auf das Feld“ bleibt gesetzt). Rundentext: Label `sec:v5-r117-t-branch-light-point`, Teil v5-r117.1, angehängt an `sources/research/parts/v5-research-layers.tex` hinter v5-r116. Der Rundentext wurde im Cloud-Container nicht mit LaTeX gebaut; geprüft wurden nur Klammer- und Umgebungs-Balance und die Eindeutigkeit der Labels.

Ordner (unter `notes/research/`): `t_zweig_lichtpunkt_h607/` (H607, k880, k880b).

| Teil | Test | Inhalt | Urteil |
|---|---|---|---|
| r117.1 | H607 (k880, OP1) | Ist „T-Zweig ruht“ der Lichtpunkt P, mit beiden Werten für β (β_sym, ½ ln 3, β_S)? a (nicht blind) Wörterbuch t = μ/\|k\| macht den ruhenden T-Zweig zu P, b1 Ränder an M und T als Bestandswinkel, b2 Jordan-Block bei Bestandswinkel θ ≠ 0, b3 Dualität t ↦ 1/t, b4 Trennung der β-Werte, c Fundstelle im Bestand | trägt teilweise nach Wortlaut der Vorab-Regel (über b2), in der Sache nur umbenannt (a erfüllt; b1, b3, b4, c nicht erfüllt) |

Kern:
- **Hergeleitet (exakt, nicht blind):** T-Zweig-Energie \|k\|(t − 1), null genau bei t = 1 (P); E₊/\|E₋\| = (1 + t)/(1 − t) = e^(2 artanh t); t = ½ (λ = ¼) ist der Punkt der Vollstabilität nach H605 (sin θ* = 1) mit Rapidität artanh ½ = ½ ln 3; die Ränder an M und T sind arcsin(1/(2β)) bzw. arcsin(β/2).
- **Nicht erfüllt (blind):** b1 (β_sym 65,5156°/15,9443°, ½ ln 3 65,5384°/15,9413°, β_S 65,5129°/15,9447°, kein Bestandswinkel); b3 (θ*(1/t) = 90° − θ*(t) nur bei t = √(2 ∓ √3)); b4 (relativer Abstand der β-Werte 1,8·10⁻⁴ nicht verstärkt); c (keine Bestandsstelle liest Verstimmung oder Frequenz als \|B\|/\|E\|).
- **b2 nur nach Wortlaut:** Jordan-Blöcke bei θ ≠ 0 nur auf der Achse k ∥ e₈ (H603), bei θ = 0 der Deckel für jedes λ (H600). Mangel der Vorab-Notiz: θ = 0 und die Achse e₈ nicht ausgenommen, daher für jedes λ erfüllbar. Im ersten Lauf falsche Jordan-Treffer durch gerundetes Clusterzentrum, im Skript behoben.
- **Gesetzt:** „Kompensator als Strafe auf das Feld“ (H600), die Stärke λ, das Wörterbuch t = μ/\|k\| ↔ \|B\|/\|E\|, der Winkel der Stelle, T-Vorzeichen (H77 Lesart B), u² = 0; β_sym Zählpostulat, ½ ln 3 Alternativlesart (als β gelesen braucht es die Setzung „Tiefe = Geschwindigkeit“, H276).
- **Nachträglich:** 0,5176 ist der Wert aus H559 (kein Befund). **Rückwärts bestimmt:** nichts.
- **Python:** 5 PASS, 4 FAIL; Wolfram W1–W5 gleich.
- **Möglicher Folgetest (Entscheidung des Autors):** Gibt der Bestand einen Grund für den Vollstabilitätspunkt λ = ¼ (t = ½, Rapidität ½ ln 3), etwa das Gewicht ½ von G (H288) als t = ½ statt als λ = ½?

Werkzeuge: Python als Hauptrechnung (`k880_test_h607.py`), Wolfram Language als Gegenprobe (`k880b_gegenprobe.wl`); Qiskit nicht eingesetzt, kein HDL/MMA-Vergleich (`RUN_TAPE` nicht geändert). Modell: Hypothese, Vorab, Rechnung und Urteil Claude Opus 5.5, Rundentext und Einbau Claude Sonnet (Subagent); Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.14.0 unverändert, Seed-Liste gleich. Keine Veröffentlichung, kein Zenodo-Schritt, Artikel (Preprint, „One Object, Three Frames“, QAM-Paper) für diese Runde nicht nachgezogen. Nächste Runde: v5-r118; nächste freie Nummern voraussichtlich H608, k881 (vor Vergabe gegen main und offene Zweige prüfen).
