# H439 / k669 · Vorzeichen des J_B-Austauschs aus dem Bestand?

Rechnung zu `Vorab_H439.md` (T1 bis T3). Kein Urteil, keine Ergebnis-Notiz (schreibt das starke Modell).

- `k669_vorzeichen_h439.py` (Python/numpy/sympy) mit Ausgabe `k669_out.txt`; Aufruf `python3 k669_vorzeichen_h439.py | tee k669_out.txt`.
- `k669b_gegenprobe.wl` (Wolfram, unabhängig, symbolisch) mit Ausgabe `k669b_out.txt` (über den Wolfram-Evaluator ausgeführt; Warnungen `Symbol::undefined2`, `General::messages` sind Lint-Hinweise, keine Nullreste).
- Modell wie H438 (beta = 0.5494056; M: E = x̂/√(1+x), B = β ŷ/√(1+x), S_M ∥ ẑ).

Werkzeugwahl: Python für Stichproben, Monte-Carlo (Poisson, Seed 20261204) und Zahlen; Wolfram für exakte Paritäten, Impulsbilanz und die Erzeuger des Flusses. Qiskit nicht nötig (keine Schaltung).

Befunde (Rohdaten, ohne Urteil):
- T1: Annahme s = sign(c): P +1, Θ −1, C +1, J_B +1 (als Annahme gesetzt). Einzige Regel mit den Paritäten von sign(S_A·ê): σ·s·r_A. Produkte mit h (P-ungerade) passen nicht.
- T2: J_B² = 1; kumulierter Impuls auf A in {0, −b_3 u cosϑ}; Zeitmittel der Kraft O(1/T).
- T3: F = (t−β)(t−1/β)/2, Laufrichtung T → M, J-ungerade; F ist ein Skalar auf t, keine Ortsrichtung.
- Python und Wolfram stimmen in allen Punkten überein.

- `Ergebnis_H439.md`: Urteil **trägt teilweise** (Vorzeichen nur mit neuer Lesart σ, keine mittlere Kraft).
