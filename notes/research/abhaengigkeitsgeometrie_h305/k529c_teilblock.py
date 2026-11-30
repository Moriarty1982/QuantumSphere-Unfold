"""k529c: Kontrolle des Krümmungsverfahrens (Gauß-Gleichung mit Differenzen) an einem geschlossen angebbaren Teilblock.
Fläche: (ln K, ln φ) -> ln(m1, m2, m3, Σm) der Neutrinomassen (H227), Δm²31 fest.  Vergleich mit der symbolischen
Rechnung in Wolfram (k529b_gegenprobe.wl, Teil W2: Krümmung aus der Metrik über Christoffel-Symbole).
Aufruf: python3 k529c_teilblock.py > k529c_out.txt
"""
import math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "abhaengigkeiten_modellgroessen_k525"))
import k525_modell as M

x0 = np.array([math.log(M.P0["K"]), math.log(M.P0["phi"])])


def f(x):
    p = dict(M.P0); p["K"], p["phi"] = math.exp(x[0]), math.exp(x[1])
    h = M.h227(p)
    return np.log(np.array([h["m1"], h["m2"], h["m3"], h["sum"]]))


def KG(x, h):
    I = np.eye(2); f0 = f(x); fp = [f(x + h * I[i]) for i in (0, 1)]; fm = [f(x - h * I[i]) for i in (0, 1)]
    T = np.array([(fp[i] - fm[i]) / (2 * h) for i in (0, 1)]).T
    H = np.zeros((4, 2, 2))
    for i in (0, 1): H[:, i, i] = (fp[i] - 2 * f0 + fm[i]) / h ** 2
    H[:, 0, 1] = H[:, 1, 0] = (f(x + h * (I[0] + I[1])) - f(x + h * (I[0] - I[1])) - f(x - h * (I[0] - I[1])) + f(x - h * (I[0] + I[1]))) / (4 * h * h)
    g = T.T @ T; N = np.eye(4) - T @ np.linalg.inv(g) @ T.T
    II = np.einsum("ab,bij->aij", N, H)
    return (II[:, 0, 0] @ II[:, 1, 1] - II[:, 0, 1] @ II[:, 0, 1]) / np.linalg.det(g), np.linalg.det(g)


WOLFRAM = {(0, 0): 0.000779405579998, (0.01, 0.1): 0.0008280233366597, (-0.01, -0.1): 0.000726783068162,
           (0.02, 0): 0.000947718163797, (-0.02, 0.2): 0.000564517525524}
print("k529c  Teilblock Neutrinomassen: Gauß-Krümmung der Fläche (ln K, ln φ) -> ln(m1, m2, m3, Σ)")
worst = 0
for (a, b), w in WOLFRAM.items():
    k, dg = KG(x0 + np.array([a, b]), 1e-3)
    worst = max(worst, abs(k / w - 1))
    print(f"  Δln K = {a:+.2f}, Δln φ = {b:+.2f}: Python {k:+.9e}, det g {dg:.6f}; Wolfram (symbolisch) {w:+.9e}; rel. Abweichung {k / w - 1:+.1e}")
print(f"  größte relative Abweichung {worst:.1e}")
