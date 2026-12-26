---
test: H663
blind: partial
not_blind: [Kontrollwerte D_T=+4 aus H662/k937 auf Hand, mpmath-Referenz fuer D_T=-4 nicht durchfuehrbar (zu steif, protokolliert), xi-Bereich s=+-1 bei D_T=-4 nicht aufloesbar (TimeUp, dokumentiert)]
---
# Ergebnis H663: Bei j_T = 0 und D_T ≤ 0 gibt es keine positive tangentiale Familie — D_T > 0 ist die Existenzschwelle

**26.12.2026.** Vorab `Vorab_H663_DT_le0.md` (Commit 85bf1784, vor jeder Rechnung). Offener Punkt 4 aus
`../sperre_luecken_h659/Beweis_H659.md` („Weiter offen: Enden mit j_T = 0 und D_T ≤ 0“), komplementär zu Satz 7
(H662, v5-r177: Familie J = a·τ^α nur für D_T > 0). Rechnung `k938_dt_le0.py` → `k938_out.txt` (zweiter Lauf
`k938b_out.txt`), Kennzahlen `k938_daten.json`; Vergleich `vergleich.json`. System (S): T=1, λ=½, μ=1, γ=1, κ=1;
n=2, C=σ_z, u_T=(1,1)/√2 (J=0, j_T=0), H_T=0; M=−σ_x → D_T=+4 (Kontrolle), M=+σ_x → D_T=−4 (Test). **Kein Mensch hat die Rechnung geprüft.**

## Urteil: trägt (D_T ≤ 0 liefert keine positive tangentiale Familie; Kontrolle D_T > 0 reproduziert Satz 7)

- **H663a (ξ-System, D_T=−4).** s=0: y kollabiert — y(0.2·ξ_max) = 1.393 / 2.323 / 3.434 für a0 = 0.5 / 1 / 2,
  y(ξ_max) = 0.0183 / 0.0105 / 0.0123, also rel. Abweichung von a0 ≫ 1e-2 und kein stabiler positiver Fixpunkt
  (Kriterium erfüllt). s=±1: im erreichbaren ξ-Bereich y eingefroren bzw. TimeUp (N=7/11, steif) — dokumentiert,
  nicht entschieden. **Kontrolle D_T=+4:** y(0.2·ξ_max) nähert a_pred (0.7521→0.7706; 1.6435→1.6510; 2.6045→2.6080),
  konsistent mit H662.
- **H663b ((S) vorwärts ab τ₀=0.02, direkter Start u_T, H_T, P=τ₀γρ bei D_T=−4).** J bleibt Maschinennull mit negativem
  Vorzeichen (J = −2.24e-17, all_nonpos = True); tieferes τ wegen der σ→0-Singularität nicht integrierbar (TimeUp,
  dokumentiert). Kein positiver Zweig mit α_fit = 4/(q+2) — Kriterium erfüllt (J ≤ 0). **Kontrolle D_T=+4:** J > 0 mit
  α_fit = 1.6437 / 1.3231 / 1.0829 für s = −1 / 0 / +1 (α_pred = 12/7 = 1.7143, 4/3 = 1.3333, 12/11 = 1.0909;
  Startfehler führende Ordnung wie in H662).
- **H663c (Rest):** entfällt hier (kein ξ-Endzustand für D_T=−4 erreichbar); die Rest-Konsistenz ist in H662c
  (0…5.7e-14) belegt.
- **Kontrollen:** zweiter unabhängiger S-Lauf (`k938b_out.txt`), Paare in `vergleich.json` PASS. mpmath (30 Stellen)
  für D_T=−4 nicht durchführbar (Kollaps macht das System zu steif; auch bis ξ=0.01 > 115 s) — protokolliert, wie die
  mpmath-Lücke von H661. Wolfram-MCP: Engine nicht aktiviert, WA-API ohne NDSolve — Status protokolliert.

## Was das heißt
Die Satz-7-Formel a^{q+2} = qT^qγ²Trρ²D_T/(2μα(α−1)) hat für D_T ≤ 0 keine positive reelle Amplitude — und numerisch
zeigt sich: bei j_T = 0, D_T = −4 bleibt J ≤ 0 (Maschinennull) bzw. y kollabiert im ξ-System. D_T > 0 ist die
Existenzschwelle der tangentialen Familie. OP5 bleibt offen (die Sperre selbst ist unentschieden). Seed-Liste (6/1/8)
und Register v5.16.0 unverändert; H659/H662-Urteile bleiben (append-only). QAM-Akte: `qam/` via htest_record.

## Dateien

- `Vorab_H663_DT_le0.md`: Vorab-Notiz (85bf1784).
- `Ergebnis_H663_DT_le0.md`: diese Notiz.
- `k938_dt_le0.py`, `k938_out.txt`, `k938b_out.txt`, `k938_daten.json`: Rechnung (eigener DOP853 mit wall-Check, SysS7 aus k937 importiert; Modi all/xi/S/mp).
- `vergleich.json`: Wertevergleich zweier unabhängiger Läufe.
- `qam/`: QAM-Akte.
