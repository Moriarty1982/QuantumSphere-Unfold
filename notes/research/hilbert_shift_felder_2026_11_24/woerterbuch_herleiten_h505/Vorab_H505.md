# Vorab-Notiz H505 · Folgt das Kanten-Wörterbuch samt seiner Fassung „nur Ströme“ aus der Produktregel der Kopien?

**Stand:** 06.12.2026, vor der Rechnung festgelegt. Teilweise nicht blind (Einzelheiten je Kriterium). Anlass: Der Autor wählte am 06.12.2026, 11:02 MEZ, nach H504
die Karte „Wörterbuch H263 herleiten (H505)“. Hypothese, Kriterien, Vorwissen und Urteil: Opus. Rechnung, Gegenprobe, Fundstellen: kleines Modell.
Skript `k736_woerterbuch_h505.py` (Python, numpy, sympy), Gegenprobe `k736b_gegenprobe.wl` (Wolfram). Nummern gegen main und PR 790 (k735c–e) geprüft.

## Frage
H504: Unter der Trägerbedingung des Wörterbuchs H263 („die Kopplung der Kopie k wirkt nur auf der Kante gegenüber k“) bleiben von S, T, C nur die Ströme S.
Nachtrag PR 790 (k735c–e): Das gilt nur in einer Fassung. Ist als gemeinsamer Anteil nur mŨ zugelassen oder muss der Blockanteil spurfrei sein, bleibt S;
mit allen Zirkulanten (1, T + T², Ũ) liegen auch T und C im Kantenblock. Offen sind also zwei Dinge: (1) Woher kommt das Wörterbuch selbst? (2) Welche
Fassung gibt der Bestand vor? Hypothese: Beides folgt aus der Produktregel der G₂-Kopien (H264) mit orthonormalen Generationsrichtungen (H293, H298):
Das Produkt zweier Generationsfelder liegt ganz in der dritten Kopie und ist antisymmetrisch (also ein Strom), das Produkt eines Feldes mit sich selbst
liegt im Kern und ist für alle Generationen gleich (also nur ein gemeinsamer Anteil). Eine Kopplung, die aus Produkten der Felder gebaut ist, hätte damit
keinen symmetrischen Kantenteil und keinen ortsabhängigen Teil, und T und C fielen in jeder Fassung.

## Vorwissen geprüft
- H264 (`woerterbuch_g2_h264`, Erkundung, nicht blind): [u_a(p), u_b(q)] = 2 u_c(p × q) − 2 (p·q) sin(θ_b − θ_a) e₈; „Kopie k ↔ Kante gegenüber k“ folgt
  daraus unter „Kopie = Generation“; Orientierung (L/R) offen. Der symmetrische Teil −(p·q)(cos + sin·e₈) liegt im Kern.
- H263: Wörterbuch dort gesetzt; H265: „Kopie = Generation“ aus N̂ (H173) und Knotenkopie (H255). H293: U_k = u(2πk/3 − δ, n_k), Ströme Y_ab = ½[U_a, U_b];
  H298: die Prüfgleichung erzwingt orthonormale Richtungen n_k. H295/S8: ℂ-lineares Wörterbuch, e₈ ↔ i. H497: kein Wörterbuch für M auf der Algebra-Seite.
- H504 (`gemeinsamer_rahmen_h504`) und PR 790 (`nachtrag_traeger_fassungen`, k735c–e): Fassungen der Trägerbedingung; spurfrei: äquivarianter Raum
  zweidimensional (Ströme und reiner Kantenbetrag), nur Ströme erfüllen den Abschluss; T = ⅓ Kantenbetrag + ⅔ Orts-Kopplung, C umgekehrt.
- H342: Kopien-Wörterbuch (Richtungsfelder) und Dixon-Wörterbuch nicht mischen; dieser Test bleibt im Kopien-Wörterbuch.
- Gesamtbild: Mischung der Leptonen (OP4). Zurückgestellte Ideen: kein Auslöser.
- Das kleine Modell sucht ergänzend nach „Produkt zweier Generationsfelder“, „u_a u_b“, „Kantenbetrag“, „Orts-Kopplung“ und trägt Fundstellen in
  `k736_fundstellen.md` ein.

