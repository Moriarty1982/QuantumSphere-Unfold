# Beweis zu H654: bedingte Sperre des Sonden-Laufs mit Kompensator-Kinetik und ihre Ausnahme

Stand 25.12.2026, geschrieben nach der Vorab-Notiz (Commit b396cfe), vor dem Gegenlesen und vor jeder Rechnung.

## Voraussetzungen und Bezeichnungen
- u(t) ∈ ℂ^{n×m}; M, C ∈ ℂ^{n×n} hermitesch; H(t), P(t) hermitesch n×n.
- μ > 0, λ_H ≥ 0, κ > 0, γ ∈ ℝ, q ∈ ℝ (im Lauf q = 1 + 2s/3), Zeit t ≥ t₀ > 0.
- J = Tr u†Cu (reell), σ = J/t, ρ_u = uu†, N² = Tr u†u.
- K = Tr P²/(2μσ^q), V = λ_Hσ Tr H², E_u = Tr u†(M + γH)u, j = i Tr u†[M + γH, C]u (reell).
- h = ‖H‖_F, p = ‖P‖_F (Frobenius-Norm), ‖·‖ ohne Index ist die Operatornorm, m₀ = N²‖M‖.
- System (S) auf dem Gebiet J > 0:
  i u̇ = [M + γH + gC]u, Ḣ = P/(μσ^q), Ṗ = −2λ_HσH − γρ_u, g = 1/(κt³) − qK/(tσ) + λ_H Tr H²/t.
- 𝓗 = E_u + J/(κt³) + K + V.

Die rechte Seite von (S) ist auf {J > 0} × (0, ∞) stetig differenzierbar (als reelles System); zu jedem Start gibt es
genau eine maximale Lösung.

## Satz 1 (Hamilton-Form und Bilanz)
(S) ist i u̇ = ∂𝓗/∂u†, Ḣ = ∂𝓗/∂P, Ṗ = −∂𝓗/∂H (Ableitungen nach hermiteschen Matrizen über d𝓗 = Tr(∂𝓗/∂P · dP)).
N² ist erhalten, J̇ = j, und d𝓗/dt = −3J/(κt⁴) + (qK − V)/t.

**Beweis.** 𝓗 hängt von u über E_u und über σ = J(u)/t ab. ∂E_u/∂u† = (M + γH)u, ∂J/∂u† = Cu, ∂K/∂σ = −qK/σ,
∂V/∂σ = λ_H Tr H². Also ∂𝓗/∂u† = (M + γH)u + [1/(κt³) + (1/t)(−qK/σ + λ_H Tr H²)]Cu = [M + γH + gC]u.
∂𝓗/∂P = P/(μσ^q). Wegen Tr u†Hu = Tr(ρ_uH) ist ∂𝓗/∂H = γρ_u + 2λ_HσH.
G := M + γH + gC ist hermitesch, also (Tr u†Xu)˙ = i Tr u†[G, X]u + Tr u†Ẋu für jedes X(t); X = 1 gibt Ṅ² = 0, X = C gibt
J̇ = i Tr u†[M + γH, C]u = j.
Entlang einer Lösung ist d𝓗/dt = 2 Re Tr((∂𝓗/∂u†)†u̇) + Tr(∂_H𝓗 · Ḣ) + Tr(∂_P𝓗 · Ṗ) + ∂_t𝓗. Der erste Term ist
2 Re(−i Tr u†G²u) = 0, der zweite und dritte heben sich auf. Bei festem (u, H, P) ist ∂_tσ = −σ/t, also
∂_t𝓗 = −3J/(κt⁴) + (−qK/σ)(−σ/t) + (V/σ)(−σ/t) = −3J/(κt⁴) + (qK − V)/t. ∎

## Satz 2 (bedingte Sperre)
Sei q > 0. Auf [t₁, T) (t₁ ≥ t₀, T ≤ ∞) existiere die Lösung von (S) mit J > 0 und p > 0. Sei
Φ = 𝓗 + m₀ + |γ|N²h und β(t) = q/t + 2|γ|N²/p(t). Dann gilt für t₁ ≤ t < T
  (2a) 0 < K + V ≤ Φ(t) ≤ Φ(t₁) exp(∫_{t₁}^{t} β ds),
  (2b) J(t) ≥ t [p(t)²/(2μΦ(t₁))]^{1/q} exp(−(1/q)∫_{t₁}^{t} β ds).
