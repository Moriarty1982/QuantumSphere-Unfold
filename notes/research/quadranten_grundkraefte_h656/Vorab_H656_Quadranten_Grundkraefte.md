# Vorab-Notiz H656 (k931): Können die vier Quadranten die vier Grundkräfte modellieren?

**Stand:** 25.12.2026, vor der Rechnung festgelegt. **Teilweise nicht blind:** Die Bahnen und Stabilisatoren (Teile A, B) folgen
von Hand aus r83.1 (R und M sind ein Zustand für zwei Beobachter; J_B tauscht M und T) und aus der Wirkung der Lorentz-Gruppe als
SO(3, ℂ) auf z = E + iB; die Rechnung prüft sie nach. Blind ist die Kandidatenliste der Kopplungen (Teil C) und die Zählung in
Teil D. Frage des Autors vom 25.12.2026, 04:35 UTC: „ganz blöde frage aber kannst du mal testen ob unsere vier quadranten einfach
nur die vier grundkräfte modellieren könnten?“ Hypothese, Kriterien und Urteil: Claude Opus 5.5. Vergeben: H656, k931 (geprüft gegen
`origin/main` 5483e10 und folgende sowie die offenen Zweige `claude/project-thread-2qz5lb` mit H654 und
`claude/project-thread-965l5p`).

## Lesart der Frage

„Vier Quadranten“ ist kein fester Begriff des Bestands (Suche nach „Quadrant“ in `notes/`, `wiki/`, `sources/`, `paper/`: nur
Winkelangaben zu δ_CP und zur Phase φ im OP5-Lauf). Geprüft werden die zwei naheliegenden Lesarten auf der Zustandsscheibe aus
v4.10.0-r70 und r83 (ρ = ½(1 + b_S σ_z + b_C σ_x), b_S = Re s/2u, b_C = Im s/2u, s = z·z, z = E + iB):

- **L1 (vier Frames):** Ruheframe R (reines E-Feld, b_S = 1), Materie-Frame M (|B|/|E| = β_sym, b_S = 1/γ_L), Lichtpunkt P
  (Nullfeld, b_S = b_C = 0), Dual-Frame T (|E|/|B| = β_sym, b_S = −1/γ_L); r83.1.
- **L2 (vier Quadranten der Scheibe):** Vorzeichen von (b_S, b_C), also von (E² − B², E·B).

Nicht gerechnet, nur als Vorwissen genannt: die Lesart „vier Stufen ℝ, ℂ, ℍ, 𝕆“ (siehe unten, T7).

## Vorwissen geprüft

- **r83.1 (H296):** R und M haben dieselbe Invariante s, „one state for two observers“; P wird von R durch keinen endlichen Schub
  erreicht, T (s < 0) durch keine Lorentz-Transformation, nur durch die Dualitätsdrehung. **H297:** J_B und D tauschen M und T; T
  (Zeitumkehr) und Parität lassen die Frames fest.
- **r06/r07, H412 (Gesamtbild):** Für das freie Maxwell-Feld ist die Gravitation frame-blind (gleiche Einstein-Gleichung in M und T);
  die Frame-Abbildung ist eine Symmetrie und liefert Gleichheiten, keine Werte.
- **T7 (r32–r49):** Die Eichgruppe des Standardmodells und eine Generation sind aus ℂ ⊗ ℍ ⊗ 𝕆 konstruiert, unter benannten Wahlen;
  die drei Eichkräfte sitzen dort in den Algebra-Faktoren, nicht in den Frames. Die Gravitation hat in T7 keinen Faktor.
- **T10 (r64):** frame-verschobene Naturkonstanten (ħ, G, α) nicht gestützt.
- **H344, H440–H445:** Zwei-Sonden-Bild der Gravitation; Strang „Graviton“ und „W“ ruhen laut Autor. Dieser Test hebt das Ruhen
  nicht auf; er benutzt aus dem Lehrbuch nur Gruppe, Spin, Reichweite und Kopplungsstärke der vier Kräfte.
