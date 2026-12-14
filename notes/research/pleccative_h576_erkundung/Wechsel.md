# Kohärenter Wechsel zwischen den Wörterbüchern, 14.12.2026

Vorab 603f2823. Erkundung nach Polarmittel.md. H575 k848 mit den
Wandmatrizen aus H551. D1(c,d)=cI+d j, D2(c,d)=cI+d i, D3(c,d)=cI+d k.
Frobeniusprodukt mit Faktor 1/2. Das äußere komplexe i ist von der
reellen Matrix i zu unterscheiden. Die QAM-Deklarationen zu H575
liefern keine hier gefundene verbindliche Schaltfolge.

## Projektion und Wechsel

Die orthogonale Projektion von D1 auf D2 hat Rang eins. Mit vorgeschalteter
Scherung M=I+a(j+s i) links oder rechts wird die Koeffizientenmatrix
[[1,a],[s a,0]]. Die Spalten sind bei a≠0 nicht orthogonal, also auch
nach gemeinsamer Normierung kein isometrischer Transfer.

Für h=k seien P±=(Id±Ad(h))/2. Der Operator T=P+ + R(k)P− lässt
I und k stehen und vertauscht j und i, da jk=i und ik=j.
Er ist orthogonal und T²=Id. Somit T D1=D2 und T D2=D1 ohne Verlust.
Die Variante mit L(k) dreht das zweite Vorzeichen um. Beide kommutieren
mit der linearen Konjugation κ. Eine Messung der Parität zwischen den
Schritten vernichtet die Kohärenz. In der Qiskit-Kodierung der vier
Matrixeinträge in Zeilenfolge ist T durch H auf beiden Qubits, CZ,
H auf beiden und X auf Qubit 0 gegeben. Die erste Prüfung ohne letztes
X scheiterte, die korrigierte Gesamtmatrix stimmt. Vier Superpositionen
kehren zurück, bei nichtselektiver Paritätsmessung beträgt die Reinheit
für alle vier 1/2.

Der HC-Operator L(j) wird durch T zu L(j)R(k). Auf D2 vertauscht
dieser die beiden Koordinaten wie J_B. Dort gilt auch L(i)κ für dieselbe
Wirkung. Das ist eine zusammengesetzte Abbildung. H575 über einfache
Gegenstücke bleibt unberührt. Für eine vorliegende Polarrotation Q
ergibt T L(Q) T D1 = D1 Qᵀ. Der Wechsel liefert Q nicht selbst.

## Nachtrag – welcher Eingang schließt tatsächlich?

H575 W′ verlangt irgendein Null-Element. Für das konkrete u=j+s i
aus H551 ist L(u)D1 vom Rang 2. D1 schließt hier keinen nichttrivialen
Eingang. D3 dagegen erfüllt u(I−s k)=0. Für D3 wähle h=j und
T₃=P+ + L(j)P− mit P±=(Id±Ad(j))/2. Dann bleiben I,j fest und
k,i tauschen. T₃ D3=D2. Der Gegenentwurf mit Rechtsmultiplikation
kehrt das zweite Vorzeichen um. Die Nullbedingung gilt vor dem
Wechsel. Auf D2 ist jedes nichtverschwindende reelle Element invertierbar.

H575 gibt G_K=3i/2 und auf D2 die Wirkung −3L(i)/2, weil Links-
und Rechtsmultiplikation mit i dort gleich sind. Der Rücktransport
auf die Koeffizienten ergibt +3i/2 bei D1 rechts und D3 links,
−3i/2 bei der jeweils anderen Wahl. Die Forderung nach unveränderter
Zeitorientierung trennt diese Varianten bei festem Zielgenerator.
Sie bestimmt weder s noch eine Auslöseregel. Insbesondere lässt M
den D3-Nullzustand unverändert. Kein nachgelagerter fester Wechsel
kann aus diesem Zustand den Parameter a ermitteln. Dazu wäre weiterhin
Zugriff auf M oder einen zusätzlichen Eingang nötig.

Reproduktion mit python switch.py, SymPy exakt, Qiskit für D1.
Keine physikalische Frame-Übersetzung. Keine neue Modellregel übernommen.
Seed unverändert (6 Zahlen, 1 Bit, 8 Setzungen), OP1 und Z2 offen.
