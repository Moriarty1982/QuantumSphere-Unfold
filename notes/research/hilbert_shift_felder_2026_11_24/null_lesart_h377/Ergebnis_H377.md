# H377 · Folgt die Lesart β = η aus der Wandgleichung selbst? Ergebnis

02.12.2026. Vorab-Notiz: `Vorab_H377.md` (vor der Rechnung committet, 4dd0442). Hauptrechnung Wolfram (`k605_null_lesart.wl` →
`k605_out.txt`), Gegenprobe Python (`k605b_gegenprobe.py` → `k605b_out.txt`).

**Urteil: widerlegt.** Die Gleichung Γ₈ψ′ + m Gψ + Γ_a∂_aψ = 0 legt die Art des Flusses längs x₈ selbst fest, sobald man den Querimpuls p
mitnimmt: Der Fluss ist null genau dann, wenn Kern- und Richtungsrate zusammenfallen (beide ½m, Jordan-Block). Dort ist das Verhältnis der
Raten 1, also η = 0. Wo das Verhältnis 3 ist (η = ½ ln 3), ist der Fluss ein Schub; die Lesungen dort sind tanh η = ½ (Lorentz) oder
e^(−η) = 1/√3 (Hopf-Wert). In derselben Gleichung schließen sich β = η (Null-Lesart) und η = ½ ln 3 also aus. Die Lesart β = η bleibt eine
Setzung, und sie lässt sich nicht als Eigenschaft des x₈-Flusses an einer Stelle unterbringen.

## Befunde

| Teil | Befund |
|---|---|
| A Struktur | Γ_μ = L(e_μ), μ = 1…8, erfüllen {Γ_μ, Γ_ν} = −2δ (für 1…15 sind 42 von 120 Paaren verletzt). (Γ₈Γ_a)² = −1. J weder vertauscht noch antivertauscht mit Γ₈Γ_a (Vorab-Annahme falsch). Γ_a bildet den Kern ganz in die Richtungen ab (P_K Γ_a P_K = 0), und zwar genau auf span{e_a, e_{8+a}} (Rang 2). |
| B Fluss | N(p) = mΛ + i p Γ₈Γ_a zerfällt in einen Block Q_a = span{1, e₈, e_a, e_{8+a}} und den Rest (12 Richtungen, J = −1). Im Block: T² = (m² + p²)·1 mit T = N − m/2, Eigenwerte m/2 ± √(m² + p²) (je 2-fach). Im Rest: (N + m/2)² = p², Eigenwerte −m/2 ± p (je 6-fach). Mehrere Querrichtungen: p² → \|p\|² (p = (1,2,2,0,…): Kernpaar ½ ± √10). |
| B Null | T² = 0 nur bei p = ± i m, also in der Lorentz-Lesart (eine Querrichtung als Zeit) auf der Massenschale E² = k² + m²: Schwelle des Kontinuums, keine x₈-Bewegung. Dort Eigenwert ½ (4-fach, zwei Jordan-Blöcke der Größe 2), im Rest −½ ± i (Drehung). |
| B Rapidität | Mit s = √(1 + p²/m²) sind die Raten ½ ± s, η(s) = ½ ln\|(½ + s)/(½ − s)\|. η = ½ ln 3 genau bei s = 1 (p = 0) und s = ¼ (p² = −15/16 m²); dort T²/m² = 1 bzw. 1/16, also Schub. Am Null-Punkt s = 0: η = 0. |
| C Wandmoden | Kern-Nullmode quer flach (P_K Γ_a P_K = 0). Von den 14 Richtungen laufen je Querrichtung 12 mit Geschwindigkeit 1 (Γ_a auf dem Rest, Quadrat −1), zwei (e_a, e_{8+a}) koppeln an den Kern. |
| D Lesungen | Am Null-Punkt: η₀ = 0, tanh η₀ = 0, Spuranteil ½, Frobenius des Nilpotenten je Blockwurzel √2 (basisabhängig), \|p\|/m = 1. Keine im Korridor [0,549074; 0,549784]. |

