"""H576 (k849c), Nachtrag nach dem Lauf (nachtraeglich, ohne Vorab): alle Klammerungen des Grads 6 gegen die drei Beine aus k842.
Aufruf: python3 k849c_nachtrag.py > k849c_out.txt"""
import runpy, sys, io, itertools
from collections import Counter
import numpy as np
_o = sys.stdout; sys.stdout = io.StringIO(); m = runpy.run_path("k849_test_h576.py"); sys.stdout = _o
ev, fields, wordlist, angle, leg, ray, dfix, deg, PHI = (m[k] for k in ("ev", "fields", "wordlist", "angle", "leg", "ray", "dfix", "deg", "PHI"))
WL = wordlist((2, 4), alltrees=True) + wordlist((6,), alltrees=True)
for lab, d in (("Baum pi/12", np.pi / 12), ("gemessen pi/12 - phi", np.pi / 12 - PHI)):
    F = fields(d); dd = deg(d); W = []; A = []
    for idx, ti, tr in WL:
        w = ev(tr, [F[i] for i in idx]); a = angle(w)
        if a is not None: W.append(w / np.linalg.norm(w)); A.append(round(a, 3) % 180)
    tk = [2 * dd + 270 - 240 * k for k in range(3)]
    print("%s: Grad 2, 4, 6 mit allen Klammerungen: %d reine Kernwoerter; Winkel: %s" % (lab, len(W), dict(sorted(Counter(A).items()))))
    for marks in ((0, 60, 120), (0, 60, 120, (-6 * dd) % 180), (0, 60, 120, (-6 * dd) % 180, (6 * dd) % 180)):
        Js = [leg(tk[i % 3], ((mk - ray(leg(tk[i % 3], 0)) + 90) % 180) - 90) for i, mk in enumerate(marks)]
        print("   Beine mit Kernachsen %s: geschlossen %d/%d" % ([round(float(x), 3) for x in marks], sum(1 for w in W if min(dfix(w, g) for g in Js) < 1e-9), len(W)))
