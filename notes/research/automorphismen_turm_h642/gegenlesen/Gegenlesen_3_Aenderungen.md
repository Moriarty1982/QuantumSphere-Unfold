# Gegenlesen 3: Änderungen am Beweis v5-r159 (H642) nach den ersten zwei Lesern

Gegenleser: Modell-Instanz Claude Opus 5.6 (Subagent), 23.12.2026. Kein Mensch hat geprüft. Gegenstand: die Änderungen von
`beweis_v5_r159.tex` zwischen den Commits 59f0f51 und e6d17eb, jede im Zusammenhang der jetzigen Datei (seit e6d17eb unverändert),
mit den zitierten Aussagen aus v5-r155, v5-r157 und v5-r158.

## Urteil

**Alle acht Änderungen sind mathematisch richtig, und keine erzeugt eine neue Lücke oder einen Widerspruch (ERROR: keine, GAP:
keine).** Lemma v5-r159.5(c) gilt im letzten Satz auch für m = 3. Lemma v5-r159.8 gilt mit dem jetzigen Beweis für alle n ≥ 3; den
Fall n = 3 habe ich unten Schritt für Schritt neu hergeleitet, jedes benutzte Lemma steht für n = 3 zur Verfügung, und es gibt keinen
Zirkel. Teil (A) ist mit Lemma .8 allein für alle n ≥ 3 bewiesen, Lemma .10 ist dafür nicht nötig. Es bleiben drei Hinweise zum
Wortlaut (W1 bis W3), alle ohne logische Folge.

## Die Änderungen

| Nr. | Stelle | Was geändert | richtig | Bemerkung |
|---|---|---|---|---|
| 1 | „What is used“, Zitatliste | Definition von Σ_n und Beweis von Teil (6) des Theoremlets v5-r157.2 ergänzt, „only in (B) and (C)“ | ja | Antwort auf Leser 1, Nr. 3. Σ_n steht in (B) und (C), der Beweis von Teil (6) nur in (C). Siehe W2. |
| 2 | „What is used“, letzter Satz | wo F1 eingeht | ja | Antwort auf Leser 1, Nr. 2 und Leser 2, W1. F1 geht über 𝒜₃ = Im 𝕆 in .5(c) ein, von dort in .6 (e₁, e₂ ∈ 𝒜_n) und .8, also in jeden Fall des Satzes. Direkt benutzt wird F1 sonst nur in .9(a), (c). Siehe W3. |
| 3 | Lemma .5(c), Aussage | letzter Satz für m ≥ 3 statt m ≥ 4 | ja | Antwort auf Leser 1, Nr. 1 und Leser 2, B1. |
| 4 | Lemma .5(c), Beweis | Fall m = 3 ergänzt, m ≥ 4 wie bisher | ja | m = 3: nach F1 ist jedes Element von A₃ alternativ, also 𝒜₃ = Im 𝕆, ein Vektorraum; u′ = (0,1) = e₄ ist imaginär. m ≥ 4: (b) mit n = m − 1 ≥ 3, u′ = [0;1] + u′. |
| 5 | Lemma .7 | Halbsatz „g vertauscht mit der Konjugation (Lemma .4)“ | ja | Antwort auf Leser 1, Nr. 4. An dieser Stelle ist g schon als Automorphismus von A_n gezeigt, und Lemma .4 gilt für jedes k ≥ 0. Das ist genau die Voraussetzung von v5-r157.4(c). |
| 6 | Lemma .8, Titel, Voraussetzung und Begründung für u′, p + u′ ∈ 𝒜_n | n ≥ 3 statt n ≥ 4 | ja | Antwort auf Leser 1, Nr. 1 und Leser 2, B1. Neu hergeleitet, siehe unten. |
| 7 | Lemma .10, Titel, Bemerkung; Schritt 1 | „second proof“, Bemerkung zur Rolle; Begründung von Im 𝕆 = ⊕U_λ | ja | Schritt 1 antwortet auf Leser 1, Nr. 5 und Leser 2, W2: [p;1] = Σx_λ, εx_λ ∈ V_λ, Σεx_λ = Σx_λ, wegen der direkten Summe εx_λ = x_λ, also x_λ ∈ P₀ ∩ V_λ. Auch die Direktheit der U_λ folgt aus der der V_λ. Zur Bemerkung siehe W1. |
| 8 | Beweis von (A) | „By Lemma .8 (for n = 3 also by Lemma .10)“ | ja | .6 und .8 gelten für n ≥ 3, .7 für n ≥ 2. Der Induktionsanfang von (B) ist (A) mit n = 3 und bleibt gedeckt. |

Nicht aufgenommen, ohne Folge: Leser 1, Nr. 6 (Schritt 6 (i) entbehrlich) und Leser 2, W3 (doppelte Bezeichnungen A, B, e). Im ganzen
Text steht keine übrig gebliebene Einschränkung n ≥ 4, die den alten Lemmata .8 und .10 entspricht.

## Lemma .8 für n = 3, neu hergeleitet

Sei φ ein Automorphismus von A₄ mit φ(u) = u, u = (0,1) ∈ A₄.

1. **Verfügbarkeit.** v5-r158.3(A) ist für n ≥ 3 bewiesen (die Spur 2ⁿ ≥ 8 > 4 reicht), v5-r158.7 für k ≥ 1, v5-r157.3 für t ≥ 1,
   Lemma .4 für k ≥ 0, .5(a), (b) und .6 für n ≥ 3. Keines davon benutzt .8 oder .10.
