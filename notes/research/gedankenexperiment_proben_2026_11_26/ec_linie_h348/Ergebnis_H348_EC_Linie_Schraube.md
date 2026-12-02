# Ergebnis H348 (k575): Die Linie als Quelle in Einstein–Cartan – Zeitsprung der Schraube gegen die Ganghöhe der gekräuselten Wand

Stand 02.12.2026. Vorab-Notiz: `Vorab_H348_EC_Linie_Schraube.md` (Commit e101cb4, vor der Rechnung). **Großteils nicht blind** (Teil A ist
Standardwissen, Teil B folgt aus Dimensionsanalyse und H283); blind war nur der Zahlenvergleich in K-b.

## Urteil
**Trägt teilweise** (K-a erfüllt, K-b ergibt die Planck-Skala, kein Treffer an einer Skala des Bestands). Die Linie trägt in Einstein–Cartan
genau das gezeichnete Bild: Keil aus Energie, Schraube mit Zeitsprung aus Spin. Ihre Ganghöhe ist aber eine Planck-Länge, die Ganghöhe der Wand
hat gar keine eigene Länge. Beide gleichzusetzen wäre eine neue Setzung und gäbe keine Teilchenmasse; K = 2 folgt nicht.

## Befund
**Teil A (K-a, exakt, beide Werkzeuge).** Außenmetrik ds² = −(c dt + a dφ)² + dr² + (1 − 4Gμ/c²)² r² dφ² + dz²:
- Riemann-Tensor außerhalb der Linie identisch null (sympy: 0 Komponenten; Wolfram: Nullrest {0}). Außen ist alles flach, die Wirkung der
  Linie steckt nur in der Topologie: Keil Δ = 8πGμ/c² und Zeitsprung je Umlauf c·Δt = 2πa.
- Komar-Drehimpuls je Länge: |J| = a(1 − 4Gμ/c²)/4, also a = 4GJ/c³ (für μ → 0), Zeitsprung c·Δt = 8πGJ/c³.
- Stokes/Cartan: Steckt die ganze Änderung von e⁰ in der Torsion (T⁰ = de⁰ = κ S⁰, κ = 8πG/c⁴), so gilt a = 4G s/c³ mit s = innerer Spin je
  Länge (Gauß-Profil, a/s = 4 exakt in beiden Werkzeugen). Damit ist J = s: Innerer Spin wirkt außen wie Drehimpuls. Die Schraube ist ein
  Burgers-Vektor in Zeitrichtung.

**Teil B (K-b).** Für eine Linie aus Fermionen (Dichte n je Länge, s = nħ/2) ist c·Δt = 4π ℓ_P² n. Mit einer Fermion je Gang (n = 1/L) und
c·Δt = L folgt **L = 2√π ℓ_P = 3,545 ℓ_P**.
- Ganghöhe π/m wie H283: m = (√π/2) m_P = 1,08·10¹⁹ GeV; volle Spinordrehung 2π/m: m = √π m_P = 2,16·10¹⁹ GeV.
- Abstand zum Bestand: m_e Faktor 2·10²², m_τ 6·10¹⁸, v 4·10¹⁶, Λ^{1/4} 5·10³⁰; nur Planck-Masse innerhalb Faktor 10 (0,89 bzw. 1,77).
  Kein Treffer außer Planck.
- **Berichtigung der Vorab-Notiz:** Dort stand für die Variante 2π/m „L = √(2π) ℓ_P“. Falsch: Die Gleichung L = 4π ℓ_P²/L hängt nicht davon ab,
  wie L mit m zusammenhängt; L = 2√π ℓ_P in beiden Varianten, nur m verdoppelt sich. Das Urteil ändert sich nicht.

**Teil C (K-c).** Eine Fermion je reduzierter Compton-Länge: c·Δt/λ_C = 4π(m/m_P)² = 2,2·10⁻⁴⁴ (e), 9,4·10⁻⁴⁰ (μ), 2,7·10⁻³⁷ (τ). Der Zeitsprung
einer Teilchenlinie ist also verschwindend klein gegen ihre eigene Länge.
- Wand (H280/H283): Ganghöhe·m = π bei K = 2, invariant unter Umskalierung, keine Dimension außerhalb der Wand. EC-Linie: c·Δt·n = 4π(ℓ_P n)²,
  hängt an ℓ_P, also an G. Die Torsion liefert genau die „Größe mit eigener Dimension außerhalb der Wand“, die H283 vermisst hat, aber diese
  Größe ist G, und sie führt nur zur Planck-Skala.
- Kein dimensionsloser Parameter der Linie ist 2; Drehsinn und Stärke der Schraube sind frei (s beliebig). K = 2 folgt nicht.

## Was das für die Skizze heißt
- Teilbild 1 und 2 sind richtig: Energie je Länge gibt den Keil (Doppelbild), Spin je Länge den Zeitsprung. Teilbild 3 auch: Die zwei Arme
  kommen um Δt versetzt an, bei einer reinen Lichtlinie (Photonen, keine Torsion in Einstein–Cartan) gleichzeitig.
- Für eine Linie aus Teilchen ist der Zeitsprung um 37–44 Größenordnungen kleiner als die Compton-Länge. Sichtbar würde er erst bei Spin-Dichten
  von einer Planck-Einheit je Planck-Länge.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet:** Flachheit außen, Keil, Zeitsprung, a = 4GJ/c³ (Komar), J = s (Stokes mit T = κS), Skala L = 2√π ℓ_P aus der Gleichsetzung.
- **Gesetzt:** Einstein–Cartan W1/W2 (r81); Cartan-Gleichung in der Form T⁰ = κ S⁰ mit ∫S⁰ = s (Normierung des Spin-Tensors, Faktoren je nach
  Konvention bis 2); Spin längs der Linie; eine Fermion je Gang; die Gleichsetzung Zeitsprung = Ganghöhe der Wand (neu, nicht im Bestand).
- **Nachträglich:** Die Zahlen aus Teil C (10⁻⁴⁴ bis 10⁻³⁷) liegen in derselben Gegend wie die erinnerte Spanne „10⁻²⁶ bis 10⁻³⁶“ aus H344; sie
  haben aber eine andere Herkunft ((m/m_P)², nicht g_m² aus r50/H120c). Kein Befund.

## Folge
Register unverändert; OP5 offen, r56 unverändert (die Skala kommt von G, nicht aus dem Modell). Eine Wand mit eigener Länge entsteht nicht.
Möglicher Anschluss, nicht gerechnet: Ob die Tiefe x₈ (H345: Richtung der Zeit) mit dem Zeitsprung der Torsion zusammenfällt, bräuchte eine
Kopplung der Wand an e⁰, die im Bestand fehlt.

## Werkzeuge und Grenzen
Python (sympy: Christoffel, Riemann, Komar-Integral, Stokes; numpy: Skalen; `k575_test_h348.py`, `k575_out.txt`). Wolfram Language unabhängig
(`k575b_gegenprobe.wl`, `k575b_out.txt`: Riemann-Nullrest {0}, Komar a/|J| = 4/(1 − 4μ), Stokes a/s = 4, L = 2√π, Teil-C-Zahlen); Wolfram meldete
nur undefinierte Hilfssymbole. Qiskit und HDL nicht einschlägig. Grenzen: nur die gerade, statische Linie mit Spin längs der Achse; die
Normierung des Spin-Tensors (Dirac ½ħ) kann je nach Konvention einen Faktor 2 verschieben, das ändert die Skala um √2, nicht das Urteil.
