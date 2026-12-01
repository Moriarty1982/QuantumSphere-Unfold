# Vorab-Notiz H328 (k555): Sind Leptonen und Quarks Spiegelbilder voneinander?

Stand 01.12.2026, vor der Rechnung. **Teilweise nicht blind** (siehe unten). Anlass: Autor, 01.12.2026, 14:45 MEZ: „Probiere mal ob leptonen
und quarks einfach nur ein spiegel voneinandet in dem jeweiligen frame sind“. Der Autor öffnet damit den Quark-Strang für diesen Test. Bezug:
OP3 (Generationen, Familien-Dublett), OP4 (Setzung S1 aus H125). Nummern H328 und k555 gegen `main` und die offenen Zweige geprüft (frei).

## Vorwissen geprüft
- **H125 (k252):** [R₇, R₈] = −2R₁₅ auf dem Leptonblock H_n = span(1, e₇, e₈, e₁₅), +2R₁₅ auf dem farbigen Block. Teil A3: Die Zuordnungen
  zur Linkswirkung von ℍ mit vollem Rang haben auf den Leptonen alle Determinante −1, auf den Quarks alle +1. Das ist ein Hinweis auf eine
  Spiegelung der Familien-Achsen zwischen den Blöcken; eine Abbildung zwischen den Blöcken wurde dort nicht gebaut.
- **k361 (r65):** Das relative Vorzeichen hängt daran, dass dieselbe Seite der Multiplikation beide Sektoren trägt.
- **H326 (k553):** Σ = T₇T₈T₁₅; längs des Flusses von G dreht die Familie mit −2 (Leptonen) und +1 (Quarks); I·R₇ = +R₁₅ bzw. −R₁₅ mit der
  Zeit-Einheit I = R(e₈). S1 bleibt gesetzt, weil eine Abbildung zwischen Kopien-Wörterbuch und Familien-Wörterbuch fehlt.
- **H320 (k544):** Frame-Tausch auf 𝕊 als J3 (Kern z ↦ i·z̄, Richtungen w ↦ i·w̄), die einzige der vier Fortsetzungen, die die Feldgleichung
  erhält. **H324:** Zeitumkehr-Spiegel C. **H327:** K₀ (Konjugation) macht aus Links Rechts.
- Der Leptonblock hat 4 reelle Dimensionen, der farbige Block 12. Eine einzelne Spiegelung kann die Blöcke nicht vertauschen; möglich ist
  nur eine Abbildung des Leptonblocks in einen 4-dimensionalen Teil des farbigen Blocks, also höchstens „je Farbe ein Spiegelbild“.
- Suche nach „Spiegelbild“ von Lepton- und Quarkblock, „Leptonen als vierte Farbe“ im Repo: kein Vorbefund für die Rechnung unten.
- Zurückgestellte Ideen I1 bis I7: kein Auslöser trifft zu.

## Frage, genauer
1. Gibt es eine Abbildung ψ vom Leptonblock in den farbigen Block, die die Familie spiegelt: ψ·R_a = s_a·R_a·ψ auf H_n für a = 7, 8, 15 mit
   s₇s₈s₁₅ = −1?
2. Zerfällt der farbige Block so in genau drei Spiegelbilder des Leptonblocks (drei Farben)?
3. Ersetzt das S1: Ist die Spiegelung der Familie eindeutig, und kehrt sie die Zeit-Einheit I = R(e₈) um (dann ist sie bezüglich I
   antilinear, also eine Konjugation der Phase)?
4. Folgen Massen oder Winkel der Quarks: Vertauscht der Spiegel mit dem Fluss von G bis auf einen Faktor?
5. „Im jeweiligen Frame“: Was machen der Frame-Tausch J3, der Zeitumkehr-Spiegel C und die Konjugation K₀ mit den Blöcken und mit ψ?

