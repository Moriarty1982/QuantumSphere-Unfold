#!/usr/bin/env python3
"""k589c (Nachtrag zu H361 Teil A, nach dem zweiten Lauf formuliert): dichtere Suche nach einer so(3) bzw. so(2,1) durch G
in span{L(x), R(x)} fuer vier Muster, Frobenius-Rest relativ zu |G|; dazu die notwendige Bedingung als Rangfrage.
Aufruf: python3 k589c_nachtrag.py > k589c_out.txt"""
import os, sys
import numpy as np
from scipy.linalg import null_space
from scipy.optimize import least_squares
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "k589_test_h361.py")).read().split('print("k589 / H361')[0]
exec(src)
rng = np.random.default_rng(3611)
print("k589c Nachtrag: dichtere Suche (je 150 Starts und Vorzeichen), Rest = |[A,[G,A]] - s G|_F / |G|_F")
for gs in ([-1, -1, -1], [-1, -1, 1], [-1, -1, -1, -1], [-1, -1, -1, 1]):
    L, R, T = LR(gs); dim = 2 ** len(gs); h = dim // 2
    G = -0.5 * L[h] - R[h]; V = L + R
    e2 = (L[h] @ L[h])[0, 0]
    M = np.array([(comm(G, comm(G, v)) - e2 * v).ravel() for v in V]).T
    ns = null_space(M, rcond=1e-10)
    W = [sum(ns[i, k] * V[i] for i in range(len(V))) for k in range(ns.shape[1])]
    nG = np.linalg.norm(G)
    out = []
    for s in (1.0, -1.0):
        best = np.inf
        for _ in range(150):
            f = lambda p: (comm(sum(a * w for a, w in zip(p, W)), comm(G, sum(a * w for a, w in zip(p, W)))) - s * G).ravel()
            sol = least_squares(f, rng.normal(size=len(W)) * rng.choice([0.1, 1, 3]))
            best = min(best, np.linalg.norm(f(sol.x)) / nG)
        out.append(best)
    # G-Anteil und Queranteil der quadratischen Abbildung auf Zufallspunkten
    cs = []
    for _ in range(2000):
        p = rng.normal(size=len(W)); A = sum(a * w for a, w in zip(p, W)); K = comm(A, comm(G, A))
        c = np.sum(K * G) / np.sum(G * G)
        cs.append((np.linalg.norm(K - c * G) / (abs(c) * nG + 1e-300)))
    print("  Muster %-18s e^2 = %+d  dim W = %2d  bester Rest s=+1: %.4f, s=-1: %.4f  (1 = Null-Loesung);  kleinstes |quer|/|laengs| auf 2000 Zufallspunkten: %.3f"
          % (str(tuple(gs)), int(round(e2)), len(W), out[0], out[1], min(cs)))
