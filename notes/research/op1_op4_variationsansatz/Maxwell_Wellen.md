# Räumliche Wellen des Maxwell- und Beobachterfelds

30.11.2026. Fortsetzung der Erkundung in Maxwell_Rueckwirkung.md. Der homogene Hintergrund enthält ein elektrisches Feld in z-Richtung, ein Magnetfeld in y-Richtung und den räumlichen Uhrenfeldgradienten in x-Richtung. Der registrierte Wert wird mit derselben stationären Kalibrierung eingestellt. Wir prüfen die lokalen Wellen der gewählten Zwei-Ableitungs-Wirkung ohne Schwerkraft und ohne Leptonfluktuationen. Der homogene Hesse-Test allein hatte diese Frage offengelassen.

## Das Hauptsymbol mit gaußscher Nebenbedingung

Für allgemeine Störungen ist Y=k₀²−|k|², S=|E|²−|B|² und

    Q=|k₀ E+k×B|²−(k·E)²,
    x=1−SY/Q,
    L=S/2+Y/2+Y²/4−2Kx²/(1−x)²+g x.

Q/Y ist das quadrierte elektrische Feld im momentanen Ruhesystem des Uhrenfelds. Die linearen Wellen werden aus der Hesse-Matrix nach (k₀,k,E,B) bestimmt. Für Wellennormale n und c=ω/|q| können die Fourieramplituden bis auf gemeinsame Phasen geschrieben werden als

    δk₀=c π, δk=n π,
    δE=c A_T + d n, δB=n×A_T, n·A_T=0.

Die beiden Komponenten A_T und π sind drei dynamische Amplituden. Die longitudinale elektrische Amplitude d wird über die linearisierte gaußsche Gleichung eliminiert. Dazu wird das Schur-Komplement des zu d gehörenden Blocks gebildet. Das reduzierte Hauptsymbol ist ein symmetrisches quadratisches Matrixpolynom M(c)=M₀+cM₁+c²M₂. Die Nullstellen von det M(c) werden auf reelle Wellen und entartete Polarisationen geprüft.

## Befund am stationären Referenzpunkt

Für D=1 und K=0,1 werden entlang der drei Hauptachsen folgende Geschwindigkeiten gefunden. Die Lichtgeschwindigkeit im Hintergrundmaßstab ist eins.

| Wellennormale | Charakteristische Geschwindigkeiten |
|---|---|
| x, Richtung des räumlichen Uhrenfeldgradienten | −1,38469; −0,59514; −0,47830; 0,74674; 0,77002; 1,60342 |
| y, Richtung des Hintergrund-Magnetfelds | −0,77697; −0,62172; 0; 0; 0,62172; 0,77697 |
| z, Richtung des Hintergrund-E-Felds | ±0,62172; ±0,64642; ±1,66097 |

Die Zeitmatrix M₂ ist in diesen Richtungen positiv. Einige Charakteristiken der gewählten lokalen Wirkung liegen außerhalb des Minkowski-Lichtkegels. Auch bei D=0,5 und D=2 tritt dies auf. In je 176 zusätzlichen Stichprobenrichtungen an den drei gewählten Punkten findet die Numerik keine komplexen Wurzeln. Die Richtungsstichprobe ist kein Nachweis für alle Winkel. Die charakteristischen Geschwindigkeiten gehören zur abgeschnittenen lokalen Wirkung. Eine Aussage über die Frontgeschwindigkeit einer erweiterten Theorie würde weitere Information verlangen.

Als analytische Polarisation kann für Wellennormale z die entkoppelte Amplitude A_y berechnet werden. Mit z=B/E, b=k_x/k₀ und w=β_sym aus der Hintergrundlösung gilt

    c²(A_y) = (1−z/w) / [1−z/w + (z/w)(1−z²)/(1+bz)²].

Dabei ist 1+2V_xY/Q=1−z/w aus der magnetischen und skalaren Stationarität eingesetzt. Für 0<z<w liegt dieses c² strikt zwischen null und eins. Die schnelle Mode gehört zum anderen Polarisationsteil.

## Warum die doppelte Null eine einzelne Mode ist

Zum statischen y-Symbol gehört der Rotationsvektor (π,A_x,A_z)=(k_x,0,−B). Er bewegt das gekreuzte Hintergrundpaar infinitesimal durch eine Rotation um z. Die Skalar- und die Magnetrichtung rotieren gemeinsam. Die konstante elektrische Verschiebung zeigt weiter nach z. Die Rotation bleibt stationär und erfüllt die gaußsche Nebenbedingung. Die Ableitung dieser stationären Familie liefert deshalb eine Nullrichtung des statischen Symbols.

Das zählende Polynom in y ist gerade in c, weil der Hintergrund unter Spiegelung von y invariant ist, mit B als Axialvektor. Wolfram ergibt bei D=1 den nichtverschwindenden Koeffizienten von c² als 0,86949937318002, also genau eine doppelte Null. Die statische Matrix hat dort Rang zwei. Die zwei nichtverschwindenden Singulärwerte betragen ungefähr 1,51955 und 0,30673. Es gibt damit nur einen unabhängigen Nullvektor. In der üblichen räumlich skalierten Reduktion erster Ordnung ist die Doppelwurzel defekt. Die reine Zwei-Ableitungs-Wirkung ist an diesem Hintergrund in diesem Sinn nicht stark hyperbolisch. Die defekte Null liefert säkulares Wachstum in der skalierten Zeit |q|t, auch ohne komplexen Ausbreitungswert. Weitere Ableitungsterme oder eine zusätzliche Orientierung können diesen Kanal verändern, wurden hier aber nicht angenommen.

## Prüfbereich

Python differenziert die kovariante Wirkung mit mpmath und berechnet die reduzierten Eigenwerte mit NumPy. Wolfram baut die vier Wellenamplituden unabhängig in die Wirkung ein, eliminiert die longitudinale Amplitude und prüft am Punkt D=1 die sechs Wurzeln pro Achse, Rotationsrest, Rang und Nullmultiplizität. Der Rotationsrest liegt unter der angegebenen numerischen Chop-Schranke. Symbolische Absicherung dieses Rests folgt aus der Rotation der stationären Familie. Das abschließende Null ist der Rückgabewert von Print. Keine Messdaten oder Quantenschaltung. OP1 und OP4 bleiben offen.
