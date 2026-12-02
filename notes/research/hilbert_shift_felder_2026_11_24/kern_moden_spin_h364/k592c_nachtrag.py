#!/usr/bin/env python3
"""k592c / H364, Nachtrag (nach dem Lauf k592 formuliert): Warum schliessen in gemischten Mustern nur 2 bzw. 6 der u zu
einer su(2)? Je u: Vorzeichen von u^2, Antikommutator {L(e), L(u)}, Art des Schlusses (su(2) oder so(2,1)).
Aufruf: python3 k592c_nachtrag.py > k592c_out.txt"""
import itertools
import numpy as np
from k592_test_h364 import Lm, Rm, mul, einheit, su2_durch

for n in (3, 4):
    for inner in itertools.product((-1, 1), repeat=n - 1):
        gs = inner + (-1,)
        N = 2 ** n; h = N // 2
        e = einheit(N, h)
        for nm, fn in (("L", Lm), ("R", Rm)):
            Me = fn(e, gs)
            zeilen = []
            for a in range(1, N):
                if a == h:
                    continue
                u = einheit(N, a)
                u2 = mul(u, u, gs)[0]
                Mu = fn(u, gs)
                anti = np.max(np.abs(Me @ Mu + Mu @ Me))
                r, s, C = su2_durch(0.5 * Me, 0.5 * Mu)
                art = ("su(2)" if s > 0 else "so(2,1)") if r < 1e-9 else "kein Schluss"
                zeilen.append((a, int(u2), anti < 1e-9, art))
            from collections import Counter
            c = Counter((z[1], z[2], z[3]) for z in zeilen)
            print(f"Muster {gs}, {nm}: (u^2, antikommutiert mit {nm}(e), Art) -> Anzahl: {dict(c)}")
