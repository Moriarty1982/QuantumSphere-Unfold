# Reelle Zeitauslese am ersten Spektralabstand

Auf der modellierten Leiter positiver kritischer Nullstellenhöhen y_n wird die Phase relativ zur ersten Höhe ausgewertet. Für die reelle Zeit τ=π/[2(y₂−y₁)] liefert der Realteil der relativen Phase die Gewichte cos[(y_n−y₁)τ]. Das erste Paar hat exakt Gewicht eins und das zweite exakt Gewicht null. τ ist die früheste positive Zeit mit dieser Null des zweiten Paars. Zur Konstruktion wird kein Wert des Lorentzfaktors eingesetzt.

Mit diesen Gewichten im quadratikbereinigten Paarlogarithmus ergibt sich auf der oberen verfolgten Wurzel:

| Zahl der Paare | Fixpunkt |
|---:|---:|
| 15 | 1,874530388982 |
| 25 | 1,874284889331 |
| 40 | 1,874132000693 |
| 60 | 1,874115006045 |
| 100 | 1,874120710947 |

Der Vergleichswert des historischen Ansatzes beträgt 1,86366225. Die reelle Zeitauslese verschiebt den Fixpunkt darüber; die Halbwertskonvention des vorherigen Filters lag darunter. Der reelle Filter eliminiert also wie der vorige das zweite Paar, legt aber andere Gewichte der folgenden Paare fest. Die Stichproben zeigen numerische Stabilisierung, keine rigorose Abschneideschranke.

Die hier getroffene physikalisch unbewiesene Wahl ist der Realteil des um die erste Phase demodulierten Signals und die früheste Null des zweiten Beitrags als Auslesezeit. Der Vergleich benutzt außerdem die bereits eingeführte Identifikation des gewichteten logarithmischen Rests mit dem Hopf-Exponenten. Die native HC-Messvorschrift dafür ist offen. Wolfram Language liefert die Gewichte und Fixpunkte der Stichprobe; Qiskit wurde mangels definierter Schaltung nicht eingesetzt.
