"""k535 (Test H311): Kommt die Zwei in K = 2 daher, dass der HC in zwei gleiche Bereiche teilt? Aperiodischer Grenzfall der HC-Runde.
Vorab: Vorab_H311_HC_Zwei_Haelften.md (Commit 7c7c6ee). Wandprodukt wie k452/k504/k505 (Vorzeichenfolge innen zuerst).
Aufruf aus diesem Ordner: python3 k535_test_h311.py > k535_out.txt   (Qiskit optional; ohne Qiskit wird Teil B2 uebersprungen)
"""
import itertools
import numpy as np
from scipy.linalg import expm
from scipy.optimize import fsolve

np.set_printoptions(linewidth=200, suppress=True, precision=6)
TOL = 1e-9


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


def LR(gs):
    dim = 2 ** len(gs)
    E = np.eye(dim)
    T = np.zeros((dim, dim, dim))
    for i in range(dim):
        for j in range(dim):
            T[i, j] = mul(E[i], E[j], gs)
    L = [np.einsum("i,ijk->kj", E[a], T) for a in range(dim)]
    R = [np.einsum("i,jik->kj", E[a], T) for a in range(dim)]
    return L, R


print("=" * 118)
print("H311 (k535)  HC teilt in zwei Haelften: die Zwei in K = 2, aperiodischer Grenzfall der HC-Runde, Schleifen des Bestands")
print("=" * 118)

# ------------------------------------------------------------------ Teil A
print("\nTeil A (nicht blind): Algebra")
# Zwei-Wand-Algebra, Muster (innen -, aussen +): i = e1 (i^2 = -1), j = e2 (j^2 = +1), k = j i
L, R = LR([-1, 1])
E4 = np.eye(4)
one, ei, ej = E4[0], E4[1], E4[2]
ek = mul(ej, ei, [-1, 1])
sq = lambda u: mul(u, u, [-1, 1])
print(f"  Quadrate: i^2 = {sq(ei)[0]:+.0f}, j^2 = {sq(ej)[0]:+.0f}, k^2 = {sq(ek)[0]:+.0f} (k = j i)")
print("  Projektor e+ = c + d j, e+^2 = e+  <=>  c^2 + d^2 = c, 2cd = d  <=>  (c, d) = (1/2, +-1/2) (oder trivial 0, 1): zwei gleiche Bereiche")
ep = 0.5 * (one + ej); em = 0.5 * (one - ej)
m2 = lambda a, b: mul(a, b, [-1, 1])
npl = m2(m2(em, ei), ep); nmi = m2(m2(ep, ei), em)
print(f"  n+ = e- i e+ = {npl} = i e+ : {np.allclose(npl, m2(ei, ep))};  = 1/2 (i - k): {np.allclose(npl, 0.5 * (ei - ek))}")
print(f"  n+^2 = {sq(npl)}, n-^2 = {sq(nmi)};  [j, n+] = {m2(ej, npl) - m2(npl, ej)} = -2 n+: {np.allclose(m2(ej, npl) - m2(npl, ej), -2 * npl)};"
      f"  [j, n-] = +2 n-: {np.allclose(m2(ej, nmi) - m2(nmi, ej), 2 * nmi)}")
print("  unscharfer HC  E = p e+ + q e-:  (i E)^2 = -p q")
for p, q in ((1, 0), (1, 0.0018), (1, 0.5), (1, 1), (1, -0.0042), (1, 0.0086)):
    u = m2(ei, p * ep + q * em)
    print(f"    p = {p}, q = {q:+.4f}: (iE)^2 = {sq(u)[0]:+.6f}  (Rest gegen -pq: {abs(sq(u)[0] + p * q):.1e}; uebrige Komponenten {np.abs(sq(u)[1:]).max():.1e})")

