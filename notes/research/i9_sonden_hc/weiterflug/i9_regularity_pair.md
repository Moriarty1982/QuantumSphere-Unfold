# I9 – Regularität und Besetzung am Mittelpunkt

Lokale Erkundung auf 32a6bf22, nicht blind. Reproduktion mit python -B
notes/research/i9_sonden_hc/weiterflug/i9_regularity_pair.py. Basis wie notes/research/i9_sonden_hc/weiterflug/i9_dual_pair.py und H512 k743b,
bosonische Fortsetzung wie notes/research/i9_sonden_hc/i9_fock.md.
H512 startet bei t=1/2. Die folgenden Randbedingungen sind zusätzliche
Tests am singulären Endpunkt, keine in H512 vorgeschriebene Verklebung.

In jedem festen Teilchensektor ist H(t)=H₀+Q/(4t³) mit Q=dΓ(D) und
||H₀|| ≤ N. Für Ψ=exp(iQ/(8t²))Φ ist der Generator von Φ unitär
konjugiert zu H₀ und beschränkt. Φ besitzt daher beidseitig jeweils
einen Grenzwert. Der untransformierte Vektor besitzt genau dann einen
starken einseitigen Grenzwert, wenn dieser Grenzwert von Φ im Kern von
Q liegt. Denn auf jedem nichtneutralen Eigenraum oszilliert die Phase
ohne Grenzwert. Als Strahl kann ein Zustand in jedem einzelnen Q-Sektor
konvergieren. Ein Zusammenhang zwischen den Seiten folgt daraus nicht.

In der üblichen erstordentlichen Schrödinger-Wirkung hebt sich auf
Lösungen der Zeitanteil gegen den Hamiltonterm punktweise auf. Dies ist
keine Aussage über die Regularität einzelner Summanden oder die vollständige
OP5-Wirkung. Ein endlicher Erwartungswert des singulären Beitrags verlangt
eine hinreichend schnell verschwindende mittlere Ladung. Das symmetrische
Beispiel (|2,0>+|0,2>)/√2 hat Mittelwert 0 und zweites Moment 4. Es ist
kein neutraler Zustand. Der beidseitige Hauptwert eines konstanten
Vielfachen von t⁻³ ist keine einseitige Regularitätsforderung.

Im dualen Zweimodenraum ist Q=n_f−n_l. Neutral sind alle |n,n>.
Innerhalb N=2 bleibt hier allein |1,1>. In der vollen H512-Basis gibt
es sieben positive, sieben negative und zwei neutrale Moden. Bei N=2
ergeben sich 49 Schalenpaare und drei Kernzustände. Für den angehobenen
Tausch Γ(B) hat das neutrale Teilstück Dimension 30 bei +1 und 22 bei −1.
Der duale Zielzustand ist selbst kein Eigenvektor von Γ(B). Die andere
Fortsetzung Γ(P) projiziert alle Teilchen einzeln in den Pluskanal und
erhält den neutralen Zielzustand ebenfalls nicht.

Schreibe |i,j> für ein normiertes symmetrisches Paar verschiedener
Basisrichtungen. Sowohl |2,10> als auch (|9,10>+|1,2>)/√2 sind neutral,
HC-gerade und reine Schalenpaare. Für U⊗U lauten ihre Überlappungen
−1/2 und +1. Auch bei festem N und gleicher Parität fehlt die Auswahl.
Im dualen Unterraum ist die Rückkehramplitude für |n,n> der Wert
P_n(−1/2) des Legendre-Polynoms, durch Koeffizientenvergleich der
rotierenden Erzeuger. Die relative Vorzeichenwahl für den Vergleich,
ein Modell für einzelne Zeiger sowie das Lorentz-Wörterbuch bleiben nötig.
