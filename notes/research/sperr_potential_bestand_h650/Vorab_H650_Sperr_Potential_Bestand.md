# Vorab-Notiz H650 (k925): Hat die Sperre des OP5-Sonden-Laufs einen Träger im Bestand? Der Heisenberg-Kompensator als Kandidat

**24.12.2026, vor jeder Rechnung festgeschrieben.** Wahl des Autors vom 24.12.2026 (Karte „OP5: Sperr-Potential im Bestand prüfen“).
Hypothese, Kriterien und Urteil: Claude Fable 5.2. Rechnung und Gegenprobe: kleineres Modell mit SymPy, Python und Wolfram.
Geplante Runde v5-r167.

## Frage
H648 ließ zwei Kandidaten offen, die J im OP5-Sonden-Lauf von null fernhalten: (K) die Kompensator-Quartik
−N a³ λ (tr Ψ†Ψ)², in H648 nur „in der einfachsten Form“ gesetzt und nachträglich bemerkt, und (L) das rückwärts gebaute
Potential V = −X⁰ σ ln σ/(λ tr u†u) − 1/(κX⁰²). Steht einer von beiden im Bestand?

Der Bestand hat den Heisenberg-Kompensator als hermitesches internes Matrixfeld H mit Sondenkopplung Ω = m·1 + γH und
Strafe λ_H Tr(H − Λ)² (`sources/research/parts/hc-dynamics-and-geometry.tex`, Zeilen 238–258; Quelle
S = Tr_spin[(1 ⊗ η_D)|Ψ⟩⟨Ψ|]). Die OP5-Wirkung (`analysis/OP5_Triadic_Sonde_Field_Equation.md`) hat eine „konstante interne
Massen- und Austauschmatrix M“ und kein H.

## Hypothese
Setzt man in der deklarierten OP5-Wirkung für die Massenmatrix die Bestandsform M → M + γH und fügt die Bestandsstrafe
−N a³ λ_H Tr(H − Λ)² hinzu (H ohne eigene Kinetik, Λ konstant), dann gilt auf dem reduzierten Zweig (flach, homogen, oberer
γ⁰-Eigenraum, u 3×2 mit u†u = s·1₂):

1. H ist algebraisch bestimmt: H = Λ − γρ/(2λ_H a³) mit ρ = u u†.
2. Tr ρ² = Tr (u†u)² = (tr u†u)²/2 ist erhalten. Die ausintegrierte Wirkung hat deshalb genau die Form (K) mit
   λ_K = −γ²/(8λ_H), **ohne Wahl eines Kanals**: g = 1/(κt³) + γ² (tr u†u)² t/(8λ_H J²) (bei ρ_vac = 0, N = 1, X⁰ = t).
   Der Zusatz in der Sondengleichung ist γΛ (in M aufgenommen) und eine globale Phase.
3. Damit greift Bemerkung 4 aus `Beweis_H648.md`: 1/J bleibt für alle Zeiten beschränkt, für beide Vorzeichen von λ_H.

Handrechnung für 1 bis 3 liegt vor (nicht blind).

## Kriterien
- **a (Herleitung, nicht blind).** SymPy und Wolfram leiten aus der reduzierten Wirkung mit H und Strafe, ohne N = 1 und
  X⁰ = t vorab einzusetzen (wie k923), die Punkte 1 und 2 her: Formel für H, Erhaltung von Tr ρ², Kopplung g, Zusatzterm
  in der Sondengleichung als Vielfaches der Eins auf u. Erfüllt bei symbolischem Rest 0 in beiden Werkzeugen. Weicht ein
  Vorfaktor oder Vorzeichen von der Handrechnung ab, gilt das Werkzeug; a bleibt erfüllt, wenn g die Form
  1/(κt³) + c·t/J² mit einer von null verschiedenen Konstanten c behält.
- **b (Sperre im Lauf, Zahlen blind).** Frische Saat 650, Startauswahl wie in k923 (dieselbe Prozedur, t₀ = ½, κ = 1,
  ρ_vac = 0, Λ = 0), Läufe bis t = 32, für c ∈ {1, 0,1, 0,01, −1} (c = γ²(tr u†u)²/(8λ_H)). Erfüllt, wenn in keinem
  Lauf J die Schranke aus Bemerkung 4 verletzt und für jedes c mindestens 90 % der Läufe t = 32 erreichen. Kontrolle c = 0:
  J fällt in allen Läufen unter 10⁻⁸. Zusatz ohne Wertung: Λ zufällig positiv semidefinit (Norm 1, in M aufgenommen).
  Angesagt: in der Ablesung a³ = J/t ist a(32) < a(t₀) in allen Läufen, Exponent nahe −⅓ (Sperre ohne Expansion).
