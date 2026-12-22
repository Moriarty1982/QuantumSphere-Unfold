"""k898c (Nachtrag, nachträglich, ohne Vorab-Kriterium): alle Drehwinkel zwischen Alternativen, nicht nur eine feste Liste.
Aufruf aus dem Projektstamm: python -B notes/research/wandtiefe_winkel_h621/k898c_nachtrag_winkelspektrum.py [MAXLEN]"""
import sys, io, contextlib, collections, math, runpy
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.argv = [sys.argv[0]] + sys.argv[1:2]
with contextlib.redirect_stdout(io.StringIO()):
    ns = runpy.run_path(str(HERE / "k898_test_h621.py"))
NUM, Zn, Qn, E0, alternatives, MAXLEN = (ns[k] for k in ("NUM", "Zn", "Qn", "E0", "alternatives", "MAXLEN"))

def spectrum(c):
    gens = collections.OrderedDict(NUM)
    if c is not None: gens["H"] = c * Zn + Qn; gens["H'"] = Zn + c * Qn
    words, imgs = alternatives(gens, E0, MAXLEN)
    V = imgs                                   # N x 16 x 2, Frobenius-Norm 1
    cnt = collections.Counter()
    for i in range(len(V)):
        M = np.einsum("ka,nkb->nab", V[i], V)  # V_i^T V_j
        G_i = V[i].T @ V[i]
        if abs(np.linalg.det(G_i)) < 1e-14: continue
        R = np.linalg.solve(G_i, M.transpose(1, 0, 2).reshape(2, -1)).reshape(2, len(V), 2).transpose(1, 0, 2)
        res = np.abs(np.einsum("ka,nab->nkb", V[i], R) - V).max(axis=(1, 2))
        ok = (res < 1e-9) & (np.abs(R[:, 0, 0] - R[:, 1, 1]) < 1e-9) & (np.abs(R[:, 0, 1] + R[:, 1, 0]) < 1e-9)
        ok[i] = False
        for j in np.flatnonzero(ok):
            a, b = R[j, 0, 0], R[j, 1, 0]
            if abs(a) < 1e-9: t = float("inf")
            else: t = abs(b / a)
            if t > 1e-9: cnt[round(t, 7)] += 1
    return len(words), cnt

print("== k898c Winkelspektrum, MAXLEN = %d: |tan| des Drehwinkels zwischen zwei Alternativen (geordnete Paare) ==" % MAXLEN)
for lab, c in (("Bestand allein", None), ("c = sqrt3", math.sqrt(3)), ("c = sqrt2", math.sqrt(2)), ("c = 2", 2.0), ("c = sqrt5", math.sqrt(5)), ("c = 3", 3.0)):
    nw, cnt = spectrum(c)
    print("%-15s Altern. %5d | %s" % (lab, nw, "  ".join("%s: %d" % ("inf" if k == float("inf") else ("%.7g" % k), v) for k, v in sorted(cnt.items()))))
