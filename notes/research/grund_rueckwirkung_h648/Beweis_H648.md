# Beweis zu H648: Die deklarierte Wirkung gibt eine lineare Sondengleichung; Sperre und unbeschränkte Expansion zusammen gibt es in der Familie W(w) nur bei negativem Dichtegewicht

24.12.2026. Geschrieben nach der Rechnung k923 (die Formeln für g stammen aus Teil E des Skripts und der Wolfram-Gegenprobe). Die Beweisidee zu Satz 2 stand als
Handrechnung schon in der Vorab-Notiz (nicht blind). Bemerkung 4 ist nachträglich. Kein Mensch hat diesen Text geprüft.

## Bezeichnungen
u(t) ∈ ℂ^{n×2}, M₀ und C hermitesch und konstant, i u′ = [M₀ + g C] u mit reellem g (das von t und von u abhängen darf). Dann ist die Norm N² = tr u†u erhalten.
J = tr u†Cu, m = tr u†M₀u, D = ‖M₀‖ N², J_max = ‖C‖ N². Im Lauf: D = 2, J_max = ½.

**Lemma 0.** J′ = tr u† i[M₀, C] u und m′ = −g J′.
Beweis. u′ = −i(M₀ + gC)u gibt für hermitesches A: (tr u†Au)′ = i tr u†[M₀ + gC, A]u. Für A = C fällt der Term mit g weg. Für A = M₀ bleibt
i g tr u†[C, M₀]u = −g J′. ∎

## Satz 1 (Bestand)
Aus der reduzierten Wirkungsdichte der Vorab-Notiz folgen, ohne N = 1 und X⁰ = t vorher einzusetzen, die Gleichungen
Ẋ⁰ = N, b₀ = a/X⁰, r = 2a(ȧ − N b₀)/(κX⁰), q = a³[ρ_vac + ε + 3/(κX⁰²)], i u̇ = N[M + g C]u mit g = ρ_vac/X⁰ + 1/(κX⁰³), a³ = J/X⁰.

Beweis (Rechnung; SymPy und Wolfram mit Rest null, k923 E1). Variation nach q und r gibt die Zwänge. Variation nach b₀ gibt (6/κ)a(ȧ − N b₀) = 3rX⁰. Variation nach N
gibt q. Variation nach Ψ gibt i u̇ = N M u − f C u mit f = (q̇ − 3rb₀)/a³. Die Variation nach a bei festem Ψ gibt nach Einsetzen von r und b₀
−3Na²/(κX⁰²) − 3Na²ρ_vac + 3a² L_Ψ = 0, und auf der Lösung der Sondengleichung ist L_Ψ = −f X⁰. Also f = −N(ρ_vac/X⁰ + 1/(κX⁰³)). ∎

**Folgerung 1.** In der Eigenzeit T = X⁰ lautet die Sondengleichung i du/dT = [M + (ρ_vac/T + 1/(κT³)) C] u. Sie ist linear, und a kommt in ihr nicht vor. Die
Gleichung a³ = J/T bestimmt a aus u und wirkt nicht zurück. Das gilt für jede Wahl des Lapse N.

**Folgerung 2 (Teil b).** Sei ρ_vac = 0. Es gibt keine Lösung von Folgerung 1 und kein λ > 0, sodass 1/(κT³) = T/(λJ) auf einem offenen Intervall gilt.
Beweis. Die Gleichung ist linear mit auf (0, ∞) reell-analytischen Koeffizienten, also ist u und damit J auf (0, ∞) reell-analytisch. Gälte J = κT⁴/λ auf einem
offenen Intervall, dann auf ganz (0, ∞). Das widerspricht |J| ≤ J_max. ∎

## Satz 2 (Familie W(w) mit w = −k < 0, ρ_vac = 0, κ = 1)
Für X⁰ = a^{−3w} J gibt die Herleitung (k923 E2, zwei Werkzeuge) g_w = (1/w)(J/T)^{(1−w)/w}/T³. Für w = −k < 0 ist das
g = −F(t) J^{−p} mit p = 1 + 1/k > 1 und F(t) = t^{1/k − 2}/k > 0, und die Ablesung ist a³ = (t/J)^{1/k}.
Sei t₀ > 0 und J(t₀) = J₀ > 0. Setze Φ = k J^{−1/k}. Dann gilt:

