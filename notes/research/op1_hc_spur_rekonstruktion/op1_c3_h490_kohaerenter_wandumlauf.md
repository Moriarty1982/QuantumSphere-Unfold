# OP1 · Wandomlauf ohne Auswahl eines Ports

Verwendet wird der [H270-Zweierblock](op1_c3_h490_wandresonanz.md)
mit H=ωI+pσ_y+δσ_z, Ω=√(p²+δ²) und δ=ω/2−p₈. Wie
in der [vorigen Runde](op1_c3_h490_vorwaertspulse.md) ist
W=diag(3/2,−1/2) die angenommene Wandabbildung auf
dem Kern- und Richtungsport. Jetzt werden beide Ports
im nächsten Umlauf kohärent weitergeführt. Es wird
weder am Wandkanal noch danach ein Port projiziert.

Entferne für die Betragsrechnung die globale Phase.
Setze θ=Ωt, d=δ/Ω und
V=cosθ I−i sinθ (pσ_y+δσ_z)/Ω. Ein Umlauf ist M=VWV.
Er hat Determinante −3/4 und Spur

    T=cos(2θ)−2i d sin(2θ).

Seine beiden Eigenwerte sind genau dann im offenen
Einheitskreis, wenn

    16 (Re T)² + (16/49) (Im T)² < 1.

Dazu lässt man im Eigenwertpolynom z²−Tz−3/4 einen
Eigenwert z=e^(iφ) den Einheitskreis durchlaufen.
Die Identität T=z−3/(4z) ergibt die Randellipse
Re T=cosφ/4, Im T=7 sinφ/4. Im Inneren liegen beide
Eigenwerte im Einheitskreis, denn am Mittelpunkt
sind sie ±√3/2. Außerhalb liegt genau einer draußen,
wie am Punkt T>7/4 und durch Stetigkeit folgt.
Es gibt daher ein offenes Intervall von Pulszeiten
mit Abklingen genau dann, wenn |d|<7/8. Die
Pulsdauer des maximalen Hintransfers aus der vorigen
Runde liegt dagegen außerhalb des stabilen Bereichs.

Im resonanten Spezialfall δ=0 und θ=π/4 gilt T=0
und nach Cayley–Hamilton exakt M²=(3/4)I. Auf
symmetrischem Grad k ergeben zwei Umläufe somit
(3/4)^k I, bis auf die Taktphase. Nach n solchen
Doppelumläufen und relativer Normierung auf k=1
bleibt der ganze Grundblock erhalten. Der Fehler
auf der vollen Leiter ist (3/4)^n, auf der ungeraden
ist er (9/16)^n. Damit reicht in diesem Spezialfall
kohärente Rückführung beider Ports. Für allgemeine
stabile Parameter kann der führende Eigenmodus die
anderen Moden des Grundblocks relativ verdrängen.

Die Wandanwendung und die kohärente Rückführung im
Modell sind weiterhin herzuleiten. Der exakte
Erhalt des ganzen Grundblocks verwendet hier
Resonanz und die angegebene Pulszeit. Die absolute
Amplitude geht gegen null. Dies begründet weder
die Normierung im eingefrorenen Frame noch Z1.
