# Quadratischen Beitrag durch zwei Auflösungen eliminieren

Sei F(t) = log |ξ(1/2+it)/ξ(1/2)| wie in der vorherigen Gegenprobe. Für ein festes 0 < r < 1 setze K_r(t) = [F(t) − F(rt)/r²]/(1−r²). Das Gewicht r⁻² ist durch exakte Elimination des quadratischen Terms festgelegt. Die Division durch 1−r² normiert den verbleibenden quartischen Koeffizienten unabhängig von r. Für F(t) = a t² + b t⁴ + O(t⁶) folgt K_r(t) = b t⁴ + O(t⁶).

Die dyadische Probe vor Division durch 3/4 liefert einen quartischen Koeffizienten von rund −0,000013939724732. Der normierte Koeffizient ist damit rund −0,000018586299643. Unter t = y/μ beginnt dieser konkret definierte Vergleich bei μ⁻⁴, trägt aber y⁴ statt y. Die Auslese ist eine hier eingeführte Zweiskalenkombination, ohne Identifikation mit einem nativen HC-Observable.

Zur Gegenprobe wird der volle Ausdruck bei t = y₁/μ mit dem historischen Fixpunkt μ ≈ 1,86366225 ausgewertet. Für r = 1/3, 1/2, 2/3 ergibt K_r rund −0,074124, −0,075840, −0,078426. Der historische Exponent ist rund −0,049897. Der Vergleich benutzt den historischen Fixpunkt nur als gemeinsamen Auswertungspunkt. Er bestimmt ihn nicht. Am endlichen Auswertungspunkt hängt der Wert vom Auflösungsverhältnis ab, obwohl die führende Taylorordnung unabhängig davon ist.

Die Wolfram-Ausgaben halten die symbolische Elimination, die Konvergenzkontrolle bei drei kleinen Höhen und den endlichen Vergleich fest. Qiskit wurde mangels definierter Schaltung nicht eingesetzt.
