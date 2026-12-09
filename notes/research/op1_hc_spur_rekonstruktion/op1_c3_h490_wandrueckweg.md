# OP1 · Rückweg des getragenen Wandkanals

H490 liefert für eine normierte zugelassene Richtung x die
Kern-zu-Richtungs-Abbildung U=L_x|_Kern. Sie vernichtet den
ruhenden Kernzustand und hat auf der getragenen Kernlinie
Singulärwert √2. H488 liefert in seiner Wandlesart die
Kanalwerte 3/2 auf dem ruhenden und −1/2 auf dem getragenen
Ausgang. Der folgende Test setzt die Zuordnung dieser Ports
zwischen H488 und H490 voraus. H488 weist sie für die
Sedenionen nur mit einer anderen Kerninvolution als in der
reellen Wandlesart aus.

J_B selbst schließt keine Rückführung. In H490 ist
J_B=L(e₈) C_m mit C_m=diag(I₈,−I₈). Linksmultiplikation
mit e₈ tauscht e_a und e_{a+8} bis auf Vorzeichen, und C_m
ist diagonal. J_B erhält daher den Feldkern und dessen
orthogonales Komplement getrennt. Das getragene Bild geht
in das Bild der Partnerwand über und bleibt in den Richtungen.

Ein Rückweg lässt sich über U† konstruieren. Weil U die
ruhende Linie vernichtet, folgt auf dem Kern sofort

    U†U = 2 P_getragen,
    U† W U = −P_getragen,

wobei W auf dem getragenen Bild als −1/2 wirkt. Das rohe
Hin-und-zurück löscht den ruhenden Eingang aus, hebt aber
durch den Faktor 2 die Dämpfung −1/2 exakt auf. Werden die
Durchgänge symmetrisch auf Grad k gehoben, ist der Betrag
auf jeder getragenen Linie genau 1. Wiederholung wählt
keine Grundstufe aus. Derselbe Befund gilt, wenn der
Frame-Partner zwischen den Schritten getauscht wird:
Konjugation mit J_B ändert die Singulärwerte nicht.

Die partielle Isometrie aus der Polarzerlegung V=U/√2
hat dagegen V† W V=−P_getragen/2. Mit derselben
Gradhebung erhält man genau die zuvor untersuchte
Dämpfung (−1/2)^k. Nimmt man das Verhältnis zum ruhenden
Referenzwert, bekommt man den Betrag 3^−k. Beide
Auslesewahlen unterscheiden sich also von der rohen
Adjungierten. Die Rechnung verlangt einen Modellgrund
für den normierten Hin- und Rücktransport oder für einen
anderen tatsächlichen Rückweg. Der Frame-Tausch alleine
liefert diesen Grund nicht.

Grundlagen: H488 K2/K4/K5, H490 K1/K2/K4 sowie die
[bedingte Wanditeration](op1_c3_h490_wanditeration.md).
