---
test: H633
blind: partial
not_blind: [Teil a (Identität x = γ/6), Zahlen der Lesart L1 (H102, H494), Koide-Punkt, Erwartung zu Teil d]
---
# Ergebnis H633 (k908): Woher kommt die Bindung von Φ_e an γ_M (H102)?

**Stand:** 22.12.2026. Vorab-Notiz `Vorab_H633_Bindung_Phi_e.md` (Commit eadd117, vor der Rechnung). Rechnung und Gegenprobe
Commit afda1f5. Wahl des Autors vom 22.12.2026.

## Urteil

**Nur umbenannt nach Wortlaut der Vorab-Regel** (a erfüllt; b nur mit E4; c nicht erfüllt, weil b nicht erfüllt ist; d für
kein Stück erfüllt). Die Relation H102 ist die Aussage „Versatz des Im-Sektors x = γ_M/6“, also ein Ersatz der Messzahl Z3
durch γ_M. Mit dem Zählwert passt sie an keiner Größe des Modells innerhalb 2σ, und keines ihrer vier Stücke ist im Bestand
hergeleitet. Die Bindung bleibt gesetzte Relation (P8).

## Zahlen

**a (erfüllt, nicht blind).** Φ_e = 3θ_e = π/4 − γ/2 ⇔ θ_e = π/12 − γ/6 exakt (sympy und Wolfram, Rest 0).
γ_Z = 0,2375329580 gibt x = 0,0395888263 und m_τ = 1777,134 MeV (+2,27σ); γ_W = 0,2374758275 (E4, ½ ln 3) gibt
x = 0,0395793046 und m_τ = 1776,997 MeV (+0,75σ). Z3 = 0,0395773407 entspricht γ* = 0,2374640.

**b (nicht erfüllt).** Größe am Datenpunkt je Lesart, Zug gegen x_γ mit dem größeren σ:

| Lesart | Größe | σ maßgeblich | z (Zählwert) | z (½ ln 3) |
|---|---|---|---|---|
| L1 ungestörte Form, r² frei | 0,0395746259 | 6,3·10⁻⁶ | −2,27 | −0,75 |
| L2 ungestörte Form, K = ⅔ | 0,0395773407 | 1,6·10⁻⁶ | −7,18 | −1,23 |
| L3 Phase des Kerns C | 0,0412295620 | 6,3·10⁻⁶ | +261 | +263 |
| L4 Phase der vollen Matrix M | 0,0395746259 | 6,3·10⁻⁶ | −2,27 | −0,75 |

Mit dem Zählwert liegt keine Lesart innerhalb |z| ≤ 2. Mit γ_W liegen L1, L2 und L4 innerhalb; das zählt nach der Vorab-Regel
nicht (E4 ist nicht registriert und verletzt die Zählgleichung um 4,7·10⁻⁴). L2 gegen γ_W hängt an der Wahl von σ_φ: mit
1,6·10⁻⁶ −1,23, mit 7,8·10⁻⁷ −2,52.

**c (nicht erfüllt, weil b nicht erfüllt).** Nullmodell: p = 0,00475, die Größen decken 0,5 % des Intervalls; die Kontrolle
wäre entscheidbar gewesen.

**d (für kein Stück erfüllt; Fundstellen in `k908_bestand.txt`).**
- d1, Faktor ⅓: gesetzt. Das Ladungsverhältnis 3 : 1 ist hergeleitet (H247), „Kopien = Generationen“ und die Auslese nicht.
- d2, Faktor ½: gesetzt. CT-001 gibt die ½ nur unter einer neuen Annahme bzw. unter GUARD-CT001-SEKTORNORM; der
  Spinor-Halbwinkel aus H247 ist nicht nachweislich dieselbe Größe.
- d3, γ_M als Winkel: fehlt. CT-001 Z. 161: „γ_M als Winkel eingeordnet, nicht hergeleitet“.
- d4, Vorzeichen und Baumwert π/4: gesetzt (H386, r14, Seed-Liste Z2).

