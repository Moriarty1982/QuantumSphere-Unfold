# H396 · Gibt eine Feld-Bilinearform mehrerer Kerne die gleiche Kopplung der vier Moden (S₄) am W-Punkt? Ergebnis

03.12.2026. Vorab: `Vorab_H396.md` (4962f61, vor der Rechnung committet).
- Katalog: `k624_katalog.md`.
- Rechnung in Python/SymPy, exakt: `k624_test_h396.py` → `k624_out.txt`. Tabelle C steht am Ende.
- Wolfram-Gegenprobe über den MCP-Evaluator: `k624b_gegenprobe.wl` → `k624b_out.txt`. Rückgabewert Null, keine Warnungen.
- Alle Kernzahlen stimmen überein.
- Kein Qiskit: Die Interferenzablesung B3 ist exakt als Matrixrechnung geprüft.

## Urteil: trägt teilweise (schwach)

Der Bestand hat **keine** Mehrkern-Bilinearform, die den W-Punkt g(J₄ − 1) ergibt.

Gleiche Beträge auf genau vier Moden gibt es im Bestand nur an einer Stelle: dem Kopplungsvektor c∘c = (1, 1, 1, 1) von H147, also gleicher Kopplung an vier Kopien. Liest man ihn als Austausch eines Skalars, erhält man λJ₄. Das ist Rang eins mit Diagonale λ und nicht mit −λ. Der W-Punkt verlangt zusätzlich, dass der Eigenanteil abgezogen wird (b = −a).

Das Abziehen des Eigenanteils steht nirgends im Bestand. Auch die Zuordnung der vier Kopien zu (A, B, e₀, e₈) steht nirgends. Damit landet die offene Wahl wieder bei der Diagonalenergie, wie schon in H381 und H383 (Ω + g = 4g|v⟩⟨v|).

## A · Katalog (Kern)
Keine Summenfeld-Bilinearform im Bestand. Die gefundenen Formen:

| Form | Fundstelle | N | Matrix | a, b (Zerlegung a·J_N + b·1) |
|---|---|---|---|---|
| H147, neutraler Skalar | `v5-research-layers.tex:574`, `v4100-post-release-layers.tex:8141` | 4 | nein, nur Vektor (1, 1, 1, 1) | – (Stärke offen) |
| H344(b), Spurkopplung | `v5:597` | – | – | Diagonalbeitrag α² bleibt stehen |
| H146 Gram, 3 Kopien | `v4100:8130` | 3 | ja | Lepton ¼, ¾; Farbe −½, 3/2 |
| H146 Gram, 4 Kopien | k329 | 4 | ja | nicht S₄ (2+2-Block); Lepton-Spektrum {5/2, ¾, ¾, 0} |
| H261 Gesamtnorm | `v4100:11277` | 3 | ja | −½, 3/2 (b/a = −3) |
| r28.1(c) Tausch, gσ_x | `v490:4001` | 2 | ja | g, −g |
| H359, Triade, OP5 zwei Sonden, H263, H270 | | 2 bzw. 3 | | kein S₄-Fall mit N = 4 |

Den Vierkern-Generator der Erkundung gibt es nur rückwärts konstruiert, er ist nicht nativ (`v5:2861, 2935, 3041`).

## B · Zahlen
| Form | im Bestand? | N | b/a | W-Punkt |
|---|---|---|---|---|
| B1 Summenfeld ohne Eigenanteil | nein | frei | −1 | ja, nur wenn N = 4 gesetzt ist |
| B2 Skalar λJ_N (H147 gelesen) | Vektor ja, Austausch konstruiert | 4 | 0 | nein (Spektrum {4λ, 0, 0, 0}) |
| B3 Interferenz K₊†MK₋ + K₋†MK₊ | Faktoren wie in der Erkundung | frei | 0 mit Selbstterm, −1 ohne | nur ohne Selbstterm; gleiche Beträge nur bei identischen Kernen (sonst cosh(h_a − h_b)/√(cosh 2h_a cosh 2h_b)) |
| B4 Vierkern-Generator H | nein (Erkundung) | 4 | – (S₄-Anteil 0) | nein; Rest² = 60, Spektrum {2 ± √13, −5, 1} |

