# Ergebnis H608 (k881): Bestandsgrund für λ = ¼ (t = ½, Rapidität ½ ln 3)

Datum: 15.12.2026 · Vorab: Vorab_H608_Lambda_Viertel_Grund.md (Commit e238bfb6, vor der Rechnung) · Modell: Claude Opus 5.5 (Cloud-Thread), Denktiefe nicht dokumentiert.

## Urteil
**Nur umbenannt (nach Wortlaut der Vorab-Regel; a erfüllt, b1, b2 und c nicht erfüllt).**

λ = ¼ hat eine saubere Fassung: es ist das Einheitsgewicht des Kompensator-Projektors. Das Gewicht 1 steht aber in Einheiten der Frequenz |k| und ist damit dieselbe gesetzte Rate wie in H606. Kein Bestandssatz legt es fest.

## Befunde
**a (nicht blind, exakt, zwei Werkzeuge):**
- a1: K F = J_B F̄ ist eine reell-lineare Involution und P = ½(1 + K) ein Projektor vom Rang 16 auf ℝ³². Es gilt λ‖F − KF‖² = 4λ‖(1 − P)F‖². Der Projektor-Abstand mit Gewicht 1 ist genau λ = ¼ (Python, Wolfram W1).
- a2: Bei λ = ¼ und θ = π/2 hat die Achse e₁ das charakteristische Polynom x³²(x² + 2)¹⁶. Frequenz 0 ist ein Jordan-Punkt (dim Kern A = 16, dim Kern A² = 32, Wolfram W2). Für λ ≤ ¼ ist jede Richtung bis π/2 stabil, für λ = 0,26 liegt der Rand bei arcsin(1/1,04) (wie H605).
- a3: Bei λ = ¼ reicht der C-Rand bis θ = 0, also an den J_B-Deckel, und der J_B-Rand liegt am C-Deckel (θ = π/2). Das folgt aus C16 = −J_B(π/2) (H604) und ist keine eigene Bedingung.

**b1 (gemeinsame Strafe J_B + C16, blind): nicht erfüllt.** Für λ = ⅛ und λ = 1 ist alles stabil. Für ¼, ⅜ und ½ ist die Stelle schon bei kleinem θ instabil, und kein λ hat einen Jordan-Block bei einem Bestandswinkel. λ = ¼ ist nicht ausgezeichnet, es liegt mitten im Instabilitätsfenster.

**b2 (Projektor-Strafe mit Gewicht 1 in der Bestands-Energie, blind): nicht erfüllt.** Mit W = H_S = R8·G (Eigenwerte ½ und 3/2, vertauscht mit J_B) und zur Kontrolle W = |G| ist alles bis π/2 stabil. Der Rand liegt nicht bei π/2 und trifft keinen Bestandswinkel.

**c: nicht erfüllt.** Keine Fundstelle setzt den Kompensator als Projektor-Abstand ‖(1 − P)F‖² mit Gewicht 1 in Einheiten der Feldfrequenz. Der Bestand straft nur 𝓗_C mit freiem λ_H (H387, H600 c2).

**Nachtrag k881c (nachträglich, ohne Vorab-Kriterium, kein Befund):** Die gemeinsame Strafe ist genau in einem Fenster λ₋ < λ < λ₊ instabil.
- Bei θ = 0 und θ = π/2 auf der Achse e₁ gilt λ± = (√3 ± 1)/4 = 0,1830 und 0,6830 (Wolfram W3, exakt aus der Diskriminante von x⁴ + (2 + 16λ²)x² + 64λ⁴ − 32λ² + 1).
- In allen zehn gerechneten Fällen ist λ₋λ₊ = ⅛. Das Fenster ist also symmetrisch unter λ ↦ 1/(8λ), sein geometrisches Mittel ist 1/(2√2), nicht ¼.

## Was hergeleitet, gesetzt, nachträglich ist
- Hergeleitet: a1–a3 (Identitäten).
- Gesetzt bleiben: „Kompensator als Strafe auf das Feld“ (H600), die Stärke λ bzw. das Gewicht 1 in Einheiten von |k|, das Wörterbuch t = μ/|k| (H607), der Winkel der Stelle, das T-Vorzeichen (H77 Lesart B) und u² = 0.
- Nachträglich: das Fenster der gemeinsamen Strafe (k881c).
- Nichts ist rückwärts bestimmt.

## Seed-Liste
Gleich (6 Zahlen, 1 Bit, 8 Setzungen). β_sym bleibt Zählpostulat, ½ ln 3 Alternativlesart, Register v5.14.0 unverändert, OP1–OP5 offen.

## Rechnung
- Python k881_test_h608.py: 5 PASS (Vorbedingung, a1, a2, a2′, a3), 2 FAIL (b1, b2). Die FAILs sind die erwarteten negativen Befunde, keine Rundungsschwellen.
- Wolfram W1–W3 bestätigen a1, a2 und die Fenstergrenzen.

## Möglicher Folgetest
Ein Bestandsgrund dafür, die Strafe in Einheiten der Frequenz zu messen. Der Faktor 1 ist dann λ = ¼, der Faktor 2 ist λ = ½. Die Frage gilt für H606 und H608 gleich. Ein Kandidat ist die Energie H_S der Bestandszeit Z1 gegen die Feldzeit Z2 (H599).