- Suche nach „Grundkr“, „vier Kräfte“, „four forces“, „fundamental force“, „strong/weak interaction“ zusammen mit „Frame“: keine
  Fundstelle, die Frames oder Scheibenquadranten Kräften zuordnet. Die Frage ist im Bestand nicht beantwortet.
- Literatur (aus Vorwissen, ungeprüft): Die Zuordnung Teilungsalgebra → Eichgruppe (Dixon, Furey) ist bekannt; eine Zuordnung
  von Feldzuständen des Maxwell-Feldes zu den vier Kräften ist mir nicht bekannt.

## Aufbau (k931, `k931_quadranten_grundkraefte.py`; Gegenprobe `k931b_gegenprobe.wl`)

Feldzustand z = E + iB ∈ ℂ³. Die eigentliche Lorentz-Gruppe wirkt als SO(3, ℂ) auf z (reelle Dimension 6), die Dualitätsdrehung
als z ↦ e^{iα}z, J_B als z ↦ i z̄, T als z ↦ z̄, D als z ↦ iz. β_sym = 0,5494056 (Zählpostulat), x = β², γ_L = (1+x)/(1−x).
Vertreter: R: z = (1, 0, 0); M: z = (1, iβ, 0); P: z = (1, i, 0); T: z = (β, i, 0).
Symmetriegruppen des Bestands: **G₀** = Lorentz allein; **G₁** = Lorentz mit J_B, T, D; **G₂** = G₁ mit der vollen Dualitätsdrehung.

Kräfte (Lehrbuch, Werte aus Vorwissen, im Skript fest notiert): elektromagnetisch U(1), dim 1, Spin 1, masselos, α(0) = 1/137,036;
schwach SU(2), dim 3, Spin 1, massiv, α₂(M_Z) = 0,0338; stark SU(3), dim 8, Spin 1, masselos (eingeschlossen), α_s(M_Z) = 0,118;
Gravitation, Spin 2, masselos, α_G = G m_p²/ħc = 5,9·10⁻³⁹. Die vier Kräfte sind durch keine Symmetrie verbunden (vier Klassen).

**Teil A (Unterscheidbarkeit).** Zahl der Bahnen der vier Objekte unter G₀, G₁, G₂, für L1 und L2. Für L1 über die Invariante s
(G₀), |Re s| und Im s bis auf die diskreten Abbildungen (G₁), s = 0 oder nicht (G₂, ohne Skala); numerisch nachgeprüft durch
explizite Gruppenelemente (Schub R → M, J_B M → T). Für L2 die Wirkung von {1, T, J_B, D} auf die vier Vorzeichenpaare.
**Handvorhersage:** L1: 3 Bahnen unter G₀, 2 unter G₁ und G₂. L2: 4 unter G₀, 1 unter G₁ und G₂.

**Teil B (Symmetrie je Objekt).** Dimension des Stabilisators von z in so(3, ℂ) ⊕ u(1)_dual (reell, Rang einer 7 × 6-Matrix),
für die vier Frames und je einen generischen Punkt der vier Quadranten. **Handvorhersage:** R, M, T und alle Quadrantenpunkte 2,
P 3.

**Teil C (Kopplungsstärken, blind).** Feste Kandidatengrößen je Frame aus r83.1: q₁ = |b_S|, q₂ = b_3, q₃ = Energieanteil von E
(p₊), q₄ = min(|B|/|E|, |E|/|B|). Exponenten n ∈ {1, 2}. Für jede der 24 Zuordnungen Frame → Kraft und jedes (q, n): größte
Abweichung max_k |ln(q_k^n / α_k)|. Zusätzlich mit einem freien gemeinsamen Vorfaktor (dann ist es Anpassung, keine Herleitung).
Für L2 gibt es keine feste Zahl je Quadrant (Punkte im Quadranten sind frei); L2 nimmt an Teil C nicht teil.

