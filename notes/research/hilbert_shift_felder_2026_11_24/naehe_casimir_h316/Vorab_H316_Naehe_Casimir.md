# Vorab-Notiz H316 (k540): Hat die Nähe von Zählpostulat und ½ ln 3 einen Grund (λ₀ ≈ 1)?

Stand 30.11.2026, vor der Rechnung. Anlass: Auftrag des Autors nach H314 („dann verfolge den erst weiter“: erst der Treffer, das war
H315, dann die Nähe). Bezug: OP1; r67 (Zählpostulat), k396, H271, H288, H314, H315. Nummern H316, k540 gegen `main`, offene PRs und die
offenen Thread-Zweige geprüft (frei).

## Frage
Die Regel des Bestands mit Casimir-Fläche gibt β_sym = 0,5494056; die Wand-Lesart mit glatter Fläche gibt artanh ½ = ½ ln 3 = 0,5493061.
Der Abstand ist D = 1,0·10⁻⁴ (H271, nachträglich gefunden). In der Sprache von H314: Der Abzug, bei dem die Regel des Bestands exakt
½ ln 3 gäbe, ist λ₀ = 1,002954 statt 1. Ist diese Nähe eine Beziehung der Zählregel oder ein Zufall bei den gesetzten Eingaben?

## Vorwissen geprüft
- **H271:** Nähe nachträglich gefunden, −0,68σ in m_W; nicht blind. **H308:** Das Register trennt beide Zahlen nicht (Δχ² = +0,43).
- **H288:** Die beiden Zahlen gehören zu zwei Paketen mit verschiedenen Abbildungen (Casimir + Regel des Bestands; glatt + Null-Fluss).
  −G² = 2C + ¼. Kein stetiger Weg zwischen den Paketen (H314 Teil A: r(0) = 0,478).
- **H314/H315:** λ₀ = 1,002954 (Weg „Abzug“), ν₀ = 1,003737 (gerade Verbindung); die Gegenwelle ist ein empfindlicher Rest vieler Spins.
- **k396:** Die Abweichung der Casimir-Regel von ½ stammt aus dem mittleren Flächenüberschuss der höheren Spins.
- Suche unter `notes/research/` nach einer Variation von „Gewicht 2 je Spin“ oder des Spin-Inhalts zusammen mit ½ ln 3: kein Vorbefund.

## Suchrichtung (rückwärts)
Wäre die Nähe eine Beziehung, dann müsste sie bestehen bleiben, wenn man die gesetzten Eingaben der Zählregel verändert und **beide**
Seiten mit derselben veränderten Regel neu rechnet. Ist sie ein Zufall, dann geht der Abstand D bei jeder Veränderung quer durch null
und ist bei g = 2 und dem vollen Spin-Inhalt nur zufällig klein. Geprüft wird genau das. Zusätzlich wird abgeschätzt, wie oft eine
einfache geschlossene Zahl so nah an einem beliebigen Ziel liegt.

## Rechnung (k540 Python mit hoher Genauigkeit, k540b Wolfram)
Verallgemeinerte Zählregel: Σ_{k ∈ S} g^(1 − γ a_k) = 1 (Bestand: g = 2, S = alle k ≥ 1).
- Seite 1 (Regel des Bestands): Casimir-Fläche a_k = √(k(k+2)/3), daraus γ_C und β_B = √((γ_C − 1)/(γ_C + 1)).
- Seite 2 (Wand-Lesart): glatte Fläche a_k = (k+1)/2, daraus γ_s, b_s = 1/γ_s und die Tiefe artanh(b_s) (bei g = 2 und allen Spins: ½ ln 3).
- Abstand D = β_B − artanh(b_s).
- **Teil A: Gewicht je Spin.** g = 3/2, 3 und 4 (alle Spins). Dazu D(g) auf einem Gitter von 1,2 bis 6 und die Nullstelle g₀ nahe 2
  mit Steigung.
- **Teil B: Spin-Inhalt.** g = 2 mit S = nur ungerade k (halbzahlige Spins), nur gerade k (ganzzahlige Spins), k ≥ 2.
- **Teil C: Zufallsquote für geschlossene Zahlen.** Katalog: f(x) mit f ∈ {x, √x, tanh x, artanh x, tan x, arctan x, ln(1 + x), −½ ln x}
  und x = p/q gekürzt, 1 ≤ p < q ≤ 12. Gezählt werden die verschiedenen Werte in [0,5; 0,6]. Quote p = Anteil von 2000 gleichmäßig
  verteilten Zielen in [0,5; 0,6], die einen Katalogwert im Abstand ≤ 1,0·10⁻⁴ haben.
- **Teil D (nur Bericht):** D bei g = 2 auf 30 Stellen; γ*, das exakt ½ ln 3 gäbe, gegen γ_L.

## Entscheidungskriterien (fest)
- **K1 (bleibt die Nähe bestehen?):** erfüllt, wenn |D| ≤ 3,5·10⁻⁴ (halbe Breite des Fensters der W-Masse) an **allen sechs** Punkten
  aus Teil A und B gilt.
- **K2 (Zufall):** erfüllt, wenn p ≤ 0,01 ist.
- **Urteil:** *trägt*, wenn K1 und K2 erfüllt sind (dann wäre die Nähe ein Kandidat für eine Beziehung und ein Folgetest lohnte).
  *Trägt teilweise*, wenn genau eines erfüllt ist. *Widerlegt*, wenn keines erfüllt ist: Dann ist die Nähe ein Zufall bei den gesetzten
  Eingaben g = 2 und „alle Spins“.
- **Was nicht zählt:** andere Verallgemeinerungen oder Kataloge als die genannten; Zusatzterme, die D schließen sollen; Abgleich mit φ
  oder mit Messwerten.

## Was vorab feststeht (nicht blind) und Erwartung
- Nicht blind: D bei g = 2 (1,0·10⁻⁴) und dass die beiden Seiten verschiedene Abbildungen benutzen. Von Hand überschlagen sind nur die
  glatten Werte (g = 4: γ_s ≈ 1,36; nur ungerade k: γ_s = log₂ 3). Die Casimir-Seite und damit D an den sechs Punkten ist **blind**,
  ebenso g₀ und p.
- Erwartung: widerlegt. D an den sechs Punkten von der Größe 10⁻² bis 10⁻¹; p zwischen 0,02 und 0,10.

## Grenzen
Die Verallgemeinerung auf g ≠ 2 und auf andere Spin-Mengen ist eine Wahl; der Bestand kennt nur g = 2 und alle Spins. Ein Ausgang
„widerlegt“ sagt deshalb: Die Nähe folgt nicht aus der Form der Zählregel. Er schließt nicht aus, dass ein Grund existiert, der gerade
g = 2 und alle Spins auszeichnet.

## Folge
Unabhängig vom Ausgang: Register bleibt beim Zählpostulat, OP1 bleibt offen, keine Companion-Runde aus diesem Thread. Kurzfassung und Wiki
bekommen einen Absatz.
