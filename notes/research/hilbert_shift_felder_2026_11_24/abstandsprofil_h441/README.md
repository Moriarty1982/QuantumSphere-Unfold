# H441 / k671: Abstandsprofil (Rechnung, ohne Urteil)
Vorab-Notiz: `Vorab_H441.md` (unveraendert). Einheiten Heaviside-Lorentz, c = 1, hbar = 1; Normierung W = 2(E1.E2 + B1.B2) wie H440.
- `k671_abstand_h441.py` / `k671_out.txt`: Hauptrechnung (numpy, sympy, scipy, qiskit). Aufruf `python3 k671_abstand_h441.py | tee k671_out.txt`.
- `k671b_gegenprobe.wl` / `k671b_out.txt`: Gegenprobe Wolfram (Ausgabe woertlich; Fehlversuche und Warnungen im Kopf vermerkt).
Kernzahlen: T1 E.B=0, |B|/|E| = beta sin(alpha), |p|=|q| ueberall, Exponent -2 (p.q: -4). T2 int E1.E2 = 1/(4 pi r) (num. 1e-10);
W = 4(a1a2 + s1s2 b1b2)/(4 pi r), kappa = b1b2/pi = alpha bei g=0 (U ohne Faktor 2: alpha/2); gleiche Geschwindigkeit: parallel (1+beta^2), senkrecht gamma gegenueber ruhend.
T3 E0 = -2G - kappa^2/(4 G r^2), F<0, Exponent -3 (r>>ell), -2 (r<<ell). T4 a=m, -m-2; 4D-Kopplung ~ r^-2, Bindung ~ -r^-4. T5 ell*Gamma = alpha/2; keine Laenge ohne Gamma.
Grenzen: bewegte Paare real-space numerisch auf ~1e-4 (Quadratur); kein Urteil, keine Ergebnis-Notiz (Aufgabe des starken Modells).

- `Ergebnis_H441.md`: Urteil **trägt teilweise** (Profil nur mit Lesart Punktquelle, Kraft anziehend, Länge nur mit Γ).