1. (Identität) Solange J > 0: Φ(t) − Φ(t₀) = −[ m(t)/F(t) − m(t₀)/F(t₀) + ∫_{t₀}^{t} m F′/F² ds ].
2. (Schranke) |Φ(t) − Φ(t₀)| ≤ 2D · max(1/F(t), 1/F(t₀)).
3. (Sperre) Die Lösung existiert für alle t ≥ t₀, und J(t) > 0 für alle t ≥ t₀.
4. (Expansion) a³(t) = t^{1/k} Φ(t)/k ≥ (t/J_max)^{1/k}. Also a(t) → ∞ für t → ∞.
5. (Wachstum) Für k ≤ ½ ist a³(t)/t^{1/k} für alle t ≥ t₀ höchstens (Φ₀ + 2D/F(t₀))/k und mindestens max(J_max^{−1/k}, (Φ₀ − 2D/F(t₀))/k); a wächst also wie t^{1/(3k)}
   bis auf einen beschränkten Faktor. Für k > ½ ist (t/J_max)^{1/k} ≤ a³(t) ≤ t^{1/k}Φ₀/k + 2D t².

Beweis. (1) Φ′ = −J^{−1/k − 1} J′ = −J^{−p} J′. Nach Lemma 0 ist m′ = −g J′ = F J^{−p} J′ = −F Φ′, also Φ′ = −m′/F. Partielle Integration von m′/F gibt (1).
(2) |m| ≤ D. F ist eine Potenz von t, also monoton, und ∫|F′|/F² ds = |1/F(t) − 1/F(t₀)|. Damit ist die rechte Seite von (1) höchstens
D(1/F(t) + 1/F(t₀) + |1/F(t) − 1/F(t₀)|) = 2D max(1/F(t), 1/F(t₀)).
(3) Die rechte Seite der Sondengleichung ist lokal Lipschitz-stetig, solange J > 0. Sei [t₀, T*) das maximale Intervall mit J > 0. Wäre T* < ∞, dann wäre nach (2)
Φ auf [t₀, T*) beschränkt, also J ≥ δ > 0 und g beschränkt; u ist durch die Norm beschränkt, die Lösung ließe sich mit J(T*) ≥ δ über T* hinaus fortsetzen. Widerspruch.
(4) a³ = (t/J)^{1/k} = t^{1/k} J^{−1/k} = t^{1/k}Φ/k, und J ≤ J_max.
(5) Für k ≤ ½ ist F nicht fallend, also max(1/F(t), 1/F(t₀)) = 1/F(t₀); einsetzen in (4). Für k > ½ ist 1/F(t) = k t^{2 − 1/k} wachsend; einsetzen gibt
a³ ≤ t^{1/k}(Φ₀ + 2D k t^{2 − 1/k})/k. ∎

**Bemerkung 1 (Erhaltungsgröße).** Für k = ½ (w = −½) ist F = 2 konstant und E = m + J^{−2} erhalten (aus Φ = ½J^{−2} und Φ′ = −m′/2). Dann |J^{−2} − J₀^{−2}| ≤ 2D.

**Bemerkung 2 (was der Satz nicht sagt).** Das Dichtegewicht w ist in der Familie frei gewählt. Der Wachstumsexponent 1/(3k) der Ablesung ist durch diese Wahl
gesetzt (k = ½: t^{2/3}; k = ⅓: t). Er ist keine Vorhersage. Für w > 0 gilt a^{3w} = J/t ≤ J_max/t, also a → 0, gleich was die Kopplung tut.

**Bemerkung 3 (c1).** Der Exponent von J in g_w ist 1/w − 1. Er ist −1 für kein endliches w. Die Form g = const·t/J des Ansatzes aus Punkt 84 kommt in der
Familie nicht vor.

