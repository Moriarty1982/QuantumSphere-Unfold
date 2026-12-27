---
test: H682
blind: partial
not_blind: ["k955/H680-Werte (gamma_M, beta_pair = 0,54940564097452899867, |d| = 2,547e-11 bei NJ=2000) lagen vor", "H668/k943-Varianten (Gewicht 1/3/4, Flaeche j+1/2 mind. 0,03 daneben) lagen vor", "beta_sym_voll = 0,5494056410 (r67) und Register v5.16.0 lagen vor", "Autor „ja mach das bitte“ (H680-Folge)"]
---

# Ergebnis H682: H680-Kette robust im NJ-Limes — β_pair(∞) = β_sym_voll auf 2,55e-11; Trefferfenster in Regel-Störung δ* ≈ 1,2e-7 (Fläche) bzw. 4,8e-7 (Gewicht)

**27.12.2026. Vorab-Notiz `Vorab_H682_Beta_Pair_Robust.md` (Commit 62956da3, vor der Rechnung). Skript `k957_op1_beta_pair_robust.py` (mpmath 40), Ausgabe `k957_out.txt` + `k957_daten.json`; unabhängige Gegenprobe `k957b_gegenprobe.py` (float, eigene Bisektion; Wolfram Engine nicht aktiviert, dokumentiert), `k957b_out.txt`; `vergleich.json` 6/6 in Toleranz. Status: H682a/b/c nach Wortlaut — Urteil: **trägt** (Limes-Treffer; NJ bereits ab 50 konvergiert; Trefferfenster eng aber zentriert; OP1 bleibt „lokal geschlossen im erklärten Rahmen (v5-r184)“).**

## Kontrollen

- K0: k955 reproduziert — γ_M(2000) = 0,2375329579659206643583771, β_pair(2000) = 0,5494056409745289986679325, |d| = 2,547e-11. PASS.
- Gegenprobe: 6/6 in Toleranz.
- Frame: M / dynamics-intern; kein Transportfaktor.

## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| H682a NJ-Konvergenz | β_pair(NJ) = 0,54940564097452899867 bereits ab NJ=50 konstant (bis NJ=10000); β_pair(∞) = 0,54940564097452899867, \|d_inf\| = 2,547e-11 | ≤ 5e-8 im Limes | **erfüllt — Treffer** |
| H682b Flächenstörung A_n(1+δ) | \|d(δ)\| ≈ 0,414·\|δ\| (δ=1e-6 → 4,14e-7; δ=1e-4 → 4,14e-5); δ*_area = 1,208e-7 | Bericht | Treffer bis \|δ\| < 1,2e-7 |
| H682c Gewichtsstörung w = 2+δ | \|d(δ)\| ≈ 0,105·\|δ\|; δ*_w = 4,75e-7 | Bericht | Treffer bis \|δ\| < 4,8e-7 |
| K1 Zufall | 0 von 83 Register-Werten innerhalb 5e-8 von β_pair(∞) (erwartet ~4e-9) | Bericht | β_pair(∞) nicht registriert außer Referenz selbst |
| K0 | k955 reproduziert | PASS | erfüllt |

## Was es leistet / Einordnung

Der H680-Treffer ist kein Artefakt des NJ-Abschneiders: β_pair ist ab NJ=50 auf 20 Stellen konstant, der unendliche Limes liefert β_sym_voll auf 2,5e-11. In der Störungsrechnung wächst |d| linear mit der Störung (Steigung ~0,41 Fläche, ~0,105 Gewicht), das 5e-8-Fenster entspricht δ* ≈ 1,2e-7 (Fläche) bzw. 4,8e-7 (Gewicht) — das Fenster ist eng, aber die ausgezeichnete Regel (Gewicht 2, Fläche √(j(j+1))) sitzt exakt im Zentrum (δ=0); benachbarte naheliegende Regeln (Gewicht 1/3/4, Fläche j+½) liegen ≥ 0,03 entfernt (H668/H680d). Die Kette ist also präzise und NJ-robust, aber nicht „breit“ in der Regel-Störung — die Exaktheit steckt in der Wahl der Regel selbst.

## Lesart / Guard

OP1 wird nicht als „geschlossen“ dargestellt — „lokal geschlossen im erklärten Rahmen (v5-r184)“. Die globale Kette β_sym = β_pair(γ_M/γ_T) = β_sym_voll auf 2,5e-11 ist NJ-konvergent und störungsquantifiziert. Z1/S2 bleiben gesetzt; Seed-Liste gleich (6/1/8); Register v5.16.0 unverändert. OP1–OP5, C5, C6/T2 bleiben offen; kein OP wird als geschlossen dargestellt.
