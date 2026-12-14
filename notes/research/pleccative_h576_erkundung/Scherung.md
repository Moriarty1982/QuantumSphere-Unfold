# Scherung und HC, 14.12.2026

Vorab 1c942bd58d, nicht blinde Erkundung nach Spektrum.md. Konvention
H551: j=diag(1,−1), i oben rechts +1, unten links −1, k=ji.
u=j+s i für s=±1. M=I+a u mit a=98Ω setzt Schrittzahl und Zeit voraus.

## Stränge

Für v=(1,−s) und w=(1,s) gilt Mv=v und Mw=w+2a v. Damit bleibt
der zugehörige Nullstrang H551 bei jedem a fest. Der Gegenstrang
dreht sich betragsmäßig um arctan(2|a|) und bekommt nach Normierung
das Gewicht 4a²/(1+4a²) im Nullstrang. Seine j-Plus-Population ist
1/2+2a/(1+4a²). Das ist kein linearer Winkelzuwachs. det M=1,
tr(MᵀM)=2+4a²: Die Abbildung ist nicht unitär für a ungleich null.
Normierte Projektorgewichte sind bedingte geometrische Größen,
keine ohne Zusatzregel realisierte Quantendynamik.

## Wörterbücher

H575 D1 und D3 schicken (c,b) auf cI+b g, mit g=j bzw. k.
Bei Linkswirkung von M und Skalarprodukt tr(XᵀY)/2 liegt das
Bild im Allgemeinen außerhalb des Wörterbuchs. Die orthogonale
Kompression liefert I+a σ_x bei D1 und I bei D3. Das Normquadrat
außerhalb ist a²(c²+b²) bzw. 2a²(c+s b)² für reelle Eingaben.
Auf dem vollen Wandmatrizenraum gibt der Plus-Projektor von L_g
für Eingang I nach Normierung 1/2+a/(1+2a²) bzw. 1/2−s a²/(1+2a²).
Bei β_S und s=+1 sind das 0.53946478 bzw. 0.49843765, gegenüber
0.48021093 beim früheren Rotationsansatz.

## Nachtrag nach der Rechnung

Die eindeutige Polarzerlegung M=QP hat Q=(I+s a i)/√(1+a²).
P=QᵀM ist symmetrisch, det P=1 und tr P=2√(1+a²)>0, also positiv.
Der Drehbetrag von Q ist arctan |a|, für das Register 0.035355032
und für k=4 0.039567822 rad. Letzterer liegt 0.00000947846 rad unter
dem Leptonwinkel 0.0395773. Nur den Drehanteil auszulesen wäre eine
neue Vorschrift. Insbesondere macht P den Effekt von Q auf dem
Nullstrang wieder rückgängig. Die Näherung folgt schon aus arctan a
nahe a und der rückwärts bestimmten Zahl 98.

Die Gegenstrangbeimischung 0.00622994 liegt nahe dem H579-Defekt
0.00625238. Das sind verschiedene Messgrößen. Für das tatsächliche
Gewicht p gilt beim k-Kanal der Varianzdefekt 4p(1−p), nicht p.

Reproduktion: python shear.py und python polar.py. SymPy exakt, Qiskit
prüft normierte Projektorwerte. Wolfram Alpha prüfte den Hilfswert
1/(2(1+4a²))=0.4968850316184. Keine Frame-Übersetzung. Seed unverändert
(6 Zahlen, 1 Bit, 8 Setzungen), OP1 und Z2 offen, Register unverändert.
