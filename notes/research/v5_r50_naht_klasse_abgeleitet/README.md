# v5-r50: Naht-Klasse abgeleitet (Punkt 104, k786)

Runde mit einer Rechnung (k786, exakt in sympy + Niven; **nicht blind** — Vorab-Kriterien P1–P6 im
Skriptkopf, vor der Auswertung fixiert). Ergebnis in einem Satz: die Naht-Klasse der Ringnaht A–B
ist aus dem Bestand abgeleitet — der Sprung-Homomorphismus J((x,y)) = αx + βy wird durch die beiden
Bestands-Schließungen exakt auf α = 1, β = 0 festgelegt, die Ringnaht ist ein **Meridian der Wand**
(Klasse (0,±1)), jede Alternative scheitert nicht am Fenster, sondern **exakt zahlentheoretisch**
(Niven über den exakten Wert −14/11), und die Annahme A2 („Querschnitt ohne Klebung") ist von der
Annahmenliste der Wandkette **gestrichen**. Anschluss an k785 (Punkt 103): dort war A2 die letzte
unersetzte Annahme der Wandkette. Punkt 104 der OP1-Erkundung („OP1: Verhältnis-Herkunft und Stelle
aufbauen"), am 09.12.2026. Register v5.9.0, v5.10.0, v5.11.0 und v5.12.0 (v5-r43) unverändert
(eingefroren). Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich). Rundentext:
Label `sec:v5-r50-naht-klasse-abgeleitet`, Teil v5-r50.1.

Ordner: `notes/research/op1_topologie_pruefung_2026_12_09/` (k786 mit `run/`-Ausgabe;
Wolfram-Nachhol-Liste: `notes/research/op_stelle_aufbau_2026_12_09/NACHHOL_WOLFRAM.md`).

| Teil | Punkt | Inhalt | Urteil |
|---|---|---|---|
| r50.1 | 104 (k786) | **Naht-Klasse abgeleitet:** P1 — 2·cos(2a) = −14/11 exakt (a = arctan(3/√2), sympy). P2 — Niven: rationale 2·cos-Werte bei rationalem θ/π nur aus {−2,−1,0,1,2}; −14/11 nicht darin → **a/π irrational**, also τ₀/π und τ₀/(2π) irrational. P3 — der Sprung-Homomorphismus J((x,y)) = αx + βy (netto τ₀-Sprünge je Umlauf) wird durch den Bestand festgelegt: J((1,1)) = 1 (EIN τ₀, k777 P7) und J(μ) = 0 (τ₀-freies meridionales Glied, k784/k785) → **α = 1, β = 0 exakt**: die Ringnaht A–B ist ein Meridian der Wand, Klasse (0,±1). P4 — Alternativen exakt ausgeschlossen: (i) β ≠ 0 → verschobenes Gitter r = z/2 − β·τ₀/(4π); r = 1 darauf ⟺ τ₀/π rational — Widerspruch zu P2, der Anker 8π/β − 2τ₀ − 16π = 0 scheitert für alle β ≠ 0; (ii) J ≡ 0 („keine wirksame Klebung") → τ₀ müsste in 2πℤ absorbierbar sein — Widerspruch zur Irrationalität. P5 — Konsistenz: ⟨(1,1), Naht⟩ = 1 (EIN τ₀ ✓) und ⟨μ, Naht⟩ = 0 (τ₀-frei ✓) zugleich getragen; für (w,1) mit w > 1 wären es w τ₀-Sprünge, die w > 1-Zeilen von k777 P7 sind Diagnostik (Hopf-Kriterium \|lk\| = 1 beschränkt auf w = 1). P6 — Anker β(r=1,k=4) = 0,549417509080936, Anker-Identität exakt 0, Blatt-Zeile n = 8 exakt, 30 Stellen …4768 | **A2 abgeleitet, gestrichen** (exakt, P1–P6; Zahlentheorie statt Fenster) |

Kern:
- **Hergeleitet (exakt):** die Naht-Klasse Meridian (0,±1) aus Schnittform + Niven — die einzige
  Klasse, mit der beide Bestands-Schließungen (einmal τ₀ longitudinal; τ₀-frei meridional) zugleich
  bestehen; die Irrationalität von τ₀/(2π) über den exakten Wert −14/11.
- **Gestrichen:** die Annahme A2 („Querschnitt ohne Klebung") — die k785-Ableitung des A-Gitters
  steht jetzt ohne eigenen A2-Eingang.
- **Kette der Wandkette (alles exakt):** Ganghöhe π (H283) → Gitter r ∈ ½ℤ (k785, aus Deck-Algebra)
  → Naht-Klasse Meridian (k786, aus Schnittform + Niven) → Tiefe ½ ln 3 (H288) stößt r = ½ aus →
  r = 1 → β = 0,549417509080936, Blatt-Zeile n = 8.
- **Rest-Annahmen der Wandkette:** „Spiegelrichtung = Faserphase" (k777), „Schlauch = Wandregion"
  (H352/H348), I1/I2 (k778; I2 durch k776 P2 getragen, I1 als Benennung).
- **Nicht bewiesen:** die Wolfram-Gegenproben zu k771–k786 (Engine-Aktivierung steht aus).

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.12.0 unverändert, Seed-Liste gleich
(6 Zahlen, 1 Bit, 8 Setzungen). Keine Veröffentlichung, kein Zenodo-Schritt.
Nächste Runde: v5-r51; nächste freie Nummern ab H540, k787, Punkt 105 (gegen main und offene
Zweige prüfen).
