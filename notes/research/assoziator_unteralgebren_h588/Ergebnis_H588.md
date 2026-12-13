# Ergebnis H588 (k861) — Assoziator in den Unteralgebren

**Runde:** v5-r96 · **Branch:** rechnen/h588-assoziator-unteralgebren · **Vorab:** Vorab_H588.md (vor der Rechnung)

## Befund (exakt, nicht blind)
- **(a) Kern V = span{e0,e8}:** max |[x,y,z]| ≈ 1,8·10⁻¹⁵ → **assoziativ** (M₂(R), wie in H583).
- **(b) Basis-Tripel der 𝕊:** von 4096 Tripeln (e_i,e_j,e_k) verschwindet der Assoziator bei 2248, bei 1848 nicht (z. B. [e1,e2,e4] = ±2·e6, Betrag 2).
- **(c) Oktonion-Unteralgebra 𝕆 = span{e0..e7}:** generic max |[x,y,z]| ≈ 93 ≠ 0, aber |[x,x,y]| = |[y,x,x]| = 0 → **alternativ**, nicht assoziativ.
- **(d) ℂ = span{e0,e1} und ℍ = span{e0..e3}:** Assoziator = 0 → **assoziativ**.
- **(e) Ganze 𝕊:** generic Assoziator ≠ 0 (bis ≈ 210) **und** Alternativität verletzt (| [x,x,y] | bis ≈ 107) → weder assoziativ noch alternativ.

## Urteil: trägt (Tang-Lesart verträglich)
Der Assoziator lebt bei uns genau in den nicht-assoziativen Stufen: 𝕆 ist alternativ (Assoziator verschwindet bei Doppelung), 𝕊 weder noch; ℂ, ℍ und der Kern V sind assoziativ. Die Tang-Gruppe (preprints.org 202511.0427) macht den Assoziator in der sedenionischen QED physikalisch (Self-Energy, keine UV-Divergenzen) — das ist ein Effekt der 𝕊-Stufe, nicht des Kerns V. Damit ist die externe Lesart mit unserem Bestand verträglich: Kern assoziativ, Assoziator erst ab 𝕆/𝕊. Folgetest 3 aus der Erkundung sedenion_abgleich_externe_paper_2026_12_12 beantwortet — alle drei Folgetests des Abgleichs sind damit erledigt.

Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen); Register v5.13.0 unverändert; OP1–OP5 offen. Wolfram-MCP weiterhin down (k855b/k856b offen). Dateien: k861_test_h588.py / k861_out.txt.
