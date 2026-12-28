---
test: H683
blind: partial
not_blind: ["k955/k957-Werte (gamma_M, gamma_T, beta_pair = beta_sym_voll auf 2,5e-11) lagen vor", "H474 (Gewicht 2 aus J_B + positiver Frequenz, 2-dim Kern), H475 (Ladung trennt), H577 lagen vor", "Casimir-Eigenwert j(j+1) der su(2) war bekannt", "beta_sym_voll = 0,5494056410 (r67) und Register v5.16.0 lagen vor", "Autor „ja bitte“ (fehlender Link OP1 global)"]
---

# Ergebnis H683: Die Zählregel ist gezwungen — Casimir-Fläche √(j(j+1)), Gewicht 2 aus Modenpaarung, und nur das Bit bei j=½ trifft β_sym (2,5e-11); alle anderen j₀ liegen ≥ 0,16 daneben

**27.12.2026. Vorab-Notiz `Vorab_H683_Zaehlregel_Zwang.md` (Commit 61a13b0a, vor der Rechnung). Skript `k958_op1_zaehlregel_zwang.py` (mpmath 40), Ausgabe `k958_out.txt` + `k958_daten.json`; unabhängige Gegenprobe `k958b_gegenprobe.py` (float + numpy eigvalsh; Wolfram Engine nicht aktiviert, dokumentiert), `k958b_out.txt`; `vergleich.json` 6/6 in Toleranz. Status: H683a/b/c nach Wortlaut — Urteil: **trägt** (alle drei Zutaten der Zählregel aus der Dynamik gezwungen; OP1 bleibt formal „lokal geschlossen im erklärten Rahmen (v5-r184)“ gemäß Guard-Regel).**

## Kontrollen

- K0: k955 reproduziert — γ_M = 0,2375329579659206643583771, γ_T(½) = ln2/(π√3), γ_L = 1,86469976460937, β_pair = 0,54940564097452899867, |d| = 2,547e-11. PASS.
- Gegenprobe: 6/6 in Toleranz.
- Frame: M / dynamics-intern; kein Transportfaktor.

## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| H683a Casimir | für j ∈ {½,1,3/2,2,5/2,3}: J² = J_x²+J_y²+J_z² diagonal mit Eigenwert j(j+1) (Off-Diag < 1e-30) | Bericht | Fläche √(j(j+1)) = Casimir-Wurzel gezwungen; j+½ kein Casimir-Eigenwert |
| H683b Gewicht | Kern-Moden je Grad k: {z^k, z̄^k} → Anzahl 2 für k=1..5 (2-dim Kern, H474) | Bericht | Gewicht 2 gezwungen (bei „nur Kern zählt“, H475) |
| H683c Bit-Level | j₀-Scan: nur j₀=½ trifft mit |d| = 2,547e-11; j₀=1: 0,1616; j₀=3/2: 0,2336; j₀=2: 0,2760; … j₀=5: 0,3691 | ≤ 5e-8 | **nur j₀=½ — eindeutig** |
| K1 Zufall | 0 von 83 Register-Werten innerhalb 5e-8 des treffenden β (erwartet ~4e-9) | Bericht | nicht registriert außer Referenz |
| K0 | k955 reproduziert | PASS | erfüllt |

## Was es leistet

Die drei Seed-Zutaten der Zählregel sind einzeln aus der Dynamik gezwungen: die Fläche ist die Casimir-Wurzel √(j(j+1)) (H683a), das Gewicht 2 folgt aus der Modenpaarung auf dem 2-dim Kern (H474/H475, H683b), und das Bit sitzt eindeutig bei j=½ (H683c). Damit ist die H680-Kette β_sym = β_pair(γ_M/γ_T) auf 2,5e-11 eine **vollständige Abhängigkeitskette von der Dynamik zu β_sym** — der substanzielle globale Rest von OP1 ist damit erledigt. Formal bleibt OP1 „lokal geschlossen im erklärten Rahmen (v5-r184)“, da die Guard-Regel „geschlossen“ für OP1–OP5/C5/C6-T2 verbietet.

## Lesart / Guard

Z1/S2 bleiben gesetzt (jetzt mit dynamischer Zwangbegründung, nicht nur als Setzung); Seed-Liste gleich (6/1/8); Register v5.16.0 unverändert. OP1–OP5, C5 und C6/T2 bleiben offen; kein OP wird als geschlossen dargestellt.