print("\n  Alle Muster mit 2 bis 4 Waenden: Einheiten X, die ueber den Projektor fuehren (kein Diagonalblock), (L_X C)^2 = 0, gleiche Anteile")
print("  Spalten: Muster | e^2 | Projektor | Rang C : Rang 1-C | ungerade Einheiten | max |(L_X C)^2| | max |(L_X Gam)^2 + L_X^2| (Typwechsel)")
tot = 0; worstA = 0.0
for n in (2, 3, 4):
    for gs in itertools.product([-1, 1], repeat=n):
        L, R = LR(list(gs)); dim = 2 ** n; h = dim // 2; I = np.eye(dim)
        e2 = L[h][0, h]
        projs = []
        Jm = np.linalg.inv(L[h]) @ R[h]
        if np.abs(Jm @ Jm - I).max() < 1e-12 and np.abs(Jm - I).max() > 1e-12 and np.abs(Jm + I).max() > 1e-12:
            projs.append(("C_J = (1+J)/2", 0.5 * (I + Jm)))
        if e2 > 0:
            projs.append(("C_L = (1+L(e))/2", 0.5 * (I + L[h])))
        for name, C in projs:
            Gam = 2 * C - I
            odd = [a for a in range(1, dim) if np.abs(C @ L[a] @ C).max() < 1e-12 and np.abs((I - C) @ L[a] @ (I - C)).max() < 1e-12]
            w1 = max([np.abs(L[a] @ C @ L[a] @ C).max() for a in odd], default=0.0)
            w2 = max([np.abs((L[a] @ Gam) @ (L[a] @ Gam) + L[a] @ L[a]).max() for a in odd], default=0.0)
            worstA = max(worstA, w1, w2); tot += 1
            mus = "(" + ",".join("+" if s > 0 else "-" for s in gs) + ")"
            print(f"  {mus:10s} | {e2:+.0f} | {name:16s} | {np.linalg.matrix_rank(C)} : {np.linalg.matrix_rank(I - C)} | {len(odd):2d} | {w1:.1e} | {w2:.1e}")
print(f"  Faelle: {tot}; groesster Rest: {worstA:.1e}")

# ------------------------------------------------------------------ Teil B
print("\nTeil B: Runde mit HC-Staerke d auf der Scheibe (b_S, b_C):  M = (1-x) diag(1-d, 1) Rot(2 alpha)")


def rot(t):
    return np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])


def Mlin(x, al, d):
    return (1 - x) * np.diag([1 - d, 1.0]) @ rot(2 * al)


def klass(M):
    tr = np.trace(M); det = np.linalg.det(M); disc = tr * tr - 4 * det
    lam = tr / 2
    jord = abs(disc) < 1e-10 and np.abs(M - lam * np.eye(len(M))).max() > 1e-8
    typ = "aperiodisch (Jordan-Block)" if jord else ("doppelt, diagonal" if abs(disc) < 1e-10 else ("schwingend" if disc < 0 else "kriechend"))
    return disc, typ


print("  B1 Bedingung fuer den Grenzfall: sin 2alpha = d/(2-d)")
for d in (1.0, 0.9, 0.75, 0.5, 0.25, 0.1, 0.01):
    al = 0.5 * np.arcsin(d / (2 - d))
    disc, typ = klass(Mlin(1 / 3, al, d))
    lo, _ = klass(Mlin(1 / 3, al * 0.98, d)); hi, _ = klass(Mlin(1 / 3, al * 1.02, d))
    print(f"    d = {d:5.2f}: 2alpha* = {np.degrees(2*al):9.5f} Grad, Diskriminante {disc:+.1e} ({typ}); darunter {lo:+.2e}, darueber {hi:+.2e}; d/(2 alpha*) = {d/(2*al):.5f}")
