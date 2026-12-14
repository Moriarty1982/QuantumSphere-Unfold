# Kern als Speicher – 14.12.2026

Erkundung, Vorab 6cf4faa8. H570/k840 definiert die Multiplikation.
K=span(1,e8). Die reellen normierten Knoten x sind A_i=√2 P_A e_i und
D_i=2G A_i für i=1,…,7. Die Buchstaben A,D bezeichnen auch die Sektoren.
Im Code sind die Knoten nullbasiert nummeriert. Die Eulerfolge ist gesetzt.

## Fester Kern

Alle sechs Reihenfolgen mit x,y,k und beide Klammerungen wurden für alle
98 gerichteten Kanten x→y auf der Basis von K geprüft. Für i≠j landet
das Ergebnis vollständig außerhalb von K: Der untere Dreibitindex ist
i XOR j, unabhängig von der Klammerung. Somit ergibt eine Projektion
auf K bei 84 Kanten die Nullabbildung. Für die übrigen 14 Kanten gibt es
je nach Anordnung entgegengesetzte Vierteldrehungen (acht Formen) oder
Spiegelungen (vier Formen). Die konkreten Produkte y(−x) haben als
Kernanteil siebenmal +e8, siebenmal −e8 und 84-mal null.

Für T_yx=L_y L_(−x), also k ↦ y((−x)k), gilt T_yx x=y. Die 14 Matrizen
L_x sind orthogonal und erfüllen L_x²=−I (direkt geprüft, keine Annahme
der Alternativität). Daher T_yx=L_y L_x⁻¹. Jedes geschlossene Produkt
teleskopiert zur Identität auf allen 16 Dimensionen. Das gilt für die
Komposition der Matrizen, ohne Sedenionprodukte umzuklammern.

## Nachtrag – mitgeführte Kodierung

F_x: K → S, k ↦ xk, ist eine Isometrie. S=A⊕D. Auf jeder Kante gilt

    T_yx F_x = F_y.

Das ist ein verlustfreier Transport beider Koordinaten. A_i und D_i
benutzen dieselbe Ebene span(e_i,e_(i+8)) mit verschiedenen Basen.
Es gibt sieben Ebenen und keine 14 unabhängig gespeicherten Knoten.
Das Programm muss wissen, welche Basis gilt und welche Kante folgt.
Die Aussage betrifft die reellen Knoten, nicht die reinen komplexen
Nullteilermoden aus H489 K2.

Sei R(a,b)=(−b,a) auf K und Z=diag(1,−1). In den 14 Basen gilt exakt

    2G F_x = −F_x R,    B F_x = s_x F_x Z,    B=J_B,
    s_A=+1, s_D=−1.

Die erste Identität folgt auch aus 2G=−R8 auf S und den Spalten
x, x e8 von F_x. Die zweite folgt aus der Gegenwirkung von B auf den
beiden Spalten. Daraus folgen drei verschiedene Vorhersagen:

1. U=exp(iΩ B/2) nach jedem Übergang erzeugt in den lokalen Basen
   alternierende Vorzeichen. Bei 49+49 Schritten bleibt exakt I.
2. exp(t_j G) nach jeder Kante liefert in der zuletzt mitgeführten Basis
   exp(−R Σt_j/2). Die Zeiten addieren sich. Bei reziproken Zeiten
   ±Ω heben sie sich auf. Bei durchweg t_j=Ω folgt −49Ω als realer
   Rotationswinkel. Das ist eine neue Wahl der Kopplung statt U.
3. Ohne Kanten, im festen Richtungsraum F_start(K), ergibt G bei
   gleicher Gesamtzeit genau dieselbe Wirkung. Kein geometrischer
   Zusatzwinkel aus dem Rundgang. Direkt auf K hätte G die dreifache
   Rate (H489). Die Rechnung setzt daher Kodieren und Dekodieren voraus.

Nach Dekodieren mit F_startᵀ gilt B|K=σ_x. Für den gewählten Eingang 1
ist p(B+)=(1−sin(Σt_j))/2. Der Faktor zwei vom Rotationswinkel zum
Signal kommt vom Projektor. Der Zahlenvergleich ist bedingt:

| Kopplung | Register | Wand k=4 |
|---|---:|---:|
| U oder reziproke G-Zeiten | 0.5 | 0.5 |
| G mit t_j=Ω | 0.4823188020 | 0.4802109281 |

Der Messkanal ist hier B auf dem dekodierten Kern. Die Zahlen stimmen
mit Euler.md überein, obwohl dort ein separater Speicher angenommen war.
Die Kodierung benötigt keinen zusätzlichen kontinuierlichen Zweizustandsraum,
aber eine externe Ablaufregel. Die Verknüpfung der geometrischen Phase
mit der G-Zeit ist unbewiesen. Die Zahl 98 wird nicht ausgewählt.

Reproduktion: python corestore.py. Exakte ganzzahlige Kontraktionen mit
ausgeklammerten √2-Faktoren, numerische 16-dimensionale Wegkontrolle,
Qiskit für B nach Dekodierung. Wolfram Alpha bestätigt 0.4802109281252
für k=4. Seed unverändert (6 Zahlen, 1 Bit, 8 Setzungen), OP1 und Z2
offen, Register unverändert. Kein neuer Fit.
