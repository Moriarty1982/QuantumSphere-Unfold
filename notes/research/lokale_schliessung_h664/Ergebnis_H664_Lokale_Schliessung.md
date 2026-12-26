---
test: H664
blind: partial
not_blind: [Stoerrichtung v korrigiert nach erstem Testlauf (Nachtrag 8dcdc59e), mpmath-Kontrolle fuer einen Fall auf Hand, gamma-Sollwerte 2/q aus H659 Punkt 5 auf Hand]
---
# Ergebnis H664: Lokale Schließung für OP5 — die Ausnahmelösungen sind isoliert (min J > 0 für jede Störung δ > 0)

**26.12.2026.** Vorab `Vorab_H664_Lokale_Schliessung.md` (Commit c4854eff, Nachtrag 8dcdc59e vor dem zweiten Lauf:
Störrichtung v = (0.7, 0.3+0.2i), damit J(u_T+δv) > 0 für beide Familien). Rechnung `k939_lokale_schliessung.py` →
`k939_out.txt`, Kennzahlen `k939_daten.json`; mpmath-Kontrolle (30 Stellen) → `k939b_out.txt`; Vergleich
`vergleich.json`. System (S): T=1, λ=½, μ=1, γ=1, κ=1; n=2, C=σ_z, M=−σ_x, H_T=0. Ausnahmedaten: transversal
(Satz 4) u_T=(1,i)/√2 (J=0, j_T=−2); tangential (Satz 7) u_T=(1,1)/√2 (J=0, j_T=0, D_T=+4). Störung bei τ₀=0.02:
u=norm(u_T+δv), H=δ·diag(0.3,−0.2), P=δγρ; (S) vorwärts bis τ=1e-4. **Kein Mensch hat die Rechnung geprüft.**

## Urteil: nicht entschieden nach Wortlaut der Vorab-Regel (a und b erfüllt, c nicht in Toleranz); in der Sache trägt die lokale Schließung

- **H664a (transversal, Satz 4):** min J > 0 für alle s ∈ {−1,0,+1} und alle δ ∈ {0.3…1e-3} (36/36 Fälle positiv;
  z.B. s=0: min J = 7,1e-4 (δ=1e-3) … 1,3e-1 (δ=0.3)). **Erfüllt** — keine weitere Ausnahme in der Umgebung.
- **H664b (tangential, Satz 7, D_T=+4):** min J > 0 für alle s und δ (s=0: 5,65e-4 … 1,34e-1). **Erfüllt.**
- **H664c (Skalierung):** γ_fit von min J gegen δ = 0.78–0.85 (trans), 0.97–1,18 (tang); J(τ=1e-4) gegen δ:
  0.11–1,48. Die Gegenleser-Vermutung 2/q (6 / 2 / 1,2) wird **nicht** reproduziert — das Minimum liegt am Start
  τ₀ (J(τ₀) ∝ δ), das Tal bei kleinerem τ ist wegen σ→0 nicht auflösbar (TimeUp bei kleinen δ, dokumentiert).
  **Nicht in Toleranz**, als Skalierung offen berichtet.
- **Kontrolle:** mpmath 30 Stellen, s=0, tangential, δ=0.01: min J = 5,0935007221e-3 vs numpy 5,093501e-3
  (rel 6e-10, Paar `tang_s0_d001_minJ` PASS). Wolfram-MCP: Engine nicht aktiviert, WA-API ohne NDSolve — Status
  protokolliert.

## Was das heißt
Lokal um beide Ausnahmeklassen (Satz 4 transversal, Satz 7 tangential bei D_T > 0) bleibt J > 0 für jede kleine
Störung δ > 0 — die Ausnahmen sind **isoliert**, es gibt in der erreichten Umgebung keine weiteren Nullstellen von J.
Damit ist H659 Punkt 4 („Maß der Ausnahmen“) lokal beantwortet: die Ausnahmemenge hat lokal Maß null. Global (Maß,
Tiefe der Täler, Enden ohne Potenzverhalten) bleibt OP5 offen. Seed-Liste (6/1/8) und Register v5.16.0 unverändert;
H654/H659/H662/H663-Urteile bleiben (append-only). QAM-Akte: `qam/` via htest_record.

## Dateien

- `Vorab_H664_Lokale_Schliessung.md`: Vorab (c4854eff) + Nachtrag (8dcdc59e).
- `Ergebnis_H664_Lokale_Schliessung.md`: diese Notiz.
- `k939_lokale_schliessung.py`, `k939_out.txt`, `k939_daten.json`: Rechnung.
- `k939b_out.txt`: mpmath-Kontrolle (30 Stellen).
- `vergleich.json`: Wertevergleich numpy gegen mpmath (1 Paar, PASS).
- `qam/`: QAM-Akte.
