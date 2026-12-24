# Vorab-Notiz H653 (k928): Bleibt die Sperre des OP5-Sonden-Laufs mit dem tatsächlichen Spannungstensor der Kompensator-Kinetik?

**24.12.2026, vor jeder Rechnung festgeschrieben.** Wahl des Autors vom 24.12.2026 (Karte „OP5: Lauf mit echtem
Spannungstensor“). Hypothese, Kriterien und Urteil: Claude Fable 5.2. Rechnung und Gegenprobe: kleineres Modell mit SymPy,
Python und Wolfram. Geplante Runde v5-r170.

## Frage
H652 hat dem Heisenberg-Kompensator H die Trägheit L_H = N a³[μ Tr(Ḣ²)/(2N²) − λ_H Tr(H − Λ)²] gegeben. Das setzt voraus,
dass der Null-Vektor n im orthonormalen Rahmen fest ist (N n⁰ = 1, a|nⁱ| = 1); der kinetische Teil hat dann den Druck
p = ρ. Die Zusatzrechnung in k927 (Variation nach der Metrik bei festem n_μ) gab aber T = diag(ρ, −ρ, ρ, ρ), mittlerer
Druck ρ/3. Die Kopplung g des Sonden-Laufs enthält den Druck (g ∋ −p_H/X⁰). Hängt die Sperre (J erreicht nie null) an der
gröberen Setzung p = ρ?

## Aufbau
Reduzierte OP5-Wirkung wie in k927, nur der kinetische Teil des Kompensators bekommt ein allgemeines Gewicht in a:

  L_H^(s) = N a³ [ μ a^(2s) Tr(Ḣ²)/(2N²) − λ_H Tr(H − Λ)² ],  s ∈ {−1, 0, +1}.

s = 0 ist H652. Λ = 0, ρ_vac = 0, κ = 1, γ = 1 im Lauf.

## Hypothese
1. **Woher s kommt (Handrechnung, nicht blind).** Metrik diag(−N², a₁², a₂², a₃²), H = H(t), A = 0,
   −(κ_c²/4)√(−g) Tr(X_{μν}X^{μν}), X_{μν} = n_ν D_μH − n_μ D_νH.
   - n_μ = (−1, 1, 0, 0) fest (kovariante Komponenten, wie bei der Variation „at fixed n“ im Bestand,
     `hc-dynamics-and-geometry.tex` Z. 353–357): Lagrange-Funktion κ_c² a₂a₃ Tr Ḣ²/(2N a₁); Drücke (−ρ, ρ, ρ) mit
     ρ = κ_c² Tr Ḣ²/(2N²a₁²); isotrop (a_i = a) Gewicht a¹, also **s = −1**, mittlerer Druck ρ/3.
   - n^μ = (1, 1, 0, 0) fest (kontravariant): κ_c² a₁³a₂a₃ Tr Ḣ²/(2N); Drücke (3ρ, ρ, ρ); isotrop a⁵, **s = +1**,
     mittlerer Druck 5ρ/3.
   - n im orthonormalen Rahmen fest: **s = 0**, Druck ρ (H652).
   Nur im Fall s = 0 bleibt n für alle a ein Null-Vektor; bei s = ±1 ist n nur bei a = 1 (in den gewählten Einheiten) null.
   In allen drei Fällen ist der Spannungstensor für s ≠ 0 anisotrop; die isotrope Reduktion mit einem a behält nur den
   mittleren Druck (gesetzt, wie die ganze reduzierte OP5-Wirkung nur ein a kennt).
2. **Gleichungen (Handrechnung, nicht blind).** P = μ a^(3+2s) Ḣ/N; Ṗ = −N[2λ_H a³(H − Λ) + γρ_u], ρ_u = u u†;
   i u̇ = N[M + γH + g C]u; a³ = J/X⁰;
   g = ρ_vac/X⁰ + 1/(κX⁰³) − p_H^(s)/X⁰,  p_H^(s) = (1 + 2s/3) μ a^(2s) Tr(Ḣ²)/(2N²) − λ_H Tr(H − Λ)².
   Bilanz bei N = 1, X⁰ = t, ρ_vac = 0 mit E_H = a³[μ a^(2s) Tr Ḣ²/2 + λ_H Tr(H − Λ)²]:
   d(m_tot + E_H)/dt = −J̇/(κt³) + p_H^(s) J/t².