- **c (Kanal).** H auf einen Unterraum 𝒞 hermitescher Matrizen eingeschränkt (orthonormale Basis X_k, H = Σ h_k X_k):
  die Quartik wird ‖P_𝒞 ρ‖². Gerechnet werden 𝒞 = alle (9 Dimensionen), {1}, spurfrei (8), {C}, {M}, {1, C}, {C, M}.
  Angesagt: „alle“, {1} und „spurfrei“ geben die Sperre in allen Läufen (‖P_𝒞 ρ‖² konstant, Faktoren ½, ⅓, ⅙ von
  (tr u†u)²); {C} gibt keine Sperre (Beitrag linear in t, wie H648). {M}, {1, C}, {C, M}: nicht angesagt (blind).
  **c ist erfüllt, wenn die Bestandsform (𝒞 = alle hermiteschen Matrizen) die Sperre gibt**, also ohne Kanalwahl. Die
  übrigen Kanäle sind Bericht.
- **d (Bestand, blind).** Erfüllt, wenn eine Fundstelle (d1) das M der OP5-Sonden-Wirkung mit Ω = m·1 + γH gleichsetzt
  oder den Kompensator mit seiner Strafe in den OP5-Parent stellt, **und** (d2) H dort ohne eigene Kinetik führt oder die
  Krümmungsterme κ² n_ν D_μ X^{μν} auf dem homogenen Zweig verschwinden lässt. Vorzeichen und Größe von γ²/λ_H werden
  berichtet, nicht gewertet.
- **e (Kandidat L, blind).** Suche nach einem Term der Form σ ln σ (oder Entropie der Sondendichte) mit Vorfaktor X⁰ im
  Bestand. Bericht; erfüllt nur bei einer Fundstelle.

## Urteil
- **trägt:** a, b, c und d erfüllt.
- **trägt teilweise:** a, b und c erfüllt, d nicht (die Sperre folgt aus der Bestandsform des Kompensators, aber der Bestand
  koppelt ihn nicht an den OP5-Lauf).
- **nur umbenannt:** a erfüllt, aber b oder c nicht (die Sperre hängt an einer Kanalwahl oder hält im Lauf nicht).
- **widerlegt:** a nicht erfüllt.
Kandidat L geht nur über e ein und ändert das Urteil nicht nach unten.

**Erwartung:** trägt teilweise. a und c aus der Handrechnung, b aus Bemerkung 4; für d ist aus H648 bekannt, dass „keine
Stelle den Kompensator an den OP5-Lauf koppelt“ (dort nur für H387 und H601 geprüft, nicht für `hc-dynamics-and-geometry.tex`).

## Was auch bei „trägt“ gesetzt bliebe
γ, λ_H (Größe und Vorzeichen), Λ, „H ohne Kinetik“, die Ablesung a³ = J/t. Die Sperre gibt nach H648 keine Expansion
(a → 0). Kein Wert für Λ. H645 bis H647 betreffen weiter die andere, gesetzte Gleichung g = t/(λJ).

## Vorwissen geprüft
- H648 (k923): Satz 1, E5 (g für die Quartik mit Q = 1 und Q = C), Bemerkung 4 und P7/P8 in `Beweis_H648.md`; d dort:
  keine Stelle trägt w ≠ 1; H387/H601 koppeln nicht an OP5.
- H387 (k615): ausintegrierter Kompensator gibt V_ind = −g Σ_X ⟨z, Xz⟩², g = γ²/(4λ_H); auf dem Kern hängt die Lage am
  Kanal; Kanal und Vorzeichen von λ_H im Bestand nicht festgelegt. Dort ein Vektor z, keine Dichtematrix mit erhaltener Reinheit.
- H600, H601: Kompensator als Strafe auf das Feld bzw. Mittelfeld der Quartik; der Bestand setzt die Strafe nur auf das Hilfsfeld.
- `hc-dynamics-and-geometry.tex` 213–270: Ω = mI + γH, Strafe, E_H = κ² n_ν D_μ X^{μν} − 2λ_H(H − Λ) − γS.
- `analysis/OP5_Triadic_Sonde_Field_Equation.md`: u 3×2, u†u = s·1₂ erhalten, M konstant gesetzt, a³t = J beschränkt.
- Punkt 76 (kein Bounce), Punkt 84 (Ansatz a³ = λJ/t), H645–H647.
- Neu gegenüber H648: dort war Q = 1 eine gesetzte einfachste Form. Hier ist die Behauptung, dass die volle Matrixform des
  Bestands wegen der erhaltenen Reinheit von selbst auf Q = 1 führt.

## Frame und Werkzeuge
Sonden-Raum des OP5-Vergleichslaufs, t = Eigenzeit X⁰ der deklarierten Wirkung, Konvention F nicht berührt, nichts
übersetzt. SymPy und Wolfram für die Variation, Python (Integrator wie k923) für die Läufe, Wolfram für Wertepaare.
Qiskit nicht nötig.

## Seed-Liste
Kein Eintrag kann sinken: die Rückwirkung ist kein Seed-Eintrag, und γ, λ_H, Λ sind freie Größen des Bestands. Erwartet:
Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen). Register v5.16.0 unverändert, OP5 bleibt offen.
