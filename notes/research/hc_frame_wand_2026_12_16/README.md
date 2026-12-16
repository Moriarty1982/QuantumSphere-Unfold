# Vom Frame-Schub r66 zu den beiden Wandmatrizen H552

16.12.2026 · OP1 · Erkundung nach #1001, nachträglich und nicht blind.
Bezug H164/k355 (Lesart C), H552/k821. Keine Änderung an Seeds, Register oder Manuskript.

## Rechnung

Für 0 < β < 1 seien ε = artanh β, h = sech ε, K₁ = (h, β)ᵀ und S = (0, 1)ᵀ.
Wir verwenden die reellen Pauli-Matrizen X, Z und J = XZ. Der Schub von r66
entlang der Winkelhalbierenden lautet

$$B=\cosh(\varepsilon/2)I-\sinh(\varepsilon/2)(hX-\beta Z).$$

Mit Y = B[K₁,S] gilt YᵀY = hI. Folglich ist T = Y/√h = [p,q] eine Drehung
um arcsin(β)/2. Die Spalten sind orthonormal. Deshalb haben die gerichteten
äußeren Produkte N₊ = −2qpᵀ und N₋ = −2pqᵀ Rang eins und Quadrat null.
Für O als Drehung um π/4 und W = OTᵀ gilt exakt

$$W N_\pm W^\top= Z\mp J.$$

Dies sind die mitgedrehten H552-Matrizen bei Tiefenrate ±2. Für den eingesetzten
Registerwert β = 0,549405641 beträgt der Winkel von W rund 28,3368764953°.
Für β → 1 von unten geht W gegen I. Die normierten Produkte konvergieren
direkt gegen die beiden Zielmatrizen. Die Normierung ist am Rand singulär.

## Gegenprobe und Grenzen

Für H² = I bleibt (BHB⁻¹)² = I. Die zusätzliche Skalierung h liefert
bei H = Z den Nullgrenzwert, bei X die Matrix 2E₁₂ und bei −iJ die Matrix
2iE₁₂. Die Achse und die Skalierung sind wesentlich.

Das äußere Produkt ist eine neue Konstruktion. Seine Nilpotenz folgt für
jedes orthogonale Paar. Die Wahl der Reihenfolge, die Normierung auf 2 und
die Identifikation dieser Basis mit der Wand sind nicht aus der Dynamik
hergeleitet. Der konstante lineare Transport aus #1001 bleibt ausgeschlossen.
Die Rechnung bestimmt weder β noch eine bevorzugte Orientierung. OP1 bleibt offen.

## Reproduktion

Im Ordner mit Python 3 und SymPy ohne Optimierungsflag `python check.py`
ausführen. Der Test parametrisiert mit r = exp(−ε) und rechnet bis auf
die abschließende Winkelanzeige symbolisch.
