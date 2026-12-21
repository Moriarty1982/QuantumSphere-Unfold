# I9 – Ein bosonisches Paar im dualen Modenraum?

Lokale Erkundung auf 32a6bf22, nicht blind. Reproduktion mit python -B notes/research/i9_sonden_hc/weiterflug/i9_dual_pair.py.
Quellen: notes/research/i9_sonden_hc/{hc_halo.py,i9_halo_frame.py,i9_hc_fock.py,i9_fock.md,i9_spinlift.py},
notes/research/paarkopplung_bestand_h600/Ergebnis_H600_Paarkopplung_im_Bestand.md
und lokale Anschlussrechnungen bis notes/research/i9_sonden_hc/weiterflug/i9_op5_order.py.

Für f=(e₂+e₉)/√2, B=J_B, L=B C16 ist Bf=−(e₁+e₁₀)/√2,
l=Lf=(e₁−e₁₀)/√2. Beide direkten Ausgänge (I±B)f/2 sind orthogonal
zu l. Auch eine Koinzidenz in den HC-Ausgängen sowie die Paritätsprojektion
des angehobenen Tauschs auf zwei Photonen in f haben keine Komponente
im dualen Paar. Im Ansatz H600 verschwindet der direkte Block WᵀBW für
W=[f,l], auch unter Drehungen von W mit G. Das schließt indirekte
Kopplungen über andere Moden nicht aus. H600 setzt die Feldstrafe zusätzlich an.

Die passive H512-Fortsetzung erhält die Gesamtzahl. Im schrumpfenden Fenster
ist die regulierte Entwicklung pro Photon bis auf O(ε) die Identität.
Die singuläre Phase liest auf dem dualen Zweimodenraum die Differenz
n_f−n_l. Beide Zeitseiten geben dieselbe Phase. Eine gleichmäßige
Phasenmittelung der Dichtematrix behält die Diagonalgewichte. Eine
kohärente Projektion auf die Differenz null wäre ein anderes Verfahren.
Im Zweimodensektor mit N=2 selektiert sie genau |1,1⟩, im gesamten Fockraum
bleiben alle |n,n⟩ einschließlich Vakuum, bei mehr Moden auch weitere Zustände.

Für zwei Photonen in einer Eingangsform liefert passive lineare Mischung
in eine neue Form mit Einteilchenwahrscheinlichkeiten p,q in den Zielmoden
die Chance 2pq ≤ 1/2 auf je eine Anregung. U aus H571 gibt p=1/4, q=3/4,
somit 3/8. Für einen kohärenten Eingang mit Mittelzahl N erhält man
P(1,1)=μν exp(−μ−ν) ≤ exp(−2) mit μ=Np und ν=Nq. Die Schranke gilt
auch bei Restmoden, sofern diese ungemessen sind. Für den festen H571-Schritt
ist P=3N² exp(−N)/16. Für einen gemeinsamen Grenzprozess mit variablem
Mischungsverhältnis ist keine zuverlässige Einpaarquelle möglich.

Das bereits präparierte Paar liefert ⟨U⊗U⟩=−1/2 und mit zusätzlichem
relativen Minuszeichen +1/2. Die Übertragung auf zwei unabhängige
Messzeiger und die Lorentz-Deutung sind weitere Annahmen.
