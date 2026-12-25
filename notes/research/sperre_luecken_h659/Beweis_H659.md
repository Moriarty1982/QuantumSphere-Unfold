# Beweis zu H659: Sätze 5 und 6 (wo J null erreichen kann)

Stand 25.12.2026, geschrieben nach der Vorab-Notiz (Commit 1b93d67), vor dem Gegenlesen und vor jeder Rechnung.
System (S), System (R), Bezeichnungen und Sätze 1 bis 4: `../sperre_kinetik_satz_h654/Beweis_H654.md`.
Zusätzlich: τ′ := T* − t, σ_max := ‖C‖N²/t₀, A := M + γH (also j = i Tr u†[A, C]u und |j| ≤ 2‖A‖‖C‖N²).
Durchweg μ > 0, λ_H ≥ 0, κ > 0, γ reell, q > 0, und [t₀, T*) mit T* < ∞ ist das maximale Existenzintervall einer Lösung
von (S) im Gebiet J > 0. Nach Satz 3 ist dann lim inf J = 0 und lim inf p = 0 für t → T*.

## Satz 5 (beschränktes H)
Sei h ≤ h̄ auf [t₁, T*). Dann gilt für t₁ ≤ t < T*: p(t) ≤ L_Pτ′ und J(t) ≤ L_Jτ′ mit
L_P = 2λ_Hσ_max h̄ + |γ|N², L_J = 2‖C‖N²(‖M‖ + |γ|h̄). Insbesondere P → 0 und J → 0 für t → T*.

**Beweis.** ‖Ṗ‖_F ≤ 2λ_Hσh + |γ|‖ρ_u‖_F ≤ L_P. P ist auf [t₁, T*) gleichmäßig Lipschitz, hat einen Grenzwert, und der ist
wegen lim inf p = 0 gleich null; also p(t) = ‖P(t) − P(T*)‖_F ≤ L_Pτ′. Ebenso |J̇| = |j| ≤ 2‖A‖‖C‖N² ≤ L_J, J hat einen
Grenzwert, der wegen lim inf J = 0 null ist, und J(t) ≤ L_Jτ′. ∎

## Satz 6 (transversale Nullstellen sind genau die Familie)
Sei q ∈ {1/3, 1, 5/3}, und es gebe c > 0 und t₁ < T* mit J(t) ≥ cτ′ auf [t₁, T*). Für q ≥ 1 sei zusätzlich h auf
[t₁, T*) beschränkt. Dann:
(6a) h und p sind auf [t₁, T*) beschränkt (für q = 1/3 ohne Zusatzannahme);
(6b) u_T := lim u und H_T := lim H existieren, J(u_T) = 0, P → 0, und j_T := i Tr u_T†[M + γH_T, C]u_T ≤ −c < 0;
(6c) es gibt ε > 0, so dass die Lösung auf (T* − ε³, T*) mit der analytischen Lösung aus Satz 4 zu den Daten
     (T*, u_T, H_T) übereinstimmt.

