# I9 – Globale Naht mit OP5-Transport

Reproduktion mit python -B notes/research/i9_sonden_hc/weiterflug/i9_pair_global.py. Lokale Erkundung.
Die Vorab-Notiz H349 (k576) nennt die geometrischen Enden (−1,−1)
und (1,1). Ihre Identifikation mit OP5-Zeiten ±a bei a=1 und der Lift
J=L=B C16 sind Modellannahmen. B ist eine Vergleichsoperation.
Gerechnet wird mit dem bosonischen Lift des H512-Transports ohne
zusätzliche Paarwechselwirkung. Nur am Mittelpunkt ist der neutrale
gemischte Zwölferraum S aus i9_pair_selection vorausgesetzt.

Setze W(t)=exp(iD/(8t²)), g=T/√15. Für positive Radialzeit s gilt
Z±' = ±W†gW Z±, Z±(0)=I. Auf neutralen Paaren liefert U±=W(a)Z±(a)
im Tensorquadrat die stetige Lösung. Die Endbedingung bis auf Phase
ist äquivalent zu Hψ=exp(iφ)ψ mit H=(U+† J U−)⊗². Die volle Entwicklung
darf S verlassen. Für eine orthonormale Basismatrix q von S misst
σmin((I−qq†)Hq) den kleinsten Normanteil außerhalb von S.
Ein positiver Wert schließt jede Phase aus.

Bei a=1, J=L liefert DOP853 mit innerem Start ε=0,00625 und
ladungsdiagonalem Transport bis ε den Wert 0,675280. Bei ε=0,0125
sind es 0,675282. Der selbstduale Einheitsvektor hat Rückkehrbetrag
0,146631 (zur Naht, keine Zeigerüberlappung). Weitere Skalen siehe txt.

Unabhängige Kontrolle bei a=1 mit ε=0,04 und Einheitsstart, danach
stückweise konstanter Generator am Intervallmittelpunkt, h=10⁻⁴.
Wegen Norm g=1 kostet der ausgelassene Bereich pro Zweig höchstens ε.
Die Ableitungsnorm des Wechselwirkungsgenerators ist ≤1/(2s³).
Durch unitären Transport ist der Fehler pro Zweig daher insgesamt
≤ ε+h(ε⁻²−1)/4. Für H tragen vier Faktoren zusammen höchstens 0,2224 bei.
Der berechnete Minimalwert 0,675445 bleibt abzüglich dieser Schranke
über 0,453. Rundungsfehler sind nicht intervallarithmetisch erfasst.

Damit scheitert die Auswahl im getesteten Raum schon vor der Wand.
Keine allgemeine Aussage über beliebige Zeitskalen oder andere Lifts.
