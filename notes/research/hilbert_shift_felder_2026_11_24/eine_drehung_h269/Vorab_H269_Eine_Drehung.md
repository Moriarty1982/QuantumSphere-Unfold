# Vorab H269 (k486): Folgen Brannen-Phase und Kopien-Ströme aus einer Drehung des Kopien-Kreises?

**Datum:** 2026-11-29, vor der Rechnung committet. **Anlass:** Marc „weiter rechnen“ (09:30 MEZ). Offene Frage aus H268: Das Bit ist die relative Orientierung
s · sign(δ_e) = +1 zwischen der Brannen-Phase und den Kopien-Strömen. Würden beide aus **einer** Drehung (Spinorfeld H247, G = −½L(e₈) − R(e₈)) folgen, wäre
die Orientierung festgelegt. Mit Opus. Nummern H269/k486 gegen `origin/main` (2188d1f) geprüft.

## Vorwissen geprüft
- **H247/H267:** G auf den Kopien-Richtungen = +½L(e₈), auf dem Kern −(3/2)L(e₈). Brannen-Phase δ = θ/2; Kernphase −3δ wie im Ladungssektor (C01C12C20 ∝ e^{−3iδ}).
- **H264:** [u_a(p), u_b(q)] = 2u_c(p × q) − 2(p·q) sin(θ_b − θ_a) e₈ bei den Winkeln 0, 2π/3, 4π/3. Wörterbuch Kante gegenüber k ↔ Kopie k, Bit offen (L/R).
- **H265–H268:** Bit = i ↔ ±e₈ = L/R = Benennung Eigenvektor ↔ k = relative Orientierung s · sign(δ_e).
- **H242:** Biquaternion-Kern e₃ := e₁e₂ (Produkt zweier Kopien-Richtungen ergibt die dritte).
- **Zurückgestellte Ideen I1–I6:** kein Auslöser.

## Was „eine Drehung“ hier heißt
1. Die Kopien drehen mit exp(θG): u_k = u(2πk/3 − θ/2, n_k) (aus H266/H267: L(e₈)u_φ = u_{φ−90°}); Phase in Lesart A δ = θ/2.
2. **Das Flavor-i ist der Erzeuger derselben Drehung:** auf den Richtungen i := 2G (so dass e^{iα} die Phase um +α dreht), auf dem Kern i := e₈ (H267).
   Damit gibt es keine freie L/R-Wahl mehr: i ist durch G definiert, nicht durch L oder R.
3. Wörterbuch (H263/H264): j_{opp(k)} ↔ σ · u_k mit gemeinsamem Vorzeichen σ; die Kopien-Richtungen n_k sind ein Quaternionen-Tripel.
   Daraus folgt für die Störung s = σ (Kopien-Amplitude Δo_k u_k ↔ σ Δo_k j_{opp(k)}, j_ab = i(E_ab − E_ba)).
4. **Prüfgleichung:** Die Flavor-Algebra [j_ab, j_bc] = i·j_ac (exakt für j_ab = i(E_ab − E_ba)) muss durch den Kopien-Kommutator mit dem i aus 2. dargestellt werden:
   [σu_{k(e)}, σu_{k(f)}] = λ · c · σ · (2G)u_{k(g)}, λ > 0 gemeinsam für alle drei Relationen, c = ±1 aus der Flavor-Algebra.

## Tests
- **T1 (Winkel, nicht blind):** Für welche Phasen δ ist die Prüfgleichung für alle drei Relationen lösbar? Analytisch vorab erwartet: der Kommutator landet bei
  Winkel −(φ_a + φ_b), die Kopie c bei φ_c, Differenz 3δ; i verschiebt um 90°, also 3δ ≡ ±90° (mod 360°). Das enthält δ = ±π/6 (Baumwert H173).
  Rechnung: Gitter δ ∈ [0°, 360°) und Nullstellen des Rests.
- **T2 (Vorzeichen, blind):** Bei δ = +π/6 (Baum, positiver Zweig H245) für beide Orientierungen des Tripels, (n₀, n₁, n₂) mit n₂ = n₀n₁ (H242) und mit
  n₂ = −n₀n₁: welches σ löst die Gleichung?
- **T3 (blind):** Gesamtmodell mit s = σ aus T2 (H242-Orientierung): Winkel und δ_CP (Maschinerie k482/k485), Kriterium wie H268.

## Urteil
- **Trägt**, wenn die Prüfgleichung bei δ = +π/6 lösbar ist und mit der H242-Orientierung σ = +1 ergibt (dann folgt s = +1 ohne neue Wahl, und T3 passt).
- **Trägt teilweise**, wenn sie lösbar ist, σ aber von der Orientierung des Tripels abhängt und H242 diese Orientierung nicht schon festlegt (dann ist das Bit auf
  die Händigkeit des Quaternionen-Tripels verschoben), oder wenn σ = +1 nur mit einer nachträglich gewählten Zusatzbedingung folgt.
- **Widerlegt**, wenn die Prüfgleichung bei δ = +π/6 für kein σ lösbar ist oder mit der H242-Orientierung σ = −1 gibt.

## Werkzeuge
Python (eigene Cayley-Dickson-Sedenionen wie k481/k484; Gesamtmodell über k475/k482), Wolfram als Gegenprobe der Prüfgleichung (exakt bei δ = π/6).
Qiskit und HDL nicht einschlägig.
