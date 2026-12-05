# Ergebnis H471 · Casimir und glatte Fläche als ko-/kontravarianter Teil; Zählregeln in Koide

Datum 05.12.2026. Vorab: `Vorab_H471.md` (Commit 44b60a5, Nachtrag K4 in 2d6c7a7, beide vor der Rechnung, Kriterien nicht geändert).
Rechnung `k701_ko_kontra_h471.py` → `k701_out.txt` (Python/sympy exakt, Sedenionen wie k505; 5 s). Gegenprobe `k701b_gegenprobe.wl` →
`k701b_out.txt` (Wolfram, exakt; alle Zahlen gleich). Modell: Opus. Teil C (Koide) ist Erkundung und geht nicht ins Urteil ein.

Auf Wunsch des Autors (05.12.2026, 15:39 MEZ) getrennt: **(a) Darstellung** und **(b) Herleitung**.

## (b) Herleitung: widerlegt
Der Bestand erzwingt den Versatz ½ zwischen oberem und unterem Teil nicht, und der Versatz ½ erzwingt Koide nicht.
- **K1 nicht erfüllt.** Die zwei Teile sind die zwei Exponenten einer Kern-Mode: innen r^k (w₀^k harmonisch) und außen der
  Kelvin-Partner r^(−k−2) (exakt, k = 1…5). Mit einem Gewicht w lauten sie k + w und −(k + 2 − w). Dann gilt exakt
  Kontraktion = (k+1)² − (1−w)², in Spin-Einheiten (j+½)² − ((1−w)/2)², und der halbe Abstand ist k + 1 für jedes w.
  Casimir gilt genau bei w = 0 oder 2, glatt bei w = 1. Der Bestand hat drei Gewichte: roh w = 0 (Euler-Grad, flacher Rahmen H365), Kern
  als Skalar w = 1 (H370), das Feld selbst w = 3/2 (Tiefen-sl(2), H371). Das Gewicht, das die Feldgleichung selbst vorgibt (3/2), ergibt
  den Versatz ¼ und β = 0,571272 (blind gerechnet, außerhalb des m_W-Fensters). Damit sind es drei verschiedene Werte, und keine Regel
  wählt w = 0 für die Zählung von M.
- **K3 verletzt.** Der Handtausch des Bestands vertauscht L(e₈) und R(e₈), das Ebenenelement g = ½ + J bleibt dabei gleich
  (G′ = −R(e₈)·g, Rest 0). Die Form „g ↦ J·g“ entsteht nur, wenn man in beiden Händen L(e₈) ausklammert. Das ist eine Wahl der Schreibweise
  und keine Aussage des Bestands.
- **B (Eindeutigkeit, nicht blind):** Unter Schub exp(pJ) und Komponententausch ist √|a² − b²| (Casimir) die einzige Fläche vom Grad 1.
  Der Tausch allein lässt auch a + b (= j + 1), √(a² + b²) und √|ab| zu. Die Gewichtsverschiebung lässt nur |b| (glatt) zu. Dass die
  Zählung von M schubinvariant sein muss, bleibt eine Lesart.
- **K4 nicht erfüllt.** In der vorab festgelegten Frame-Zuordnung zählt der Nenner nur die Spur (den Spin-½-Term, T-Seite) und der Zähler
  alles (M-Seite). Mit dem Versatz ½ (Casimir) ist der Spin-½-Anteil p = 2^(1−γ_L) = 0,549161, also R = 0,821 und K = 0,6070 statt ⅔.
  Spur = Rest gilt nur ohne Versatz (glatt, p = ½). Im Paar (j, j+1) gilt Spur² = Rest² nur bei j = 0.

## (a) Darstellung: trägt (als Vereinfachung, keine Herleitung)
1. **Der Shift ist ein Gewicht.** Casimir- und glatte Fläche sind die Kontraktion und der halbe Abstand desselben Exponentenpaars, und ein
   einziger Parameter w (das konforme Gewicht der Kern-Mode) verbindet sie: Fläche² = (j+½)² − ((1−w)/2)². Das fasst H360 (Minkowski-Betrag),
   H365 (Zusammenhang a = w), H370/H371 (Gewichte 1 und 3/2) und H372/H373 (c = 1 − (1−w)²) zu einer Aussage zusammen. Ko- und
   kontravarianter Teil sind r^k und sein Kelvin-Partner. Der Versatz ½ heißt also: M zählt die Moden ohne Gewicht (w = 0).