**Beweis.**
**1. (6a) für q < 1.** σ = J/t ≥ cτ′/T*, also ‖Ḣ‖_F = p/(μσ^q) ≤ C₁ p τ′^{−q} mit C₁ = (T*/c)^q/μ. Ferner
‖Ṗ‖_F ≤ 2λ_Hσ_max h + |γ|N². Für w = h + p (lokal Lipschitz) folgt
w(t) ≤ w(t₁) + ∫_{t₁}^{t} [(2λ_Hσ_max + C₁τ′^{−q}) w + |γ|N²] ds. Der Faktor ist wegen q < 1 über [t₁, T*) integrierbar;
nach Grönwall ist w beschränkt. Für q ≥ 1 ist h nach Voraussetzung beschränkt, und p dann nach Satz 5.
**2. Raten.** Mit h ≤ h̄ gibt Satz 5: p ≤ L_Pτ′, J ≤ L_Jτ′, P → 0. Mit σ ≥ cτ′/T*:
‖Ḣ‖_F = p/(μσ^q) ≤ C₂τ′^{1−q}, K/σ = p²/(2μσ^{q+1}) ≤ C₃τ′^{1−q}. Wegen q < 2 sind beide über [t₁, T*) integrierbar.
**3. (6b).** H ist damit von beschränkter Variation und hat einen Grenzwert H_T. |g| ≤ 1/(κt₁³) + qC₃τ′^{1−q}/t₁ +
λ_Hh̄²/t₁ ist integrierbar, also auch ‖u̇‖_F ≤ (‖A‖ + |g|‖C‖)N; u hat einen Grenzwert u_T. J(u_T) = lim J = 0. j ist
stetig in (u, H), also j(t) → j_T, und aus J(t) = −∫_{t}^{T*} j ds folgt J/τ′ → −j_T; wegen J ≥ cτ′ ist j_T ≤ −c.
**4. Die Kurve in den Variablen von (R).** Für t₁ ≤ t < T* sei x = −τ′^{1/3} < 0 (also t = T* + x³),
s := σ/(t − T*) = −J/(tτ′), R := P/(t − T*) = −P/τ′. Dann s → j_T/T* =: s₀ < 0. Aus P(t) = −∫_{t}^{T*} Ṗ ds =
∫_{t}^{T*} (2λ_HσH + γρ_u) ds folgt R = −(1/τ′)∫_{t}^{T*} (2λ_HσH + γρ_u) ds → −γρ_{u_T} =: R₀, weil σH → 0 und ρ_u → ρ_{u_T}.
Y = (u, H, s, R) setzt sich also stetig nach x = 0 fort mit Y(0) = Y₀ = (u_T, H_T, s₀, R₀). Für x < 0 löst Y das System
(R) mit T = T*: das ist die Rechnung aus Satz 4, Schritt 4, rückwärts gelesen (dort ist für x ≠ 0 gezeigt, dass (R) mit
σ = x³s, P = x³R und (S) gleichwertig sind; die s-Gleichung ist J̇ = j für J = t x³ s, die R-Gleichung ist die
Ṗ-Gleichung für P = x³R; hier ist σ > 0, x < 0, s < 0).
**5. Eindeutigkeit stetiger Lösungen von (R).** Seien Y und Ỹ zwei Lösungen von (R) auf [−ε, 0), beide stetig nach
x = 0 fortsetzbar mit demselben Wert Y₀, s₀ ≠ 0. Schreibe (R) als
u′ = f_u(x, Y), H′ = f_H(x, Y), x s′ + 3s = φ(x, Y), x R′ + 3R = ψ(x, Y),
φ = 3j(u, H)/t − 3x³s/t, ψ = −3γρ_u − 6λ_Hx³sH.
Wähle eine Umgebung U von Y₀ mit |s| ≥ |s₀|/2 und verkleinere ε, so dass beide Kurven in U bleiben und T* − ε³ > 0. Auf
[−ε, 0] × U sind f_u, f_H, φ, ψ stetig und in Y Lipschitz mit einer Konstanten L (Polynome in den Koordinaten, den
ganzzahligen Potenzen x², x^{5−3q}, x³ und den bei s ≠ 0 glatten Funktionen |s|^{−q−1}, sgn(s)|s|^{−q}, sowie 1/t).
Es ist (x³s)′ = x²(x s′ + 3s) = x²φ, und x³s → 0 für x → 0, also x³s(x) = ∫₀^x ξ²φ(ξ, Y(ξ)) dξ; ebenso
x³R(x) = ∫₀^x ξ²ψ dξ. Sei Δ = Y − Ỹ und D(x) := sup_{x ≤ ξ ≤ 0} ‖Δ(ξ)‖. Für x ≤ ξ ≤ 0:
‖Δu(ξ)‖, ‖ΔH(ξ)‖ ≤ L|ξ|D(x) (Integration von 0 bis ξ),
|Δφ(ξ)| ≤ L′(‖Δu(ξ)‖ + ‖ΔH(ξ)‖) + (3|ξ|³/t)|Δs(ξ)| ≤ C|ξ|D(x), ebenso ‖Δψ(ξ)‖ ≤ C|ξ|D(x)
(ψ hängt von (s, H) nur über den Faktor x³ ab, von u Lipschitz; |ξ|³ ≤ |ξ|). Also
|Δs(ξ)| ≤ |ξ|^{−3}∫_{ξ}^{0} η²·C|η|D(x) dη = (C/4)|ξ|D(x), ebenso ‖ΔR(ξ)‖ ≤ (C/4)|ξ|D(x).
Zusammen ‖Δ(ξ)‖ ≤ C′|ξ|D(x) ≤ C′|x|D(x) für alle ξ ∈ [x, 0], also D(x) ≤ C′|x|D(x) und D(x) = 0 für |x| < 1/C′.
**6. (6c).** Die analytische Lösung Ỹ aus Satz 4 zu (T*, u_T, H_T) (j_T ≠ 0) ist eine solche Lösung mit Ỹ(0) = Y₀. Nach
Schritt 5 ist Y = Ỹ auf (−ε, 0] für ein ε > 0. ∎

**Folgerung.** Zusammen mit Satz 4: eine Lösung erreicht J = 0 **transversal** (J ≥ cτ′) und mit beschränktem H genau
dann, wenn sie nahe T* ein Mitglied der Familie mit j_T < 0 ist. Für s = −1 (q = 1/3) entfällt „mit beschränktem H“.

## Was die Sätze nicht sagen
- Ob jede Lösung mit T* < ∞ transversal ist. Nicht transversal wäre J = o(τ′) entlang einer Folge (etwa j_T = 0).
- Ob h für q ≥ 1 von selbst beschränkt bleibt. Für q > 1 wächst die Eigenfrequenz des Kompensators
  √(2λ_Hσ^{1−q}/μ) für σ → 0 unbeschränkt; ein Ende mit unendlich vielen Schwingungen von P ist nicht ausgeschlossen.
- Nichts über das Maß der Ausnahmemenge, nichts über die Tiefe der Täler gewöhnlicher Läufe.
