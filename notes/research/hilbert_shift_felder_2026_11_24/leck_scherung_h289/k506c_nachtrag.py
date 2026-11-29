"""H289 (k506c): Nachtrag zur Erkundung der Leck-Scherung. NACHTRAEGLICH: alle Fragen hier sind erst nach dem Lauf von k506 gestellt
(Anlass: Kommutant der Dimension 6, Lie-Algebra der Dimension 96, D(phi) identisch null). Aufruf ohne Argumente; Ausgabe k506c_out.txt."""
import itertools
from collections import Counter
import numpy as np

rng = np.random.default_rng(5063)
TOL = 1e-9
R2 = np.sqrt(2.0)


def conj(x):
    y = -x.copy(); y[0] = x[0]
    return y


def mul(x, y, gs):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    g = gs[-1]; inner = gs[:-1]
    return np.concatenate([mul(a, c, inner) + g * mul(conj(d), b, inner), mul(d, a, inner) + mul(b, conj(c), inner)])


def tensor(gs):
    dim = 2 ** len(gs)
    E = np.eye(dim)
    T = np.zeros((dim, dim, dim))
    for i in range(dim):
        for j in range(dim):
            T[i, j] = mul(E[i], E[j], gs)
    return T


def Lm(u, T):
    return np.einsum("i,ijk->kj", u, T)


def Rm(u, T):
    return np.einsum("i,jik->kj", u, T)


def rang(M, tol=TOL):
    s = np.linalg.svd(M, compute_uv=False)
    return int((s > tol * max(1.0, s.max())).sum())


def huelle(mats):
    return rang(np.array([m.reshape(-1) for m in mats]), 1e-8)


GS4 = (-1,) * 4
T4 = tensor(GS4)
E = np.eye(16)
nz = [(a, b, s) for a in range(1, 8) for b in range(9, 16) if b != a + 8 for s in (1, -1)]
vec = {t: (E[t[0]] + t[2] * E[t[1]]) / R2 for t in nz}
Lz = {t: Lm(vec[t], T4) for t in nz}
paare = [(p, q) for p in nz for q in nz if np.abs(Lz[p] @ vec[q]).max() < TOL]
Ms = [Lz[p] @ Lz[q] for p, q in paare]
print("H289 (k506c)  Nachtrag (nachtraeglich, nicht vorab festgelegt)")
print(f"Paare: {len(paare)}")

# ------------------------------------------------------------ N1 komplexe Struktur
J = np.zeros((16, 16))
for i in range(1, 8):
    J[8 + i, i] = 1; J[i, 8 + i] = -1          # (a, b) -> (-b, a) auf den Imaginaerteilen; 0 auf span(1, e8)
L8, R8 = Lm(E[8], T4), Rm(E[8], T4)
Pi = np.diag([0.0] + [1.0] * 7 + [0.0] + [1.0] * 7)
print("\nN1  Komplexe Struktur auf den 14 Richtungen ausserhalb von span(1, e8)")
print(f"    J: (a, b) -> (-b, a); J^2 = -1 auf den 14 Richtungen: {np.abs(J @ J + Pi).max() < TOL}; J = psi(90 Grad) dort")
print(f"    L_e8 auf den 14 Richtungen = {'+' if np.abs(L8 @ Pi - J).max() < TOL else '-' if np.abs(L8 @ Pi + J).max() < TOL else '?'}J; R_e8 = {'+' if np.abs(R8 @ Pi - J).max() < TOL else '-' if np.abs(R8 @ Pi + J).max() < TOL else '?'}J")
print(f"    [J, M] = 0 fuer alle 336: groesste Abweichung {max(np.abs(J @ M - M @ J).max() for M in Ms):.1e}; M verschwindet auf span(1, e8) und bildet nicht dorthin ab: {max(np.abs(M[:, [0, 8]]).max() + np.abs(M[[0, 8], :]).max() for M in Ms):.1e}")
print(f"    komplexe Spur: max |tr M| = {max(abs(np.trace(M)) for M in Ms):.1e}, max |tr(J M)| = {max(abs(np.trace(J @ M)) for M in Ms):.1e}")


def psi(phi):
    return np.eye(16) + np.sin(phi) * J + (np.cos(phi) - 1) * Pi


