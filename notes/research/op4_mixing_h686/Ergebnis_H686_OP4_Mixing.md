---
test: H686
blind: partial
not_blind: ["Daten of record via op4_status_audit 17.11.2026 (JUNO 29.09.2026 sin²θ₁₂ = 0,3036±0,0064; NuFIT v6.1 sin²θ₁₃ = 0,02203±0,00056, sin²θ₂₃ 1σ [0,456;0,487]; PDG sin²θ_W = 0,23121±0,00004) lagen vor", "H9/H45/H46-Kriterien wie vorab registriert lagen vor", "H680–H683-Kette (β_pair, γ_L, η) lag vor", "Autor „weiter“ (OP4 #11)"]
---

# Ergebnis H686: OP4-Mixing gegen die OP1-Kette — H9 verträglich (0,79σ, nicht entscheidend), H46 unentschieden, cot θ_W = γ_L bei z = 201σ widerlegt

**27.12.2026. Vorab-Notiz `Vorab_H686_OP4_Mixing.md` (Commit 2257ddea, vor der Rechnung). Skript `k961_op4_mixing.py` (mpmath 40), Ausgabe `k961_out.txt` + `k961_daten.json`; unabhängige Gegenprobe `k961b_gegenprobe.py` (float; Wolfram Engine nicht aktiviert, dokumentiert), `k961b_out.txt`; `vergleich.json` 9/9 in Toleranz. Status: H686a/b/c nach vorab-Kriterien — Urteil: **trägt teilweise** (H9 verträglich, H46 unentschieden; die Wurzelkarten-Übersetzung cot θ_W = γ_L ist widerlegt; OP4 bleibt offen).**

## Kontrollen

- K0: Kette reproduziert — β_pair = 0,54940564097452899867 (|d| = 2,547e-11), γ_L = 1,86469976460937, η = 0,617529584913165. PASS.
- Gegenprobe: 9/9 in Toleranz.
- Frame: M; Messdaten als z-Scores; kein Transportfaktor.

## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| H686a (H9 mit β_pair) | pred sin²θ₁₂ = β_pair²/cos²θ₁₃ = 0,308646; z vs JUNO 0,3036±0,0064 = **0,788σ** | \|z\| < 2 verträglich, ≥ 3 widerlegt; σ ≤ 0,004 nötig | **verträglich, nicht entschieden** (σ = 0,0064 > 0,004) |
| H686b (H45/H46) | Fenster sin²θ₂₃ [0,4913; 0,4975]; NuFIT 1σ [0,456; 0,487] berührt nicht, 2σ [0,4405; 0,5025] berührt, Breite 0,062; Bestwert 1,28σ unter Fenster | H46-Kriterium | **unentschieden** |
| H686c (cot θ_W = γ_L) | cot θ_W(PDG) = 1,8234781 ± 0,0002052 vs γ_L = 1,8646998 → **z = 200,9σ** | Bericht (z ≥ 3 widerlegt) | **widerlegt** — Übersetzung cot θ_W = γ_L ausgeschlossen |
| K1 | 0 von 83 Register-Werten innerhalb 5e-8 von β_pair² bzw. η | Bericht | nicht registriert |
| K0 | Kette reproduziert | PASS | erfüllt |

## Was es leistet

Die an OP1 hängenden OP4-Vorhersagen sind gegen die neueste Datenlage gerechnet: H9 (|U_e2|² = β_pair²) ist verträglich (0,79σ), aber mit σ_JUNO = 0,0064 noch nicht entscheidbar (braucht σ ≤ 0,004); H45/H46 (ε = η → θ₂₃-Fenster) bleibt unentschieden. Neu und scharf: die Wurzelkarten-Übersetzung cot θ_W = γ_L ist mit z = 201σ widerlegt — γ_L ist nicht der Weinberg-Winkel-Kotangens.

## Lesart / Guard

OP4 bleibt offen; Guard-Regel: kein OP als „geschlossen“ dargestellt. Seed-Liste gleich (6/1/8); Register v5.16.0 unverändert. OP1–OP5, C5, C6/T2 bleiben offen.