print("    d = 1: 2alpha* = 90 Grad <=> der gedrehte Zustand trifft den HC mit p+ = (1 + cos 2alpha)/2 = 1/2 (zwei gleiche Bereiche)")
print("  B1 Wachstum im Grenzfall (d = 0,5; x = 1/3; 20 Runden): M^n = lam^n (1 + n N)")
d = 0.5; al = 0.5 * np.arcsin(d / (2 - d)); M = Mlin(1 / 3, al, d); lam = np.trace(M) / 2; N = M / lam - np.eye(2)
worst = max(np.abs(np.linalg.matrix_power(M, n) / lam ** n - (np.eye(2) + n * N)).max() for n in range(1, 21))
print(f"    N^2 = {np.abs(N @ N).max():.1e}; groesster Rest von M^n/lam^n - (1 + nN), n <= 20: {worst:.1e}")
v0 = np.linalg.svd(N)[2][1]  # Kern von N
w0 = np.array([-v0[1], v0[0]])
vals = []
for n in (1, 2, 5, 10, 20):
    vn = np.linalg.matrix_power(M, n) @ w0
    vals.append((n, (vn @ v0) / (vn @ w0)))
print("    Verhaeltnis (Anteil laengs Kern)/(Anteil quer) nach n Runden: " + ", ".join(f"n={n}: {r:+.6f}" for n, r in vals) + f"  (Schritt {vals[0][1]:+.6f} je Runde, linear)")
print("  B1 stetiger Grenzfall: A = [[-kappa-g, -omega], [omega, -g]]; spurfreier Teil^2 = (kappa^2/4 - omega^2) 1")
for kap in (1.0, 2.0, 3.0):
    A0 = np.array([[-kap / 2, -1.0], [1.0, kap / 2]])
    print(f"    kappa/omega = {kap}: A0^2 = {(A0 @ A0)[0,0]:+.4f} * 1  -> {'schwingend' if kap < 2 else ('Grenzfall, u^2 = 0' if kap == 2 else 'kriechend')}")

print("  B2 Kontrolle mit Qiskit (Dichtematrix exakt): RY(2 alpha), Phasenflip-Kanal in der X-Basis mit p = d/2, Ersetzung durch |+> mit Anteil x")
try:
    from qiskit import QuantumCircuit
    from qiskit.quantum_info import DensityMatrix, Kraus, Operator, Pauli
    import qiskit

    def runde_qiskit(b, al, d, x):
        rho = 0.5 * (np.eye(2) + b[0] * Pauli("Z").to_matrix() + b[1] * Pauli("X").to_matrix())
        qc = QuantumCircuit(1); qc.ry(2 * al, 0)
        dm = DensityMatrix(rho).evolve(Operator(qc))
        X = Pauli("X").to_matrix()
        dm = dm.evolve(Kraus([np.sqrt(1 - d / 2) * np.eye(2), np.sqrt(d / 2) * X]))
        plus = 0.5 * np.array([[1, 1], [1, 1]])
        r = (1 - x) * dm.data + x * plus
        return np.array([np.trace(r @ Pauli("Z").to_matrix()).real, np.trace(r @ X).real])

    worst = 0.0
    rng = np.random.default_rng(535)
    for _ in range(200):
        b = rng.uniform(-0.6, 0.6, 2); al = rng.uniform(0, np.pi); d = rng.uniform(0, 1); x = rng.uniform(0, 1)
        # RY(2 alpha) dreht den Bloch-Vektor in der (Z, X)-Ebene um 2 alpha: (b_S, b_C) -> Rot(-2alpha)^T ...; Vorzeichen per Vergleich
        f1 = Mlin(x, al, d) @ b + np.array([0, x]); f2 = Mlin(x, -al, d) @ b + np.array([0, x])
        q = runde_qiskit(b, al, d, x)
        worst = max(worst, min(np.abs(q - f1).max(), np.abs(q - f2).max()))
    print(f"    Qiskit {qiskit.__version__}: 200 zufaellige Runden, groesste Abweichung Schaltung gegen Formel: {worst:.1e}")
    print("    Hinweis: Der Austausch ist hier der Ersetzungskanal (1-x) rho + x |+><+|. Der Teil-SWAP aus k395 hat zusaetzlich einen")
    print("    Kommutator-Term, der b_S und b_y mischt; er ist fuer d = 1 (Bestand) ohne Wirkung, fuer d < 1 siehe Teil C3.")
except Exception as ex:  # pragma: no cover
    print(f"    Qiskit nicht verfuegbar ({type(ex).__name__}); Teil B2 uebersprungen.")

