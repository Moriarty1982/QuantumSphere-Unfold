# Erkundung zur HC-Zuordnung · Ladung der Spinpartner

Für den geometrischen Spinlift von H365 ist die Ladung Q = m_L + 2(m_R+s). Auf dem positiven gestreckten Zustand beträgt sie 3k/2+1. Das Umkehren des Faserspins senkt sie um 2. Die Projektion auf den unteren Gesamtspin erhält m_L und m_R+s. Der normierte untere Partner hat daher Q=3k/2−1. Beim negativen Extremalzustand kehren sich beide Vorzeichen um.

Ein Tausch der Partner desselben Grades verändert damit die Ladung um zwei Einheiten. Ein mit Q kommutierender HC kann diesen Tausch im geometrischen Spinlift nicht erzeugen. Das gilt für einen hypothetischen Transport des Kopienfeld-HC, der dessen Kommutation mit G bewahrt. Der in H270 vorhandene Querterm greift zwischen Kern und Richtungen ein. Eine Zuordnung dieses Terms zu den geometrischen Spinpartnern fehlt. Zwei eigenständige Ablesungen könnten gleiche Quadratwerte liefern, falls eine zusätzliche Regel sie gleichsetzt.

Im Ansatz D_a=2σ·J_R+aI erzwingt diese Gleichsetzung a=1, weil die Differenz der Zweigquadrate 4(k+1)(a−1) beträgt. Die Partnerzuordnung liefert also einen konkreten Test für eine künftige HC-Wirkung. OP1 bleibt offen.

Wolfram Language, exakte Zweigrechnung:

```wolfram
q = DiagonalMatrix[{3 k/2 + 1, 3 k/2 - 1}];
t = {{0, 1}, {1, 0}};
{q.t - t.q, Factor[Expand[(k+a)^2 - (-k-2+a)^2]]}
```

```text
Out[1]= {{{0, 2}, {-2, 0}}, 4*(-1 + a)*(1 + k)}
```

[H365](../dirac_laplace_frames_h365/Ergebnis_H365.md) · [H366](Ergebnis_H366.md)
