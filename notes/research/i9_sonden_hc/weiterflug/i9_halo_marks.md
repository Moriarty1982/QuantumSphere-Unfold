# I9 – Welche Information erreicht den Halo?

Lokale Erkundung, python -B notes/research/i9_sonden_hc/weiterflug/i9_halo_marks.py. Q bezeichnet den
zwölfdimensionalen entkoppelten H512-Raum aus hc_halo.py, Y die beiden
Kernspalten (R,V). Die Wandrichtungen sind n±=(e₁±e₂)/√2, die räumlichen
Kontaktoperatoren a,b=L₈ L(n±)G aus H561 k830. Im Gegensatz zu den
Kernprojektionen in i9_core_record.py wirken a und b hier im vollen Raum.

## Vom Kern in den Halo
QY=0 und Q kommutiert mit T,D,B. H512 allein transportiert keine
Kernanregung in Q. Die übrigen zwei Schalenrichtungen außerhalb von Q
sind davon ausgenommen. Für X=QaY und Z=QbY gilt exakt
X†X=diag(9/4,45/28), Z†Z=diag(45/28,9/4) und X†Z=0.
Das sind Generatornormen, keine Wahrscheinlichkeiten. Bei festem
Wandvektor bleibt span(Y,aY) unter L₈,G,a invariant, analog für b.
Damit bleiben für das H561-Profil mit fester Richtung die beiden
projizierten Bilder orthogonal, soweit sie nicht verschwinden. Dasselbe
gilt nach gemeinsamem unitären H512-Transport im Halo. Unter dieser
Annahme kann eine Wegmarke für beide Kernmoden entstehen.

## Erst H512, dann Wand
Auf dem gesamten vierdimensionalen Komplement von Q haben Qa und Qb
je Rang vier, ihre Bilder sind nicht mehr orthogonal. Als separater
Test mit H512 von 0 bis +1 vor dem Wandkontakt erhält man für beide
Startmoden rund 0,06243 normierten Überlappungsbetrag zwischen den
Wandrichtungen. Keine allgemeine Aussage über beliebige Reihenfolgen.

## Direkter Vergleich der Sonden
Für die lokalen Eingänge f und l=Lf gilt schon vor Projektion
a f=b l (V-Kontakt) und b f=−a l (R-Kontakt). In Q hat jeder dieser
Vektoren Normquadrat 3/28. Innerhalb jedes solchen Vergleichs sind
die beiden Strahlen identisch. Das Vorzeichen kann in Interferenz
sichtbar sein, ist keine unterscheidbare Wegmarke.

Q ist ein Unterraum und kein zusätzliches Tensorregister. Die Projektion
bestimmt daher keine reduzierte Zeigerdichte. Für das Zusatzmodell
aus i9_core_record wären bei vertauschten Wegen die vorzeichenbereinigten
Markenüberlappungen c_R=1 und c_V=0 hinreichend für |c_V−c_R|/2=1/2.
Die untersuchten Kopplungen erzwingen diese Kombination nicht.
