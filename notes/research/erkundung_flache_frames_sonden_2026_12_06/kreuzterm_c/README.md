# C/t³ im Kreuzterm (Erkundung, Punkt 77, 07.12.2026)

Marc, Karte „C/t³ im Kreuzterm“ nach Punkt 75. Frage aus Punkt 70: Folgt die obere Stufe der t₀ (≈ 6,78) auch mit C/t³, oder nur in führender Ordnung?

## Aufbau (exakt)
- Je Intervall nach einem Takt a gilt in erster Ordnung u(t) = R(s)(1 + δ(s)) u_a mit R(s) = exp(A s), A = S/√15, A² = −1.
- δ(s) = −i [C̄ I₀ + B̃ I_c + D̃ I_s].
- Die Operatoren: C̄ = (C − ACA)/2 (der Mittel-Operator aus Punkt 75), B̃ = (C + ACA)/2, D̃ = (CA − AC)/2. Kontrolle: R(−σ)CR(σ) = C̄ + cos 2σ B̃ + sin 2σ D̃.
- Die Integrale sind geschlossen in Ci/Si (Wolfram, gegen Quadratur auf 12 Stellen):
  - I₀ = (a⁻² − (a+s)⁻²)/2
  - I_c = [a⁻² + 4 cos 2a (Ci 2a − Ci 2(a+s)) + (−cos 2s + 2(a+s) sin 2s)/(a+s)² + 4 sin 2a (Si 2a − Si 2(a+s))]/2
  - I_s = a⁻¹ + 2 sin 2a (Ci 2(a+s) − Ci 2a) − ((a+s) cos 2s + cos s sin s)/(a+s)² + 2 cos 2a (Si 2a − Si 2(a+s))
- Stärke von C/t³ an den Takten 2,07 / 3,64 / 5,21 / 6,78: 0,028 / 0,005 / 0,002 / 0,0008. Vor dem ersten Takt (t = ½) ist sie bis 2.

## Ergebnis (H529-Läufe, 7 × 122, Takt W_k alle π/2)
- **Ab dem ersten Takt (exakter Zustand bei t₁ = 2,07):** Ordnung 0 (C danach weggelassen) trifft t₀ im Median auf 0,003 (90 %: 0,014). Ordnung 1 trifft auf 1·10⁻⁴. Die Stufen-Zuordnung (t₀ > 6 oder nicht) stimmt in Ordnung 0 und 1 zu 99,9 %.
  - Obere Stufe exakt: t₀ = 6,733–6,950, im Median 0,019 nach dem vierten Takt (Ordnung 0: 0,023, Ordnung 1: 0,020).
- **Auch vor dem ersten Takt genähert:**
  - Ordnung 0 überall (Modell aus Punkt 70): Die Zuordnung stimmt zu 91,6 %. Bei S_B = −1 sind 81 % oben statt 86 %, bei S_B = +1 33 % statt 18 %.
  - Ordnung 1 überall: Die Zuordnung stimmt zu 97,9 % (87 % / 22 %).

## Einordnung
- Die Stufe bei ≈ 6,78 folgt nach dem ersten Takt schon aus der führenden Ordnung. C/t³ verschiebt die Nullstellen danach nur um Tausendstel, ist also kein eigener Mechanismus.
- C wirkt fast nur vor dem ersten Takt (t = ½ … 2,07), wo C/t³ groß ist. Dort legt C fest, mit welchem Zustand der Lauf in den ersten Takt geht. Das macht die 8 % Abweichung des reinen Modells aus; die erste Ordnung holt davon drei Viertel zurück.
- Exakt: die Formeln der ersten Ordnung. Numerisch: die Anteile.
- Seed-Liste gleich (6/1/8), OP5 offen.

## Dateien
- Python: `k_kreuzterm_c.py` → `k_kreuzterm_c_out.txt`, `k_kreuzterm_c2.py` → `k_kreuzterm_c2_out.txt`.
- Wolfram: `k_kreuzterm_c_b.wl` → `k_kreuzterm_c_b_out.txt`.
