# OP1 · Kreisoperator für die korrelierte H367-Auslese

Die [korrelierte Auslese](op1_c3_h367_korrelierte_auslese.md) muss
bei Ausgangsladung q = +1 den Kanal W₊ und bei q = −1 den Kanal W₋
ausblenden. Dabei sind W₊/W₋ die Bilder von (V₁ ± iV₂)/√2 mit
Vₐ = iL(eₐ)|Kern und Kern = span(e₀,e₈).

Mit G = −L(e₈)/2 − R(e₈) und J_B = L(e₈) diag(I₈,−I₈)
ergibt der exakte Cayley–Dickson-Test in allen sieben Kanalbasen
(L(eₐ)e₀, L(eₐ)e₈) dieselben Matrizen:

    2G   = ((0, 1), (−1, 0))
    J_B  = ((0, −1), (−1, 0))

Jeder Kanal ist invariant. Auf W₁ ⊕ W₂ hat somit jedes Wort in G und
J_B die Form I₂ ⊗ A und wirkt auf W₊ und W₋ identisch. Bei festem q
ändert auch ein von q abhängiges Wort daran nichts. Der Kommutant
enthält dagegen Operatoren auf der Kanalzahl, sodass dieser Befund
nur die von G und J_B erzeugte Algebra ausschließt.

Auf W₁ ⊕ W₂ liefert K = iL(e₁)L(e₂) die Eigenwerte +1 auf W₊
und −1 auf W₋. Schreibe P für die Projektion auf W₁ ⊕ W₂.
Für q = ±1 ist der gesuchte Projektor daher E_q = I − (P + qPKP)/2.
E_q hält den Cartan-Kanal W₃ vollständig. Eine Drehung der orientierten
1–2-Basis lässt PKP invariant. Eine Spiegelung kehrt sein Vorzeichen um.
Wird gleichzeitig die Umlaufrichtung der Hopf-Faser umgekehrt, bleibt
qPKP invariant. Der Filter hängt also an der relativen Orientierung.

Die Formel realisiert den Filter mit vorhandenen Multiplikationen.
Welcher Modellschritt die Ebene und die relative Orientierung mit der
Hopf-Ladung koppelt und die Projektion in der eingefrorenen Auslese
physikalisch umsetzt, bleibt offen.

Prüfung: python op1_c3_h367_kreisoperator.py. Der Test verwendet
Cayley–Dickson-Basisvektoren mit ganzzahligen Einträgen und prüft
Invarianz, Blockgleichheit und beide Eigenwerte.
