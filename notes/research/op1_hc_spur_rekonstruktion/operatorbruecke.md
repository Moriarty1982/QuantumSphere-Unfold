# Operatorbrücke zur Spin-Zählspur

Rekonstruktion in einem gemeinsamen Spinraum H = ⊕_{j≥1/2} V_j mit jeweils einer Kopie pro Spin und fester Quantisierungsachse. Der Ausschluss von Spin 0 und die Multiplizität eins sind Voraussetzungen des verwendeten Punktierungsraums. Bezeichne den Spin-Casimir mit C = J² und setze A = √C und D = C − J_z². D ist in den Basiszuständen |j,m⟩ die Summe der beiden transversalen Varianzen.

Für d = j(j+1) − m² gilt d ≥ j. Gleichheit gilt genau für m = ±j. Zugleich gilt d ≥ |m|, mit Gleichheit bei denselben Zuständen. Die beiden Auswahlen lassen sich deshalb ohne separate Listen von Zuständen durch Spektralprojektoren desselben Operators formulieren:

- P_loc projiziert in jedem Spinblock auf das jeweilige Minimum von D. Äquivalent ist P_loc der Projektor auf den Kern von D² − J_z².
- P_glob projiziert auf das absolute Minimum 1/2 von D im angenommenen Punktierungsraum. Dieser Unterraum ist genau V_{1/2}.

Beide Projektoren kommutieren mit A. Die Spuren Tr(P_loc exp(−2πgA)) und Tr(P_glob exp(−2πgA)) ergeben damit exakt die beiden Summen aus r67. Die erste Auswahl minimiert pro Spin, die zweite über alle Spins. Das ist eine gemeinsame Operatorform der bereits in r63 beschriebenen Unterscheidung der Unschärfeminima.

## Abgleich mit der historischen HC-Spur

Für eine Übertragung aus der HC-Spur wären ein physikalisches Spintripel auf dem HC-Raum, die Identifikation der beiden Ausleseprojektoren mit P_loc und P_glob und die Identifikation des Spektralparameters mit dem dimensionslosen Flächengenerator A erforderlich. Eine hinreichende Form wäre eine Isometrie, die den Generator auf dem jeweiligen Spurträger mit A verschränkt und zugleich die Projektoren transportiert. Eine unitäre Äquivalenz, die auf beiden Sektoren sowohl Generator als auch Projektor erhält, ergibt gleiche Spuren. Sie kann daher den Unterschied der beiden Zählungen nicht von sich aus begründen.

Die frühe Quelle liefert die HC-Projektoren aus einer Involution und benennt die spektrale Spur mit L₀, aber keine solche Verschränkung. Insbesondere ergibt eine Involutionsparität allein keine Auswahl zwischen einem Minimum je Spin und dem absoluten Minimum. Die Rekonstruktion liefert eine überprüfbare Form der fehlenden Brücke, keine Ableitung der Identifikation aus dem HC. Der Faktor 2π im Exponenten gehört zur verwendeten Normierung. Er fällt aus dem Verhältnis heraus, wenn er beiden Spuren gemeinsam ist.

Wolfram Language kontrolliert die Faktorisierungen der Gleichheitsbedingung, die resultierenden Zustände in Beispielblöcken und die Normalisierung beim kleinsten Spin. Eine Quantenschaltung ist für diese Operatorrechnung nicht erforderlich.
