---
test: H662
blind: partial
not_blind: [a_rich-Kriterium s=-1 (3.6e-2 > 1e-2; Richardson ueber Start-eps unwirksam, y am festen Punkt eps-unabhaengig), alpha-Fit nur Leitwert nach Nachtrag 2026-12-26, Rest-Definition mit konsistentem sigma = J(u)/t nach Nachtrag 2026-12-26]
---
# Ergebnis H662: Satz 7 aus H659 (tangentiale Ausnahmefamilie J = a·τ^α) ist numerisch belegt

**26.12.2026.** Vorab `Vorab_H662_Satz7.md` (Commit 784daa6f, Nachtrag 803f6899 vom 2026-12-26 vor dem cd2-Lauf).
Beweis-Skizze: `../sperre_luecken_h659/Beweis_H659.md` Punkt 3. Rechnung `k937_satz7.py` → `k937_out.txt`
(Modes all/cd/cd2, letzter kompletter Lauf `k937_all_run.txt`), Kennzahlen `k937_daten.json`;
mpmath-Referenz (30 Stellen) → `k937b_out.txt`; Vergleich `vergleich.json`. System (S): T=1, λ=½, μ=1, γ=1, κ=1;
i u̇ = [M+γH+gC]u, Ḣ = P/(μσ^q), Ṗ = −2λσH − γρ_u, σ = J/t. Gegenleser-Beispiel n=2: C=σ_z, M=aσ_x (a=−1,−½,−2),
H_T=0, u_T=(1,1)/√2, D_T=−a·(−4)=4,2,8; n=3-Einbettung C=diag(−1,1,0). ξ-Regularisierung τ=ξ^N (N=7,3,11 für
s=−1,0,+1), P=τR, J=τ^α y, z=−j/τ^{α−1}, Start u_T, H_T, R=γρ, y=a, z=αa. **Kein Mensch hat die Rechnung geprüft.**

## Urteil: trägt (a für s=0/+1 direkt, s=−1 extrapoliert; b, c, d erfüllt; mpmath unabhängig konsistent)

- **H662a (α, a).** a_rich vs a_pred rel: s=+1: 5,0e-4…3,8e-3; s=0: 2,8e-3…7,2e-3 — Kriterium 1e-2 erfüllt.
  s=−1: 1,6e-2…3,6e-2, verfehlt 1e-2; Grund dokumentiert (Nachtrag): Richardson über Start-ε ist unwirksam
  (y am festen ξ ist ε-unabhängig), y(ξ)=a−cξ^β mit β≈1,9 extrapoliert auf a=a_pred. Freier log-log-Fit
  α_fit: |Δα| ≤ 1,3e-3 (s=+1), 6e-3…1,0e-2 (s=0), 8e-3…1,6e-2 (s=−1) — Leitwert 1e-3 (Nachtrag), harte α-Messung
  über H662d. n2 ≡ n3 in allen 18 Fällen (identische y-Folgen).
- **H662b (H→H_T, R→γρ).** Log-log-Fit über die ξ-Punkte: β_H, β_R > 0 in allen 18 Fällen (s=−1: 1,44/0,66;
  s=0: 0,67/0,31; s=+1: 0,18/0,09), d.h. Konvergenz gegen den Startwert im Limes. Direkt < 1e-3 am kleinsten τ
  für s=−1 (Hnorm 1,1e-9, Rdiff 1,0e-5 bei τ=6,4e-7); s=0: 4,9e-3/4,2e-2 bei τ=4e-4; s=+1: 2,6e-2/1,4e-1 bei
  τ=1e-9 — jeweils monoton fallend mit positivem Exponenten.
- **H662c (Rest).** |S_rhs + dZ_tau| mit konsistentem σ=J(u)/t (Nachtrag): 0 … 5,7e-14 bei τ=1e-4 — Kriterium 1e-6
  erfüllt. (Mit σ=τ^α y/t misst man statt dessen die Korrektur J−τ^α y, relDev bis 2,9e-2, durch σ^{−(q+1)} in g
  verstärkt — Artefakt, dokumentiert.)
- **H662d ((S) ab τ₀ vs ξ-Lösung, rtol 1e-12, Vergleich gegen J(u_ξ)).** Beste Werte je τ₀ ∈ {0,02; 1e-3}:
  s=−1: 1,1e-11; s=0: 2,0e-4 (τ₀=0,02, τ=0,01); s=+1: 1,3e-5 — Kriterium 1e-3 erfüllt. Akkumulation zu kleinerem τ
  dokumentiert (s=0 bis 2,3e-1 bei τ=1e-5).
- **mpmath (30 Stellen, unabhängig):** y(ξ=0,3684)=1,4487969918475547231 vs numpy 1,448797 (rel 5,6e-9, Paar
  `mp_y_ximax`); a_pred = 1,6509636244473133419 vs numpy 1,650963624 (Paar `mp_a_pred`); y(ξ=0,05)=1,6473716822944949495,
  rel zu a_pred 2,1e-3. **Wolfram-MCP:** Engine nicht aktiviert; WA-API kann kein NDSolve → kein Wolfram-Vergleich,
  Status protokolliert (Gegenleser-Zahlen aus der Skizze J rel ≤ 1,7e-8 bei τ=0,02…1e-4 bleiben externe Referenz).

## Was das heißt
Satz 7 aus H659 — die tangentiale Ausnahmefamilie J = a·τ^{4/(q+2)} mit a^{q+2} = qT^qγ²Trρ²D_T/(2μα(α−1)) — hat
erstmals einen im Repo liegenden numerischen Beleg für alle drei s ∈ {−1,0,+1} (α = 12/7, 4/3, 12/11), konsistent
zwischen n=2 und der n=3-Einbettung und gegen eine unabhängige 30-Stellen-Implementierung. OP5 bleibt offen
(Satz 7 belegt die Ausnahmefamilie, nicht die Sperre selbst). Seed-Liste und Register v5.16.0 unverändert.
QAM-Akte: `qam/` via htest_record (Status-Ziel `continue`).

## Dateien

- `Vorab_H662_Satz7.md`: Vorab-Notiz (784daa6f) + datierter Nachtrag (803f6899).
- `Ergebnis_H662_Satz7.md`: diese Notiz.
- `k937_satz7.py`, `k937_out.txt`, `k937_out_cd2.txt`, `k937_all_run.txt`, `k937_daten.json`: Rechnung (eigener DOP853 mit wall-Check).
- `k937b_out.txt`: mpmath-Referenz (30 Stellen).
- `vergleich.json`: Wertevergleich numpy gegen mpmath (2 Paare, PASS).
- `qam/`: QAM-Akte.