Bei p ≥ π > 0 auf [t₁, T) folgt mit β̄ = q/t₁ + 2|γ|N²/π: J(t) ≥ t₁ [π²/(2μΦ(t₁))]^{1/q} e^{−β̄(t − t₁)/q}.

**Beweis.**
**1.** Wegen J > 0 ist σ > 0, also K > 0 (da p > 0), V ≥ 0 und J/(κt³) > 0. Ferner |Tr u†Mu| ≤ ‖M‖N² und
|Tr(ρ_uH)| ≤ ‖H‖ Tr ρ_u ≤ hN². Also E_u ≥ −m₀ − |γ|N²h und
K + V = 𝓗 − E_u − J/(κt³) ≤ 𝓗 + m₀ + |γ|N²h = Φ.
**2.** ‖Ḣ‖_F = p/(μσ^q) = 2K/p, also h(t) ≤ h(t₁) + ∫_{t₁}^{t} (2K/p) ds. Setze
Ψ(t) = 𝓗(t) + m₀ + |γ|N²[h(t₁) + ∫_{t₁}^{t} (2K/p) ds]. Ψ ist stetig differenzierbar, Ψ(t₁) = Φ(t₁), Ψ ≥ Φ ≥ K + V > 0.
Mit Satz 1 und J > 0, V ≥ 0, q > 0:
Ψ′ = −3J/(κt⁴) + (qK − V)/t + 2|γ|N²K/p ≤ (q/t + 2|γ|N²/p) K ≤ βΨ.
Also (ln Ψ)′ ≤ β und Ψ(t) ≤ Φ(t₁) exp(∫β). Das ist (2a).
**3.** σ^q = p²/(2μK) ≥ p²/(2μΨ(t)) ≥ [p²/(2μΦ(t₁))] exp(−∫β). Die q-te Wurzel und J = tσ geben (2b). Für p ≥ π ist
β ≤ β̄ und t ≥ t₁. ∎

**Zusatz (γ = 0).** Dann ist Ψ = Φ = 𝓗 + m₀, und Schritt 2 braucht p > 0 nicht: Φ(t) ≤ Φ(t₁)(t/t₁)^q auf jedem
Intervall mit J > 0, und in jedem Augenblick mit p(t) > 0 gilt J(t) ≥ t₁ [p(t)²/(2μΦ(t₁))]^{1/q}. Ist auch λ_H = 0, so ist
P fest; für P ≠ 0 ist J ≥ t₁ [p²/(2μΦ(t₁))]^{1/q} für alle Zeiten (mit Satz 3 folgt die Existenz für alle Zeiten).

## Satz 3 (wo die Sperre allein fallen kann)
Sei q > 0 und [t₀, T*) mit T* < ∞ das maximale Existenzintervall einer Lösung von (S) im Gebiet J > 0. Dann gilt
(3a) lim inf_{t→T*} J = 0, (3b) lim inf_{t→T*} p = 0, (3c) ∫_{t₁}^{T*} dt/p = ∞ für jedes t₁ < T*.

