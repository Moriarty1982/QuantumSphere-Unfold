# Vorab-Notiz H652 (k927): Bleibt die Sperre des OP5-Sonden-Laufs, wenn der Heisenberg-Kompensator eine eigene Kinetik bekommt?

**24.12.2026, vor jeder Rechnung festgeschrieben.** Wahl des Autors vom 24.12.2026 (Karte „OP5: Kompensator mit eigener Kinetik“).
Hypothese, Kriterien und Urteil: Claude Fable 5.2. Rechnung und Gegenprobe: kleineres Modell mit SymPy, Python und Wolfram.
Geplante Runde v5-r169.

## Frage
H650 hat die Sperre (J = tr u†Cu erreicht nie null) aus dem Kompensator H mit Strafe λ_H Tr(H − Λ)² hergeleitet, aber nur
für „H ohne Kinetik“ (gesetzt): H wurde algebraisch eliminiert, H = Λ − γρ/(2λ_H a³). Der Bestand kennt einen kinetischen
Term des Kompensators aus der Krümmung, −(κ_c²/4) Tr(X_{μν}X^{μν}) mit X_{μν} = n_ν D_μH − n_μ D_νH und konstantem
Null-Vektor n (`sources/research/parts/hc-dynamics-and-geometry.tex` Z. 176–217; `analysis/HC_Null_Axis_Action_Check.md`:
L_HC = κ_c² Tr(T²)(n·∂h)²/2, „positive temporal inertia“ für homogene Profile, Rang 1). Hängt die Sperre an der Elimination?

## Aufbau (gesetzt)
Reduzierte OP5-Wirkung wie in k923/k925 (flach, homogen, oberer γ⁰-Eigenraum, u mit u†u = s·1₂, M → M + γH), dazu

  L_H = N a³ [ μ Tr(Ḣ²)/(2N²) − λ_H Tr(H − Λ)² ],

also nur die homogene zeitliche Trägheit des Kompensators mit einem Koeffizienten μ. Λ = 0, ρ_vac = 0, κ = 1 im Lauf.

## Hypothese
1. **Träger von μ (Handrechnung, nicht blind).** Für homogenes H(t) und A = 0 ist
   Tr(X_{μν}X^{μν}) = 2[n²(DH)² − (n·DH)²] = −2 a² |n^i|² Tr(Ḣ²)/N². Für zeitartiges n ohne Raumanteil ist der Term
   identisch null („H ohne Kinetik“ ist dann auf dem homogenen Zweig keine Setzung, sondern Folge). Für Null-n mit
   N n⁰ = 1 (im orthonormalen Rahmen konstant) ist a²|n^i|² = 1 und μ = κ_c² > 0 in der Normierung
   −(κ_c²/4)Tr(XX). Der zugehörige Spannungstensor ist ∝ n_μ n_ν und nicht isotrop; L_H oben behält nur den
   isotropen Anteil (gesetzt).
2. **Gleichungen (Handrechnung, nicht blind).** Mit P = μ a³ Ḣ/N:
   Ṗ = −N[2λ_H a³ (H − Λ) + γρ], ρ = u u†; i u̇ = N[M + γH + g C]u; a³ = J/X⁰;
   g = ρ_vac/X⁰ + 1/(κX⁰³) − p_H/X⁰ mit p_H = μ Tr(Ḣ²)/(2N²) − λ_H Tr(H − Λ)².
   Kontrolle: μ → 0 mit H auf dem Minimum gibt g aus H650.
3. **Bilanz (Handrechnung, nicht blind).** Mit m_tot = tr u†(M + γH)u und E_H = a³[μ Tr Ḣ²/2 + λ_H Tr(H − Λ)²] gilt bei
   N = 1, X⁰ = t, ρ_vac = 0: d(m_tot + E_H)/dt = −J̇/(κt³) + p_H J/t².
4. **Sperre bleibt (Handskizze, kein Satz).** Nahe J → 0 ist der kinetische Anteil von E_H gleich Tr P² t/(2μJ) und
   wächst wie 1/J, die rechte Seite der Bilanz integriert nur zu einer schwächeren Singularität. Solange Tr P² ≠ 0 ist,
   kann J nicht null erreichen, für beide Vorzeichen von μ. Der kinetische Term wirkt wie die Quartik aus H650
   (beides ∝ a⁻⁶, „steife“ Zustandsgleichung).