2. **𝒞.** Nach .5(b) mit n = 3 ist 𝒞 = 𝒜₄ ∩ P = {[p;z] : p ∈ 𝒜₃ = Im 𝕆, z ∈ ℂ_u}. In .6 genügen e₁, e₂ ∈ 𝒜₃. Der zweite Teil von
   .6 gibt φ(𝒞) = 𝒞, φ(P) = P und φ(xw) = φ(x)w.
3. **Claim.** Sind p₁, p₂ unabhängig, z₁, z₂ ≠ 0 und [p₁;z₁] + [p₂;z₂] = [p₃;z₃], so ist eine Komponente links ungleich 0, also p₃ ≠ 0
   und die zugehörige Komponente von z₃ ungleich 0. Damit ist p₃ = αp₁ + γp₂, und (z₁ʲ, z₂ʲ) = z₃ʲ(α, γ) für j = 0, 1, auch wenn eine
   der Zahlen z₃ʲ null ist. Also z₁⁰z₂¹ − z₁¹z₂⁰ = 0, das ist der u-Koeffizient von z̄₁z₂.
4. **p ∈ Im 𝕆 ∖ ℝu′**, u′ = e₄ ∈ A₃. p + u′ ∈ 𝒜₃ gilt, weil 𝒜₃ ein Vektorraum ist. φ[p;1] = [p\*;z_p] und φ[u′;1] = [u′\*;z_{u′}] sind
   ungleich 0, ihre Summe φ[p + u′;1] liegt in 𝒞.
   *Unabhängig:* nach 3 ist z_p z̄_{u′} reell, also z_p ∈ ℝz_{u′}.
   *Abhängig:* p\* = λu′\*, λ ≠ 0, c = λz_p z_{u′}⁻¹. Dann φ[p;1] = [u′\*;z_{u′}c] = φ[u′;1]c = φ[u′;c], und weil φ injektiv ist,
   p = c₀u′ und 0 = c₁u′, ein Widerspruch zu p ∉ ℝu′.
5. **p ∈ ℝu′:** φ[p;1] ist ein reelles Vielfaches von φ[u′;1].
6. **Schluss.** Mit z₀ = z_{u′}/|z_{u′}| liegt φ[p;1] für jedes p ∈ Im 𝕆 in P₀z₀. Beide Räume haben die Dimension 7, φ ist injektiv,
   also φ(P₀) = P₀z₀. Benutzt ist nur F1, weder F2 noch die Struktur von G₂.

Für n ≥ 4 ist der Wortlaut unverändert, 𝒜_n ist dort kein Vektorraum, und p + u′ ∈ 𝒜_n kommt aus .5(b) eine Stufe tiefer. Das deckt
sich mit der eingefügten Klammer.

## Befunde

**ERROR:** keine.

**GAP:** keine.

**WORDING** (keine logische Folge):

- **W1 (Lemma .10, Bemerkung: „uses Theoremlet v5-r158.3 only through Lemma v5-r159.6“).** Als Aussage über Zitate richtig, aber
  schwächer als möglich. Lemma .10 setzt φ(u) = u voraus und benutzt von .6 nur φ(P) = P und φ(xw) = φ(x)w (für φ und τ). Diese zwei
  Aussagen folgen in .6 allein aus Lemma .4; v5-r158.3 steckt nur in „φ(u) = ±u“. Der zweite Beweis der Phase braucht
  v5-r158.3 also gar nicht. Vorschlag: „it does not use the set 𝒞 or Theoremlet v5-r158.3 (of Lemma v5-r159.6 it needs only the
  statements that follow from Lemma v5-r159.4)“. Zugleich könnte dort stehen, dass auch Lemma .9 nur für .10 gebraucht wird.
- **W2 („What is used“, Zitatliste).** (C) benutzt außer dem Beweis von Teil (6) auch die Definitionen von ⊗, O_v und g⊗1 aus
  v5-r155; sie stehen nicht in der Liste. Der Spektralsatz wird nur in .10 gebraucht, also nicht für den Satz.
- **W3 („What is used“, „F1 enters in three places“).** Gezählt sind offenbar .5(c), .9 und .10. In .10 geht F1 nur über .9 ein;
  direkte Stellen gibt es zwei. Vorschlag: „F1 is used directly in two places: Lemma .5(c) … and Lemma .9 (and through it in .10)“.

## Rechenprobe

Eigenes kleines Skript (nicht im Repo), eigene Verdopplung, ganze Zahlen exakt, Saat 15903, je 60 Proben, 0 Abweichungen: F1 auf A₃;
p + βu′ alternativ in A₃ (.5(c), m = 3); [p;z] + βu alternativ in A₄; dieselben Elemente, auch um β′u′ verschoben, alternativ in A₅
(.5(c), m = 4); Claim für n = 3: [p;z] + [q;w] mit unabhängigen p, q ist alternativ genau dann, wenn z und w reell abhängig sind.
Die Proben stützen die Herleitung, sie ersetzen sie nicht.

## Grenzen

Geprüft sind die geänderten Stellen und alles, was von ihnen abhängt. Die übrigen Teile von .10 (Schritte 2 bis 6) und die Beweise in
den Runden v5-r155, v5-r157 und v5-r158 wurden gelesen, aber nicht vollständig neu nachgerechnet.
