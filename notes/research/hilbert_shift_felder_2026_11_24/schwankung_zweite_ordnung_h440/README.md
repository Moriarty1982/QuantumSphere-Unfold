# H440 · Schwankungen zweiter Ordnung (Rechnung k670, Gegenprobe k670b)

- `Vorab_H440.md`: Vorab-Notiz (unverändert).
- `k670_schwankung_h440.py` → `k670_out.txt`: Hauptrechnung (Python: numpy, sympy, qiskit/SparsePauliOp, scipy). Aufruf: `python3 k670_schwankung_h440.py | tee k670_out.txt`.
- `k670b_gegenprobe.wl` → `k670b_out.txt`: unabhängige Gegenprobe (Wolfram Language; Ausgabe wortgetreu, einzige Meldung: „Global symbols undefined“, keine Nullreste).
- Ergebnis-Notiz und Urteil stehen noch aus (schreibt das starke Modell).

Kernzahlen (Rohbefund): W = 4 p₁·p₂ + 4 s₁s₂ q₁·q₂; S_int = 2 s₁ q₁×p₂ − 2 s₂ p₁×q₂ (linear in s); E₀(J) = −√(J²+4Γ²), Verschiebung −J²/(4Γ) + J⁴/(64Γ³) − …, gerade in J und ≤ 0; ⟨S_int⟩_GS = 0.
Das Abstandsprofil in T4 ist gesetzt, nicht hergeleitet.

- `Ergebnis_H440.md`: Urteil **trägt teilweise** (Bindung zweiter Ordnung mit festem Vorzeichen; keine Kraft ohne Abstandsprofil, keine Skala).