Gegenprobe (Python, unabhängig, eigene Cayley–Dickson-Implementierung, numpy und sympy): alle Befunde bestätigt, ohne inhaltliche Abweichung. Zusätzlich ein Scan p² ∈ [−1,5; 3] (m = 1): p² < −1 Drehung, p² = −1 Null-Fluss, p² > −1 Schub; η = ½ ln 3 nur bei p² = 0 und −0,9375. Jordan-Struktur am Eigenwert ½: dim ker(N − ½) = 2, dim ker(N − ½)² = 4, also zwei 2×2-Blöcke. Restnormen ‖{J, Γ₈Γ_a}‖ = √48, ‖[J, Γ₈Γ_a]‖ = 4.

## Einordnung

1. **Die Art des Flusses ist in der Gleichung keine freie Lesart.** Mit Querimpuls ist der spurfreie Teil des x₈-Erzeugers im Block
   T = mJ + i p Γ₈Γ_a, und T² = m² + p² entscheidet. Reeller Querimpuls macht den Schub nur stärker; null wird der Fluss nur bei
   imaginärem p, also an der Schwelle E² = k² + m².
2. **Null heißt gleiche Raten.** Am Null-Punkt laufen Kern (3/2) und Richtungen (−½) im Block auf denselben Wert ½ zusammen. Die Zahl 3,
   aus der η = ½ ln 3 kommt, gibt es dort nicht mehr. Die Null-Lesart ist also nicht „die Rapidität der Stufe als Geschwindigkeit
   lesen“, sondern das Verschwinden der Stufe.
3. **Wo η = ½ ln 3 gilt, liest der Bestand einen Boost.** Bei p = 0 (reine Wand) und bei p² = −15/16 m² ist T² > 0. Die Lesungen des
   Bestands sind dort tanh η = ½ und e^(−η) = 1/√3 (H275 C1, C2). Die Lesart β = η muss also von außen auf einen Schub gelegt werden.
4. **Nachträglich bemerkt.** Der gemeinsame Wert ½ am Null-Punkt ist der Spektralversatz ½ aus H270 und die „Eingabe ½“ aus H288; als
   Geschwindigkeit gelesen gäbe er tanh ½ (H275 C5, −487σ). Und die Wandmoden der zwölf Rest-Richtungen laufen quer mit Lichtgeschwindigkeit:
   Das Wandbild ist quer null, längs x₈ aber ein Schub. Beides war nicht Teil der Kriterien.

## Hergeleitet, gesetzt, nachträglich

| Aussage | Status |
|---|---|
| Γ₈Γ_a koppelt den Kern nur an span{e_a, e_{8+a}}; T² = m² + p² im Block, (N + m/2)² = p² im Rest | **hergeleitet** (exakt, alle a) |
| Null-Fluss nur bei p = ± i m, dort Raten gleich (η = 0) | **hergeleitet** |
| η = ½ ln 3 nur bei T² > 0 (s = 1, s = ¼) | **hergeleitet** |
| β = η | **gesetzt**, unverändert; mit dem x₈-Fluss der Gleichung unvereinbar |
| Wert ½ am Null-Punkt = Spektralversatz H270; Querausbreitung mit Geschwindigkeit 1 | **nachträglich** |

## Folgen

- **Seed-Liste:** Zahl gleich (7 Zahlen, 2 Bits, 11 Setzungen). Kein Eintrag fällt weg; Z1 bleibt über das Zählpostulat gesetzt.
- Register v5.9.0 unverändert. OP1 offen.
- Der Strang „Wandbild für β_sym“ (H374–H377) hat damit keinen offenen Kandidaten mehr in der Wandgleichung: Die letzte Setzung β = η ist
  dort nicht unterzubringen. Empfehlung: Strang ruhen lassen, H377 mit der nächsten Runde (v5-r08) in den Companion.

## Werkzeuge und Grenzen

Wolfram für die exakte Struktur (Matrizen, symbolisch in m und p, Jordan-Form). Python als unabhängige Gegenprobe. Grenzen: Querimpuls nur
in den sieben oktonionischen Richtungen e₁…e₇ (die Clifford-Struktur gilt für μ = 1…8, nicht bis 15); die Masse konstant (Fluss im Bulk),
die Wand selbst nur über ihre Nullmoden (Teil C). Ein Lauf mit ortsabhängigem m und p ≠ 0 ändert die lokalen Erzeuger nicht.
