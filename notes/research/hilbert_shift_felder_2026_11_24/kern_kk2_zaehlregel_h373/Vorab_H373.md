# H373 · Kern mit k(k+2) gegen die Zählregel S2

02.12.2026, vor der Rechnung. Anlass: Weggabel aus H372, Option (c), vom Autor auf der Karte gewählt (2.12.2026, 23:00). Nummern H373,
k601 (Wolfram, Hauptrechnung), k601b (Python, Gegenprobe), gegen main und die offenen Zweige geprüft. Arbeitsteilung nach der Regel des
Autors vom 2.12.2026.

## Ausgangslage

H372: Der Kern als Feld zweiter Ordnung auf ℝ × S³ hat die Rate² k(k+2) + c. c = 0 (Hardy-Grenzfall, native Kompression H367) macht die
Grundmode null, also die Wand zu M linear (Verhältnis = Tiefe); c = 1 gibt (k+1)², die Grundmode ist dann ein Spiegel.

Die Zählregel S2 (H316, k540): Σ_{k≥1} 2^{1 − γ a_k} = 1 mit der Fläche a_k je Spin k/2, normiert auf a₁ = 1. Mit der Casimir-Fläche
a_k = √(k(k+2)/3) folgt γ_C = 1,864700 und β_B = √((γ_C − 1)/(γ_C + 1)) = 0,549406 (Zählpostulat, Register). Mit der glatten Fläche
a_k = (k+1)/2 folgt γ_s = 2 exakt und die Tiefe artanh(1/γ_s) = ½ ln 3 = 0,549306. Die Nähe beider Zahlen (D ≈ 10⁻⁴) folgt nicht aus
der Form der Regel (H316).

Beobachtung vor der Rechnung: Casimir ∝ √(k(k+2)) ist genau c = 0, glatt ∝ (k+1) genau c = 1. Die Zählregel zählt den Kern also schon mit
k(k+2). Die bisherige Nähe mischt aber beide Werte: β aus c = 0, die Tiefe ½ ln 3 aus c = 1, gelesen mit der Null-Wand (c = 0).

## Frage

Gibt ein einziger Wert von c für Zählung und Wand zugleich β_sym? Familie: a_k(c) = √((k(k+2) + c)/(3 + c)), normiert auf a₁ = 1
(c = 0 Casimir, c = 1 glatt). Daraus γ(c) aus der Zählregel, β_B(c) = √((γ − 1)/(γ + 1)) (Regel des Bestands), Tiefe der Wand zu M
η(c) = artanh(1/γ(c)) (Frame-Leiter H276: b = tanh η_b = 1/γ_L), und das Verhältnis an der Wand mit derselben Konstanten
ρ(c) = tanh(√c·η)/√c (H276-Familie mit q² = c, Grundmode k = 0 aus H372). Selbstkonsistent heißt ρ(c) = β_B(c).

## Teilweise nicht blind

Bekannt: γ_C, γ_s = 2, β_B(0), ½ ln 3, η(0) = −ln β_sym = 0,598918 (H276). Blind: der Verlauf von β_B(c), ρ(c) und der Differenz über
c ∈ [−1, 2], ob es eine Lösung c* gibt, wo sie liegt und ob sie im Korridor des m_W-Fensters [0,549074; 0,549784] (H276) liegt.

## Vorwissen geprüft

H276 (`null_fluss_h276`, Korridor, Frame-Leiter), H316 (`naehe_casimir_h316`, Zählregel und Nähe), H360 (`casimir_betrag_h360`, Casimir =
Betrag von ½ + (j+½)J), H362, H365 (`dirac_laplace_frames_h365`: Laplace k(k+2) gegen glatt (k+1)²), H367, H372 (`wand_kerntiefe_h372`).
Zurückgestellte Ideen I1–I8 gesichtet; keine greift direkt.

## Rechnung

A. γ(c), β_B(c) für c = 0 und c = 1 (Kontrolle gegen k540) und auf einem Gitter c ∈ [−1, 2]; Summen bis k = 400 wie k540.
B. η(c), ρ(c) auf demselben Gitter; Differenz Δ(c) = ρ(c) − β_B(c); Nullstellen c*.
C. Die gemischte Lesart des Bestands zum Vergleich: β_B(0) gegen ρ bei q² = 0 und Tiefe η(1) = ½ ln 3.
D. Für jedes c* β_B(c*) gegen den Korridor; Abstand von c* zu 0, ¼, 1 und anderen einfachen Zahlen (nur berichten, keine Anpassung).

## Kriterien

- **Trägt:** c = 0 (Kern k(k+2), Zählregel des Bestands) ist selbstkonsistent: ρ(0) = β_B(0) im Korridor. Dann braucht OP1 die glatte
  Zählung (c = 1) nicht, und die Nähe von β_sym und ½ ln 3 wäre mit einer Konstanten erklärt.
- **Trägt teilweise:** Es gibt ein selbstkonsistentes c* mit β_B(c*) im Korridor, aber c* ist nicht 0 (eine neue Setzung), oder c = 0 trägt
  nur mit der Tiefe aus c = 1.
- **Widerlegt:** Kein einzelnes c gibt ρ(c) = β_B(c) mit β im Korridor. Dann braucht die bisherige Nähe zwei verschiedene Zählungen des
  Kerns (c = 0 für β, c = 1 für die Tiefe), was mit einer einzigen Wand zu M (H372) nicht geht.

**Seed-Liste:** Bei „trägt“ fiele die Wahl „Casimir statt glatt“ (C2 in S2) als Setzung weg, weil c = 0 aus der Selbstkonsistenz folgte
(Zahl gleich, S2 enger). Sonst Zahl gleich. Kein Parameter wird an β angepasst; das Gitter in c ist fest.
