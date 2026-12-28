# Vorab-Notiz H683: Ist die Zählregel (Gewicht 2, Fläche √(j(j+1)), Bit bei j=½) aus der Sphaera-Dynamik gezwungen?

**Stand:** 27.12.2026, vor der Rechnung festgelegt. **Teilweise blind** — Autor „ja bitte“ (fehlender Link für OP1 global: Herleitung der Zählregel). H680/H682 belegen β_pair = β_sym_voll auf 2,5e-11, aber die Regel selbst ist Seed-Setzung (Z1/S2). Hier wird getestet, ob die drei Zutaten der Dynamik gezwungen sind.

## Vorwissen geprüft

- k955/k957 (H680/H682): DL/M: Σ_{n≤NJ} 2·exp(−2πγ_M·A_n) = 1, A_n = √(n/2·(n/2+1)) → γ_M = 0,237532957965920664; ABCK j=½: 2·exp(−2πγ_T·√3/2) = 1 → γ_T = ln2/(π√3) = 0,12738402314094803; γ_L = γ_M/γ_T, β_pair = β_sym_voll auf 2,5e-11.
- H474 (trägt teilweise): Gewicht 2 aus Frame-Tausch J_B + positiver Frequenz auf 2-dim Kern (je Grad genau 2 Kern-Moden z^k, z̄^k); H475 (widerlegt als Symmetrieregel, Ladung trennt allein: Kern-Moden = größte G-Ladung je Grad); H577: Wörterbuch-Dim 16.
- Casimir: quadratischer Casimir J² der su(2)-Darstellung spin-j hat Eigenwert j(j+1) — Fläche √(j(j+1)) ist die Casimir-Wurzel; Alternative j+½ (gibt β = 1/√3, tex r67) ist kein Casimir-Eigenwert.
- β_sym_voll = 0,5494056410 (r67); Register v5.16.0.

## Aufbau

- K0: k955 reproduziert (γ_M, γ_T, γ_L, β_pair, |d| = 2,547e-11).
- **H683a (Fläche gezwungen?):** für j ∈ {½, 1, 3/2, 2, 5/2, 3}: su(2)-Matrizen J_x, J_y, J_z der (2j+1)-dim Darstellung; J² = J_x²+J_y²+J_z² — Eigenwerte alle = j(j+1) (Check auf 1e-12). Kandidat-Flächen {√(j(j+1)), j+½, j}: nur √(j(j+1)) ist Wurzel eines Casimir-Eigenwerts. Bericht.
- **H683b (Gewicht 2 gezwungen?):** H474-Nachschlag: auf dem 2-dim Kern sind die harmonischen Moden vom Grad k genau {z^k, z̄^k} — Anzahl 2 je Grad (k = 1..5, Dimensionen 4 und 8 wie H474). Gewicht w = Modenanzahl je Grad = 2. Bericht.
- **H683c (Bit bei j=½ eindeutig?):** Scan des Bit-Levels j₀ ∈ {½, 1, 3/2, 2, 5/2, 3, 4, 5}: γ_T(j₀) = ln2/(2π·√(j₀(j₀+1))) (aus 2·exp(−2πγ_T A_{j₀}) = 1), γ_L(j₀) = γ_M/γ_T(j₀), β(j₀) = √((γ_L−1)/(γ_L+1)). Treffer, wenn |β(j₀) − β_sym_voll| ≤ 5e-8. Erwartung: nur j₀ = ½ trifft.
- **K1:** Register-Werte innerhalb 5e-8 des/der treffenden β(j₀).
- Skript `k958_op1_zaehlregel_zwang.py` (mpmath 40) → `k958_out.txt` + `k958_daten.json`; Gegenprobe `k958b_gegenprobe.py` (float; Wolfram Engine nicht aktiviert, dokumentiert).

## Frame und Versatz

- Alles M / dynamics-intern; kein Transportfaktor.

## Folge, vorab festgelegt

- Treffen a/b/c zu: „trägt“ — die Zählregel ist aus der Dynamik gezwungen (Casimir-Fläche, Gewicht 2 aus Modenpaarung, j=½ als einziges Bit), die H680-Kette wird damit zur vollständigen Abhängigkeitskette; OP1 bleibt formal „lokal geschlossen (v5-r184)“ (Guard), substanziell wäre der globale Rest erledigt.
- Sonst: Bericht, welche Zutat nicht gezwungen ist. Seed-Liste/Register unverändert; kein OP geschlossen dargestellt.
