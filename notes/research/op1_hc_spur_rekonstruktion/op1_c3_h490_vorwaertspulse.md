# OP1 · Wandrücklauf mit zwei Vorwärtspulsen

Im [H270-Zweierblock](op1_c3_h490_wandresonanz.md) sei
H=ωI+pσ_y+δσ_z mit δ=ω/2−p₈ und Ω²=p²+δ²>0.
U(t)=exp(−itH) bezeichnet einen Vorwärtspuls. Die
Wandgewichte 3/2 am Kernport und −1/2 am Richtungsport
entsprechen derselben bedingten H488/H490-Zuordnung
wie in der [Wandkompression](op1_c3_h490_wandkompression.md).

Bei der ersten Transfermaximierung t*=π/(2Ω) gilt

    U(t*) = −i exp(−iωt*) (pσ_y+δσ_z)/Ω
    U(t*)² = −exp(−2iωt*) I
    U(t*) = −exp(−2iωt*) U(t*)†.

Damit ersetzt der zweite identische Vorwärtspuls den
vorher angesetzten inversen Rückpuls bis auf eine globale
Phase. Das gilt auch bei Verstimmung und für jede zwischen
den Pulsen eingesetzte Portabbildung auf dem Zweierblock.
Nach Gradhebung wird die Phase zur k-ten Potenz. Die
Betragsselektion ist davon unabhängig. Die Endphase auf
k=1 ist für die beiden Partner getrennt zu verfolgen, falls
ihre kohärente Überlagerung gelesen werden soll.

Mit einem Richtungsfilter zwischen beliebigen identischen
Pulsen, also auch außerhalb von t*, lautet der Rücklauf
auf die Kernlinie

    <v,U |x><x| W Uv> = (P/2) exp(−2iωt),

wobei P=(p²/Ω²)sin²(Ωt). Der Betrag und die Selektionsrate
sind damit dieselben wie beim inversen Puls. Ohne
Zwischenauswahl und mit anschließender Kernkompression
liefert t* den Betrag |3/2−2p²/Ω²|. Die Auswahl an diesem
Zeitpunkt funktioniert für |δ|<√3|p|, ausgenommen bei
δ²=p²/3, wo beide Pfade sich vollständig auslöschen.

Beispiel p=ω=1, p₈=0: t*=π/√5, P=4/5. Bei ausschließlicher
Kernauswahl beträgt die maximale verbleibende Amplitude
höherer Grade relativ zu k=1 auf der ungeraden Leiter
10^(−2n) nach n Durchgängen. Absolut fällt auch die
Grundstufenwahrscheinlichkeit wie 10^(−2n). Der schnelle
relative Abfall geht somit mit kleinem Durchsatz einher.

Die Rechnung ersetzt die Forderung nach einer Umkehr des
Takts oder einem inversen Puls durch zwei gleiche
Vorwärtsschritte. Pulsdauer, Wandanwendung und wiederholte
Portauswahl bleiben als tatsächlicher Modellablauf zu
begründen. Die Aussage verwendet den isolierten
Zweierblock und liefert keine Identifikation Z1.
