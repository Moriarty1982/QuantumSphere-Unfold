# H371 · Legt der Bestand die Tiefe als Logarithmus einer Skala fest?

02.12.2026, vor der Rechnung. Anlass: Weggabel aus H370, Option (a). Auftrag des Autors „mach das“ (2.12.2026, 22:40). Nummern H371, k599 (Wolfram, Hauptrechnung), k599b (Python, Gegenprobe), gegen main und die offenen Zweige geprüft. Arbeitsteilung nach der Regel des Autors vom 2.12.2026.

## Ausgangslage

H370: Zählt man die Lösungen der flachen Gleichung nach der Kernkomponente, liegen deren Exponenten bei r^m und r^{−m−2} (m ≥ 1), also Gewicht 1 und Zylinderfrequenz ±(m+1). Gesetzt blieb „Tiefe = ln r“. Bei der Vorbereitung dieser Notiz fiel auf: Bei m = 0 hat der Kern keinen abfallenden Partner (in H370 nachgetragen, vor dem Merge).

Im Bestand gibt es zwei Lesarten der Tiefe (H276, H318): die Spiegel-Lesart (Fluss cosh s + j sinh s = e^{s} e₊ + e^{−s} e₋, Frame-Leiter mit Portgewichten 1 : e^{−2η}, η = −ln β) und die Null-Lesart u² = 0 (linear in der Tiefe, Jordan-Lösung 1 + x₈M auf dem Lichtkegel). Dazwischen liegt die Familie u = c_m j + c_t i mit tanh, linear, tan.

## Idee

In der flachen Gleichung auf ℝ⁴ bilden die konformen Abbildungen längs der Tiefe e₈ eine sl(2,ℝ): Streckung D = E + w (E = r∂_r), Verschiebung P₈ = ∂₈ und spezielle konforme Abbildung K₈. Ihre Elemente zerfallen nach dem Vorzeichen einer quadratischen Form in hyperbolisch (konjugiert zu D: Exponentialfluss, Tiefe = ln r), parabolisch (konjugiert zu P₈: linear in x₈) und elliptisch. Vermutung: Das ist genau die Dreiteilung Spiegel / Null / Verdrehung aus H276. Dann ist „Tiefe = ln r“ die Spiegel-Lesart des Bestands und keine neue Setzung, und u² = 0 ist die Verschiebung.

Zweite Frage: Welches Gewicht trägt der Kern unter der sl(2) des Spinorfelds selbst? Das Feld transformiert als Ganzes mit einem Gewicht (aus H368: 3/2) und einem Spinterm. Die Lesart aus H370 (Gewicht 1) behandelt die Kernkomponenten wie eigene skalare Felder.

## Teilweise nicht blind

Bekannt: Für skalare harmonische Funktionen in d = 4 bildet K₈ = 2x₈(E + w) − r²∂₈ harmonische Funktionen genau für w = (d−2)/2 = 1 auf harmonische ab. Für Spinoren ist das Gewicht (d−1)/2 = 3/2 mit einem Spinterm. Die Einteilung der sl(2)-Elemente ist Standard. Blind sind: ob die Spinor-sl(2) mit den Sedenion-Γ den Kern in die Richtungen mischt (C K₈ A ≠ 0?), welches Gewicht die Kernkomponenten unter dem Feld tragen, und ob die Zuordnung zur Wandalgebra aus H276 (Signatur, Quadrate) exakt ist.

## Vorwissen geprüft

H276 (Spiegel-, Null-, Verdrehungs-Lesart, Frame-Leiter x = e^{−2η}, Familie ρ = tanh(qp)/q), H286 (Wandalgebra als Geschwindigkeitsgradienten, Killing-Form), H318 (Tiefen-Erzeuger als Produkt, Spiegel-Lesart = Minkowski-Zeit, u² = 0 = Lichtkegel), H368 (Zylinder, Gewicht 3/2), H370 (Kernkomponenten, Gewicht 1, Lücke bei m = 0). Ordner `null_fluss_h276`, `tiefen_erzeuger_h318`, `tiefe_radius_h368`, `kern_zweite_ordnung_h370`. Zurückgestellte Ideen I1–I8 gesichtet, keine greift direkt.

## Rechnung

A. Skalar: K₈^{(w)} auf harmonischen Polynomen vom Grad m ≤ 4; für welches w ist Δ K₈^{(w)} h = 0 für alle h? sl(2)-Relationen von D, P₈, K₈.
B. Spinor: K₈^{sp} = 2x₈(E + w) − r²∂₈ + c·x̸Γ₈ (bzw. Kommutator-Form); w und c so bestimmen, dass K₈^{sp} Lösungen von D auf Lösungen abbildet (alle 35 Tripel, n ≤ 3). sl(2)-Relationen.
C. Kern: C K₈^{sp} A und A K₈^{sp} C auf Lösungen (Mischung ja/nein); Streck-Eigenwerte der Kernkomponenten unter dem Feld: wachsend m + w, abfallend (aus n = m − 1) −(m − 1) − 3 + w; symmetrisch?
D. Zuordnung: quadratische Form q(aD + bP₈ + cK₈) (Killing-Form der sl(2)) gegen u² = c_m² − c_t² der Wandalgebra (H276): D ↔ Spiegel (q > 0), P₈ ↔ Null (q = 0), P₈ − K₈ bzw. P₈ + K₈ ↔ Verdrehung (q < 0), mit Normierung.

## Kriterien

- **Trägt:** Die sl(2) des Spinorfelds lässt den Kern ungemischt und gibt ihm das Gewicht 1 (dann ist die Lesart aus H370 die des Feldes selbst), und D entspricht exakt der Spiegel-Lesart des Bestands. Dann ist „Tiefe = ln r“ die vorhandene Spiegel-Lesart, die (k+1)²-Setzung in S2 fällt weg.
- **Trägt teilweise:** Die Zuordnung D ↔ Spiegel, P₈ ↔ Null, elliptisch ↔ Verdrehung ist exakt (also „Tiefe = ln r“ = Spiegel-Lesart des Bestands), aber unter dem Feld selbst trägt der Kern Gewicht 3/2 oder wird gemischt; Gewicht 1 bleibt eine Lesart der Kernkomponenten.
- **Widerlegt:** Die Zuordnung zur Wandalgebra gilt nicht (andere Signatur oder kein exakter Abgleich der Flüsse), oder das Ergebnis hängt vom Tripel ab.

**Seed-Liste:** Bei „trägt“ fällt der (k+1)²-Teil von S2/C2 weg (Zahl gleich, S2 enger). Sonst Zahl gleich. Kein Parameter wird an β angepasst. Dabei offen notieren: Die Spiegel-Lesart für die Tiefe steht im Bestand neben der Null-Lesart u² = 0, die für ½ ln 3 gebraucht wird (H276, H286). Beide zugleich für dieselbe Wand wären ein Widerspruch; das wird geprüft und benannt, nicht aufgelöst.
