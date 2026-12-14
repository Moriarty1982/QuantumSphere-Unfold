# Rückkehr und Auslesung nach 98 Schritten

Erkundung vom 14.12.2026, Vorab f09a9e20, Bezug Auslesung.md. 98 ist
rückwärts aus dem k=4-Vergleich entstanden. Geprüft wird die gesetzte
Kopplung U=exp(iΩZ/2) auf den sieben identischen Sektorpaaren. Im
Pauli-Rahmen von Auslesung.md gilt V(t)=exp(−itY/2), W=VU.
z=2p_A−1. Die Eingänge N± haben y=±1, f=z=0.

## Operatorrückkehr

det W=1, tr W=2 cos(t/2) cos(Ω/2). Die Eigenwerte sind exp(±iλ)
mit cos λ=cos(t/2) cos(Ω/2). Der erste projektive Rückkehrschritt ist
der Nenner von λ/π in gekürzter Form, falls rational. Bei irrationalem
Quotienten gibt es keine exakte Rückkehr. Für genau 98 muss λ=kπ/98
mit ggT(k,98)=1 gelten. Das lässt sich durch Wahl von t einstellen.
Dann ist W^98=−I und die erste Vektorrückkehr liegt bei 196.
Die Schlussmessung allein sieht bei projektiver Rückkehr für beide
Eingänge wieder p_A=1/2. Das gilt auch bei variablen Winkeln, wenn
das Gesamtprodukt ein Skalar ist. Einzelne Eigenstrahlen sind ohnehin
stationär. Ein externer Phasenvergleich ist hier nicht vorgesehen.

Für beide Ω ergab der Test bis Schritt 98 bei t=0, π/2, 2π/3, 2π
keine projektive Operatorrückkehr. Bei t=π gilt W²=−I für jedes Ω.
Daher erste Rückkehr nach 2 bzw. 4 Schritten, keine Auswahl von 98.

## Messung nach jedem Schritt

Der nichtselektive HC-Schritt löscht f,y nach jedem Durchgang.
Daher z₁=∓sin(t)sin(Ω), zₙ=z₁ cos(t)^(n−1). Bei π/2 verschwindet
das Signal ab dem zweiten Schritt exakt. Bei 2π/3 bleibt nach 98
Schritten der Faktor (−1/2)^97. Es entsteht keine höhere Harmonische.

## Nur am Ende messen

Höchste Harmonische bei festem t im Signal z für N+:

    −sin(t) cos(t/2)^(2n−2) sin(nΩ).

Nachtrag: Für beliebige von Ω unabhängige t₁,...,tₙ ersetzt man den
Vorfaktor durch −sin(tₙ) mal das Produkt aller cos²(tⱼ/2) für j<n.
Beweis: Um die Potenz exp(inΩ) zu erreichen, muss jeder U-Schritt
den oberen Nebendiagonalblock E₁₂ weitertragen. Sein Anfangskoeffizient
ist −i/2. V E₁₂ V† hat dort den Faktor cos²(t/2) und in der
Diagonalendifferenz −sin t. Mit der konjugierten Potenz folgt die Formel.
Bei N− wechselt das Vorzeichen. Volle Amplitude verlangt tⱼ=0 modulo
2π vor dem letzten Schritt und tₙ=π/2 modulo π. Dies gilt für die
beschriebene Folge ohne weitere Eingriffe.

Für konstantes t beträgt der Maximalbetrag 2u(1−u²)^(n−1/2) bei
u=|sin(t/2)|=1/√(2n), durch Ableitung. Bei n=98 ergibt das 0.086758016
bei etwa 8.1921°. Dies ist nur der Fourierkoeffizient, kein Populationswert.
Bei π/2 beträgt der Betrag 2^(−97). Werte unterhalb der FFT-Auflösung
kommen aus der Formel, nicht aus der numerischen Fourierkontrolle.

| p_A(N+) bei n=98 | Register | k=4 |
|---|---:|---:|
| t=π/2 jedes Mal, nur Schlussmessung | 0.4998195423 | 0.4997980184 |
| t=π/2, jedes Mal Messung | 0.5 | 0.5 |
| 98 reine U, dann V(π/2) und Messung | 0.4823188020 | 0.4802109281 |

Die letzte Zeile ist (1−sin(98Ω))/2. Sie setzt 98 Anwendungen voraus.
Der Zielwinkel 0.0395773 rad bleibt eine unabhängige Eingabe.

Reproduktion: python steps.py. Qiskit für Zustände und Messkanal,
Eigenwertabstand bzw. Normabstand von I unter 1e−10 als numerisches
Rückkehrkriterium. SymPy und FFT mit 512 Punkten für die Zusatzkontrolle,
Wolfram Alpha bestätigt 0.08675801573. Seed unverändert (6 Zahlen,
1 Bit, 8 Setzungen), OP1 und Z2 offen, Register unverändert.
