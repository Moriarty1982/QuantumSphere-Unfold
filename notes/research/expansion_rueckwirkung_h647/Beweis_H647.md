# Beweis zu H647: Was die Schranken aus H645/H646 für die Ablesung a(t) bedeuten

**24.12.2026.** Claude Fable 5.2. Ausgeschrieben nach der Vorab-Notiz (Commit 24f9b28) und nach der Rechnung k922. Die Aussagen der Vorab-Notiz (Punkte 1 bis 3) standen vorher fest; die Schärfung in Satz 1.4 (2λD/t₁), Satz 1.6 und die Bemerkung zu H sind nachträglich. Nicht blind.

## Voraussetzungen
M₀, C hermitesch, f ∈ C¹, f > 0, λ > 0. u löst i u′ = [M₀ + C·g] u mit g = f(t)/(λJ), J = Tr u†Cu, J₀ = J(t₀) > 0. N² = Tr u†u ist erhalten, m = Tr u†M₀u. Abkürzungen: D = ‖M₀‖N², Λ = 2λD/f(t₀). Ablesung: a³ = λJ/f, also g = 1/a³; H = ȧ/a = (J′/J − f′/f)/3.
Im Lauf: ‖M₀‖ = 1, N² = 2, ‖C‖ = ¼, t₀ = ½, λ = t₀⁴/J₀, f(t₀) = t₀; dann D = 2, Λ = 8λ.

Benutzt wird aus H646 (`../j_ueber_startwert_h646/Beweis_H646.md`):
- **(I)** d ln J/dt = −(λ/f) dm/dt.
- **(II)** Für jede Konstante c: ln J(t) = K_c − λ[(m(t) − c)/f(t) + ∫_{t₀}^{t} (m(s) − c) f′(s)/f(s)² ds] mit K_c = ln J₀ + λ(m₀ − c)/f(t₀). (Partielle Integration von (I); die Wahl von c ändert nichts, weil ∫ f′/f² = 1/f(t₀) − 1/f(t).)
- **(III)** Für f′ ≥ 0: |ln J(t) − ln J(s)| ≤ 2λD/f(s) für alle t ≥ s ≥ t₀; insbesondere |ln J(t) − ln J₀| ≤ Λ. Die Lösung existiert für alle t ≥ t₀.
Außerdem |m| ≤ D, |m − m₀| ≤ 2D und 0 < J ≤ ‖C‖N².

## Satz 1 (Ablesung des Bestands, f = t)
Für alle t ≥ t₀:
1. e^(−Λ)·t₀/t ≤ a³(t)/a³(t₀) ≤ e^(Λ)·t₀/t.
2. a(t) < a(t₀) für alle t > t₀·e^(Λ).
3. sup_{t ≥ t₀} ln(a(t)/a(t₀)) ≤ Λ/3.
4. Ist H ≥ 0 auf ganz [t₁, t₂] (t₀ ≤ t₁ < t₂), dann ln(t₂/t₁) ≤ 2λD/t₁ ≤ Λ.
5. J(t) → J_∞ mit J₀e^(−Λ) ≤ J_∞ ≤ J₀e^(Λ) und |ln J(t) − ln J_∞| ≤ 2λD/t. Also a³(t)·t → λJ_∞ > 0: a fällt genau wie t^(−1/3).
6. Im Mittel: ∫_{t₁}^{t₂} H dt = −(1/3) ln(t₂/t₁) + R mit |R| ≤ 2λD/(3t₁).

**Beweis.** a³(t)/a³(t₀) = (J(t)/J₀)·(t₀/t). (1) ist (III). (2): für t > t₀e^Λ ist die obere Schranke in (1) kleiner als 1. (3): t₀/t ≤ 1 in (1). (4): H ≥ 0 auf [t₁, t₂] heißt a³ = λJ/t fällt dort nicht, also J(t₂)/t₂ ≥ J(t₁)/t₁, also ln(t₂/t₁) ≤ ln J(t₂) − ln J(t₁) ≤ 2λD/t₁ nach (III) mit s = t₁. (5): (II) mit c = 0 und f = t: ln J(t) = K₀ − λ[m(t)/t + ∫_{t₀}^{t} m(s)/s² ds]. Wegen |m| ≤ D konvergiert das Integral absolut und m/t → 0; also ln J(t) → ln J_∞ = K₀ − λ∫_{t₀}^{∞} m/s² ds, und |ln J(t) − ln J_∞| = λ|m(t)/t − ∫_{t}^{∞} m/s² ds| ≤ 2λD/t. Die Schranken für J_∞ folgen aus (III). (6): ∫H dt = ln(a(t₂)/a(t₁)) = (1/3)[ln J(t₂) − ln J(t₁) − ln(t₂/t₁)] und (III). ∎

