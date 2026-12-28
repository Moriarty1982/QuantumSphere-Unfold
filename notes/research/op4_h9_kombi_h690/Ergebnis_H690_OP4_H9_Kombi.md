---
test: H690
blind: partial
not_blind: ["H686/v5-r201 (z_JUNO = 0,7884, σ_JUNO = 0,0064 > 0,004 → H9 unentschieden; H46 unentschieden; cot θ_W = γ_L bei z = 200,9 widerlegt) lag vor", "Daten of record (JUNO 29.09.2026: sin²θ₁₂ = 0,3036 ± 0,0064; NuFIT v6.1: 0,303 ± 0,012; sin²θ₁₃ = 0,02203; PDG sin²θ_W = 0,23121 ± 0,00004) lagen vor", "Autor „dann weiter“"]
---

# Ergebnis H690: OP4 #11 Folgetest — H9 mit kombiniertem JUNO+NuFIT weiterhin verträglich, aber nicht entscheidbar (σ_comb = 0,0056 > 0,004); H46 unentschieden; cot θ_W = γ_L widerlegt

**28.12.2026. Vorab-Notiz `Vorab_H690_OP4_H9_Kombi.md` (Commit 26ba7778, vor der Rechnung). Skript `k965_op4_h9_kombi.py` (mpmath 40), Ausgabe `k965_out.txt` + `k965_daten.json`; unabhängige Gegenprobe `k965b_gegenprobe.py` (mpmath 50, NJ=3000, andere Bisektion, umgekehrte Gewichtsreihenfolge, Register via Rohtext-Regex), `k965b_out.txt`; `vergleich.json` 17/17 in Toleranz. Status: Folgetest nach Wortlaut — Urteil: **trägt teilweise** (H9 verträglich mit kombiniertem z_comb = 0,917, aber σ_comb = 0,00565 > 0,004 → weiterhin nicht entschieden; H46 unentschieden; cot θ_W = γ_L bei z = 200,9 widerlegt; K1 0/83. OP4 bleibt offen — kein OP wird als geschlossen dargestellt).**

## Kontrollen

- K0: Kette γ_M → γ_L → β_pair reproduziert β_pair = 0.54940564097452899867 (|Δ| < 1e-15 gegen β_sym_voll). PASS.
- Gegenprobe: 17/17 in Toleranz.

## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| H690a H9 | pred sin²θ₁₂ = 0,308646; z_JUNO = 0,788, z_NuFIT = 0,471, **z_comb = 0,917** (mean 0,303467, σ_comb = 0,005647) | \|z\|<2 verträglich, ≥3 widerlegt; σ_comb ≤ 0,004 entscheidbar | **verträglich, nicht entschieden** (σ_comb > 0,004) |
| H690b H46 | 1σ [0,456; 0,487] berührt Fenster [0,4913; 0,4975] nicht; 2σ schon; Abstand 1,277σ | wie H686 | **unentschieden** |
| H690c cot θ_W | cot θ_W = 1,823478 ± 0,000205 vs γ_L = 1,864700; z = 200,9 | ≥3 widerlegt | **widerlegt** |
| K1 | 0/83 Register-Werte innerhalb 5e-8 von β_pair² bzw. η | Bericht | keine Register-Kopie |
| K0 | β_pair-Kette | PASS | erfüllt |

## Lesart

Die Kombination aus JUNO und NuFIT verschiebt z von 0,788 auf 0,917 — H9 (|U_e2|² = β_pair²) bleibt verträglich, ist aber wegen σ_comb = 0,0056 > 0,004 weiterhin nicht entscheidbar; eine Entscheidung braucht JUNO mit σ ≤ 0,004 oder konsistent präzisere θ₁₂-Daten. H46 bleibt unentschieden (2σ berührt das Fenster, 1σ nicht), cot θ_W = γ_L bleibt bei z = 200,9 klar widerlegt. OP4 bleibt offen; OP1 lokal geschlossen (v5-r184), global offen; OP2 offen (H689). Guard-Regel: kein OP wird als geschlossen dargestellt. Seed-Liste gleich (6/1/8); Register v5.16.0 unverändert.
