# I9 – Bedingter Kopienschritt am Mittelpunkt

Lokale Erkundung auf 32a6bf22, nicht blind. Aus dem Projektordner mit python -B notes/research/i9_sonden_hc/weiterflug/i9_hc_relative.py reproduzierbar. Verwendet die I9-Definitionen von H512, H561 und H571. Es geht um normierte Skalarprodukte phasenabhängiger Kontaktamplituden mit gemeinsamer Phase und gleichförmigem Maß modulo π.

Für Licht B und V = √2[Pf,(1−P)f], W = LV ist E = [V,W] orthonormal. Beide Kontakte A erfüllen EᵀΦ(AᵀA)E = I₄/8 mit Φ(F) = (F+DFD)/2 auf der Schale. Wegen L² = −I in diesem Raum ist UⁿV = cos(nπ/3)V + sin(nπ/3)W. Auf derselben Wand folgt für die normierten Profile

    r_ij(n,m) = δ_ij cos((m−n)π/3).

Die Halbierung bei einem Schritt gilt nur für dieselbe Spalte. Die beiden direkten HC-Ausgänge liefern null für alle Schritte. Bei verschiedenen Wänden ist z.B. r_12(0,1) = −√3/2 in der verwendeten Vorzeichenkonvention. Ein gemeinsamer Wandparameter ist für eine feste Wand konsistent. Die Projektorzerlegung bestimmt keine räumliche Paarung zweier Detektoren.

Für beide Kontakte gilt A C16 = (Kᵀ C16 K) A und A B = −(Kᵀ B K) A. Zeitumkehr erhält die Kontaktform und invertiert U, liefert aber keine Schrittzahl. C16 V₁ = −W₁, nicht V₂. Auf dem gesamten H512-Raum ist P + U(1−P) nicht unitär. Der Defekt hat Rang 14. Dies schließt eine separate kontrollierte Messwechselwirkung mit zusätzlichem Zeiger nicht aus.

Der singuläre Faktor exp(iD/(8t²)) ist bei ±ε gleich. Im Wechselwirkungsbild hat der reguläre Generator Norm 1. Der Propagator auf jeder Seite besitzt einen einseitigen Grenzwert. Das legt keine Sprungmatrix zwischen beiden Seiten fest. Stetige Fortsetzung des regulierten Zustands liefert die Identität als Grenztransport zwischen −ε und +ε, mit Fehler höchstens 2ε. Eine andere Verklebung, insbesondere ein bedingter H571-Schritt, erfordert ein zusätzliches Gesetz.

Die Profile sind keine vollständigen Messzustände. Um r = 1/2 im Zwei-Zeiger-Modell zu begründen, müsste die Wirkung dieselbe Anfangsmode eines unabhängigen Zeigers für beide Alternativen, den relativen Schritt, die gemeinsame Auslesung und die Identifikation des Profilüberlapps mit der Gesamtkohärenz festlegen. Pro unabhängigem identischem Zeiger wäre der erforderliche Betrag 1/√2.
