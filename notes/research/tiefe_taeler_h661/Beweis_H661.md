# Beweis zu H661: Satz 8 (Schranke aus der Bilanz)

Stand 25.12.2026, geschrieben nach der Vorab-Notiz (Commit 8657a26), vor dem Gegenlesen und vor jeder Rechnung.
System (S), Bezeichnungen und Satz 1: `../sperre_kinetik_satz_h654/Beweis_H654.md`. μ > 0, λ_H ≥ 0, κ > 0, γ reell, q > 0.

## Satz 8
Die Lösung von (S) existiere auf [t_a, t_b] (t_a > 0) mit J > 0. Für t ∈ [t_a, t_b] sei
h*(t) := max_{[t_a, t]} h und E*(t) := K(t_a) + V(t_a) + J(t_a)/(κt_a³) + 2N²(‖M‖ + |γ|h*(t)).
Dann gilt für alle t ∈ [t_a, t_b]:
  (8a) K(t) ≤ E*(t)·(t/t_a)^q,
  (8b) falls p(t) > 0: J(t) ≥ t_a·[p(t)²/(2μE*(t))]^{1/q}.

**Beweis.**
**1.** Sei G := K + V + J/(κt³) = 𝓗 − E_u. Wegen J > 0 ist σ > 0, also K ≥ 0, V ≥ 0, J/(κt³) > 0 und K ≤ G.
**2.** Nach Satz 1 ist 𝓗′ = −3J/(κt⁴) + (qK − V)/t ≤ qK/t. Also 𝓗(t) ≤ 𝓗(t_a) + ∫_{t_a}^{t} (qK/s) ds.
**3.** |E_u| = |Tr u†(M + γH)u| ≤ N²(‖M‖ + |γ|‖H‖) ≤ N²(‖M‖ + |γ|h). Für t_a ≤ t ist daher
E_u(t_a) − E_u(t) ≤ 2N²(‖M‖ + |γ|h*(t)).
**4.** K(t) ≤ G(t) = 𝓗(t) − E_u(t) ≤ G(t_a) + E_u(t_a) − E_u(t) + ∫ (qK/s) ds ≤ E*(t) + ∫_{t_a}^{t} (qK(s)/s) ds.
**5.** E* ist stetig und nicht fallend, K stetig und ≥ 0. Grönwall für nicht fallendes Störglied:
K(t) ≤ E*(t) exp(∫_{t_a}^{t} q/s ds) = E*(t)(t/t_a)^q. Das ist (8a).
**6.** σ^q = p²/(2μK) ≥ p² t_a^q/(2μE* t^q), also σ ≥ (t_a/t)[p²/(2μE*)]^{1/q} und J = tσ ≥ t_a[p²/(2μE*)]^{1/q}. ∎

## Bemerkungen
- (8b) enthält ∫ dt/p nicht mehr; dafür steht h*(t), das aus dem Lauf abgelesen wird. Satz 8 ist eine Schranke im
  Nachhinein und schließt für sich allein J → 0 nicht aus (h* könnte wachsen, p könnte verschwinden).
- Schärfer, aber unhandlicher: in Schritt 4 kann E_u(t_a) − E_u(t) stehen bleiben.
- Mit t_a = t₀ und P(t₀) = 0 ist K(t_a) = 0.