3. **Sperre bleibt für alle drei s (Handskizze, kein Satz).** Für eine Kopplung g ≈ −c J^(−k) gilt dm = −g dJ, und
   beschränktes m hält J genau dann von null weg, wenn k ≥ 1 ist. Der kinetische Druck ist bei festem P
   ∝ Tr P²/a^(6+2s) ∝ (t/J)^(2+2s/3), also k = 2 + 2s/3 = 4/3, 2, 8/3 für s = −1, 0, +1. Die Schwelle k = 1 läge bei
   s = −3/2. Die Skizze hat dieselbe Lücke wie in H652 (Tr P² kann klein werden, γ tr(ρ_u H) kann groß werden).
4. **Keine Expansion (nicht blind).** a³ = J/t mit beschränktem J gilt für jedes s.

## Kriterien
- **a (Herleitung, nicht blind).** SymPy und Wolfram prüfen Punkt 1 (anisotrope Metrik, drei Wahlen für n: Lagrange-
  Funktion, drei Drücke, Energiedichte, isotropes Gewicht) und leiten aus der reduzierten Wirkung mit L_H^(s), ohne N = 1
  und X⁰ = t vorab einzusetzen, die Gleichungen und die Bilanz aus Punkt 2 für symbolisches s her. Erfüllt bei
  symbolischem Rest 0 in beiden Werkzeugen. Weicht ein Vorfaktor ab, gilt das Werkzeug, und der Lauf benutzt dessen
  Gleichungen; a bleibt erfüllt, wenn der kinetische Druck für n_μ fest im Mittel ρ/3 ist.
- **b (Sperre im Lauf mit s = −1, blind).** Saat 650, dieselben 137 Starts wie k925/k927, t₀ = ½, Start
  H(t₀) = −γρ_u/(2λ_H a³), P(t₀) = 0. Kern-Konfigurationen (λ_H, μ) = (½, 1), (½, 0,01), (½, 100), (5, 1). Läufe bis
  t = 8, exakte Integration der vollen Gleichungen (reguläre Umparametrisierung der Zeit erlaubt, keine adiabatische
  oder gemittelte Näherung, kein Ersatzverfahren zum Bestehen des Kriteriums). Derselbe Integrator, dieselben Toleranzen,
  dieselbe **Zeitgrenze 150 s je Lauf** und derselbe Extrapolations-Abbruch wie im Endlauf von k927 (im Ausgabetext mit
  Zahlen nennen). Ein abgebrochener Lauf zählt als „nicht fertig“.
  **Erfüllt**, wenn in jeder Kern-Konfiguration mindestens 50 % der Läufe t = 8 erreichen und in keinem gerechneten
  Punkt eines Kern-Laufs J < 10⁻⁸ ist. **Nicht erfüllt**, wenn in einem Kern-Lauf J < 10⁻⁸ erreicht wird und die
  Schwellenzeiten für 10⁻⁶, 10⁻⁸, 10⁻¹⁰ zusammenlaufen. **Nicht entschieden** sonst.
  Start 108 (J₀ = 5,09·10⁻⁷ in k927) wird wie dort behandelt und eigens genannt.
  Bericht je Konfiguration: Anteil fertig, min J/J₀, min Tr P² an den Minima von J (alle und nur tiefe Minima mit
  J/J₀ < 0,5), a(8)/a(t₀), Bilanz aus Punkt 2 in Integralform (relative Abweichung), Konvergenz an fünf Starts mit
  verschärfter Toleranz.
- **b′ (s = +1, blind, Bericht ohne Wertung).** Dieselben vier Konfigurationen.
- **c (Unterschied zu H652, blind, Bericht ohne Wertung).** Für (½, 1): Verteilung von min J/J₀ bei s = −1, 0, +1 an
  denselben Starts (Median, Minimum), und J(t = 2) im Vergleich an den fünf Starts mit größtem J₀.