**e (rückwärts bestimmt, kein Kriterium).** Die Daten verlangen f* = 0,166607 ± 0,000026 (L1/L4) bzw. 0,166618 ± 0,000007
(L2) statt ⅙ = 0,166667, also γ* = 0,237448 ± 0,000038 bzw. 0,237464 ± 0,000010. L3 verlangt f* = 0,17357.

## Was das heißt

- H102 und Z3 sind keine zwei unabhängigen Eingaben: H102 behauptet Z3 = γ_M/6. Mit dem Zählwert liegt diese Behauptung
  7,2σ (σ_φ = 1,6·10⁻⁶) neben Z3 der Form mit K = ⅔ und 2,27σ neben der freien Form.
- Am Kern C ist die Relation ausgeschlossen (über 260σ). Wenn sie gilt, dann an der vollen Matrix bzw. der ungestörten Form.
- Der Wandwert ½ ln 3 passt an L1, L2 und L4 (0,75σ bis 1,2σ). Das ist dieselbe Beobachtung wie in H494 und H632, hier als
  Aussage über den Versatz: Z3 ≈ γ_L(½ ln 3)·γ_T/6 auf 2,0·10⁻⁶. Nachträglich gesehen, kein Befund.
- Es fehlt genau ein Stück, das kein Test bisher liefert: ein Grund, dass die Zählgröße γ_M im Im-Sektor als Winkel wirkt (d3).

## Hergeleitet, gesetzt, nachträglich

- **Hergeleitet (exakt):** die Umschreibung x = γ/6 und die Gleichheit L4 = L1.
- **Gesetzt:** die Relation selbst (P8), die Stücke d1, d2, d4, die Zählregel (S2), die Brannen-Form.
- **Rückwärts bestimmt:** f* und γ* aus Teil e.
- **Nachträglich:** Z3 ≈ γ_W/6; die Abhängigkeit des L2-Zugs von σ_φ.

## Mängel der Vorab-Notiz

- L4 ist per Konstruktion gleich L1 (die Eigenwerte von M sind an die gemessenen Massen angepasst, P fällt heraus). Es gibt
  drei verschiedene Größen und sechs Vergleiche, nicht acht.
- L1 gegen γ_Z ist der bekannte m_τ-Zug aus H102 in anderer Größe (z = ∓2,27), also nicht blind.
- „Das größere σ“ entscheidet bei L2 gegen γ_W mit; die zwei σ_φ aus H494 hätten vorab auf einen Wert festgelegt werden müssen.
- Lehre: vor der Wahl von Lesarten prüfen, ob zwei davon durch die Anpassung an die Daten zusammenfallen.

## Prüfungen und Grenzen

Python `k908_test_h633.py` (Ausgabe `k908_out.txt`): a PASS, b FAIL, c FAIL. Wolfram-Gegenprobe `k908b_gegenprobe.wl`
(`k908b_out.txt`, von Hand aus der Dienstantwort übernommen; ein erster Lauf mit einem FindRoot-Fehler wurde korrigiert und ist
dort vermerkt): Identität, Wurzel der Zählgleichung, γ_Z, γ_W, m_τ, L1 bis L4 mit σ, alle Züge, Teil e. 42 Werte in
`vergleich.json`, größte relative Abweichung 2,0·10⁻¹⁰ bei den 29 eng verglichenen Werten. Nicht in Wolfram: p aus Teil c, die
Varianten L2b/L2c, Teil d. Teil d ist eine gezielte Suche, keine Volldurchsicht. Messwerte wie in k525/k527, nicht neu am
Original geprüft. β_Z ist als Bestandswert übernommen.

## Seed-Liste

Zahl gleich: 6 Zahlen, 1 Bit, 8 Setzungen. Z3 bleibt Messzahl, P8 bleibt ungezählte gesetzte Relation. Register v5.16.0
unverändert, OP1–OP5 offen.

## Mögliche Folgetests

- d3 direkt: wirkt γ_M (oder die Tiefe an der Wand) im Im-Sektor als Drehwinkel des Kerns, etwa über den Fluss von G?
- Z3 ≈ γ_W/6 als eigene Vorab-Behauptung mit Zufallskontrolle prüfen.
- JUNO-Vorhersage für R vorab festschreiben (aus H630/H631).
