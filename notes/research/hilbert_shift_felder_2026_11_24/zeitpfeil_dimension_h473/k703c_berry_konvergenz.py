"""H473 / k703c (Nachtrag nach der Hauptrechnung): Die Kontrolle |gamma| - pi/4 < 1e-8 war in k703 mit K = 4000 Stuetzstellen
um 2,1e-7 verfehlt (Diskretisierung). Hier dieselbe Schleife mit mehr Stuetzstellen; Fehler muss wie 1/K^2 fallen."""
import numpy as np, importlib.util, sys, os
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "k703_test_h473.py")).read().split('out = []')[0]
ns = {}; exec(src, ns)
lines = []
for n in (2, 3, 4):
    N = 2**n; u = np.zeros(N); u[1] = 1; L = ns['Lmat'](u)
    e0 = np.eye(N)[0]; v = np.eye(N)[2]
    th = np.arccos(0.75)
    for K in (4000, 40000, 400000):
        f = np.linspace(0, 2*np.pi, K, endpoint=False)
        S = np.cos(th/2)*e0[None, :] + np.sin(th/2)*(np.cos(f)[:, None]*v[None, :] + np.sin(f)[:, None]*(L @ v)[None, :])
        S2 = np.roll(S, -1, axis=0)
        h = np.einsum('ij,ij->i', S, S2) - 1j*np.einsum('ij,ij->i', S, S2 @ L.T)
        g = -np.angle(np.prod(h))
        lines.append(f"n={n} K={K}: gamma={g:+.12f}  |gamma|-pi/4={abs(g)-np.pi/4:+.2e}")
print("\n".join(lines)); open(os.path.join(here, "k703c_out.txt"), "w").write("\n".join(lines) + "\n")