ab = 0.0
for p, q in paare[::7]:
    for ph in (0.3, 1.1, 2.0, 4.4):
        P = psi(ph)
        ab = max(ab, np.abs(Lm(P @ vec[p], T4) @ Lm(P @ vec[q], T4) - Lz[p] @ Lz[q]).max())
print(f"    Phaseninvarianz M(e^(i phi) x, e^(i phi) y) = M(x, y): groesste Abweichung {ab:.1e}")
# getrennte Phasen
p0, q0 = (1, 10, 1), (4, 15, -1)
M0 = Lz[p0] @ Lz[q0]
for (f1, f2) in ((0.5, 0.0), (0.0, 0.5), (0.5, -0.5)):
    Ma = Lm(psi(f1) @ vec[p0], T4) @ Lm(psi(f2) @ vec[q0], T4)
    prod = np.abs(mul(psi(f1) @ vec[p0], psi(f2) @ vec[q0], GS4)).max()
    # Ma = e^{i g} M ?  suche g
    best = min(((np.abs(Ma - (np.cos(g) * M0 + np.sin(g) * J @ M0)).max(), g) for g in np.linspace(-np.pi, np.pi, 7201)))
    print(f"    getrennte Phasen ({f1}, {f2}) fuer (x, y): |x y| = {prod:.1e}; beste Anpassung M -> e^(i g) M: g = {best[1]:+.4f}, Rest {best[0]:.1e} (kein blosser Phasenfaktor; nur die gemeinsame Phase laesst M fest)")
