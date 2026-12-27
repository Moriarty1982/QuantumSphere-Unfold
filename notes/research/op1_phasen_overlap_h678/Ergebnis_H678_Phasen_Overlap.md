---
test: H678
blind: partial
not_blind: ["H675/v5-r190 fixierte den 2sigma-m_tau-Korridor [0,5491262780; 0,5493880890] und z_tau(beta_sym) = 2,2684", "H677/v5-r192: Korridor registerweit leer", "H275: rapidity-additive tanh(n*artanh r) als Obergrenze bekannt", "Autor-Idee: 2-3 phasenverschobene Wurzeln im m_tau-Korridor, deren Ueberlapp beta_sym ergibt (Wahl durch Autor)"]
---

# Ergebnis H678: Phasenverschobener Ueberlapp 2-3 Wurzeln im m_tau-Korridor erreicht beta_sym nicht — naechster Abstand 1,76e-5 an der Korridor-Kante

**27.12.2026. Vorab-Notiz `Vorab_H678_Phasen_Overlap.md` (Commit 316de0a3, vor der Rechnung). Skript `k953_op1_phasen_overlap.py` (mpmath 40, Scan in float), Ausgabe `k953_out.txt` + `k953_daten.json`; unabhaengige Gegenprobe `k953b_gegenprobe.py` (reines math-Modul, eigene Bisection fuer r und Korridor-Inversion; Wolfram Engine nicht aktiviert, dokumentiert), `k953b_out.txt`; `vergleich.json` 8/8 in Toleranz (max rel 2,1e-10). Status: H678a/b nach Wortlaut — Urteil: **widerlegt** (kein Ueberlapp im Korridor innerhalb 5e-8 von beta_sym; OP1 bleibt global offen).**

## Kontrollen

- K0: Korridor reproduziert H675 exakt: [0.549126277972388; 0.549388089049725]; z_tau(beta_sym) = 2,268394419. PASS.
- Gegenprobe: 8/8 in Toleranz.
- Frame: M; kein Transportfaktor.

## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| H678a R1 (symmetrische Phasen 2 pi k/n) | Overlap identisch 0 (Summe der Einheitswurzeln) | analytisch | keine Quelle |
| H678a R1b (n=2, relativer Winkel delta) | min|overlap - beta_sym| = 1,76009e-05 bei r = 0,54938808 (Korridor-Kante), delta -> 0 | <= 5e-8 mit r im Korridor | nicht erfuellt (Faktor ~350 ueber Toleranz) |
| H678a R2 (inkohärent, overlap = r) | min = 1,75585e-05 bei r = t_hi = 0,54938808 | <= 5e-8 | nicht erfuellt |
| H678a R3 (rapiditaets-additiv tanh(n*artanh r)) | min = 0,294405 bei r = t_lo, n = 2 | <= 5e-8 | nicht erfuellt (ueberschiessend) |
| H678a gesamt | 0 Treffer auf 20000 x (2000+2) Overlaps | >= 1 Treffer | widerlegt |
| H678b | r*(2) = 0,299313, r*(3) = 0,202984, r*(4) = 0,153167 — keiner im Korridor | r*(n) im Korridor | nicht erfuellt |
| K1 Zufall | 2 Treffer auf 16 nonzero Register-Werte (Sample 802400), erwartet ~1,28 | Bericht | Zufallsniveau |
| m_W-Lesart | z_W(r*(n)) = -1349 / -1725 / -1869 vs z_W(beta_sym) = -0,1317 | Bericht | Einzelwurzeln fernab m_W-Optimum |

## Warum es nicht traegt / was es leistet

Selbst mit freier Phasenverschiebung (R1b) naehert sich der Ueberlapp beta_sym nur bis auf 1,76e-5 — genau den Abstand der Korridor-Kante t_hi zu beta_sym (z_tau(beta_sym) = +2,27σ, H675/H677). Kein Mechanismus aus 2-4 phasenverschobenen Wurzeln mit Radius im m_tau-Korridor kann beta_sym innerhalb 5e-8 treffen: kohärente/symmetrische Ueberlappung ist identisch 0, inkohärente ist durch r <= t_hi begrenzt, rapiditaets-additive (R3) kann die Kante zwar ueberschreiten, verfehlt beta_sym aber um 0,294. Die Phasen-Overlap-Hypothese erklaert beta_sym nicht.

## Lesart

Z1/S2 bleiben gesetzt; Register v5.16.0 unveraendert. OP1 lokal geschlossen im erklaerten Rahmen (v5-r184), global offen — die Herleitung von beta_sym bleibt ohne Korridor-Mechanismus. OP1-OP5, C5 und C6/T2 bleiben offen; kein OP wird als geschlossen dargestellt.
