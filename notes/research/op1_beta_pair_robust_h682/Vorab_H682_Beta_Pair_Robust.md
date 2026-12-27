# Vorab-Notiz H682: Wie robust ist die H680-Kette β_pair = β_sym (2,5e-11) gegen NJ-Abschneider und Störungen der Zählregel?

**Stand:** 27.12.2026, vor der Rechnung festgelegt. **Teilweise blind** — Autor „ja mach das bitte“ (Fortsetzung der H680-Kette, OP1 global). H680/v5-r195 (k955) lieferte |β_pair − β_sym_voll| = 2,547e-11 bei NJ = 2000. Blind ist hier: die NJ-Konvergenz des unendlichen Limes und die Störungsempfindlichkeit (dβ_pair/dδ für Flächen- und Gewichtsstörungen) — wie feinfühlig muss die Regel eingestellt sein, damit der Treffer bleibt?

## Vorwissen geprüft

- k955/H680: γ_M(NJ=2000) = 0,237532957965920664 (Σ 2·exp(−2πγ_M·A_n) = 1, A_n = √(n/2·(n/2+1))), γ_T = ln2/(π√3) = 0,12738402314094803 (exakt), γ_L = γ_M/γ_T = 1,86469976460937, β_pair = √((γ_L−1)/(γ_L+1)) = 0,54940564097452899867; |β_pair − 0,5494056410| = 2,547e-11. Residuen bei NJ=2000: 0.
- H668/k943: Varianten Gewicht 1/3/4 und Fläche j+½ liegen ≥ 0,03 daneben.
- β_sym_voll = 0,5494056410 (r67-Referenz); Register v5.16.0 für K1.

## Aufbau

- K0: k955-Werte reproduziert (NJ=2000, mpmath 40, Residuen < 1e-30).
- **H682a (NJ-Konvergenz):** γ_M(NJ) für NJ ∈ {50, 100, 200, 500, 1000, 2000, 5000, 10000}; β_pair(NJ) und |β_pair(NJ) − β_sym_voll| je NJ; Limes-Abschätzung β_pair(∞). Kriterium: |β_pair(∞) − β_sym_voll| ≤ 5e-8 (Treffer robust im Limes).
- **H682b (Flächenstörung):** A_n → A_n·(1+δ), δ ∈ {±1e-6, ±1e-5, ±1e-4, ±1e-3, ±1e-2, ±0,1}: β_pair(δ), |d(δ)|; kritisches δ*, bei dem |d| = 5e-8. Bericht: Treffer robust bis |δ| < δ*.
- **H682c (Gewichtsstörung):** w = 2+δ kontinuierlich, δ wie in b: β_pair(δ), kritisches δ*_w.
- **K1:** Register-Werte innerhalb 5e-8 von β_pair(∞) (Zufallserwartung).
- Skript `k957_op1_beta_pair_robust.py` (mpmath 40) → `k957_out.txt` + `k957_daten.json`; Gegenprobe `k957b_gegenprobe.py` (float, eigene Bisektion; Wolfram Engine nicht aktiviert, dokumentiert).

## Frame und Versatz

- Alles in M / dynamics-intern; kein Transportfaktor.

## Folge, vorab festgelegt

- Bleibt der Treffer im NJ-Limes und bis zu einem nicht-trivialen δ* (z. B. δ* ≫ 1e-6): „trägt“ — die Kette ist robust, nicht fein abgestimmt; OP1 bleibt „lokal geschlossen (v5-r184)“, Kette dokumentiert.
- Sonst: Bericht der kritischen δ; Guard-Regel unverändert. Seed-Liste/Register unverändert; kein OP geschlossen dargestellt.
