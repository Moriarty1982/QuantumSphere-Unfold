# Phasenauslesung vor der HC-Messung, 14.12.2026

Vorab 7a617c9c, Erkundung, nicht blind. Bezug Gewichtung.md, H489 K1–K3
und K7, H570 und H579. Interner komplexifizierter Richtungsraum S=A⊕D.
U=exp(iΩ B/2) bleibt eine gesetzte Kopplung der Kugelphase. Getestet wird
die Population von A, nicht die Masse oder ein Messwert des Leptonwinkels.

## Exakte Auslesung

Auf S setze H=2G, Z=B=J_B, F=HZ und Y=iH (äußeres i). Dann H²=−1,
ZH=−HZ, ZF=iY. F ist hier eine Pauli-Matrix, nicht der rechte Frame-Tausch.
Seien z,f,y die Erwartungswerte von Z,F,Y im normierten Eingangszustand.
Mit V=exp(tG) folgt durch Ausmultiplizieren

    V† Z V = Z cos t − F sin t
    U† F U = F cos Ω + Y sin Ω
    p_A = (1 + z cos t − (f cos Ω + y sin Ω) sin t)/2.

Die nichtselektive B-Messung am Ende lässt p_A unverändert. Zwischen U und
V entfernt sie beide Querkomponenten. Bei V vor U ist die Phase unsichtbar.
Der Mischwinkel π/2 maximiert den ungeraden Anteil und ist frei gewählt.

- A oder D als Eingang: f=y=0. Keine Phasenabhängigkeit.
- Reelle H570-Felder: y=0. Einzelne Populationen können cos Ω sehen.
  Für die drei gleich gewichteten Felder verschwinden auch die Mittelwerte
  von z und f durch Summation der doppelten Winkel, also p_A=1/2.
- H489: N±=ker(1±iR8) auf S. Dort G=∓i/2, y=±1 und f=z=0. Damit
  p_A(N±)=(1∓sin t sin Ω)/2, unabhängig von der Wahl innerhalb der sieben
  Dimensionen. Gleiches Gewicht beider Moden löscht das Signal. H489 K7
  verlangt keine Wahl eines Zweigs für diese Richtungsmoden als Erzeuger.

| Eingang bei t=π/2 | Register | Wand k=4 |
|---|---:|---:|
| N+ | 0.4998195420 | 0.4997980179 |
| N− | 0.5001804580 | 0.5002019821 |

Nachtrag: Z vertauscht N+ und N−. Deshalb verlässt U eine reine Mode mit
Gewicht sin²(Ω/2) im Gegensektor (bei k=4 etwa 4.08e−8). V erhält dieses
Gewicht. Trotz seiner Kleinheit ist die reine Modenbedingung H489 K2 bei
nichtverschwindenden beiden Anteilen verloren. Falls sie während des gesamten
Transports gelten soll, ist die getestete Kopplung damit unvereinbar.

## Frequenzgrenze, nachträglich verallgemeinert

Mit Projektoren P_A und P_D gilt U=e^(iΩ/2)P_A+e^(−iΩ/2)P_D.
In UρU† bleiben die Diagonalblöcke gleich, die beiden anderen tragen
e^(±iΩ). Jede weitere Ω-unabhängige lineare Zustandsentwicklung und
Born-Auslesung liefert deshalb nur a+b cos Ω+c sin Ω. Dies gilt auch mit
weiteren Mischungen oder Hilfssystemen bei gleichem Phasenspektrum.
Bei n Anwendungen erhöht sich der maximale Fouriergrad durch jede Anwendung
um höchstens eins. Eine echte 98. Harmonische benötigt in diesem Modell
mindestens 98 Anwendungen. Die Dimension 98 liefert sie nicht. Die Schranke
betrifft unbedingte Wahrscheinlichkeiten, keine nichtlineare Nachbearbeitung
oder vorab mit 98Ω parametrisierte Kopplung. Der Determinantenquotient
aus Gewichtung.md ist eine solche separate mathematische Auswertung.

## Reproduktion

python readout.py. SymPy prüft die Matrixidentitäten und Moden. Im ersten
Lauf fing die Pauli-Prüfung die verkehrte Reihenfolge ZH ab, auf HZ korrigiert.
Qiskit prüft 34 Eingänge × 4 Winkel × 4 Phasen × 2 β = 1088 Fälle im
16-dimensionalen Raum mit einem dritten Ausgang außerhalb von S (Gewicht 0).
Wolfram Alpha bestätigt sin(Ω)/2=0.000201982054548 bei k=4.
Keine neuen Seeds übernommen. 6 Zahlen, 1 Bit, 8 Setzungen, OP1 und Z2 offen,
Register unverändert. Kein Nachweis einer 98-fachen Phase.
