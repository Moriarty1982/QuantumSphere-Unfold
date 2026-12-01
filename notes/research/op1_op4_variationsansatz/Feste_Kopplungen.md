# Feste Kopplungen und der Grenzfall kleiner elektrischer Verschiebung

30.11.2026. Fortsetzung von Alle_Richtungen.md. Alle Kopplungen und Zentren der gemischten Wirkung bleiben auf ihren Referenzwerten. Wir lassen die elektrische Verschiebung D und die Shift-Ladungsdichte N als Randdaten zu. Der homogene Magnetfluss ist frei. Das Uhrenfeld und das Maxwell-Feld werden weiterhin im elektrisch dominierten gekreuzten Zweig betrachtet. Das frühere Uhrenfeld mit extern fixiertem Maxwell-Hintergrund ist eine andere Randaufgabe.

## Stationarität und lokale Antwort

Sei L=L(Y,S,x) die fest eingestellte Wirkungsdichte. Abkürzungen sind A=L_Y, C=L_S, T=L_x. Mit b=k_x/k₀, z=B/E, w=(b+z)/(1+bz), x=w² und S=E²−B² folgt aus den beiden räumlichen Variationen bei festem N und D

    D=2C E(1−z²),  N=2A Y/k₀,  DB=N k_x,  T ∂x/∂B=2CB.

Die Kombinationen folgen durch Eliminierung von T und gelten auch bei gemischten Suszeptibilitäten. Für die verwendete Wirkung ist C=1/2+0,25(x−x*) positiv im ganzen Bereich 0≤x<1.

Am Referenzpunkt ist die Hesse-Matrix nach (k₀,E,k_x,B) invertierbar. Der Zeitblock ist positiv definit. Der räumliche Block in diesen beiden Richtungen ist negativ definit, weil er die statische Rotationsnull nicht enthält. Der Satz über implizite Funktionen liefert damit einen stationären Zweig für hinreichend kleine unabhängige Änderungen von N und D. Die Ableitungen erhält man aus der inversen Hesse-Matrix mal den Einheitsquellen auf (N,D):

    ∂w/∂N bei D fest ≈ −0,1613229752,
    ∂w/∂D bei N fest ≈ −0,2053650087.

Eine Umgebung des Referenzpunkts behält auch die Allrichtungs-Lichtkegeleigenschaft. Die Zeitform und die Lichtkegel-Untergrenze sind dort strikt und stetig in Zustand und Richtung. Die statische Einschränkung bleibt in einer Umgebung negativ definit, während die volle statische Form wegen der gemeinsamen Rotation weiter genau dieselbe Art Nullrichtung hat. Die Kompaktheit der Richtungssphäre liefert eine gemeinsame Umgebung. Die Größe dieser Umgebung wurde nicht zertifiziert. Der Wert w bleibt entlang des Zweigs wegen seiner von null verschiedenen Ableitungen nicht fest.

## Gegenprobe mit endlicher Änderung

Bei festem N=N*=1,951543931668… ist die folgende Fortsetzung mit unveränderten Kopplungen gefunden:

| D | w |
|---:|---:|
| 1,005 | 0,548382295 |
| 1 | 0,549405600 |
| 0,995 | 0,550435610 |
| 0,98 | 0,553556535 |
| 0,75 | 0,599409481 |

Bei D=0,98 liefert die einzelne schräge Wellennormale (−1,0,−2)/√5 eine schnelle Wurzel c=1,011640506158 und einen negativen Eigenwert von M(1) von −0,018681837596. Wolfram reproduziert beides unabhängig bei hoher Präzision. In dieser Richtung allein liegt der numerische Lichtkegelübergang bei D≈0,9903944. Der Wert bestimmt nicht den ersten Übergang über alle Richtungen. Die Hauptachsen allein finden bei D=0,98 noch keinen negativen Lichtkegelwert. Im Wellenlauf wurden 256 weitere Richtungen zusätzlich zu den Achsen geprüft, solange der volle Zeit-/E-Block positiv blieb. Winzige imaginäre Anteile nahe der defekten Rotationsnull sind in der Ausgabe enthalten; sie werden nicht als nachgewiesene Instabilität bewertet.

## Der Zweig bei D→0

