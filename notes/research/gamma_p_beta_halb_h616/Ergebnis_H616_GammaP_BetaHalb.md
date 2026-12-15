# Ergebnis H616 (k889): Ist γ_P ≈ β_sym/2 mehr als Zufall (OP1)

15.12.2026. Vorab-Notiz `Vorab_H616_GammaP_BetaHalb.md` (Commit 52b7438e, vor der Rechnung). Rechnung `k889_test_h616.py` → `k889_out.txt`
(2 PASS, 1 FAIL), Nachtrag `k889c_nachtrag.py` → `k889c_out.txt` (nachträglich, ohne Vorab), Wolfram-Gegenprobe `k889b_gegenprobe.wl` →
`k889b_out.txt` (gleich auf 25 Stellen). Modell: Claude Opus 5.5 (Cloud-Thread).

**Urteil: Trägt teilweise nach Wortlaut der Vorab-Regel (über b1); in der Sache kein Befund. Die gezielte Frage (b2) ist mit Zufall
verträglich, b1 ist durch einen Mangel des Vorab-Katalogs überzeichnet, c nicht erfüllt.**

## Befunde
- **a erfüllt:** γ_T = 0,127384023140948, γ_M = 0,237532957965921, γ_P = 0,274066858232830, β_sym = 0,549405640974529 (25 Stellen gleich in
  mpmath und Wolfram). r₀ = |2γ_P/β_sym − 1| = 2,3151·10⁻³, r₁ = |2γ_M/(√3 γ_P) − 1| = 7,756·10⁻⁴. Keine Identität.
- **b1 nach Wortlaut erfüllt:** Im Katalog {γ_T, γ_M, γ_P, β_sym, γ_L, ½ ln 3, D_P} mit 17 Faktoren liegen 9 geordnete Paare im Abstand ≤ r₀
  (½ ln 3 ↔ β_sym 1,8·10⁻⁴ doppelt, γ_P ↔ (2/√3)γ_M und D_P ↔ (2/√3)γ_L je doppelt 7,75·10⁻⁴, γ_P ↔ ½ · ½ ln 3 doppelt 2,1·10⁻³,
  γ_P ↔ ½ β_sym 2,3·10⁻³); Nullmodell (2000 unabhängige Zufallskataloge, Saat 616) Mittel 0,82, p₀ = 0,0000.
  **Mangel der Vorab-Notiz:** Der Katalog hat eingebaute Kopplungen, die das Nullmodell nicht hat: D_X = γ_X/γ_T exakt (die Nähe
  γ_M/γ_P ≈ √3/2 erscheint deshalb doppelt, auch als γ_L/D_P), und ½ ln 3 steht im Bestand gerade wegen seiner Nähe zu β_sym (H271), so dass
  jede Nähe zu β_sym auch eine zu ½ ln 3 ist. Das p₀ misst also vor allem diese Kopplungen.
- **Nachtrag k889c (nachträglich, ohne Vorab):** Mit dem unabhängigen Katalog {γ_T, γ_M, γ_P, β_sym}, sonst gleich: N_real = 3 (die Nähe
  γ_M ≈ (√3/2)γ_P zweifach, γ_P ≈ ½ β_sym einfach), p₀′ = 0,0055; eine einzelne Nähe allein hätte p = 0,12. Selten ist also nur die Häufung
  zweier Nähen unter vier Zahlen, und beide wurden nachträglich unter vielen angesehenen Kombinationen bemerkt (H614).
- **b2 nicht erfüllt (gezielte Frage):** „Zahl der P-Zählung ≈ Faktor × Zahl von M“: kleinster realer Abstand 7,75·10⁻⁴ (γ_P ≈ (2/√3)γ_M),
  zufälliges γ_P in [0,1; 1] trifft mindestens so nah in p₂ = 0,076 der Fälle (Schwelle 0,01).
- **c nicht erfüllt:** Keine Bestandsstelle verbindet die P-Zählung (alle 2j + 1, „P zählt alles“ gesetzt) mit der Rapidität von M oder der
  Rate der Strafe. Fundstellen: γ_P/γ_M = 1,153806 steht seit 16.11. nur strukturell in `op1_hc_blur_2026_11_16/README.md`, γ_P/2 wurde in
  k237 als Einheit geprüft (außerhalb), tanh(γ_P) als Kandidat in `op1_two_readings_2026_11_17/`; keine Herleitung.

## Hergeleitet / gesetzt / nachträglich
Hergeleitet: Zahlenwerte, Abstände, Nullmodelle. Gesetzt: Katalog, Faktorliste, Nullmodell-Verteilung. Nachträglich: k889c und die Diagnose
des Katalog-Mangels. Nichts rückwärts bestimmt. Werkzeuge: Python (mpmath dps 40, numpy), Wolfram (WorkingPrecision 40).

## Seed-Liste
Gleich (6 Zahlen, 1 Bit, 8 Setzungen). „P zählt alles“ und das Zählpostulat bleiben gesetzt, β_sym Zählpostulat, ½ ln 3 Alternativlesart,
Register v5.14.0 unverändert, OP1–OP5 offen.

## Möglicher Folgetest
Ein Ausdruck, der γ_M ≈ (√3/2)γ_P und γ_P ≈ β_sym/2 zugleich erklärt (beide zusammen hießen D_M ≈ (3π/(4 ln 2))·β_sym, Abstand ≈ 1,6·10⁻³,
nachträglich, nicht geprüft), nur mit neuer Vorab-Notiz und blinder Vorhersage; sonst bleibt es Zahlenspiel.
