# v5-r181: C5 beantwortet (H666, k941) — Detektorschwelle entscheidet, exaktes Nullwerden nur auf Maß-null-Familien

- **Runde:** `rounds/v5_r181_round.tex`, Label `sec:v5-r181-c5-threshold`, angehängt an `sources/research/parts/v5-research-layers.tex`; JSON-Eintrag `layer-v5-r181-c5-threshold`.
- **Test:** H666 / k941 in `notes/research/c5_schwelle_h666/` (Vorab 31c056c2, k941_c5.py, k941_out.txt, k941_daten.json, k941b_out.txt mpmath, vergleich.json, Ergebnis, README, QAM-Akte `qam/` — receipt 45509f01a37f9894).
- **Befund:** Monte-Carlo (Saat 666, N=64, bis τ=1e-3): min(min J) = 3,0e-2, Median 5,5e-1; Anteil min J < ε: 1/64 bei ε=0,1, sonst 0/64 bis ε=1e-8. Gestörte Ausnahmen (Satz 4/7, δ=0,3…1e-3, bis τ=1e-4): min J > 0 in allen 36 Fällen, kleinstes 1,4e-4, nie unter 1e-6/1e-8. mpmath 30 Stellen konsistent (rel ≤ 4e-5). Urteil: **trägt** — C5 (Issue #13) beantwortet; liefert OP1/C6 die Abschlussbedingung „kein exaktes Nullwerden fast überall“. Seed-Liste gleich (6/1/8), Register v5.16.0 unverändert.
- **Buchführung:** Nächste freie Nummern: H667, k942, v5-r182.
