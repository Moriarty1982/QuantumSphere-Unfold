"""k608b (Gegenprobe zu k608, Test H380): Kernanteil 1/2 als faire Hälfte eines HC des Bestands.
Unabhängige Python-Rechnung (numpy/scipy/sympy, Qiskit falls vorhanden). Produkt wie k550:
(a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)).
Aufruf aus diesem Ordner: python3 k608b_gegenprobe.py > k608b_out.txt
"""
import itertools
import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq

rng = np.random.default_rng(608)
N = 16
PHI = 0.0395773
KER = [0, 8]
REST = [i for i in range(N) if i not in KER]
DEG = 180.0 / np.pi


def conj(x):
    y = -x.copy(); y[0] = x[0]; return y


def mul(x, y):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])


E = np.eye(N)
L8 = np.array([mul(E[8], E[k]) for k in range(N)]).T
R8 = np.array([mul(E[k], E[8]) for k in range(N)]).T
G = -0.5 * L8 - R8
J = np.linalg.inv(L8) @ R8
C = np.diag([1.0] * 8 + [-1.0] * 8)
KC = np.diag([1.0] + [-1.0] * 15)            # volle Konjugation
PSI = np.eye(N)
c3, s3 = np.cos(2 * np.pi / 3), np.sin(2 * np.pi / 3)
for i in range(1, 8):
    PSI[i, i] = c3; PSI[i, 8 + i] = -s3; PSI[8 + i, i] = s3; PSI[8 + i, 8 + i] = c3


def S(t):
    return expm(t * G)


XT = S(np.pi / 3) @ C
CK = np.diag([1.0, -1.0])


def blk(M, idx=KER):
    return M[np.ix_(idx, idx)]


def axes_of(B):
    """Reelle Eigenachsen (Grad mod 180) eines 2x2-Blocks; None bei komplexen Eigenwerten."""
    w, v = np.linalg.eig(B)
    if np.max(np.abs(w.imag)) > 1e-9:
        return None, w
    out = []
    for k in range(2):
        vec = v[:, k].real
        out.append((float(w[k].real), float(np.degrees(np.arctan2(vec[1], vec[0])) % 180.0)))
    return out, w


def fixed_axis(B):
    """Achse (Grad mod 180) des Eigenvektors zum Eigenwert +1 (None falls keiner)."""
    w, v = np.linalg.eig(B)
    for k in range(2):
        if abs(w[k] - 1) < 1e-9:
            vec = v[:, k].real
            return float(np.degrees(np.arctan2(vec[1], vec[0])) % 180.0)
    return None


def r(x, n=6):
    return round(float(x), n) + 0.0


print("=== Grundprüfungen ===")
print("Aut-Test Produkt: |L8 e0 - e8| =", np.linalg.norm(L8[:, 0] - E[8]))
print("G Kernblock:", blk(G).tolist())
print("C Kernblock = diag(1,-1):", np.allclose(blk(C), CK))
print("Psi fixiert Kern:", np.allclose(blk(PSI), np.eye(2)) and np.allclose(PSI[np.ix_(REST, KER)], 0))
print("X_T^2 = 1:", np.allclose(XT @ XT, np.eye(N)))

# ------------------------------------------------------------------ A
print("\n=== A: Fairness des Kerns unter C ===")
ks = np.linspace(0, np.pi, 18001)
wp = lambda k: (1 + np.cos(2 * k)) / 2
# Gewichte direkt aus Projektoren
def wpm(k):
    z = np.zeros(N); z[0] = np.cos(k); z[8] = np.sin(k)
    P = (np.eye(N) + C) / 2; Q = (np.eye(N) - C) / 2
    return np.linalg.norm(P @ z) ** 2, np.linalg.norm(Q @ z) ** 2
maxerr = max(abs(wpm(k)[0] - wp(k)) for k in rng.uniform(0, np.pi, 50))
print("max |w+ - (1+cos2k)/2| (50 Stichproben):", maxerr)
roots = []
f = lambda k: wpm(k)[0] - wpm(k)[1]
for a, b in zip(ks[:-1], ks[1:]):
    if f(a) * f(b) < 0:
        roots.append(brentq(f, a, b, xtol=1e-14))
print("Nullstellen w+ = w- in [0,180) Grad:", [r(np.degrees(x), 9) for x in roots])