5. **Keine Expansion (nicht blind).** a³ = J/t und |J| ≤ ‖C‖ tr u†u gelten unabhängig von H. a³ t bleibt beschränkt.

## Kriterien
- **a (Herleitung, nicht blind).** SymPy und Wolfram leiten aus der reduzierten Wirkung, ohne N = 1 und X⁰ = t vorab
  einzusetzen, die Gleichungen aus Punkt 2 und die Bilanz aus Punkt 3 her und prüfen die Tensorrechnung aus Punkt 1
  (zeitartiges n: null; Null-n: Koeffizient). Erfüllt bei symbolischem Rest 0 in beiden Werkzeugen. Weicht ein
  Vorfaktor oder Vorzeichen von der Handrechnung ab, gilt das Werkzeug, und der Lauf benutzt die Gleichungen des Werkzeugs;
  a bleibt erfüllt, wenn g die Form (Bestandsteil ohne H) − p_H/X⁰ mit einem in Ḣ quadratischen Anteil behält.
- **b (Sperre im Lauf, blind).** Saat 650 und Startauswahl wie in k925 (dieselben 137 Starts, t₀ = ½), γ = 1, Start
  H(t₀) = −γρ/(2λ_H a³) (Minimum), P(t₀) = 0. Kern-Konfigurationen (λ_H, μ) = (½, 1), (½, 0,01), (½, 100), (5, 1).
  Läufe bis t = 8 ohne Näherung (nur exakte Integration der vollen Gleichungen; eine reguläre Umparametrisierung der Zeit
  ist erlaubt, eine adiabatische oder gemittelte Näherung nicht). Vor dem Lauf wird die Rechenzeit an drei Starts gemessen
  und im Ausgabetext vermerkt.
  **Erfüllt**, wenn in jeder Kern-Konfiguration mindestens 50 % der Läufe t = 8 erreichen und in keinem gerechneten
  Punkt irgendeines Kern-Laufs J < 10⁻⁸ ist. **Nicht erfüllt**, wenn in einem Kern-Lauf J < 10⁻⁸ erreicht wird (mit
  Schwellenzeiten für 10⁻⁶, 10⁻⁸, 10⁻¹⁰, die zusammenlaufen, als Beleg für eine echte Nullstelle). **Nicht
  entschieden**, wenn eine Kern-Konfiguration unter 50 % bleibt und kein J < 10⁻⁸ auftritt.
  Bericht je Konfiguration: Anteil fertig, min J/J₀, max |H|, min Tr P² an den Minima von J, a(8)/a(t₀), Erhaltung der
  Bilanz aus Punkt 3 (Integralform, relative Abweichung).
- **b′ (Rand-Konfigurationen, blind, Bericht ohne Wertung).** (−½, 1) (Strafe mit falschem Vorzeichen, H instabil),
  (−½, −1) und (½, −1) (kinetisches Vorzeichen umgekehrt); dazu (½, 1) mit Start H = 0, P = 0.
- **c (Grenzfall μ → 0, blind).** An den fünf Starts mit größtem J₀ und λ_H = ½: J(t) bei t = 1 und t = 2 für μ = 10⁻²
  und 10⁻³ gegen die Lösung von H650 mit c = γ²(tr u†u)²/(8λ_H) = 1. Erfüllt, wenn die größte relative Abweichung bei
  μ = 10⁻³ unter 10⁻² liegt und kleiner ist als bei μ = 10⁻².
- **d (Bestand, blind).** Erfüllt, wenn eine Fundstelle (d1) dem Kompensator auf einem homogenen kosmologischen Zweig
  oder im OP5-Parent eine zeitliche Kinetik gibt und dabei n festlegt (zeitartig oder null, mit Normierung), **und** (d2)
  Vorzeichen und Größe des Koeffizienten festlegt. Bekannt aus der Vorwissen-Prüfung: `HC_Null_Axis_Action_Check.md`
  gibt die Trägheit auf flacher, fester Raumzeit mit konstantem Null-n und nennt Koeffizient und Frequenz
  „unevaluated native couplings“; das allein erfüllt d nicht.
