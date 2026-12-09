# Oktantmessung aus HC-Port und Dreierzyklus

r16.5 dokumentiert einen Clifford-Dreierzyklus auf der Pauli-Operatorebene, aber keinen entsprechenden linearen Feldtransport auf χ. Im Register lässt sich der Zyklus durch U=(I−i(σ_x+σ_y+σ_z))/2 darstellen. Er führt σ_x→σ_y→σ_z→σ_x durch Konjugation; U³=−I, also Ordnung drei auf Operatoren.

Mit F=I⊗U⊗U² wird ein einziger positiver x-Port auf allen drei Strängen unter Konjugation zu P_x⊗P_y⊗P_z. Seine Kompression auf Sym³ liefert den bereits konstruierten +++-Effekt. Der so entstandene Effekt ist auf Sym³ invariant unter dem gemeinsamen Dreierzyklus, weil dieser die Faktoren zyklisch verschiebt und die Kompression Strangpermutationen trivial wirken lässt. Die Invarianz wurde exakt geprüft.

Wenn dagegen derselbe Zyklusschritt auf alle drei Stränge angewendet und über die drei Schritte gemittelt wird, entsteht die Mischung aus P_x^⊗3, P_y^⊗3 und P_z^⊗3. Die komprimierte Mischung hat Spektrum {1/2,(3+√3)/12,(3−√3)/12,0} und Rang drei; der benötigte Oktanteffekt hat Rang eins. Beide sind gegen den gemeinsamen Zyklus invariant. Die Zyklussymmetrie erlaubt also die gesuchte Auslese, erzwingt sie aber nicht. Erforderlich ist ein relativ adressierter Zyklusschritt je Strang oder eine äquivalente Vorschrift für die gemeinsame Auslese.

Wolfram Language liefert Achsenzyklus, Kompressionstest und Spektren. Die Rechnungen sind Operatorrechnungen; es wurde keine Gatterimplementierung als nativer HC-Schritt gesetzt.
