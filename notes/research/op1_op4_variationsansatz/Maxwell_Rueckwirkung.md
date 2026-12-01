# Rückwirkung des Maxwell-Felds auf den relativen Versatz

30.11.2026. Fortsetzung der Erkundung in Uhrenfeld.md. Dasselbe Uhrenfeld und dasselbe kalibrierbare V(x) werden verwendet. Das Maxwell-Feld erhält jetzt seine eigene Dynamik. Die Auswertung beschränkt sich auf konstante gekreuzte Felder und die homogene Energiebilanz im gewählten Referenzsystem.

## Wirkung und Randbedingungen

E_z=E>0, B_y=B, |B|<E, und k_0>0, k_x ist die vorzeichenbehaftete räumliche Kontravariantenkomponente des Uhrenfeldgradienten. Dann sind Y=k_0²−k_x², b=k_x/k_0 und z=B/E. Mit den gewählten Achsrichtungen gilt für den Beobachter

    w=B_u/E_u=(b+z)/(1+bz),    x=w²,
    L=(E²−B²)/2 + P(Y) − V(x).

Das Maxwell-Feld ist durch seine Feldstärke dargestellt. Der konstante Ansatz löst die lokalen Quellgleichungen für konstante konjugierte Größen. Für die Energieprüfung fixieren wir dagegen die Shift-Ladungsdichte N=∂L/∂k₀ und die elektrische Verschiebung D=∂L/∂E. Innerhalb des Ansatzes wird H=N k₀+D E−L nach k_x und B variiert. Diese Variation des homogenen B-Modus setzt Randbedingungen mit freiem Magnetfluss voraus. Bei festem Magnetfluss darf der entsprechende Modus nicht variiert werden. Die homogene Energieprüfung und die lokalen Maxwell-Gleichungen sind deshalb unterschiedliche Bedingungen.

## Gemeinsame stationäre Bedingungen

Wird nur das Uhrenfeld räumlich variiert, lautet die Bedingung 2P_Y k_x+V_x ∂x/∂k_x=0. Bei B=0 und b≠0 folgt daraus wie zuvor V_x=−P_Y k₀². Der magnetische Energiegradient beträgt am selben Punkt jedoch

    ∂H/∂B = −2 P_Y Y b/E .

Er ist für P_Y>0 und b≠0 ungleich null. Bleibt der magnetische Fluss bei null festgehalten, ist diese Variation durch die Randbedingung gesperrt. Wird sie zugelassen, verschiebt sich der stationäre Punkt.

Werden beide Gradienten auf null gesetzt, ergibt sich im elektrisch dominierten Zweig mit x>0 exakt

    D = E(1−z²),    DB = 2 P_Y Y b,    N = 2 P_Y Y/k₀.

Die erste Gleichung folgt aus der magnetischen Stationarität und dem Verhältnis der Ableitungen von x nach E und B. Die zweite folgt durch Eliminieren von V_x zwischen den beiden räumlichen Variationen. Das Vorzeichen von B ist für D>0 und P_Y>0 dasselbe wie das von b. Die Relation DB=N k_x ist ebenfalls eine unmittelbare Folge. Bei D=0 kann unter diesen Bedingungen kein strikter elektrisch dominierter stationärer Punkt mit E>0 und x>0 liegen. Der Fall E=B=0 ist wegen der Quotientendefinition und der vorausgesetzten elektrischen Dominanz außerhalb der betrachteten Karte.

## Weiterhin kalibrierbarer Zweig

Für den Zielwert w=β_sym>0 wählen wir die positive Achse. Dann b=(w−z)/(1−wz), und die zweite Bedingung liefert

    D² z/(1−z²) = 2 P_Y Y (w−z)/(1−wz).

Für D>0 und P_Y Y>0 hat diese Gleichung genau eine positive Lösung in 0<z<w. Links wächst der Ausdruck streng, rechts fällt er streng. Danach werden N und die notwendige Kopplung g aus der weiteren Stationaritätsbedingung bestimmt. Das setzt Y als Modellwahl. Ein externer gleicher N-Wert für verschiedene D wurde nicht vorausgesetzt.

Im Zahlenbeispiel P=Y/2+Y²/4, Y=1, K=0,1 und D=1 erhält man N≈1,95154, B/E≈0,375787 und b≈0,218790. Ihr zusammengesetztes Verhältnis w ist der eingesetzte Registerwert 0,5494056. Die Kopplung muss g/K≈9,25213 betragen. Bei D=0,5 bzw. 2 liegt g/K bei 5,65252 bzw. 13,95852. Ein universeller Zahlenwert wird damit nicht aus der Kopplung allein isoliert.

Die reduzierte Hesse-Matrix folgt aus der Legendre-Transformation als −L_ss+L_st L_tt⁻¹ L_ts, mit s=(k_x,B) und t=(k₀,E). Für D=1 lauten ihre Eigenwerte etwa 1,23432 und 4,64243. Für alle drei numerischen Beispiele sind sowohl der Legendre-Block als auch die reduzierte Hesse-Matrix in diesen Variationen positiv. Der Test betrifft die zwei homogenen Variablen im gekreuzten Ansatz. Räumliche Maxwell-Moden, die übrigen Polarisationen und ein vollständiger Stabilitätsnachweis sind offen. Die geladene Leptonbasis und der native Grund für die Identifikation des neutralen Flavons fehlen weiterhin.

## Prüfung

Python löst den stationären Zweig durch Bisektion und prüft die vier Ableitungen sowie die Hesse-Matrix numerisch. Beim ersten Lauf schlug der Residualtest wegen eines fehlenden Faktors 2 in der kombinierten Magnetgleichung fehl. Die gespeicherten Läufe benutzen die korrigierte Gleichung. Wolfram prüft die drei stationären Relationen, den Magnetgradienten am gehaltenen Punkt B=0 und die Hesse-Eigenwerte für D=1 aus der analytisch abgeleiteten Matrix. Symbolische Nullen sind Prüfreste. Das abschließende Null ist der Rückgabewert von Print. Keine Messdaten oder Quantenschaltung. OP1 und OP4 bleiben offen.