- **Wolfram-Gegenprobe:** Teil a symbolisch; Wertepaare J(t) an drei Starts, zwei Kern-Konfigurationen, t = 0,6, 1, 2
  (höchstens 64 Paare für die QAM-Akte).

## Urteil
- **trägt:** a, b, c und d erfüllt.
- **trägt teilweise:** a und b erfüllt, c oder d nicht (die Sperre hängt nicht an der Elimination von H, aber der
  Bestand legt die Kinetik nicht fest oder der Grenzfall stimmt nicht).
- **widerlegt:** a nicht erfüllt, oder b nicht erfüllt (die Sperre aus H650 hängt an „H ohne Kinetik“).
- **nicht entschieden:** a erfüllt und b nicht entschieden; dann wird berichtet, was gerechnet ist, ohne Urteil zu b.
Die Rand-Konfigurationen b′ gehen nicht in das Urteil ein.

**Erwartung:** trägt teilweise (a aus der Handrechnung, b aus der Skizze in Punkt 4, d nicht erfüllt). Für c ist keine
Erwartung festgelegt außer der Konvergenz selbst.

## Was auch bei „trägt“ gesetzt bliebe
Die Kopplung M → M + γH im OP5-Parent (H650 d1: keine Bestandsstelle), γ, λ_H, μ, Λ, die Richtung und Normierung von n,
der isotrope Anteil des kinetischen Terms, die Ablesung a³ = J/t. Keine Expansion (Punkt 5), kein Wert für Λ.

## Seed-Liste
Kein Eintrag kann durch diesen Test fallen. Geprüft wird, ob eine Annahme aus H650 („H ohne Kinetik“) entbehrlich ist.

## Frame und Werkzeuge
Sonden-Raum des OP5-Vergleichslaufs, t = Eigenzeit X⁰; Konvention F nicht berührt, nichts übersetzt. SymPy und Wolfram
für die Variation und die Tensorrechnung, Python (mit C-Integrator, falls nötig) für die Läufe, Wolfram für Wertepaare.
Qiskit nicht nötig (keine Schaltung).

## Vorwissen geprüft
- H650 (k925): Elimination, erhaltene Reinheit, g = 1/(κt³) + c·t/J²; Grenze dort ausdrücklich: „Mit Kinetik ist nichts
  gerechnet“; Steifheit der Läufe (Lehre: Rechenzeit vorab messen, keine Näherungen einführen).
- H648 (k923): g = 1/(κX⁰³) − (σ∂_σV − V)/X⁰ für Zusätze −N a³ V; Bemerkung 4 (Sperre für c·t/J², beide Vorzeichen).
- H645–H647: Sätze über die gesetzte Gleichung g = t/(λJ); a ~ t^(−1/3).
- `hc-dynamics-and-geometry.tex` Z. 176–260: Null-Kinetik, Rang 1, Vorzeichenfrage Re L_F gegen L_F†, E_H mit
  κ² n_ν D_μ X^{μν}.
- `analysis/HC_Null_Axis_Action_Check.md`: L_HC = κ² Tr(T²)(n·∂h)²/2, I_h = C(n⁰)², bedingte homogene Schwingung mit
  der Strafe, Frequenz nicht ausgewertet, flache feste Raumzeit, keine Kosmologie, keine OP5-Kopplung.
- `analysis/HC_Source_Backreaction.md` Z. 91: algebraische Elimination (aus H650 bekannt).
- H387, H600, H601: Kompensator-Quartik und Strafe, ohne Kinetik.
- Suche nach „Kinetik des Kompensators“, „temporal inertia“, „Null Kinetic“ in notes/, analysis/, sources/, wiki/: nur
  die genannten Stellen.
- Neu gegenüber dem Bestand: die Kopplung der homogenen Trägheit an den OP5-Zweig (a³ = J/t) und die Frage nach der Sperre.
