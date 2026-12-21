# I9 – Vertauschte Wandkontakte und relatives Vorzeichen

Lokale Erkundung auf 32a6bf22, nicht blind. Reproduktion mit python -B notes/research/i9_sonden_hc/weiterflug/i9_wall_exchange.py.
Die Skripte notes/research/i9_sonden_hc/weiterflug/i9_hc_parity.py und notes/research/i9_sonden_hc/weiterflug/i9_wall_c3.py liefern die I9-Matrizen.
Die Aussagen betreffen den H571-Abschluss E = [V₁,V₂,W₁,W₂] und den
Richtungsterm aus H561. Ein vollständiger Zweison­den-Hamiltonoperator ist
damit nicht spezifiziert.

Bezeichne die symmetrischen Bell-Paare auf den Ebenen V,W mit BV,BW.
Setze N=(BV−BW)/√2, P=(BV+BW)/√2 und g=(|00⟩−|11⟩)/√2 in der
Kernbasis (e₀,e₈). Für die zwei H561-Kontakte A,B ist der zusätzlich
angenommene kohärente Operator K=(A⊗B+B⊗A)/√2. Die Eingangsphasen
R(x)⊗R(y) sind den Sonden zugeordnet und bleiben beim Tausch der Wände
fest. Dann gilt auf E⊗E für K(x,y)=K(R(x)⊗R(y))

    K(x,y)† g = [−cos(x+y) N + i sin(x+y) Δ]/4,
    Δ = (V₁V₁+V₂V₂+W₁W₁+W₂W₂)/2.

Damit ist die Auslesung von g auf span(BV,BW) proportional zur Differenz.
Ohne zusätzliche Einschränkung tritt auch Δ auf. Für y=−x bleibt N allein,
für x=y liefert gleichförmige Phasenmittelung im normierten rückwärts
abgebildeten Zustand je 1/2 Gewicht für N und Δ. Die Zeitvorzeichen allein
leisten die Umkehr nicht, da x=1/(8t²) gerade ist. Der adjungierte Kontakt
beschreibt die gemessene Eingangsrichtung und ist kein Präparationsgesetz.

Bei gleicher Phase löscht K auf symmetrischen Eingängen ungleicher
HC-Parität P aus. Der antisymmetrische Weg mit relativem Minus selektiert
auf span(BV,BW) umgekehrt P. Eine getrennte Aufzeichnung beider Wege
unterscheidet dort N und P nicht. Der angenommene symmetrische Weg erzeugt
aus f⊗f nach erfolgreichem Kontakt einen Bell-Zustand im Kern. Ein einzelner
Produktkontakt kann das nicht. N selbst hat Schmidt-Rang vier und ist
kein Produkt zweier unabhängiger Zeiger.

Für H=−U⊗U hat N kein Gewicht bei −1 und Erwartungswert +1/2.
Für U⊗U ist der Erwartungswert −1/2. Für Hopp=−U⊗U⁻¹ gilt Hopp N=−N.
Umkehr der D-Phase und Umkehr von U sind getrennte Annahmen.
Die Wand legt weder das kohärente Addieren beider Wege noch den Zusammenhang
mit einer vollständigen bedingten Messung fest. Die Winkel und die
Rapidität bleiben bedingt.