**Bemerkung zu 5 und 6.** H selbst konvergiert nicht gegen −1/(3t): J′/J muss nicht gegen null gehen (nur |J′| ≤ 2‖M₀‖‖C‖N² und J ≥ J₀e^(−Λ) sind bekannt). H kann beliebig oft das Vorzeichen wechseln; nur die Abschnitte mit H ≥ 0 werden nach (4) relativ immer kürzer, ln(t₂/t₁) ≤ 2λD/t₁ → 0.

## Satz 2 (wachsendes f allgemein)
Sei f′ ≥ 0. Dann liegt a³(t)·f(t) = λJ(t) für alle t im festen Band [λJ₀e^(−Λ), λJ₀e^(Λ)]. Folgen:
- f → ∞: a → 0, und a³f → λJ_∞ > 0 (wie Satz 1.5 mit 2λD/f(t) statt 2λD/t).
- f beschränkt: λJ₀e^(−Λ)/sup f ≤ a³ ≤ λJ₀e^(Λ)/f(t₀). a bleibt zwischen zwei positiven Konstanten; weder Kollaps noch unbeschränkte Expansion.

**Beweis.** (III). Für den Grenzwert bei f → ∞: nach (III) ist |ln J(t) − ln J(s)| ≤ 2λD/f(s) → 0, ln J ist eine Cauchy-Familie. ∎

## Satz 3 (nicht wachsendes f)
Sei f′ ≤ 0. Dann gilt für alle t ≥ t₀, solange die Lösung existiert:
1. |ln J(t) − ln J₀| ≤ 2λD·(2/f(t) − 1/f(t₀)).
2. Die Lösung existiert für alle t ≥ t₀ und J > 0.
3. a³(t) ≤ λ‖C‖N²/f(t).
Eine untere Schranke für a, die Expansion erzwingt, folgt daraus nicht.

**Beweis.** (1): (II) mit c = m₀: |ln J − ln J₀| ≤ λ·2D·[1/f(t) + ∫_{t₀}^{t} |f′|/f² ds] = 2λD[1/f(t) + 1/f(t) − 1/f(t₀)]. (2): Auf jedem endlichen Abschnitt [t₀, T] ist f ≥ f(T) > 0, also ist J nach (1) von null weg beschränkt; die rechte Seite der Gleichung ist dort glatt und u ist durch die Norm beschränkt, also lässt sich die Lösung fortsetzen. (3): J ≤ ‖C‖N². ∎

**Folge (Einteilung).** In der Familie a³ = λJ/f mit monotonem f gibt es unbeschränkte Expansion höchstens für fallendes f. Die Ablesung des Bestands (f = t) gehört zum Fall „a → 0“.

## Nach dem Gegenlesen (24.12.2026)
Zwei unabhängige Gegenleser (Modell-Instanzen, Claude Opus) haben den Text oben geprüft; einer hat (I) bis (III) erst selbst hergeleitet. Kein Mensch hat geprüft. Der Text oben bleibt stehen, hier stehen die Befunde.

**Fehler in den nummerierten Aussagen:** keiner (Sätze 1.1 bis 1.6, 2, 3.1 bis 3.3; Konstanten D = 2, Λ = 8λ im Lauf bestätigt). Stichproben: 60 und 30 Zufallssysteme, keine Schranke verletzt (höchstens 69 % ausgeschöpft).