**Beweis.** u ist beschränkt (‖u‖_F = N). Eine maximale Lösung mit T* < ∞ verlässt jede kompakte Teilmenge des Gebiets
{J > 0}. Es ist 0 < σ ≤ σ_max := ‖C‖N²/t₀.
**(3a)** Angenommen J ≥ δ > 0 auf [t₀, T*). Dann σ ≥ δ/T*, und h, p sind lokal Lipschitz mit (fast überall)
h′ ≤ ‖Ḣ‖_F ≤ p/(μ(δ/T*)^q) und p′ ≤ ‖Ṗ‖_F ≤ 2λ_Hσ_max h + |γ|N² (‖ρ_u‖_F ≤ N²). Das ist eine lineare
Differentialungleichung; h und p bleiben auf [t₀, T*) beschränkt. Die Lösung bliebe in der kompakten Menge
{‖u‖_F = N, J ≥ δ, h ≤ h̄, p ≤ p̄}. Widerspruch.
**(3b)** Angenommen p ≥ π > 0 auf [t₁, T*). Nach Satz 2 ist J ≥ t₁[π²/(2μΦ(t₁))]^{1/q}e^{−β̄(T* − t₁)/q} > 0 auf
[t₁, T*), und auf [t₀, t₁] ist J > 0 stetig. Widerspruch zu (3a).
**(3c)** Angenommen ∫_{t₁}^{T*} dt/p < ∞. P ist auf [t₀, T*) stetig differenzierbar; an einer Nullstelle t_z von p wäre
p(t) ≤ L|t − t_z| in einer Umgebung und das Integral unendlich. Also ist p > 0 auf [t₁, T*), und Satz 2 gilt dort:
Ψ ≤ Ψ̄ := Φ(t₁) exp(q ln(T*/t₁) + 2|γ|N² ∫ dt/p) < ∞. Damit K ≤ Ψ̄ und
h(t) ≤ h(t₁) + 2Ψ̄ ∫ dt/p =: h̄ < ∞. Dann ‖Ṗ‖_F ≤ 2λ_Hσ_max h̄ + |γ|N² =: L, P ist auf [t₁, T*) gleichmäßig
Lipschitz und hat einen Grenzwert P(T*). Nach (3b) ist P(T*) = 0, also p(t) ≤ L(T* − t) und
∫ dt/p ≥ ∫ dt/(L(T* − t)) = ∞. Widerspruch. ∎

**Lesart.** J erreicht null höchstens in einem Augenblick, in dem auch der Impuls P des Kompensators verschwindet, und
zwar mindestens so schnell, dass 1/p nicht integrierbar ist. Solange p von null weg bleibt, gibt (2b) eine ausdrückliche
untere Schranke.

## Satz 4 (die Ausnahme gibt es)
Sei q ∈ {1/3, 1, 5/3}, γ ≠ 0, T > 0, H_T hermitesch und u_T mit J(u_T) = 0 und j_T := i Tr u_T†[M + γH_T, C]u_T ≠ 0. Dann
gibt es ε > 0 und genau eine in x ∈ (−ε, ε) reell-analytische Kurve (u, H, s, R)(x) mit u(0) = u_T, H(0) = H_T, so dass
mit t = T + x³, σ = x³s, P = x³R gilt: für x ≠ 0 löst (u, H, P) das System (S) (für σ < 0 mit σ^q := sgn(σ)|σ|^q und
σ^{q+1} := |σ|^{q+1}), J = tσ, s(0) = j_T/T, R(0) = −γρ_{u_T}. Folglich J = j_T(t − T) + o(t − T): J wechselt bei T das
Vorzeichen. Für j_T < 0 ist die Kurve auf (T − ε³, T) eine Lösung von (S) im Gebiet J > 0, auf der J in endlicher Zeit
null erreicht; dabei ist p = |t − T|·‖R‖_F mit R → −γρ_{u_T} ≠ 0 (im Einklang mit Satz 3).

**Beweis.**
**1. Regularisiertes System (R).** Unbekannte u, H, s (reell), R (hermitesch) als Funktionen von x, mit t = T + x³:
  u′ = −3i[x²(M + γH) + G C]u, G = x²/(κt³) − q x^{5−3q} Tr R²/(2μ t |s|^{q+1}) + x²λ_H Tr H²/t,
  H′ = 3x^{5−3q} R/(μ s^{(q)}), s^{(q)} := sgn(s)|s|^q,
  x s′ = 3j/t − 3s − 3x³s/t,
  x R′ = −3R − 3γρ_u − 6λ_Hx³sH.
