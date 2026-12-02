# H372 · Sind die Wand zu M und die Tiefe des Kerns dieselbe Wand?

02.12.2026, vor der Rechnung. Anlass: Weggabel aus H371, Option (b), vom Autor auf der Karte gewählt (2.12.2026, 22:50). Nummern H372,
k600 (Wolfram, Hauptrechnung), k600b (Python, Gegenprobe), gegen main und die offenen Zweige geprüft. Arbeitsteilung nach der Regel des
Autors vom 2.12.2026 (Hypothese, Kriterium und Urteil vom starken Modell; Gegenprobe von einem kleineren Modell).

## Ausgangslage

H371: Die Tiefen-sl(2) des Spinorfelds ist die Zwei-Wand-Algebra aus H276. „Tiefe = ln r“ ist die Spiegel-Lesart (Streckung D), die
Null-Lesart u² = 0 die Verschiebung. Für (k+1)² braucht man die Tiefe ln r mit Gewicht 1 am Kern (H370), für ½ ln 3 die Null-Lesart an der
Wand zu M (H276: Verhältnis = Tiefe, im 2σ-Korridor nur für q² ∈ [−0,00864; +0,00420]). Offen: Kann die Wand zu M die Kerntiefe sein?

## Idee

Der Kern als Feld zweiter Ordnung auf dem Zylinder ℝ × S³ (τ = ln r) erfüllt (∂_τ² − Δ_{S³} − c)φ = 0 mit einer Konstanten c. Auf dem
Kugelgrad k (Laplace-Wert k(k+2)) hat die Mode die Rate λ² = k(k+2) + c. Das ist genau die Familie aus H276 mit q² = λ²: λ² > 0 Spiegel
(tanh), λ² = 0 Null (linear, Jordan-Lösung a + bτ), λ² < 0 Verdrehung. Der Bestand kennt mehrere Werte von c:

- c = 1: flacher Raum ℝ⁴, Gewicht 1 (H370), gibt (k+1)².
- c = 0: native Kompression aus H367 (C H² C = k(k+2) + p₈², p₈ der Tiefenimpuls), gibt k(k+2).
- c = 1 + 5/4: Spinor-Gewicht 3/2 (H368), gibt (k+1)² + 5/4.

Vermutung: Die Wand zu M kann nur dann die Kerntiefe sein, wenn die Grundmode k = 0 null ist (c = 0). Dann zählt der Kern aber k(k+2) statt
(k+1)². Die beiden Setzungen „(k+1)²“ und „u² = 0 an der Wand zu M“ wären dann zwei Werte derselben Konstanten c.

## Teilweise nicht blind

Die Ratenformel λ² = k(k+2) + c und tanh(½ ln 3) = ½ sind bekannt (H276, H367). Blind sind: die Zuordnung von c = 0 zu einem flachen
Operator (erwartet: inverses Quadratpotential (Δ₄ + 1/r²), Hardy-Grenzwert (d−2)²/4 = 1 in d = 4), die Lage aller Bestandswerte von c gegen
den Korridor, und ob die Spinorgleichung erster Ordnung bei k = 0 einen echten Null-Fluss (nilpotentes M ≠ 0) oder nur M = 0 hat.

## Vorwissen geprüft

H276 (`null_fluss_h276`, Korridor k493_out.txt Zeile 37), H318 (`tiefen_erzeuger_h318`: Null-Lesart = Lichtkegel, Spiegel-Lesart = Minkowski-
Zeit), H367 (`querimpuls_kugelgrad_h367`: C H² C = k(k+2) + p₈²), H368 (`tiefe_radius_h368`), H370 (`kern_zweite_ordnung_h370`), H371
(`tiefe_logarithmus_h371`). Zurückgestellte Ideen I1–I8 gesichtet, keine greift direkt.

## Rechnung

A. Symbolisch: r³ Δ₄(r⁻¹ g(τ, Ω)) gegen (∂_τ² − 1 + Δ_{S³}) g; daraus der flache Operator zu jedem c. Exponenten für c = 0 (Doppelwurzel?).
B. Grundmode k = 0: Verhältnis ρ(τ) = tanh(λτ)/λ bei τ = ½ ln 3 für c = 0, 1, 9/4; Lage gegen den Korridor q² ∈ [−0,00864; +0,00420].
C. Welche c geben (k+1)² für alle k, welche Null bei k = 0, welche Null bei irgendeinem k ≥ 0 (c = −k(k+2))? Schnittmenge.
D. Erste Ordnung: H367-Operator H_T(k, p₈) bei k = 0; τ-Erzeuger M = (iΓ₈)⁻¹ H_⊥ (bzw. dessen Kernkompression); ist M bei k = 0 null
   (M = 0) oder nilpotent ≠ 0? Für k = 1 die Raten der ganzen Faser (k, k+2) gegen die Kernkompression √(k(k+2)).

## Kriterien

- **Trägt:** Ein vom Bestand festgelegter Wert von c (nicht gewählt) macht die Grundmode null (q² im Korridor) und gibt zugleich (k+1)²
  für die Zählung. Dann ist die Wand zu M die Kerntiefe ohne Widerspruch.
- **Trägt teilweise:** Dieselbe Wand geht nur mit c = 0 (oder einem anderen c im Korridor), das aber k(k+2) statt (k+1)² gibt; „(k+1)²“
  und „u² = 0 an der Wand zu M“ sind zwei Werte einer Konstanten c. Der Widerspruch sitzt dann an einer Stelle.
- **Widerlegt:** Kein Bestandswert von c liegt im Korridor; die Grundmode des Kerns ist nie null. Dann sind die Wand zu M und die Kerntiefe
  verschiedene Wände.

**Seed-Liste:** Bei „trägt“ fielen die Setzungen „Tiefe = ln r“ (S2) und die Null-Lesart der Wand zu M (hinter Z1/S2, OP1) in eine zusammen
(Zahl gleich, da die Null-Lesart keinen eigenen Eintrag hat; S2 enger). Sonst Zahl gleich. Kein Parameter wird an β angepasst.
