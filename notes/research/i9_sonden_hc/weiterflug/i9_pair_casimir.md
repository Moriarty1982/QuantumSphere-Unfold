# I9 – Paarzahl, Quaternionen-Casimir und Wandauslesung

Lokale Erkundung auf 32a6bf22, nicht blind. Reproduktion aus dem Projektstamm
mit python -B notes/research/i9_sonden_hc/weiterflug/i9_pair_casimir.py. Ausgangspunkte sind tensorleiter.py,
i9_punktierung.py und i9_quaternion.py in notes/research/i9_sonden_hc
sowie die lokale Rechnung notes/research/i9_sonden_hc/weiterflug/i9_wall_c3.py.

## Zählung

Für ein komplexes Dublett ist Sym^k(C²) der Spin k/2. Im Schwinger-Modell
der beiden Moden f und l=Lf zählt k alle Anregungen. Mit N=2n ergibt
J²=N(N+2)/4=n(n+1), also j=n, Jz=0. Bei vorgeschriebenem positivem
Flächenminimum innerhalb genau dieser Leiter wäre |1,1> die erste Stufe,
mit reduzierter Fläche √2. Eine andere Konstruktion wäre ein Dublett aus
Paaren. Der Operator a_f† a_l† allein liefert nur eine Leiter mit einer
Mode je n. Für j=n/2 wären weitere Strukturdaten erforderlich.

## Tatsächliche Generatoren

Die zweibosonische Darstellung auf symmetrischen Koeffizientenmatrizen
benutzt A_i(M)=(g_i M+M g_iᵀ)/2 mit den drei reellen Quaternioneneinheiten
aus i9_quaternion. C=−Σ A_i². Der reelle Viererträger projiziert f mit
Normquadrat 1/7 und l vollständig. Das projizierte Paar hat C=2.
Im komplexifizierten Viererträger sind zwei Dubletts vorhanden. Zwei
solche Anregungen koppeln zu ganzzahligem Spin.

Auf allen 16 Moden erfüllen die vorhandenen Generatoren g_i²=−Q mit
Rang Q=12. Sie wirken auf dem vierdimensionalen Komplement trivial.
Diese Fortsetzung ist eine Modellwahl für den Flächenvergleich. Die
exakten Spektralgewichte des normierten Paars M=f⊙l sind 1/7,2/7,4/7
für C=0,3/4,2. Der Anteil bei 3/4 ist ((I−Q)f)⊙l. Das Zeichen ⊙
bezeichnet die Summe der beiden geordneten Tensoren geteilt durch √2.
Im neutralen Zweibosonensektor gibt es 1·6+1·6=12 unabhängige Zustände
bei C=3/4, da die beiden nichtneutralen Ladungen auf dem aktiven Raum
je einfach und auf dem dunklen Raum je sechsfach vorkommen.

## Vor und nach dem Kontakt

Der volle Wandkontakt F aus den übereinander angeordneten H561-Richtungen
erfüllt 4FᵀF=Π, den Projektor auf span(V,W). Dieser Raum ist von dem
Quaternionenträger zu unterscheiden. Π vertauscht mit U und D.
Für M½=((I−Q)f)⊙l gilt Π M½ Π=(2/7) M. Damit ist der normierte
Wandvergleich nach U⊗U identisch zum ursprünglichen, −1/2 statt der
ungefilterten Rückkehramplitude 1/28. Mit H=−U⊗U folgt +1/2.
Auch die anderen beiden Projektionen von M ergeben nach der Wand −1/2.
Ein neutraler Gegenfall bei gleicher Fläche ist ((I−Q)f)⊙(Q B f).
Seine Wandprojektion ist (10/49) f⊙Bf und die normierte Amplitude +1/4
unter U⊗U. Die Wand unterscheidet damit Eingangsmoden gleicher Fläche.
Die Casimir-Auswahl ist weder notwendig noch hinreichend für den Treffer.
Die Deutung als geometrische OP5-Fläche, deren Minimierung und die
Identifikation mit der Zeigerüberlappung sind zusätzliche Annahmen.
