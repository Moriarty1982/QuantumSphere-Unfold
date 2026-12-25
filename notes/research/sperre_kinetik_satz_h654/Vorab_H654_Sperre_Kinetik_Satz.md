# Vorab-Notiz H654 (k929): Sperre des OP5-Sonden-Laufs mit Kompensator-Kinetik als Satz oder Gegenbeispiel

**25.12.2026, vor jeder Rechnung und vor dem Gegenlesen festgeschrieben.** Wahl des Autors vom 25.12.2026 (Karte „OP5:
Sperre mit Kinetik als Satz“). Hypothese, Sätze, Beweis, Kriterien und Urteil: Claude Fable 5.2. Gegenleser: zwei
unabhängige Modell-Instanzen. Rechnung und Gegenprobe: kleineres Modell mit SymPy, Python und Wolfram. Geplante Runde
v5-r171.

## Frage
H652 und H653 fanden in allen gerechneten Läufen, dass J nie null erreicht, wenn der Kompensator H eine eigene Kinetik
hat (Familie L_H^(s), s = −1, 0, +1). Das war numerisch, kein Satz; die Handskizze hatte zwei Lücken (Tr P² kann klein
werden, γ tr(ρ_u H) kann groß werden). Gilt die Sperre als Satz, und für welche Starts?

## Aufbau
Gleichungen aus H653 (dort in Teil a aus der reduzierten Wirkung hergeleitet), bei N = 1, X⁰ = t, Λ = 0, ρ_vac = 0:
u(t) ∈ ℂ^{n×m}; M, C hermitesch n×n; H(t), P(t) hermitesch n×n; μ > 0, λ_H ≥ 0, κ > 0, γ reell, t ≥ t₀ > 0.
J = Tr u†Cu, σ = a³ = J/t, ρ_u = uu†, q = 1 + 2s/3 (q = 1/3, 1, 5/3 für s = −1, 0, +1).

  i u̇ = [M + γH + gC]u,  Ḣ = P/(μσ^q),  Ṗ = −2λ_HσH − γρ_u,
  g = 1/(κt³) − qK/(tσ) + λ_H Tr H²/t,  K = Tr P²/(2μσ^q),  V = λ_Hσ Tr H².

Bezeichnungen: N² = Tr u†u, E_u = Tr u†(M + γH)u, h = ‖H‖_F, p = ‖P‖_F, m₀ = N²‖M‖ (Operatornorm).

## Hypothese (Handrechnung, vor jedem Werkzeug; nicht blind im Sinn der Vorab-Regel)
**Satz 1 (Hamilton-Form und Bilanz).** Das System ist die Hamilton-Gleichung zu
  𝓗(u, H, P, t) = E_u + J/(κt³) + K + V  mit σ = J(u)/t,
(i u̇ = ∂𝓗/∂u†, Ḣ = ∂𝓗/∂P, Ṗ = −∂𝓗/∂H). N² ist erhalten, und entlang jeder Lösung gilt
  d𝓗/dt = ∂𝓗/∂t = −3J/(κt⁴) + (qK − V)/t.

**Satz 2 (bedingte Sperre).** Sei q > 0. Auf [t₁, T) existiere die Lösung mit J > 0 und p > 0. Mit
Φ = 𝓗 + m₀ + |γ|N²h und β(t) = q/t + 2|γ|N²/p(t) gilt für t₁ ≤ t < T
  0 < K(t) + V(t) ≤ Φ(t) ≤ Φ(t₁)·exp(∫_{t₁}^{t} β ds),
  J(t) ≥ t·[ p(t)²/(2μΦ(t₁)) ]^{1/q} · exp(−(1/q)∫_{t₁}^{t} β ds).
Insbesondere: bei p ≥ π > 0 auf [t₁, T) ist J dort durch eine ausdrückliche positive Zahl nach unten beschränkt.
Für γ = 0 fällt p aus β heraus (Φ(t) ≤ Φ(t₁)(t/t₁)^q); für γ = 0 und λ_H = 0 ist P fest, und bei P ≠ 0 gilt die Sperre
für alle Zeiten ohne Bedingung.

**Satz 3 (wo die Sperre allein fallen kann).** Sei q > 0 und (t₀, T*) mit T* < ∞ das maximale Intervall einer Lösung im
Gebiet J > 0. Dann ist lim inf_{t→T*} J = 0, lim inf_{t→T*} p = 0 und ∫^{T*} dt/p = ∞. J kann also nur in einem
Augenblick null erreichen, in dem zugleich der Impuls P des Kompensators verschwindet.