**Bemerkung 4 (nachträglich, Mitglied K mit Q = 1).** Mit dem Zusatzterm −N a³ λ_H (tr Ψ†Ψ)² ist (k923 E5) g = 1/(κt³) − λ_H N⁴ t/J² bei ρ_vac = 0, weil
tr Ψ†Ψ = N²/a³ = N² t/J. Der Beitrag zur Sondengleichung selbst ist eine globale Phase. Für λ_H ≠ 0, κ = 1 und J₀ > 0 gilt mit Φ = 1/J nach Lemma 0
m′ = −J′/t³ − λ_H N⁴ t Φ′, also Φ(t) − Φ₀ = −(λ_H N⁴)⁻¹ ∫ (m′ + J′/s³)/s ds. Partielle Integration: |∫ m′/s ds| ≤ 2D/t₀ und |∫ J′/s⁴ ds| ≤ 2J_max/t₀⁴.
Also |1/J(t) − 1/J₀| ≤ (2D/t₀ + 2J_max/t₀⁴)/(|λ_H| N⁴) für alle t, solange J > 0, und wie in Satz 2 (3) existiert die Lösung dann für alle t. Mit B für die
rechte Seite ist J(t) ≥ (1/J₀ + B)⁻¹ > 0 für alle t ≥ t₀. Die Ablesung bleibt a³ = J/t ≤ J_max/t, also a → 0. Diese Bemerkung war in der
Vorab-Notiz nicht vorgesehen (dort stand fälschlich „keine Sperre“). Sie ist nur an 20 Starts mit λ_H = 1 gerechnet.

## Nach dem Gegenlesen (24.12.2026)
Zwei unabhängige Gegenleser (Modell-Instanzen, kein Mensch) haben den Text oben gelesen. Sie fanden keine falsche Formel und kein falsches Vorzeichen. Der Text oben
bleibt bis auf den Titel unverändert; die folgenden Punkte präzisieren ihn. Ein Gegenleser hat Satz 1 und die Formel für g_w von Hand nachgerechnet und eine eigene
Stichprobe gerechnet (n = 4, je 12 Starts, bis t = 16, k = ½, 1, 2 und Bemerkung 4: keine Verletzung; sehr kleine J₀ dort nicht geprüft).

**P1 (Reichweite von Satz 1).** Der Satz gilt für die reduzierte Wirkung auf dem Zweig des Bestands: räumlich flach und homogen, alle Sonden im oberen γ⁰-Eigenraum,
u†u = s·1₂ (dann verschwindet die axiale Spinquelle), Xⁱ = 0. Für die unreduzierte Wirkung mit axialer Quelle sagt er nichts (dort entstünde nach Elimination der
Torsion ein quartischer Spin-Spin-Term). Die Starts der Läufe haben orthonormale Spalten, erfüllen also u†u = 1₂. Der Lauf mit 16 statt 3 Moden ist eine Übertragung
des Drei-Moden-Vergleichs (wie in allen Sonden-Läufen seit H512). „Für jede Wahl des Lapse“ verlangt N ≠ 0 und X⁰ > 0; die Ablesung a³ = J/T gilt nur, solange J > 0.

**P2 (Satz 1 ist geschlossen).** Das aus der N-Gleichung bestimmte q erfüllt f = (q̇ − 3rb₀)/a³ identisch: q̇ − 3rb₀ = 3a²ȧ(ρ_vac + 1/(κX⁰²)) − gJ̇ mit
J̇ = 3a²ȧX⁰ + a³N gibt −a³Ng. Das System ist also nicht überbestimmt (im Skript die Zeile „Konsistenz“).

**P3 (Folgerung 2, schärfer).** Löst dasselbe u beide Gleichungen auf einem Intervall, ist (g − g′)Cu = 0 und wegen J > 0 ist Cu ≠ 0, also g = g′; damit ist auch
eine gemeinsame Lösung ausgeschlossen. Geprüfte Auswege, keiner trägt: Umschreiben mit dem Zwang a³X⁰ = J (der Ansatz ersetzt T³ durch λa³, das ist auf der
Zwangsfläche keine Identität), Umdefinieren der Multiplikatoren, andere Eichung (N müsste konstant sein, damit M₀ konstant bleibt), Verschieben des Zeitursprungs,
Verschieben von M um ein Vielfaches von C, ρ_vac ≠ 0 (J müsste wie T² wachsen oder in endlicher Zeit divergieren). Die Voraussetzung ρ_vac = 0 ist unnötig.

