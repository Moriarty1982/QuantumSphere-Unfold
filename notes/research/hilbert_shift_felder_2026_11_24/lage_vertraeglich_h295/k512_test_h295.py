# k512 (H295): Lage "keine Gerade" gegen H242 und H265; ist i = +-2G eine eigene Wahl? Vierte Richtung.
# Aufruf: python3 k512_test_h295.py > k512_out.txt   (Vorab-Notiz: Vorab_H295_Lage_Vertraeglich.md)
import os, io, contextlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))

def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):                                       # Wandprodukt (Cayley-Dickson), rekursiv
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
def basis(i): v = np.zeros(16); v[i] = 1.0; return v
TT = np.array([[mul_rek(basis(i), basis(j)) for j in range(16)] for i in range(16)])
def mul(x, y): return np.tensordot(x, TT, 1).T @ y      # Summe x_i y_j TT[i, j, k]
_rng = np.random.default_rng(512)
for _ in range(20):
    _x, _y = _rng.normal(size=16), _rng.normal(size=16); assert np.allclose(mul(_x, _y), mul_rek(_x, _y))
E8 = basis(8); e = [basis(i) for i in range(16)]
def u(th, q): return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])
Lm = np.array([mul(E8, basis(i)) for i in range(16)]).T; Rm = np.array([mul(basis(i), E8) for i in range(16)]).T
Gm = -0.5 * Lm - Rm
def com(a, b): return mul(a, b) - mul(b, a)
def idx(v): k = int(np.argmax(np.abs(v))); return k, int(np.sign(v[k]))

def algebra(n):
    edges = [(a, b) for a in range(n) for b in range(a + 1, n)]
    J = []
    for a, b in edges: M = np.zeros((n, n), complex); M[a, b] = 1j; M[b, a] = -1j; J.append(M)
    CF = {}
    for x in range(len(J)):
        for y in range(len(J)):
            if x == y: continue
            Cm = J[x] @ J[y] - J[y] @ J[x]
            coef = [np.real(np.trace((1j * J[g]).conj().T @ Cm)) / 2.0 for g in range(len(J))]
            assert np.allclose(sum(c * 1j * J[g] for g, c in enumerate(coef)), Cm)
            CF[(x, y)] = coef
    return edges, CF
ALG = {3: algebra(3), 4: algebra(4)}
EDGES3 = [(0, 1), (1, 2), (0, 2)]                        # Reihenfolge wie k486/k510 (ohne Einfluss)

def resid(U, sigma, I2=2 * Gm):
    """Pruefgleichung [sY_e, sY_f] = lam c s I Y_g, Y_ab = 1/2 [U_a, U_b]; I = Flavor-i als Operator."""
    edges, CF = ALG[len(U)]
    Y = [0.5 * com(U[a], U[b]) for (a, b) in edges]
    Ls, Rs = [], []
    for (x, y), coef in CF.items():
        Ls.append(com(Y[x], Y[y])); Rs.append(sigma * sum(c * (I2 @ Y[g]) for g, c in enumerate(coef)))
    Ls, Rs = np.array(Ls), np.array(Rs)
    lam = np.sum(Ls * Rs) / np.sum(Rs * Rs)
    return float(np.sqrt(np.sum((Ls - lam * Rs) ** 2) / np.sum(Ls ** 2))), float(lam)
def loes(U, **kw):
    out = []
    for sg in (1, -1):
        r, lam = resid(U, sg, **kw)
        if r < 1e-9 and lam > 0: out.append(sg)
    return out
def fields(delta, trip, pi=(0, 1, 2)): return [u(2 * np.pi * pi[k] / 3 - delta, trip[k]) for k in range(3)]

LINES = sorted({tuple(sorted((a, b, idx(mul(e[a], e[b]))[0]))) for a in range(1, 8) for b in range(1, 8) if a != b})
NONCOL = [t for t in itertools.combinations(range(1, 8), 3) if t not in LINES]
def cases(trips):
    for t in trips:
        for perm in itertools.permutations(t):
            for sg in itertools.product((1, -1), repeat=3):
                yield tuple(s * e[i] for s, i in zip(sg, perm))
D = np.pi / 12
tN = (e[1], e[2], e[4]); k12, s12 = idx(mul(e[1], e[2])); tG = (e[1], e[2], s12 * e[k12])

print("=" * 100); print("H295 (k512)  Lage 'keine Gerade' gegen H242 und H265; i = +-2G; vierte Richtung"); print("=" * 100)
dirs = [i for i in range(16) if i not in (0, 8)]
print(f"\nVorpruefung: auf den 14 Richtungen  max|L(e8) - 2G| = {np.abs((Lm - 2 * Gm)[np.ix_(dirs, dirs)]).max():.1e},  max|R(e8) + 2G| = {np.abs((Rm + 2 * Gm)[np.ix_(dirs, dirs)]).max():.1e},"
      f"  max|R(e8) + L(e8)| = {np.abs((Rm + Lm)[np.ix_(dirs, dirs)]).max():.1e}")
print(f"  Kontrolle H293: (N) {loes(fields(D, tN))}, (G) {loes(fields(D, tG))}")