2. **Koide als gemischter Tensor in derselben Ebene.** Mit Spur a und spurfreiem Teil b der √m-Vektoren gilt exakt
   K = ⅔ − N/(3a²) mit N = a² − b², also der Minkowski-Norm aus H360. K = ⅔ heißt, dass der √m-Vektor lichtartig ist (N = 0).
   Lichtartig heißt Casimir 0, also j = 0, und das Ebenenelement ist dann g₀ = ½ + ½J = C = (1+J)/2, der Kernprojektor (Probe: Rest 0).
   S2 (Fläche = Norm) und Z2 (√m-Vektor lichtartig) stehen damit in derselben Minkowski-Ebene (1, J). Die zwei Frames im Bruch sind
   Spur und spurfreier Teil. Das ist eine Umschreibung von Z2 (H379/H380, vgl. H294) und keine Herleitung.
3. **Spannung (neu benannt).** m_W verlangt für die Spins ≥ ½ in M den Versatz ½ (w = 0). Koide verlangt in der Zuordnung aus C für den
   Spin-½-Term den Versatz 0 (glatt, fairer HC, H356). Beide zugleich gehen nur, wenn M und der Kernanteil verschiedene Gewichte lesen.

## Teil C, Koide (Erkundung)
| Variante | K | Abstand zu K_e | Status |
|---|---|---|---|
| C1 glatt/glatt | 0,666667 | +0,8σ | nicht blind (beim Entwurf gesehen); = H356 + H380 |
| C2 Casimir/Casimir | 0,606987 | weit daneben | blind |
| C3 M Casimir, T glatt | 0,633893 | weit daneben | blind |
| C4 T glatt, M Casimir (umgekehrt) | 0,636827 | weit daneben | blind |
| C6 A² = Casimir(j=1) = 2 | 0,666667 | +0,8σ | nicht blind (Generation ↔ Spin 1 gesetzt) |
| C6′ A² = glatt(j=1)² | 0,708333 | weit daneben | blind |
- C5: Gewicht 2 legt nur fest, dass der Rest aus einem konjugierten Paar (ω, ω̄) besteht (R = A²/2). Dass R = 1 ist, braucht zusätzlich
  A² = 2. Die vom Koordinator vermutete Verbindung „Gewicht 2 = √2“ ist damit nur eine Schreibweise.
- Neutrinos: K_ν = 0,521577 (Register H227) trifft keine Variante.
- Look-elsewhere: 12 Vergleiche, die beiden Treffer sind nicht blind. σ(K_e) ≈ 7·10⁻⁶ ist eine grobe Schätzung aus m_τ.

## Hergeleitet, gesetzt, nachträglich
| Aussage | Status |
|---|---|
| Exponentenpaar (k+w, −(k+2−w)); Kontraktion (k+1)² − (1−w)²; halber Abstand k + 1 | hergeleitet (exakt) |
| Howe-sl(2) {Δ, r², E + d/2}: Casimir = j(j+1) nur in d = 4 (d = 8: (k+2)(k+4)/4) | hergeleitet (exakt) |
| Handtausch = L(e₈) ↔ R(e₈) bei festem g | hergeleitet (Rest 0) |
| Gewicht 3/2 ergibt β = 0,571272 | blind, außerhalb |
| M zählt mit w = 0 (Casimir) | gesetzt (unverändert C2 in S2) |
| K = ⅔ − N/(3a²); ⅔ ⇔ lichtartig ⇔ Kernprojektor | hergeleitet (Identität), Darstellung von Z2 |
| C1/C6 treffen ⅔ | nicht blind |

## Seed-Liste
Die Zahl bleibt gleich (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag fällt weg. S2 bekommt einen Vermerk (C2 = „Gewicht w = 0 der Kern-Moden“),
Z2 ebenfalls (K = ⅔ ⇔ √m-Vektor lichtartig in der Ebene von S2).

## Grenzen
Kern-Moden nur w₀^k (k ≤ 5 symbolisch, allgemein algebraisch); Sedenionen nur mit allen Wänden −1 (die anderen Muster stehen in k505c).
Die Frame-Zuordnung in C ist die eine vorab festgelegte. Andere Zuordnungen sind nicht gerechnet und wären nicht blind.
