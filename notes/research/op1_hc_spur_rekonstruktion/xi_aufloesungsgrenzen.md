# Grenzfälle der Zweiskalenauslese

Für F(t) = log |ξ(1/2+it)/ξ(1/2)| und K_r(t) = [F(t)−F(rt)/r²]/(1−r²) sind die parameterfreien Grenzformen K₀(t) = F(t)−a t² mit a = F″(0)/2 und K₁(t) = t F′(t)/2−F(t). Die erste Form folgt aus der Entwicklung bei null und die zweite aus l’Hôpital bei r = 1. Diese Grenzwerte beseitigen weiterhin den quadratischen Term. Sie benötigen kein freies Auflösungsverhältnis.

Mit der vorigen Konvention β = exp(K)/√3 werden die Grenzformen an t = y₁/μ ausgewertet. Am historischen μ ≈ 1,86366225 ergibt sich für K₀ rund −0,07282190 und für K₁ rund −0,08730947. Der historische Exponent beträgt −0,04989725.

Für K₀ findet die numerische Wurzelsuche μ ≈ 1,17888628 und μ ≈ 1,76614878. Nachträglich wurden Vorzeichenwechsel auf [1,17; 1,19] und [1,76; 1,77] geprüft. Für K₁ konvergierte die anfängliche Wurzelsuche nicht; die ausgegebenen komplexen Iterationswerte werden nicht als Lösungen verwendet. Auf dem Raster von 1,10 bis 3,00 mit Schritt 0,01 liegt das maximale Residuum bei μ = 1,60 und beträgt rund −0,005891. Das ist eine numerische Rasteraussage und kein Beweis, dass keine reelle Wurzel existiert.

Beide Grenzfälle verfehlen den historischen Wert. Die Abweichung bleibt auch ohne ein frei gewähltes r bestehen. Die Untersuchung übernimmt die bedingte Annahme der vorherigen Probe, dass der Vergleich direkt den Exponenten des Hopf-Versatzes liefert. Eine native HC-Auslese wird damit nicht identifiziert. Qiskit wurde mangels definierter Schaltung nicht eingesetzt.
