# H443 / k673: Chiralitätssprung (Rechnung, kein Urteil)

Dateien: `Vorab_H443.md` (unverändert), `k673_chiral_h443.py` (Hauptrechnung, sympy/numpy/Qiskit 2.x), `k673_out.txt` (echte Ausgabe),
`k673b_gegenprobe.wl` (Wolfram, T1 und T3 symbolisch), `k673b_out.txt` (Ausgabe, im Kopf als nicht wörtlich vermerkt).
Aufruf: `python3 k673_chiral_h443.py` (schreibt `k673_out.txt` neben das Skript). Wolfram: Datei im Evaluator auswerten.

Kernzahlen (Weyl-Darstellung, Chiralität ⊗ Spin; Normierung κ = α wie H441, W = (κ/r)Σ(E⊗E + B⊗B)):
- T1: E_i = −Y⊗σ_i, B_i = X⊗σ_i, H = mX⊗1; verschwinden für reine Chiralität; Spinrichtung nur als Vektor n, Form unabhängig von n.
- T2: Zitterbewegung mit 2m, Rückkehr π/m; Winkel pendelt (Amplitude β = arccos⟨X⟩), u nicht konstant, E×B = 0.
- T3: W = (X1X2 + Y1Y2)(σ1·σ2); E_{++} = s x + √(M² + s²x²), M = m1+m2, x = κ/r, s = +1 (Triplett) / −3 (Singulett).
- T4: 2. Ordnung +s²κ²/(2(m1+m2)r²) für |++> (abstoßend), −… für |−−>; r_J = α ħc/(m1+m2).

Kein Urteil; Ergebnis-Notiz steht aus.

- `Ergebnis_H443.md`: Urteil **trägt teilweise** (Γ = m ohne Setzung, Länge α/(m₁+m₂); Bindung bei positiver Energie abstoßend, Leck sichtbar in u).