**Zu stark formuliert, hiermit berichtigt:**
- *Bemerkung zu 5 und 6.* „H konvergiert nicht gegen −1/(3t)“ ist als Allaussage falsch: für [M₀, C] = 0 ist J konstant und H = −1/(3t) exakt. Richtig ist: aus Satz 1 folgt H ∼ −1/(3t) nicht, und im Allgemeinen gilt es nicht. Beispiel mit Beweis (Gegenleser): ein Qubit, M₀ = σ_x, C = σ_z, f = t, Bloch-Vektor (x, y, z). Dann J = z, J′ = 2y, y = r cos φ mit r² → 1 − J_∞² > 0 (falls J₀e^Λ < 1), und φ dreht mit der Rate 2g + O(1) → ∞. Also limsup H = +(2/3)√(1 − J_∞²)/J_∞ > 0 und liminf H = −(2/3)√(1 − J_∞²)/J_∞: H geht nicht einmal gegen null und wechselt unendlich oft das Vorzeichen. Numerisch (λ = 0,2): H zwischen −0,67 und +0,63 auf [10, 20], Amplitude fällt nicht.
- *„Abschnitte werden relativ immer kürzer“.* Bewiesen ist nur, dass die Schranke für ihre relative Länge gegen null geht.
- *Satz 1.5, „a fällt genau wie t^(−1/3)“.* Gemeint: a·t^(1/3) → (λJ_∞)^(1/3) > 0. a fällt nicht monoton.
- *Schlusssatz von Satz 3.* 3.1 gibt a³(t)/a³(t₀) ≥ y·e^(−Λ(2y−1)) mit y = f(t₀)/f(t). Für kleines Λ (unter 0,232) erzwingt das eine endliche, zeitweise Zunahme von a. Richtig ist: eine Schranke, die anhaltende oder unbeschränkte Expansion erzwingt, folgt nicht (die Schranke geht für f → 0 gegen 0). Im Lauf ist Λ = 8λ ≥ 57, dort erzwingt 3.1 nichts.
- *Zitate.* (II) steht in H646 nur mit c = m₀ (dort Punkt 3); die Fassung mit beliebigem c folgt wie oben in Klammern. (III) ab einem späteren s ist H646 Punkt 4 zusammen mit Zusatz Z1.

**Lücken, geschlossen:**
- *Voraussetzungen.* t₀ > 0, und f ist auf ganz [t₀, ∞) definiert, C¹ und positiv.
- *Satz 3.2.* Vollständig: sei T < ∞ das Ende der maximalen Lösung. Auf [t₀, T) ist f ≥ f(T) > 0, nach 3.1 also J ≥ J_* > 0, damit g ≤ f(t₀)/(λJ_*) und u′ beschränkt. u(t) hat einen Grenzwert u_T mit J(u_T) ≥ J_*, die Lösung ist fortsetzbar, Widerspruch. (Dasselbe Argument steht in H646 Punkt 4 für jedes f ∈ C¹, f > 0.)

**Schärfungen (nachträglich, von den Gegenlesern):**
- **S1 (Einteilung ohne Monotonie).** Aus 3.3 (a³ ≤ λ‖C‖N²/f, gilt für jedes f > 0): unbeschränkte Expansion verlangt inf f = 0. Fällt f nur gegen f_∞ > 0, bleibt a zwischen zwei positiven Konstanten. Dass f → 0 Expansion zulässt, zeigt [M₀, C] = 0 (J konstant, a → ∞); dass sie eintritt, ist nicht bewiesen.
- **S2 (wichtig für den Lauf).** Im Lauf ist λ = t₀⁴/J₀, also Λ = 1/(2J₀), und die triviale Schranke J ≤ ‖C‖N² = ½ gibt J/J₀ ≤ Λ < e^Λ. Die **oberen** Schranken in Satz 1.1 bis 1.3 sind im Lauf also schwächer als die triviale: a³/a³(t₀) ≤ t₀/(2J₀t), a < a(t₀) schon ab t > t₀/(2J₀), sup ln(a/a₀) ≤ ⅓ ln(1/(2J₀)). Dass a im Lauf nicht unbeschränkt wächst, folgt allein aus der Norm. Neu aus der Rückwirkung sind die **untere** Schranke (a³·t bleibt über einer positiven Konstante), der Grenzwert J_∞ > 0 mit der Rate 2λD/t und Satz 1.4.
- **S3.** Satz 1.4 braucht nur a(t₂) ≥ a(t₁), nicht H ≥ 0 auf dem ganzen Abschnitt: nach t₁·e^(2λD/t₁) erreicht a seinen Wert von t₁ nie wieder.
- **S4.** Absolute Länge: t₂ − t₁ ≤ t₁(e^(2λD/t₁) − 1) → 2λD.

**Berichtigung zu H646, Zusatz Z1** (`../j_ueber_startwert_h646/Beweis_H646.md`): dort steht „H → −1/(3t)“. Das ist nach dem Qubit-Beispiel falsch; richtig ist nur die Aussage über a und J_∞ und das Mittel (Satz 1.6). Das Urteil von H646 hängt nicht daran.
