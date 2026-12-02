# Vorab-Notiz H348 (k575): Die Linie als Quelle in Einstein–Cartan – Zeitsprung der Schraube gegen die Ganghöhe der gekräuselten Wand

Stand 02.12.2026, vor der Rechnung. **Großteils nicht blind** (siehe unten). Anlass: Autor 02.12.2026, 08:44 MEZ („rechne das mal“) zur Skizze
`/mnt/project-files/zwei-sonden-bild/ec_linie_bild.png` (Linie mit Keil und Schraube). Frage aus der Skizze: Ist die Ganghöhe der Schraube um
eine Linie mit Spin dieselbe wie die der gekräuselten Wand (H280/H283)? Nummern: H348, k575 (gegen `main` und die offenen Thread-Zweige geprüft;
H347 und vorsorglich k574 gehören dem Vorzeichen-Thread).

## Vorwissen geprüft
- **H344 (k571):** W1/W2 (Einstein–Cartan, Setzung r81, Vorzeichen r01/H90); Torsion algebraisch, Kontaktterm −(3/16)κ j·j; Eichfelder koppeln
  nicht an Torsion ⇒ eine reine Lichtlinie (Photonen) erzeugt keine Torsion.
- **H280 (k497):** gleichmäßig gedrehter Spiegel θ = K s; u_eff² = 1 − K²/4; K = 2 ⇔ u² = 0 (Setzung). Ganghöhe der Spiegelrichtung 2π/K.
- **H283 (k500):** Ganghöhe = π / m (m = Spiegelstärke), keine eigene Länge; alle Lesarten invariant unter s ↦ λs, m ↦ m/λ. Eine Skala braucht
  eine Größe mit eigener Dimension außerhalb der Wand (r56).
- **H345 (k572):** HC-Ausgang = Schritt in der Tiefe x₈; Richtung der Zeit = Seite der Wand. Damit liegt die Lesart „Tiefe ≙ Zeit“ nahe.
- **r50/H120c:** g_m² ≲ 8,6·10⁻²⁷ (OP5-Vergleichsmodell), keine Torsionsgröße.
- Suche nach „Torsion“, „kosmische Saite“, „spinning string“, „8πG“ in `notes/research/`, `analysis/`, `wiki/`: nur die HC-Cartan-Analysen
  (`analysis/HC_Cartan_*`, Torsion als Lösungsbestandteil, keine Linienquelle); kein Vorbefund zur Linie mit Spin.

## Modell
Eine gerade Linie (z-Achse) mit Energie μ und innerem Spin s je Länge (Spin längs der Linie), außen Vakuum. Einstein–Cartan in 3+1:
Krümmung aus μ (Keil Δ = 8πGμ/c²), Torsion aus s (Cartan-Gleichung T = κ S, κ = 8πG/c⁴, außen null). Außenmetrik
ds² = −(c dt + a dφ)² + dr² + (1 − 4Gμ/c²)² r² dφ² + dz².

## Hypothese H348
(a) Die Außenmetrik ist außerhalb der Linie flach; der Umlauf um die Linie gibt den Zeitsprung c·Δt = 2π a, und aus der über den Querschnitt
integrierten Cartan-Gleichung folgt a = 4G s/c³, also c·Δt = 8πG s/c³ (Burgers-Vektor in Zeitrichtung).
(b) Für eine Linie aus Fermionen mit Dichte n je Länge (s = n ħ/2) ist c·Δt = 4π ℓ_P² n. Gleichsetzen mit der Ganghöhe der gekräuselten Wand
(L = π/m, eine Fermion je Gang, n = 1/L) legt eine Skala fest: L = 2√π ℓ_P (bzw. L = √(2π) ℓ_P mit Ganghöhe 2π/m für die volle Spinordrehung).
Das ist die Planck-Skala, nicht eine Skala des Bestands; die Gleichsetzung selbst ist eine neue Setzung.
(c) Die Torsion der Linie kennt keine Zahl 2 und keinen Drehsinn-Zwang: K = 2 folgt nicht.

## Entscheidungskriterien (vor der Rechnung)
- **K-a:** Riemann-Tensor der Außenmetrik symbolisch null (sympy und Wolfram); Zeitsprung 2πa; Stokes-Integral ∮e^t = ∫T^t gibt 8πG s/c³.
  Sonst ist (a) widerlegt und die Skizze falsch.
- **K-b:** Die aus der Gleichsetzung folgende Längen- bzw. Massenskala wird gegen den Bestand verglichen (m_e, m_μ, m_τ, v = 246 GeV, m_W,
  Λ^{-1/2}, Planck). Liegt sie innerhalb eines Faktors 10 an einer Bestandsskala außer Planck ⇒ Treffer (nur Hinweis, Gleichsetzung bleibt
  gesetzt). Liegt sie bei der Planck-Skala (Faktor < 10) ⇒ (b) trägt, und die Ganghöhe gibt keine Teilchenskala.
- **K-c:** Zusätzlich das Verhältnis c·Δt/λ_C für eine Fermion je Compton-Länge λ_C (e, μ, τ) als Zahl; erwartet 4π(m/m_P)² ≈ 10⁻⁴⁴ (Elektron).
  Dimensionsloses Gegenstück zur Wand: K-Wert, bei dem Zeitsprung je Umlauf und Ganghöhe gleich sind, falls definiert.
- **Gesamturteil:** trägt, nur wenn die Gleichsetzung ohne neue Setzung aus W1/W2 folgt und eine Skala des Bestands trifft; trägt teilweise,
  wenn (a) gilt und (b) wie erwartet eine Planck-Skala liefert (Struktur passt, keine Zahl); widerlegt, wenn (a) scheitert.

## Was nicht blind ist
(a) ist Standardwissen (rotierende/spinnende kosmische Saite, Torsionslinie in Einstein–Cartan), hier nur nachgerechnet. (b) und (c) folgen aus
Dimensionsanalyse und H283 im Kopf; das Ergebnis Planck-Skala steht vorab fest. Blind offen ist nur der Zahlenvergleich in K-b gegen die Liste.

## Werkzeuge
Python (sympy: Riemann der Außenmetrik, Stokes; numpy: Skalen), Wolfram (k575b) unabhängig symbolisch für Riemann, Zeitsprung und Skalen.
Qiskit und HDL nicht einschlägig.
