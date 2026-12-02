# H374 · Welche Wand ist die Wand zu M, wenn sie nicht die Kerntiefe ist?

02.12.2026, vor der Rechnung. Anlass: Weggabel aus H373, Option (b), vom Autor auf der Karte gewählt (2.12.2026, 23:13). Nummern H374,
k602 (Wolfram, Hauptrechnung), k602b (Python, Gegenprobe), gegen main und die offenen Zweige geprüft. Arbeitsteilung nach der Regel des
Autors vom 2.12.2026.

## Ausgangslage

H372/H373: Ist die Wand zu M die Tiefe τ = ln r des Kerns, dann braucht die Nähe β_sym ≈ ½ ln 3 zwei Werte der Kernkonstanten c zugleich
(c = 0 für die Null-Lesart, c = 1 für die glatte Zählung mit γ = 2). Das geht an einer Wand nicht. Also muss die Wand zu M, wenn die
Lesart ½ ln 3 bleiben soll, eine andere Wand sein.

Kandidat im Bestand: die φ⁴-Wand aus k449/H275 (V = λ(φ² − 1)², Profil φ_K = tanh(x/w), Wand 3 : 1). H275 fand: Das Profil ist die
Boost-Gleichung (Spiegel, tanh), die Tiefe x/w ist additiv, und ½ ln 3 entsteht genau dann, wenn M die **Lage** in der Wand abliest statt des
Feldwerts (neue Setzung K2 in H275, „Lagefeld = Nullmode“, im Bestand nicht vorhanden).

## Idee

Eine Wand bricht die Verschiebungssymmetrie. Ihr Schwankungsoperator −∂² + V″(φ_K) hat deshalb exakt eine Nullmode (∝ φ_K′), die
Lagekoordinate X der Wand ist frei: Ẍ = 0, ihr Fluss ist linear, der Erzeuger in der Ebene (X, Ẋ) nilpotent, also u² = 0 ohne Wahl
(Goldstone). Dieselbe Wand trägt im Profil die Spiegel-Lesart (tanh) und in der gebundenen Formmode und im Kontinuum Verdrehungen. Wäre die
Wand zu M diese Wand, dann:

- liefert die glatte Zählung (c = 1, γ_s = 2) den Feldwert φ* = 1/γ_s = ½ am Ort von M (Spiegel-Lesart des Profils, H275 B),
- liefert die Nullmode die Lage X* = w·artanh(φ*) = w·½ ln 3 (Null-Lesart, linear),

und die beiden Werte von c aus H373 stehen an einer Wand nebeneinander, ohne sich zu widersprechen: das Profil zählt, die Lage misst.

## Teilweise nicht blind

Das Pöschl-Teller-Spektrum der φ⁴-Wand (0, ¾ m², Kontinuum ab m²) ist Lehrbuchwissen. artanh(½) = ½ ln 3 ist bekannt (H271, H275).
Vor der Rechnung bemerkt (nicht blind, zählt nicht als Treffer): Die Formmode hat ω/m = √3/2 = 1/cosh(½ ln 3), also den Betrag von ½ + J
aus H288. Blind sind: ob die Casimir-Zählung (c = 0) an derselben Wand eine Lage im Korridor gibt, ob die Lage-Lesart unabhängig von der
Wandform ist (φ⁴ gegen Sinus-Gordon, H275 C7), und ob die drei Lesarten (Profil, Nullmode, Formmode) exakt die Dreiteilung aus H276/H371 sind.

## Vorwissen geprüft

k449 (`innen_aussen_k449`), H275 (`rapiditaet_wand_h275`: Boost-Gleichung, Kandidaten C1–C9, Setzung K2 „Lagefeld“), H276 (Korridor,
Familie), H277 (`einbahn_h277`), H283 (Ganghöhe ohne Skala), H318, H371–H373. Nullmode und Formmode stehen im Bestand nicht (Suche nach
„Nullmode“, „Pöschl“, „Formmode“: nur der Hinweis in H275). Zurückgestellte Ideen I1–I8 gesichtet, keine greift direkt.

## Rechnung

A. Schwankungsoperator der φ⁴-Wand symbolisch: Nullmode ∝ sech²(x/w), Formmode ∝ sech·tanh mit ω² = ¾ m², Kontinuumsgrenze m² (m² = V″(±1)).
   Kontrolle: Nullmode = φ_K′.
B. Lagekoordinate: Wirkung der Wand in X(t) ohne Potential (Verschiebung), Erzeuger in (X, Ẋ) nilpotent (u² = 0); Formmode u² = −ω² < 0;
   Profil: φ′ = (1 − φ²)/w ist ein Spiegel-Fluss (tanh). Dreiteilung exakt?
C. Werte an der Wand: φ* = 1/γ aus der Zählregel für c = 1 (glatt) und c = 0 (Casimir); Lage X*/w = artanh(φ*); gegen den Korridor
   [0,549074; 0,549784].
D. Andere Wandform (Sinus-Gordon, V = 1 − cos φ): Profil, Nullmode (existiert immer), Lage zu demselben φ* in eigener Normierung (Anschluss
   Steigung 1 in der Mitte wie H275 C7); im Korridor?

## Kriterien

- **Trägt:** Die Nullmode gibt u² = 0 für die Lage ohne Wahl, die glatte Zählung gibt φ* = ½ und damit X*/w = ½ ln 3 im Korridor, die Lesart
  hängt nicht von der Wandform ab, und „M liest die Lage“ folgt aus dem Bestand (nicht neu gesetzt). Dann ist u² = 0 hergeleitet und der
  Widerspruch aus H372/H373 aufgelöst.
- **Trägt teilweise:** Nullmode und Dreiteilung exakt, die glatte Zählung gibt ½ ln 3 im Korridor (die Casimir-Zählung nicht), aber „M liest die
  Lage“ bleibt eine Setzung (H275 K2) oder die Zahl hängt an der Wandform. Dann ist der Widerspruch aus H373 an einer anderen Wand auflösbar,
  aber nur mit dieser Setzung und mit der glatten statt der Casimir-Zählung.
- **Widerlegt:** Die Nullmode gibt keinen linearen Fluss der abgelesenen Größe, oder keine Zählung gibt an dieser Wand eine Lage im Korridor.

**Seed-Liste:** Bei „trägt“ fiele u² = 0 als Setzung weg (sie hat keinen eigenen Eintrag; S2 würde von „Casimir“ auf „glatt“ wechseln, das
Register bliebe bis zu einer Entscheidung des Autors beim Zählpostulat). Bei „trägt teilweise“ Zahl gleich oder +1 (Lage-Lesart neu). Kein
Parameter wird an β angepasst.