errs1, errs2 = [], []
Rm = 2 * np.ones((3, 3)) / 3 - np.eye(3)
for _ in range(1000):
    k = rng.uniform(0, 2 * np.pi); d = rng.uniform(0, 2 * np.pi)
    x = np.array([np.cos(k) + np.cos(d + 2 * np.pi * j / 3) for j in range(3)])
    errs1.append(abs(x @ Rm @ x - 1.5 * np.cos(2 * k)))
    Kk = np.sum(x ** 2) / np.sum(x) ** 2
    errs2.append(abs(Kk - 2 / 3 - (np.tan(k) ** 2 - 1) / 6))
print("max Fehler <x,Rx> - 3/2 cos2k (1000 Stichproben):", max(errs1))
print("max Fehler K - 2/3 - (tan^2 k - 1)/6 (1000 Stichproben):", max(errs2))
try:
    import sympy as sp
    k, d = sp.symbols('k d', real=True)
    xs = [sp.cos(k) + sp.cos(d + 2 * sp.pi * j / 3) for j in range(3)]
    Ks = sum(x ** 2 for x in xs) / sum(xs) ** 2
    ex = sp.simplify(sp.expand_trig(sp.expand(sum(x**2 for x in xs))) )
    Rq = sum(xs[i] * (sp.Rational(2, 3) - (1 if i == 0 else 0)) * xs[0] for i in range(1)) if False else None
    xv = sp.Matrix(xs)
    Rs = sp.Matrix(3, 3, lambda i, j: sp.Rational(2, 3) - (1 if i == j else 0))
    q = (xv.T * Rs * xv)[0]
    e1 = sp.simplify(sp.expand_trig(q - sp.Rational(3, 2) * sp.cos(2 * k)))
    e2 = sp.simplify(sp.expand_trig(sp.expand(sum(x**2 for x in xs)) * 6 * sp.cos(k)**2 - (sp.Rational(2, 3) + (sp.tan(k)**2 - 1) / 6) * 6 * sp.cos(k)**2 * (3 * sp.cos(k))**2 / 6 * 6 / 6))
    # direkter Test der Identität K - 2/3 - (tan^2 k - 1)/6 = 0 (sum x = 3 cos k nach Vereinfachung)
    sx = sp.simplify(sp.expand_trig(sum(xs)))
    sxx = sp.simplify(sp.expand_trig(sp.expand(sum(x**2 for x in xs))))
    Kexpr = sxx / sx ** 2
    e3 = sp.simplify(Kexpr - sp.Rational(2, 3) - (sp.tan(k) ** 2 - 1) / 6)
    print("sympy: sum x =", sx, "; sum x^2 =", sxx)
    print("sympy: <x,Rx> - 3/2 cos2k =", e1)
    print("sympy: K - 2/3 - (tan^2 k - 1)/6 =", e3)
except Exception as ex_:
    print("sympy-Teil nicht ausgeführt:", ex_)

try:
    from qiskit import QuantumCircuit
    from qiskit.quantum_info import Statevector
    print("Qiskit vorhanden, Kern als Qubit cos k|0> + sin k|1>, Messung in Z (C-Basis):")
    mx = 0
    for kk in rng.uniform(0, np.pi, 20):
        qc = QuantumCircuit(1); qc.ry(2 * kk, 0)
        p = Statevector(qc).probabilities()
        mx = max(mx, abs(p[0] - np.cos(kk) ** 2))
    print("  max |p0 - cos^2 k| (20 Stichproben):", mx)
    qc = QuantumCircuit(1); qc.ry(2 * np.pi / 4, 0)
    p = Statevector(qc).probabilities()
    print("  k = pi/4: p0, p1 =", p[0], p[1])
    qc = QuantumCircuit(1); qc.ry(2 * 3 * np.pi / 4, 0)
    p = Statevector(qc).probabilities()
    print("  k = 3pi/4: p0, p1 =", p[0], p[1])
except ImportError:
    print("Qiskit ist nicht installiert: Qiskit-Kontrolle nicht ausgeführt (Statevector von Hand: p0 = cos^2 k).")

# ------------------------------------------------------------------ B1
print("\n=== B1: Wörter der Länge 1..3 ===")
gens = {"L8": L8, "R8": R8, "G": G, "J": J, "C": C, "K": KC, "Psi": PSI,
        "S6": S(np.pi / 6), "S3": S(np.pi / 3), "XT": XT}
names = list(gens)
cnt_all = 0
words = []
for n in (1, 2, 3):
    for w in itertools.product(names, repeat=n):
        cnt_all += 1
        M = np.eye(N)
        for g in w:
            M = M @ gens[g]
        B = blk(M)
        if np.max(np.abs(M[np.ix_(REST, KER)])) > 1e-9 or np.max(np.abs(M[np.ix_(KER, REST)])) > 1e-9:
            continue
        if np.max(np.abs(B)) < 1e-9:
            continue
        if np.max(np.abs(B @ CK + CK @ B)) > 1e-9:
            continue
        words.append(("".join(w) if all(len(g) == 1 for g in w) else "*".join(w), B))
