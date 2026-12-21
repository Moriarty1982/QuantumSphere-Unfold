# I9 – HC-Dualität und gemeinsame Wandwege

Lokale Erkundung auf 32a6bf22, nicht blind. Reproduktion mit python -B notes/research/i9_sonden_hc/weiterflug/i9_dual_surface.py
aus dem Repository-Stamm. Verwendet die I9-Matrizen sowie die lokalen Anschlussrechnungen
i9_wall_exchange, i9_hc_parity und i9_wall_c3.

Bei reell-linearer Basistransformation hat der HC-Tausch B die Vorzeichen (−,−)
auf (D,G), C16 die Vorzeichen (+,−). L=B C16 hat (−,+) und vertauscht V mit W
bis auf Vorzeichen. Mit komplexer Konjugation als Teil der Zeitumkehr kehrt sich
das Vorzeichen von i zusätzlich um. L allein ist keine Symmetrie des regulären
H512-Generators, Rang(L T Lᵀ−T)=12. A± L=−L_K A± mit L_K=KᵀLK.
Das Drehen der zweiten Sonde erfordert konsistente Kernkoordinaten.

Für den Eingang q=f⊗Lf mit Df=f und D Lf=−Lf hebt sich die gemeinsame Phase
R(x)⊗R(x) auf q weg. Auf den beiden geordneten Wandwegen X=A+⊗A− und
Y=A−⊗A+ entstehen |++⟩/8 und −|−−⟩/8 in der Kern-HC-Basis. Die Ausgänge
sind orthogonal. Der symmetrische Kanal F=(X+Y)/√2 ist eine zusätzliche
kohärente Projektion. Gleiches Detektionsgebiet allein beseitigt die Markierung
nicht. Bei unterscheidbaren, vergessenen Wegen bleibt ein Gemisch.

Mit χ=(|01⟩+|10⟩)/√2 und g=(|00⟩−|11⟩)/√2 in der Kernbasis e₀,e₈ gilt
χ=(1⊗L_K)g. Auf E=[V,W] ist (F R_pair)†χ=(1⊗L)N/4 für alle x, mit
N=(ℬV−ℬW)/√2. Die mitgedrehte Ausleserichtung vermeidet den −1-Sektor
von H=−U⊗U. Sie hat Schmidt-Rang vier und ist nicht der Produktzustand q.

Vergleicht man die Alternativen ohne und mit H nach der gemeinsamen Phase,
sind die unnormierten Ausgänge χ/8 bzw. (χ−√3g)/16. Die normierte
Überlappung ist +1/2. Das Vorzeichen hängt an der Wahl von H. Beide
Ausgänge sind maximal verschränkt, die Einzelzustände sind I₂/2.
Bei umgekehrter Reihenfolge lautet der zweite Ausgang
(χ−√3 cos(2x)g)/16. Das Skalarprodukt der gleichförmig phasengemittelten
Profile nach Normierung beträgt 1/√(1+3/2)=√(2/5). Dies ist keine Mittelung
der bereits normierten Einzelüberlappungen. Bei x=1/(8t²) gilt dies auf
beiden Seiten der Singularität. Ein Messgesetz für die Auswahl des
symmetrischen Kanals, Reihenfolge und relative Phase bleibt offen.
