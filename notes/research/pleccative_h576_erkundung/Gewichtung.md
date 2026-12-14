# Addieren sich beide Richtungen? 14.12.2026

Vorab 4def36b7. Nicht blinde Erkundung nach Sektoren.md. Die Zahl 98
war rückwärts bestimmt. Der signierte Kommutator liefert eine mögliche
Gewichtung. Die Messregel liefert sie nicht.

## Exakte Operatorrechnung

A und D sind die 7-dimensionalen Sektoren von H570 bei J_L=−1 mit
B=J_B gleich +1 bzw. −1. Auf A⊕D ist X=R8 C=−B. Setze W₊=Hom(D,A)
und W₋=Hom(A,D). Für Q(M)=[B,M]/2 gilt Q|W±=±I. Beides sind
49-dimensionale Räume. Der Faktor 1/2 normiert die Eigenwertdifferenz
auf eins. C vertauscht die Räume, also Q ↦ −Q.

Auf W₊⊕W₋ ist Q²=I. Das Kommutatorquadrat aus H570/H579 gewichtet
die beiden Richtungen gleich. Die nichtselektive Messung Φ_B=I−Q²
löscht beide, ebenso Φ_X und die Klein-Mittelung durch Konjugation.
Φ_JL ist hier die Identität. Die Gruppenmittelung auf Zustandsvektoren
in H570 ist davon zu unterscheiden. Auch sie verschwindet auf A⊕D.
Der Generator G tauscht A und D. Sein Kommutator führt Übergänge in
die Diagonalblöcke. Der unveränderte G-Fluss gibt daher keine zwei
separat umlaufenden Übergangsblöcke vor.

## Bedingte Addition

Setzung: Die Streifenphase Ω wirkt über U=exp(iΩ B/2) auf den
komplexifizierten Sektoren. Die Konjugation T hat dann die Eigenwerte
z=exp(iΩ) und 1/z auf W₊ und W₋. Der Faktor 98 entsteht als Quotient

    det(T|W₊) / det(T|W₋) = z^49 / z^(−49) = z^98.

Das gewöhnliche Produkt ist 1. Äquivalent hat die signierte Spur des
Generators Tr(Q Q)=98, normiert durch die Dimension ergibt sich 1.
Tr(Q T) selbst ist 98 i sin Ω und keine 98-fache Phase. Die Wahl von
X für die Gewichtung bei festem T kehrt das Vorzeichen um. Wechselt
man gleichzeitig den Transport und die Gewichtung, bleibt die Zahl
gleich. Eine gemeinsame Orientierung wäre also möglich, aber gesetzt.
Q allein ist kein Messkanal, schon weil es die Identität auf null abbildet.

## Nachtrag zur Eindeutigkeit

Für skalare Gewichte a,b auf den Richtungen lautet der Koeffizient
49(a−b). Jeder unter C-Tausch invariante lineare Spurtest hat a=b.
Als multiplikative Auswertung auf dem Phasenkreis ergibt jede ganze
Potenz des Determinantenquotienten ein weiteres erlaubtes Beispiel.
Bei vorgegebenem reinem Richtungswechsel der Gewichte und minimalen
ganzzahligen Exponenten ±1 ist der Quotient bis auf Inversion eindeutig.
Die Forderung nach dieser Auswertung ist eine zusätzliche Annahme.

Für reelle orthogonale Sektortransporte U_A,U_D ist der Quotient sogar
(det U_A / det U_D)^14=1. Eine komplexe Phasenkopplung ist wesentlich.
Außerdem gilt Φ_B Ad_U = Ad_U Φ_B = Φ_B für die obige Setzung, weil U
auf jedem Diagonalblock skalar wirkt. Eine direkte H579-Messung könnte
diese Phase also nicht auslesen. Das schließt andere interferometrische
Messungen mit zusätzlicher Mischung nicht aus.

Reproduktion: python weights.py. SymPy prüft alle 98 Basisübergänge aus
k840, Qiskit den reduzierten Sektorkanal (dreimal, die 7er-Vielfachheit
ist Zuschauer). Wolfram Alpha bestätigt den Exponenten 98 im Quotienten.
Die numerische Nähe in Sektoren.md bleibt bedingt. Kein neuer Fit,
OP1 und Z2 offen, Seed 6 Zahlen, 1 Bit, 8 Setzungen, Register unverändert.
