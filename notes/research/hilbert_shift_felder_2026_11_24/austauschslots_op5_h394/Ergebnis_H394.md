# H394 · Legen die triadischen Austauschslots des OP5-Blocks χ/g_Y = √2 fest? Ergebnis

03.12.2026. Vorab: `Vorab_H394.md` (66c9d66, vor der Rechnung committet).
- Katalog: `k622_katalog.md`.
- Python/SymPy (exakt): `k622_test_h394.py` → `k622_out.txt`, Tabelle C am Ende.
- Wolfram-Gegenprobe: `k622b_gegenprobe.wl` → `k622b_out.txt`. Sie lief über den MCP-Evaluator, die Ausgabe ist die tatsächliche des letzten Laufs. Die Warnung „Symbol::undefined2“ ist nur ein Lint-Hinweis zu den Zuweisungen in `Do`.
- Python und Wolfram stimmen in allen Zahlen überein.
- Kein Qiskit, weil es keine Schaltung gibt.

## Urteil: trägt teilweise

Keine Form, die im Bestand definiert ist, legt χ/g_Y fest. Für 𝒯, 𝒯₁₂, 𝒯_{i⊥} und 𝓜₁₆ gibt es im OP5-Block nur Symbole. Die einzige Lesart, die den W-Punkt vollständig ergibt, braucht eine benannte Zusatzwahl: Die dritte Komponente Ψ_⊥ hat einen **zweidimensionalen** Träger, und alle vier Moden sind paarweise gleich mit g gekoppelt. Dann folgen zugleich
- χ = √2 g,
- ε = g,
- das Spektrum {3g, −g, −g, −g}.

Der Bestand lässt die Dimension von Ψ_⊥ ausdrücklich offen (`native-operator-link.tex:181–185`). Er legt sie aber nicht auf 2 fest.

## A · Katalog (Kern)
- 𝒯, 𝒯₁₂, 𝒯_{i⊥}, 𝓜₁₆ sind nur Symbole (`v470/10_sphaera_and_physics.tex:2085–2106, 2159–2195`). 𝓜₁₆ ist nur in Prosa beschrieben (`v470/16_master_model.tex:297–301`, `08_nomenclature.tex:62`). „Yokamono“ ist nur der Name von g_Y.
- g_Y und χ erscheinen nur als Produkte, es gibt keine nativen Werte (`coupling-scale-candidate.tex:42, 408`).
- Die Dimension eines Kanals darf größer als 1 sein. Die Proposition beweist keine Eindimensionalität (`native-operator-link.tex:181–185`).
- Konkrete Matrizen gibt es nur als Vergleichsmodelle:
  - T_P = iA (`analysis/OP5_Common_Operator_Representation.md:100–125`);
  - die Residual-Lift-Familie mit c₁,₂ = k e^{±iδ/2} (`analysis/OP5_QAM_Residual_Lift.tex`);
  - das Hilfsmodell mit Kanaldimension 2 (`analysis/HC_Triadic_Intertwiner_Classification.md`).
- Der Generationszyklus L = aI + zU + z̄U* (`generation-coupling.tex:169–207`) ist definiert, wirkt aber auf Generationen und nicht als 𝒯.
- 𝓜₁₆ auf im C ist λ₀ · id (`12_structural_core.tex:~575–614`). Dort gibt es keine Einträge zwischen Sondenrichtungen.

## B · Zahlen

### S1 · Ein Operator 𝒯
Alle festen Formen geben χ/g = 1 oder 0, nie √2. Geprüft wurden:
- S₃-symmetrisch;
- der Zyklus aU + āU†;
- die Kopien-ℤ₃;
- eine Fano-Gerade mit i·L_x.

Mit χ = g trifft kein ε das Ziel {3g, −g, −g}: Das charakteristische Polynom ist (1 + λ)(2 − ε + λ + ελ − λ²), und `Solve` liefert {}.

Fano-Muster: 𝒯 ≠ 0 nur auf einer Geraden und nur für x in der Geraden. Ein Nicht-Tripel gibt 𝒯 = 0.

Die Residual-Lift-Familie trifft √2 nur durch die Wahl k = √2 g.

### S2 · Träger der Dimension n für Ψ_⊥
Gleiche Kopplung g an A und B ergibt χ_eff = √n g.
- **Ohne Kopplung innerhalb von Ψ_⊥:** ε bleibt 0, und kein n trifft das Ziel.
- **Mit allen Paaren gleich (vollständiger Graph K_{n+2}):** ε = (n − 1)g, Spektrum {(n + 1)g, −g, …}.

| n | χ/g | ε/g | größter Eigenwert |
|---|---|---|---|
| 1 | 1 | 0 | 2g |
| 2 | √2 | 1 | 3g |
| 3 | √3 | 2 | 4g |
| 4 | 2 | 3 | 5g |
| 7 (C₇) | √7 | 6 | 8g |