# ------------------------------------------------------------------ Teil C
print("\nTeil C (blind): Schleifen des Bestands (k395), erweitert nur um die HC-Staerke d; Rueckkopplung ueber b = b_C")


def runde(b, d, loop):
    bc = b[1]
    if loop == "L0":
        x, al = 1 / 3, np.pi / 6
    elif loop == "L2":
        x, al = (1 - bc) / (1 + bc), np.pi / 6
    else:
        x = (1 - bc) / (1 + bc); al = np.arctan(np.sqrt(max(x, 0.0)))
    return Mlin(x, al, d) @ b + np.array([0, x])


def jac(f, b, h=1e-6):
    Jm = np.zeros((len(b), len(b)))
    for i in range(len(b)):
        e = np.zeros(len(b)); e[i] = h
        Jm[:, i] = (f(b + e) - f(b - e)) / (2 * h)
    return Jm


print(f"  {'Schleife':8s} {'d':>5s} {'Fixpunkt (b_S, b_C)':>26s} {'Eigenwerte':>30s} {'Diskriminante':>14s}  Typ")
erg_c = {}
for loop in ("L0", "L2", "L3"):
    for d in (1.0, 0.9, 0.75, 0.5, 0.25, 0.1):
        f = lambda b: runde(b, d, loop)
        best = None
        for start in ((0.0, 0.5), (0.1, 0.4), (-0.2, 0.6), (0.3, 0.3)):
            sol, info, ier, _ = fsolve(lambda b: f(b) - b, np.array(start), full_output=True, xtol=1e-14)
            if ier == 1 and 0 < sol[1] < 0.999 and np.abs(f(sol) - sol).max() < 1e-12:
                best = sol; break
        if best is None:
            print(f"  {loop:8s} {d:5.2f}   kein innerer Fixpunkt gefunden"); continue
        Jm = jac(f, best)
        ev = np.linalg.eigvals(Jm)
        disc = np.trace(Jm) ** 2 - 4 * np.linalg.det(Jm)
        jord = abs(disc) < 1e-8 and np.abs(Jm - np.trace(Jm) / 2 * np.eye(2)).max() > 1e-6
        typ = "Jordan-Block (aperiodisch)" if jord else ("schwingend" if disc < -1e-8 else ("kriechend" if disc > 1e-8 else "doppelt, diagonal"))
        erg_c[(loop, d)] = (best, Jm, disc, jord)
        print(f"  {loop:8s} {d:5.2f} {np.array2string(best, precision=8):>26s} {np.array2string(ev, precision=6):>30s} {disc:+14.3e}  {typ}")
J3 = erg_c[("L3", 1.0)][1]
print(f"  Jacobi-Matrix L3, d = 1: {np.array2string(J3, precision=8).replace(chr(10), ' ')};  J^2 = {np.abs(J3 @ J3).max():.1e};  Betrag des Eintrags gegen 1/sqrt(3) = {1/np.sqrt(3):.8f}")
J2 = erg_c[("L2", 1.0)][1]; J0 = erg_c[("L0", 1.0)][1]
print(f"  Jacobi-Matrix L2, d = 1: {np.array2string(J2, precision=8).replace(chr(10), ' ')}")
print(f"  Jacobi-Matrix L0, d = 1: {np.array2string(J0, precision=8).replace(chr(10), ' ')}")
print("  C2 Welche Staerke d* braeuchte der Grenzfall je Schleife (Nullstelle der Diskriminante in d)?")
from scipy.optimize import brentq
for loop in ("L0", "L2", "L3"):
    def disc_of(d, loop=loop):
        f = lambda b: runde(b, d, loop)
        sol = fsolve(lambda b: f(b) - b, np.array([0.0, 0.5]), xtol=1e-14)
        Jm = jac(f, sol)
        return np.trace(Jm) ** 2 - 4 * np.linalg.det(Jm)
    ds = np.linspace(0.02, 1.0, 197); vals = [disc_of(d) for d in ds]
    roots = []
    for a, b, va, vb in zip(ds[:-1], ds[1:], vals[:-1], vals[1:]):
        if va * vb < 0:
            roots.append(brentq(disc_of, a, b, xtol=1e-12))
    print(f"    {loop}: Diskriminante bei d = 1: {vals[-1]:+.3e}; Vorzeichenwechsel bei d* = {[round(r, 8) for r in roots] if roots else 'keiner in (0,02; 1)'}"
          f"{'  (2 sqrt3/(2+sqrt3) = ' + format(2*np.sqrt(3)/(2+np.sqrt(3)), '.8f') + ')' if loop == 'L0' else ''}")

