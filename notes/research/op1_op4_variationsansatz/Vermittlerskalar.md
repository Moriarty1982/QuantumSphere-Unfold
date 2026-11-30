# Selektiver Vermittler für die Lepton-Ausrichtung

30.11.2026. Analytische Erkundung nach Zwei_Flavons.md. Wir übernehmen dessen zwei reelle Dubletts Φ=(p,q) und Χ=(a,b), den geladenen und neutralen Rang-eins-Kanal und den kalibrierten Wert der gemischten Quartik. Wolfram Language dient zur exakten Prüfung, Python zur numerischen Kontrolle der statischen Elimination. Kein Messdatenfit oder neuer H-Test.

## Warum die vorhandenen Leptonoperatoren keine schützende lineare Symmetrie zulassen

Seien R_L, R_Φ und R_Χ die reellen orthogonalen Matrizen derselben Symmetrieoperation auf dem gemeinsamen linksseitigen Leptondublett und den beiden Flavons. Betrachte Symmetrien, die die vorhandenen einzelnen Yukawa-Operatoren separat erhalten und die rechten Zustände N_R und e_R nur mit eindimensionalen reellen Charakteren s_N und s_e transformieren. Das neutrale Skalarprodukt bar(L)·Φ N_R und das geladene Skalarprodukt bar(L)·Χ e_R erfordern dann

    R_Lᵀ R_Φ = s_N I,    R_Lᵀ R_Χ = s_e I,
    also R_Φ = s_N R_L und R_Χ = s_e R_L.

Ein mögliches Higgs-Vorzeichen lässt sich in die Charaktere einbeziehen. Daher transformiert Χ·Φ nur mit dem Vorzeichen s_N s_e. Der störende Term (Χ·Φ)² bleibt invariant. Diese Aussage benutzt nur die beiden ausgewählten Yukawa-Operatoren und gilt auch bei größeren orthogonalen Gruppen, solange sie diese Operatoren in derselben Form und mit denselben getrennten rechten Zuständen erhalten. Sie schließt zusätzliche Felder, andere Operatoren oder eine andere Einbettung nicht aus.

## Schwerer Skalar als konkreter Ursprung der gewünschten Kopplung

Setze d_ν=p²−q² und d_e=a²−b². Beide Größen sind gerade unter den Achsenspiegelungen und ungerade unter dem simultanen Tausch der Familienachsen. Ein reeller elektroschwach singulärer Skalar Z mit derselben Tauschparität erlaubt

    V_Z = M² Z²/2 + Z (α d_ν + δ d_e),    M² > 0.

Die Quellenkopplungen α und δ haben Massendimension 1. Für konstante Felder ist Z* = −(α d_ν + δ d_e)/M². Einsetzen liefert

    V_eff − V_bare =
      −α² d_ν²/(2M²) − δ² d_e²/(2M²) − (α δ/M²) d_ν d_e.

Der gewünschte Koeffizient ist g = −αδ/M². Der problematische Kreuzterm 2apbq, der in (Χ·Φ)² enthalten ist, entsteht in dieser Baumordnungs-Elimination nicht. Das Vorzeichen g > 0 setzt entgegengesetzte Vorzeichen der beiden Quellenkopplungen voraus. Im kalibrierten Beispiel genügen α/M = 1 und δ/M = −0,696490018213. Die Selbstquartiken werden durch die beiden Diagonalbeiträge verschoben. Um dasselbe niederenergetische Potential zu reproduzieren, sind die entsprechenden nackten Quartiken am Matchingpunkt höher zu wählen.

Für diese Wahl lässt sich das volle Potential schreiben als das stabile Potential der Zwei-Flavon-Erkundung plus das Quadrat M²[Z+(α d_ν+δ d_e)/M²]²/2. Das ausgewählte Minimum des effektiven Potentials hebt sich damit zu einem Minimum im Fünf-Skalar-Modell. Beim statischen Hesse-Test ist der Schur-Komplementrest des schweren Quadrats exakt null. Positive kanonische kinetische Terme werden vorausgesetzt. Für veränderliche Quellen führt der kinetische Term von Z zur Impulsabhängigkeit. Die rein lokale Quartik ist der führende Term für Impulse klein gegen M. Die Zahlenkontrolle mit zwei M-Werten betrifft das konstante Potential.

## Was im Skalarteil geschützt ist

Das isolierte Skalarpotential besitzt unabhängige Vorzeichenwechsel der vier Komponenten. Ein Flip von p allein ändert den Störterm um 4abpq. Bei symmetrieerhaltender Regularisierung können reine Skalarbeiträge den ungeraden Kreuzterm daher nicht erzeugen. Andere gerade Quartiken bleiben erlaubt. Im vollständigen Leptonmodell sind die unabhängigen Vorzeichenwechsel durch die gemeinsame Leptonbasis im Allgemeinen nicht vorhanden. Der erste Abschnitt zeigt, warum sie in der angenommenen Form der Yukawa-Operatoren nicht als zusätzliche gemeinsame lineare Schutzsymmetrie funktionieren. Der Koeffizient aus der vollständigen Lepton- und Eichdynamik ist ungeprüft.

Damit gibt es einen konkreten Baumordnungsmechanismus für die selektive Kopplung. Der Zahlenwert bleibt angepasst, und die Identifikation des neutralen Flavons mit den Feldgrößen des Companion bleibt eine Voraussetzung. OP1 und OP4 bleiben offen.

## Rechenkontrolle

Wolfram prüft die exakte Elimination, die Quadratform, das Schur-Komplement und beide Komponenten der orthogonalen Gruppe. Die symbolischen Nullwerte sind Residuen. Das abschließende Null ist der Rückgabewert von Print. Python setzt das kalibrierte Verhältnis bei zwei Vermittlermassen ein und prüft die isolierte gemischte Energie nach Mitnahme der Selbstquartiken. Der Ansatz enthält keine Quantenschaltung oder Bandsteuerung.