**Teil D (masselose Träger).** Zahl der lichtartigen Objekte (s = 0) gegen Zahl der Kräfte mit masselosem Träger (3: Photon,
Gluon, Graviton) bzw. mit unendlicher Reichweite (2).

## Frame und Versatz

- Werkzeug `feldenergie_eb` (Matrixzeile, Status belegt): Rechen-Frame R, invariant E² − B², E·B; u wird mit γ_L nach M übersetzt
  (gesetzt). Teile A, B, D benutzen nur die Invarianten und Gruppenwirkungen, die Übersetzung ändert dort nichts. Teil C benutzt
  b_S, b_3, p₊ je Frame, also Größen des jeweiligen Beobachters, wie in r83.1 angegeben.
- Werkzeug `kopplungen` (Status Lesart (Z1), OP1 offen): die Lehrbuch-Kopplungen sind Messwerte im M-Frame bei den genannten
  Skalen; sie werden nicht übersetzt, nur als Zahlen verglichen. β_sym steht unter dem Zählpostulat (Z1).
- Offene Wahl: die Skala, bei der die Kopplungen genommen werden (läuft); sie ändert jede Zahl um weniger als einen Faktor 3 außer
  bei α_G (Wahl der Masse). Das Kriterium in Teil C ist dagegen grob genug (siehe unten).

## Hypothesen und Kriterien

- **H656a (Unterscheidbarkeit):** Die vier Objekte liegen unter G₁ in vier verschiedenen Bahnen. Erfüllt nur bei 4 Bahnen.
- **H656b (Symmetrie):** Die Stabilisator-Dimensionen der vier Objekte sind paarweise verschieden und enthalten 1, 3 und 8.
- **H656c (Kopplung):** Es gibt (q, n) und eine Zuordnung mit größter Abweichung ≤ ln 2 ohne Vorfaktor.
- **H656d (masselos):** Zahl der lichtartigen Objekte = 3 (oder = 2 in der Reichweiten-Fassung).
- **Kontrollen:** Schub R → M erhält s auf 10⁻¹² ; J_B(M) hat dieselben (b_S, b_C, b_3) wie T auf 10⁻¹²; Stabilisator von z = (1,0,0)
  in so(3, ℝ) allein ist 1 (Drehung um die Achse); die Lie-Algebra so(3, ℂ) hat reelle Dimension 6.

**Urteil, vorab festgelegt (je Lesart, Gesamturteil = das bessere der beiden):**
- **trägt:** a und b erfüllt, dazu c oder d.
- **trägt teilweise:** a erfüllt und mindestens eines von b, c, d.
- **nur umbenannt:** a erfüllt, b, c, d nicht (vier unterscheidbare Plätze, aber nichts außer der Zahl Vier).
- **widerlegt:** a nicht erfüllt (der Bestand macht mindestens zwei der vier Objekte durch eine eigene Symmetrie gleich; vier
  verschiedene Kräfte ließen sich dann nur mit einer neuen Setzung je Objekt ablesen).

## Seed-Liste

Kein Eintrag der Seed-Liste kann durch diesen Test fallen (die Frage betrifft keine der Zahlen, Bits oder Setzungen). Trüge die
Lesart, wäre zu prüfen, ob die Zuordnung Objekt → Kraft selbst eine neue Setzung ist. Erwartung: Zahl der Einträge gleich.

## Folge, vorab festgelegt

Widerlegt oder nur umbenannt: Die Frames und die Scheibe bleiben, was sie im Bestand sind (Zustände und Beobachter eines
Maxwell-Feldes); die Eichkräfte bleiben in den Algebra-Faktoren (T7). Kein Register ändert sich. Trägt (teilweise): Vorschlag an den
Autor, die Zuordnung an einer zweiten, blinden Größe zu prüfen; keine Vorhersage ohne neue Vorab-Notiz. In keinem Fall wird ein
offenes Problem (OP1–OP5, C5, C6/T2) geschlossen, und die ruhenden Stränge W und Graviton bleiben ruhend.
