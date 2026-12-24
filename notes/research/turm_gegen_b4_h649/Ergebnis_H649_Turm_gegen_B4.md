---
test: H649
blind: partial
not_blind: [Kriterium a (Wirkung von Σ₅ als S₃ × S₃ folgt aus Teil 2 des Satzes von H640), die Bahnstruktur in b als Handrechnung (die Zahlen 3, 3, 6, 18, 18, 36 waren vorab angesagt), die Erwartung zu C2, die Einsicht, dass eine eingebettete Sedenion-Kopie gleiche Komponenten hat (folgt aus der Tupel-Beschreibung, vorab nicht bedacht)]
---
# Ergebnis H649 (k924): Der Turm der Kopien gegen Bit B4

**Stand:** 24.12.2026. Vorab-Notiz `Vorab_H649_Turm_gegen_B4.md` (Commit 1b6cb8a, vor jeder Rechnung, unverändert). Rechnung
`k924_turm_gegen_b4.py` → `k924_out.txt`, `k924_daten.json` (Python, exakt in ℤ[√3] wo möglich, 3 s; nutzt k915, k325, k326).
Gegenprobe `k924b_gegenprobe.wl` → `k924b_out.txt` (Wolfram, eigene Umsetzung, Teile A, B, C3). Wahl des Autors vom
24.12.2026: „OP4: Turm gegen Bit B4“. Hypothese, Kriterien und Urteil: Claude Fable 5.2; Rechnung, Gegenprobe und
Bestandssuche: kleinere Modelle (Sonnet, Haiku). Bild: `k924_gitter.png`.

## Urteil

**Trägt teilweise nach Wortlaut der Vorab-Regel (a, b und c erfüllt, d nicht), in der Sache nur umbenannt.**
Die Erwartung der Vorab-Notiz („nur umbenannt“, c nicht erfüllt) war nach Wortlaut falsch: C1 legt in der Lesart L2 ε fest.

- **a erfüllt (nicht blind).** Die vier Erzeuger ψ₄, ε₄, ψ₅, ε₅ erhalten alle 32 × 32 Basisprodukte von A₅ (0
  Verletzungen), Ordnungen 3, 2, 3, 2, bilden die 15 Kopien auf Kopien ab, |Σ₅| = 36. Auf den 9 oktonionischen Kopien
  v = f_a ⊗ f_b wirkt Σ₅ als S₃ × S₃ getrennt: ψ₄: b ↦ b − 1, ε₄: b ↦ −b, ψ₅: a ↦ a − 1, ε₅: a ↦ −a. Die Richtungen
  stimmen mit denen aus H142 (k325) samt Vorzeichen überein (4·10⁻¹⁶). Die Handformel gilt mit p = b (Stufe 4) und
  q = a (Stufe 5): (z₊, z₋) = (ω^{b+a}, ω^{b−a}).
- **b erfüllt (Zahlen angesagt).** 84 Tripel, 6 Bahnen der Längen 3, 3, 6, 18, 18, 36 (Zeilen, Spalten, Transversalen,
  Paar in Zeile plus freier Punkt, Paar in Spalte plus freier Punkt, Ecken), Stabilisatoren 12, 12, 6, 2, 2, 1. Die sechs
  Transversalen sind eine Bahn, jeder Stabilisator ist ein diagonales S₃. Die 6 Kopien mit Träger 1 sind eine Bahn.
- **c erfüllt nach Wortlaut, nur in L2 und nur für ε.**
  - L1 (Sektoren = Tensorfaktoren): keine Zusatzstruktur wählt. Unter dem Stabilisator von A₄ (Ordnung 12) bleiben die
    sechs Transversalen eine Bahn; unter dem Stabilisator der Standard-Kopie (Ordnung 4) zwei Bahnen (2 und 4), die
    zwei Transversalen durch den Grundpunkt werden vertauscht; C3 und C4 haben auf allen sechs denselben Wert.
  - L2 (Sektoren = Komponenten): Die drei Sedenion-Kopien in A₄ ⊂ A₅ sind die Zeile a = 0, in Komponenten
    (z₊, z₋) = (ω^b, ω^b), also die Zuordnung mit ε = +1 und t = 0. Unter dem Stabilisator von A₄ ist diese Zeile die
    einzige feste der sechs Linien (Bahnen 1, 2, 3). Alle drei Bilder der Sedenion-Zeile unter Σ₅ sind Zeilen, keine
    Spalte ist konjugiert: **ε = +1 liegt fest, unabhängig davon, welche der drei konjugierten Hälften man A₄ nennt.**
    t = 0 folgt nur mit der Hälfte selbst; das ist eine Wahl aus 3, so groß wie die Wahl von t, und zählt nach der Klausel
    der Vorab-Notiz nicht. C2 (Grundpunkt, Wahl aus 9) lässt eine Zeile und eine Spalte fest und wählt nicht.
    C3 und C4 unterscheiden Zeile und Spalte nicht.
- **d nicht erfüllt.** Keine Fundstelle liest auf Stufe 5 die Tensorfaktoren oder die Komponenten als die zwei
  Lepton-Sektoren, und keine verbindet B4 mit Stufe 5, den 9 Kopien oder Browns Abbildungen (25 Fundstellen gesichtet;
  nächste Verwandte: H281 E1/E2 in der Wandalgebra, als Setzung; H637 „untere Hälfte ≙ E, obere ≙ B“, gesetzt; H640
  „Stufe 4 passt zu B4, leitet nichts her“). L1 und L2 bleiben gesetzte Lesarten.