print("  C3 Kontrolle mit dem Teil-SWAP aus k395 (drei Bloch-Komponenten S, C, y; Kommutator-Term), L3 und L0")


def runde3(b, d, loop, sgn=1.0):
    bc = b[1]
    if loop == "L0":
        x, al = 1 / 3, np.pi / 6
    else:
        x = (1 - bc) / (1 + bc); al = np.arctan(np.sqrt(max(x, 0.0)))
    r2 = rot(2 * al) @ b[:2]
    v = np.array([(1 - d) * r2[0], r2[1], (1 - d) * b[2]])        # (S, C, y) nach Drehung und HC
    c2, s2 = 1 - x, x; cs = np.sqrt(c2 * s2)
    xhat = np.array([0.0, 1.0, 0.0])
    cross = np.array([-v[2], 0.0, v[0]]) * sgn                     # x-Achse (C) kreuzt (S, y)
    return c2 * v + s2 * xhat + cs * cross


for loop in ("L0", "L3"):
    for d in (1.0, 0.75, 0.5, 0.25):
        f = lambda b: runde3(b, d, loop)
        sol = fsolve(lambda b: f(b) - b, np.array([0.0, 0.5, 0.0]), xtol=1e-14)
        Jm = jac(f, sol); ev = np.linalg.eigvals(Jm)
        defekt = np.linalg.matrix_rank(Jm, tol=1e-7) < 3 and np.linalg.matrix_rank(Jm @ Jm, tol=1e-7) < np.linalg.matrix_rank(Jm, tol=1e-7)
        print(f"    {loop} d = {d:4.2f}: Fixpunkt {np.array2string(sol, precision=6)}, Eigenwerte {np.array2string(ev, precision=5)}, Rang J {np.linalg.matrix_rank(Jm, tol=1e-7)}, Rang J^2 {np.linalg.matrix_rank(Jm @ Jm, tol=1e-7)}"
              f"{'  -> Jordan-Block zum Eigenwert 0' if defekt else ''}")

# ------------------------------------------------------------------ Teil D
print("\nTeil D: Kopienwechsel S(theta) = exp(theta G) als Drehung der Runde in den Sedenionen; HC nicht selektiv zu festen Projektoren")
L, R = LR([-1, -1, -1, -1]); I16 = np.eye(16)
G = -0.5 * L[8] - R[8]
P_O = np.diag([1.0] * 8 + [0.0] * 8)
P_C = np.zeros((16, 16)); P_C[0, 0] = 1; P_C[8, 8] = 1
P_1 = np.zeros((16, 16)); P_1[0, 0] = 1
# Basis der symmetrischen Matrizen (136)
idx = [(a, b) for a in range(16) for b in range(a, 16)]


def vec(M):
    return np.array([M[a, b] * (1.0 if a == b else np.sqrt(2)) for a, b in idx])


basis = []
for a, b in idx:
    Bm = np.zeros((16, 16))
    if a == b:
        Bm[a, a] = 1
    else:
        Bm[a, b] = Bm[b, a] = 1 / np.sqrt(2)
    basis.append(Bm)


def superop(P, S):
    Q = I16 - P
    cols = []
    for Bm in basis:
        Xr = S @ Bm @ S.T
        cols.append(vec(P @ Xr @ P + Q @ Xr @ Q))
    return np.array(cols).T


