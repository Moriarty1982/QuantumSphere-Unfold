# Frequenztest an der Wand, 14.12.2026

Vorab 8079dfe8. Nicht blinde Erkundung nach Eigenzeit.md. H550 k819
(Ring, s=+1, k=4, w=1), H556/H558 (lokale Wandalgebra), H489/k840
(G). Die Identifikation der kontinuierlich veränderten Ringrate mit
dem Koeffizienten im lokalen Block ist eine Testannahme.

## Was hängt von β ab?

G² ist auf den 14 Richtungen −1/4 und auf dem Kern −9/4 mal die
Identität. Der Wechsel von β verändert weder 1/2 noch 3/2. Eine andere
Dauer oder Wahl der Zeiteinheit wäre eine andere Hypothese.

Der normierte Wandblock u=j+(K/2)i hat j²=1, i²=−1 und ij=−ji.
Daher u²=(1−K²/4)I. In der Wandkette gilt lokal K=2. Dann ist u
nilpotent vom Rang eins und exp(tu)=I+tu. Die Entwicklung ist auf dem
Kern von u stationär, sonst eine Scherung. Sie erzeugt keine periodische
Frequenz. Der Block ist nicht der gesamte Tiefenoperator von H558.

Global gilt L=2π/β und KL=2π(4+c) mit c=−atan(3/√2)/π. Bei K=2 ist
nur β_S=2/(4+c) exakt geschlossen. Die Isometrie und das Register
sind Vergleichspunkte, keine drei Lösungen derselben Kette.

## Kontrolle außerhalb der lokalen Nullbedingung

Erzwinge stattdessen den Ringschluss durch K=2β/β_S. Dann sind die
Eigenwerte ±√(1−(β/β_S)²). Das positive Vorzeichen ist unten angegeben.

| β | Nahtrest bei K=2 in rad | erzwungenes K | λ positiv bzw. null |
|---|---:|---:|---:|
| Isometrie 0.5493061443 | 0.004637038 | 1.999594608 | 0.020133330 |
| Register 0.5494056410 | 0.000494077 | 1.999956798 | 0.006572819 |
| Wand 0.5494175091 | 0 | 2 | 0 |

Unterhalb β_S ist der Fluss exponentiell, oberhalb wäre er oszillatorisch.
Bei β_S treffen die Eigenwerte in einem nicht diagonalisierbaren Block
zusammen. Eine nachträgliche Multiplikation mit dem äußeren i wäre ein
neuer Generator. Selbst rein numerisch gibt die Betragsdifferenz zum
Isometriewert mal bedingter Eigenzeit aus Eigenzeit.md beim Wandwert
0.146286 statt Ω=0.000403964 pro Umlauf. Dies ist keine physikalische Phase.

Reproduktion: python spectrum.py. SymPy exakt, mpmath 50 Stellen.
Wolfram Alpha bestätigt 0.0201333298438 am Isometriepunkt. Keine neue
Schaltung und kein physikalischer Framewechsel. Keine Kalibrierung,
Seed unverändert (6 Zahlen, 1 Bit, 8 Setzungen), OP1 und Z2 offen.
Register unverändert.
