# Flächenmomente bei gleichem W–Tau-Fit

Für jede im vorherigen Vergleich festgelegte Spinverteilung sei Z(x)=Σ_j 2 w_j exp(−x a_j) mit a_j=√(j(j+1)). Am gemeinsamen Zählpunkt x=2πγ_M gilt Z=1. Bei festgehaltenen w_j folgen −∂_x log Z=⟨a⟩ und ∂²_x log Z=Var(a). Die ersten beiden Ableitungen unterscheiden Verteilungen, deren Zählsummen am gemeinsamen Punkt gleich sind.

| Auslese | ⟨a⟩ | Var(a) | Relative Standardabweichung |
|---|---:|---:|---:|
| Scharfer Abschnitt mit Teilgewicht | 1,31302641 | 0,42767194 | 0,49806029 |
| Glatt, s=0,10 | 1,31303109 | 0,42771224 | 0,49808198 |
| Glatt, s=0,25 | 1,31312305 | 0,42846369 | 0,49848442 |
| Glatt, s=0,50 | 1,31371866 | 0,43226792 | 0,50046549 |
| Glatt, s=1,00 | 1,31534478 | 0,44035748 | 0,50450222 |

Je nach gewählter Breite ändert sich die mittlere Fläche gegenüber dem scharfen Abschnitt um 0,00036 bis 0,17657 Prozent. Die Varianz ändert sich um 0,00942 bis 2,96618 Prozent und ist in dieser Auswahl empfindlicher. Die Flächen sind in Casimir-Einheiten pro Punktierung angegeben. Der Vergleich benutzt dieselben modellierten Verteilungen und den bisherigen Massenfit. Eine beobachtete Horizont-Fluktuation und eine physikalische Übertragung von dieser Ein-Punktierungsvarianz auf makroskopische Horizonte fehlen. Wolfram Language liefert Momente und eine symbolische Gegenprobe der Ableitungsformel. Qiskit wurde mangels definierter Schaltung nicht eingesetzt.