def jordan_info(Phi):
    ev = np.linalg.eigvals(Phi)
    reps = []
    for z in ev:
        if not any(abs(z - r) < 1e-6 for r in reps):
            reps.append(z)
    out = []
    n = Phi.shape[0]
    for r in reps:
        A = Phi - r * np.eye(n)
        r1 = np.linalg.matrix_rank(A, tol=1e-7); r2 = np.linalg.matrix_rank(A @ A, tol=1e-7)
        if r2 < r1:
            out.append((complex(round(r.real, 5), round(r.imag, 5)), r1 - r2))
    return out


print("  theta-Raster k*pi/24, k = 0..24. Angegeben: Eigenwerte mit nicht trivialem Jordan-Block (Anzahl Bloecke der Groesse >= 2)")
treffer = {"P_O": [], "P_C": [], "P_1": []}
for name, P in (("P_O (8 : 8)", P_O), ("P_C (2 : 14)", P_C), ("P_1 (1 : 15)", P_1)):
    key = name.split()[0]
    for k in range(25):
        th = k * np.pi / 24
        info = jordan_info(superop(P, expm(th * G)))
        if info:
            treffer[key].append(k)
            print(f"    {name:13s} theta = {k:2d} pi/24 = {np.degrees(th):6.1f} Grad (Kernwinkel {np.degrees(1.5*th):6.1f}): " + ", ".join(f"lam = {z.real:+.4f}{'' if abs(z.imag) < 1e-9 else f'{z.imag:+.4f}i'} ({m} Bloecke)" for z, m in info))
    if not treffer[key]:
        print(f"    {name:13s} kein Jordan-Block auf dem Raster")
print(f"  Vorhersage der Vorab-Notiz: Kern bei k = 4, 12, 20 (pi/6 + n pi/3), Richtungsebenen bei k = 12 (pi/2). Gefunden P_O: {treffer['P_O']}, P_1: {treffer['P_1']}, P_C: {treffer['P_C']}")

# ------------------------------------------------------------------ Teil E
print("\nTeil E (blind in den Zahlen): Abstand vom Grenzfall, den das Fenster von m_W zulaesst (Umrechnung B/A aus H277)")
print("  Stetige Runde: u = omega i - (kappa/2) k = (omega + kappa/2) n+ + (omega - kappa/2) n-,  B/A = (1 - r)/(1 + r), r = kappa/(2 omega)")
for name, ba in (("Fensterrand unten", -0.0042), ("Null-Fluss", 0.0), ("Zaehlpostulat", 0.0018), ("Fensterrand oben", 0.0086)):
    r = (1 - ba) / (1 + ba)
    print(f"    {name:18s} B/A = {ba:+.4f}:  kappa/(2 omega) = {r:.5f}  (Abweichung {100*(r-1):+.3f} %);  unscharfer HC q/p = {ba:+.4f}")

# ------------------------------------------------------------------ Pruefgroessen
print("\nPruefgroessen")
print(f"  K1 (die Zwei aus der Projektor-Eigenschaft, alle Muster): groesster Rest {worstA:.1e} in {tot} Faellen -> {'erfuellt' if worstA < 1e-10 else 'nicht erfuellt'}")
b1 = klass(Mlin(1 / 3, np.pi / 4, 1.0))
k2a = "Jordan" in b1[1]
k2b_d1 = [loop for loop in ("L0", "L2", "L3") if erg_c[(loop, 1.0)][3]]
k2b_dlt = [loop for loop in ("L0", "L2", "L3") if all(erg_c[(loop, d)][3] for d in (0.9, 0.75, 0.5, 0.25, 0.1) if (loop, d) in erg_c)]
print(f"  K2 erster Teil (Grenzfall genau bei gleicher Teilung, d = 1, 2alpha = 90 Grad): {'erfuellt' if k2a else 'nicht erfuellt'}")
print(f"  K2 zweiter Teil (Schleife von sich aus im Grenzfall): bei d = 1: {k2b_d1 if k2b_d1 else 'keine'}; fuer alle d < 1 des Rasters: {k2b_dlt if k2b_dlt else 'keine'}")
print("  K3 (Anbindung an M): Bewertung in der Ergebnis-Notiz (Teil F).")
