# H445 Rechnung k675 (Ladung und Dipol getrennt), kein Urteil

Dateien: `Vorab_H445.md` (festgeschrieben, unveraendert), `k675_ladung_dipol_h445.py` -> `k675_out.txt` (numpy/sympy/Qiskit 2.x, wortgetreu),
`k675b_gegenprobe.wl` -> `k675b_out.txt` (Wolfram, Ausgabe nicht wortgetreu, Kopf der Datei vermerkt das und den ersten Timeout-Block).
Aufruf: `python3 k675_ladung_dipol_h445.py` (schreibt `k675_out.txt` neben das Skript, ca. 6 s). Wolfram: Bloecke einzeln im Evaluator.

Kernzahlen (e = sqrt(4 pi alpha), q1q2 = +-1, A = q1q2 alpha/(4 m1 m2 r^3), S(r^) = sigma1.(1 - 3 r^ r^).sigma2):
- T1 Gordon (4 Komponenten, Superposition zweier ebener Wellen, symbolisch exakt 0): j = e[Konvektion + rot M + d_t P], rho = e[Konvektion_0 - div P];
  M = (e/2m) psi^dag (X(x)sigma) psi, P = (e/2m) psi^dag (Y(x)sigma) psi (beide Vorzeichen +; E-Bilinear = -Y(x)s, also P = -(e/2m) E). psi^dag psi = 1(x)1.
  [1, H] = 0, [M, H] = 0, {P, H} = 0 ([P, H] != 0). Ruhe-Eigenzustand +m: <M> = (e/2m)<sigma> (g = 2, Faktor 1, keine Anpassung), <P> = 0.
- T2: W_Q = q1q2 alpha/r * 1 vertauscht mit H0: nur erste Ordnung (+alpha/r gleiche Ladungen, -alpha/r Teilchen/Antiteilchen), zweite Ordnung 0, Spektrum nur verschoben.
- T3: W_D = A (X1X2 + Y1Y2) (x) S. |++> koppelt nur an |--> (Mischsektor 0). S-Spektrum {0,-2,-2,4}, Tr S^2/4 = 6.
  Erste Ordnung (r^ = z): Singulett 0, T(+-1) -2A, T(0) +4A; Kugelmittel 0. Zweite Ordnung: Delta E2 = +A^2 S^2/(2(m1+m2)), also ABSTOSSEND:
  Spin- und Kugelmittel +3 alpha^2/(16 m1^2 m2^2 (m1+m2) r^6) (m1=m2: +3 alpha^2/(32 m^5 r^6), c = -3/32); Triplett kugelgemittelt +alpha^2/(4 m1^2 m2^2 (m1+m2) r^6); Singulett 0 exakt.
  Exakt: Zweig a + sqrt((m1+m2)^2 + a^2), a = A s (numpy, Qiskit, Wolfram stimmen).
- T4: r* aus ||A S|| = m1+m2 (s_max = 4): r*^3 = alpha/(m1 m2 (m1+m2)), m1=m2: r* = 2^{-1/3} alpha^{1/3}/m = 0.153950 lambda_C: e 59.449 fm, mu 0.28752 fm, tau 0.017097 fm (Variante s = sqrt 6: 50.484 / 0.24416 / 0.014518 fm). 1.409 fm = alpha/(2m), 2.818 fm = alpha/m: r* ist das 42.19- bzw. 21.10-fache.
Python, Qiskit und Wolfram stimmen ueberein. Kein Urteil; Ergebnis-Notiz folgt gesondert.

- `Ergebnis_H445.md`: Urteil **trägt teilweise** (Ladung sieht Sprung nicht, Dipol-Bindung abstoßend +3α²/(32m⁵r⁶), Länge r* ∝ α^{1/3}/m, 1,41 fm entfällt).