5 − 3q ∈ {4, 2, 0} ist eine ganze Zahl ≥ 0. Mit Y = (u, H, s, R) (Real- und Imaginärteile als reelle Koordinaten) hat (R)
die Form x Y′ = F(x, Y), und F ist bei (0, Y₀) mit Y₀ = (u_T, H_T, j_T/T, −γρ_{u_T}) reell-analytisch, weil s₀ = j_T/T ≠ 0.
**2. Briot–Bouquet.** F(0, Y₀) = 0: die u- und H-Zeilen von F tragen den Faktor x; die s-Zeile ist bei x = 0 gleich
3j/T − 3s, die R-Zeile −3R − 3γρ_u. Die Ableitung ∂F/∂Y(0, Y₀) hat in den u- und H-Zeilen nur Nullen, in der s-Zeile
(∗, ∗, −3, 0), in der R-Zeile (∗, 0, 0, −3). Sie ist blockweise untere Dreiecksmatrix mit den Eigenwerten 0 und −3. Kein
Eigenwert ist eine positive ganze Zahl. Nach dem Satz von Briot–Bouquet für Systeme (x Y′ = F(x, Y), F holomorph bei
(0, Y₀), F(0, Y₀) = 0, kein Eigenwert von ∂_YF(0, Y₀) eine positive ganze Zahl ⇒ genau eine bei x = 0 holomorphe Lösung
mit Y(0) = Y₀) hat die komplexifizierte Gleichung genau eine holomorphe Lösung. Mit Y(x) ist auch die konjugierte Kurve
conj(Y(x̄)) eine holomorphe Lösung zum selben Y₀ (F hat reelle Koeffizienten); wegen der Eindeutigkeit ist Y für reelle x reell.
**3. Zwangsbedingung.** Für jede Lösung von (R) ist (Tr u†Cu)′ = 3i Tr u†[x²(M + γH) + GC, C]u = 3x²j. Für
D := Tr u†Cu − t x³ s ist D′ = 3x²j − 3x⁵s − 3x²ts − t x²(x s′) = 3x²j − 3x⁵s − 3x²ts − x²(3j − 3ts − 3x³s) = 0 und
D(0) = J(u_T) = 0. Also J = t x³ s = tσ.
**4. Rückübersetzung.** Für x ≠ 0 ist x ↦ t ein Diffeomorphismus mit dt/dx = 3x². Mit σ = x³s ist
x^{3q} s^{(q)} = sgn(σ)|σ|^q (3q ∈ {1, 3, 5} ist ungerade) und x^{3q+3}|s|^{q+1} = |σ|^{q+1} (3q + 3 ist gerade). Also
dH/dt = H′/(3x²) = x³R/(μ x^{3q}s^{(q)}) = P/(μσ^q);
dP/dt = (3x²R + x³R′)/(3x²) = R + (xR′)/3 = −γρ_u − 2λ_HσH;
qK/(tσ) = q x⁶ Tr R²/(2μ t |σ|^{q+1}) = q x^{3−3q} Tr R²/(2μ t |s|^{q+1}), also G = x²g und
du/dt = u′/(3x²) = −i[M + γH + gC]u.
Das ist (S). s(0) = j_T/T gibt J = t x³ s = j_T(t − T) + o(t − T). ∎

**Bemerkungen zu Satz 4.**
- Die Familie hat die freien Daten T, H_T und u_T auf dem Kegel J = 0. Ob **jede** Lösung, die J = 0 erreicht, zu ihr
  gehört, ist nicht bewiesen (Satz 3 gibt nur lim inf p = 0 und ∫ dt/p = ∞). Dass die Ausnahmemenge unter den Starts das
  Maß null hat, ist naheliegend, aber nicht bewiesen.
- Für q = 1 ist die Kurve schon in t analytisch (x = t − T genügt).
- γ = 0: mit P(T) = 0 und λ_H = 0 ist P ≡ 0, K ≡ 0, und J läuft wie ohne Kompensator durch null.

## Bemerkung (q ≤ 0)
Für q = 0 hängt K nicht von σ ab und der kinetische Teil fällt aus g heraus. Für q < 0 ist in Schritt 2 der Term qK/t ≤ 0
und Ψ bleibt beschränkt, aber K ≤ Ψ gibt mit σ^{|q|} = 2μK/p² nur eine obere Schranke für σ. Der Beweis gibt für q ≤ 0
keine Sperre; ob J dann null erreicht, sagt er nicht.

