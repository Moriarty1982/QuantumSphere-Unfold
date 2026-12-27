---
test: H674
blind: partial
not_blind: ["Ring-Zaehlgleichung, 56 Wurzeln, min|k*-n|=6,1555e-3, MC 0/3584 lagen vor (H667/k942, v5-r182)", "Zaehlregeln DL/M (w=2), ABCK (j=1/2), Casimir/glatt (w=n+1) und gamma_T/M/P lagen vor (H629/H668)", "Wandkette-Leiter beta_k = 2/(k+tau0/2pi) und beta_sym = 0,5494056 (Z1) lagen vor", "Autor-Wahl Kandidat 1"]
---

# Ergebnis H674: Die gewichtete Ring-Zählung selektiert kein k*, das β_sym liefert

**27.12.2026. Vorab-Notiz `Vorab_H674_Gewichtete_H666_Bedingung.md` (Commit 4b419fe9, vor der Rechnung). Skript `k949_op1_gewichtet_h666.py` (mpmath 40 + numpy), Ausgabe `k949_out.txt` + `k949_daten.json`; unabhängige Gegenprobe `k949b_gegenprobe.py` (float + eigene Bisektion, feine Gitter; Wolfram Engine nicht aktiviert, dokumentiert), `k949b_out.txt`; `vergleich.json` 8/8 in Toleranz. Status: H674a/b nach Wortlaut — Urteil: **widerlegt** (kein β(k*) innerhalb ±5e-8 von β_sym; gewichtete Wurzeln generisch; OP1 bleibt global offen).**

## Kontrollen

- K0: volle ungewichtete Kontrolle reproduziert H667 — min|k*−n| = 0,00615547582 (H667: 6,1555e-3), min|F(4)| = 0,1239091544 (H667: 0,124); Gegenprobe findet exakt 56 Wurzeln wie H667 (Hauptlauf 60, bracket-bedingte Zählung — dokumentiert).
- Gegenprobe: 8/8 in Toleranz (n_full_roots=56, min_dist_full, min_F4, H674a_hits, best_absdiff, K2_hits exakt; min_dist_weighted grid-abhängig 0,0563 vs 0,1376, beide >> 1e-8).
- Frame: Zählregeln (Matrix 2.2, belegt); Zählgleichungen frame-invariant, Readout β(k) in M. Übersetzung ändert das Urteil nicht.

## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| H674a | 0 Treffer; nächster β(k*) = 0,6372168 (A3_g1_P, s=−1, k*=3,4984), \|d\| = 8,78e-2 | ≤ 5e-8 | nicht erfüllt |
| H674b | 10 gewichtete Wurzeln (Casimir w(n)=n+1 auf A2, Z/N0 × γ T/M/P × s=±1), min \|k*−n\| = 0,0563 | > 1e-8 | erfüllt — generisch |
| K1 MC | 0/384 gestörte Wurzeln mit \|k*−n\| < 1e-8 (Saat 674, N=64, δ∈[−1e-3;1e-3]) | 0 | erfüllt |
| K2 Zufall | 0 Treffer von 32 β(k*) × 17 Register-Werten, erwartet ~7,7e-6 | Bericht | keiner |

Python PASS (K0, K1), H674a_hits=0.

## Warum es nicht trägt / was es leistet

Die Casimir-gewichtete Ring-Zählung (w(n) = n+1 auf A2) hat 10 Wurzeln in (0,5; 12], alle mindestens 0,056 von einer ganzen Zahl entfernt — die H666-Abschlussbedingung (kein exaktes Nullwerden fast überall) gilt also auch für die gewichtete Familie, und unter Störungen bleibt der Anteil exakten Nullwerdens 0 (0/384, konsistent mit H666/H667). Aber kein k* liefert über die Wandkette-Leiter β(k) = 2/(k+τ₀/2π) einen Wert auch nur in die Nähe von β_sym: nächster Abstand 8,8e-2 (~1,8 Mio × die Rundung). Die gewichtete Variante selektiert nichts.

## Lesart

OP1 bleibt global offen (gewichtete H666-Bedingung selektiert kein k*; Hopf-Kette H672 und Kaskaden-Attraktor H671 ebenfalls nicht); lokal geschlossen im erklärten Rahmen (v5-r184). S2/Z1 bleiben gesetzt. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert. OP1–OP5, C5 und C6/T2 bleiben offen; kein OP wird als geschlossen dargestellt.
