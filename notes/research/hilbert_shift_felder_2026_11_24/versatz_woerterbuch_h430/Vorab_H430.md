# H430 · Legt das Wörterbuch die Z₃-Klasse von δ_e fest? Vorab

04.12.2026, vor der Rechnung festgeschrieben. Auftrag: Marc wählt auf der Entscheidungskarte „Z₃-Klasse aus Wörterbuch (H430)“ (Weggabel
nach H429). Hypothese, Kriterium und Urteil schreibt das starke Modell, Rechnung und Gegenprobe das kleine. Nummern H430, k660 (gegen
`origin/main` und offene Zweige geprüft).

## Vorwissen geprüft
- **H429:** Der Versatz j = k + 1 ist die Z₃-Klasse von δ_e (mod 120°). C(ρ, δ + 2π/3) = D·C·D⁻¹, aber D·P·D⁻¹ ≠ P. Nur die Klasse
  δ_e ≡ 132,64° (s = +1) bzw. 227,36° (s = −1) passt zu den Winkeln. Rückwärts bestimmt, bisher im Startwert `START_D` (Summand 2π/3).
- **H300 T1/T2:** τ = ψ∘g, ψ = Multiplikation der Richtungen mit e^{2πi/3}, g n_k = n_{k+1}. U_k = τ^k U₀. Der Operator
  C(1, d) = 1 + (1/√2)(e^{Id}g + inv), I = −2G, hat das Spektrum des Zirkulanten 1 + √2 cos(d + 2πk/3). Bei d = δ* + 2π/3 ist
  e^{Id}g = e^{Iδ*}τ. Das Elektron sitzt auf der g-festen Richtung (n₀ + n₁ + n₂)/√3 (H174). Die Verschiebung T des Modells ist
  D·S·D⁻¹ mit D = diag(1, −1, 1).
- **H263/H264:** Kopie k ↔ Kante gegenüber Ort k, aus der Produktregel. **H247/H422:** Feldphase der Kopie k ist 2πk/3 − δ (H429: H247
  schreibt +2πk/3, das ist k ↦ −k).
- **Vorab-Analyse (auf Papier, nicht blind für den Mechanismus):** Der Unterschied zwischen g und τ ist genau ψ, also 2π/3. Baut das
  Matrixmodell seine Verschiebung T aus g (Elektron auf dem T-Eigenwert 1) und die Felder aus τ, dann liegt zwischen der Phase des Feldes und
  δ_e ein Versatz von ±2π/3. Offen ist das Vorzeichen (ψ oder ψ̄, g oder g⁻¹) und ob am Ende die Datenklasse herauskommt. Das entscheidet die
  Rechnung.

## Hypothese
Das Wörterbuch des Bestands (T ↔ g mit dem Elektron auf der g-festen Richtung, Felder U_k = τ^k U₀, Kopie k ↔ Kante gegenüber Ort k, Phase des
Kettenbaums mit S8) legt die Z₃-Klasse von δ_e fest, und zwar auf die Klasse, die die Winkel verlangen (j = k + 1).

## Tests
Rahmen: `bilder_zusammen_h300/` (k517: g, ψ, τ, C(1, d)), `versatz_brannen_h429/k659_versatz_h429.py`, `zweig_b2_masse_h428/k658_*.py`,
`k525_modell.py`, Kette aus `baum_gegen_dcp_h427/k657_baum_dcp_h427.py`. Basis: c > 0, Lage (N), Kettenbaum δ = +15°, S8.
- **T1 Phase im Feld:** Im Kettenzustand den Massen-Operator aus τ (H300) bilden und seine Phase δ* exakt bestimmen (mod 2π, nicht nur mod
  2π/3). Dasselbe für den Operator aus g (Phase d). Bestätigen, dass d − δ* = 2π/3 bzw. −2π/3, und in welcher Richtung.
- **T2 Übersetzung ins Matrixmodell:** Über T ↔ g (mit D aus H300) und S8 die Phase d bzw. δ* in die Brannen-Phase δ_e von k525 übersetzen.
  In welche Klasse fällt sie (12,74°, 132,64°, 252,66° bzw. die gespiegelten)? Ist es die Datenklasse? Ergibt sich daraus j = k + 1?
- **T3 Alternativen:** T ↔ g⁻¹, T ↔ τ, T ↔ τ⁻¹, ψ ↔ ψ̄, Elektron auf einer anderen Richtung. Für jede: Ist sie mit dem Bestand (H174,
  H300, H263/H264) verträglich, und welche Klasse gibt sie?
- **T4 Kontrolle:** Spiegel (c, δ) ↦ (−c, −δ), k ↦ −k und B2-Zweig. Die Klasse muss sich wie in H429 T4 verhalten (j = k − 1 im Spiegel).
- **Gegenprobe Wolfram:** T1 und T2 exakt im kanonischen Fall (e₁, e₂, e₄).

## Urteil (vor der Rechnung festgelegt, in dieser Reihenfolge geprüft)
- **widerlegt:** Das Wörterbuch gibt eine andere Klasse als die Daten, oder es lässt mehrere Klassen offen (T3 findet verträgliche
  Alternativen mit anderer Klasse). Dann ist die Klasse ein eigenes Bit. Die Seed-Liste steigt auf 7 Zahlen, 3 Bits, 9 Setzungen.
- **trägt:** Das Wörterbuch gibt genau die Datenklasse, und T3 schließt alle Alternativen mit anderer Klasse durch den Bestand aus. Dann ist
  die verdeckte Wahl aus H429 hergeleitet. Seed-Liste gleich, der Vermerk aus H429 entfällt.
- **trägt teilweise:** Das Wörterbuch gibt die Datenklasse, aber nur mit einer Wahl (etwa ψ gegen ψ̄ oder g gegen g⁻¹), die schon an einem
  Eintrag der Seed-Liste hängt (z. B. B2, sign c, S3). Seed-Liste gleich, der Vermerk wird auf diesen Eintrag verschoben.

## Welcher Eintrag könnte sinken
Keiner. Der Test entscheidet, ob die Seed-Liste gleich bleibt oder um ein Bit steigt.

## Werkzeuge
Python `k660_klasse_woerterbuch_h430.py` → `k660_out.txt`; Wolfram `k660b_gegenprobe.wl` → `k660b_out.txt`. Qiskit nicht einschlägig.
