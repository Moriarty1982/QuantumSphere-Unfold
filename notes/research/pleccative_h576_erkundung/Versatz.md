# Kann eine Neigung beide Versätze erzeugen?

Erkundung 14.12.2026, Vorab 1bb8cb80. Bezug auf Winkel.md, H576, H590
und v4.10.0-r74. Die direkte Identifikation ist widerlegt. Das Ergebnis
betrifft die Neigung der orthogonalen Projektion, keine beliebige Dynamik.

## Direkter Test

Setze θ₀=acos(1/√3), x=acos(exp(−β))−θ₀ und versuchsweise φ=±x.
Die Ablesung −ln cos ist gesetzt. β_sym=0.5494056410 ist Eingabe.
Eine zweite Rechnung setzt k=4 und die Wandformel aus k863 ein,
β_S=2/(4−atan(3/√2)/π). Dies ist keine unabhängige Messung.
Die Projektordifferenz für die Höhen −1 und +1 bei r=0 ist
sin(12φ) X mit X=J_B. Referenz φ=0.0395773 rad aus H576 ist gemessen,
der Faktor 0.4572740612 daraus berechnet, keine gemessene Kompensatorstärke.

| Eingabe | x in Grad | Betrag des Faktors |
|---|---:|---:|
| ln(3)/2 | 0 | 0 |
| Register | 0.00403073 | 0.000844194 |
| k=4 | 0.00451148 | 0.000944882 |

Die Addition ergibt exp(−β)=(cos x−√2 sin x)/√3. Auf dem ganzen
Intervall [ln(3)/2, β_S] wachsen x und sin(12x) monoton (12x<π/2).
Daher höchstens 0.207 Prozent des Referenzbetrags, auch mit umgekehrtem
Vorzeichen. Rückwärts wären lokal β=0.607719 bzw. 0.495601 nötig.
Division durch den Betrag liefert für x≠0 zwar ±X, unabhängig von der
Größe. Das ist keine Herleitung von φ. Höhe vertauschen oder φ=−x
wählen kehrt das Vorzeichen um. Am Nullpunkt ist die Normierung undefiniert.

## Geometrische Kontrolle und Beweis

P=I−nnᵀ mit positiver Einheitsnormalen n. Die normierten Bilder der
Koordinatenachsen haben für i≠j Skalarprodukt −t_i t_j mit
t_i=n_i/√(1−n_i²). H576 verlangt drei Abstände von 120°, also
t₀t₁=t₁t₂=t₂t₀=1/2. Positivität erzwingt alle t_i=1/√2 und
n_i=1/√3. Damit schließt jede echte Neigung in diesem Oktanten die
gemeinsame Drehung als alleinige Änderung aus. Bei fester Normalen
ist eine Drehung der ebenen Basis frei und ändert β nicht.

Ferner verschwindet P(1,1,1) genau in der Diagonallage. Bei symmetrischer
Neigung zum Register sind die Abstände 119.997532°, 120.004937° und
119.997532°. Die Raumdiagonale hat nun Schattenlänge 0.000121849.
Das gekippte Bild faktorisiert nicht mehr durch den pleccativen Quotienten.
Bei festem n₀=exp(−β) und Azimut π/4±x wechselt die Komponente des
Schattens entlang (0,1,−1)/√2 das Vorzeichen. Dies zeigt die fehlende
Orientierungsinformation, ohne diese Komponente mit J_B gleichzusetzen.

Reproduktion mit python versatz.py. Qiskit prüft Projektoren, SymPy
nachträglich die Gleichungen und Addition exakt. Wolfram Alpha gab die
Addition unausgewertet zurück. Rundungsreste um 1e−15 am Nullpunkt.
Keine neuen Eingaben übernommen. Seed 6 Zahlen, 1 Bit, 8 Setzungen,
Register unverändert, OP1 und Z2 offen.
