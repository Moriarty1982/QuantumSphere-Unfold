---
test: H681
blind: partial
not_blind: ["H675/v5-r190: z_W(beta_sym) = -0,1317, argmin|z_W| = 0,5494290; z_tau(beta_sym) = +2,2684 lagen vor", "H677/v5-r192: m_tau-2sigma-Korridor [0,5491263; 0,5493881] lag vor", "H680/v5-r195: beta_sym = beta_pair auf 2,5e-11 lag vor", "PDG-Massen und H271-m_Z lagen vor", "Autor-Wahl Kandidat 3 von 3 („alle drei“)"]
---

# Ergebnis H681: β_sym ist nicht das gemeinsame Massen-χ²-Optimum — β* = 0,5492775 liegt 1,28e-4 daneben, χ²(β_sym) − χ²_min = 4,34 (knapp außerhalb 2σ)

**27.12.2026. Vorab-Notiz `Vorab_H681_Massen_Chi2.md` (Commit 34f0cc54, vor der Rechnung). Skript `k956_op1_massen_chi2.py` (K0 mpmath 40, Scan float 100000 in [0,50; 0,60]), Ausgabe `k956_out.txt` + `k956_daten.json`; unabhängige Gegenprobe `k956b_gegenprobe.py` (float, eigene Bisektion, Gitter 50000; Wolfram Engine nicht aktiviert, dokumentiert), `k956b_out.txt`; `vergleich.json` 12/12 in Toleranz. Status: H681a/b/c nach Wortlaut — Urteil: **widerlegt** (β_sym nicht das χ²-Optimum; OP1 bleibt global offen bzgl. Massen-Optimum, H680-Kette bleibt bestehen).**

## Kontrollen

- K0: z_W(β_sym) = −0,13174932 (H675: −0,1317), z_τ(β_sym) = 2,2683929 (H675/H677: 2,2684), m_τ-Korridor [0,5491262780711; 0,5493880891483] (H677). PASS.
- Gegenprobe: 12/12 in Toleranz.
- Frame: M; PDG-Vergleich im M-Frame; kein Transportfaktor.

## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| H681a | β* = argmin χ² = 0,5492775; \|β* − β_sym\| = 1,281e-4 | ≤ 5e-8 | **nicht erfüllt** |
| H681b | χ²_min = 0,825 bei β*; χ²(β_sym) = 5,163; Δχ² = 4,34 | Δχ² ≤ 1 (1σ) bzw. ≤ 4 (2σ) | 1σ nein, 2σ knapp nein (4,34 > 4) |
| H681c | argmin\|z_W\| = 0,5494295 (H675: 0,5494290 ✓); argmin\|z_τ\| = 0,5492575 (im Korridor ✓); argmin\|z_e\| = 0,5001 (z_e ≈ 0, m_e flach) | Bericht | Einzel-Optima liegen verteilt |
| z-Werte bei β_sym | z_W = −0,1317, z_τ = +2,2684, z_e ≈ 2e-6 | Bericht | m_W gut, m_τ 2,27σ daneben |
| z-Werte bei β* | z_W = −0,854, z_τ = +0,310, z_e ≈ 0 | Bericht | χ²-Optimum balanciert z_τ gegen z_W |
| K1 Zufall | 0 von 83 Register-Werten innerhalb 5e-8 von β* (erwartet ~4e-9) | Bericht | β* nicht registriert |
| K0 | H675/H677 reproduziert | PASS | erfüllt |

## Warum es nicht trägt / was es leistet

Das gemeinsame χ² = z_W² + z_τ² + z_e² wird bei β* = 0,5492775 minimiert (zwischen dem m_τ-Optimum 0,5492575 und dem m_W-Optimum 0,5494295), nicht bei β_sym — Abstand 1,28e-4, Δχ²(β_sym) = 4,34. β_sym bleibt m_W-optimum (z_W = −0,13) mit z_τ = +2,27σ; das χ²-Optimum liegt stattdessen nahe dem m_τ-Korridor. Ein gemeinsames Massen-Optimum ist β_sym nicht — die H680-Herleitung (β_sym = β_pair) bleibt der tragende Beleg.

## Lesart

Z1/S2 bleiben gesetzt; Register v5.16.0 unverändert. OP1 lokal geschlossen im erklärten Rahmen (v5-r184), global offen — Herleitungskette β_sym = β_pair(γ_M/γ_T) auf 2,5e-11 (H680) dokumentiert, aber kein gemeinsames Massen-χ²-Optimum. OP1–OP5, C5 und C6/T2 bleiben offen; kein OP wird als geschlossen dargestellt.
