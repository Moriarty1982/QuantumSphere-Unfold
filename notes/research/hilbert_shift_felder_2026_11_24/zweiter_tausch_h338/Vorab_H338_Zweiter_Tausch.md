# Vorab H338 (k565): Gibt es im Bestand den zweiten Tausch χ ↦ 90° − χ, und was legt er für Leptonen und Quarks fest?

Stand 02.12.2026, **vor der Rechnung**. Anlass: Autor, 02.12.2026, 00:30 MEZ: „zweiten tausch suchen“ (Weggabel H337, Option 3). Bezug OP3,
OP4. Nummern H338 und k565 gegen `main` und offene Zweige geprüft (frei; keine offenen PRs). Register und Festschreibung H333 bleiben
unberührt; es wird nichts nachjustiert. Die Bilanz der Setzungen H335 bis H337 steht in der Ergebnis-Notiz H337; dort ist dieser Test mit dem
Vorbehalt vorgelegt, dass er die nächste Umbenennung sein könnte. Deshalb steht unten **vorab**, wann ein Fund nur eine Umbenennung ist.

## Vorwissen geprüft
- **H337 (k564):** Für tauschfestes a ∈ V_c und b = exp(χ·J_c)·S(t)·a ist a·b = −cos χ·cos(t/2) + cos χ·sin(t/2)·e₈ + sin χ·d, also
  K_q = ⅓ + tan²χ/(6·cos²(t/2)). Der Tausch der Feldgleichung spiegelt t/2 an 45° und lässt χ fest. Bei t/2 = 45° ist χ = θ aus k376
  (Leptonen 45°, Down 48,11°, Up 52,21°). In Teil C gaben b = M·a mit M = J_c, L(e₇), R(e₇), L(e₁₅), R(e₁₅), L(e₈), R(e₈) „keinen Wert“
  (Realteil null, also χ = 90° aus χ = 0).
- **H336 (k563):** V_c·V_c ⊂ Leptonblock; Bilder und Leptonblock multiplizieren sich wie Quaternion-Einheiten. Ablesung am Produkt gesetzt.
- **H335 (k562):** Tausche vertauschen mit Q_* = ½ + (i/6)·J_c. J = L(e₈)⁻¹R(e₈) hat J² = +1 auf ganz 𝕊 (Berichtigung H178).
- **H328 (k555):** ψ_c = R(e_c) bildet den Leptonblock H_n = span(1, e₇, e₈, e₁₅) auf V_c ab (c farbig).
- **H322 (k550):** Tausch X = ψ^k·S(θ₀)·C; X·D_θ·X⁻¹ = D_(θ₀−θ) mit x₈ ↦ −x₈.
- **H247 (k464):** „K = ⅔ heißt: Kern und Richtung haben gleiche Norm, und der Kern steht zu gleichen Teilen in 1 und e₈.“ Die gleiche Norm
  kommt aus dem Startfeld 1 + u₀(p) („Einheitsfeld der Kopie“), **gesetzt**; nur der Kernwinkel 45° ist durch den Tausch gebunden (H322 T1).
- **H290 (k507):** (F/√2)³ = −1 ⇔ Kern bei ±45°, bei gleichen Normen. **H178 (k377):** im Oktonionen-Potential J² = −1 auf Farbrichtungen,
  „keine feste Richtung“; in 𝕊 so nicht richtig (H335).
- **k376:** K = (1 + tan²θ)/3; Tausch tan θ ↦ 1/tan θ.
- Nicht gefunden: eine Rechnung, welche Abbildungen des Bestands Kern- und Richtungsanteil eines leptonartigen Felds vertauschen, und eine
  Herleitung der gleichen Norm von Kern und Richtung bei den Leptonen.

## Frage
Für ein leptonartiges Feld p = (Kern in span(1, e₈)) + (Richtung) sei ρ = |Richtung|²/|Kern|². Bei den Quark-Produkten ist ρ = tan²χ, bei
den Leptonen ist ρ = 1 gesetzt. Der „zweite Tausch“ ist eine Abbildung mit ρ ↦ 1/ρ. Gibt es sie in einer vorab festen Liste des Bestands,
ist sie eine Symmetrie der Feldgleichung, und wirkt sie auf Leptonen und Quarks verschieden?

## Erwartung auf Papier (nicht blind)
- Auf b wirkt J_c = exp(90°·J_c) als χ ↦ χ + 90°, also ρ ↦ 1/ρ. Das ist eine **Drehung** in χ (J_c² = −1), sie hat kein festes χ.
  Eine **Spiegelung** χ ↦ 90° − χ braucht zusätzlich eine Abbildung, die mit J_c antivertauscht und a festhält. Ob die Liste eine enthält,
  ist nicht vorgerechnet.
- Auf dem Leptonblock vertauschen L(e₇), R(e₇), L(e₁₅), R(e₁₅) die Kern-Ebene (1, e₈) mit der Richtungs-Ebene (e₇, e₁₅). R(e₇) ist das
  vierte, farblose Glied der Familie ψ_c aus H328.
- Wenn es einen zweiten Tausch mit festem Punkt gibt und er auf Leptonen und Quark-Produkte gleich wirkt, ist sein fester Punkt ρ = 1,
  also K = ⅔ auch für Quarks; das widerspricht den Daten (K_d liegt 74σ von ⅔). **Erwartet wird deshalb keine Zahl (K3 nicht erfüllt).**
- **Blind:** die vollständige Liste der Abbildungen mit ρ ↦ 1/ρ, ihre Art (Drehung oder Spiegelung in χ, Achsen), ihr Verhalten gegen D_θ,
  die Wirkung von Q_* auf dem Leptonblock, der Vergleich Leptonen gegen Quarks.

