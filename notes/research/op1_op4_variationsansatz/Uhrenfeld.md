# Dynamischer Beobachterrahmen und Energie bei fester Ladung

30.11.2026. Analytische Erkundung nach dem kalibrierten Referenzfall. Wir lassen den Materiebeobachter durch ein zusätzliches shift-symmetrisches Skalarfeld χ darstellen. Das elektromagnetische Feld bleibt ein konstantes, externes Testfeld. Ziel ist zu prüfen, ob der zuvor kalibrierte Zustand in dieser Erweiterung von einer Wirkung ausgewählt wird. Der Registerwert bleibt Eingabe.

## Kovariante Definition

Signatur (+,−,−,−). Sei k_μ=∂_μχ mit Y=k_μk^μ>0 und u^μ=k^μ/√Y. Elektrisches und magnetisches Feld sind die Projektionen F u und (*F)u. Ihr Betragsverhältnis x=B_u²/E_u² ist damit ein Skalar des Systems aus Maxwell-Hintergrund und Uhrenfeld. Im elektrisch reinen Referenzsystem liege E entlang z. Dann gilt

    x = (k_x²+k_y²)/(k_0²−k_z²).

Das folgt aus E_u²=S(1+u_x²+u_y²), B_u²=S(u_x²+u_y²) mit S>0. Auf dem transversalen Hintergrund (k_y=k_z=0) ist x=k_x²/k_0² und β=√x. Die Normierung liefert die Beträge B_u und √S für eine mögliche Feldzuordnung. Das Uhrenfeld liefert für sich keinen gerichteten Familienoperator und keinen Grund für dessen Kopplungsbeträge.

Wir wählen die lokale Wirkung mit L=P(Y)−V(x) und V aus Referenzfall.md. P ist eine unabhängige kinetische Funktion. Da L nur von konstanten Hintergrundgrößen und ∂χ abhängt, ist die Feldgleichung ∂_μ(∂L/∂k_μ)=0 für jeden konstanten zulässigen Gradienten erfüllt. Die Bewegungsgleichung allein selektiert keinen dieser homogenen Ansätze.

## Welches Potential tatsächlich variiert wird

Im elektrisch reinen Referenzsystem sei N=∂L/∂k_0 die Dichte der erhaltenen Shift-Ladung. Zur homogenen Energiebilanz wählen wir N als feste Größe und lassen den räumlichen Gradienten variieren. Das ist eine gewählte Randbedingung. Bei einem durch Randwerte oder Windung festgehaltenen Gradienten wäre diese Variation nicht verfügbar.

Die Legendre-Transformation H=N k_0−L ergibt bei festem N

    ∂H/∂k_x = −∂L/∂k_x = 2 k_x [P_Y + V_x/k_0²].

Am bisherigen Potentialminimum V_x=0 ist dies für k_x>0 und P_Y>0 positiv. Der eingestellte Referenzpunkt ist in dieser Wirkung somit kein stationärer Punkt der festen-Ladungs-Energie. Für einen stationären Punkt mit k_x≠0 muss vielmehr

    V_x = −P_Y k_0²,
    N = 2 P_Y k_0 (1−x)

gelten. Bei V aus dem Referenzfall lautet die neue Anpassung g/K = 4x/(1−x)³ + P_Y k_0²/K. Sie hängt zusätzlich von der kinetischen Funktion und der gewählten Ladung ab.

## Linearer Test und ein angepasster Punkt

Am früheren Potentialminimum V_x=0 kann die quadratische Fluktuation dennoch berechnet werden. In der momentanen Ruhbasis des Uhrenfelds sind die Koeffizienten von (∂_tπ)² und den beiden unbetroffenen (∂_⊥π)² in der Hesse-Matrix A=2P_Y+4Y P_YY und −2P_Y. Für die vom Querboost ausgezeichnete Richtung kommt die positive räumliche Steifigkeit G=4x(1−x)²V_xx/Y hinzu. Die entsprechenden quadratischen Phasengeschwindigkeiten sind 2P_Y/A quer dazu und (2P_Y+G)/A längs dieser Richtung. Die ungestörte P(Y)-Formel ist die übliche kinetische Schallgeschwindigkeit, siehe [Garriga und Mukhanov](https://arxiv.org/abs/hep-th/9904176). Der Zusatz G wurde für den Maxwell-Hintergrund separat berechnet.

Für kanonisches P=Y/2 ist das Quadrat der Phasengeschwindigkeit entlang der ausgezeichneten Richtung größer als eins, sobald G>0. Im Beispiel P=Y/2+λY²/4, λY=1 und K/Y=0,1 liegt es bei etwa 0,89725 gegenüber 2,58901 im kanonischen Modell bei demselben G. Diese Rechnung betrifft lineare Wellen um einen konstanten Hintergrund, mit externem F und ohne Aussage über höhere Ableitungen oder eine UV-Vervollständigung.

Passen wir denselben Zielwert stattdessen an die feste-Ladungs-Energie an, folgt im Zahlenbeispiel g/K=17,871578 gegenüber 3,548080 im reduzierten Potential. Die radiale Krümmung der Hamiltondichte ist positiv, H_xx=2,472581 in den gewählten Einheiten. Die Azimutrichtung im Raum senkrecht zu E bleibt exakt flach: L_yy=0. Das Potential und P hängen nur vom Betrag des transversalen Gradienten ab. Ein konstanter rotierter Gradient liegt auf demselben Kreis. Im reinen azimutalen Kanal fehlt deshalb auf quadratischer Ableitungsordnung die räumliche Steifigkeit. Ein allgemeiner Stabilitätsbeweis mit dynamischem Maxwell-Feld, Randbedingungen und höherer Ableitungsordnung liegt damit nicht vor.

## Kontrolle

Python wertet die Koeffizienten und die Krümmung bei fester Ladung aus. Ein falscher Faktor 2 in der ersten Implementierung der Stationaritätsbedingung wurde nach einer fehlgeschlagenen Querkrümmungs-Kontrolle korrigiert. Der gespeicherte Lauf erfüllt die Querbedingung exakt in der Wolfram-Gegenprobe. Wolfram prüft die Legendre-Ableitung, Ladungsrelation, Hesse-Matrix in der Ruhbasis und das numerische Hesse-Beispiel unabhängig. Nullreste sind symbolische Prüfresiduen, der letzte Nullwert ist der Rückgabewert von Print. Keine Messdaten oder Quantenschaltung. OP1 und OP4 bleiben offen.
