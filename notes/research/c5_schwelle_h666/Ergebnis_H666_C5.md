---
test: H666
blind: partial
not_blind: [Ausnahmefamilien und H664/H665-Urteile auf Hand, Saat 666 fest, mpmath-Kontrolle fuer 2 MC-Starts + 1 trans-Lauf; C5-Fragestellung (Issue #13) auf Hand]
---
# Ergebnis H666: C5 beantwortet — physikalisch zählt die Detektorschwelle, das exakte Nullwerden von J liegt nur auf den Maß-null-Familien

**26.12.2026.** Vorab `Vorab_H666_C5.md` (Commit 31c056c2, vor jeder Rechnung). C5 = Issue #13. Rechnung
`k941_c5.py` → `k941_out.txt`, Kennzahlen `k941_daten.json`; mpmath-Kontrolle (30 Stellen) → `k941b_out.txt`;
Vergleich `vergleich.json`. System (S): T=1, λ=½, μ=1, γ=1, κ=1; n=2, C=σ_z, M=−σ_x. **Kein Mensch hat geprüft.**

## Urteil: trägt (C5 beantwortet: Schwelle ε > 0 macht das Nullwerden unsichtbar; exakt null nur auf den bekannten Familien)

- **H666a (Monte-Carlo, blind, Saat 666, N=64, bis τ=1e-3):** min J über alle 64 Starts: Minimum 3,03e-2, Median 5,45e-1.
  Anteil min J < ε: ε=0,1: 1/64; ε=0,01: 0/64; ε=1e-4, 1e-6, 1e-8: jeweils 0/64. Der Anteil fällt mit ε gegen 0 —
  exaktes Nullwerden tritt in der Zufallsstichprobe nicht auf (konsistent mit Maß null aus H665).
- **H666b/c (gestörte Ausnahmen, blind):** Satz-4 (trans, u_T=(1,i)/√2) und Satz-7 (tang, D_T=+4), δ ∈ {0,3…1e-3}, alle s,
  bis τ=1e-4: min J > 0 in allen 36 Fällen; kleinstes min J = 7,4e-4 (trans) bzw. 1,4e-4 (tang); **kein** Fall unter
  ε = 1e-6 oder 1e-8. Die Ausnahmen bleiben selbst gestört oberhalb der Detektorschwelle — exaktes J=0 nur auf den
  ungestörten Familien (Maß null).
- **Kontrolle:** mpmath 30 Stellen: MC-Start 0 min J = 0,47939843823 vs numpy 4,793931e-1 (rel 1,1e-5); trans δ=0,01
  min J = 0,00701731688 vs numpy 7,017e-3 (rel 4e-5); Paare `mc_start00_minJ`, `trans_d001_minJ` PASS. Wolfram-MCP:
  Engine nicht aktiviert, WA-API ohne NDSolve — Status protokolliert.

## Was das heißt (C5, Issue #13)
Exaktes endliches Nullwerden von J ist physikalisch irrelevant jenseits der Maß-null-Familien: Bei jeder Detektorschwelle
ε > 0 ist der Anteil der Starts mit min J < ε null (bzw. fällt gegen 0), und selbst gestörte Ausnahmeläufe bleiben
oberhalb ε = 1e-8 im erreichten Bereich. Damit liefert die OP5-Sperre (v5-r180) die Abschlussbedingung für OP1/C6
(Issues #10/#14): der Readout kann J nicht exakt nullen — die Schwelle entscheidet. Seed-Liste (6/1/8) und Register
v5.16.0 unverändert; append-only. QAM-Akte: `qam/`.

## Dateien

- `Vorab_H666_C5.md`: Vorab (31c056c2).
- `Ergebnis_H666_C5.md`: diese Notiz.
- `k941_c5.py`, `k941_out.txt`, `k941_daten.json`: Rechnung.
- `k941b_out.txt`: mpmath-Kontrolle.
- `vergleich.json`: numpy vs mpmath (2 Paare, PASS).
- `qam/`: QAM-Akte.
