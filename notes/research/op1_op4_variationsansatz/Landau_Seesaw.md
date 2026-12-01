# Gekoppelte Ordnungsparameter mit elektroschwacher Neutrino-Auslese

30.11.2026. Analytische Erkundung nach Referenzfall.md. Der Registerwert β = 0,5494056 dient zur Kalibrierung. Die Feldidentifikation aus H296, die Rang-eins-Auslese und die Frage der relativen Familienorientierung aus den vorherigen Notizen werden hier in einem Zweifamilienmodell zusammengeführt.

## Das skalare Potential

Wir wählen zwei reelle, kanonisch normierte Skalarkomponenten p, q mit Massendimension 1 und einen gemeinsamen positiven Maßstab f. Die Inspiration ist die biquadratische Kopplung in Landau-Modellen. Als Potential wählen wir

    V = λ(p²+q²−f²)² + κ(p²−q²)² + h(p²−q²),   λ,κ > 0.

Die Quartik enthält den gemischten Term 2(λ−κ)p²q². λ fixiert den Radius, κ kostet Energie bei ungleichen Beträgen, h spaltet die quadratischen Koeffizienten. h ist ein vorzeichenbehafteter Parameter mit Massendimension 2. Die quartischen Terme sind unter Spiegelungen und Austausch der Komponenten invariant. Für h ≠ 0 bricht der quadratische Term den Austausch explizit.

Quadratische Ergänzung ergibt im Koexistenzbereich |h| < 2κf² das globale Minimum in den Beträgen,

    p²+q² = f²,    p²−q² = −h/(2κ).

Die Vorzeichen der Komponenten bleiben im skalaren Potential entartet. Die Hesse-Determinante am Minimum ist 256λκp²q² > 0, die Spur 8(λ+κ)f² > 0. Die beiden skalaren Massenquadrate sind bei kanonischem kinetischem Term auf diesem Zweig positiv. Im gekoppelten Zahlenbeispiel mit λ=2 und κ=f=1 sind sie ungefähr 5,9914 und 18,0086.

## Eichinvarianter Term und Familienauslese

Seien Φ=(p,q) ein reelles Familien-Dublett und Lₑ, L_μ die beiden elektroschwachen Leptondubletts, ebenfalls ein Dublett unter den gewählten Familienoperationen. Φ ist elektroschwach singulär. Ein einziger schwerer Majorana-Fermionzustand N_R ist unter beiden Gruppen singulär. Dann ist

    −(y/Λ_F) Σ_i Φ_i · bar(L_i) · H_tilde · N_R + h.c.

ein elektroschwach eichinvarianter Operator der Dimension fünf. Bar(L_i) hat Hyperladung +1/2, H_tilde = iσ₂ H* hat Hyperladung −1/2. Der Familienkoeffizient wird in diesem Term proportional zur Einheitsmatrix, wenn Spiegelung einer Komponente und Austausch der beiden Komponenten als Symmetrien des Terms vorausgesetzt werden. Die Wolfram-Gegenprobe löst die beiden Matrixbedingungen exakt. Für h ≠ 0 hat das Gesamtmodell die Austausch-Symmetrie nicht. Gleiche Yukawa-Koeffizienten werden am Baumordnungsniveau gewählt. Ihre Stabilität gegen Korrekturen und die Rückwirkung des unabhängig ausgerichteten geladenen Sektors sind offene Matchingfragen.

Nach der Higgs-Vakuumerwartung ist m_D = y v_H Φ/(√2 Λ_F). Der neutrale Massenblock hat den entkoppelten aktiven Vektor (−q,p) sowie einen Zweierblock aus der aktiven Richtung (p,q) und N_R. Im Grenzfall ‖m_D‖ ≪ M_N ergibt sich die leichte Rang-eins-Matrix −m_D m_Dᵀ/M_N. Als zusätzliche Voraussetzung legt der geladene Sektor den Elektronenvektor auf die erste Koordinate. Dann hat die nichtverschwindende leichte Eigenmasse in führender Seesaw-Ordnung die Auslese

    x = |U_e2|² = p²/(p²+q²) = 1/2 − h/(4κf²).

Die genaue aktive Norm im vollständigen schweren Massenblock weicht vom führenden Ergebnis ab. Ein schwerer Kanal gibt im leichten Zweifamilienmodell nur eine nichtverschwindende Masse. Die Zuordnung ihrer Eigenrichtung zur Spalte 2 und die Einbettung in drei Familien bleiben offen.

## Anschluss an die Felder des Companion

Der Vergleich mit H296 benutzt am Vakuum ein gemeinsames Umrechnungsmaß M_* und die Zuordnung p = B/M_*, q = √(E²−B²)/M_* im elektrisch dominierten Zweig. Sie liefert x = B²/E² = β². Die beiden Skalare sind im obigen Modell eigene Felder. Die Zuordnung zu den Feldgrößen des Companion, insbesondere die Herkunft des Beobachterrahmens und der signierten Magnetkomponente, folgt aus dieser Konstruktion nicht. Anders als beim ersten Referenzfall sind beide Skalaramplituden dynamisch. Eine Reduktion bei extern festem S ist eine andere Variation.

Der Registerwert verlangt h/(κf²) = 0,79261394675456. Dieser Wert liegt im Innern des Koexistenzintervalls (−2,2). p/f = 0,5494056 und q/f = 0,835555795078 im positiven Zweig. Der Zahlenfit bestimmt die Massenspaltung relativ zum quartischen Winkelterm. Das physikalisch hergeleitete Verhältnis sowie der Ursprung des geladenen Leptonprojektors sind weiterhin offen.

## Quellen und Gegenprobe

- [Stokes und Hatch, Coupled Order Parameters in the Landau Theory of Phase Transitions in Solids](https://iso.byu.edu/1991%20Stokes%20a.pdf), insbesondere Abschnitt 4.2 zum biquadratischen Term.
- [de Medeiros Varzielas, Neder und Zhou, Effective alignments as building blocks of flavor models](https://doi.org/10.1103/PhysRevD.97.115033), Beispiel für die Auslese von Flavon-Vakuumrichtungen durch Neutrino-Yukawa-Kopplungen.
- Python kontrolliert die kalibrierte Koexistenzlösung numerisch. Wolfram prüft den Gradienten, die positive Hesse-Matrix, die quadratische Ergänzung, das Seesaw-Polynom und die Familienbedingungen exakt. Nullvektoren und Nullreste sind symbolische Prüfresiduen. Der letzte Ausgabewert Null kommt von Print. Der Ansatz enthält keine Quantenschaltung oder Bandsteuerung. OP1 und OP4 bleiben offen.
