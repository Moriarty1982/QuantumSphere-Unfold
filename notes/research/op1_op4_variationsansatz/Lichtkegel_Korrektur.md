# Zwei-Ableitungs-Korrekturen am Lichtkegel

30.11.2026. Fortsetzung der Erkundung in Maxwell_Wellen.md und Rotationsmode.md. Derselbe stationäre Referenzpunkt D=1. Wir prüfen Änderungen der Suszeptibilitäten, deren Wert und erste Ableitungen am Hintergrund verschwinden. Dadurch bleiben Feldstärken, Uhrenfeldgradient, D, N und der zuvor kalibrierte Versatz gleich. Die Korrekturen ändern nur die quadratische Fluktuation. Der dispersive Term der vorherigen Erkundung trägt in den hier geprüften Grenzwerten kleiner Wellenzahlen nicht auf derselben Ableitungsordnung bei.

## Ein Kanal, den drei Invarianten nicht erreichen

Die drei Testinvarianten sind Y=k², S=|E|²−|B|² und P=E·B. Eine beliebige lokale Korrektur F(Y,S,P) mit verschwindendem ersten Differential ändert die quadratische Wirkung nur über die linearen Variationen dieser Invarianten. Wähle Wellennormale z, positive Minkowski-Lichtgeschwindigkeit c=1, transversale Amplitude A_x=1 und keine Uhrenamplitude. Die longitudinale elektrische Testamplitude ist z₀=B/E. Das gibt

    δE=(1,0,z₀),   δB=(0,1,0),   δk=0,   δk₀=0.

Alle drei linearen Variationen δY, δS und δP verschwinden exakt. Die Variation von x=B_u²/E_u² ist am Referenzpunkt etwa 0,65880678. Die volle quadratische Form auf dieser Testvariation beträgt −1,18166626 in den gewählten Einheiten. Eine Korrektur ausschließlich in Y, S und P kann diesen negativen Wert nicht ändern.

Ist der Block der gaußschen Nebenbedingung positiv, entspricht seine Elimination der Minimierung über die longitudinale elektrische Amplitude. Der reduzierte Wert am gewählten physikalischen Testvektor ist damit höchstens der negative Testwert der vollen Form. Ist auch die Zeitmatrix positiv definit, wechselt mindestens ein Eigenwert für hinreichend großes c zu positiv. Durch Stetigkeit liegt eine reelle Charakteristik bei c>1. Unter diesen Voraussetzungen reicht keine solche Suszeptibilitätskorrektur aus. Das Argument fixiert den Hintergrund und gilt nicht für Änderungen, die dessen stationäre Bedingungen verschieben.

## Eine Änderung der Krümmung in x

Wir wählen als nächstes

    ΔL = a V_xx(x*) (x−x*)²/2,   a ≥ 0.

Dies reduziert die ursprüngliche Potentialkrümmung entlang x. Die erste Variation verschwindet am selben Hintergrund. Das reduzierte Wellensymbol M_a(c) wächst bei festem c als quadratische Form monoton in a. Der unreduzierte Zusatz ist positiv semidefinit. Die Elimination der gaußschen Amplitude als Minimum erhält diese Monotonie. Dasselbe gilt für die führende Zeitmatrix im Grenzwert |c|→∞.

Entlang des Uhrenfeldgradienten x hat bei a=1,3 die statische Matrix M_a(0) einen positiven Eigenwert +0,13584857. Die statische Energie, die das negative Vorzeichen der Lagrange-Form trägt, hat damit eine negative Richtung. Gleichzeitig hat M_a(−1) einen negativen Eigenwert −0,15957314. Bei allen 0≤a≤1,3 bleibt aufgrund der Monotonie ein negativer Testwert bei c=−1 und damit eine schnellere Charakteristik als c=−1. Bei allen a≥1,3 bleibt aus demselben Grund die negative statische Energierichtung. Diese einzelne Korrektur kann daher bei festem Referenzpunkt die energetische Stabilität in diesem Kanal und eine Beschränkung auf den Lichtkegel nicht gleichzeitig liefern.

Die Nullstellen der beiden Determinanten zeigen die Reihenfolge noch genauer. In x-Richtung erreicht der statische Kanal null bei a≈1,25113150. Die negative schnelle Richtung erreicht c=−1 erst bei a≈1,74441412. Für a=1,3 findet die volle Dispersionsgleichung außerdem ein komplexes Paar c≈−0,130419±0,126216 i. Für a=2 ist die negative schnelle reelle Wurzel innerhalb des Lichtkegels und ein komplexes Paar bleibt vorhanden. Der monotone Ausschluss benutzt die statische Energie und behauptet nicht, dass jedes a mit negativer Energierichtung dasselbe komplexe Paar besitzt.

Damit sind zwei Arten einfacher Korrektur am Referenzpunkt geprüft. Für eine weitergehende Änderung bleiben insbesondere gemeinsame Suszeptibilitäten mit x und einer weiteren Invariante oder eine andere stationäre Wirkung möglich. Die zusätzliche räumliche Ableitung der Rotationsmode kann die hier verwendeten Vorzeichen bei langen Wellen nicht ändern. Der Mechanismus für den Registerwert und die native Familienzuordnung bleiben offen.

## Kontrolle

Python verwendet dieselbe kovariante Wirkung wie die Wellen-Erkundung und berechnet die Rang-eins-Aktualisierung, Lichtkegelvariation und Wurzeln. Wolfram baut die Testvariation direkt in die Wirkung ein und prüft Eigenwerte, Determinanten und komplexe Wurzeln mit hoher Präzision. Die Vorzeichen am Referenzpunkt sind numerisch gegengeprüft. Die algebraischen Aussagen zur Nullvariation und Monotonie sind unabhängig von der numerischen Suche. Der abschließende Nullwert ist der Rückgabewert von Print. Keine Messdaten oder Quantenschaltung. OP1 und OP4 bleiben offen.
