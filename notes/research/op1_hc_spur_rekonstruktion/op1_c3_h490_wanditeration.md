# OP1 · Wiederholter Wandtransfer und Grundstufe

H488 liefert für den dortigen Wandkanal ½+J_R^W zwei
Eigenwerte, 3/2 ruhend und −1/2 getragen. Auf den k-ten
Potenzen sind es R_k=(3/2)^k und D_k=(−1/2)^k.
H490 liefert für S6 und seinen Frame-Partner jeweils eine
getragene Kernreihe, entscheidet aber weder die Zählung gegen
den ruhenden Bezug noch einen wiederholten Wanddurchgang.
Das Betragsverhältnis 3^−k ist also kein gemessener
Einzelschritt der eingefrorenen Auslese.

Auf der direkten Summe der beiden getragenen Reihen k≥1
kann der rohe Wandkanal bereits die Grundstufe selektieren,
falls er dieselbe Reihe erneut speist. Sein Operator D hat
D_k=(−1/2)^k. Es gilt für n Durchgänge

    (−2)^n D^n |_{k} = (−1)^{n(k−1)} 2^{−n(k−1)} I.

Die Normgrenze ist P₁, mit Fehler exakt 2^−n auf der vollen
Leiter und 4^−n auf der ungeraden Leiter. Auch ohne externe
Amplitude kann man den konditionierten Zustand verwenden:
Hat er anfangs Grundstufenanteil, konvergiert die normierte
getragene Komponente auf die normierte Projektion P₁.
Die relative Wand aus H490 hätte stattdessen den Operator
R^−1 D mit Eigenwert (−1/3)^k. Unter derselben Iterationsannahme
sind die Fehler dann 3^−n bzw. 9^−n. Der Faktor 1/3 ist daher
für die spektrale Auswahl der Grundstufe entbehrlich.

Die ruhende Reihe kann dabei nicht mitlaufen. Auf ihr wächst
der rohe Kanal wie (3/2)^k pro Durchgang. Auch der relativ
normierte volle Kanal würde ihr Eigengewicht 1 lassen und
die getragene Reihe im Grenzwert unterdrücken. Als
konkrete Bedingung muss der Ablauf den getragenen Port bei
jedem Durchgang erneut in denselben Eingang führen und den
ruhenden Port aus dieser Rückführung heraushalten. Die
H490-Eigenwertrechnung und der durch J_B verbundene zweite
Zweig liefern keine solche Rückführung. Außerdem konvergiert
der rohe getragene Kanal ohne Konditionierung gegen null.

Die Konstruktion setzt die H490-Reihen als Träger voraus.
Bei einer Zuordnung ihres Grades zum H367-Grad kann der
Transfer vor dem Austausch die Grundstufe liefern. Für die
offene Casimir-Zählung ist das eine eigene Operation: Die
geometrischen Wandgewichte und die Casimir-Gewichte stimmen
über die Leiter nicht überein. Z1 bleibt offen.

Quellen: Ergebnis_H488.md (Wandkanal und k-te Potenzen),
Ergebnis_H490.md (K4–K7) und die
[Grundstufe aus H367](op1_c3_h367_grundstufe.md).
