#!/usr/bin/env python3
"""k918c (H643), NACHTRÄGLICH (nach dem Lauf k918, ohne Vorab-Notiz): alle vier Vorzeichenvarianten.

Anlass: k918 gab dim span(B49) = 42 statt 49. Die Lesung "Variante 2 = (+,+,-,-)" und die Zuordnung der Namen
(Annahme N) treffen Wilmots Basis also nicht. Hier wird ohne Namen gerechnet: alle 4 x 42 = 168 Elemente.
Aufruf: python k918c_alle_varianten.py [ausgabe.json]
"""
import contextlib
import io
import json
import sys

import sympy as sp

with contextlib.redirect_stdout(io.StringIO()):
    _argv, sys.argv = sys.argv, sys.argv[:1]
    import k918_wilmot_widerspruch as k
    sys.argv = _argv

W = {}


def wert(n, v):
    W[n] = v
    print(f"WERT {n} = {v}")


PAT = {1: (1, 1, 1, 1), 2: (1, 1, -1, -1), 3: (1, -1, 1, -1), 4: (1, -1, -1, 1)}
ALL = {}
for v, f in PAT.items():
    for tab, names, rows in (("12", k.NAMES12, k.R12), ("13", k.NAMES13, k.R13)):
        for n, row in enumerate(rows):
            ALL[f"{names[n]}({v})"] = [(s * f[m], i, j) for m, (s, i, j) in enumerate(row)]
wert("n_elemente", len(ALL))
S = sp.Matrix([k.xvec(k.xmat(r)) for r in ALL.values()])
wert("dim_span_alle_Varianten", S.rank())
# liegt alles in so(7) + so(8)? (Paare innerhalb 1..7 oder innerhalb 8..15)
block = all((i <= 7) == (j <= 7) for r in ALL.values() for (_, i, j) in r)
wert("alle_Paare_in_so7_plus_so8", int(block))
wert("dim_so7_plus_so8", 21 + 28)
ders = [n for n, r in ALL.items() if k.is_der(r)]
wert("anzahl_Derivationen_unter_168", len(ders))
print("   Derivationen:", " ".join(ders))
wert("dim_span168_cap_Der", S.T.rank() + 14 - sp.Matrix.hstack(S.T, k.DERM).rank())
for v in PAT:
    for tab, names in (("12", k.NAMES12), ("13", k.NAMES13)):
        rows = [ALL[f"{c}({v})"] for c in names]
        wert(f"dim_span_T{tab}_var{v}", sp.Matrix([k.xvec(k.xmat(r)) for r in rows]).rank())
for combo in ((1, 2), (1, 3), (1, 4), (1, 2, 3), (1, 2, 3, 4)):
    rows = [ALL[f"{c}({v})"] for v in combo for c in k.NAMES12 + k.NAMES13]
    wert("dim_span_Varianten_" + "".join(map(str, combo)), sp.Matrix([k.xvec(k.xmat(r)) for r in rows]).rank())

# Einteilung e für alle 168 und Zahl der umgedrehten Tripel bei der Drehung um +90°
cnt, flips = {}, {}
for n, r in ALL.items():
    kl = (k.classify(k.rot90(r, 1)), k.classify(k.rot90(r, -1)))
    cnt[kl] = cnt.get(kl, 0) + 1
    t = k.pull_theta(k.rot90(r, 1))
    if set(t) == set(k.TH0):
        nf = sum(1 for key in t if t[key] != k.TH0[key])
        flips[nf] = flips.get(nf, 0) + 1
for kl, c in sorted(cnt.items()):
    wert(f"klasse_{kl[0]}_{kl[1]}", c)
for nf, c in sorted(flips.items()):
    wert(f"elemente_mit_{nf}_umgedrehten_Tripeln", c)

# Stabilisator der Zerlegung: Der liegt in so(7)+so(8)?
inblock = all(all(v == 0 for (v, (i, j)) in zip(list(d), k.PAIRS) if (i <= 7) != (j <= 7)) for d in k.DER)
wert("Der_liegt_in_so7_plus_so8", int(inblock))
if len(sys.argv) > 1:
    json.dump(W, open(sys.argv[1], "w", encoding="utf-8"), indent=1, sort_keys=True)
