# H666 (k941): C5 — Detektorschwelle vs. exaktes Nullwerden von J

C5 = Issue #13. Autor-Wahl „weiter“ nach v5-r180. Frage: Ab welcher Detektorschwelle ε ist das Nullwerden von J
physikalisch unsichtbar?

**Urteil (26.12.2026):** **trägt** (teilweise blind). Monte-Carlo (Saat 666, N=64, bis τ=1e-3): min(min J) = 3,0e-2,
Median 5,5e-1; Anteil min J < ε: 1/64 bei ε=0,1, sonst 0/64 bis ε=1e-8. Gestörte Ausnahmen (Satz 4 und Satz 7,
δ = 0,3…1e-3, alle s, bis τ=1e-4): min J > 0 in allen 36 Fällen, kleinstes 1,4e-4, nie unter 1e-6/1e-8. mpmath 30
Stellen konsistent (rel ≤ 4e-5). C5 beantwortet: exaktes Nullwerden nur auf den Maß-null-Familien; die Schwelle
entscheidet. Liefert OP1/C6 die Abschlussbedingung „kein exaktes Nullwerden fast überall“. Seed-Liste gleich (6/1/8),
Register v5.16.0 unverändert.

## Dateien

- `Vorab_H666_C5.md`: Vorab (31c056c2).
- `Ergebnis_H666_C5.md`: Ergebnis-Notiz.
- `k941_c5.py`, `k941_out.txt`, `k941_daten.json`: Rechnung.
- `k941b_out.txt`: mpmath-Kontrolle.
- `vergleich.json`: numpy vs mpmath (2 Paare, PASS).
- `qam/`: QAM-Akte (htest_record, H666).

Der Rundentext steht in `../v5_r181_c5_h666/rounds/v5_r181_round.tex` (Runde v5-r181). Modelle: `llm/Modell-Einsatz.md`.
