# Beweis zu H645: Sperre der Rückwirkung g = f(t)/(λJ)

Stand 24.12.2026, geschrieben nach der Vorab-Notiz (Commit 0bb6d3a), vor dem Gegenlesen.

## Voraussetzungen und Bezeichnungen
- u(t) ∈ ℂ^{n×m}; M₀, C ∈ ℂ^{n×n} hermitesch; C hat die verschiedenen Eigenwerte c₁ < … < c_r mit Spektralprojektoren P₁, …, P_r.
- f ∈ C¹([t₀, ∞)), f > 0; λ > 0.
- J(u) = Tr u†Cu (reell), N² = Tr u†u.
- Gleichung (G): i u′ = [M₀ + g·C] u mit g = f(t)/(λ J(u)), Anfangswert u(t₀) mit J₀ = J(u(t₀)) > 0.
- Für d ≠ 0: X_d = Σ_{(a,b): c_a − c_b = d} P_a [M₀, C] P_b. D sei die Menge der vorkommenden Differenzen d ≠ 0.
- κ = N² Σ_{d ∈ D} ‖X_d‖/|d| (Operatornorm).

## Satz
Die maximale Lösung von (G) existiert auf ganz [t₀, ∞), dort ist J > 0, und für alle t ≥ t₀ gilt
  |ln J(t) − ln J₀| ≤ λ κ · B(t), B(t) = 1/f(t₀) + 1/f(t) + ∫_{t₀}^{t} ( |f′(s)|/f(s)² + 2‖M₀‖/f(s) ) ds.
Für f(t) = t und ‖M₀‖ = 1 ist B(t) = 2/t₀ + 2 ln(t/t₀), also J(t) ≥ J₀ · e^{−2λκ/t₀} · (t₀/t)^{2λκ}.

## Beweis
**1. Lokale Lösung, Norm.** Auf der offenen Menge {J(u) > 0} ist die rechte Seite von (G) stetig in t und stetig differenzierbar in u (als reelles System), also lokal Lipschitz. Es gibt eine eindeutige maximale Lösung auf [t₀, T*) mit J > 0. Da M₀ + gC für reelles g hermitesch ist, gilt (Tr u†u)′ = Tr( i u†(M₀+gC)u − i u†(M₀+gC)u ) = 0. N² ist erhalten.

**2. Wechselwirkungsbild.** Auf [t₀, T*) sei θ(t) = ∫_{t₀}^{t} g(s) ds (g ist dort stetig) und v = e^{iθC} u. Dann
i v′ = −θ′ C v + e^{iθC}(M₀ + gC) u = e^{iθC} M₀ e^{−iθC} v =: M(t) v,
denn θ′ = g und C vertauscht mit e^{iθC}. M(t) ist hermitesch mit ‖M(t)‖ = ‖M₀‖. Ferner J = Tr v†Cv und Tr v†v = N².

**3. Ableitung von J.** J′ = Tr( (v′)†Cv + v†Cv′ ) = Tr( i v†M C v − i v†C M v ) = i Tr v†[M(t), C] v. Es ist [M(t), C] = e^{iθC}[M₀, C]e^{−iθC}.
Zerlegung: [M₀, C] = Σ_{a,b} P_a[M₀, C]P_b und P_a[M₀, C]P_b = (c_b − c_a) P_a M₀ P_b; für a = b ist das null. Wegen e^{iθC}P_a = e^{iθc_a}P_a folgt
[M(t), C] = Σ_{d ∈ D} e^{idθ} X_d, also
  J′ = Σ_{d ∈ D} e^{idθ} A_d, A_d(t) = i Tr v†X_d v.

**4. Schranken für A_d.** Für jede Matrix X gilt |Tr v†Xv| ≤ ‖X‖ Tr v†v. Also |A_d| ≤ ‖X_d‖ N². Weiter
A_d′ = i Tr( (v′)†X_d v + v†X_d v′ ) = i Tr( i v†M X_d v − i v†X_d M v ) = Tr v†[X_d, M] v, also |A_d′| ≤ 2‖M₀‖‖X_d‖N².
(A_d ist stetig differenzierbar, weil v es ist.)

**5. Kernidentität.** Es ist (e^{idθ})′ = i d θ′ e^{idθ} = i d (f/(λJ)) e^{idθ}, also e^{idθ} = (λJ/(i d f)) (e^{idθ})′. Einsetzen in Schritt 3 und Division durch J > 0:
  (ln J)′ = Σ_{d ∈ D} (λ A_d/(i d f)) (e^{idθ})′.
Partielle Integration von t₀ bis t < T* (alle Faktoren sind C¹):
  ln J(t) − ln J₀ = R(t) − I(t),
  R(t) = Σ_d [ λ A_d(s) e^{idθ(s)}/(i d f(s)) ]_{s=t₀}^{s=t},
  I(t) = Σ_d ∫_{t₀}^{t} e^{idθ} (λ/(i d)) ( A_d′/f − A_d f′/f² ) ds.