- **e (Zusatz).** Zeilen und Spalten: Kern 9, Spektrum ⅓³, ½³, ⅔³, größter ladungsstabiler Teil 6 (⅓³, ⅔³); Kontrolle
  Sedenion-Zeile erfüllt. Transversalen, Ecken und beide Paar-Typen: Kern 2, Spektrum ½², kein stabiler Teil.

## Warum „in der Sache nur umbenannt“

In L2 ist der Befund aus C1 eine Tautologie der Lesart: Eine Sedenion-Kopie, in A₅ eingebettet, hat zwei gleiche
Komponenten. Liest man die Komponenten als Sektoren, trägt jede Generation in beiden Sektoren dieselbe Kopie, und das
relative Element ist die Eins. „Ein g für beide Sektoren“ (H461) wird damit zu „beide Sektoren sind die zwei Komponenten
derselben eingebetteten Kopie“. Das ist die Setzung aus B4 in anderer Form, verschoben in die Lesart L2, die nicht im
Bestand steht (d). Hergeleitet ist nur der algebraische Teil: Die Sedenion-Zeile und ihre Bilder sind Zeilen, nie Spalten.
In L1 gibt der Turm genau die Form von B4 wieder (sechs gleichwertige Alternativen, eine Wahl ⇔ ein diagonales S₃ in
S₃ × S₃) und wählt nichts.

## Zahlen

| Bahn der Tripel | Länge | Stabilisator | dim Summe | Rang (Relation) | erzeugte Algebra | Assoziator-Summe | Kern | Spektrum |
|---|---|---|---|---|---|---|---|---|
| Zeile | 3 | 12 | 15 | 2 (1, 1, 1) | 16 | 3276 | 9 | ⅓³, ½³, ⅔³ |
| Spalte | 3 | 12 | 15 | 2 (1, 1, 1) | 16 | 3276 | 9 | ⅓³, ½³, ⅔³ |
| Transversale | 6 | 6 | 22 | 3 | 32 | 3795,75 | 2 | ½² |
| Ecke | 36 | 1 | 22 | 3 | 32 | 3874,5 | 2 | ½² |
| Paar in Spalte + frei | 18 | 2 | 22 | 3 | 32 | 3811,5 | 2 | ½² |
| Paar in Zeile + frei | 18 | 2 | 22 | 3 | 32 | 4378,5 | 2 | ½² |

Paarweise Schnitte überall 1 1 1. Assoziator-Summe: Summe der Normquadrate über orthonormale Basen und alle sechs
Reihenfolgen der drei Kopien.

Python und Wolfram stimmen in 72 von 72 verglichenen Werten überein (61 in `vergleich.json`); C4 und e sind nur in
Python gerechnet.

## Hergeleitet, gesetzt, nachträglich

- **Hergeleitet (zwei Werkzeuge):** Σ₅ wirkt auf dem Gitter als S₃ × S₃ ohne Tausch der Faktoren; die sechs Bahnen der
  Tripel; die Sedenion-Kopien sind eine Zeile, ihre Bilder unter Σ₅ sind die drei Zeilen; eine Transversale wählen heißt
  ein diagonales S₃ wählen.
- **Gesetzt:** „Kopie = O_v“ (H138), die Lesarten L1 und L2, die Liste C1 bis C4.
- **Nur umbenannt:** B4 als „Transversale im Gitter“ (L1) bzw. „ein g“ als „zwei Komponenten einer eingebetteten Kopie“ (L2).
- **Nachträglich (kein Kriterium):** Die Assoziator-Summe trennt „Paar in Zeile plus freier Punkt“ (4378,5) von „Paar in
  Spalte plus freier Punkt“ (3811,5). Die Algebra behandelt die zwei Faktoren also verschieden, an den Linien selbst
  (Zeile gegen Spalte) sieht man es in C3 und C4 nicht. Mit einer festen Reihenfolge der drei Kopien hängt die
  Assoziator-Summe bei Ecken und beim Paar in Spalte von der Reihenfolge ab (467,25 oder 719,25); gewertet ist die Summe
  über alle sechs.
- **Nicht blind:** siehe Kopf. Blind waren C1, C3, C4 und e.

## Grenzen

- Die Liste C1 bis C4 ist endlich. Dass L1 nichts wählt, gilt aber für jede Struktur, die unter Aut(A₅) = G₂ × Σ₅
  invariant ist (eine Bahn; H642, selbst bewiesen, von keinem Menschen geprüft).
- Mangel der Vorab-Notiz: Die Klausel zu c ließ zu, dass eine Tautologie der Lesart (eingebettete Kopie hat gleiche
  Komponenten) als „ε liegt fest“ zählt. Künftig vorab prüfen, was die Einbettung der unteren Stufe in jeder Lesart
  schon ohne Rechnung festlegt.
- Nur Stufe 5. Stufe 6 (255 Kopien, 7 Sorten) ist nicht gerechnet. Keine Aussage über Massen oder Mischung.
- C4 und e ohne zweites Werkzeug. Kein Mensch hat geprüft.

## Seed-Liste

**Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).** B4 bleibt gesetzt. Vermerk-Vorschlag bei B4: „H649: Auf Stufe 5 bilden die
9 oktonionischen Kopien ein Gitter mit Aut-Wirkung S₃ × S₃; die sechs Alternativen von B4 sind die sechs Transversalen,
eine Bahn (Lesart Sektoren = Tensorfaktoren), kein Bestandsstück wählt. In der Lesart Sektoren = Komponenten ist die
Sedenion-Zeile die Eins (ε = +, t = 0); das ist die Lesart selbst, keine Herleitung.“ Register v5.16.0 unverändert,
OP1 bis OP5 offen.
