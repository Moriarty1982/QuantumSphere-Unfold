# Vorab-Notiz H286 (k503): Folgt das gleiche Gewicht von Schub und Drehung aus der Strömungslehre?

Stand 29.11.2026, vor der Rechnung. Anlass: Frage des Autors nach H285 („Woraus könnte es folgen? Hast du schon mal versucht, Strömungslehre
anzusetzen?“). Bezug: OP1; H276, H277, H280, H284, H285. Nummern H286, k503 gegen `main` und offene Zweige geprüft (frei).

## Frage
H285: u² = 0 (K = 2m) heißt „Schub und Drehung zählen gleich“. Das Gewicht ist gesetzt. Gibt die Strömungslehre einen Grund, und folgt die
Zuordnung Schub ↔ Verzerrung, Drehung ↔ Wirbel aus der Struktur?

## Vorwissen geprüft
- Suche in `notes/research/hilbert_shift_felder_2026_11_24/`, `notes/research/op1_*`, `notes/research/v4_10_0_w1/`, `wiki/` nach Strömung,
  Couette, Okubo, Wirbelstärke, Navier, Kelvin-Helmholtz, Beltrami, viskos, Haftbedingung, hydrodynamisch: Kein Ansatz der Strömungslehre an
  der Wand. „Beltrami“ steht im Bestand nur für den Beltrami-Koeffizienten des HC (k292, k297: μ = β_sym², Dilatation γ_L), nicht für
  Beltrami-Strömungen. Das Gewicht x : 1 dieser Ellipse war Eintrag der Liste H285 D4 (außerhalb des Fensters).
- H284 B: Ein ruhender Zustand (Kern von u) existiert genau bei u² = 0; dort als Umformulierung eingestuft. H284 C: Rand der Stabilität als
  Knick-Minimum mit frei gewählten Kosten. H284 W2: Die Wand mit gedrehter Spiegelrichtung ist im mitgedrehten Rahmen u_eff = m j + (K/2) i.
- H285: Auf der Höhenlinie ist die Drehung elliptisch (V_i), der Schub hyperbolisch (V_k); Null-Fluss bei gleichen Gewichten.
- Zurückgestellte Ideen I1 bis I6: kein Auslöser berührt.

## Suchrichtung (rückwärts)
Ziel: ein Grund für u² = 0. Notwendig: Er muss eine Gleichheit zweier Stärken ohne Feinabstimmung liefern, also als Randbedingung, als
Symmetrie oder als Endzustand einer Dynamik. Die Strömungslehre kennt drei solche Fälle: Haftung an einer Wand, Parallelströmung,
Relaxation auf den Rand der Stabilität. Daraus die Kandidatenliste.

## Wörterbuch (Teil S1)
Die Feldregel ψ′ = u ψ wird als Bahn eines Teilchens in einer ebenen linearen Strömung gelesen, u als Geschwindigkeitsgradient. Zu prüfen:
- Die spurfreien reellen 2×2-Matrizen (ebene, volumentreue Geschwindigkeitsgradienten) sind die Wandalgebra: antisymmetrischer Teil = i
  (Wirbel), symmetrischer Teil = j, k (Verzerrung). Q (Okubo-Weiss) = −u².
- Folgt die Zuordnung aus der Struktur? Maß: Vorzeichen der Killing-Form (kompakter gegen nichtkompakter Erzeuger) und Typ auf der Höhenlinie
  (elliptisch gegen hyperbolisch).

## Kandidaten (Liste fest)
- **S2 Haftbedingung.** Verschwindet die Geschwindigkeit auf einer Linie (Wand), so ist der Gradient dort τ ⊗ n; volumentreu ⇒ u² = 0. Umkehrung
  für lineare Strömungen. Fassung in drei Dimensionen und mit Divergenz. Frage: Ist „Haftung“ mehr als die Umformulierung aus H284 B?
- **S3 Gedrehte Verzerrung und Rayleigh-Kriterium.** (a) H280 als Strömung: Verzerrung, deren Hauptachsen sich drehen; (b) Rayleigh:
  Störungen in einer rotierenden Scherströmung, Matrix mit Coriolis-Anteil 2Ω und Scherung S, Quadrat −κ² = −2Ω(2Ω − S); Lage von κ² = 0 in
  den Gewichten (a, b) von H285. (c) **Relaxation auf den Rand:** Minimalmodell mit Rückwirkung, Antrieb und Dämpfung,
  ψ′ = (m j + (K/2) i − ν) ψ, m′ = γ (m₀ − m) − ε ψᵀ j ψ (die Störung zieht ihre Energie aus der Verzerrung; ohne Antrieb und Dämpfung ist
  |ψ|² + m²/ε erhalten). Gitter fest: K = 2; m₀ ∈ {0,5; 1,2; 2; 5}; γ ∈ {0,1; 1}; ε ∈ {0,1; 1; 10}; ν ∈ {0,3; 0,1; 0,03; 0,01};
  Start ψ = (1, 1)·10⁻³, m = m₀, Lauf fest bis s = 20000, Mittel über das letzte Zehntel. Blind: Endwert von m gegen
  √(K²/4 + ν²); Fixpunkt oder Schwingung; Verhalten für m₀ unter der Schwelle.