Nur n = 2 trifft. Gegenprobe: Mit ε = g und χ = √n g hat der gerade Block die Eigenwerte (1 ± √(2n))g. Der Wert 3g folgt nur für n = 2 (`Solve` → n = 2).

### S3 · Kompensatormatrix
Die Matrixelemente sind nicht definiert. Für Sonden in im C ist P𝓜P = λ₀P, also diagonal und ohne Slots. Im Modell M = λ₋ + (λ₊ − λ₋)|c⟩⟨c| mit c = (a, a, b) ist χ/g = b/a frei. Das ist genau die Setzung des Vektors v aus H383.

## C · Folge für W
Der W-Arbeitspunkt (ε = g, χ = √2 g, Spektrum {3g, −g, −g}) ist **gleichwertig** mit „vier gleich gekoppelte Moden, von denen zwei die dritte Sonde bilden“. Es gilt Ω + g = g · J₄ (Rang eins auf dem Gleichvektor von vier Moden). Die Gewichte ¼, ¼, ½ von v sind die Gewichte des Gleichvektors, wenn zwei der vier Moden zusammengelegt werden.

Das ist eine neue strukturelle Lesart für v (nachträglich, k622). Sie ist aber keine Herleitung. Die Dimension 2 von Ψ_⊥ und die Kopplung innerhalb von Ψ_⊥ sind gesetzt.

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet:**
  - Feste Formen von 𝒯 geben χ/g ∈ {0, 1}.
  - Im vollständigen Graphen gilt χ = √n g und ε = (n − 1)g. Der W-Punkt folgt ⇔ n = 2.
  - Mit 𝒯 = S₃ ist der W-Punkt für kein ε erreichbar.
- **Gesetzt:**
  - Dimension 2 des Trägers von Ψ_⊥ (der Bestand lässt sie offen).
  - Gleiche Kopplung aller Paare, einschließlich innerhalb von Ψ_⊥.
  - Weiterhin T_⊥ ∝ σ_x und die Zuordnung der Triade zu W.
- **Nachträglich:** Der W-Vektor v = (1, 1, √2)/2 ist der Gleichvektor von vier Moden mit zwei zusammengelegten. Der Rang-eins-Vermittler aus H383 ist g · J₄.
- **Ungeprüft (Hinweis):** Der Kern span{1, e₈} ist zweidimensional. Ob Ψ_⊥ den Kern trägt, ist offen. H393 fand keine Bestandsabbildung Kern → Triade, fragte aber nach einer Abbildung auf die Ebene (s, e₃), nicht nach dem Träger von Ψ_⊥.

## Seed-Liste
Die Zahl ist gleich geblieben. W hat keinen eigenen Eintrag. Die Setzung χ/g_Y = √2 ist zur Setzung „dim Ψ_⊥ = 2, alle Paare gleich“ geworden. Das ist eine Umbenennung und zählt nicht als Herleitung.

## Bilanz der W-Setzungen (H382–H394)
| Test | Urteil | gesetzt danach |
|---|---|---|
| H382 | teilweise | ε = g hergeleitet (Spinbilanz); χ/g = √2 offen |
| H383 | teilweise | Rang eins nativ; Vektor v ∝ (1, 1, √2) gesetzt |
| H384 | – | Zuordnung C ↔ S gesetzt (nicht im Bestand) |
| H385 | widerlegt | kein gemeinsamer Operator Kern/Triade |
| H393 | widerlegt | keine Bestandsabbildung Kern → Triade; Φ = ±1 Konvention |
| H394 | teilweise | χ/g = √2 ⇔ dim Ψ_⊥ = 2 mit gleicher Kopplung |

Die offene Wahl ist gewandert:
ε → χ/g → v → C ↔ S → dim Ψ_⊥ = 2.

Das Ziel selbst, der Arbeitspunkt (3g, −g) bei z = 3g, ist aus H379/H380 übernommen und gesetzt. Die Frage „warum √2“ entsteht nur in der Zerlegung in drei Sonden mit einer zusammengesetzten dritten. In der Vier-Moden-Lesart ist der Punkt der einfachste gleich gekoppelte Fall.

## Grenzen
- Symmetrische Reduktion (Ω₁ = Ω₂ = 0), keine Raumabhängigkeit.
- Ψ_⊥-Komponenten sind untereinander nur gleich gekoppelt; ungleiche Kopplungen wurden nicht abgetastet.
- Die Spin-Struktur (T_⊥ ∝ σ_x) ist in S2 nicht mitgeführt.

## Weggabel (für den Autor)
(a) **H395: Trägt Ψ_⊥ den Kern span{1, e₈}?** Gefragt ist, ob die Zweidimensionalität aus dem Kern folgt und ob die Kopplung innerhalb von Ψ_⊥ dann aus G oder L8 kommt. Das wäre der direkte Anschluss von W an Z2.
(b) Wie geplant die Mehrkern-Ablesung (gemeinsame Ablesung mehrerer Kerne aus einer Feld-Bilinearform).
(c) Strang W anhalten und H393/H394 in Runde v5-r11 aufnehmen.
