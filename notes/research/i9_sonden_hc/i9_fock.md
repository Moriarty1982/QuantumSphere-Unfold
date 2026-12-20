# I9 – Bosonische Fortsetzung der H512-Kopplung

Erkundung, keine Änderung der OP5-Wirkung. Reproduktion aus dem Projektstamm mit
`python notes/research/i9_sonden_hc/i9_fock.py`. H512 startet regulär bei t = 1/2.
Hier wird ein neues, einseitiges Fenster von t0 = ±ε bis 0 untersucht. Keine Fortsetzung durch 0.
Die Zeit ist dimensionslos wie in k743b. Ein fest gewählter früher Start ist ein anderes Problem.

## Modell

Mit M = T/√15 und D = diag(τ) wird H = iM + D/(4t³) zu
Ĥ = Σ Hᵢⱼ aᵢ† aⱼ in Einheiten ℏ = 1. Diese passive Fortsetzung erhält die Gesamtzahl.
Wegen [Ĥ,aₖ†] = Σ Hᵢₖ aᵢ† wirkt die Einteilchenentwicklung U auf die Amplituden
eines kohärenten Zustands. Die Ausgabe ist das Produkt kohärenter Zustände der
Schalen- und Kernmoden. Ausspuren des Kerns lässt die Schale rein.
Dies schließt eine Änderung einzelner Modenbesetzungen nicht aus.

Für einen zusätzlichen Zweigvergleich seien v± die normierten Spalten V aus
i9_fluss, Lichtwelle B. Jeder alternative Eingang hat Amplitude √N v± und leeren Kern.
Mit K = (e₀,e₈) ist der Betrag des Multiplikators am Kreuzterm nach der partiellen Spur
r = exp(−N ‖Kᵀ U(v₊−v₋)‖²/2). Dies folgt durch Summation der kohärenten
Fockkoeffizienten. Eine solche Zweigsuperposition ist eine zusätzliche Präparation.

## Asymptotik

Setze Z(t) = U(t,t0)V, S = D², c = KᵀZ. Dann gilt
Z' = MZ − iDZ/(4t³), c' = KᵀMZ und SZ = 4it³D(Z'−MZ).
Z bleibt beschränkt, c besitzt deshalb einen einseitigen Grenzwert.
Einsetzen in c' und partielle Integration des Terms mit t³Z' ergeben
gleichmäßig c = O(ε³) durch Abschätzung des Kernterms KᵀMK c
über ein Intervall der Länge ε. Am Endpunkt 0 verschwindet der Randterm dort.
Das Integral von t²DZ ist O(ε⁵), denn DZ = 4it³S(Z'−MZ)
und eine zweite partielle Integration liefert die Schranke.
Die übrigen Integrale sind O(ε⁴). Daher

KᵀU(0,t0)V = −4i t0³ KᵀMDV + O(ε⁴).

Hier bezeichnet U(0,t0) nur den projizierten Grenzwert nach Anwendung von Kᵀ.
Für Y = KᵀMDV gibt die Matrixrechnung Y†Y = (4/15) I₂.
Somit −ln r = (64/15 + O(ε)) N ε⁶. Der Koeffizient gilt für diese Eingänge.
Der Test stoppt bei t0/3 und t0/5 und ergänzt den führenden Randterm des Restintervalls.
Das verbleibende Kernsignal ist für beide Vorzeichen numerisch gleich im Betrag.

Für N ε⁶ → λ ist r → exp(−64λ/15). Die Wahl λ = 15 ln(2)/64 setzt r = 1/2.
Dann ergeben die zusätzlichen Ausleseregeln θ_eff = arccos(√r)/2 und η = artanh(r)
die Zielwerte. Die passive Fortsetzung zeichnet diese Wahl nicht aus.