- **S4 Beltrami-Strömung.** v = m (cos Kz, sin Kz, 0): rot v = λ v, Helizität, Gradient. Bindet etwas K an m?
- **S5 Kelvin-Helmholtz an der Wand.** Scherschicht U = tanh(m s) (die Wand als Kink, H275). Neutrale Wellenzahl α_c der Rayleigh-Gleichung;
  Wellenzahl größter Anfachung (numerisch). Lesarten vorab fest: K = α_c, K = 2α_c, K = α_max, K = 2α_max, je mit Tiefe p₀ = ½ ln 3.
  Typfestlegung: Der Faktor 2 (Wellenzahl ↔ Drehrate eines Richtungsfeldes) ist eine Wahl; ein Treffer nur mit Faktor 2 zählt als gesetzt.

## Schon überschlagen (nicht blind)
- S1: (a i + b j + c k)² = b² + c² − a². Wirbelstärke 2|a|, Verzerrungsrate 2√(b² + c²), also Q = a² − b² − c² = −u². Die Killing-Form ist
  auf i negativ, auf j und k positiv; die Zuordnung Drehung ↔ Wirbel ist damit eine Eigenschaft der Algebra. Erwartet: Wörterbuch exakt.
  Gesetzt bleibt, dass ψ′ = u ψ eine Strömung ist.
- S2: (τ ⊗ n)² = (n·τ) τ ⊗ n; volumentreu heißt n·τ = 0. Erwartet: Satz gilt exakt, in jeder Dimension. Für lineare u ist „Linie in Ruhe“
  ⇔ Kern ≠ 0 ⇔ u² = 0, also H284 B in anderer Sprache. Neu wäre nur der Grund für die Ruhe (Zähigkeit).
- S3 (a), (b): Mit a = 2Ω − S/2, b = S/2 ist κ² = a² − b²; Rand bei S = 2Ω (keine absolute Wirbelstärke) oder Ω = 0 (reine Scherung).
  (c): Ein stationärer Zustand mit ψ ≠ 0 verlangt Anfachung = Dämpfung, also m² − K²/4 = ν², unabhängig von ε, γ, m₀. Ob die Dynamik ihn
  erreicht oder schwingt, ist nicht überschlagen. Erwartet: Für m₀ über der Schwelle endet m bei √(K²/4 + ν²), für m₀ darunter bleibt m = m₀
  (einseitig). Dann läge u² = ν² ≥ 0, also B/A ≤ 0 und die Lesart bei oder knapp unter ½ ln 3.
- S4: rot v = −K v für jedes m; v × rot v = 0 für jedes m und K. Erwartet: keine Bindung.
- S5: Für U = tanh y ist ψ = sech y mit α = 1 neutrale Lösung (Pöschl-Teller, ℓ = 1). Also α_c = m. K = m gibt u² = 3m²/4 und die Lesart
  0,5113 (dieselbe Zahl wie H284 D4), außerhalb. K = 2α_c trifft nur durch den Faktor 2.

## Kriterien
- **K1 (Wörterbuch):** Wandalgebra = ebene volumentreue Geschwindigkeitsgradienten, Q = −u² (symbolisch exakt), und die Zuordnung
  Drehung ↔ Wirbel, Schub ↔ Verzerrung folgt aus dem Typ der Erzeuger, nicht aus einer Wahl.
- **K2 (Mechanismus ohne Feinabstimmung):** Mindestens ein Kandidat liefert u² = 0 (oder u² → 0 in einem benannten Grenzfall) für ein offenes
  Gebiet seiner Parameter. Für S3 (c): auf dem ganzen Gitter mit m₀ über der Schwelle |m_Ende − √(K²/4 + ν²)| < 10⁻⁴.
- **K3 (Zutaten im Bestand):** Die Zutaten des Mechanismus (Haftung bzw. Zähigkeit; Antrieb, Rückwirkung und Dämpfung) sind Aussagen des
  Bestands, oder der Mechanismus greift bei der Tiefe ½ ln 3 ohne neue Setzung.
- **Urteil:** *trägt*: K1, K2 und K3. *trägt teilweise*: K1 und K2 (die Strömungslehre gibt die Zuordnung und einen Mechanismus, dessen Zutaten
  gesetzt sind). *widerlegt*: K1 oder K2 scheitert.
- **Erwartung:** *trägt teilweise*.
- **Look-elsewhere:** vier Kandidaten, in S5 vier feste Lesarten. Kein Parameter wird auf das Fenster [0,549074; 0,549784] eingestellt.
- **Welcher Wert als Erfolg zählt:** wie H275 bis H285 (½ ln 3 nur bei *trägt*; Zählpostulat nur bei |Δβ| < 10⁻⁶ ohne Zählsumme).

## Werkzeugwahl
Python (numpy, scipy, sympy) für das Modell S3 (c), die Rayleigh-Gleichung S5 und die Lesarten. Wolfram Language für die exakten Aussagen
(S1, S2, S3 (a) und (b), S4, neutrale Lösung S5) und als Gegenprobe des Modells mit NDSolve an ausgewählten Gitterpunkten. Qiskit und
HDL-Vergleich nicht einschlägig.

## Folge, vorab festgelegt
- *trägt*: Entscheidung über das Register beim Autor.
- *trägt teilweise* / *widerlegt*: Register bleibt beim Zählpostulat; Kurztext höchstens ein Satz; OP1 offen; keine Companion-Runde aus diesem
  Thread.
