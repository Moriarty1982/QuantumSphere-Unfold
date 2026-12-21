# I9 – Zeitordnung und Austausch der Sonden

Lokale Erkundung auf 32a6bf22, nicht blind. Skript notes/research/i9_sonden_hc/weiterflug/i9_op5_order.py
mit den I9-Anschlussrechnungen im selben Ordner. Quellen im Projekt:
notes/research/erkundung_flache_frames_sonden_2026_12_06/kern_dritte_mode_h512/
(k743, k743b), notes/research/i9_sonden_hc/i9_fock.md und i9_spinlift.py,
notes/research/wandprofil_feldgleichung_h561/Ergebnis_H561_Wandprofil_in_der_Feldgleichung.md
sowie notes/research/op5_bifocal_response_2026_11_18/OP5_J_W2_Dichteantrieb.md.

H512 startet bei t=1/2. Der singuläre Phasenfaktor R=exp(ixD) mit
x=1/(8t²) ist beidseitig gleich. Nach Abspaltung bleibt pro Sonde ein
Generator der Norm 1. In einem einseitigen Fenster der Länge ε weicht
der regulierte Paartransport höchstens 2ε von der Identität ab.
Die Gleichung legt keinen endlichen bedingten H571-Puls am Nullpunkt
und keine Zeitordnung mit dem H561-Kontakt fest. Die W2-Quelle liest
Besetzungen. Die hier geprüften Terme spezifizieren kein Paarmessinstrument.

## Neue Identität

Für f aus dem Lichtbeispiel und l=Lf sind f,l orthonormal, Df=f, Dl=−l.
p=(f⊗l+l⊗f)/√2, n=(f⊗l−l⊗f)/√2. Beide sind gegen die gemeinsame
singuläre Phase invariant. Auf span(f,l) wirkt U als R(π/3). Deshalb
⟨p|U⊗U|p⟩=cos²(π/3)−sin²(π/3)=−1/2. Der Vergleich H=−U⊗U gibt +1/2,
Hn=−n. Der Projektor (I−H+H²)/3 vernichtet p. Das gilt hier für das
konkrete duale Paar. Symmetrie des Messgesetzes allein präpariert p nicht.
p entspricht der bosonischen Besetzung mit je einer Anregung in f und l
ohne weitere unterscheidende Freiheitsgrade.

Für X=A₊R⊗A₋R, Y=A₋R⊗A₊R und F±=(X±Y)/√2 vertauscht der Sondentausch
die Wege. Beide Effekte F±†F± sind austauschinvariant. Bei symmetrischem
Eingang liegt F₋ im antisymmetrischen Ausgang. Ein ausschließlich
symmetrischer Kernausgang ohne weitere Markierung wäre eine Zusatzannahme.

Für die zwei Alternativen p und Hp nach Anwendung des Schritts vor der Phase
ist die Gram-Matrix nach X oder Y jeweils [[2,1],[1,2]]/128. Das gilt
auch für gleiche Wandrichtungen. Zusammen ergeben die getrennt erfassten
gekreuzten Wege exakt dieselbe Gram-Matrix wie beide Kanäle F± zusammen.
Die normierte Überlappung bleibt 1/2. Bei umgekehrter Zeitordnung folgt
dasselbe aus der Phaseninvarianz von p. Für alle vier geordneten
Wandkombinationen erklärt bereits die Identität Σ A†A=I/4 auf E den
Erhalt des normierten Skalarprodukts.

Für F₊ allein ergibt sich bei Schritt vor Phase 1/√(1+3 cos²(2x)).
Bei x gleichverteilt modulo π ergeben die normierten Gesamtprofile √(2/5).
Die Ergänzung durch F₋ liefert den fehlenden Term 3 sin²(2x).
Die beiden geprüften Reihenfolgen sind verschiedene bedingte Modelle,
kein Beweis für gleichzeitig wirkende, nichtkommutierende Generatoren.
Der Zweig mit H erfordert eine relative Phase für das Pluszeichen.
Die beiden Zeiger sind verschränkt. Einzeldrehungen und die Deutung
als Lorentz-Rapidität werden hierdurch nicht erzwungen.
