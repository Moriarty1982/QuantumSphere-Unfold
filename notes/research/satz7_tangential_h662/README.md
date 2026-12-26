# H662 (k937): Satz 7 aus H659 — tangentiale Ausnahmefamilie J = a·τ^α numerisch belegt?

Satz 7 der Skizze in `../sperre_luecken_h659/Beweis_H659.md` (Punkt 3): Ist die tangentiale Ausnahmefamilie
J = a·τ^{4/(q+2)}, a^{q+2} = qT^qγ²Trρ²D_T/(2μα(α−1)), mit j_T = 0, D_T > 0 numerisch realisiert (H→H_T, P/τ→γρ)?
Wahl des Autors vom 26.12.2026 („weiter mit satz 7").

**Urteil (26.12.2026):** **trägt** (a für s=0/+1 direkt < 1e-2, s=−1 extrapoliert mit β≈1,9; b Konvergenz mit
positivem Exponenten in allen 18 Fällen; c Rest 0…5,7e-14; d beste Werte 1,1e-11 / 2,0e-4 / 1,3e-5; mpmath 30 Stellen
unabhängig konsistent bis 5,6e-9). Teilweise blind (blind: partial). OP5 bleibt offen, Seed-Liste unverändert.

## Dateien

- `Vorab_H662_Satz7.md`: Vorab-Notiz (Commit 784daa6f) + datierter Nachtrag (803f6899, Rest-Definition, d2-Vergleich, α-Fit-Leitwert).
- `Ergebnis_H662_Satz7.md`: Ergebnis-Notiz.
- `k937_satz7.py`, `k937_out.txt`, `k937_out_cd2.txt`, `k937_all_run.txt`, `k937_daten.json`: Rechnung (eigener DOP853 mit wall-Check; Modi all/cd/cd2/mp).
- `k937b_out.txt`: mpmath-Referenz (30 Stellen).
- `vergleich.json`: Wertevergleich numpy gegen mpmath (Paare mp_a_pred, mp_y_ximax).
- `qam/`: QAM-Akte (htest_record, H662).

Der Rundentext steht in `../v5_r177_satz7_h662/rounds/v5_r177_round.tex` (Runde v5-r177). Modelle: `llm/Modell-Einsatz.md`.