print("\nT1 (epsilon): Felder exp(delta I) U_k(0), Flavor-i = I_alg; loesende sigma bei delta = pi/12, alle Faelle")
OPS = {"L(e8)": Lm, "R(e8)": Rm}
for pn, Iph in OPS.items():
    for an, Ialg in OPS.items():
        art = "C-linear (eine Drehung)" if pn == an else "antilinear"
        row = []
        for lab, trips in (("(N)", NONCOL), ("(G)", LINES)):
            cnt = {}
            for trip in cases(trips):
                U0 = [u(2 * np.pi * k / 3, trip[k]) for k in range(3)]
                U = [np.cos(D) * x + np.sin(D) * (Iph @ x) for x in U0]
                key = str(loes(U, I2=Ialg)); cnt[key] = cnt.get(key, 0) + 1
            row.append(f"{lab} {cnt}")
        print(f"  Phase mit {pn}, Algebra mit {an} ({art}): " + ";  ".join(row))
x0 = u(0.4, e[3]); print(f"  Kontrolle: exp(delta L(e8)) u(phi, n) = u(phi - delta, n): {np.allclose(np.cos(D) * x0 + np.sin(D) * (Lm @ x0), u(0.4 - D, e[3]))};"
                          f"  exp(delta R(e8)) u(phi, n) = u(phi + delta, n): {np.allclose(np.cos(D) * x0 + np.sin(D) * (Rm @ x0), u(0.4 + D, e[3]))}")

print("\nT2 (pi): loesende sigma fuer alle 6 Bijektionen Ort -> Kopie, alle Faelle, delta = pi/12")
for pi in itertools.permutations(range(3)):
    row = []
    for lab, trips in (("(N)", NONCOL), ("(G)", LINES)):
        cnt = {}
        for trip in cases(trips):
            key = str(loes(fields(D, trip, pi))); cnt[key] = cnt.get(key, 0) + 1
        row.append(f"{lab} {cnt}")
    print(f"  pi = {pi}: " + ";  ".join(row))

print("\nT3 (H242): Kern-Relationen fuer die Stroeme von (N) und fuer die Felder")
def span_rest(v, vs):
    A = np.array(vs).T; c = np.linalg.lstsq(A, v, rcond=None)[0]; return float(np.linalg.norm(v - A @ c) / np.linalg.norm(v))
def kern_bericht(name, K, deltas_info=""):
    print(f"  {name}: paarweise Skalarprodukte {[round(float(K[a] @ K[b]), 12) for a, b in ((0, 1), (1, 2), (0, 2))]}")
def tri(delta, trip):
    U = fields(delta, trip); return [0.5 * com(U[1], U[2]), 0.5 * com(U[0], U[2]), 0.5 * com(U[0], U[1])]   # K1 = Y12, K2 = Y02, K3 = Y01
K = tri(D, tN); kern_bericht("Stroeme (N) am Baum", K)
grid = np.radians(np.arange(0, 180, 0.5))
def schluss(objs_of_delta):
    rs = []
    for d in grid:
        K = objs_of_delta(d); one = basis(0)
        rs.append(max(span_rest(mul(K[a], K[b]), [one] + K) for a in range(3) for b in range(3) if a != b))
    return np.array(rs)
rsN = schluss(lambda d: tri(d, tN)); rsG = schluss(lambda d: tri(d, tG))
print(f"  Schlussrest span{{1, K1, K2, K3}} der Stroeme ueber delta: (N) max|Rest - |sin 6 delta|| = {np.abs(rsN - np.abs(np.sin(6 * grid))).max():.1e};"
      f"  (G) max|Rest - |sin 6 delta|| = {np.abs(rsG - np.abs(np.sin(6 * grid))).max():.1e};  am Baum pi/12: (N) {rsN[30]:.6f}, (G) {rsG[30]:.6f}")
rfG = schluss(lambda d: fields(d, tG)); rfN = schluss(lambda d: fields(d, tN))
print(f"  Schlussrest der Felder selbst: (G) max|Rest - |sin 3 delta|| = {np.abs(rfG - np.abs(np.sin(3 * grid))).max():.1e} (H242);  (N) kleinster Rest ueber delta = {rfN.min():.6f} (Produkte verlassen den Spann)")
for lab, trip in (("(N)", tN), ("(G)", tG)):
    K = tri(D, trip); row = []
    for (a, b, c) in ((0, 1, 2), (1, 2, 0), (2, 0, 1), (1, 0, 2), (2, 1, 0), (0, 2, 1)):
        P = mul(K[a], K[b]); T = 2 * Gm @ K[c]
        row.append(f"K{a+1}K{b+1} = {float(P @ T / (T @ T)):+.6f} (2G)K{c+1} [Rest {np.linalg.norm(P - (P @ T / (T @ T)) * T):.0e}; Anteil an K{c+1}: {float(P @ K[c]):+.1e}]")
    print(f"  {lab} am Baum, gedrehte Kern-Relation: " + ";  ".join(row))
