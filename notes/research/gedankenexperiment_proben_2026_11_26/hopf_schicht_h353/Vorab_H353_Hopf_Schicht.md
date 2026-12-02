# Vorab-Notiz H353 (k580): Legt die Lichtlinie die Hopf-Schicht und damit β_sym fest? Und hängen π/β_sym und die Ganghöhe 5,72 zusammen?

Stand 02.12.2026, vor der Rechnung. Teil A **nicht blind** (Umformung), Teil B **blind** (Form der Kurve D(χ) nicht vorab gerechnet).
Anlass: Autor 02.12.2026, 10:08/10:10 MEZ: „was uns diese erkenntnis jetzt für unser beta_sym bringen könnte“ und zum Hinweis π/β_sym = 5,72 ≈ Ganghöhe
aus H280/H283: „es könnte durchaus sein, das die beiden zahlen zusammenhängen, das müsste man prüfen“. Nummern H353, k580 (gegen `main` und alle Zweige geprüft).

## Vorwissen geprüft
- **H352 (k579/k579c):** x³-Lichtlinie auf dem Ring-Torus, Verdrehung 230,48° ⇒ (1,1)-Kurve, Kopien Hopf-stabil (15/15 nach dem Companion-Test
  `sec:finite-hopf-linking-readout-test`); topologisch eine Hopf-Schicht; Ringdicke (Streckung K) frei gewählt.
- **Companion** `parts/v470/18_op1_op2_mathematics.tex`: β_sym = sin(θ_H/2), θ_H ≈ 66,6° (Lage von M auf der Hopf-Basis); Hopf-Wert 1/√3
  (`rem:hopf-final-fix`). Zu jeder Basislage gehört die Schicht |z₂| = sin χ, χ = θ_H/2, auf S³; stereografisch ein Rotationstorus mit r/R = sin χ.
- **H280 (k497):** Ganghöhe der gekräuselten Spiegelwand bei K = 2 = π in Einheiten der Spiegelstärke = 5,72 Wandtiefen. **H283 (k500):** R = 2π/ln 3 = 5,7192
  (Setzung K = 2 mit Tiefe ½ ln 3 aus H271); keine eigene Länge. **H271:** ½ ln 3 = artanh ½ = 0,549306 liegt bei −0,68σ neben β_sym (nicht blind),
  **H316:** Nähe folgt nicht aus der Zählregel; **H277:** kein Grund für u² = 0.

## Hypothese H353
(A) π/β_sym und die Ganghöhe 2π/ln 3 sind genau dann gleich, wenn β_sym = ½ ln 3; sie weichen relativ um 1,8·10⁻⁴ ab. Der Zusammenhang ist also die
Identifikation aus H271, keine neue Beziehung.
(B) Die Lichtlinie legt die Hopf-Schicht nicht fest. Auf der Schicht χ (Clifford-Torus (cos χ e^{iφ}, sin χ e^{iψ}) in S³) ist die Verschlingung der
Kopien für jedes χ gleich (±1 bei w = 1), und ihr Drehwinkelverlauf ψ(φ) hängt nicht von der Streckung ab. Ein metrisches Maß der Abweichung von der
Hopf-Richtung, D(χ) = mittlerer Winkel zwischen Tangente der Linie und Hopf-Vektorfeld (i z₁, i z₂), hat kein inneres Minimum, sondern wird nur an den
Rändern χ → 0 (Kernkreis) bzw. χ → π/2 klein.

## Entscheidungskriterien (vor der Rechnung)
- **K-A:** relative Abweichung 2π/ln 3 gegen π/β_sym und die Gleichwertigkeit mit β_sym = ½ ln 3 (symbolisch); trägt, wenn sie genau die H271-Abweichung ist.
- **K-B1:** Gauß-Verschlingung zweier Kopien (Versatz 90°) auf der S³-Schicht, stereografisch projiziert, für χ ∈ {0,3; arcsin β_sym; arcsin(1/√3); 1,0; 1,3}:
  erwartet überall |L| = 1 (Abweichung < 0,02).
- **K-B2:** D(χ) auf einem Raster χ ∈ (0, π/2), 400 Punkte. **Hat D ein inneres lokales Minimum χ***, wird β* = sin χ* gemeldet und gegen das m_W-Fenster
  [0,54907; 0,54978] und gegen 1/√3 (±10⁻³ relativ) geprüft: Treffer ⇒ Befund (H353 trägt für β). Kein inneres Minimum ⇒ (B) **trägt** (schichtblind).
  Zusätzlich D an χ_M = arcsin β_sym und χ_H = arcsin(1/√3) angeben.
- **Gesamturteil:** trägt teilweise, wenn (A) und (B) wie erwartet (kein Zugang zu β_sym über die Schicht); trägt, wenn K-B2 ein Minimum im Fenster liefert;
  widerlegt, wenn K-B1 von χ abhängt.

## Werkzeuge
Python (`k580_test_h353.py`, Kurve aus k579), Wolfram unabhängig (`k580b_gegenprobe.wl`: Teil A exakt, D(χ) auf eigenem Raster). Qiskit, HDL nicht einschlägig.