**6. Abschätzung.** Mit Schritt 4: |R(t)| ≤ λ Σ_d (‖X_d‖N²/|d|)(1/f(t₀) + 1/f(t)) und |I(t)| ≤ λ Σ_d (‖X_d‖N²/|d|) ∫ ( 2‖M₀‖/f + |f′|/f² ) ds. Zusammen |ln J(t) − ln J₀| ≤ λκB(t) für t₀ ≤ t < T*.

**7. Existenz für alle Zeiten.** Angenommen T* < ∞. B ist auf [t₀, T*] stetig, also beschränkt (f ist dort stetig und positiv, f′ stetig). Dann ist J ≥ δ := J₀ e^{−λκ max B} > 0 auf [t₀, T*). Wegen ‖u‖ = N und g ≤ max f/(λδ) ist u′ beschränkt, u(t) konvergiert für t → T* gegen ein u* mit J(u*) ≥ δ > 0. Die Lösung lässt sich über T* hinaus fortsetzen, im Widerspruch zur Maximalität. Also T* = ∞, und die Schranke gilt für alle t. ∎

**8. Der Lauf.** f(s) = s: |f′|/f² = 1/s², ∫_{t₀}^{t} (1/s² + 2/s) ds = 1/t₀ − 1/t + 2 ln(t/t₀), also B(t) = 2/t₀ + 2 ln(t/t₀) (mit ‖M₀‖ = 1).

## Bemerkungen
- **J₀ < 0** (T-Lesart): derselbe Beweis mit |J|; ln|J| erfüllt dieselbe Identität.
- **Andere Exponenten.** Für g = f/(λJ^p) gibt Schritt 5 J′/J^p = Σ_d (λA_d/(idf))(e^{idθ})′. Für p > 1 ist die linke Seite die Ableitung von −J^{1−p}/(p−1), also bleibt J^{1−p} beschränkt und J von null weg (Sperre). Für p < 1 ändert sich J^{1−p}/(1−p) nur um einen beschränkten Betrag; das schließt J = 0 nicht aus. Der Beweis gibt für p < 1 keine Sperre; ob J dann wirklich null erreicht, sagt er nicht.
- **Grobheit.** Die Schranke nutzt nur |e^{idθ}| = 1; sie ist für die Läufe um viele Größenordnungen zu pessimistisch.
- **Was der Satz nicht sagt:** nichts über die Herkunft der Rückwirkung, nichts über die Größe von J für große t (nur eine Potenzschranke nach unten), kein Wert für Λ.

## Nach dem Gegenlesen (24.12.2026)
Zwei unabhängige Gegenleser (Modell-Instanzen) fanden in Satz und Schritten 1–8 keinen Fehler und keine Lücke; beide prüften die Kernidentität an kleinen Zufallsbeispielen (≤ 10⁻¹⁰ bzw. ≤ 3·10⁻⁷). Präzisierungen des Wortlauts, der Beweis oben bleibt unverändert stehen:
1. **Exponenten:** „beschränkt“ heißt „auf jedem endlichen Zeitintervall, höchstens λκB(t)“; für J < 0 steht |J|^p. Für p > 1: J^{−(p−1)}(t) ≤ J₀^{−(p−1)} + (p−1)λκB(t). Für p < 1 gibt der Beweis noch J > 0, solange (1−p)λκB(t) < J₀^{1−p}; „keine Sperre“ heißt „keine für alle Zeiten“.
2. **Grobheit:** Die Aussage „um viele Größenordnungen zu pessimistisch“ gilt für die gerechneten Läufe der Saat 645 (k920, Teil b: |ln J − ln J₀| höchstens 3,4·10⁻³ der Schranke), nicht allgemein: in einem 2×2-Beispiel eines Gegenlesers wurde die Schranke zu 23 % erreicht, und in Zufallsbeispielen fiel |J| bis 10⁻⁵⁹ und kehrte um.
3. **Folge für Schwellen:** Der Satz schließt nur J = 0 aus. Dass J eine kleine Schwelle (10⁻⁶, 10⁻¹⁰) unterschreitet, widerspricht ihm nicht.
4. **J₀ < 0:** folgt direkt aus dem Satz für −C (gC bleibt gleich, κ auch).
5. **Schritt 8:** ‖M₀‖ ≤ 1 genügt. Für allgemeines f ist die untere Schranke J₀e^{−λκB(t)}; nach oben gilt trivial |J| ≤ ‖C‖N².
6. **Kontrolle für κ:** ‖X_d‖/|d| = ‖Σ_{c_a−c_b=d} P_aM₀P_b‖ ≤ ‖M₀‖, also κ ≤ |D|·‖M₀‖·N². Im Lauf: κ/N² = 2√(2/15)(2+√7) = 3,3928 ≤ 4.
7. **Hinweis zur Probe b:** A_d e^{idθ} = i Tr u†X_d u; θ fällt aus R und I heraus, wenn man in u rechnet.