**Satz 4 (die Ausnahme gibt es; die Sperre ist kein Satz für alle Starts).** Für q ∈ {1/3, 1, 5/3}, γ ≠ 0 und jedes T > 0,
jedes hermitesche H_T und jedes u_T mit J(u_T) = 0 und j_T := i Tr u_T†[M + γH_T, C]u_T ≠ 0 gibt es genau eine in
x = (t − T)^{1/3} analytische Lösung mit u(T) = u_T, H(T) = H_T, P(T) = 0. Auf ihr ist
J = j_T·(t − T) + o(t − T): J wechselt bei T das Vorzeichen, und für j_T < 0 ist sie vor T eine Lösung mit J > 0, die
J = 0 in endlicher Zeit erreicht. Begründung: in den Variablen x, s = σ/(t − T), R = P/(t − T) lautet das System
  du/dx = −3i[x²(M + γH) + G C]u,  G = x²/(κt³) − q x^{5−3q} Tr R²/(2μ t s^{q+1}) + x²λ_H Tr H²/t,
  dH/dx = 3x^{5−3q}R/(μs^q),
  x ds/dx = 3j/t − 3s − 3x³s/t,  j = i Tr u†[M + γH, C]u,
  x dR/dx = −3R − 3γρ_u − 6λ_Hx³sH,  t = T + x³,
mit ganzzahligen Exponenten 5 − 3q ∈ {4, 2, 0}. Das ist ein System vom Typ Briot–Bouquet x Y′ = F(x, Y), analytisch bei
(0, Y₀) mit s₀ = j_T/T ≠ 0, R₀ = −γρ_u(T); die Linearisierung hat die Eigenwerte 0 und −3, keinen positiven ganzzahligen;
der Satz von Briot–Bouquet gibt genau eine analytische Lösung.

**Bemerkung (q ≤ 0).** Für q = 0 hängt K nicht von σ ab, für q < 0 verschwindet K mit σ; die Abschätzung aus Satz 2 gibt
dann nichts. Die Schwelle s = −3/2 der Handskizze aus H653 ist damit die Schwelle des Beweises, mehr nicht.

Der Beweis wird nach dieser Notiz als `Beweis_H654.md` committet und danach gegengelesen.

## Kriterien
- **a (Satz 1, nicht blind).** SymPy und Wolfram prüfen an einem Beispiel mit n = 3, m = 2 und symbolischem q, dass die
  drei Hamilton-Gleichungen die Gleichungen des Aufbaus sind und dass d𝓗/dt die angegebene Form hat. Erfüllt bei
  symbolischem Rest 0 in beiden Werkzeugen.
- **b (Sätze 2 und 3, Beweis).** Zwei unabhängige Gegenleser prüfen `Beweis_H654.md` Schritt für Schritt und rechnen die
  Kernungleichungen an kleinen Zufallsbeispielen nach. **Erfüllt**, wenn keiner einen Fehler oder eine Lücke findet, die
  eine Aussage der Sätze 2 und 3 ändert. Präzisierungen des Wortlauts ändern das nicht und werden als Abschnitt „Nach dem
  Gegenlesen“ angehängt. **Nicht erfüllt**, wenn eine Aussage fällt oder abgeschwächt werden muss.
- **c (Schranke gegen die Läufe, blind in den Zahlen).** Saat 650, die 137 Starts aus k925/k927/k928, (λ_H, μ) = (½, 1),
  s = −1, 0, +1, derselbe Integrator und dieselben Toleranzen wie k928, bis t = 8, Zeitgrenze 150 s je Lauf, **kein**
  Extrapolations-Abbruch (ein Lauf über der Zeitgrenze zählt als nicht fertig und wird bis zum letzten gerechneten Punkt
  ausgewertet). t₁ = erster Stützpunkt mit t ≥ 0,55 (am Start ist P = 0). Auf einem Gitter von mindestens 2000 Punkten je
  Lauf: Bilanz aus Satz 1 in Integralform (relativ zu max|𝓗|), K + V ≤ Φ, und Φ(t) ≤ Φ(t₁)exp(∫β) mit numerischem
  Integral. **Erfüllt**, wenn beide Ungleichungen an allen Gitterpunkten aller Läufe gelten (Spielraum relativ 10⁻⁶) und
  die Bilanz im Median unter 10⁻⁶ liegt. **Nicht erfüllt** bei einer Verletzung, die bei verschärfter Toleranz bleibt.
  Bericht ohne Wertung: kleinstes p und Wert von ∫β je s, Verhältnis der unteren Schranke zu J an den Minima von J (wie
  grob ist die Schranke), Zahl der Nulldurchgänge einzelner Komponenten von P.
