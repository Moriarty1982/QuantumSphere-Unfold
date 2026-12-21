"""H620 Nachtrag k893c (nachträglich, ohne Vorab-Kriterium): warum Teil b nach Wortlaut scheitert.
Aufruf aus dem Projektstamm: python -B notes/research/haelfte_kopienschritt_h620/k893c_nachtrag.py"""
import sys, io, contextlib, os, collections
from pathlib import Path
import numpy as np
import sympy as s
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "notes/research/i9_sonden_hc")); os.chdir(ROOT)
with contextlib.redirect_stdout(io.StringIO()):
    from hc_halo import I, K, T, D, B, P
C = s.diag(*([1] * 8 + [-1] * 8)); L = B * C; Z = K * K.T; Q = I - Z
U = -Z + (I + s.sqrt(3) * L) * Q / 2
Dt = D + Z; That = T / s.sqrt(15)
f = (I[:, 2] + I[:, 9]) / s.sqrt(2); l = L * f
print("== Konjugation des Kopienschritts durch die Erzeuger (exakt) ==")
sign = {}
for name, g, gi in [("B", B, B), ("C", C, C), ("D", Dt, Dt), ("T", That, -That)]:
    c = g * U * gi
    rel = "U" if c == U else ("U^-1" if c == U.T else "weder U noch U^-1")
    sign[name] = {"U": 1, "U^-1": -1}.get(rel, 0)
    print("%s U %s^-1 = %s" % (name, name, rel))
print("B, C, D~ lassen span(f,l) fest:", [bool((s.Matrix.hstack(f, l, g * f, g * l)).rank() == 2) for g in (B, C, Dt)], " T:", (s.Matrix.hstack(f, l, That * f, That * l)).rank() == 2)
n = lambda m: np.array(m.evalf(30).tolist(), dtype=float)
gens = {"B": n(B), "C": n(C), "D": n(Dt), "T": n(That), "U": n(U), "u": n(U.T)}
fn, ln_ = n(f)[:, 0], n(l)[:, 0]
r_num = lambda Om: (fn @ Om @ fn) * (ln_ @ Om @ ln_) + (fn @ Om @ ln_) * (ln_ @ Om @ fn)
def e_eff(w):
    """U nach links durchziehen: jedes links stehende B, C, D kehrt das Vorzeichen des Schritts um (nur für T-freie Wörter)."""
    tot = 0; sg = 1
    for ch in w:
        if ch in "BCD": sg *= sign[ch]
        elif ch == "U": tot += sg
        elif ch == "u": tot -= sg
    return tot
level = {"": np.eye(16)}
tab = collections.Counter(); tabT = collections.Counter(); ufree = collections.Counter()
for length in range(1, 6):
    level = {w + a: m @ g for w, m in level.items() for a, g in gens.items()}
    for w, m in level.items():
        v = round(abs(r_num(m)), 9)
        if "U" not in w and "u" not in w: ufree[v] += 1
        if "T" in w:
            tabT[(v == 0.5)] += 1
        else:
            tab[(e_eff(w) % 3 != 0, v)] += 1
print("== T-freie Wörter (Länge 1..5), wirksame Schrittzahl e' (Vorzeichenwechsel hinter B, C, D~) ==")
for key in sorted(tab): print("  e' != 0 mod 3: %s, |r| = %.9f : %d" % (key[0], key[1], tab[key]))
print("== Wörter mit T: |r| = 1/2 ?", dict(tabT))
print("== U-freie Wörter: Verteilung |r| ==")
for v, k_ in sorted(ufree.items()): print("  |r| = %.9f : %d" % (v, k_))
# Wandtausch durch D~ exakt
with contextlib.redirect_stdout(io.StringIO()):
    from i9_halo_frame import left
G = -L / 2 - L * (Z - Q)
V = s.sqrt(2) * (P * f).row_join((I - P) * f); W = L * V; E4 = V.row_join(W)
Ap, Am = [K.T * L * (left(1) + j * left(2)) * G / s.sqrt(2) for j in (1, -1)]
M1, M2 = Am * E4, Ap * Dt * E4
k = (M1 * M2.T) * (M2 * M2.T).inv()
print("== Wandtausch: A- E4 = k A+ D~ E4 mit k =", k.tolist(), "orthogonal:", k.T * k == s.eye(2), "Gleichung exakt:", s.simplify(M1 - k * M2) == s.zeros(2, 4))
print("D~ V = V X ?", Dt * V == V * s.Matrix([[0, 1], [1, 0]]), " D~ V = -V X ?", Dt * V == -V * s.Matrix([[0, 1], [1, 0]]))
