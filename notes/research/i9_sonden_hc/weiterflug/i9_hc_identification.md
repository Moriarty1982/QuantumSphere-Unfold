# I9 – Identifikation von Wandeingang und Kern

Lokale Erkundung auf 32a6bf22, nicht blind. Reproduktion im Projektordner
mit python -B notes/research/i9_sonden_hc/weiterflug/i9_hc_identification.py. Das Skript nutzt die lokale
i9_wall_c3.py sowie die H512/H561-Matrizen aus notes/research/i9_sonden_hc.

## Was die Matrizen festlegen

Auf den hellen Ebenen E = [V_j,W_j] zu A₋ bzw. A₊ sei g = +1 bzw. −1.
Für die reellen Matrizen der HC-Involution und der Zeitumkehr gilt
B_in = g Z, C_in = −g X, B_Kern = X, C_Kern = Z. X vertauscht die
Komponenten, Z = diag(1,−1). O = 2AE ist orthogonal, kehrt die HC-Parität
um und erhält die reelle Zeitumkehrstruktur.

Die Forderung B_Kern J = J B_in lässt zwei reelle lineare Parameter.
Zusammen mit C_Kern J = J C_in und Orthogonalität folgt
J = ±R(gπ/4). Mit dem positiven Vertreter ist Jᵀ O = −X in beiden Fällen.
Die zusätzliche C-Bedingung gilt hier für reelle Abbildungen. Sie ist
keine Aussage über die vollständige Zeitumkehr der H512-Dynamik.

Der H571-Schritt wirkt auf E als R(π/3), auf dem Kern als −I.
Die Gleichung −J = J R(π/3) hat nur die Nulllösung. Eine Identifikation,
die diesen linearen Schritt mittransportiert, existiert also nicht.
Das schließt eine neue kollektive Paarwechselwirkung nicht aus.

## Zustandszuordnung und dynamische Lücke

Die normierte Vektorisierung von −X liefert den symmetrischen Bell-Zustand
b = −(|01⟩+|10⟩)/√2 mit reduzierter Matrix I/2. Das ist zunächst die
Darstellung eines Operators auf Ausgang mal dualem Eingang. Die Anwendung
auf einen einzelnen Zustand erzeugt keinen zweiten Zeiger. Für zwei Zeiger
kann eine kohärente Projektion auf ungleiche Parität (I−Z⊗Z)/2 den
Bell-Strahl aus |++⟩ mit Wahrscheinlichkeit 1/2 erzeugen. Auf |01⟩ bleibt
dagegen ein Produkt. Zwei aufgelöste Einzelmessungen mit anschließendem
Vergessen ergeben aus |++⟩ im ungleichen Sektor nur ein Gemisch.
Die relative Phase im Zyklus folgt aus keiner dieser Wahrscheinlichkeiten.

## Bedingter Schluss

Verlangt man zusätzlich den Zyklus q−p=b aus der vorigen Erkundung,
mit p=v⊗v, v=(cos α,sin α) und einem zweiten Produkt q, so ist
det(vvᵀ−X/√2)=sin(2α)/√2−1/2. Die Nullstellen im ersten Quadranten
sind 22,5° und 67,5°. Dann ist q=(Zv)⊗(Zv) und die Überlappung 1/2.
Für den HC-Eigenzustand v=(1,0) ist die Determinante dagegen −1/2.
Bei einem einheitlichen Basiswechsel sind auch die Eingänge mitzudrehen.
Der Test mit v=(1,0) betrifft gezielt die Präparation als HC-Eigenzustand.

Für einen unitären H mit H³=−I und H²p=b maximal verschränkt gilt
q−p=b nur im reinen Rotationssektor ohne −1-Komponente. Im bisherigen
Ansatz ist die Überlappung 1/2 bereits in dieser Sektorwahl enthalten.
Die Rapidität setzt zusätzlich die Identifikation η=artanh(r) voraus.

Exaktes Gegenbeispiel zur bloßen Zyklusbedingung. Die Abbildung
|00⟩ → |11⟩ → b → −|00⟩, ergänzt um −I auf dem antisymmetrischen
Unterraum, ist unitär, vertauscht mit dem Sondentausch und hat H³=−I.
Sie besitzt denselben dritten Zustand, aber die ersten beiden Zustände
haben Überlappung null. Sie ist keine Darstellung des bereits festgelegten
reinen 60°-Schalenblocks. Sie zeigt, warum dessen Auswahl gesondert nötig ist.
