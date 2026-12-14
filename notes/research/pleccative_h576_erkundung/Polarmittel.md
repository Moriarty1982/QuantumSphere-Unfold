# Polarrotation aus der Monodromie, 14.12.2026

Vorab 28f169f4, Erkundung, nicht blind. H551 verwendet d(±π)=∓i,
i=[[0,1],[−1,0]], j=diag(1,−1), k=ji. Beide Vorzeichen induzieren
dieselbe Konjugation. Für M=I+a(j+s i) mit s=±1 gilt

    E(M)=(M+i M iᵀ)/2=I+s a i,   Q=E(M)/√(1+a²).

Das ist exakt der Drehfaktor aus Scherung.md. Die Mittelung mit Ad(j)
liefert I+a j, die mit Ad(k) sowie die volle Konjugationsmittelung I.
Die beiden Umläufe nacheinander ergeben dagegen
Ad(i)(M) M=I+2sa i−2a²(I+s k), keine reine Rotation für a≠0.

## Nachtrag – allgemeine Reichweite

Für jede reelle 2×2-Matrix M mit positiver Determinante ist E die
orthogonale Projektion auf span(I,i) bezüglich des Frobeniusprodukts.
Für M mit Zeilen (x,y),(z,w) gilt E(M)=((x+w)I+(y−z)i)/2.
Mit r²=((x+w)²+(y−z)²)/4 gilt r>0, denn r=0 erzwingt det M≤0.
A=E(M) erfüllt AᵀA=r²I, det A=r² und AᵀM ist symmetrisch mit
Spur 2r² und positiver Determinante. Also Q=A/r orthogonal und
QᵀM positiv definit. Das beweist die Polarzerlegung. Die Identität
ist daher keine unabhängige Evidenz für die Wahl 98 oder β.

Der Bildraum ist genau D2 aus H575. Jeder von null verschiedene
reelle Punkt darin hat Determinante c²+d²>0. Die Nullbedingung
u D(v)=0 für u≠0 und v≠0 kann dort nicht gelten. Die Projektion
kann einen Operator aufbereiten, ersetzt nicht den Nullstrang.

## Was die HC-Messung liefert

Die Gleichung benutzt M selbst. Auf dem H551-Nullstrang v=(1,−s)
ist Mv=v für jedes a. Kein festes Verfahren allein an diesem Ausgang
kann daraus die a-abhängige Richtung Qv gewinnen. Auch die H579-Regel
auf einem Dichteoperator ist ein anderer Eingang: für reelle symmetrische
Dichten der Spur 1 ist E(ρ)=I/2. Die Übertragung der Mittelung auf M
und die anschließende Normierung sind zusätzliche Vorschriften.

Bei als normiertem Vektor kodiertem M ist (I₄+i⊗i)/2 ein Projektor.
Sein Plus-Ausgang liefert den normierten Operatorvektor von Q mit
Gewicht (1+a²)/(1+2a²). Für k=4 sind das 0.9984376491, während die
nichtselektive Mischung Reinheit 0.9968801802 besitzt. Das Gewicht
setzt die Vorbereitung von M voraus. Ein Operatorvektor wendet Q
nicht automatisch an. Als gesonderte Filterkonstruktion ist A/‖M‖₂
ein zulässiger einzelner Krausoperator mit Erfolgsgewicht
(1+a²)/(√(1+a²)+|a|)², bei k=4 rund 0.92534. Kein nativer HC-Nachweis.

Reproduktion: python polarmean.py. SymPy exakt, Qiskit für die
Operatorzustände. Wolfram Alpha rundete auf 0.04 rad und lieferte
keine Präzisionskontrolle. Keine Frame-Übersetzung. 98 und Ω bleiben
gesetzt, OP1 und Z2 offen, Seed 6 Zahlen, 1 Bit, 8 Setzungen, Register
unverändert.
