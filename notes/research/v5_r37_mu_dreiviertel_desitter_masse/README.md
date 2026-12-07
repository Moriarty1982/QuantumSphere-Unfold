# v5-r37: Schwarzschild–de Sitter-Lesart von γ_L und μ ≈ ¾ (k754, H523, H525)

Runde ohne eigene Rechnung. Festgehalten werden ein Zufallscheck (k754, Erkundung, nicht blind, rein diagnostisch, kein Urteil, Methoden-Notiz vor der Rechnung, #839, eb5a5e13) und zwei Tests mit Vorab-Notiz vor der Rechnung (H523 b7b3334e, #840; H525 390d2b71, #841), alle vom 07.12.2026 zum Strang μ ≈ ¾ aus H519 Teil B (OP1, Z1/S2). H525 betrifft nur den OP5-Vergleichslauf. Register v5.9.0, v5.10.0 und v5.11.0 (v5-r28) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich; Z1 und S2 unberührt). Rundentext: `rounds/v5_r37_round.tex` (Label `sec:v5-r37-mu-three-quarters-desitter-mass`, Teile v5-r37.1 bis v5-r37.3).

Ordner: Unterordner von `notes/research/hilbert_shift_felder_2026_11_24/`: `zufallscheck_mu_h519/` (k754, Methode_k754.md, Python-Skript und Ausgabe, Wolfram-Gegenprobe k754b und Ausgabe), `mu_dreiviertel_h523/` (H523, k755, k755b) und `masse_desitter_augenblick_h525/` (H525, k757, k757b); je Vorab-, Ergebnis-Notiz, Skript mit Ausgabe, Wolfram-Gegenprobe mit Ausgabe.

| Teil | Test (Skript) | Inhalt | Urteil |
|---|---|---|---|
| r37.1 | k754 (`k754_zufall_mu.py`, `k754b_gegenprobe.wl`) | bei μ = ¾ ist T_b/T_c = 1,8649754 gegen γ_L = 1,8646998 (relativ 1,48·10⁻⁴): keine Identität; Zufall: erwartete Treffer G2 0,0013 bis 0,0064, G8 0,015 bis 0,072, Obergrenze über 178 Zahlen von k750 0,11 bis 0,57; als Lesart β = 0,5494668 (m_W +2,65 MeV gegen Register); Berichtigung zu Ergebnis_H519 (1,48·10⁻⁴ statt 1,8·10⁻⁴) | Erkundung, nicht blind, kein Urteil |
| r37.2 | H523 (k755, k755b) | Katalog M1–M4 × Lesarten L_T, L_u, L_A: 0 von 12 Fixpunkten im m_W-Fenster (nächster M1/L_T, 44σ daneben); μ = ¾ in Schwarzschild–de Sitter durch nichts ausgezeichnet (Wurzeln von 2x³ − 6x + 3, keine rationale Größe, kein Extremum); keine Zuordnung Horizonte ↔ Frames; nachträglich: M3 ≡ M2, T_b/T_c = 2 exakt bei μ = 1/√2 | widerlegt |
| r37.3 | H525 (k757, k757b) | Ω_m = 0 am de-Sitter-Augenblick des OP5-Laufs (exakt); keine Größe des Laufs gibt f = 0,28871 (1/3, 1/6, 1/12, 1/2, 0); Zeiten (K3) und Punkte der Kurve Ḣ = 0 (K4) nicht ausgezeichnet, 0 Treffer; nachträglich: E = 4/3 = 3H² am Original | widerlegt |

Kern:
- Der Strang μ ≈ ¾ (H519 Teil B) hat keinen offenen Kandidaten: Gleichheit bei μ = ¾ exakt widerlegt, Zufallscheck entscheidet nicht, der Bestand liefert die Masse weder über Ω_m (H523) noch aus dem Lauf (H525), eine Zuordnung Horizonte ↔ Frames fehlt (H523).
- μ bleibt rückwärts bestimmt; das Paar DL/ABCK bleibt Setzung (S2, Z1).
- Offen vermerkt: Zielwert μ ≈ ¾ war bekannt (nicht blind); der Katalog der Massen in H523 ist nach dem Sehen des Ziels aufgestellt (Fixpunkt-Form als Schutz); die Kopplung κ ist im Bestand nicht festgelegt, der Lauf gibt keine Masse in absoluten Einheiten; geprüft ist nur der feste Katalog bzw. die Drei-Moden-Familie.

Guards unverändert; OP1–OP5, C5, C6/T2 offen (OP5 nicht geschlossen, kein Wert für Λ). Register v5.11.0 unverändert, Seed-Liste gleich. Keine Veröffentlichung, kein Zenodo-Schritt. Nächste Runde: v5-r38.
