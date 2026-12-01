# Vertauschungsschutz des Seesaw-Kanals und Grenze der Familienauslese

01.12.2026. Analytische Erkundung nach Bosonische_Winkelschleife.md. Wir prüfen, ob eine genaue diskrete Symmetrie die Beziehung y=X schützen kann. Es geht um zwei verschiedene Ebenen. Zuerst wird ein paarweiser Seesaw-Aufbau konstruiert. Danach wird geprüft, ob die bisherige kinetische Geometrie eine Spiegelung der Auslesedifferenz zulässt. Der Registerwert bleibt Eingabe, der Ansatz ist kein neuer Test des Registers.

## Ein wirklich vertauschungsgeschützter Schritt

In der bereits durch nichtentartete geladene Massen festgelegten Familienbasis sei X=1−1/ξ² mit ξ=U·V>1. Wir fügen zwei reelle elektroschwache Singulettskalare s₁,s₂ und zwei schwere Majorana-Singuletts N₁,N₂ hinzu. Die gemeinsame Z₂-Symmetrie vertauscht s₁↔s₂ und N₁↔N₂ und lässt die linksseitigen geladenen Eigenrichtungen fest.

Das Skalarpotential

    W_s = λ(s₁²+s₂²−F_s²)²/4 + κ_s(s₁−s₂)²/2

mit positiven λ,κ_s,F_s hat ein Minimum s₁=s₂=±F_s/√2, das diese Vertauschung erhält. Die kanonischen Massenquadrate sind 2λF_s² und 2κ_s. Wir setzen eine reelle Dirac-Kopplungsmatrix, bis auf den gemeinsamen elektroschwachen Faktor v_H/(√2Λ_F), an:

    D(s₁,s₂) = [[a√X s₁,          a√X s₂],
               [b√(1−X) s₂,      b√(1−X) s₁]].

Die entsprechenden Terme mit bar(L), H_tilde und N sind elektroschwach invariant. Wenn S die Zweiervertauschungsmatrix ist, gilt D(s₂,s₁)=D(s₁,s₂)S. Der Ansatz M_N=M₀ I+M₁ S mit M₀>|M₁| für die schwere Massenmatrix ist ebenfalls invariant. Im vertauschungsinvarianten Vakuum sind die beiden Dirac-Spalten gleich. Das gerade schwere Singulett koppelt in dieser Ordnung an die Leptonen, und das ungerade Singulett besitzt keinen direkten Dirac-Mischterm mit den geraden Leptonen. Diese Auswahlregel gilt bei exakter ungebrochener Z₂-Symmetrie für einen solchen Einteilchen-Mischterm. Wechselwirkungen mit zusätzlichen ungeraden Fluktuationen bleiben erlaubt.

Im führenden Seesaw-Operator ist der leichte Beitrag Rang eins. Die normierte Auslese ist

    y = a² X/[a² X + b²(1−X)].

Für 0<X<1 ist y=X genau dann erfüllt, wenn |a|=|b|≠0. Die neue Vertauschung tauscht Spalten. Sie lässt die beiden Zeilenfaktoren unabhängig. Eine Änderung a/b von 1 auf 1,01 verschiebt bei X=β_sym² den Überlapp von 0,301846513311 auf 0,306056746775. Dieser Zahlenvergleich zeigt einen erlaubten Baumordnungsparameter, keinen geschätzten Schleifeneffekt.

## Symmetrie auf den beiden gemeinsamen Leptonrichtungen

Eine gemeinsame ungebrochene unitäre Transformation auf dem linksseitigen Zweifamilienraum muss mit beiden Massenquadratmatrizen vertauschen. Bei nichtentarteten geladenen Massen ist sie in deren Eigenbasis diagonal. Eine nichtentartete neutrale Eigenrichtung mit 0<y<1 hat in derselben Basis einen Projektor mit nichtverschwindendem Nebendiagonaleintrag. Kommutation mit diesem Projektor erzwingt gleiche Diagonalphasen. Die gemeinsame unitäre Wirkung auf den linken Raum ist damit skalar. Sie kann eine Gleichheit der Beträge a und b nicht über nichttriviales Mischen dieser zwei Richtungen erzwingen. Eine gemeinsame antiunitäre Reellheitsbedingung kann die Phasen einschränken und liefert für sich keinen festen inneren Winkelbetrag. Unterschiedlich gebrochene Symmetrien der beiden Sektoren oder zusätzliche Familien sind andere Fälle.

## Ausschluss einer lokalen Spiegelung in der bisherigen Produktkinetik

Die kinetische Zielraummetrik der zwei Zeitvektoren und der zwei ursprünglichen Flavons ist das Produkt zweier skalierter hyperbolischer Räume und eines flachen vierdimensionalen Raums. Die Krümmungsnullität, also die Teilmenge der Tangentialrichtungen, deren Einsetzung in den Krümmungstensor immer null liefert, ist genau der flache Faktor. Jede nichtverschwindende hyperbolische Komponente liefert mit einer passenden senkrechten Richtung im selben Faktor eine nichtverschwindende Krümmung. Jede lokale kinetische Isometrie erhält damit den flachen und den gekrümmten Tangentialraum. Sie spaltet sich lokal in eine Transformation auf den Zeitfeldern und eine auf den Flavons.

