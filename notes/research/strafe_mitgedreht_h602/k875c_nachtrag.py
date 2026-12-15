"""H602 Nachtrag k875c (nachtraeglich, ohne Vorab): fester J_B ueber theta, Stabilitaet und Jordan-Struktur. Aufruf: python3 k875c_nachtrag.py > k875c_out.txt"""
import numpy as np, runpy, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path("k875_test_h602.py")
Om, S0, pen, JB, JBt, maxre, nrm = g["Om"], g["S0"], g["pen"], g["JB"], g["JBt"], g["maxre"], g["nrm"]
rng = np.random.default_rng(8752); dirs = [k / nrm(k) for k in rng.normal(size=(20, 8))]
def jordan(A, w0=1j, tol=1e-6):
    n = A.shape[0]; M = A - w0 * np.eye(n)
    r1 = n - np.linalg.matrix_rank(M, tol=tol); r2 = n - np.linalg.matrix_rank(M @ M, tol=tol); return r1, r2
print("theta/pi | fest J_B: max Re (20 Richt.) | dim ker(A-i), dim ker(A-i)^2 (Richtung 0) | mitgedreht: dto")
for tp in np.arange(0, 1.0001, 1 / 24):
    t = tp * np.pi
    rf = max(maxre(Om @ (S0(t, k) + pen(JB, 0.5))) for k in dirs)
    Af = Om @ (S0(t, dirs[0]) + pen(JB, 0.5)); Am = Om @ (S0(t, dirs[0]) + pen(JBt(t), 0.5))
    print("%.4f   | %.3e | %s | %s" % (tp, rf, jordan(Af), jordan(Am)))
# Stabilitaetsrand des festen J_B (Bisektion je Richtung, lam = 0.5 und 1)
for lam in (0.5, 1.0):
    edges = []
    for k in dirs[:8]:
        lo, hi = np.pi / 6 * 0.9, np.pi / 4
        for _ in range(50):
            m = (lo + hi) / 2
            if maxre(Om @ (S0(m, k) + pen(JB, lam))) > 1e-7: hi = m
            else: lo = m
        edges.append(hi / np.pi)
    print("lam = %.1f: Stabilitaetsrand theta/pi je Richtung:" % lam, np.round(edges, 9), " (1/6 = %.9f)" % (1 / 6))
