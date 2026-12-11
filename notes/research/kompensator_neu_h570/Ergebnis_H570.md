# H570 (k840) · Trägt der neu entworfene Heisenberg-Kompensator? Ergebnis

11.12.2026. Vorab `Vorab_H570.md` (Commit 7dd8a244, vor der Rechnung). Entwurf `Entwurf_Kompensator_neu.md`. Hauptrechnung k840 (Python,
`k840_test_h570.py` → `k840_out.txt`), Gegenprobe k840b (Wolfram exakt über den Evaluator, `k840b_gegenprobe.wl` → `k840b_out.txt`).
Hypothese, Kriterium, Rechnung und Urteil: Claude Fable 5.2. Python und Wolfram stimmen überein. Qiskit nicht eingesetzt (keine Schaltung).
Teil A und B waren nicht blind (Erwartung in der Vorab-Notiz, eingetroffen), Teil C blind.

**Urteil nach Vorab-Regel: trägt teilweise.** Der Entwurf vereinheitlicht die Definition und nimmt drei gesetzte Stücke aus H387 heraus
(Kanalwahl, λ_H > 0, α₀ > g). Er leitet Z2 nicht her: an ihre Stelle tritt die Setzung D2 (Abschluss-Sektor = Strahl des Zustands).
Der Abschluss trifft den Seed jenseits des Massen-Kerns nicht; in der Datenlage (N) sind die Kernwörter nicht geschlossen.
Seed-Liste: **gleich** (6 Zahlen, 1 Bit, 8 Setzungen).

## Teil A · ein Objekt, Abschluss auf dem Kern (exakt, nicht blind)
- 𝒦 = {1, J_B, X = R8·C, J_L} ist eine Klein-Gruppe. Die Charakter-Projektoren haben die Ränge 1, 1, 7, 7. Es gilt
  ½(1 + J_B) = e₊₊ + e₊₋, ½(1 + X) = e₊₊ + e₋₋, ½(1 + J_L) = e₊₊ + e₋₊. Die Mittelung ¼(1 + J_B + X + J_L) ist e₊₊, der Projektor
  auf den 45°-Strahl des Kerns.
- Defekt = Kommutatorquadrat, |ψ|⁴ − ⟨ψ, gψ⟩² = ½‖[g, P_ψ]‖². Auf dem Kern: J_B und X geben cos² 2θ, J_L gibt 0. Für 1000 zufällige
  Gewichte a ≥ 0 liegt das Minimum bei ±45° (956 Fälle) oder die Kurve ist flach (44 Fälle mit a_B = a_X = 0); nie ein Maximum, nie negativ.
- Fluss: J_L ist fest. Der Kernblock von J_B,t ist die Spiegelung {{sin 3t, cos 3t}, {cos 3t, −sin 3t}}; bei t = 2π/3 und 4π/3 liegt der
  Fixstrahl wieder bei 45°. Auf den Richtungen verschiebt sich die Abschlussphase (36,4° bei t = 0,3; 75° bei t = 2π/3).
- Kontrollen: Mit C allein statt J_B liegt der Abschluss bei 0°/90° (Defekt sin² 2θ). Mit P̂ = ganzer Kern ist [g, P̂] = 0 für alle g,
  die Abschlussgleichung also leer.

## Teil B · Generationsfelder aus H293 (Erwartung notiert, nicht blind)
- d_k(δ) = cos²(2δ + 2πk/3), unabhängig von Richtung und Lage. 16·Π d_k = cos² 6δ = Rest² der Prüfgleichung, in (N) und (G) auf 5·10⁻¹⁵,
  in Wolfram exakt. Am Im-Baum δ = π/12 ist genau ein Feld geschlossen (Defekte ¾, ¾, 0), am Re-Baum π/6 keines (¼, 1, ¼), bei π/4
  ebenfalls genau eines.
