# Die 98 im Operatorraum, 14.12.2026

Erkundung, Vorab f5a41ead. Die Zielzahl stammt rückwärts aus Transport.md.
H570 k840 legt die Basis fest. Reproduktion mit python sectors.py (SymPy, NumPy,
SciPy). Das Skript übernimmt nur den Definitionsblock von k840. Die ganzzahligen
Matrizen werden vor der exakten Rangrechnung auf Ganzzahligkeit geprüft.

## Übergänge

A und D seien die beiden 7-dimensionalen Charakterräume bei J_L=−1 und
J_B=+1 bzw. −1, S=A⊕D. Gezählt wird die Dimension der linearen Hülle von
P_A M P_D + P_D M P_A. Das ist weder der Rang von M noch eine Anzahl von
aufeinanderfolgenden Operationen. Die freie Obergrenze ist 49+49=98.

| M | Dimension |
|---|---:|
| Klein-Gruppe | 0 |
| Algebra von L8, R8, C | 2 |
| einzelne Links- und Rechtsmultiplikationen zusammen | 8 |
| Produkte zweier Multiplikationen zusammen | 98 |
| nur LL bzw. nur RR | je 56 |
| nur LR bzw. nur RL | je 98 |
| schiefsymmetrische Teile der Produkte | 49 |

Die Aufteilung nach Produktart und die Schiefsymmetrie sind nachträgliche
Kontrollen. L_i R_j bedeutet x ↦ e_i (x e_j), ohne Umklammern. Alle 16
Basiselemente sind zugelassen, eine Erweiterung gegenüber dem Kompensator.
Die 98 wird tatsächlich erreicht. LR und RL erzeugen nach Projektion denselben
vollen Raum. Bei orthogonalen infinitesimalen Bewegungen bestimmt der eine
Block den anderen als negatives Transponiertes.

## Zeitentwicklung und Phase

Auf S gilt R8=−L8, 2G=L8=:J, J²=−I. Die Algebra aus L8,R8,C hat dort
Basis I,J_B,C,J (Abschluss und Dimension geprüft). C und J tauschen A,D.
Die einzelnen Blöcke von G haben Rang 7 mit sieben gleichen Singulärwerten 1/2.
exp(tG)=cos(t/2)I+sin(t/2)J. Bei 2π ist dies −I und wirkt durch Konjugation
schon trivial, bei 4π ist es I. Für Zwischenzeiten bleibt der reine
Übergangsraum unter Konjugation im Allgemeinen nicht invariant.

Nachträgliche analytische Einordnung. Auf End(S) komplexifiziert hat G
auf dem Träger die Eigenwerte ±i/2 je siebenmal. Der Kommutator mit G hat
daher die Gewichte 0 (98), +i (49), −i (49). Reell also 49 gleichzeitig
rotierende Ebenen neben 98 festen Dimensionen. Die festen Dimensionen
sind nicht mit dem oben gezählten Übergangsraum gleichzusetzen.

Erhalten getrennte Transporte U,V die beiden Sektoren, wirkt der Hinweg
auf Hom(A,D) durch M ↦ V M U⁻¹ mit Determinante (det V/det U)^7.
Der Rückweg hat die reziproke Determinante. Das Produkt ist exakt 1,
auch bei komplexen Phasen. Eine gleichsinnige Addition von 98 Beiträgen
würde eine andere Kopplung voraussetzen. Weder diese Wirkung noch G
liefert eine Vorschrift zum 98-maligen Ablaufen des Kugelstreifens.

## Kontrolle mit gesetztem Faktor 98

φ=0.0395773 rad aus H576. Register ergibt 0.035369770313 rad, β_S aus
k=4 ergibt 0.039588483768 rad (Wolfram Alpha bestätigt). Rest +0.000011184
rad, relativ +0.0283 Prozent. Keine unabhängige Vorhersage, keine Aussage
zur statistischen Signifikanz. Kein Qiskit nötig für diese reelle Rangfrage.
OP1 und Z2 offen, Seed 6 Zahlen, 1 Bit, 8 Setzungen und Register unverändert.
