# OP1 · Harmonische Einbettung des H367-Spins

Der [C1-Filter](op1_hoechstgewicht_filter.md) zeichnet im
Kugelmodell von H363 die Linien z^k und z̄^k durch die Ladungen
±3k/2 aus. Für H367 lässt sich die Zuordnung zu den Extremallinien
eines Spins j=k/2 auf demselben harmonischen Träger präzisieren.

Schreibe R^16 = R^2 ⊕ R^14, mit z=x₁+ix₂ im Feldkern und
r²=|y|² in den Richtungen. Unter der im Kugelmodell verfügbaren
Gruppe SO(14) auf den Richtungen ist der invariante Anteil von H_k
genau (k+1)-dimensional. Für jede Gewichtszahl ℓ=−k,−k+2,…,k
gibt es genau eine invariante harmonische Linie. Für ℓ≥0 setze
b=(k−ℓ)/2. Ihr Polynom mit führendem Koeffizienten 1 ist

    z^ℓ Σ_{t=0}^b a_t |z|^{2(b−t)} r^{2t},
    a_0=1,
    a_{t+1}=−(b−t)(ℓ+b−t) a_t / ((t+1)(t+7)).

Für ℓ<0 gilt die konjugierte Formel. Zum Beweis erzeugen r² und
die Kernkoordinaten den rotationsinvarianten Polynomring. In der
angegebenen Gewichtsbasis koppelt Δ die benachbarten Koeffizienten
mit Faktoren 4(b−t)(ℓ+b−t) und 4(t+1)(t+7). Die Rekursion erzwingt
also sowohl Existenz als auch Eindeutigkeit. Für ℓ=±k ist b=0 und
es bleiben z^k und z̄^k. Schon für k=2 ist die mittlere Mode
|z|²−r²/7. Die inneren Moden sind damit echte Harmonische.

Da diese Polynome unter den Richtungsrotationen invariant sind,
wirkt Q_G mit Eigenwert 3ℓ/2. Das gewichtserhaltende Wörterbuch
Q_G=3J₃ legt m=ℓ/2 fest. Die vorhandene extreme G-Ladung und die
extreme Spinladung wählen deshalb in diesem Wörterbuch dieselben
Linien. H367 kann mittels einer unitären Zuordnung der Gewichtslinien
auf diesen Raum übertragen werden. Die zugehörigen Leiteroperatoren
liegen jedoch nicht in der Lie-Algebra der linearen orthogonalen
Koordinatendrehungen, die mit SO(14) kommutieren: Deren Zentralisator
hat nur die Kerndrehung. Die Richtungsinvarianz ist eine mathematische
Konstruktion im Kugelmodell, deren physische Auswahl hier offen bleibt.

Damit verbindet ein konkreter Träger C1 mit der
[diagonalen Gesamtladung](op1_c3_h367_diagonalladung.md).
Es bleibt zu zeigen, welcher native Vorgang diesen Träger bzw.
seine Randlinien für den Austausch auswählt, warum die eingefrorene
Auslese den Ladungsbetrag 1 misst und wie Z1 folgt.