print("Wörter insgesamt:", cnt_all, "; erfüllen Kern fest + nichtnull + antikommutiert mit C:", len(words))
groups = {}
for nm, B in words:
    key = tuple((np.round(B.ravel(), 8) + 0.0).tolist())
    groups.setdefault(key, []).append(nm)
print("verschiedene Kernblöcke:", len(groups))
n45 = []
for gi, (key, nms) in enumerate(sorted(groups.items(), key=lambda kv: (len(kv[1][0]), kv[1][0])), 1):
    B = np.array(key).reshape(2, 2)
    ax, w = axes_of(B)
    shortest = sorted(nms, key=lambda s: (s.count("*"), len(s)))
    print(f"Block {gi}: {B.round(6).tolist()}  Anzahl Wörter {len(nms)}")
    print("   Wörter (bis 8):", shortest[:8])
    if ax is None:
        print("   Typ: Drehung (komplexe Eigenwerte", np.round(w, 6).tolist(), "), keine reellen Achsen")
    else:
        detB = np.linalg.det(B)
        typ = "Spiegelung" if detB < 0 else "reell, det>0"
        print("   Typ:", typ, "; reelle Eigenachsen (Eigenwert, Grad mod 180):", [(r(a), r(b, 4)) for a, b in ax])
        if any(min(abs(b - 45), abs(b - 135)) < 1e-6 for a, b in ax):
            n45.append((shortest[:8], typ))
print("Blöcke mit reeller 45/135-Achse:", len(n45))
for s, t in n45:
    print("   ", t, s)

# ------------------------------------------------------------------ B1b
print("\n=== B1b: Involutionen ===")
cands = {"XT": XT, "L8C": L8 @ C, "R8C": R8 @ C, "JC": J @ C}
for nm, M in cands.items():
    print(f"-- {nm}: M^2=1: {np.allclose(M @ M, np.eye(N))}; M G M = -G: {np.allclose(M @ G @ M, -G)}; "
          f"M J M = J: {np.allclose(M @ J @ M, J)}; M L8 M = -L8: {np.allclose(M @ L8 @ M, -L8)}")
    print("   Fehler:", r(np.abs(M @ M - np.eye(N)).max(), 12), r(np.abs(M @ G @ M + G).max(), 12),
          r(np.abs(M @ J @ M - J).max(), 12), r(np.abs(M @ L8 @ M + L8).max(), 12))
    ka = fixed_axis(blk(M))
    print("   Kern: Achse (Eigenwert +1):", None if ka is None else r(ka, 6), "Grad")
    das = []
    for i in range(1, 8):
        idx = [i, 8 + i]
        leak = np.abs(M[:, idx]).max() if False else np.abs(np.delete(M[:, idx], idx, axis=0)).max()
        a_ = fixed_axis(blk(M, idx))
        das.append(a_)
        print(f"   Ebene {i}: Leck {leak:.1e}; Achse {None if a_ is None else r(a_, 6)}")
    ok = all(a_ is not None and abs(((a_ - das[0] + 90) % 180) - 90) < 1e-6 for a_ in das)
    print("   alle 7 Ebenen gleiche Achse:", ok)

# ------------------------------------------------------------------ B3
print("\n=== B3: T(a,b) = exp(a L8 + b R8) C ===")
mx = [0, 0, 0, 0]
for _ in range(20):
    a, b = rng.uniform(-3, 3, 2)
    T = expm(a * L8 + b * R8) @ C
    mx[0] = max(mx[0], np.abs(T @ T - np.eye(N)).max())
    mx[1] = max(mx[1], np.abs(T @ G @ T + G).max())
    ka = fixed_axis(blk(T))
    da = [fixed_axis(blk(T, [i, 8 + i])) for i in range(1, 8)]
    dd = lambda x, y: abs(((x - y + 90) % 180) - 90)
    mx[2] = max(mx[2], dd(ka, np.degrees((a + b) / 2) % 180))
    mx[3] = max(mx[3], max(dd(x, np.degrees((b - a) / 2) % 180) for x in da))
print("max |T^2-1|, |TGT+G| (20 Stichproben):", mx[0], mx[1])
print("max Abweichung Kernachse von (a+b)/2 [Grad]:", mx[2], "; Richtungsachse von (b-a)/2 [Grad]:", mx[3])