## Was die Sätze nicht sagen
Nichts über die Herkunft von γ, λ_H, μ, s; nichts über große Zeiten bei γ ≠ 0 (die Schranke hängt am Verlauf von p);
keine Expansion; kein Wert für Λ. Die Schranke (2b) nutzt nur grobe Normen und kann um viele Größenordnungen unter dem
tatsächlichen J liegen (wird in Kriterium c gemessen).

## Nach dem Gegenlesen (25.12.2026)
Zwei unabhängige Gegenleser (Modell-Instanzen, kein Mensch) fanden in den Sätzen 1 bis 4 und ihren Beweisen keinen Fehler,
der eine Aussage ändert; der zweite versuchte gezielt, die Sätze 2 bis 4 zu widerlegen (228 Zufallsläufe, auch entartete
Fälle, keine Verletzung über Rundung 10⁻¹³). Der Beweis oben bleibt unverändert stehen. Berichtigung und Präzisierungen:
1. **Lesart zu Satz 3 ist zu stark (Berichtigung).** Bewiesen sind lim inf J = 0, lim inf p = 0 und ∫ dt/p = ∞,
   womöglich entlang verschiedener Zeitfolgen. „J erreicht null höchstens in einem Augenblick, in dem auch P verschwindet“
   und „mindestens so schnell“ folgen daraus nur, wenn h beschränkt bleibt oder λ_H = 0 ist (dann ist Ṗ beschränkt und
   p → 0). Für λ_H > 0 und unbeschränktes h fehlt dieser Schritt. Derselbe zu starke Satz steht in der Vorab-Notiz.
2. **Briot–Bouquet, Quelle:** Iwasaki, Kimura, Shimomura, Yoshida, *From Gauss to Painlevé* (Vieweg 1991), Prop. 1.1.1,
   zitiert als Prop. 2.1 in arXiv:1307.3823: für x y′ = f(x, y), f holomorph, f(0, 0) = 0, gibt es genau eine bei x = 0
   holomorphe Lösung, wenn kein Eigenwert von A = ∂_y f(0, 0) eine positive ganze Zahl ist. Eigenwert 0 und mehrfache
   Eigenwerte sind erlaubt. Das Buch selbst wurde nicht eingesehen, nur das Zitat.
3. **(3c):** Vereinbarung 1/0 = ∞. Für γ = λ_H = 0 ist L = 0 und P fest; der Widerspruch folgt dann direkt.
4. **Zusatz γ = 0:** Φ kann null sein; statt ln Φ nimmt man (Φ t^{−q})′ ≤ 0. „Für alle Zeiten“ heißt t ≥ t₁.
5. **Satz 4:** ε so klein, dass T − ε³ > 0 und s ≠ 0 bleibt. Die Eindeutigkeit gilt für (R); s(0) und R(0) sind durch
   J̇ = j und die Gleichung für Ṗ erzwungen. γ ≠ 0 braucht nur R(0) ≠ 0, nicht die Existenz.
6. **Bemerkung q < 0:** „Ψ bleibt beschränkt“ gilt nur bei ∫ dt/p < ∞.
7. **n = 1:** J = cN² ist fest; P kann null durchlaufen, während J > 0 bleibt. p = 0 ist also nicht hinreichend.
8. **Hinweis zur Probe:** Für q = 5/3 ist Y′(0) ≠ 0; der Start mit Y₀ bei x = ±ε hat den Fehler O(ε), mit Y₀ + εY′(0)
   den Fehler O(ε²). Das betrifft Kriterium d der Vorab-Notiz, nicht den Satz.
9. **Proben der Gegenleser (nachträglich, nicht Teil der Vorab-Regel):** gestörte Ausnahmelösungen (P + δQ) behalten
   J > 0 mit min J ~ p_min^k, k = 5,98, 2,01, 1,13 gegen 2/q = 6, 2, 1,2; für q = 0, −1/3, −1 fiel J in 6 von 9, 6 von 10
   und 6 von 10 Läufen auf 10⁻⁹ bei p ≥ 0,5 (keine Sperre für q ≤ 0, numerisch).
