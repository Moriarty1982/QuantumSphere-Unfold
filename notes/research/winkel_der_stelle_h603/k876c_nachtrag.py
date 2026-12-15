"""H603 Nachtrag k876c (nachtraeglich, ohne Vorab): Jordan-Struktur bei kleiner Querkomponente und Formel E(theta). Aufruf: python3 k876c_nachtrag.py > k876c_out.txt"""
import numpy as np, runpy, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path("k876_test_h603.py")
Om, S0, pen, JB, maxre, nrm, jordan, S, G = g["Om"], g["S0"], g["pen"], g["JB"], g["maxre"], g["nrm"], g["jordan"], g["S"], g["G"]
from scipy.linalg import null_space
rng = np.random.default_rng(8763); e8 = np.zeros(8); e8[7] = 1
n = rng.normal(size=8); n[7] = 0; n /= nrm(n)
print("eps/pi | theta=0: maxRe, Jordan | theta=pi/6: maxRe, Jordan | theta=pi/3-2phi: maxRe, Jordan")
for ep in (0, 1e-4, 1e-3, 1e-2, 0.05, 0.1):
    k = np.cos(ep * np.pi) * e8 + np.sin(ep * np.pi) * n; out = []
    for t in (0.0, np.pi / 6, np.pi / 3 - 2 * 0.0395773):
        A = Om @ (S0(t, k) + pen(JB, 0.5)); out.append("%.2e %s" % (maxre(A), tuple(int(x) for x in jordan(A))))
    print("%.4f | %s" % (ep, " | ".join(out)))
P0 = pen(JB, 1.0); Kv = null_space(P0); dev = 0
for t in np.linspace(0, 2 * np.pi, 97):
    W = np.kron(np.eye(4), S(t)) @ Kv; w = np.sort(np.linalg.eigvalsh(W.T @ P0 @ W))
    ref = np.sort([2 - 2 * np.cos(t)] * 28 + [2 - 2 * np.cos(3 * t)] * 4); dev = max(dev, np.max(np.abs(w - ref)))
print("E(theta)-Spektrum gegen {2-2cos theta (x28), 2-2cos 3theta (x4)}: max Abw %.2e (97 Werte)" % dev)
