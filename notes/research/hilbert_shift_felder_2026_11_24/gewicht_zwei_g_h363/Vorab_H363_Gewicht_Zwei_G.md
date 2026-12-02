# Vorab-Notiz H363: Wählt G auf der Sphäre des Modells genau zwei Moden je Stufe aus (Gewicht 2)?

Datum: 2026-12-02. Nummern: H363, k591 (gegen `main`, offene PRs und Zweige geprüft; mit dem Thread zu δ_CP abgestimmt).
Auftrag des Autors nach H362: „weiter“. Die Koordination nennt als nächsten Schritt Option 2 der Weggabel aus H362: prüfen,
ob die Linkshändigkeit von G den einen Faser-Sektor auswählt und damit das Gewicht 2 liefert.

## Frage

H362: Stufe k der Hopf-Sphäre hat (k+1)² Moden; das Gewicht 2 der Zählregel braucht eine Auswahl. Dort war sie von Hand
gesetzt („ein Faser-Sektor, m = ±j“). Der Erzeuger der Feldgleichung G = −½L(e) − R(e) (e die Verdopplungseinheit; H247,
H267, H288) wirkt als lineares Vektorfeld auf der Einheitssphäre der Wandalgebra (S³ in Dimension 4, S⁷ in 8, S¹⁵ in 16) und
damit auf deren Feldmoden. Wählt G je Stufe genau zwei Moden aus, und hängt das an seiner Hand?

## Seed-Liste

Betroffen: **S2** (Teil „Gewicht 2 je Spin“, C1) und über sie Z1. Der Eintrag fällt nur, wenn das Gewicht ohne neue Regel
folgt (Urteil „trägt“). Trägt nur ein Teil, bleibt die Zahl gleich.

## Vorwissen geprüft

- H247/H267 (`hand_feldgleichung_h267/`): G dreht Kern und Richtungen gegensinnig (−3 : 1), als Linksmultiplikation; Ladungen
  3/2 (Kern span{1, e}) und ½ (Richtungen). H295: L(e) = 2G = −R(e) auf den Richtungen.
- H278: G ist antisymmetrisch bei Verdrehung (e² = −1); an einer Spiegelwand (e² = +1) nicht.
- H288: Gewichte ½ : 1 eindeutig in den nicht assoziativen Mustern; in Dimension 4 ist das zweite Gewicht frei.
- H355 (Gewicht 2), H361 (keine so(3) durch G; 24 Wandmuster), H362 (Modenbild; B2–B5 liegen fest; Auswahl von Hand).
- Kein früherer Test lässt G auf Feldmoden der Sphäre wirken.

## Offenlegung: weitgehend nicht blind

Aus den bekannten Ladungen steht vor der Rechnung fest: Eine Mode z^a z̄^b hat die G-Ladung
−3/2·(a₀ − b₀) + ½·Σ(a_i − b_i) (Kern-Koordinate z₀, Richtungen z_i). Auf Stufe k ist der Betrag nur für z₀^k und z̄₀^k
maximal (3k/2). Erwartet also: genau 2 G-extremale Moden je Stufe, ein komplex konjugiertes Paar in der Kern-Ebene, weil die
Kern-Ladung größer ist als die der Richtungen. Für aL(e) + bR(e) ist die Kern-Ladung a + b, die der Richtungen a − b (in
Dimension ≥ 8); erwartet: genau 2 ⇔ ab > 0. Damit hinge das Gewicht 2 nicht an der Hand (a ≠ b), sondern daran, dass L und R
gleichsinnig eingehen. Teile A und B sind deshalb Nachrechnungen (nicht blind). Blind sind die Mustertabelle (Kontrolle) und
die Zahlen in Teil C.

## Teile und Kriterien (vor der Rechnung festgelegt)

**Teil A (nicht blind).** G in Dimension 4, 8, 16 im Standardmuster (alle Verdrehungen) aus dem Wandprodukt bauen;
Antisymmetrie und Spektrum; auf harmonischen Polynomen der Stufen k = 1 … 5 die Zahl der Moden mit maximalem Betrag der
G-Ladung auszählen. Kriterium A: genau 2 für jedes k und jede Dimension.

**Teil B (nicht blind).** Dasselbe für aL(e) + bR(e) mit (a, b) aus {(1,0), (0,1), (½,1), (1,½), (1,1), (½,−1), (1,−1)}.
Kriterium B: Liste der (a, b) mit genau 2; geprüft wird, ob sie mit „ab > 0“ übereinstimmt (Dimension 4 gesondert).

**Kontrolle K (blind).** Alle Wandmuster (Vorzeichen g je Verdopplung: 4 in Dimension 4, 8 in Dimension 8, 16 in
Dimension 16): in wie vielen ist G antisymmetrisch (erzeugt eine Bewegung der Sphäre), und in wie vielen davon gibt die
Auswahl genau 2? Kriterium K: genau 2 in jedem Muster, in dem G antisymmetrisch ist ⇒ die Auswahl hängt nicht am Muster.
Zusätzlich: Liegt das ausgewählte Paar in einem Faser-Sektor (Lesart H362: holomorph, m = ±j) oder ist es ein konjugiertes
Paar aus beiden Sektoren? Ist der Fluss von G selbst eine Hopf-Faserung (alle Ladungen betragsgleich) oder nicht?

**Teil C (blind): Zählung mit Gewicht 2 auf der Sphäre, auf der G wirkt.** Σ 2·2^(−γ c_k) = 1 mit der Laplace-Fläche der
jeweiligen Sphäre, auf die tiefste Stufe normiert: S³ √(k(k+2)/3) (Register, nicht blind), S⁷ √(k(k+6)/7),
S¹⁵ √(k(k+14)/15); dazu die Fläche aus der G-Ladung selbst, c_k = k (bekannt aus H360/H362: 0,475704), und der
Laplace-Operator der Kern-Ebene allein (S¹, c_k = k, dasselbe). Kriterium C: im Fenster [0,549074; 0,549784] oder nicht.

## Urteil nach Regel

- trägt: K erfüllt, die Auswahl braucht keine Regel außer G selbst, sie hängt an der Hand von G (fällt für die
  gespiegelte Kombination), und die Zählung auf der Sphäre, auf der G in der vollen Algebra wirkt, liegt im Fenster.
- trägt teilweise: A und K erfüllt (G hat je Stufe genau zwei extremale Moden: ein Träger für das Gewicht 2 ohne
  Faser-Sektor von Hand), aber die Regel „nur extremale Moden zählen“ bleibt gesetzt, oder die Auswahl hängt nicht an der
  Hand, oder Fläche und Auswahl passen nur in Dimension 4 zusammen.
- widerlegt: A fällt (nicht genau 2), oder K fällt (die Auswahl hängt am Muster).

Erwartung: trägt teilweise. Register bleibt Zählpostulat, OP1 offen, unabhängig vom Ausgang.

## Werkzeugwahl

numpy (Wandprodukt wie k589, Operatoren auf Polynomräumen), mpmath (Zählungen); Wolfram Language als Gegenprobe (Ladungen,
Abzählung der extremalen Moden, Zählungen). Qiskit nicht einschlägig.