Bei D=0 gibt es für E>0, |z|<1 und C>0 keine Lösung der stationären Maxwell-Relation. Auf einem positiven nichttrivialen Zweig mit D→0 kann x auch nicht gegen 1 laufen. Denn b,z≤w, und aus dem festen N folgt Y≤N^(2/3)/(1−x)^(1/3). Die Invariante S=D²/[4C²(1−z²)] wächst für beschränktes D höchstens wie 1/(1−x). In T=L_x dominiert dagegen der negative Term −4Kx/(1−x)^3, während magnetische Stationarität T≥0 verlangt. Damit bleiben x von 1 entfernt und Y beschränkt. Es folgen E,B=O(D), k_x=O(D²) und im nichttrivialen Grenzfall T→0. Der exakt ausgerichtete Zweig b=z=0 hat ebenfalls E=B=0 im Grenzpunkt und wird hier nicht als nichttrivialer Zweig gezählt.

Für die formalen Grenzwurzeln ist zuerst Y aus (Y+m)√Y=N zu bestimmen, mit m=1+2·0,045(x−x*). Dann muss

    T₀(x) = g−4Kx/(1−x)^3+0,045(Y−1)−0,25 S*+3,14(x−x*) = 0

gelten. Diese Funktion ist strikt konkav: Mit a=0,045 folgt aus der Ladungsgleichung Y′=−4aY/(3Y+m) und 0<Y″≤2a²/m. Daher überwiegt die negative zweite Ableitung des Potentialterms. Die gegengeprüften Vorzeichen T₀(0)<0 und T₀(0,3)>0 sowie T₀→−∞ zeigen zwei einfache Wurzeln. Numerisch sind die zugehörigen Grenzverhältnisse w≈0,351425400 und w≈0,673081077. Die fortgesetzte Referenzlösung bei kleinen positiven D nähert sich der oberen Wurzel. Bei E=B=0 ist der Feldquotient selbst undefiniert. Der Endpunkt der multiplizierten stationären Gleichungen ist kein regulärer Vakuumzustand des Ansatzes.

## Warum beide Grenzäste einen positiven Block verlieren

Am oberen Grenzwert ist L_xx≈−5,37868. Bei festem Uhrenfeld gilt die führende elektrische Ableitung x_E∼−2x/E. Die Terme aus T=O(D²) sind in L_EE höchstens von Ordnung eins. Der führende Anteil L_xx x_E² divergiert negativ. Der positive Zeit-/E-Block geht daher vor dem Erreichen des Grenzwerts verloren.

Am unteren Grenzwert ist die Zeitableitungsform nach Reskalierung der elektrischen Abweichung im Grenzfall positiv. Das lässt sich mit einer radialen Testvariation δB=1 und δE=1/z+ε bei festem k_x sehen. Für δk₀=ε=0 ist δx=0, und die Lagrange-Krümmung entlang der radialen Änderung beträgt 2C(1/z²−1). In den Variablen (δk₀,ε/D) hat der Zeitblock als Grenz-Schurkomplement (D x_E)² T₀′(x₀)>0. Die gemischten Einträge zur radialen Variation sind O(D), da x vom gemeinsamen Feldmaß unabhängig ist und T=O(D²) gilt. Die Minimierung über die beiden Zeitvariablen ändert daher den radialen Wert nur um O(D²). In der Legendre-transformierten Energie kehrt sein Vorzeichen um:

    H_BB → −2C₀(1−x₀)/x₀ ≈ −6,46430.

Der untere Zweig scheitert damit an einer negativen magnetischen Energiekrümmung bei festem D,N,k_x. Python kontrolliert beide Vorzeichen bei D=0,003. Die beiden formalen Grenzzweige verlieren unterschiedliche Positivitätsbedingungen. Das ursprüngliche ungeladene Vakuumproblem wird in dieser Wirkung daher durch die nahe, lichtkegelverträgliche Umgebung des geladenen Referenzpunkts nicht gelöst.

## Reproduktion und Umfang

- `python -X utf8 -B notes/research/op1_op4_variationsansatz/feste_kopplungen.py`. [Laufmanifest](feste_kopplungen_lauf/manifest.json) und [Originalausgabe](feste_kopplungen_lauf/stdout.txt) enthalten Eingaben, Hashes und alle ausgewerteten Punkte. Bei einer ersten Zusatzkontrolle sprang der numerische Löser aus dem Definitionsbereich, wenn der kleine Boost der unteren Wurzel mit null initialisiert wurde. Die gespeicherte Rechnung verwendet dort den führenden asymptotischen Startwert.
- [Wolfram-Gegenprobe](feste_kopplungen_gegenprobe.wl) differenziert die planare Wirkung und berechnet die schräge Wellenrichtung und die beiden Grenzwurzeln separat. Keine Messdaten oder Quantenschaltung. Die analytische Umgebung ist lokal. Die numerische Tabelle beansprucht keine globale Fortsetzung oder exakte erste Lichtkegelgrenze. OP1 und OP4 bleiben offen.
