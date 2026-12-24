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
