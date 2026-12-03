"""k609c: feste Stichproben aus Teil A (fuer den Vergleich mit k609b_gegenprobe.wl). Ausgabe: k609c_out.txt"""
from pathlib import Path
import numpy as np
from k609_test_h381 import propagate, Fq, G, R2
HERE = Path(__file__).resolve().parent
Z = np.array([[1 + 0.5j, 0.3], [0.1 - 0.2j, 0.3], [0.7, 0.4 - 0.6j]])
Q, _ = np.linalg.qr(Z)  # Basis (s,d,p); J ist gegen u -> uV invariant, daher QR-Phasen egal
out = []
Pd = np.sum(abs(Q[1]) ** 2); Ps0 = np.sum(abs(Q[0]) ** 2)
out.append(f"Stichprobe Z; P_s(t0)={Ps0:.12f}, P_d={Pd:.12f}, J(t0)={(Ps0-Pd)/4:.12f}")
for rho, t0, eps in ((-1.0, 1.0, 2.0), (0.0, 0.5, 2.0), (1.0, 2.0, 2.0), (-1.0, 1.0, 0.0)):
    t, U, ok = propagate(eps, rho, t0)
    ue = np.einsum("tab,bj->taj", U, Q[[0, 2], :])
    J = 0.25 * (np.sum(abs(ue[:, 0, :]) ** 2, axis=1) - Pd)
    def at(x): return J[np.argmin(abs(t - x))]
    imax = int(np.argmax(J[:int(20/0.01)]))
    out.append(f"rho={rho}, t0={t0}, eps={eps}: J(t0+)={J[0]:.12f} J(5)={at(5):.12f} J(50)={at(50):.12f} J(200)={at(200):.12f} "
               f"min J={J.min():.12f} bei t={t[J.argmin()]:.2f}; J>0 stets: {bool(np.all(J>0))}; "
               f"erstes Max (t<=20+t0): J={J[imax]:.10f} bei t={t[imax]:.4f} (Raster 0.01)")
(HERE / "k609c_out.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))