## Aufbau (k555 Python, k555b Wolfram exakt)
Sedenionen wie k552/k553. Kandidaten für ψ: L(e_c) und R(e_c) für die 12 farbigen Einheiten e_c (24 Abbildungen), jeweils allein und
zusammengesetzt mit Z ∈ {C, K₀, J3} von rechts (ψ∘Z; Z muss H_n fest lassen).
- **Teil A:** Für jeden Kandidaten: Bild von H_n (liegt es im farbigen Block, Dimension 4?), Vorzeichen s₇, s₈, s₁₅ mit Rest, auch für die
  Linkswirkung L_a. Liste der Bildräume, ihre Überlappung, ihre Summe.
- **Teil B:** Wirkung von C, K₀, J3 allein: Lassen sie die Blöcke fest, und was machen sie mit R₇, R₈, R₁₅ (Vorzeichen, Determinante)?
  J3·ψ·J3⁻¹ gegen die Liste der ψ.
- **Teil C:** G·ψ gegen ψ·G auf H_n: Gibt es λ mit G·ψ = λ·ψ·G? Spektrum von H = I·G auf Urbild und Bild; wohin geht der Kern span(1, e₈)?
  Ablesung des Bestands a_k = Re z + cos(δ + 2πk/3) (H247) für das Bild eines Lepton-Feldes: Kernanteil des Bildes.
- **Teil D (Bericht):** Drehsinn der Familie längs des Flusses auf jedem Bildraum einzeln (aus H326: +1 auf dem ganzen farbigen Block).

## Entscheidungskriterien (fest)
- **K1 (Spiegel existiert):** Mindestens ein Kandidat bildet H_n injektiv in den farbigen Block ab mit ψ·R_a = s_a·R_a·ψ (Rest ≤ 10⁻¹²)
  und s₇s₈s₁₅ = −1.
- **K2 (drei Farben):** Die Bildräume aller solchen ψ sind genau drei paarweise senkrechte 4-dimensionale Räume, deren Summe der farbige
  Block ist.
- **K3 (S1):** Alle Spiegel aus K1 haben dasselbe Vorzeichenmuster (s₇, s₈, s₁₅), und s₈ = −1.
- **K4 (Massen, Winkel):** Es gibt λ ≠ 0 mit G·ψ = λ·ψ·G auf H_n.
- **Urteil:** *trägt*, wenn K1 bis K4 erfüllt sind. *Trägt teilweise*, wenn K1 und mindestens eines von K2, K3 erfüllt ist und K4 nicht:
  Dann sind Quarks in der Familienstruktur Spiegelbilder der Leptonen, aber Massen und Winkel folgen nicht. *Widerlegt*, wenn K1 scheitert.
- S1 gilt nur dann als ersetzt, wenn K3 erfüllt ist **und** die Ergebnis-Notiz keine neue Setzung an die Stelle setzen muss. „Quarks sind das
  Spiegelbild der Leptonen“ als Annahme wäre eine neue Setzung und wird als solche gezählt.

## Was nicht blind ist
Auf Papier vor dieser Notiz, mit der Oktonion-Regel für ℍ ⊕ ℍℓ, (yℓ)b = (y·b̄)ℓ: Die Rechtsmultiplikation mit einer farbigen Einheit sollte
H_n in den farbigen Block abbilden und alle drei Familien-Erzeuger umkehren (s = (−, −, −)); K1 und K3 erwartet erfüllt. Der Kern
span(1, e₈) geht dabei auf Richtungen, und G hat dort ein anderes Spektrum (½ statt 3/2): **K4 erwartet nicht erfüllt.** H125 Teil A3
(Determinante −1 gegen +1) und H326 waren bekannt. **Blind** sind: die Rechnung in den Sedenionen (dort gilt die Oktonion-Regel nicht
allgemein), die Linksmultiplikationen, die Zahl und Lage der Bildräume (K2), die Zusammensetzungen mit C, K₀, J3, Teil D.
**Erwartung: trägt teilweise.**

## Folge, vorab festgelegt
Register v5.8.0 und die Vorhersage von H125 bleiben unverändert. Aus diesem Test entsteht keine Vorhersage für Quarkmassen oder CKM-Winkel,
auch nicht bei „trägt“; dafür wäre eine eigene Vorab-Notiz mit Zahlen nötig. Keine Companion-Runde ohne Entscheidung des Autors.