**B2 · Diagonale:** B2 − B1 = g · 1 exakt. Nichts im Bestand legt b fest:
- B1 zieht den Eigenanteil per Konvention ab.
- B2 und H344(b) lassen ihn stehen.

**Auffällig:** Alle Formen mit b/a = −1 haben N = 2 oder ein frei wählbares N. N = 4 kommt nur aus H147 (vier Kopien) oder aus den 2 × 2 Hilfskernen der Erkundung.

**B4:** Der W-Generator der Erkundung hat keinen S₄-Anteil. Er und der S₄-Punkt aus H394/H395 sind zwei verschiedene Realisierungen von W: die eine als Tauschsumme mit Rang-2-Kreuzblock, die andere als gleich gekoppelte Triade beziehungsweise Vier-Moden-Lesart. Die Bilinearform eines Summenfelds liefert die zweite, aber nicht die erste.

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet:**
  - Der Austauschteil eines Summenfelds ist exakt g(J_N − 1).
  - Für N = 4 ist das der W-Punkt.
  - Ein Skalaraustausch unterscheidet sich davon genau um g · 1.
  - Der Vierkern-Generator hat S₄-Anteil 0.
- **Gesetzt:**
  - N = 4 und die Zuordnung der vier Kopien aus H147 zu (A, B, e₀, e₈).
  - Abzug des Eigenanteils (b = −a).
  - Identische Kerne in B3.
- **Nachträglich:** Alle bisherigen W-Lücken lassen sich in einen Satz fassen: **W = Austauschteil des Summenfelds von vier gleich gekoppelten Moden.** Gesetzt bleiben dabei N = 4 mit Zuordnung, der Abzug des Eigenanteils (die Diagonalenergie aus H381) und die Richtung Z2 (H395: J_B gegen C).

## Seed-Liste
Die Zahl ist gleich geblieben. Kein Eintrag ist berührt, die W-Setzungen bleiben außerhalb der Zählung.

## Bilanz (dritte Runde in Folge „trägt teilweise“: H394, H395, H396)
Die offene Wahl ist über diese Stationen gewandert:

ε → χ/g → v → C ↔ S → dim Ψ_⊥ = 2 → (Ψ_⊥ = Kern, J_B statt C, gleiche Beträge) → (N = 4 mit Zuordnung, Eigenanteil abgezogen)

**Kompakter Endstand:** W ist der Austauschteil eines Summenfelds von vier gleich gekoppelten Moden, zwei davon im Kern. Drei Wahlen bleiben gesetzt:
1. N = 4 mit Zuordnung (H147 liefert nur „vier Kopien, gleiche Kopplung“).
2. Abzug des Eigenanteils (Diagonalenergie, H381).
3. Z2 (J_B statt C).

**Ist das Ziel selbst gesetzt?** Ja, nämlich (3g, −g) aus H379/H380.

**Entsteht die Frage nur in einer Zerlegung?** Teilweise. Die Lücke √2 entsteht nur in der Drei-Sonden-Zerlegung. Die Lücke beim Eigenanteil besteht in jeder Zerlegung.

## Grenzen
- Die Dateien `analysis/HC_*` sind nur gezielt per grep durchsucht, nicht vollständig gelesen.
- Die Gram-Werte aus k329 wurden als exakte Werte übernommen, gelesen aus `gram()` von k329.
- Keine Raumabhängigkeit.

## Weggabel (für den Autor)
(a) **Strang W anhalten** und H393–H396 mit Bilanz und kompaktem Endstand als Runde v5-r11 aufnehmen (Empfehlung). Drei Rechnungen in Folge haben die Wahl nur verschoben.
(b) Den Abzug des Eigenanteils im Bestand suchen, etwa über Normalordnung oder die Lesart von H344(b), wo α² stehen bleibt. Das wäre die einzige Lücke, die W wirklich von H147 trennt.
(c) N = 4 aus dem Bestand: Prüfen, ob „vier Kopien“ (H142, H146, H147) und „zwei Sonden plus Kerndublett“ dieselbe Vierheit sind.
