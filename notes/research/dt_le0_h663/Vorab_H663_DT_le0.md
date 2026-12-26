# Vorab H663: Enden mit j_T = 0 und D_T ≤ 0 — gibt es dort eine tangentiale Familie?

**26.12.2026, vor jeder Rechnung.** Autor-Wahl „weiter“ nach v5-r177 (Satz 7 belegt): nächster offener Punkt aus
`../sperre_luecken_h659/Beweis_H659.md` Punkt 4 „Weiter offen“, erster Teil: *Enden mit j_T = 0 und D_T ≤ 0*.
Satz 7 (H662, v5-r177) belegt die tangentiale Familie J = a·τ^α, α = 4/(q+2) > 1 nur für D_T > 0. Die Satz-7-Formel
`a^{q+2} = q T^q γ² Tr ρ² D_T / (2μ α(α−1))` hat für D_T ≤ 0 keine positive reelle Amplitude — Vorhersage (blind in den
Zahlen): für D_T ≤ 0 existiert keine Lösung mit J = a τ^α > 0; J bleibt ≤ 0 oder ohne dieses Potenzverhalten.

## Setup
System (S): T = 1, λ = ½, μ = 1, γ = 1, κ = 1; i u̇ = [M + γH + gC]u, Ḣ = P/(μσ^q), Ṗ = −2λσH − γρ_u, σ = J/t.
n = 2, C = σ_z, u_T = (1,1)/√2 (damit J(u_T) = 0, j_T = 0), H_T = 0. Zwei Fälle: M = −σ_x → D_T = +4 (Kontrolle, Satz 7);
M = +σ_x → D_T = −4 (Testfall). q = 1 + 2s/3, s ∈ {−1, 0, +1}; α = 4/(q+2) = 12/7, 4/3, 12/11; ξ-Regularisierung
τ = ξ^N, N = 7, 3, 11; P = τR, J = τ^α y, z = −j/τ^{α−1}.

## Hypothesen und Kriterien
- **H663a (ξ-System, D_T = −4, blind):** Start u_T, H_T, R = γρ, y = a0, z = αa0 mit a0 ∈ {0.5, 1, 2}, ξ-Lauf von
  1e-3 bis ξ_max = 0.05^{1/N}. Kriterium: y weicht am kleinsten echten Punkt (0.2·ξ_max) um rel. > 1e-2 von a0 ab
  (Kollaps oder Wachstum — kein stabiler positiver Fixpunkt). **Kontrolle D_T = +4:** y nähert a_pred (bekannt aus
  H662, rel. < 1e-2 für s = 0/+1).
- **H663b ((S)-Lauf vorwärts ab τ₀ = 0.02, D_T = −4, blind):** Start u_T, H_T, P = τ₀γρ, (S) in t vorwärts bis
  τ = 1e-4. Kriterium: J(t) ist **nicht** positiv mit Potenz α_fit = 4/(q+2): entweder J ≤ 0 für alle τ < 1e-2, oder
  (falls ein J > 0-Zweig existiert) |α_fit − 4/(q+2)| > 1e-2 im log-log-Fit. **Kontrolle D_T = +4:** J > 0 und
  α_fit ≈ 4/(q+2) (H662d: (S) folgt der ξ-Lösung ≤ 2,0e-4).
- **H663c (Rest, wie H662c):** auf der ξ-Lösung Rest |S_rhs + dZ_tau| mit konsistentem σ = J(u)/t < 1e-6.
- **Kontrolle:** mpmath (30 Stellen) für das ξ-System, s = 0, D_T = −4, a0 = 1, ξ = 1e-3 … 0.05, y(ξ) vergleichen;
  Wolfram-MCP-Status protokollieren (Engine nicht aktiviert, WA-API ohne NDSolve).

## Urteil (vorab)
- **trägt:** H663a und H663b erfüllt (D_T ≤ 0 liefert keine positive tangentiale Familie), Kontrolle steht.
  **widerlegt:** bei D_T = −4 ein J > 0-Zweig mit |α_fit − 4/(q+2)| ≤ 1e-2 (a oder b verletzt). Sonst nicht entschieden.

## Folge, vorab festgelegt
Bestätigt die Satz-7-Formel das Vorzeichen von D_T als Existenzschwelle (D_T > 0 nötig). OP5 bleibt offen; Seed-Liste
(6/1/8) und Register v5.16.0 unverändert; H659/H662-Urteile bleiben (append-only). QAM-Akte H663 via htest_record mit
vergleich.json (k938_out vs k938b_out mpmath).

## Frame und Werkzeuge
Sonden-Raum des OP5-Vergleichslaufs, t = Eigenzeit X⁰; keine Frame-Übersetzung. Werkzeuge: Python 3.12, numpy,
eigener DOP853 mit wall-Check (Wiederverwendung der SysS7-Klasse aus k937 per Import), mpmath 30 Stellen;
Wolfram-MCP-Status protokolliert.

## Seed-Liste
Kein Eintrag kann fallen.