Die normierte Differenz ist ρ=y−X. Würde eine solche Isometrie auf offener Umgebung ρ auf −ρ abbilden, müsste wegen der unabhängigen Faktoren gelten y′+y=X′+X=z mit konstanter Zahl z. Es wäre X′=z−X. Aus der Produktmetrik folgt jedoch mit F=f_U⁻²+f_V⁻²

    |∇X|² = 4 F X(1−X)².

Wegen der Isometrie müsste X(1−X)²=(z−X)(1−z+X)² auf einem offenen X-Intervall gelten. Die beiden kubischen Leitkoeffizienten haben entgegengesetzte Vorzeichen. Das widerspricht der Identität für jeden Wert von z. Für ξ>1 variiert X auf jeder offenen Zeitfeldkarte.

Auch die unnormierte Vierform-Quelle lässt sich so nicht exakt spiegeln. Schreibe t=ξ², Q=(Χ·Φ)², R=|Χ|²|Φ|², C=t(Q−R)+R. Wähle ein generisches Familienpaar und sein Bild mit Q<R und Q′<R′. Aufgrund der Produkterhaltung erzwingt C′=−C auf einer offenen Zeitfeldkarte eine affine Abbildung t′=αt+s mit α<0. Aus |∇t|²=4 F t(t−1) folgt die Identität α²t(t−1)=(αt+s)(αt+s−1). Koeffizientenvergleich ergibt als einzige fallende Möglichkeit α=−1,s=1. Das sendet t>1 aus seinem zulässigen Bereich. Damit gibt es in der hier benutzten kinetischen Geometrie keine solche exakte lokale Spiegelung des Quelloperators.

Dieser Ausschluss betrifft punktweise Feldtransformationen, welche die kinetische Metrik erhalten und die genannten Operatoren auf einer offenen Umgebung exakt spiegeln. Eine lineare Spiegelung eines Tangentialkovektors an einem einzelnen Punkt, andere kinetische Kopplungen oder Symmetrien mit einer größeren Feldausstattung bleiben außerhalb der Aussage.

## Der Winkel-Gegenoperator ist im bisherigen Potential erlaubt

Für die bisherige bosonische Wirkung im Nullflusssektor genügt sogar Invarianz des Gesamtpotentials unter einer kinetischen Punktisometrie. Schreibe mit p=(Χ,Φ), S=Q−R und j>0

    V(t,p) = A(t) + B(p) + j(tS(p)+R(p))²/2.

Wegen der kinetischen Aufspaltung hängen t′ nur von den Zeitfeldern und p′ nur von p ab. Ziehe die Potentialinvarianzgleichungen für zwei feste Werte p₁ und p₂ jeweils von der Gleichung für p₀ ab. Die unbekannten Terme A(t), A(t′) fallen weg. Auf der Bildseite ergeben sich zwei lineare Gleichungen für t′² und t′ mit Koeffizienten aus den Differenzen der Funktionen S′² und 2S′R′. Diese lassen sich auf jeder offenen Flavonkarte so wählen, dass die Matrix invertierbar ist. Bei festem generischem y′ skaliert das Wertepaar mit R′², und das Verhältnis der Komponenten ändert sich mit y′. Damit liegen die Werte auf keiner affinen Geraden.

Auf der ursprünglichen Seite stehen Polynome in t vom Grad höchstens zwei. Also sind sowohl t′ als auch t′² solche Polynome. Da t′ lokal variiert, folgt t′=αt+s mit α≠0. Die schon verwendete Normidentität liefert 2s=1−α und s(s−1)=0. Von den beiden Lösungen erhält nur α=1,s=0 den Zweig t>1. Nun ergibt der Vergleich der Koeffizienten von t² und t in der ursprünglichen Potentialinvarianz S′²=S² und S′R′=SR. Wegen S,S′≤0 folgt S′=S. Damit gilt R′=R für S≠0 und durch Stetigkeit auch am Rand. Insbesondere ist Q′=Q.

Somit erlaubt jede kinetische Punktisometrie dieses Gesamtpotentials den Gegenoperator εQ. Am inneren Zielpunkt gilt bei festen t und R die Ableitung ∂Q/∂y=R>0. Ein unabhängiger Koeffizient ε kann das Minimum also verschieben. Der Schluss gilt für die angegebene Produktkinetik und Potentialform im Nullflusssektor.

## Rechenkontrolle

Python prüft die Parität des Dirac-Blocks, das entkoppelte Singulett, die Rang-eins-Auslese und ihre Empfindlichkeit. Wolfram prüft den Vertauschungsrest, die Skalarmassen, die Seesaw-Determinante, die beiden Normformeln und die Koeffizientenwidersprüche. Die geometrische Aufspaltung und die Wirkung der gemeinsamen ungebrochenen Leptonsymmetrie wurden unabhängig algebraisch geprüft. Nullwerte sind symbolische Prüfresiduen. Der letzte Nullwert ist der Rückgabewert von Print. Keine Messdaten oder Quantenschaltung. OP1 und OP4 bleiben offen.