## Feste Liste (vor der Rechnung)
- **L1 (einfach):** L(e_i), R(e_i) für i = 1 bis 15; J = L(e₈)⁻¹R(e₈); C; ψ, ψ²; S(mπ/3), m = 1 bis 5; J3; die fünf Tausche X(m, k) aus H322;
  J_c und σ = −2·G·J_c (auf V_c, sonst Identität); die Ladungsdrehung J_ℓ des Leptonblocks, falls Q_* dort eine komplexe Struktur gibt.
- **L2 (zusammengesetzt):** M∘C und M∘X(3, 0) für jedes M aus L1.
- Jede Abbildung wird in drei Weisen angewandt: auf das zweite Feld (b ↦ M·b), auf beide Felder, und auf das Produkt (p ↦ M·p). Gezählt
  wird nur, wenn das Bild wieder im selben Raum liegt (V_c bzw. Leptonblock).
- Felder: a tauschfest in V_c (alle fünf Tausche, alle drei V_c), b = exp(χ·J_c)·S(t)·a, zufällige χ, t. Leptonfelder
  F = r_K·(cos κ + sin κ·e₈) + r_R·u_δ(e₇), zufällige r_K, r_R, κ, δ.

## Schritte (k565 Python, k565b Wolfram exakt)
- **Teil A (Quark-Produkt).** Für jede Abbildung und Weise: ρ′ als Funktion von ρ. Welche geben ρ′ = 1/ρ für alle Stichproben? Für diese:
  Liegt M·b wieder in der Familie exp(χ′·J_c)·S(t′)·a, und ist (χ, t) ↦ (χ′, t′) eine Drehung oder eine Spiegelung in χ (Achse)?
- **Teil B (Leptonblock).** Dasselbe für F: welche Abbildungen der Liste geben ρ ↦ 1/ρ, was machen sie mit κ und δ; Q_* auf dem Leptonblock.
- **Teil C (Feldgleichung).** Für jeden Fund aus A oder B: M·L(u_θ(e_i))·M⁻¹ und M·L(e₈)·M⁻¹ wieder Symbole einer Gleichung D_θ′ (bis auf
  Vorzeichen und Koordinatentausch)? Vergleich mit dem ersten Tausch (H322).
- **Teil D (Zahl).** Feste Punkte aller Spiegelungen in χ aus Teil A: K_q am festen Punkt (bei t/2 = 45° und über alle festen t) gegen
  K_d, K_u; Kontrolle mit 13 verschobenen Zielpaaren wie in k564. Hängt ein Wert am Vorzeichen der Ladung (σ, Drehsinn)?

## Kriterien (fest)
- **K1 (Existenz):** Mindestens eine Abbildung der Liste gibt auf den Quark-Produkten ρ ↦ 1/ρ für alle Stichproben.
- **K2 (Unterschied Leptonen/Quarks, nicht hineingesteckt):** Dieselbe Abbildung (oder ihr Gegenstück über ψ_c) wirkt auf dem Leptonblock
  und auf den Quark-Produkten nachweisbar verschieden: Spiegelung mit festem Punkt auf der einen Seite, Drehung ohne festen Punkt oder
  andere Achse auf der anderen; oder sie ist Symmetrie von D_θ nur auf einer Seite.
- **K3 (Zahl):** Ein fester Punkt gibt K_q innerhalb 3σ von K_d oder K_u, und höchstens 1 von 13 verschobenen Zielpaaren wird ebenso getroffen.
- **K4 (Ladung):** Die festen Punkte oder die Wirkung unterscheiden die Ladungsklassen (Up/Down) oder sind ungerade in χ.

## Wann ein Fund nur eine Umbenennung ist (fest, vor der Rechnung)
Ein Fund zählt **nicht** als Erklärung, sondern als Umbenennung, wenn eine dieser Bedingungen zutrifft:
- **U1:** Die Abbildung steht nicht in der festen Liste, sondern ist aus χ oder für den Zweck gebaut.
- **U2:** Sie wirkt auf Leptonen und Quark-Produkte gleich, mit festem Punkt ρ = 1 auf beiden Seiten. Dann sagt sie nur „bei Leptonen sind
  Kern und Richtung gleich groß (gesetzt, H247), bei Quarks nicht“, also k376 in anderen Worten.
- **U3:** Sie hat auf beiden Seiten keinen festen Punkt (reine Drehung in χ). Dann legt sie nichts fest; das wäre H178 in neuer Schreibweise.
- **U4:** Der einzige Ertrag ist ein neuer Name für χ_d, χ_u, ohne neue Beziehung, die an Daten prüfbar ist, und ohne dass eine bisher
  gesetzte Größe hergeleitet wird (zum Beispiel die gleiche Norm bei den Leptonen).

## Urteil (fest)
- **trägt**, wenn K1 bis K4 erfüllt sind und keine der Bedingungen U1 bis U4 zutrifft.
- **trägt teilweise**, wenn K1 und K2 erfüllt sind und weder U2 noch U3 zutrifft (struktureller Grund, warum der zweite Tausch nur die
  Leptonen bindet), aber K3 oder K4 nicht. In der Notiz steht dann ausdrücklich, ob U4 zutrifft.
- **widerlegt**, wenn K1 nicht erfüllt ist (kein zweiter Tausch im Bestand) oder wenn U1, U2 oder U3 zutrifft (nur Umbenennung).

## Grenzen (vorab)
Nur die feste Liste; Ablesung am Produkt bleibt gesetzt (H336); reelle Felder in einem Bildraum; D_θ ohne Massenterm und Kopplung. Nach diesem
Test steht die vierte Bilanz in Folge an; fällt er „trägt teilweise“ oder „widerlegt“ aus, lautet die Empfehlung, den Strang anzuhalten.
