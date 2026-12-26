# H663 (k938): Enden mit j_T = 0 und D_T ≤ 0 — keine positive tangentiale Familie

Komplementär zu Satz 7 (H662, v5-r177): H659 Punkt 4 „Weiter offen“. Frage: Existiert bei j_T = 0, D_T ≤ 0 eine
Lösung mit J = a·τ^{4/(q+2)} > 0? Wahl des Autors vom 26.12.2026 („weiter“).

**Urteil (26.12.2026):** **trägt** (teilweise blind). Bei D_T = −4 (n=2, C=σ_z, M=+σ_x, u_T=(1,1)/√2) bleibt J ≤ 0
(Maschinennull −2,2e-17, tieferes τ wegen σ→0-Singularität nicht integrierbar) und im ξ-System kollabiert y
(s=0: y(ξ_max) ≈ 0,01–0,02 für a0 = 0,5/1/2); Kontrolle D_T = +4 reproduziert Satz 7 (J > 0, α_fit = 1,644/1,323/1,083,
y → a_pred). D_T > 0 ist die Existenzschwelle. OP5 bleibt offen, Seed-Liste gleich (6/1/8), Register v5.16.0
unverändert.

## Dateien

- `Vorab_H663_DT_le0.md`: Vorab-Notiz (Commit 85bf1784, vor jeder Rechnung).
- `Ergebnis_H663_DT_le0.md`: Ergebnis-Notiz.
- `k938_dt_le0.py`, `k938_out.txt`, `k938b_out.txt`, `k938_daten.json`: Rechnung (zweiter unabhängiger Lauf als Kontrolle).
- `vergleich.json`: Wertevergleich der beiden Läufe (2 Paare, PASS).
- `qam/`: QAM-Akte (htest_record, H663).

Der Rundentext steht in `../v5_r178_dt_le0_h663/rounds/v5_r178_round.tex` (Runde v5-r178). Modelle: `llm/Modell-Einsatz.md`.
