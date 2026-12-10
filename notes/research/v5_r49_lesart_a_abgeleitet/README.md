# v5-r49: Lesart A abgeleitet (Punkt 103, k785)

Runde mit einer Rechnung (k785, exakt in sympy, mpmath für die 30-Stellen-Anzeige; **nicht blind** —
Vorab-Kriterien Q1–Q6 im Skriptkopf, vor der Auswertung fixiert) und drei Gegenproben auf dritter
Code-Basis (k771b/k773b/k774b, reines Python + `math`, handgeschriebener analytischer Eigen-Solver).
Ergebnis in einem Satz: die Lesart A („Querschnitt ohne Klebung, Muster ohne Blattwechsel") ist aus
dem Bestand **abgeleitet** — das Gitter r ∈ ½ℤ folgt exakt aus Meridian-Klasse 1, der Deck-Identität
−j = k·j·k und der Blattblindheit des Wandmusters; B und C sind strukturell (fensterfrei)
ausgeschlossen, und die Wandeinheit (i-b) ist von „getragen unter Lesart A" zu **„getragen"**
aufgewertet. Anschluss an k784 (Punkt 102): dort war die Lesart A der letzte harte Kern der
Wandkette. Punkt 103 der OP1-Erkundung („OP1: Verhältnis-Herkunft und Stelle aufbauen"), am
09.12.2026. Register v5.9.0, v5.10.0, v5.11.0 und v5.12.0 (v5-r43) unverändert (eingefroren).
Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich). Rundentext: Label
`sec:v5-r49-lesart-a-abgeleitet`, Teile v5-r49.1 und v5-r49.2.

Ordner: `notes/research/op1_topologie_pruefung_2026_12_09/` (k785 mit `run/`-Ausgabe; die
Gegenproben k771b/k773b/k774b liegen in `notes/research/op_stelle_aufbau_2026_12_09/`;
Wolfram-Nachhol-Liste: `notes/research/op_stelle_aufbau_2026_12_09/NACHHOL_WOLFRAM.md`).

| Teil | Punkt | Inhalt | Urteil |
|---|---|---|---|
| r49.1 | 103 (k785) | **Lesart A abgeleitet:** Q1 — der Querschnittsloop ist Meridian des Verdickungs-Torus um den Ringkern (Scheibe schneidet den Kern genau einmal), Klasse 1, Blattwechsel je Loop (k781-Kriterium). Q2 — die Monodromie bildet die Spiegelrichtung exakt auf ihr Deck-Bild ab: d(±π)·j·d(±π)⁻¹ = −j = k·j·k (k777 P6 Replikation), chiralitätsunabhängig (+π und −π geben dasselbe). Q3 — Θ = K·2πr + π ≡ π (mod 2π) ⟺ K·2πr ≡ 0 (mod 2π) ⟺ **r ∈ ½ℤ, exakt das A-Gitter, gefolgt statt angenommen**; die reine Crimp-Bilanz ohne Monodromie-Term gibt dasselbe Gitter (A schließt unter beiden Buchhaltungen identisch — die Blattblindheit des Musters selbst). Q4 — Lesart B braucht j ~ −j bei erhaltenem Blatt; die Deckgruppe {1, k} enthält kein solches Element → **B ohne Träger, fensterfrei**. Q5 — Lesart C verlangt Rückkehr auf dieselbe Blattkonfiguration; die Mustergrößen sind blattblind (k778 exakt: b_C und p₊ invariant) → **C ohne Träger, fensterfrei**. Q6 — Anker r = 1: β = 0,549417509080936 (30 Stellen …4768, gegen k784b gesichert), Blatt-Zeile n = 8 exakt | **Lesart A abgeleitet** (exakt, Q1–Q6 alle erfüllt); (i-b) von „getragen unter Lesart A" zu **„getragen"** |
| r49.2 | — (k771b/k773b/k774b) | Gegenproben auf dritter Code-Basis (reines Python + `math`, handgeschriebener analytischer Eigen-Solver: 2×2 geschlossen mit λ₋ = det/λ₊, 3×3 trigonometrische Kubik): k771 — keine inneren Extremstellen beider Varianten, Monotonie ε = 1e-3 mit 0 Vorzeichenwechseln nach Original-Prozedur (Grobraster ::250) und auf dem vollen Feingitter; k773 — keine Extremstellen in der ganzen τ–ε-Wolke (stabile ln(2 sinh)-Numerik schließt die Overflow-Lücken); k774 — Nullkline-Tabelle exakt (24/24 inkl. NaN-Zeilen), F2-Minima bestätigt, kein c legt ein Minimum nahe η_target | Gegenprobe (k771/k773/k774 ruhen damit auf **drei unabhängigen Code-Basen** mit gleichem Ergebnis; Urteile unverändert: **widerlegt**) |

Kern:
- **Hergeleitet (exakt):** das A-Gitter r ∈ ½ℤ aus Meridian-Klasse 1 (Q1), Deck-Identität −j = k·j·k
  (Q2) und Blattblindheit des Musters (Q3/Q5); die strukturellen (fensterfreien) Ausschlüsse von B
  (kein Deck-Element j → −j bei erhaltenem Blatt) und C (blattblindes Muster, keine Blattrückkehr).
- **Aufgewertet:** die Wandeinheit (i-b) von „getragen unter Lesart A" zu **„getragen"** — w = 1 folgt
  aus zwei Bestandsdaten (Ganghöhe π, H283; Tiefe ½ ln 3, H288) plus der Minimalitäts-Auswahl; kein
  Beweis der Setzung selbst, aber keine freie Lesart mehr im Ableitungsweg.
- **Rest-Annahmen** nur die dokumentierten Bestandspositionen: „Spiegelrichtung = Faserphase" (k777,
  in der Wandalgebra seit k776 P4), „Schlauch = Wandregion" (H352/H348), I1/I2 (k778) — **keine neue
  Annahme** gegenüber dem Stand nach k784.
- **Nicht bewiesen:** die H354-Setzung selbst (die Kette ruht auf getragenen Lesarten plus
  Minimalität); die Wolfram-Gegenproben zu k771–k785 (dritter Code-Basis-Zweig als Zweit-/Dritt-
  implementierung geliefert).

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.12.0 unverändert, Seed-Liste gleich
(6 Zahlen, 1 Bit, 8 Setzungen). Keine Veröffentlichung, kein Zenodo-Schritt.
Nächste Runde: v5-r50; nächste freie Nummern ab H540, k786, Punkt 104 (gegen main und offene
Zweige prüfen).
