# Ergebnis H587 (k860) — Primitiver Idempotent (C⊗S) vs. Kernprojektor (V)

**Runde:** v5-r95 · **Branch:** rechnen/h587-idempotent-kernprojektor · **Vorab:** Vorab_H587.md (vor der Rechnung)

## Befund (exakt, nicht blind)
- **(a) Reelle Sedenionen:** w² = +1 nur für w = ±e0 (analytisch: w = a+v, v≠0 erzwingt a=0, dann w²=−|v|²<0; numerische Stichprobe 10000: 0 Treffer). Es gibt **keinen nichttrivialen reellen Idempotenten** der Form (1+w)/2.
- **(b) Komplexifizierte Sedenionen C⊗S:** f = (1 + i·e1)/2 ist idempotent (f²=f); die Linkswirkung L_f hat Rang 16 über ℝ (= 8 über ℂ, minimales Linksideal) — das ist die Spaltung, die arXiv:1904.03186 in drei C⊗O-Unteralgebren nutzt.
- **(c) Unser Kernprojektor:** P = (1+J_B)/2 auf V = span{e0,e8} (J_B|_V = σ_x) ist idempotent, Rang 1, Eigenwerte {0,1}, projiziert auf (e0+e8)/√2 — den Kern-Zustand.
- **(d) Vergleich:** Der Idempotent f braucht i·u mit (i·u)² = +1, also ein nichttriviales w²=+1 in C⊗S — in unserem reellen Bestand nicht vorhanden (äußeres i kein Algebra-Element, H583). Unsere Kernprojektion ist Rang 1 auf V.

## Urteil: trägt teilweise (nur formal)
Beides ist eine „Projektion auf den Kern/Ausgangszustand", aber der Mechanismus ist verschieden: Die C⊗S-Idempotent-Spaltung in drei Unteralgebren lebt in der komplexifizierten Algebra und ist ohne das äußere i nicht im Bestand; unser Kernprojektor (1+J_B)/2 ist eine Rang-1-Projektion auf dem reellen Kern V. Strukturell analog (Wahl des Kerns), formal verschieden. Folgetest 2 aus der Erkundung sedenion_abgleich_externe_paper_2026_12_12 beantwortet.

Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen); Register v5.13.0 unverändert; OP1/OP3 offen. Wolfram-MCP weiterhin down (k855b/k856b offen). Dateien: k860_test_h587.py / k860_out.txt.
