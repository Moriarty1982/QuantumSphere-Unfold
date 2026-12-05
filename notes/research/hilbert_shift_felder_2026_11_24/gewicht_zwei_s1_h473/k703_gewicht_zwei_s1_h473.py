"""k703 (Test H473): Gewicht 2 aus S1 (J_B = L(e) C) und S6. Vorab: Vorab_H473.md (Commit 3350799).
Wandprodukt wie k591, alle Waende -1. Aufruf aus diesem Ordner: python3 k703_gewicht_zwei_s1_h473.py > k703_out.txt"""
import numpy as np
import sympy as sp


def conj(x):
    y = -x.copy(); y[0] = x[0]; return y


def mul(x, y, gs):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    g = gs[-1]; inner = gs[:-1]
    return np.concatenate([mul(a, c, inner) + g * mul(conj(d), b, inner), mul(d, a, inner) + mul(b, conj(c), inner)])


def LRe(n):
    gs = [-1] * int(np.log2(n)); E = np.eye(n); e = E[n // 2]
    L = np.array([mul(e, E[j], gs) for j in range(n)]).T
    R = np.array([mul(E[j], e, gs) for j in range(n)]).T
    return L, R


print("=" * 100); print("H473 (k703)  Gewicht 2 aus S1 (J_B) und S6"); print("=" * 100)
mats = {}
print("\nK1: J_B G J_B^-1 gegen +-G")
for n in (4, 8, 16):
    L, R = LRe(n); G = -0.5 * L - R; C = np.diag([1] * (n // 2) + [-1] * (n // 2)); JB = L @ C
    mats[n] = (L, R, G, C, JB)
    conjG = JB @ G @ np.linalg.inv(JB)
    print(f"  n={n:2d}: G antisym {np.abs(G+G.T).max():.0e}; |J_B G J_B^-1 + G| = {np.abs(conjG+G).max():.1e}, |... - G| = {np.abs(conjG-G).max():.1e};"
          f" J_B^2 = {'-1' if np.abs(JB@JB+np.eye(n)).max()<1e-12 else ('+1' if np.abs(JB@JB-np.eye(n)).max()<1e-12 else 'anders')};"
          f" J_B orthogonal {np.abs(JB@JB.T-np.eye(n)).max():.0e}; Kernblock J_B = {JB[np.ix_([0,n//2],[0,n//2])].astype(int).tolist()}")


def moden(n, kmax):
    L, R, G, C, JB = mats[n]
    xs = sp.symbols(f'x0:{n}', real=True); X = sp.Matrix(xs)
    w0 = xs[0] + sp.I * xs[n // 2]
    Gs = sp.Matrix(G).applyfunc(sp.nsimplify); Ji = sp.Matrix(np.linalg.inv(JB)).applyfunc(sp.nsimplify)
    lie = lambda f: sp.expand(sum(sp.diff(f, xs[a]) * (Gs * X)[a] for a in range(n)))
    sub = dict(zip(xs, list(Ji * X)))
    for k in range(1, kmax + 1):
        f = w0**k; fb = sp.conjugate(w0)**k
        q = sp.simplify(lie(f) / f); qb = sp.simplify(lie(fb) / fb)
        Jf = sp.expand(f.subs(sub, simultaneous=True))
        ratio = sp.simplify(Jf / sp.expand(fb))
        print(f"  n={n:2d} k={k}: Ladung (Lie-Abl. / f) w0^k: {q}, conj: {qb};  J_B w0^k / conj(w0)^k = {ratio}")


print("\nK2/K3: J_B auf den Extremalen; Ladungen (Lie-Ableitung laengs Gx, rein imaginaer = Frequenz)")
moden(4, 5)
moden(8, 3)
print("  Lesart K3: w0^k und conj(w0)^k haben Frequenz -+3k/2 bezueglich derselben Zeit (Fluss von G); positive Frequenz (S6, Vorzeichen sign(c)) waehlt genau eine.")

print("\nK1-Folge: J_B paart jede Ladungsstufe (Beispiel n = 4, k = 2: alle Monome in w_a, conj w_a)")
L, R, G, C, JB = mats[4]
x = sp.symbols('x0:4', real=True); X = sp.Matrix(x)
wa = [x[0] + sp.I * x[2], x[1] + sp.I * x[3]]   # komplexe Koordinaten: Kern (0, e=2) und Richtungsebene (1, 3)
Gs = sp.Matrix(G).applyfunc(sp.nsimplify)
lie = lambda f: sp.expand(sum(sp.diff(f, x[a]) * (Gs * X)[a] for a in range(4)))
basis = []
for z1 in (wa[0], sp.conjugate(wa[0])):
    for z2 in (wa[0], sp.conjugate(wa[0]), wa[1], sp.conjugate(wa[1])):
        basis.append(sp.expand(z1 * z2))
qs = sorted({sp.simplify(lie(b) / b) for b in basis if b != 0}, key=lambda v: sp.im(v))
print(f"  Ladungen der Monome vom Grad 2 (Auswahl): {qs}")
print("  J_B kehrt G um => jede Ladung q hat ein J_B-Bild mit -q; Paare gibt es auf jeder Stufe, nicht nur bei |q| maximal.")

print("\nK4: harmonische Polynome vom Grad k, die nur vom Kern (x0, x_e) abhaengen")
u, v = sp.symbols('u v', real=True)
for k in range(0, 7):
    cs = sp.symbols(f'c0:{k+1}')
    p = sum(cs[i] * u**i * v**(k - i) for i in range(k + 1))
    lap = sp.expand(sp.diff(p, u, 2) + sp.diff(p, v, 2))
    eqs = sp.Poly(lap, u, v).coeffs() if lap != 0 else []
    sol = sp.linsolve(eqs, cs) if eqs else None
    dim = (k + 1) - (sp.Matrix([[sp.diff(e, c) for c in cs] for e in eqs]).rank() if eqs else 0)
    same = None
    if k >= 1:
        re_, im_ = sp.expand(sp.re(sp.expand((u + sp.I*v)**k))), sp.expand(sp.im(sp.expand((u + sp.I*v)**k)))
        same = all(sp.expand(sp.diff(re_, u, 2) + sp.diff(re_, v, 2)) == 0 for _ in [0]) and all(sp.expand(sp.diff(im_, u, 2) + sp.diff(im_, v, 2)) == 0 for _ in [0])
    print(f"  k={k}: dim = {dim}" + ("" if k == 0 else f"; Re/Im w0^k harmonisch: {same}  (2 unabhaengige => Raum = span(Re, Im w0^k))"))

print("\nK5: Dimension der harmonischen Polynome vom Grad k auf R^m (Kern-Dimension m)")
for m in (1, 2, 3, 4):
    dims = []
    for k in range(0, 6):
        d = sp.binomial(k + m - 1, m - 1) - (sp.binomial(k + m - 3, m - 1) if k >= 2 else 0)
        dims.append(int(d))
    print(f"  m={m}: k=0..5 -> {dims}  konstant fuer k>=1: {len(set(dims[1:])) == 1}")
print("  => Gewicht fuer alle k >= 1 gleich nur bei m = 2 (Kern des Bestands), dort genau 2 je Stufe.")
print("\nEnde k703.")