**P4 (Herleitung von g_w, im Text oben nur zitiert).** Die Ψ_w-Variation gibt f = (q̇ − 3rb₀)/a^{3w} und L_Ψ = −fX⁰. Die a-Variation bei festem Ψ_w gibt
−3Na²(ρ_vac + 1/(κX⁰²)) + 3w a^{3w−1} L_Ψ = 0. Also g = −f/N = (1/w) a^{3−3w}(ρ_vac/X⁰ + 1/(κX⁰³)), und mit a^{3w} = J/X⁰ die Formel aus Satz 2.

**P5 (Satz 2, Reichweite).** (a) In Punkt 4 wird J > 0 für alle t aus Punkt 3 benutzt. (b) Bemerkung 2 gilt so nur für k ≤ ½: nur dort ist der Wachstumsexponent
1/(3k) bewiesen. Für k > ½ (also auch für das gerechnete W(−1)) liegt a nur zwischen den Ordnungen t^{1/(3k)} und t^{2/3}. (c) Nicht nur der Exponent, auch a → ∞
selbst ist durch das Vorzeichen von w gesetzt: es folgt allein aus der Ablesung a^{3|w|} = t/J mit 0 < J ≤ J_max. Die Kopplung trägt nur die Sperre bei. (d) „Für
w > 0 gilt a → 0“ heißt: solange die Lösung existiert und J > 0 ist; erreicht J null, endet die Ablesung dort. (e) Für w < 0 ist g_w < 0, der Ansatz aus Punkt 84 hat
g > 0. W(w < 0) ist also nicht „dieselbe Rückwirkung in anderer Potenz“. Die t-Potenz von g_w ist −2 − 1/w.

**P6 (Familie W(w) ist nicht kovariant).** Für w ≠ 1 ist nur die reduzierte Wirkung abgewandelt. Sie ist unter Zeit-Reparametrisierung invariant, verletzt aber die
Umskalierung x → cx, a → a/c: der Zahlenwert von a bekommt Bedeutung. Ein kovarianter Parent ist nicht angegeben, die unreduzierten Gleichungen sind für w ≠ 1 nicht
geprüft. Hinge das Gewicht an e = N a³ statt an a³, bliebe die Formel für g bei N = 1 gleich, aber N = 1 wäre keine freie Eichung mehr und Satz 2 überträgt sich
nicht. „Gewicht nur an a³“ ist eine eigene Setzung.

**P7 (Bemerkung 4, Bezeichnung).** Dort steht N für den Lapse (im Zusatzterm) und N² für die Norm tr u†u (in N⁴). Gemeint ist g = 1/(κt³) − λ_H (tr u†u)² t/J². Der
Zusatzterm 2λ_H tr(Ψ†Ψ)·1 in der Sondengleichung vertauscht mit M₀ und C; Lemma 0 und die Normerhaltung gelten weiter. Die Sperre gilt für beide Vorzeichen von λ_H.

**P8 (nachträglich, außerhalb der Familie: ein Potential, das den Ansatz genau erzeugt).** Für einen Zusatzterm −N a³ V(σ, X⁰) mit σ = tr Ψ†Ψ gibt dieselbe Rechnung
wie in E5 den Koeffizienten g = 1/(κX⁰³) − (σ ∂_σV − V)/X⁰ (von einem Gegenleser von Hand hergeleitet; V = λ_Hσ² gibt E5; die Algebra der folgenden Zeile in SymPy
geprüft, die allgemeine Formel selbst nicht im Werkzeug). Mit V = −X⁰ σ ln σ/(λ tr u†u) − 1/(κX⁰²) folgt genau g = X⁰/(λJ), der Ansatz aus Punkt 84, bei w = 1. Dieses
Potential ist rückwärts konstruiert und steht nirgends im Bestand. Folgen: „c1 nicht erfüllt“ gilt nur für die vorab festgelegte Familie; die Aussage „keine Wirkung
gibt den Ansatz“ wird nicht behauptet. Das Urteil nach der Vorab-Regel ändert sich nicht.
