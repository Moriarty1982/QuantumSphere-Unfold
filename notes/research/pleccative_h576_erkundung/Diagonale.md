# Die Höhe der Kernwörter (Erkundung, 14.12.2026)

Vorab e6534b91, nicht blind. Bezug auf README.md (Phasenformel), H576 und
[Brendecke, Pleccative numbers 1.1.0](https://zenodo.org/records/25169278).
In Lage N, für beliebige binäre Klammerungen und Wiederholungen, vor Auswertung
der freien Phasen, ist die Menge der erreichbaren q=n/2 genau

    L = {q in ℤ³ : Σq ≡ 0 mod 3} = A₂ ⊕ ℤd,    d=(1,1,1).

Hier ist A₂ die ganzzahlige Ebene mit Summe null. Das ist ein Untergitter
vom Index 3 in ℤ³. Die Projektion von ganz ℤ³ wäre A₂*, die von L nur A₂.

## Beweis

Die Inklusion in L folgt aus der Phasenregel in README.md. Setze m=Σq/3,
u=q₀−m, v=m−q₂. Dann q=u(1,−1,0)+v(0,1,−1)+md eindeutig.
Beide Ebenenvektoren stehen senkrecht auf d. Die signierte euklidische Höhe
ist √3 m in q-Koordinaten und 2√3 m in den ursprünglichen n-Koordinaten.
Die ganze Zahl m zählt Diagonalschritte.

Für die Umkehrung genügen sechs Wörter. Ziffern bezeichnen die H576-Felder,
Klammern ihre Multiplikation. Ausgabe von diagonal.py für ausgewählte q:

    ( 1,-1, 0) ((2(((21)0)1))0)
    (-1, 1, 0) (2((((21)0)1)0))
    ( 0, 1,-1) (2(((2(10))1)0))
    ( 0,-1, 1) ((2((2(10))1))0)
    ( 1, 1, 1) ((2((21)(10)))0)
    (-1,-1,-1) (2(((21)(10))0))

Die Regel für zwei Kernfaktoren ist (+,+), also addieren sich die q exakt.
Das Produkt passender Erzeuger realisiert jeden Gitterpunkt. Null ist etwa (00).
Dieser Schluss gilt über alle Grade zusammen. Bei festem Grad gibt es Schranken.

## Was beobachtbar bleibt

Die Projektion vergisst m vollständig. Schon die letzten beiden Wörter haben
identische Buchstabenfolge 221100 und denselben Schatten null, aber entgegengesetzte
Höhen. Die Projektion und selbst die ungeklammerte Folge zusammen genügen nicht.
Für jede Marke r=q₁+2q₂ mod 3 ist jede Höhe erreichbar, weil d die Marke erhält
und (1,−1,0) sie um −1 verschiebt.

Bei δ=π/12 gilt θ=(2r−3m)π/6 modulo π. Damit bleiben genau r und die Parität
von m lesbar. Alle sechs Strahlen kommen vor, die Winkel 45° und 135° fehlen.
Die Parität liefert daher in der direkten Zuordnung keine Wahl zwischen diesen
J_B-Eigenstrahlen. Bei festem r und 6δ/π=p/s gekürzt bleibt m modulo s.
Für irrationales δ/π bestimmt ein exakter Winkel beide Labels eindeutig, denn
eine Kollision mit verschiedener Höhe würde δ/π rational machen. Das ist keine
stabile Inversion aus Messwerten bei unbeschränkter Höhe.

## Status

Python prüft die Erzeuger über 30618 Grad-6-Wörter, separat per JavaScript mit
der H576-Vorzeichenregel bestätigt. Lean 4.35.0 prüft Zerlegung, Eindeutigkeit
und Winkeläquivalenz am Baumpunkt (Exit 0). Die Wortinduktion und das Zusammenfügen
der Erzeuger sind Papierbeweise. Keine zusätzliche Qubit- oder numerische
Wolfram-Rechnung erforderlich. Keine physikalische Raumachse identifiziert.
Seed unverändert (6 Zahlen, 1 Bit, 8 Setzungen), kein Fit, Register unverändert.