- Zwischenlagen: Der Rest der Prüfgleichung ist |sin 2χ|, das Produkt der Defekte bleibt 0. Die Gleichheit gilt nur in den reinen Lagen.
  Sie ist die Dreifachwinkel-Formel cos 3x = 4 cos x cos(x − 120°) cos(x + 120°), keine gemeinsame Struktur: der Abschluss sieht die Lage nicht.

## Teil C · Seed jenseits des Massen-Kerns (blind)
- **C1 Kernwörter** (9, 54, 405, 486, 1458 Wörter für Grad 2 bis 6):
  - (N), Baum und gemessene Phase: Wörter mit Kernanteil gibt es nur in geradem Grad, alle liegen ganz im Kern, bei 0° (Grad 2: 3,
    Grad 4: 105, Grad 6: 318) und bei 60° und 120° (Grad 6: je 24). **Keines bei ±45°.**
  - (G), Baum: ungerade Grade bei 45° und 135° (Grad 3: 12 von 12, Grad 5: 120 von 120), gerade Grade bei 0°. Allgemein ist der
    Kernwinkel −3δ (Wolfram: tan = −tan 3δ); bei der gemessenen Phase 38,197° und 141,803°, also 3φ neben 45°.
  - Der Abschluss der Kernwörter wählt damit die Lage (G), gegen die Daten. Dasselbe Bild wie beim Abschluss F1 in H298 und H416.
- **C2 gemeinsamer Abschluss:** Mit einem gemeinsamen t ist die Summe der drei Defekte für jedes δ und t gleich 3/2. Kopienweise
  (t_k = t₀ − 4πk/3) ist sie exakt 3 cos²(2δ − t₀), also für jedes δ durch ein t₀ zu null zu machen; das wählt keine Phase.
- **C3 Katalog:** Der Bestand gibt für P̂_{C₇} nur P̂² = P̂, (1 − P̂)Ψ = 0 und Tr(𝓜₁₆ P̂) ≡ 0 (mod HC) an (v470/10 Z. 1958–1966,
  2049–2055), keinen Rang. `thm:hc-spectral-projector` nennt das Bild von C den Singulett ℂ (Kern-Projektor-Lesart). D2 wird weder
  gestützt noch ausgeschlossen.

## Nachträglich (kein Befund)
Verlangt man in C2 zusätzlich, dass der Kern gegen denselben mitgeführten Kompensator bei ±45° der festen Ablesung liegt (D3), dann folgt
aus dem Kernblock t₀ ∈ (π/3)ℤ und daraus δ = π/12 + n·π/6. Das ist die Lösungsmenge der Prüfgleichung aus H293 und die bekannte Beziehung
„Kernphase = 3δ“ (H290, H295) in neuer Form. Bei der gemessenen Phase läge der Kern um 3φ = 6,80° neben 45°; K = ⅔ gilt aber gemessen
für die tatsächliche Phase. Als Herleitung von Z2 aus der Baumphase taugt das deshalb nicht.

## Hergeleitet / gesetzt / nachträglich
| Aussage | Status |
|---|---|
| Frame-Kompensator, rechter Frame-Kompensator, Kern-Projektor, HC-Projektor der Wand = Summen der vier Charakter-Projektoren von 𝒦; Mittelung = Projektor auf den 45°-Strahl | hergeleitet (exakt; Kern davon schon H389) |
| Abschlussdefekt als Normquadrat: auf dem Kern cos² 2θ, Minimum ±45° für jede nichtnegative Kanalmischung außer reinem J_L | hergeleitet (exakt) |
| λ_H > 0, α₀ > g und die Kanalwahl J_B gegen J_L werden nicht gebraucht | hergeleitet, unter D1–D3 |
| D1 zweiseitiger Frame-Tausch, D2 Sektor = Strahl des Zustands, D3 ein C | **gesetzt** |
| Z2 (K = ⅔) | umgeschrieben auf D2 (+ D3); nicht hergeleitet |
| Rest² der Prüfgleichung = 16 × Produkt der Feld-Defekte in den reinen Lagen | Dreifachwinkel-Formel, keine Struktur |
| Kernwörter: (N) bei 0°, 60°, 120°; (G) bei −3δ | hergeleitet (blind) |
| Kopplung Kern-45° ⇔ δ = π/12 + nπ/6 über mitgeführten Kompensator | nachträglich, bekannte Beziehung |