- **d (Ausnahmelösungen, Satz 4, blind in den Zahlen).** Für s = −1, 0, +1 und je drei zufällige Daten (Saat 654; n = 3,
  m = 2, M und C des Laufs, T = 1, H_T hermitesch mit Einträgen der Größe 0,3, u_T auf J = 0 mit j_T < 0, λ_H = ½, μ = 1,
  γ = 1, κ = 1):
  d1. das regularisierte System von x = −ε bis x = −0,6 und von x = +ε bis x = +0,6 integrieren (Startwerte Y₀, ε = 10⁻³
      und 10⁻⁴); J > 0 für x < 0, J < 0 für x > 0, J/(t − T) → j_T, Unterschied der beiden ε unter 10⁻⁶ relativ;
  d2. den Zustand bei x = −0,6 in (u, H, P) umrechnen und das **ursprüngliche** System in t vorwärts integrieren: J folgt
      der regularisierten Lösung bis t − T = −10⁻⁶ (relative Abweichung von J unter 10⁻³ an t − T = −10⁻², −10⁻⁴, −10⁻⁶);
  d3. Rest der ursprünglichen Gleichungen auf der regularisierten Lösung (Ableitung aus dem dichten Ausgang) unter 10⁻⁶.
  **Erfüllt**, wenn d1 bis d3 für alle neun Fälle gelten. Zusätzlich lesen die Gegenleser das Briot–Bouquet-Argument;
  finden sie dort eine Lücke, gilt Satz 4 nur als numerisch belegt (d bleibt erfüllt, wird aber so benannt).
- **e (Bestand, blind).** Suche in notes/, analysis/, sources/ nach einer Stelle, die für den Kompensator mit Kinetik
  eine Hamilton-Form, eine Energie-Bilanz mit Schranke oder das gleichzeitige Verschwinden von P und J behandelt. Bericht;
  geht nicht in das Urteil ein.
- **Wolfram-Gegenprobe:** Teil a symbolisch; zu d je s ein Fall mit NDSolve am regularisierten System, Wertepaare J an
  x = ±0,2, ±0,4, ±0,6 (höchstens 64 Paare für die QAM-Akte), Schwelle relativ 10⁻⁶; ein FAIL bleibt stehen.

## Urteil
- **trägt:** a, b, c und d erfüllt. Aussage dann: die Sperre ist ein bedingter Satz (Sätze 2 und 3), und die Bedingung
  ist nötig (Satz 4).
- **trägt teilweise:** a, b und c erfüllt, d nicht (bedingte Sperre bewiesen, Ausnahme nicht belegt); oder a, c und d
  erfüllt und b nur nach Abschwächung einer Aussage.
- **widerlegt:** a nicht erfüllt, oder c nicht erfüllt, oder ein Gegenleser findet einen Fehler, der Satz 2 zu Fall
  bringt.
- **nicht entschieden:** sonst.

**Erwartung:** trägt. Die Sperre gilt nicht für alle Starts, aber die Ausnahmen liegen auf einer dünnen Menge
(P und J verschwinden im selben Augenblick). Ob die Ausnahmemenge **genau** die Familie aus Satz 4 ist, bleibt offen.

## Was auch bei „trägt“ gesetzt oder offen bliebe
M → M + γH im OP5-Parent, γ, λ_H, μ, Λ, die Wahl von s (Richtung und Normierung von n), die isotrope Reduktion, die
Ablesung a³ = J/t. Keine Expansion, kein Wert für Λ. Offen: ob jede Lösung, die J = 0 erreicht, zur Familie aus Satz 4
gehört; ob die Ausnahmemenge das Maß null hat (naheliegend, nicht bewiesen); der Fall q ≤ 0; kleine μ. Die Fortsetzung
mit J < 0 (a < 0) ist eine Aussage über die Gleichungen, keine physikalische Lesart. OP5 bleibt offen.

## Seed-Liste
Kein Eintrag kann durch diesen Test fallen.

## Frame und Werkzeuge
Sonden-Raum des OP5-Vergleichslaufs, t = Eigenzeit X⁰; Konvention F nicht berührt, nichts übersetzt. SymPy und Wolfram
für Satz 1, Python (Integrator aus k928, scipy für das regularisierte System) für c und d, Wolfram für Wertepaare.
Qiskit nicht nötig (keine Schaltung).

## Vorwissen geprüft
- H653 (k928): Gleichungen und Bilanz d(E_u + K + V)/dt = −J̇/(κt³) + p_H J/t² für symbolisches s (Teil a, 30 PASS); das
  ist Satz 1 ohne die Hamilton-Form. Sperre numerisch; min Tr P² = 2,5·10⁻²⁸ an einem Minimum von J kurz nach t₀.
- H652 (k927): s = 0, Handskizze mit den zwei Lücken; kleine μ nicht gleichmäßig.
- H645, H646: Sätze für g = f(t)/(λJ) (Kernidentität, Energie-Identität d ln J/dt = −(λ/f) d⟨M₀⟩/dt). Dort ist M fest;
  hier kommt γ Tr(ρ_uḢ) dazu.
- H650: ohne Kinetik g = 1/(κt³) + c·t/J²; ohne Kompensator erreicht J in endlicher Zeit null.
- Suche nach „Briot“, „Bouquet“ im Repo: keine Stelle. „Hamilton“ in den Ordnern H646, H650, H652, H653: nur H646
  (Energie der Rückwirkung g = f/(λJ)), nichts zum Kompensator mit Kinetik.
- Nummern H654, k929, v5-r171 gegen origin/main geprüft: frei (nur als „nächste frei“ in notes/agents/stand.md genannt).
