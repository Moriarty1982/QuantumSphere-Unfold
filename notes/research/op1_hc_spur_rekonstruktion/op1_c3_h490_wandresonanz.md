# OP1 · Resonanzbedingung für den Wandpuls

Erkundung im lokalen H270-Symbol bei θ=0. Getestet wird die
additive Kopplung H=ω iG + p iL(e_a) + p₈ iL(e₈). Sie
setzt voraus, dass die G-Zeitentwicklung und das H270-Symbol
auf demselben Träger gleichzeitig wirken. Diese Kopplung
wird hier geprüft und nicht als Modellgleichung vorausgesetzt.

Setze v=(1−i e₈)/√2, x=L(e_a)v, 1≤a≤7. Der Raum
span(v,x) liegt im selben S6-Halbraum und ist für alle
drei Summanden invariant. In der Basis (v,x) gilt

    H = [[3ω/2−p₈, −ip], [ip, ω/2+p₈]]
      = ωI + p σ_y + (ω/2−p₈) σ_z.

Der Querterm aus dem vorhandenen H270-Symbol realisiert
damit den in der früheren Wandrotation benötigten
Zweierblock bis auf eine Phase. Die eigentliche Bedingung
für beliebig vollständigen Transfer bei einem konstanten
Puls ist das Verschwinden der Diagonaldifferenz.
Für p ≠ 0 sind mit Ω²=p²+(ω/2−p₈)²

    P(v→x;t) = p²/Ω² sin²(Ωt),
    max_t P(v→x;t) = p²/Ω².

Exakter Transfer ist bei konstanten Koeffizienten also
genau bei p₈=ω/2 möglich, erstmals bei t=π/(2|p|).
Bei p=1, ω=1, p₈=0 bleibt die Wahrscheinlichkeit
unter oder gleich 4/5. Der Tiefenterm p₈=1 aus der
Dirac-Lesart von H367 kompensiert den Takt in dieser
additiven Route nur bei ω=2. Bei ω=1 ist stattdessen
p₈=1/2 nötig. Wird kein separater Taktterm addiert,
fallen die Bedingungen auf den reinen H270-Fall ω=0
zurück. Dort überträgt der reine Querimpuls vollständig.

Die Matrixidentität und Invarianz wurden für alle sieben
Richtungen und symbolische Koeffizienten exakt mit
Cayley–Dickson-Multiplikation geprüft. Die algebraische
Resonanz ersetzt weder die Modellbegründung der Addition
noch die Herleitung der Frequenzkopplung p₈=ω/2.
Ebenso offen bleiben Pulsablauf, Richtungsport und Z1.

Quellen: Ergebnis H270 (Symbol in S2), Ergebnis H367
(Tiefenimpuls) und [S6-Wandpuls](op1_c3_h490_s6_wandpuls.md).
