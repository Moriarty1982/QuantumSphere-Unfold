# Fano-Holonomien und erster Austausch der beiden Hälften

16.12.2026 · Erkundung nach #996, nachträglich und nicht blind. OP1 und Z2 offen.
Keine Änderung an Register, Seeds oder Manuskript. Bezüge H345, H359, H489, H570, H598, H604.
Reproduktion mit Python 3 und SymPy im Ordner über `python check.py` ohne -O.

## Welche Wege sind gewählt?

T_j = L_j L₈, j = 1,…,7, B = J_B = L₈ C, R = R₈, J_L = L₈ᵀ R.
Die T_j antikommutieren und quadrieren zu −1. Daher reichen geordnete Teilprodukte
mit Vorzeichen. Sie ergeben 256 verschiedene Matrizen. 32 stabilisieren den Kern,
auf dem sie je achtmal als 1, −1, B und −B wirken. Die ersten beiden erhalten
beide Generatoren R(1∓B), die letzten beiden kehren sie um.

Für j ≠ k mit e_k e_j = s e_l wählen wir den gerichteten Übergang D = s T_l
und H = T_kᵀ D T_j. Wegumkehr transponiert H und lässt es fest. Wechsel der
Produktreihenfolge bei festem Weg negiert H. Ohne s liefern die 42 geordneten
Dreiecke je 21-mal ±B auf dem Kern. Die alternative Kante T_k T_jᵀ schließt trivial.
Der Transport ist also eine zusätzliche Wahl.

## Exakte Rekonstruktion

Mit s bleiben sieben verschiedene kommutierende Involutionen H_l = B S_l.
S_l erhält den Kern und die drei Richtungsblöcke der Fano-Geraden punktweise,
auf den vier übrigen wirkt −1. Die 7 × 256 Basisprodukte bleiben erhalten.
Da jeder Block vier oder null Minuszeichen trägt, ist das Produkt der S_l die Identität.
Für q = ±1 folgt

$$\prod_l qH_l=qB,\qquad
\prod_l\frac{1+qH_l}{2}=\frac{(1+J_L)(1+qB)}4.$$

Die beiden Rang-1-Projektoren wählen 45° bzw. 135°. Positive Energie entscheidet
nicht zwischen ihnen. C erhält die Multiplikation und RG, kehrt aber R, G und B um.

## Uhr und Messung

G = −L₈/2 − R. Der transportierte Spiegel A(t) = exp(tG) C exp(−tG) = exp(2tG) C
hat Periode 2π. Der Vektorfluss hat Periode 4π. Die Einschränkung der quadratischen
Form von A(t) auf die erste Hälfte ist diag(cos(3t),cos(t) × 7).
Der Mittelwert der Differenz der Gewichte der beiden Projektoren über diese acht
Basiszustände ist x(1+x²)/2 mit x = cos(t). Sein Verschwinden erzwingt auf dieser
Bahn die Nullform und damit gleiche Gewichte für jeden Zustand der ersten Hälfte.

Für die Reste A(t) q H_l erzwingt Einheitserhaltung t = nπ/6 mit ungeradem n und
q = (−1)^((n+1)/2). Alle sechs Fälle modulo 2π sind multiplikativ.
Das Produkt der sieben Reste ist nur für n = 3 und 9 die Identität.
Genau dann gilt {A(t),C} = 0. Bei π/2 ist A = B, bei 3π/2 ist A = −B.
Zeitparameter in exp(2tG) und Transportzeit t unterscheiden sich um Faktor zwei.

Der erste positive Treffer ab C wählt B. Eine Pflicht zur ersten Wahl folgt weder
aus der Idempotenz noch aus dem äußeren Produkt eines Vektors mit sich selbst.
Die Messung ist nicht mit der Tiefenmessung H359 identifiziert. Ein gleicher
Ausgangsmittelwert ist keine Herleitung aus der physikalischen Unschärferelation.

Prüfprotokoll: Beim Zusammenführen der Einzeltests wurde die Liste der sieben
Holonomien durch eine Schleifenvariable überschrieben. Nach Trennung der Variablen
besteht der vollständige Lauf mit den oben angegebenen Werten.
