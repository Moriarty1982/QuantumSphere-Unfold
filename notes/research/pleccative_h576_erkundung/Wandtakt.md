# Gibt die Wandkette den Speichertakt vor?

14.12.2026, Erkundung, Vorab cb54585a. Bezug H549–551, H563/H572, H590
und Kernspeicher.md. Die 98 und die Zuordnung eines Wandumlaufs zu einer
Kante sind Annahmen. Die Wand und der dekodierte Speicher sind zunächst
verschiedene Räume. Die folgenden Tests identifizieren nur einzelne Größen.

## Drei getrennte Wiederkehrbedingungen

1. Die vorgegebene Eulerliste wiederholt die Startkante nach 98 Schritten.
2. H551 liefert T=d(±π)d(2πk)=±(−1)^k J mit J²=−I auf der reellen
   Wandebene. T²=−I und T⁴=I. Bei einem festen T pro Kante sind T^98=−I
   und T^196=I. Die erste gemeinsame Rückkehr der Liste mit dem Strahl
   liegt bei 98, mit dem Vektor bei 196. Der Strahl allein schließt alle
   zwei Schritte. Die Wand wählt also die 98 nicht aus.
3. H563 gibt L_s=π(k+s c), c=−atan(3/√2)/π. Wegen cos(2πc)=−7/11
   ist c irrational: Bei rationalem c wäre 2cos(2πc) eine rationale
   algebraische ganze Zahl und damit ganz. Bei festem s trifft kein
   positiver ganzzahliger Umlaufzähler exakt dieselbe Lage innerhalb
   der π-Zelle. Abstände bei 98 und 196 Umläufen: 0.258547898 und
   0.482904205 Zellen. Das gilt unabhängig von ganzzahligem k.
   Dies ist die Lage des Bandrasters, nicht die Rückkehr auf dem Ring.

## Vergleich der Zeiten

Für Eingang 1 aus Kernspeicher.md ist p(B+)=(1−sin T_G)/2 bei gesamter
G-Zeit T_G. Auf S ist der Drehwinkel −T_G/2. Der Ansatz t=Ω pro Kante
mit Ω=2π(1/√3−exp(−β)) verlangt 98Ω=0.0353697703 (Register) bzw.
0.0395884838 (Wand k=4). Diese Werte sind Modellvergleiche, keine Messdaten.

- Wird die Monodromie über eine feste orthogonale Identifikation direkt
  als Drehung im Speicher gelesen, entspricht die Vierteldrehung einer
  G-Zeit ±π modulo 4π. Ganze Wiederholungen ergeben p(B+)=1/2.
  Eine zusätzliche unabhängige Drift wäre damit nicht erklärt.
- Wird stattdessen eine Längeneinheit gleich einer G-Zeiteinheit gesetzt,
  ergibt ein Umlauf von L₊ bei k=4 pro Tour 0.1166947444 je Kante,
  gegenüber 0.0004039641 aus β_S. Auch modulo der Strahlperiode 2π
  passen 1, 2, 4 oder 98 Umläufe bei beiden Vorzeichen und beiden
  Zielwerten nicht. Die Umrechnung 98Ω/L₊ wäre rückwärts bestimmt.
  Die Länge L(4,+) bleibt für beide Vergleiche diejenige der Kette.

## Nachtrag – beide Drehsinne innerhalb einer Tour zulassen

Diese Erweiterung ist nicht aus H550 abgeleitet. Mit n₊ und n₋ ganzen
Umläufen summiert sich die Länge in Zellen zu k(n₊+n₋)+(n₊−n₋)c.
Der Zellenschluss verlangt exakt n₊=n₋. Bei 98 Umläufen und k=4
sind das 49+49 und 392 Zellen. Bei direkter Längenlesart folgt
exp(392πG)=I auf S. Das Signal verschwindet. Allgemeiner gibt jede
ganzzahlige Zellensumme bei dieser Zeitwahl p(B+)=1/2. Dies schließt
keine andere Uhr aus. Die Rechnung über alle 99 Aufteilungen findet
auch ohne Zellenschluss keinen exakten Treffer. Die kleinste Abweichung
bei 74+24 ist nachträglich optimiert und verletzt den Zellenschluss.

Reproduktion: python wallclock.py. SymPy exakt, mpmath 55 Stellen,
Wolfram Alpha bestätigt kgV(98,4)=196. Im ersten Lauf blieb der
Doppelwinkel unevaluiert, danach explizit expandiert. Keine neue
Schaltung, Populationsformel aus Kernspeicher.md. Kein neuer Fit
übernommen. OP1 und Z2 offen, 6 Zahlen, 1 Bit, 8 Setzungen, Register
unverändert. Kein Übergang in einen physikalischen Messframe.
