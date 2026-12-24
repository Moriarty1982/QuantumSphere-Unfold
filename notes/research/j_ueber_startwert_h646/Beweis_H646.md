# Beweis zu H646: Identität, Energie und gleichmäßige Schranke für die Rückwirkung

24.12.2026. Verfasst von Claude Fable 5.2. Kein Mensch hat den Beweis geprüft.

## Voraussetzungen
- u(t) ∈ ℂ^{n×k}; M₀, C ∈ ℂ^{n×n} hermitesch; λ > 0; f ∈ C¹([t₀, ∞)), f > 0.
- J(u) = Tr u†Cu, m(u) = Tr u†M₀u, N² = Tr u†u (alle reell).
- Gleichung (G): i u′ = [M₀ + g·C] u mit g = f(t)/(λJ(u)), Anfangswert mit J₀ = J(u(t₀)) > 0.
- ‖·‖ ist die Operatornorm. Für hermitesches A gilt |Tr u†Au| ≤ ‖A‖·N².

## Satz
(1) Solange die Lösung existiert (J > 0), ist N² erhalten und
  d ln J/dt = −(λ/f) · dm/dt.
(2) E = m + (f/λ) ln J erfüllt E′ = (f′/λ) ln J.
(3) ln J(t) − ln J₀ = −λ [ (m(t) − m₀)/f(t) + ∫_{t₀}^{t} (m(s) − m₀) f′(s)/f(s)² ds ].
(4) Ist f monoton wachsend, so gilt |ln J(t) − ln J₀| ≤ 2λ‖M₀‖N²/f(t₀) für alle t, die Lösung existiert auf [t₀, ∞), und J₀e^{−Λ} ≤ J(t) ≤ J₀e^{Λ} mit Λ = 2λ‖M₀‖N²/f(t₀).
  Für beliebiges f ∈ C¹, f > 0: |ln J(t) − ln J₀| ≤ 2λ‖M₀‖N² [ 1/f(t) + ∫_{t₀}^{t} |f′|/f² ds ], und die Lösung existiert auf [t₀, ∞).
(5) J(t) ≥ J₀ ⇔ ∫_{t₀}^{t} m′(s)/f(s) ds ≤ 0. Für konstantes f: J(t) ≥ J₀ ⇔ m(t) ≤ m₀.
(6) Für g = f/(λJ^p) mit p ≠ 1 gilt J^{−p}J′ = −(λ/f)m′ und für monoton wachsendes f: |J(t)^{1−p} − J₀^{1−p}| ≤ |1 − p|·2λ‖M₀‖N²/f(t₀), solange J > 0.

## Beweis
**0. Lokale Lösung, Norm.** Auf {J(u) > 0} ist die rechte Seite stetig in t und C¹ in u, also lokal Lipschitz; es gibt eine eindeutige maximale Lösung auf [t₀, T). H(t) = M₀ + g(t)C ist hermitesch (g reell), also (Tr u†u)′ = Tr(i u†H u − i u†H u) = 0.

**1.** Für hermitesches A: (Tr u†Au)′ = Tr( (u′)†Au + u†Au′ ) = Tr( i u†HAu − i u†AHu ) = i Tr u†[H, A]u.
Mit A = C: [H, C] = [M₀, C], also J′ = i Tr u†[M₀, C]u.
Mit A = M₀: [H, M₀] = g[C, M₀], also m′ = i g Tr u†[C, M₀]u = −g J′ = −(f/(λJ)) J′.
Division durch f/λ > 0: J′/J = −(λ/f) m′.

**2.** E′ = m′ + (f′/λ) ln J + (f/λ) J′/J = m′ + (f′/λ) ln J − m′ = (f′/λ) ln J.

**3.** Aus (1): ln J(t) − ln J₀ = −λ ∫_{t₀}^{t} m′(s)/f(s) ds. Partielle Integration mit der Stammfunktion m − m₀ von m′ (m ist C¹ auf [t₀, T)):
∫ m′/f ds = [ (m − m₀)/f ]_{t₀}^{t} + ∫ (m − m₀) f′/f² ds = (m(t) − m₀)/f(t) + ∫_{t₀}^{t} (m − m₀) f′/f² ds.

**4.** |m(s) − m₀| ≤ 2‖M₀‖N². Also |ln J(t) − ln J₀| ≤ 2λ‖M₀‖N² [ 1/f(t) + ∫_{t₀}^{t} |f′|/f² ds ]. Für monoton wachsendes f ist ∫ |f′|/f² = 1/f(t₀) − 1/f(t), die Klammer also 1/f(t₀).
Existenz für alle Zeiten: Angenommen T < ∞. Auf [t₀, T) ist die Klammer durch K = 1/min_{[t₀,T]} f + ∫_{t₀}^{T} |f′|/f² < ∞ beschränkt (f stetig und positiv auf dem kompakten [t₀, T]), also J ≥ J₀e^{−2λ‖M₀‖N²K} =: J_* > 0 auf [t₀, T). Dann ist g ≤ max f/(λJ_*) beschränkt, ‖u′‖ beschränkt, u(t) hat für t → T einen Grenzwert u_T mit J(u_T) ≥ J_* > 0, und die Lösung lässt sich über T hinaus fortsetzen. Widerspruch zur Maximalität. Also T = ∞.

**5.** Aus (1): ln J(t) − ln J₀ = −λ ∫ m′/f, und λ > 0. Für konstantes f = f₀: ∫ m′/f₀ = (m(t) − m₀)/f₀.

**6.** Wie in Schritt 1 mit g = f/(λJ^p): m′ = −g J′, also J^{−p}J′ = −(λ/f)m′. Für p ≠ 1 ist J^{−p}J′ = (J^{1−p})′/(1 − p). Integration und Abschätzung wie in 3 und 4.

## Bemerkungen
- Die Gleichung (G) ist der Hamilton-Fluss i u′ = ∂E/∂u† des Funktionals E(u, t) = Tr u†M₀u + (f(t)/λ) ln Tr u†Cu; der Beweis braucht diese Lesart nicht.
- Vergleich mit H645: dort |ln J − ln J₀| ≤ λκ[2/t₀ + 2 ln(t/t₀)] mit κ/N² = 3,3928. Hier für den Lauf (f = t, t₀ = ½, ‖M₀‖ = 1, N² = 2): |ln J − ln J₀| ≤ 8λ, ohne ln t. Der Satz aus H645 bleibt richtig; dieser ist kürzer und schärfer und braucht die Zerlegung nach Eigenwertdifferenzen von C nicht.
- Auch diese Schranke ist grob: mit λ = t₀⁴/J₀ ist 8λ = 1/(2J₀).
- (5) ist eine Umformung, keine Erklärung, warum J im Lauf nie unter J₀ fällt.