print(f"    verschiedene Abbildungen unter den 336: {len({tuple(np.round(M.reshape(-1), 6)) for M in Ms})}")
# komplexer Jordan-Typ: Raenge ueber C = reelle Raenge / 2
rk = [rang(np.linalg.matrix_power(M0, k)) // 2 for k in (1, 2, 3)]
print(f"    komplexe Raenge von M, M^2, M^3 auf C^7: {rk} => komplexer Jordan-Typ (3, 2, 2)")
# Nullteiler = Nullvektoren der komplexen Quadrik w.w = 0
cnt = Counter()
for _ in range(2000):
    w = rng.normal(size=16); w[0] = 0; w[8] = 0
    a, b = w[1:8], w[9:16]
    if rng.random() < 0.5:                         # Nullvektor erzwingen
        b = b - (a @ b) / (a @ a) * a; b *= np.linalg.norm(a) / np.linalg.norm(b); w[9:16] = b
    q = complex(a @ a - b @ b, 2 * a @ b)
    cnt[(abs(q) < 1e-9, rang(Lm(w, T4)) < 16)] += 1
print(f"    (w.w = 0 als komplexe quadratische Form, L_w hat Kern): {dict(cnt)}  => Nullteiler = Nullvektoren (Moreno, H139, hier in komplexer Sprache)")

# ------------------------------------------------------------ N2 Lie-Algebra
def lie_abschluss(gens):
    basis = []; mats = []

    def dazu(Mat):
        v = Mat.reshape(-1).copy()
        for _ in range(2):
            for b in basis:
                v -= (b @ v) * b
        n = np.linalg.norm(v)
        if n > 1e-7 * max(1.0, np.linalg.norm(Mat)):
            basis.append(v / n); mats.append((v / n).reshape(16, 16))
    for g in gens:
        dazu(g)
    erz = list(mats); i = 0
    while i < len(mats):
        for g in erz:
            dazu(g @ mats[i] - mats[i] @ g)
        i += 1
    return mats


mats = lie_abschluss(Ms)
print("\nN2  Die von den Scherungen erzeugte Lie-Algebra")
print(f"    Dimension {len(mats)}; alle Elemente vertauschen mit J: {max(np.abs(J @ m - m @ J).max() for m in mats):.1e}; komplex spurfrei: {max(abs(np.trace(m)) + abs(np.trace(J @ m)) for m in mats):.1e};"
      f" verschwinden auf span(1, e8): {max(np.abs(m[:, [0, 8]]).max() + np.abs(m[[0, 8], :]).max() for m in mats):.1e}")
print("    sl(7, C) hat die reelle Dimension 2 * 48 = 96. Enthalten und gleiche Dimension => die Lie-Algebra ist sl(7, C) auf C^7 = Im(O) (x) C.")
anti = huelle([m - m.T for m in mats]); sym = huelle([m + m.T for m in mats])
print(f"    antisymmetrischer Teil (kompakt, su(7)): Dimension {anti}; symmetrischer Teil: {sym}")
# g2
T3 = tensor((-1,) * 3)
E8 = np.eye(8)
der = []
for a in range(1, 8):
    for b in range(a + 1, 8):
        La, Lb, Ra, Rb = Lm(E8[a], T3), Lm(E8[b], T3), Rm(E8[a], T3), Rm(E8[b], T3)
        der.append((La @ Lb - Lb @ La) + (La @ Rb - Rb @ La) + (Ra @ Rb - Rb @ Ra))
print(f"    Ableitungen von O (D_ab): Dimension der Huelle {huelle(der)} (g2 = 14)")
g2 = []
for D in der:
    big = np.zeros((16, 16)); big[:8, :8] = D; big[8:, 8:] = D
    g2 += [big, J @ big]
print(f"    g2 (x) C auf C^7: reelle Dimension {huelle(g2)}; in der Lie-Algebra enthalten: {huelle(mats + g2) == len(mats)}")
in_g2 = sum(1 for M in Ms if huelle(g2 + [M]) == huelle(g2))
print(f"    Scherungen M, die selbst in g2 (x) C liegen: {in_g2} von {len(Ms)}; lineare Huelle der 336 M: {huelle(Ms)}; Huelle zusammen mit g2 (x) C: {huelle(Ms + g2)}")
so7 = []
for a in range(1, 8):
    for b in range(a + 1, 8):
        A = np.zeros((16, 16)); A[a, b] = 1; A[b, a] = -1; A[8 + a, 8 + b] = 1; A[8 + b, 8 + a] = -1
        so7 += [A, J @ A]
in_so7 = sum(1 for M in Ms if huelle(so7 + [M]) == huelle(so7))
print(f"    Scherungen in so(7, C) (erhalten die komplexe quadratische Form): {in_so7} von {len(Ms)}")
# Vergleich: Jordan-Typen der nilpotenten Bahnen von g2 in der 7-dim. Darstellung (Literatur): (2,2,1,1,1), (3,2,2), (3,3,1), (7)
print("    Zum Vergleich (Literatur, nicht gerechnet): die nilpotenten Bahnen von g2 haben in der 7-dimensionalen Darstellung die Jordan-Typen")
print("    (2,2,1,1,1), (3,2,2), (3,3,1), (7). Der Typ (3,2,2) der Leck-Scherung ist der Typ der Bahn zur kurzen Wurzel.")

# ------------------------------------------------------------ N3 Lage von Bild(M^2)
print("\nN3  Bild und Quelle von M^2 als Nullteiler")
c3 = Counter()
for p, q in paare:
    x, y = vec[p], vec[q]
    N = np.linalg.matrix_power(Lz[p] @ Lz[q], 2)
    u, s, vt = np.linalg.svd(N)
    w = u[:, 0]; wq = vt[0]
    isnull = rang(Lm(w, T4)) < 16
    c3[(f"Bild ist Nullteiler: {isnull}", f"w y = 0: {np.abs(mul(w, y, GS4)).max() < 1e-9}", f"w x = 0: {np.abs(mul(w, x, GS4)).max() < 1e-9}",
        f"Quelle w' mit w' x = 0: {np.abs(mul(wq, x, GS4)).max() < 1e-9}", f"w' y = 0: {np.abs(mul(wq, y, GS4)).max() < 1e-9}",
        f"w' = konjugiert zu w (b -> -b): {min(np.abs(np.abs(wq[1:8] @ w[1:8]) + np.abs(wq[9:16] @ w[9:16]) - 1), 1) < 1e-9 and abs(wq[1:8] @ w[1:8] + wq[9:16] @ w[9:16]) < 1e-9}")] += 1
for k_, v_ in c3.items():
    print(f"    {v_} Paare: {k_}")

# ------------------------------------------------------------ N4 Spin-1/2-Anteil als Einbahn-Teil
print("\nN4  Der Spin-1/2-Anteil von M als Einbahn-Teil einer Wandalgebra (ohne Projektor von aussen: Projektor ist ein Polynom in M, M^T)")
c4 = Counter()
for p, q in paare:
    M = Lz[p] @ Lz[q]
    H = M @ M.T - M.T @ M                      # c = 2, also h = H
    Cas = H @ H / 4 + (M @ M.T + M.T @ M) / 2
    w_, U_ = np.linalg.eigh((Cas + Cas.T) / 2)
    Uh = U_[:, np.abs(w_ - 0.75) < 1e-6]
    Ph = Uh @ Uh.T
    n = M @ Ph
    ok = (bool(np.abs(n @ n).max() < TOL), bool(np.abs(n @ n.T @ n - n).max() < 1e-9), rang(n), bool(np.abs(Ph @ M - M @ Ph).max() < 1e-9))
    c4[ok] += 1
print(f"    (n+^2 = 0, n+ n+^T n+ = n+ mit Faktor 1, Rang, Projektor vertauscht mit M): {dict(c4)}")
print("    => auf dem Spin-1/2-Traeger (8 reelle = 4 komplexe Richtungen) ist M selbst der Einbahn-Teil n+ mit Singulaerwert 1 bei N(x) = N(y) = 1.")

# ------------------------------------------------------------ N5 Drei Waende mit Spiegel: Wandalgebra
print("\nN5  Drei Waende mit Spiegel (C2): traegt die Scherung erster Stufe dort ebenfalls eine Wandalgebra?")
for gs in itertools.product((1, -1), repeat=3):
    if all(g == -1 for g in gs):
        continue
    T = tensor(gs); En = np.eye(8)
    cand = [En[a] + s * En[b] for a in range(1, 8) for b in range(a + 1, 8) for s in (1, -1)]
    Ls = [Lm(u, T) for u in cand]
    res = Counter()
    for i in range(len(cand)):
        for j in range(len(cand)):
            if np.abs(Ls[i] @ cand[j]).max() < TOL:
                M = Ls[i] @ Ls[j]
                if rang(M) == 0:
                    continue
                NN = M @ M.T @ M
                c = np.sum(NN * M) / np.sum(M * M)
                sv = tuple(float(v) for v in np.round(np.linalg.svd(M, compute_uv=False)[:rang(M)], 6))
                res[(sv, bool(np.abs(NN - c * M).max() < 1e-9), bool(np.abs(M.T - Ls[j] @ Ls[i]).max() < 1e-9))] += 1
    name = "".join("+" if g > 0 else "-" for g in gs)
    print(f"    {name}: (Singulaerwerte von M, M M^T M = c M, M^T = L_y L_x): {dict(res)}")

# ------------------------------------------------------------ N6 HS(5): Klassen
print("\nN6  HS(5): wo die Scherung verloren geht")
GS5 = (-1,) * 5
T5 = tensor(GS5); E5 = np.eye(32)
cand = [(a, b, s) for a in range(1, 32) for b in range(a + 1, 32) for s in (1, -1)]
X5 = np.array([(E5[a] + s * E5[b]) / R2 for a, b, s in cand])
L5 = np.einsum("ni,ijk->nkj", X5, T5)
kd = np.array([32 - rang(L) for L in L5])


def klasse(a, b):
    """Lage der beiden Indizes: u = 1..15 (innen), m = 16 (neue Wand), o = 17..31 (aussen)."""
    f = lambda i: "i" if i < 16 else ("w" if i == 16 else "a")
    return f(a) + f(b) + ("=" if (b - a) == 16 else "")


kl = Counter()
for n, (a, b, s) in enumerate(cand):
    if kd[n] > 0:
        kl[(klasse(a, b), int(kd[n]))] += 1
print(f"    Nullteiler e_a +- e_b nach Lage der Indizes (i innen 1..15, a aussen 17..31) und Kern-Dimension: {dict(kl)}")
prod = np.einsum("nkj,mj->nmk", L5, X5)
pr5 = np.argwhere(np.abs(prod).max(axis=2) < TOL)
res = Counter()
for i, j in pr5:
    M = L5[i] @ L5[j]
    nil = rang(np.linalg.matrix_power(M, 3)) == 0
    res[(klasse(*cand[i][:2]), klasse(*cand[j][:2]), int(kd[i]), int(kd[j]), "Scherung" if nil else "keine Scherung")] += 1
for k_, v_ in sorted(res.items(), key=lambda kv: (kv[0][4], -kv[1])):
    print(f"    {k_}: {v_}")
tot = len(pr5); nil = sum(v for k_, v in res.items() if k_[4] == "Scherung")
print(f"    zusammen: {nil} von {tot} Paaren geben eine Scherung (M^3 = 0), {tot - nil} nicht")