## Bilanz zur offenen Voraussetzung (Z2, seit H386)
Wert ⅔ (vor H386) → Vorzeichen β (H386) → Kanal, λ_H, α₀ (H387) → Kanal in der Klein-Gruppe (H389) → keine stetige Symmetrie (H390) →
Vorzeichen 2a − b (H392) → **Sektor = Strahl des Zustands (H570)**. Das ist die siebte Fassung desselben Bits. Gegenüber H387 sind zwei
Zusatzeingaben (λ_H, α₀) und die Kanalwahl entfallen; das Bit selbst bleibt. In Worten: Z2 sagt, dass der Kern-Zustand den Frame-Tausch
nicht spontan bricht (er ist Eigenzustand von J_B), und D2 ist genau diese Aussage als Abschlussbedingung.

## Folgen
- **Seed-Liste:** Zahl gleich. Z2-Zeile ergänzt.
- **Namen für neue Texte:** „Heisenberg-Kompensator“ für die Mittelung E_𝒦 über die Klein-Gruppe; „Frame-Kompensator“ (links, rechts) und
  „Kern-Projektor“ für die Teilsummen. Bestehende Runden bleiben (append-only).
- **OP1, Wandkette, H543:** nicht berührt.
- **Mögliche Folgetests (Entscheidung des Autors):** (1) D2 aus der Messungs-Lesart des HC (r70, H359) begründen: Ist „Sektor = Strahl“
  die Aussage, dass die nicht selektive Messung längs der HC-Achse den Zustand nicht ändert? (2) Die 60°/120°-Kernwörter der Lage (N) ab
  Grad 6 gegen die Kopien-ℤ₃ prüfen. (3) Entwurf als Runde in den Companion (mit Namensregelung), ohne weiteren Test.

## Nachtrag k840c (Erkundung, Idee des Autors vom 11.12.2026: zwei Kreise gegeneinander verschieben)
Idee: Die Kernwörter der Lage (N) (Marken bei 0°, 60°, 120°) und die Abschlussstrahlen des Kompensators (±45°) sind zwei Kreise, die man
gegeneinander drehen kann, bis sie sich decken. Gedreht wird mit dem Fluss (Kompensator J_B,t₀; Kernstrahl bei 45° − 3t₀/2).
`k840c_nachtrag.py` → `k840c_out.txt`, 414 Kernwörter (Grad 2, 4, 6), ohne Vorab-Notiz, nicht blind (aus dem Kernblock in k840b absehbar).
- t₀ = 30° (mod 60°): 366 von 414 Kernwörtern geschlossen (alle bei 0°). t₀ = 10° bzw. 50° (mod 60°): je 24 (die Wörter bei 60° und 120°).
  Mit einer Verschiebung decken sich die Kreise also zu 88 %, vollständig erst mit drei Stellungen im Abstand von 20° in t₀.
- Am Baum sind bei t₀ = 30° die drei Generationsfelder kopienweise maximal offen (Summe der Defekte 3), bei t₀ = 120° geschlossen
  (Summe 0), und dort ist kein Kernwort geschlossen. Felder und Kernwörter stehen genau um 30° in t₀, also um 45° im Kern, gegeneinander:
  das ist die Viertelphase, die C und J_B vertauscht (H379, H416, H484).
- Gesetzt wäre bei dieser Lesart die Verschiebung selbst (Viertelphase zwischen Feld-Kreis und Wort-Kreis, dazu die drei 20°-Stellungen).
  Kein Urteil; möglicher Test mit Vorab-Notiz: Sind die drei Stellungen die Kopien-ℤ₃, und ist die Viertelphase im Bestand festgelegt?