cntK = {}
for trip in cases(NONCOL):
    K = tri(D, trip); key = tuple(round(float(mul(K[a], K[b]) @ (2 * Gm @ K[c])), 6) for (a, b, c) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)))
    cntK[key] = cntK.get(key, 0) + 1
print(f"  alle 1344 Faelle (N): Koeffizienten (K1K2, K2K3, K3K1) gegen (2G)K3, (2G)K1, (2G)K2: {cntK}")
cntK = {}
for trip in cases(LINES):
    K = tri(D, trip); key = tuple(round(float(mul(K[a], K[b]) @ (2 * Gm @ K[c])), 6) for (a, b, c) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)))
    cntK[key] = cntK.get(key, 0) + 1
print(f"  alle 336 Faelle (G): {cntK}")

print("\nT4 (vierte Richtung): n3 = (n0 n1) n2, viertes Feld u(alpha3, n3); so(4)-Pruefgleichung bei delta = pi/12")
n3 = mul(mul(tN[0], tN[1]), tN[2]); k3, s3 = idx(n3); print(f"  n3 = {'+' if s3 > 0 else '-'}e{k3};  Komplement der Strom-Geraden: e1, e2, e4, e{k3}")
best = (9, None)
al = np.radians(np.arange(0, 360, 0.25))
rows = []
for a3 in al:
    U = fields(D, tN) + [u(a3, n3)]
    for sg in (1, -1):
        r, lam = resid(U, sg)
        if lam > 0: rows.append((r, float(np.degrees(a3)), sg, lam))
best = min(rows); worst = max(rows)
print(f"  kleinster Rest ueber alpha3 (Schritt 0,25 Grad) und sigma: {best[0]:.6f} bei alpha3 = {best[1]:g} Grad, sigma {best[2]:+d}, lambda {best[3]:.4f};  groesster: {worst[0]:.6f}")
print(f"  Kontrolle: die drei alten Relationen allein: Rest {resid(fields(D, tN), 1)[0]:.1e}")
# freie Phasen fuer alle vier Felder: gibt es ueberhaupt eine so(4)-Darstellung?
rng = np.random.default_rng(1); bestf = (9,)
g4 = np.radians(np.arange(0, 180, 7.5))
for a0 in g4:
    U0 = [u(a0 + kk * np.pi / 2, n) for kk, n in zip((0, 0, 0, 0), list(tN) + [n3])]
    for sg in (1, -1):
        r, lam = resid(U0, sg)
        if lam > 0 and r < bestf[0]: bestf = (r, float(np.degrees(a0)), sg, lam)
print(f"  Vergleich: vier Felder mit gleicher Phase alpha: kleinster Rest {bestf[0]:.2e} bei alpha = {bestf[1]:g} Grad, sigma {bestf[2]:+d}, lambda {bestf[3]:.4f}")

print("\nT5 (Kernphase, Bericht): niedrigste Kernwoerter der drei Felder; Winkel im Kern (Grad, mod 180) je Grad")
def woerter(U, maxdeg):
    S = {1: list(U)}; seen = {}
    def key(v): 
        w = np.round(v, 9); k = np.flatnonzero(np.abs(w) > 1e-9)
        if len(k) and w[k[0]] < 0: w = -w
        return tuple(w + 0.0)
    for d in range(2, maxdeg + 1):
        new = {}
        for i in range(1, d):
            for x in S[i]:
                for y in S[d - i]:
                    v = mul(x, y)
                    if np.linalg.norm(v) < 1e-9: continue
                    new[key(v)] = v
        S[d] = list(new.values())
    return S
def kernwinkel(S):
    out = {}
    for d, vs in S.items():
        ang = set()
        for v in vs:
            rest = np.delete(v, [0, 8])
            if np.linalg.norm(rest) < 1e-9: ang.add(round(float(np.degrees(np.arctan2(v[8], v[0]))) % 180, 4) % 180)
        if ang: out[d] = sorted(ang)
    return out
PHI = 0.0395773
for lab, trip in (("(G)", tG), ("(N)", tN)):
    for dn, dl in (("Baum pi/12", D), ("pi/12 - phi", D - PHI)):
        kw = kernwinkel(woerter(fields(dl, trip), 6)); print(f"  {lab}, delta = {dn}: " + ";  ".join(f"Grad {d}: {a}" for d, a in kw.items()))
print(f"  zum Vergleich: 3 delta = {np.degrees(3*D):g} bzw. {np.degrees(3*(D-PHI)):.4f} Grad; 6 delta = {np.degrees(6*D):g} bzw. {np.degrees(6*(D-PHI)):.4f} Grad; 4 pi/3 = 240 = 60 mod 180")

print("\nT6 (nicht blind): Gesamtmodell (k485), s = +1, Bijektionen aus H265")
K485 = os.path.join(HERE, "..", "bit_suche_h268", "k485_test_h268.py")
ns = {"__name__": "k485_import", "__file__": K485}
cwd = os.getcwd(); os.chdir(os.path.dirname(K485))
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(K485).read(), ns)
os.chdir(cwd)
for pin in ("id", "(0 1)", "(0 2)"):
    print(ns["line"](f"s = +1, pi = {pin}", ns["case"](1, 1, pin, False)))
print("Ende k512.")