## Aufbau
Sedenionen wie k481, Kopienfelder u(θ, q) = (cos θ · q, sin θ · q), Kern span{1, e₈}. Generationsfelder wie k510: U_k = u(2πk/3 − δ, n_k), n_k orthonormal,
Lagen (N) und (G), δ = π/12 (Registerbaum) und δ = π/12 − φ, dazu Kontrolle mit zufälligen nicht orthonormalen n_k. Projektionen: auf die Kopie bei Winkel θ
(Kopie c, auch mit Versatz) und auf den Kern. Matrixseite wie k732/k735: S, T, C, J_ab, Zirkulanten 1, T + T², Ũ.

## Hypothesen und Kriterien
- **K0 (Kontrolle, nicht blind):** Formel H264 (Rest < 10⁻¹²), U_k und n_k aus k510 reproduziert.
- **K1 (teilweise nicht blind):** Für alle neun Produkte U_a U_b (a, b ∈ {0, 1, 2}) und beide Reihenfolgen: Zerlegung in Kernteil und Teile in den drei
  Kopien-Ebenen (genauer: in span{u(θ, ·)} für jedes θ, also auch versetzte Kopien). Kriterien (Rest < 10⁻¹²):
  (a) a ≠ b: Kernteil null, Nicht-Kern-Teil antisymmetrisch in a ↔ b (U_a U_b = −U_b U_a) und in einer einzigen Kopien-Ebene; welche (dritte Kopie,
  gegebenenfalls um 2δ oder 3δ versetzt) wird berichtet. Erwartung: dritte Kopie (H264), nicht blind für δ = 0; blind für δ ≠ 0.
  (b) a = b: ganz im Kern, und der Kernteil ist für alle drei k gleich (generationsblind). Blind.
  (c) Kontrolle: mit nicht orthonormalen n_k tauchen symmetrische Kernteile und ein ortsabhängiger Teil auf (zeigt, dass (a), (b) an der Orthonormalität hängen).
- **K2 (blind): Übertragung auf die Matrixseite.** Wörterbuch W (gesetzt für den Test, aus H263/H264/S8): Nicht-Kern-Teil des Produkts der Kante {a, b}
  ↦ Matrix im 2×2-Block {a, b} mit gleicher Symmetrie (antisymmetrisch ↦ J_ab, symmetrisch ↦ Kantenbetrag E_ab + E_ba), Kernteil ↦ Zirkulante (1 ↦ 1,
  e₈ ↦ i·(reeller antisymmetrischer Zirkulant), also Ũ). Bildraum B = Spann der Bilder aller Produkte mit S₃-äquivarianter Abhängigkeit vom Dublett.
  Gemessen: Rest von L_Z(u_k) (Z = S, T, C, je k) nach Projektion auf B, (i) mit B wie gebaut, (ii) mit B plus allen Zirkulanten (Fassung „alle Zirkulanten“
  aus PR 790). Kriterium „Bild trennt“: Rest von S < 10⁻¹², von T und C > 10⁻⁶, und zwar auch in (ii).
- **K3 (Bericht):** Welche Eingaben K1 und K2 benutzen (Kopie = Generation, orthonormale n_k, Kopplung aus Produkten der Felder, Wörterbuch W mit e₈ ↦ i).
  Wird für die Fassung eine Eingabe gebraucht, die nicht schon im Bestand geführt ist, wird sie benannt.

## Urteil, vorab festgelegt
- **trägt:** K1 (a) und (b) exakt, und K2 trennt in beiden Fassungen, mit Eingaben, die schon im Bestand stehen (H264, H265, H293/H298, S8).
- **trägt teilweise:** K1 exakt, aber K2 trennt nur in Fassung (i), oder K2 braucht eine neu benannte Eingabe (etwa „die Kopplung ist aus Produkten der
  Felder gebaut“, falls diese nicht im Bestand steht); oder K1 (b) scheitert (ortsabhängiger Kernteil), K1 (a) trägt.
- **widerlegt:** K1 (a) scheitert (symmetrischer Nicht-Kern-Teil oder Kernteil bei a ≠ b mit orthonormalen n_k), oder T bzw. C liegen in Fassung (i) im Bildraum.
Tritt ein Fall auf, den die Regel nicht vorsieht, wird das offen gesagt und nach dem Sinn der Frage entschieden.

Was nicht folgt: die Orientierung (L/R, Vorzeichenbit, H264 (b)), Linearität, Stärke (Z4), B4. Das Register bleibt unverändert.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Das Wörterbuch H263 und „nur Ströme“ haben keinen eigenen Eintrag (H263 hängt an B4 und S11). Der Test kann zeigen, dass
beide aus geführten Einträgen folgen; die Zahl der Einträge ändert er nicht.