print("Spin-Lift-Familie S(t) C: Kernachse und Richtungsachse")
for tdeg in (0, 30, 60, 90, 120, 180, 240):
    t = np.radians(tdeg); M = S(t) @ C
    print(f"   t={tdeg:4d} Grad: Kernachse {r(fixed_axis(blk(M)), 5)}, Richtungsachse {r(fixed_axis(blk(M, [1, 9])), 5)}")
# Kernachse = 45 mod 90 <=> Kernblock[0,0] = 0
f = lambda t: blk(S(t) @ C)[0, 0]
tg = np.linspace(0, 8 * np.pi, 8001)
roots = []
for a, b in zip(tg[:-1], tg[1:]):
    if f(a) * f(b) < 0:
        roots.append(brentq(f, a, b, xtol=1e-14))
dirset = set()
print("Wurzeln t (Grad) mit Kernachse = 45 mod 90 in [0, 8pi]:")
for t in roots:
    M = S(t) @ C
    ka = fixed_axis(blk(M)); da = [fixed_axis(blk(M, [i, 8 + i])) for i in range(1, 8)]
    print(f"   t={r(np.degrees(t), 5)}: Kernachse {r(ka, 5)}, Richtungsachsen {sorted(set(r(x, 4) for x in da))}")
    dirset.update(r(x, 3) for x in da)
print("Richtungsachsen insgesamt:", sorted(dirset))
print("Baumachsen 15,45,...,165 erreicht:", sorted(dirset) == [15.0 + 30 * i for i in range(6)])

delta = np.pi / 12 - PHI
b_ = np.pi / 4 + delta; a_ = np.pi / 4 - delta
print(f"phi={PHI}, delta=pi/12-phi={delta}: a+b=pi/2, b-a=2delta -> a={a_:.8f}, b={b_:.8f}, b/a={b_ / a_:.6f}")
T = expm(a_ * L8 + b_ * R8) @ C
print("   Kontrolle: Kernachse", r(fixed_axis(blk(T)), 6), "Grad; Richtungsachse", r(fixed_axis(blk(T, [1, 9])), 6),
      "Grad; delta in Grad", r(np.degrees(delta), 6))

# ------------------------------------------------------------------ B2
print("\n=== B2: S(t) e0, Kernkomponenten ===")
e0 = E[0]
def kern_info(t):
    v = S(t) @ e0
    return v[0], v[8], np.degrees(np.arctan2(v[8], v[0])), np.linalg.norm(v[REST])
lnh = 0.5 * np.log(3)
for lab, t in [("pi/6", np.pi / 6), ("pi/3", np.pi / 3), ("(3/2)(1/2 ln3)", 1.5 * lnh), ("-pi/6", -np.pi / 6)]:
    c0, c8, ang, out = kern_info(t)
    print(f"t={lab} ({t:.8f}): e0-Komp {c0:.8f}, e8-Komp {c8:.8f}, Kernwinkel {ang:.6f} Grad, Rest-Norm {out:.2e}, w+=cos^2 {np.cos(np.radians(ang)) ** 2:.8f}")
b = 0.5494056
print("Kernwinkel 3t/2 -> t für Zielwinkel; w+ = cos^2(Winkel):")
for lab, ang in [("Drehung um 1/2 ln3", lnh), ("arctan(4/5)", np.arctan(4 / 5)),
                 ("arctan(2b/(1+b^2)), b=0.5494056", np.arctan(2 * b / (1 + b * b))),
                 ("arctan(1)", np.arctan(1.0)), ("arctan(1/2)", np.arctan(0.5))]:
    t = 2 * ang / 3
    c0, c8, a2, out = kern_info(t)
    print(f"   {lab}: Winkel {np.degrees(ang):.6f} Grad (Rückrechnung S(t): {a2:.6f}), t={t:.8f}, w+={np.cos(ang) ** 2:.8f}, w+-1/2={np.cos(ang) ** 2 - .5:+.3e}")

# ------------------------------------------------------------------ C
print("\n=== C: Datenkern ===")
K0, sK = 0.66666446, 0.00000508
c2 = 1 / (2 * (3 * K0 - 1))
sc2 = 6 / (6 * K0 - 2) ** 2 * sK
kk = np.degrees(np.arccos(np.sqrt(c2)))
print(f"K = {K0} +- {sK}")
print(f"cos^2 k = 1/(2(3K-1)) = {c2:.8f} +- {sc2:.3e}")
print(f"w+ - 1/2 = {c2 - .5:.3e}  = {(c2 - .5) / sc2:.3f} sigma")
print(f"Kernwinkel k = {kk:.5f} Grad (Abstand von 45 Grad: {kk - 45:+.5f} Grad)")