- **d (Bestand, blind).** Erfüllt, wenn eine Fundstelle festlegt, wie n bei der Variation nach der Metrik gehalten wird
  (n_μ, n^μ oder Rahmen) **und** das für einen zeitabhängigen homogenen Kompensator oder einen kosmologischen Zweig
  anwendet oder dessen Spannungstensor angibt. Bekannt aus der Vorwissen-Prüfung: Z. 353–357 variiert „at fixed n, F“
  vor der Null-Einschränkung und gibt T ∝ n_μ n_ν für ein transversales Profil h(x, y) auf der pp-Welle; ob eine
  metrisch erzwungene Null-Bedingung gilt, lässt der Text offen. Das allein erfüllt d nicht.
- **Wolfram-Gegenprobe:** Teil a symbolisch; Wertepaare J(t) für s = −1 an drei Starts, zwei Kern-Konfigurationen,
  t = 0,6, 1, 2 (höchstens 64 Paare für die QAM-Akte). Vergleichsschwelle relativ 10⁻⁶; ein FAIL bleibt stehen.

## Urteil
- **trägt:** a, b und d erfüllt.
- **trägt teilweise:** a und b erfüllt, d nicht (die Sperre hängt in den Läufen nicht an der Setzung p = ρ, aber der
  Bestand legt den Spannungstensor für diesen Fall nicht fest).
- **widerlegt:** a nicht erfüllt, oder b nicht erfüllt (die Sperre aus H652 hängt an p = ρ).
- **nicht entschieden:** a erfüllt und b nicht entschieden.
b′ und c gehen nicht in das Urteil ein.

**Erwartung:** trägt teilweise (a aus der Handrechnung, b aus der Skizze mit k = 4/3 > 1, d nicht erfüllt). Für s = −1 ist
die Abstoßung schwächer als in H652; tiefere Minima von J werden erwartet, ohne Zahl.

## Was auch bei „trägt“ gesetzt bliebe
M → M + γH im OP5-Parent, γ, λ_H, μ, Λ, Richtung und Normierung von n, die isotrope Reduktion eines anisotropen
Spannungstensors (keine Scherung), die Ablesung a³ = J/t. Keine Expansion, kein Wert für Λ. Auch bei „trägt“ ist die
Sperre nur numerisch belegt, kein Satz.

## Seed-Liste
Kein Eintrag kann durch diesen Test fallen. Geprüft wird, ob eine Setzung aus H652 (p = ρ) für die Sperre nötig ist.

## Frame und Werkzeuge
Sonden-Raum des OP5-Vergleichslaufs, t = Eigenzeit X⁰; Konvention F nicht berührt, nichts übersetzt. SymPy und Wolfram
für Variation und Tensorrechnung, Python mit dem C-Integrator aus k927 für die Läufe, Wolfram für Wertepaare. Qiskit
nicht nötig (keine Schaltung).

## Vorwissen geprüft
- H652 (k927): Gleichungen für s = 0, Zusatz T = diag(ρ, −ρ, ρ, ρ) bei festem n_μ, Sperre numerisch, Grenze „kein Lauf
  mit dem anisotropen Spannungstensor“; Lehren: Zeitgrenze und Abbruch vorab festlegen, Behauptungen zum Spannungstensor
  vorab mit dem Werkzeug prüfen (hier: Punkt 1 ist Handrechnung und wird in a geprüft, bevor der Lauf startet).
- H650 (k925): Sperre aus der Elimination, g = 1/(κt³) + c·t/J².
- H648 (k923): Familie mit Dichtegewicht, g = 1/(κX⁰³) − (σ∂_σV − V)/X⁰; Bemerkung 4.
- `hc-dynamics-and-geometry.tex` Z. 176–260 (Null-Kinetik) und Z. 342–372 (Variation bei festem n, T ∝ n_μ n_ν für
  transversale Profile, „isolated off-shell geometry/stress match“).
- `analysis/HC_Null_Axis_Action_Check.md`: flache feste Raumzeit, keine Variation nach der Metrik.
- Suche nach „Spannungstensor“, „stress“, „energy-momentum“ zum Kompensator in notes/, analysis/, sources/: nur die
  genannten Stellen und H652.
- Nummern H653, k928, v5-r170 gegen origin/main und die Zweige vom 23./24.12. geprüft: frei.
