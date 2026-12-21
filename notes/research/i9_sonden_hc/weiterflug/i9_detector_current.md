# I9 – Differenzsignale und HC-Strom im offenen Versuch

Lokale Erkundung, Ziel bekannt. python -B notes/research/i9_sonden_hc/weiterflug/i9_detector_current.py.
Wie i9_open_arc mit identischer Fortsetzung im Wechselwirkungsbild,
Endpunkten ±1 und unterscheidbaren Armen. Keine stetige Fortsetzung
des gesamten Eingangsvektors vorausgesetzt. S=a b†, p=f, r=Jp,
J=BC16, x=Sp, y=S†r. Die inverse Richtung ist eine Modellwahl.
Weitere Rückwege stehen im Protokoll. Ein kohärenter Vergleich mit
dem ausgesendeten Feld setzt eine erhaltene phasenstabile Referenz voraus.

Der HC B bestimmt (I±B)/2. Wegen Bf ≠ Lf und <f,B Lf>=0 identifiziert
er die Armreferenzen nicht. Auch die Subtraktion mit Referenzphase α
ist unter gemeinsamem Basiswechsel kovariant für jedes α. Keine
Phasenauswahl durch diese Symmetrie. Für α=0 ergibt der ausgerichtete
Vergleich von x−r und Jy−r den Zähler
<x,Jy>−<x,r>−<r,Jy>+1. Für drei orthonormale Vektoren wäre der Quotient
genau 1/2 allein durch die gemeinsame Referenz. Hier sind Zähler und
Nenner komplex bzw. reell, der Quotient ist 0,494922+0,090077i.
Sein Betrag ist 0,50305222, bei α=π/2 dagegen 0,54543208.
Für die drei Startabstände 0,0125 / 0,00625 / 0,003125 stabilisiert
sich der erste Betrag von 0,50305339 über 0,50305234 auf 0,50305222.
Keine strenge Integrationsfehlerschranke.

Der Operator j=i[H,B] ist die Änderungsrate des HC-Kontrasts, die Rate
des Plusports ist j/2. Er ist hermitesch und antikommutiert mit B.
Auf Q ist seine Abweichung vom besten Vielfachen von D nach quelle.py
im quadratischen Mittel 28/15+1/(4t^6). Die k804-Wandkraft enthält x
und q, keinen identifizierten Stromdetektor. Das Protokoll gibt
<r,j(1)x> und <p,j(−1)y> mit Referenzphase sowie Änderungen der
Erwartungswerte in OP5-Koordinatenrichtung. Der Interferenzbeitrag
im Differenzsignal ist −2 Re des jeweiligen Kreuzterms.
Die Vergleichswerte für jx und jy sind normierte Vektorüberlappungen
als Diagnose, keine gemessenen Stromwerte. Weder sie noch ein
Differenzbetrag sind ohne Messmodell die Restkohärenz der Zeiger.
