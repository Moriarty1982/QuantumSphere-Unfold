# Ergebnis H609 (k882): Die Strafe als Koch-Flocke ausgedrückt

Datum: 15.12.2026 · Vorab: `Vorab_H609_Koch_Flocke_Strafe.md` (Commit a3f7b3f7, vor der Rechnung) · Idee des Autors: „versuche es als koch flake auszudrücken“ · Modell: Claude Opus 5.5 (Cloud-Thread).

**Nur umbenannt (nach Wortlaut der Vorab-Regel; a erfüllt, b1, b2 und c nicht erfüllt).**

## Der Ausdruck als Koch-Flocke (Teil a, exakt, nicht blind)
- **a1:** Bei λ = ¼ (|k| = 1) haben die ℂ-linearen Zweige die Energien 3/2 und −½; das Verhältnis (1 − 2λ)/(1 + 2λ) ist 1/3, der Skalenfaktor der Koch-Kurve. λ = ¼ = 1/N mit N = 4 Koch-Kopien. Die Rapidität des Punkts ist ½ ln 3 = ln 2/D_Koch mit D_Koch = log 4/log 3 (Identität, Wolfram W2 = 0). Mit λ = 1/N ist r = (N − 2)/(N + 2); N = 4 ist die einzige ganze Zahl mit r = 1/(N − 1) (sympy und Wolfram W3). In diesem Bild ist der Vollstabilitätspunkt λ = ¼ der „Koch-Punkt“ der Strafe: vier gleiche Gewichte, Zweige im Verhältnis 1 : 3.
- **a2:** Der Koch-Winkel π/3 als J_B-Rand verlangt λ = 1/(2√3) = 0,288675 (t = 1/√3 = tan 30°, Rapidität ½ ln(2 + √3) = 0,658479); als C-Rand (π/2 − J_B-Rand, H604) verlangt er λ = ½, also den Punkt aus H606.
- **a3:** Koch-Wachstum 4/3 je Stufe auf λ (λ_n = ¼·(4/3)^n) erreicht λ = ½ erst bei n = 2,409421, also nicht.
- **a4:** Auf den Achsen e₁…e₇ ist das Frequenzquadrat 1 ± 4λ sin θ; Verhältnis 3 ⇔ λ sin θ = ⅛. Bei λ = ¼ liegt das bei θ = π/6 (Frequenzquadrate ½ und 3/2, Wolfram W7: (1 + 2x²)(3 + 2x²)/4), bei λ = ½ bei θ = arcsin ¼ = 0,252680. Jeder Bestandswinkel wählt so sein eigenes λ.
- **a5:** H_S = R8·G hat ½ vierzehnfach und 3/2 zweifach; die Zweige in Z2 haben 16 : 16 (je 32 reelle Dimensionen). Die Zahlen 3/2 und ½ stimmen bei λ = ¼ überein, die Vielfachheiten nicht: kein Wörterbuch Zweig ↔ H_S-Eigenraum.
- **a6:** Alle Bestandsoperatoren sind linear; ein Funktionensystem linearer Ähnlichkeiten hat nur {0} als Attraktor. Eine Koch-Kurve braucht Verschiebungen, die der Bestand nicht liefert.

## Teil b (blind, 64-dim, Feldzeit Z2)
- **b1 nicht erfüllt:** Bei λ = ¼, θ = π/6 haben die sieben Achsen das Verhältnis 3 genau, die 20 Zufallsrichtungen nicht (Minimum 2,371199, Abweichung bis 0,63). Die Kontrollen (⅛, π/2), (1/(2√3), arcsin(√3/4)), (½, arcsin ¼) geben dieselben Zahlen (Minimum 2,371199, Achsen 3); die Koch-Bedingung ist nur eine Bedingung an λ sin θ und nur auf den Achsen.
- **b2 nicht erfüllt:** Bei λ = ¼ hat weder die J_B- noch die C16-Strafe bei θ = π/3 oder 2π/3 einen Jordan-Block (0 von 27 Richtungen); bei λ = ½ hat die C16-Strafe dort Jordan-Blöcke auf den sieben Achsen (Frequenz 0, 16/32) – das ist der C-Rand aus a2 (H604/H605), nicht λ = ¼; bei λ = ⅛ nichts.

## Teil c
Nicht erfüllt. Keine Bestandsstelle führt eine Koch- oder Moran-Struktur mit vier Kopien auf Skala 1/3. Die Moran-Erkundung (op1_moran_geometry_2026_11_17) liest die Zählgleichung als Fraktal mit zwei Kopien je SU(2)-Skala (Dimension γ_L), H397 hat vier Kopien mit 2 + 2-Teilung (D4), aber ohne Skalenfaktor.

## Hergeleitet / gesetzt / nachträglich
- Hergeleitet (exakt, zwei Werkzeuge): das Koch-Wörterbuch a1–a4, die Vielfachheiten a5.
- Gesetzt bleiben: „Kompensator als Strafe auf das Feld“ (H600), die Stärke λ in Einheiten von |k|, der Winkel der Stelle, das T-Vorzeichen (H77 Lesart B), u² = 0. Die Koch-Lesart selbst (Gewicht = 1/N, Zweigverhältnis = Skalenfaktor) ist eine Setzung.
- Nachträglich, kein Befund: die vollen Spektren in b1 hängen offenbar nur von λ sin θ ab (gleiche Zahlen in allen vier Paaren mit λ sin θ = ⅛); bei λ = ¼, θ = π/6 sind die Achsen-Frequenzquadrate genau das H_S-Spektrum ½, 3/2. Auch die gemeinsame Strafe aus H608 hat λ₋λ₊ = ⅛.

## Bilanz
Die Koch-Flocke sammelt die bekannten Zahlen des Punkts λ = ¼ (Gewicht ¼, Verhältnis 3, ½ ln 3) unter einem Bild, legt λ/|k| aber nicht fest: ohne die gesetzte Rate in Einheiten von |k| hat das Verhältnis 3 keinen Bestandsgrund, und der Bestand hat keine selbstähnliche Struktur mit Skala 1/3. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), β_sym bleibt Zählpostulat, ½ ln 3 Alternativlesart, Register v5.14.0 unverändert, OP1–OP5 offen. Python 10 PASS, 2 FAIL (b1, b2), Wolfram W1–W7.

Möglicher Folgetest: Gibt es im Bestand eine Abbildung, die die Strafe auf die Achsen e₁…e₇ beschränkt (dort gilt die Koch-Bedingung λ sin θ = ⅛ exakt), etwa über die sieben Fano-Richtungen der Kopien?

## Nachtrag 15.12.2026: Berichtigung zu Kriterium c
Der Satz, im Bestand gebe es keine selbstähnliche bzw. fraktale Struktur, war zu weit gefasst. Der Bestand enthält Julia-Mengen (k249, `op5_pairing_readout_2026_11_18/Julia_Frames.md`, v470/14–15 `prop:holographic-julia-boundary-principle`) und die selbstähnliche Kaskade `thm:fractal`, beide als Randauslese bzw. Diagnose, nicht als Zählregel. Kriterium c bleibt in der Sache nicht erfüllt, das Urteil bleibt. Siehe H611 (`notes/research/julia_dimension_zaehlung_h611/`). Hinweis des Autors.
