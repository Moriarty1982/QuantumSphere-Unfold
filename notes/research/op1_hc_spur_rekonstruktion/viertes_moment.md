# Viertes Moment der Primzahlspur als Kandidat

Seien ν_d und ν_w das diskrete Maß und ein geglättetes Vergleichsmaß in derselben Spurvariable x. Mit demselben kompakten Fenster χ(x) setze M₄(ν) = ∫ x⁴χ(x) dν(x). Das Fenster macht die Momente endlich; über die unbeschränkte Primzahlspur wird keine ungefensterte Taylorreihe behauptet. Unter y = x/μ transportiert man beide Maße und dasselbe Fenster als χ_ph(y) = χ(μy).

Dann gilt M₄(ν_ph) = μ⁻⁴ M₄(ν). Die absolute Differenz D₄ = M₄(ν_d) − M₄(ν_w) erbt diesen Faktor. Die relative Korrektur D₄/M₄(ν_w) ist dagegen invariant. Dasselbe gilt bei Normierung auf das diskrete Moment. Bei einem in der neuen Koordinate festgehaltenen Fenster statt eines mittransportierten Fensters kommt zusätzlich eine Änderung der abgetasteten Primzahlpotenzen hinzu; die reine Potenzrechnung gilt dann nicht.

Der Koeffizient vierter Ordnung der gefensterten Laplace-Transformation ist M₄/4! und liefert damit denselben Kandidaten. Der reine Transport des vierten Moments erklärt eine mögliche Herkunft von μ⁻⁴, legt aber weder die Auswahl der vierten Ordnung noch den Vorfaktor y₁/(4π) der historischen dimensionslosen Korrektur fest. Eine unabhängige Herleitung müsste aus dem HC eine Auslese genau dieses Moments und eine Referenznorm liefern, die nicht mit demselben Faktor transformiert. Würde der Koeffizient einfach exponentiert und auf den alten Zielwert gesetzt, wäre das eine zusätzliche Wahl.

Die allgemeinen Aussagen folgen durch Variablentransformation des Maßes. Wolfram Language liefert Nullreste für die absolute und relative Skalierung an symbolischen Maßproben und prüft den Koeffizienten der Laplace-Reihe. Qiskit wurde mangels definierter Schaltung nicht eingesetzt.
