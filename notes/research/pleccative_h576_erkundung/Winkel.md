# Halbierende und Isometrie, 14.12.2026

Erkundung, Vorab c1598189. Reproduktion mit python angles.py (Qiskit, NumPy)
und python odd.py (Nachtrag, beim Auslagern fehlte zunächst der Import radians, korrigiert).
Siehe angles_out.txt. Ausgangspunkte H576, H579, H582, H589 und k527.

## Halbierende

Bei δ=15° liegen die Strahlen bei a=60°r und a+90° modulo 180°.
Die normierten Summen und Differenzen der Einheitsvektoren geben a±45°.
Nur r=0 liefert die Eigenstrahlen von J_B=X. Für r=1,2 sind es 15°/105°
und 75°/165°. Die Nullklasse ist durch Inversion r↦−r ausgezeichnet,
ihre Verwendung als Massenkern bleibt Annahme. C=Z vertauscht die beiden
X-Eigenstrahlen. Die positive Gruppenmittelung setzt bereits X statt −X ein.
Bei δ=15°−0.0395773 rad (H576) liegen die Halbierenden nahe 45° bei
38.19716° und 51.80284°. Die einfache Regel ist nicht stabil.

Nachträglich, kein blinder Test. Für P(t) den reellen Strahlprojektor und U(a)
die ebene Drehung folgt durch Ausmultiplizieren

    P(a+6δ) − P(a−6δ) = sin(12δ) U(a) X U(a)ᵀ.

Für r=0 sind dies die beiden Höhen m=−1 und +1, durch C verbunden.
Die Diagonaleinträge heben sich auf, die Nebendiagonale ist 2 sin(6δ)cos(6δ).
Bei H576 ist der Faktor 0.457274061187, am Baum null, bei 10° und 20°
±0.866025403784. Für nichtverschwindenden Faktor sind beide Eigenlinien exakt.
Eine Vertauschung der Höhen kehrt das Vorzeichen um. Die Differenz ist kein
Messkanal. Ihre Wahl und Orientierung sind nicht aus H579 hergeleitet.

## Isometrie

Für eine Einheitsnormale n hat die orthogonale Projektion von e_i in die Ebene
senkrecht zu n das Normquadrat 1−n_i². Die kleinste der drei quadrierten
Längen ist höchstens ihr Mittel 2/3. Gleichheit erfordert alle n_i²=1/3.
Damit ist die positive Diagonale optimal für genau dieses Kriterium.
Der Achsenwinkel zur Normalen ist θ=acos(1/√3), zur Ebene 90°−θ.
2/3 ist numerisch K, ohne identifizierte Messvorschrift keine Herleitung von K.

Für die Komponente entlang der Normalen gilt −ln cos θ=ln(3)/2=artanh(1/2)
(Wolfram Alpha bestätigt Differenz null). Auch die Flächenskalierung einer
Koordinatenebene bei orthogonaler Projektion ist cos θ. Die projizierte
Achsenlänge selbst ist sin θ. Der logarithmische Ansatz bezieht sich also
auf Fläche oder Normalkomponente. Eine physikalische Wahl fehlt.

β=0.5494056410 nach k863. Die logarithmische Zuordnung ergibt θ(β)=acos(exp(−β))
und +0.00403073° gegenüber Isometrie. H582 liefert dagegen 2 atan β und
+2.83367343°. Grad/100 ist eine freie Skala. Die logarithmische Tiefe liegt
0.47 Standardfehler über dem gemeinsamen k527-Wert, ohne H102 0.69 darunter.
Das sind bedingte Profilvergleiche, kein unabhängiger Nachweis. Die Abweichung
vom Register ist rechnerisch vorhanden, als physikalischer Versatz nicht belegt.
Seed unverändert, Z2 und OP1 offen, keine Registeränderung.
