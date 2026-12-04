# H444 Rechnung k674 (Teilchen-Antiteilchen-Paar), kein Urteil

Dateien: `Vorab_H444.md` (festgeschrieben, unveraendert), `k674_paar_h444.py` -> `k674_out.txt` (numpy/sympy/Qiskit, Ausgabe wortgetreu),
`k674b_gegenprobe.wl` -> `k674b_out.txt` (Wolfram; Ausgabe nicht wortgetreu, Kopf der Datei vermerkt das).
Aufruf: `python3 k674_paar_h444.py` (schreibt `k674_out.txt` neben das Skript). Wolfram: Bloecke T1/T2/T3 einzeln im Evaluator.

Kernzahlen (x = alpha hbar c / r, s = sigma1.sigma2: Triplett +1, Singulett -3, Konvention wie H443):
- A (Dirac-See): Mischsektor E = -s x +- sqrt((m1-m2)^2 + s^2 x^2) (H443-Formel exakt). m1 = m2: Triplett {-2x, 0}, Singulett {0, +6x}. m1 != m2: erste Ordnung -s x, zweite +-s^2 x^2/(2|D|).
- C (Ladungskonjugation, C = i g2 = -Y(x)s_y): C g^mu* C^-1 = -g^mu; c-Zahl-Bilineare E, B des C-Bilds gleich, Feldoperator-Vorzeichen (-1) -> C-ungerade, Antiteilchen traegt -E, -B; Hamiltonian H0 - W; ++-Zweig E = -s x + sqrt(M^2 + s^2 x^2): Triplett -x + x^2/(2M) (anziehend erster Ordnung), Singulett +3x. Vernichtungskanal im Zwei-Zustands-Modell nicht darstellbar.
- T3: E = 0 exakt, E x B = 0, u1 = u2 immer (in Phase); u_sum konstant nur als Null (Aufhebung), nie konstant ungleich Null bei schwankendem u1 in beiden Spinfaellen; Details in `k674_out.txt`.
- T4 Zahlen in `k674_out.txt` (e, mu, tau bei r_J, 1 fm, 100 fm).
Python, Qiskit (Abweichung 6e-13) und Wolfram stimmen ueberein. Kein Urteil; Ergebnis-Notiz folgt gesondert.

- `Ergebnis_H444.md`: Urteil **trägt teilweise** (Triplett bindet in beiden Lesarten, Leck in der Summe sichtbar; nachträglich: Tensor-Bilinear = Dipolfeld, nicht Ladungsfeld).
