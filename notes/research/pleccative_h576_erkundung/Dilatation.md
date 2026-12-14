# Unitäre Realisierung der bedingten Scherung, 14.12.2026

Vorab 8fe39221, Erkundung nach Sonden.md. Der reelle Wandblock wird
in den Koordinaten (e0,e8) kodiert. Das ist eine gewählte Darstellung,
keine physikalische Identifikation der Wand mit dem Massenkern.

## Minimaler Filter

Für M=I+a(j+s i) mit a>0, s=±1 gilt det M=1 und tr(MᵀM)=2+4a².
Die Singulärwerte sind h=√(1+a²)+a und 1/h. Eine unitäre Kompression
hat Norm höchstens 1, deshalb ist M selbst ausgeschlossen. K=M/h
hat den größten möglichen gemeinsamen Vorfaktor. Die Defektmatrix
I−KᵀK hat Rang 1. Mindestens eine Hilfsrichtung ist nötig.

Wähle die Singulärwertzerlegung K=U diag(1,h⁻²) V mit U,V in SO(2).
Zwischen den beiden Kerndrehungen wird nur die zweite Koordinate mit
einer Hilfsrichtung um arccos(h⁻²) gedreht. Projektion in den Kern ergibt
exakt K. Damit genügen drei reelle Dimensionen. Die übrigen sind Zuschauer.

H570/k840 liefert für jedes r=1,…,15 exakt
T_r=(L_r+R_r)/2=|r⟩⟨0|−|0⟩⟨r|. Dies folgt auch aus der Antikommutation
verschiedener imaginärer Basiselemente. T_8 dreht den Kern, T_r mit r≠8
koppelt eine Zusatzrichtung an e0. Vierteldrehungen im Kern verlegen
diese Kopplung nach e8. Die Steuerung dieser Generatoren und der Winkel
wird vorausgesetzt. G,L8,R8,C,J_B,J_L,X erhalten den Kern. Ihre Algebra
allein kann den erforderlichen Austausch nicht erzeugen. Da G² Kern und
Richtungen spektral trennt, gilt dasselbe für jede mit G kommutierende
Unitäre. Die Konstruktion wählt keine der 14 Richtungen aus.

## Zwei Sonden und Messung

Nachtrag: Der Erfolgsprojektor ist schon P=(I+J_L)/2 aus H570.
Die +1-Auswahl liefert Mψ/‖Mψ‖ mit Wahrscheinlichkeit ‖Mψ‖²/h².
Der nichtselektive Schritt aus H579 verwirft diese Information.
Für die gewählte Aufteilung in oberstes Bit und drei Umgebungsbits
ergibt die partielle Spur bei reinem Eingang mit y=Kψ
yy†+(1−‖y‖²)|f⟩⟨f|, f=0 für r<8, sonst 1. Bei beiden Sonden ist
das Ergebnis gemischt. Eine deterministische Quantenoperation kann
die normierte Scherung für alle Eingänge auch allgemein nicht liefern:
Die gleichgewichtete Mischung der beiden rechten Singulärvektoren
würde I/2 ergeben, die ebenso gemischten normierten Ausgänge für die
um 45° gedrehte Eingangsbasis dagegen Gewichte proportional zu h²
und h⁻². Beide Eingangsensembles beschreiben dieselbe Dichtematrix.
Das schließt eine gezielte Präparation nur zweier bekannter Ausgänge
nicht aus.

Für v,w aus Sonden.md betragen die Erfolgsgewichte h⁻² und
(1+4a²)h⁻². Bei kohärenter gleichgewichteter Kennzeichnung der beiden
Sonden ist der Mittelwert die Erfolgswahrscheinlichkeit einer gemeinsamen
Filterung. Kein Produkt zweier unabhängiger Versuche. Das externe
Sondenlabel in der Qiskit-Prüfung benötigt ein weiteres Qubit außerhalb
der 16 Dimensionen. Der Quotient −J_k/(2J_j)=sa bleibt erhalten.

Bei a=0.03958848376825 ergibt sich 0.92679145, nach 98 einzeln bedingten
Schritten mit a/98 und jeweils erfolgreicher Rückprojektion 0.92677230.
Die normierten Endzustände sind gleich. Das ist keine 98-fache Potenz
derselben ungemessenen Unitären. Der Parameter a wird vorgegeben.

Reproduktion: python dilation.py. SymPy exakt, Qiskit und NumPy für beide
Vorzeichen und alle Hilfsrichtungen. Wolfram Alpha bestätigt 0.92389550787470
für v. Keine neue Modellregel, Seed 6 Zahlen, 1 Bit, 8 Setzungen, Register
unverändert, OP1 und Z2 offen.
