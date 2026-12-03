# H397 · Sind die vier Kopien (H142/H146/H147) dieselbe Vierheit wie „zwei Sonden + Kerndublett“ am W-Punkt? Ergebnis

03.12.2026. Die Vorab-Notiz `Vorab_H397.md` (139477a) wurde vor der Rechnung committet.

Rechnung und Gegenprobe:
- Python: `k625_test_h397.py` → `k625_out.txt`, numerisch mit Toleranz 1e-9. Die Kopien sind aus k325/k326 nachgebaut wie in k329. Tabelle C steht am Ende der Ausgabe.
- Wolfram (exakt, über den MCP-Evaluator): `k625b_gegenprobe.wl` → `k625b_out.txt`, für die Auswahl (0, 1, 5, 8).
  - Rückgabewert Null.
  - Warnungen: Hinweise zu globalen Symbolen und `General::messages`.
  - Die Matrixausgaben sind in der Datei als lineare Zusammenfassung abgeschrieben.
- Python und Wolfram stimmen in allen verglichenen Zahlen überein. Qiskit wurde nicht eingesetzt.

## Urteil: trägt teilweise

**Was passt:**
- N = 4 und die 2 + 2-Teilung stammen aus dem Bestand. Die Restlinie c = (−1, −1, 1, 1) gibt es genau in den 9 H142-Auswahlen, deren Kern 0 und 1 enthält. In allen 9 teilt sie die Kopien gleich in zwei Paare.
- Die Symmetrie der Kopien-Gram ist D4 = (S₂ × S₂) ⋊ ℤ₂, also genau der Stabilisator dieser Teilung. Sie enthält den Tausch innerhalb jedes Paares und den Tausch der Paare.
- Der führende Lepton-Eigenvektor ist der Gleichvektor (1, 1, 1, 1)/2. Legt man ein Paar zusammen, ergibt er exakt die W-Gewichte ¼, ¼, ½.
- Das Skalardublett (c ⊗ e₀, c ⊗ e₇) aus H147 trägt exakt die Kernstruktur (B2).

**Was nicht passt:**
- Die Kopplung der Kopien ist **nicht** S₄-gleich. Der Bestand gibt D4 (Ordnung 8), nicht S₄ (Ordnung 24).
- Der Rest ist ungleich null. Das Spektrum ist {5/2, ¾, ¾, 0} statt {3, −1, −1, −1}.
- Die Diagonale hat das falsche Vorzeichen: b = +½ statt −a.
- Welches Paar die Sonden sind und welches der Kern, bleibt frei, denn beide Zusammenlegungen geben dasselbe.

## A · Die vier Kopien (9 Auswahlen mit Kern ∋ 0, 1)
| Größe | Wert |
|---|---|
| Linie c | in allen 9, Nulldimension 1; nur ±c (Muster (+, +, −, −) in 6 Auswahlen bzw. (+, −, −, +) in 3, nur andere Positionen) |
| Gram der v | Diagonale 1, innerhalb eines c-Paares −½, zwischen den Paaren ¼ |
| Lepton-Gram (q = 0, 1) | Diagonale 1, innerhalb ¼, zwischen ⅝; Spektrum {5/2, ¾, ¾, 0}; G c = 0 |
| Lepton-Zerlegung | G = ½ J₄ + ½ · 1 + Rest, ‖Rest‖ = √(3/8) |
| Farb-Gram (q = ⅓, ⅔) | Spektrum {3/2, 3/2, 1, 0}; G = 1 + Rest, ‖Rest‖ = √(3/2) |
| Symmetrie | D4, Ordnung 8 (mit Vorzeichen 16), in allen 9 Auswahlen und Sektoren |
| übrige 117 Auswahlen | keine Linie c |

## B · Vergleich mit der W-Vierheit g(J₄ − 1)
- **(i)** In jeder Auswahl gibt es Gram-erhaltende Tausche: innerhalb des c = −1-Paares, innerhalb des c = +1-Paares und der Paare untereinander (c ↦ −c). Alle liegen in D4. Die Vertauschung über die Paare hinweg (S₄ ohne D4) fehlt.
- **(ii)** Abstand zu a(J₄ − 1) beim besten a:

  | Sektor | bestes a | Abstand | Abstand ⊥ c |
  |---|---|---|---|
  | Lepton | ½ | 0,612 | 0,320 |
  | Farbe | 0 | 1,225 | 0,640 |

  Mit einem zusätzlichen c-Anteil wird der Abstand null. Das ist trivial, weil der Austauschteil nur zwei Werte hat.
- **(iii)** Der Lepton-Führungsvektor ist (1, 1, 1, 1)/2. Nach dem Zusammenlegen eines Paares ergibt er exakt (¼, ¼, ½), für beide Zusammenlegungen. Das folgt aus der trivialen Darstellung von D4. Im Farbsektor ist der Führungseigenwert entartet, der Vektor hängt von der Basis ab.

