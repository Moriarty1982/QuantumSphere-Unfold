# Vorab-Notiz H686: OP4-Mischungsdaten gegen die OP1-Kette — H9 (sin²θ₁₂ = β_pair²/cos²θ₁₃), H45/H46 (ε = η → θ₂₃), cot θ_W = γ_L

**Stand:** 27.12.2026, vor der Rechnung festgelegt. **Teilweise blind** — Autor „weiter“ (nächstes OP nach der 3-1-2-Reihe: OP4 #11). Daten und Kriterien aus der Bestandsaufnahme 17.11.2026 (op4_status_audit) lagen vor; blind ist die Rechnung gegen β_pair (volle Präzision) statt β_sym (7 Stellen).

## Vorwissen geprüft (Daten of record, via op4_status_audit_2026_11_17)

- JUNO 29.09.2026: sin²θ₁₂ = 0,3036 ± 0,0064 (H9-Kriterium verlangt σ ≤ 0,004 für Entscheidung; |z| < 2 verträglich, ≥ 3 widerlegt).
- NuFIT v6.1 (Nov 2025): sin²θ₁₃ = 0,02203 ± 0,00056; sin²θ₂₃: 1σ [0,456; 0,487], 2σ-Breite 0,062 (zentral 0,4715 ± 0,0155). H46-Kriterium: widerlegt wenn 2σ [0,4913; 0,4975] nicht berührt; bestätigt wenn 1σ berührt und 2σ-Breite < 0,06; sonst unentschieden.
- PDG: sin²θ_W = 0,23121 ± 0,00004.
- H680/H682/H683: β_pair = 0,54940564097452899867 = β_sym_voll auf 2,5e-11; η = artanh(β_pair) = 0,6175295…; γ_L = 1,86469976460937.
- Wurzelkarte 18.11.2026: Übersetzungen |U_e2|² = β², ε = η, Ω_M = β², cot θ_W = γ_L (einzeln gesetzt).

## Aufbau

- K0: Kette reproduziert (β_pair, |d| = 2,547e-11; γ_L; η).
- **H686a (H9 mit β_pair):** pred sin²θ₁₂ = β_pair²/cos²θ₁₃; z vs JUNO 0,3036±0,0064 und vs NuFIT-kombiniert; Kriterium wie H9 (|z| < 2 verträglich, ≥ 3 widerlegt; σ ≤ 0,004 nötig für Entscheidung).
- **H686b (H45/H46 mit η = artanh β_pair):** Fenster sin²θ₂₃ ∈ [0,4913; 0,4975] vs NuFIT-v6.1-1σ/2σ; Kriterium wie H46.
- **H686c (cot θ_W = γ_L):** cot θ_W(PDG) = √((1−s²)/s²) vs γ_L(β_pair); z-score.
- **K1:** Register-Werte innerhalb 5e-8 von β_pair² und η.
- Skript `k961_op4_mixing.py` (mpmath 40) → `k961_out.txt` + `k961_daten.json`; Gegenprobe `k961b_gegenprobe.py` (float; Wolfram Engine nicht aktiviert, dokumentiert).

## Frame und Versatz

- M-Frame; Mischungsdaten sind PDG/NuFIT/JUNO-Messwerte (keine Modell- Transporte); Vergleiche als z-Scores.

## Folge, vorab festgelegt

- H686a/b nach vorab-Kriterien entscheiden (H9/H46); H686c z-Score berichten. OP4 bleibt offen (Guard); Seed-Liste/Register unverändert; kein OP geschlossen dargestellt.
