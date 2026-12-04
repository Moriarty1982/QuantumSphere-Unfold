# H432 · Legt ein Re-Sektor-Wörterbuch den Zweig B2 fest? Vorab

04.12.2026, vor der Rechnung festgeschrieben. Auftrag: Marc wählt auf der Entscheidungskarte „Re-Sektor-Wörterbuch (H432)“ (Weggabel nach H431).
Hypothese, Kriterium und Urteil schreibt das starke Modell, Rechnung und Gegenprobe das kleine. Nummern H432, k662 (gegen `origin/main` und
offene Zweige geprüft).

## Vorwissen geprüft
- **H431:** B2 ist die gemeinsame Umkehr von s_b, Ortsreihenfolge im Re-Sektor und Z₃-Klasse. Gemischte Paare verfehlen die Winkel. Die Lage Z01
  verlangt den Halbwinkel, also eine Phase +δ_ν/2 der Neutrino-Kopien. Faktor und Vorzeichen stehen nicht im Bestand und wurden nur abgetastet.
  N̂ ist ein Zirkulant plus eine Drehung φ(δ_ν) ~ √x, deren Drehsinn s_b ist.
- **H430:** Für den Im-Sektor legen T ↔ g, Elektron auf der g-festen Richtung (H174/H300), die Bahn τ = ψ∘g und S8 die Klasse von δ_e fest.
- **H325 Teil A:** Der Fluss S(θ) = exp(θG) aus dem reellen Feld erreicht den Im-Baum bei θ = ±π/6 (δ = ±π/12) und den Re-Baum bei θ = ±π/3
  (δ = ±π/6), beide beim selben Vorzeichen von θ. **H247:** Brannen-Phase δ = θ/2 (Halbwinkel). **H427:** Der Kettenbaum ist der Zustand, den der
  Fluss vorwärts in der Zeit erreicht.
- **H173:** N̂ = {{1, b, c}, {b, 1, −b}, {c, −b, 1}}, c = −√2 sin(δ_ν + π/6), nur b² festgelegt. Re-Baum δ_ν = π/6 − x (Versatz x = φ).
- **Vorab-Analyse (auf Papier):** Wenn der Re-Sektor vom selben Fluss erreicht wird wie der Im-Sektor (gleiches Vorzeichen von θ, H325), dann liegt
  das Vorzeichen der Neutrino-Phase fest, und der Halbwinkel kommt aus H247. Die Ortsreihenfolge käme aus derselben Bahn τ. Dann wären Reihenfolge
  und Klasse im Re-Sektor festgelegt, und nach H431 T4 bliebe für s_b nur der Wert, der die Winkel trifft. Offen ist, ob diese Kette ohne neue
  Wahl durchgeht, und welches δ_CP dabei herauskommt.

## Hypothese
Das Re-Sektor-Wörterbuch (Neutrino-Kopien als Bahn τ^k am Re-Baum, vom Fluss von G in derselben Zeitrichtung erreicht, Halbwinkel aus H247, S8)
legt Phase, Ortsreihenfolge und Z₃-Klasse im Re-Sektor fest. Mit den gemessenen Winkeln ist s_b dann eindeutig, und das Vorzeichen von δ_CP folgt.

## Tests
Rahmen: `b2_bahn_woerterbuch_h431/k661_b2_bahn_h431.py`, `versatz_woerterbuch_h430/k660_klasse_woerterbuch_h430.py`,
`delta_cp_vorzeichen_h325/k552_test_h325.py` (Fluss, Re-Baum), `mischung_h173/k368_test_h173.py`, `k525_modell.py`. Basis: c > 0, Lage (N), S8.
- **T1 Re-Sektor-Phase:** Den Zustand, den der Fluss bei θ = +π/3 (gleiche Zeitrichtung wie der Kettenbaum bei θ = +π/6) erreicht, als Bahn
  τ^k V₀ schreiben. Phase der Neutrino-Kopien gegen δ_ν: Faktor (½ oder 1) und Vorzeichen, exakt. Stimmt sie mit dem Halbwinkel aus H431 (Z01)
  überein? Dasselbe mit dem Versatz x (δ_ν = π/6 − x).
- **T2 Reihenfolge und Klasse:** Aus der Bahn die Ortsreihenfolge (g oder g⁻¹) und die Z₃-Klasse im Re-Sektor ablesen, wie H430 im Im-Sektor.
- **T3 s_b und δ_CP:** Mit Reihenfolge und Klasse aus T2 beide Vorzeichen von s_b rechnen. Passt genau eines zu den Winkeln (sin²θ₁₂, sin²θ₁₃,
  sin²θ₂₃, |U_e1|²)? Welches sin δ_CP bezüglich der Zeit-Einheit folgt?
- **T4 Alternativen:** Re-Baum über θ = −π/3 (Gegenrichtung), Phase mit vollem Winkel statt Halbwinkel, Reihenfolge g⁻¹, Re-Sektor mit eigenem
  Fluss oder eigener Zeitrichtung. Ist jede mit dem Bestand verträglich, und welches s_b und δ_CP gibt sie?
- **Gegenprobe Wolfram:** T1 und T3 exakt im kanonischen Fall (e₁, e₂, e₄).

## Urteil (vor der Rechnung festgelegt, in dieser Reihenfolge geprüft)
- **widerlegt:** Das Re-Sektor-Wörterbuch lässt Reihenfolge oder Klasse offen (T4 findet eine verträgliche Alternative, die zu anderem s_b und
  anderem Vorzeichen von δ_CP führt), oder bei festem Wörterbuch passen beide s_b. B2 bleibt. Netto 0.
- **trägt:** T1 und T2 legen Phase, Reihenfolge und Klasse ohne neue Wahl fest (nur Fluss von G, Zeitrichtung aus S6 und der Kette, H247, Bahn τ,
  S8), T4 schließt jede Alternative mit anderem Ergebnis durch den Bestand aus, und genau ein s_b passt zu den Winkeln. Dann folgt das Vorzeichen
  von δ_CP aus Wörterbuch und gemessenen Winkeln, B2 fällt weg. Bits 2 → 1. s_b selbst ist dabei rückwärts aus den Winkeln bestimmt, das
  Vorzeichen von δ_CP ist die Folgerung. Das δ_CP wird ohne Nachjustieren berichtet. Gegenüber Daten und H125 ist der Test nicht blind.
- **trägt teilweise:** Reihenfolge und Klasse liegen nur mit einer neuen Lesart fest, die nicht im Bestand steht (etwa „der Re-Sektor wird in
  derselben Zeitrichtung erreicht“, falls das nicht aus H325/S6 folgt). B2 ist dann auf diese Lesart verschoben. Netto 0.

## Welcher Eintrag könnte sinken
B2 (Bits 2 → 1), nur beim Urteil „trägt“.

## Werkzeuge
Python `k662_re_sektor_h432.py` → `k662_out.txt`; Wolfram `k662b_gegenprobe.wl` → `k662b_out.txt`. Qiskit nicht einschlägig.