## B2 · Skalardublett (c ⊗ e₀, c ⊗ e₇) gegen den Kern span{e₀, e₈}
| Bestand (H147-Dublett) | Kern | gleich? |
|---|---|---|
| Zeitumkehr T1 (Oktonion-Konjugation) = diag(1, −1) | C\|Kern = diag(1, −1) | ja, exakt |
| L_{e₇}\|Dublett = 90°-Drehung | L8\|Kern = 90°-Drehung | ja (e₇ ↔ e₈) |
| L_{e₇} · T1 = σ_x | J_B\|Kern = L8 · C = σ_x | ja, exakt |
| ⟨T1, L_{e₇}⟩ = D4, Ordnung 8 | Kern-D4 (H392) | ja |
| Ladung Q = ½(1 + σ_y); exp(iφQ) = Drehung um φ/2 (bis auf Phase); φ = π/2 auf e₀ gibt (e₀ + e₇)/√2 | Kern-45° | θ = π/4 ist der Fixpunkt von σ_x und Koide K = ⅔ (H148) |

Das Dublett ist also strukturell identisch mit dem Kern: gleiche Gruppe, gleiche Matrizen, gleicher ausgezeichneter Winkel. Der Koide-Winkel θ = π/4 aus H148 ist dort derselbe Zustand wie der Kern-45° von Z2. Er ist zugleich die Drehung durch die Viertelladung.

Geprüft ist nur die Struktur. Eine Einbettung HS(5) ↔ 𝕊, die das Dublett mit dem Kern gleichsetzt, ist nicht geprüft. Die Spiegelung σ_x ist im Bestand ein Produkt zweier Operationen. Sie ist aber keine Symmetrie der Kopien-Gram, denn die Gram-D4 wirkt auf die Kopienindizes, nicht auf das Dublett.

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet:**
  - N = 4 mit 2 + 2-Teilung und D4-Symmetrie folgen aus der H142-Struktur.
  - Der Lepton-Führungsvektor gibt die W-Gewichte.
  - Das H147-Dublett trägt C, L8 und J_B wie der Kern, und θ = π/4 ist sein σ_x-Fixpunkt.
- **Gesetzt:**
  - S₄ statt D4, also gleiche Kopplung auch über die Paare hinweg.
  - Der Abzug des Eigenanteils (b = −a statt +½).
  - Die Zuordnung Paar ↔ Rolle.
  - Die Einbettung HS(5) ↔ 𝕊.
- **Nachträglich:** Die Symmetrie, die bei W fehlt, ist genau S₄ ohne D4. Die Kopien sehen nur die c-Teilung, W verlangt dagegen volle Gleichheit. Z2 und die Koide-45° (H148) sind derselbe Zustand. Das stand schon in H379/H386 und wird hier auf dem H147-Dublett bestätigt.

## Seed-Liste
Die Zahl bleibt gleich. Kein Eintrag fällt weg. Z2 (K = ⅔) war schon mit dem Kern-45° gleichgesetzt. B2 bestätigt das auf einem zweiten Bestandsobjekt (H147-Dublett), leitet es aber nicht her.

## Bilanz (vierte Runde in Folge mit „trägt teilweise“ zum Strang W: H394–H397)
Der Endstand aus H396 wird enger: W ist der Austauschteil des Summenfelds von vier gleich gekoppelten Moden. Davon ist jetzt mehr aus dem Bestand belegt:
- N = 4 mit 2 + 2-Teilung (H142),
- die Gewichte des Gleichvektors,
- die Kernstruktur des Dubletts.

Gesetzt bleiben:
- die Erweiterung D4 → S₄ (gleiche Kopplung über die Paare hinweg),
- der Abzug des Eigenanteils,
- Z2.

Die offene Wahl ist von „N = 4 mit Zuordnung“ zu „D4 → S₄“ gewandert. Das ist eine Umbenennung mit Teilherleitung.

## Grenzen
- Python rechnet numerisch (Toleranz 1e-9), Wolfram exakt nur für die eine Auswahl (0, 1, 5, 8).
- Die Einbettung HS(5) ↔ 𝕊 ist nicht geprüft.
- Der entartete Farbsektor ist nur stichprobenhaft untersucht.

## Weggabel (für den Autor)
(a) **Strang W anhalten** und H393–H397 mit Bilanz und Endstand als Runde v5-r11 einbauen (Empfehlung; vier Runden in Folge „trägt teilweise“).
(b) Die Einbettung prüfen: Ist das H147-Dublett (c ⊗ e₀, c ⊗ e₇) in HS(5) über den Turm dasselbe Objekt wie der Kern span{e₀, e₈} in 𝕊?
(c) D4 → S₄: Gibt es im Bestand eine Operation, die ein Kopienpaar mit dem anderen über Kreuz mischt (etwa aus den 9 HS(5)-Kopien v = a ⊗ b)?
