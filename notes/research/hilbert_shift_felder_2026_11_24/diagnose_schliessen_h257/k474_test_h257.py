"""k474 (Test H257): strukturelle Diagnose, warum Vorzeichen, Staerke und 2/3 der theta12-Stoerung nicht schliessen.
Vorab: Vorab_H257_Diagnose_Schliessen.md (Commit cdda22b). Maschinerie k471 (ganzes Skript, Ausgabe unterdrueckt) eingebunden.
Aufruf aus diesem Ordner: python3 k474_test_h257.py > k474_out.txt
"""
import os, io, contextlib, itertools
import numpy as np
from scipy.linalg import expm

HERE = os.path.dirname(os.path.abspath(__file__))
K471 = os.path.join(HERE, "..", "k2_spinorfeld_h254", "k471_test_h254.py")
ns = {"__name__": "k471_import", "__file__": K471}
cwd = os.getcwd(); os.chdir(os.path.dirname(K471))
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(K471).read(), ns)
os.chdir(cwd)
g = ns
m, X, e1, e2, ip, ganti, dirn, Nhat, eig_sorted = (g[k] for k in ("m", "X", "e1", "e2", "ip", "ganti", "dirn", "Nhat", "eig_sorted"))
j01, j12, j02, UML = g["j01"], g["j12"], g["j02"], g["UML"]
C = m.k370["C"]
r2 = np.sqrt(2)
D_TREE = np.pi / 12 + 2 * np.pi / 3

print("=" * 110)
print("H257 (k474)  Diagnose: Spektrum-Blindheit (D1), Restsymmetrie und Schur-Unterraum (D2), Rang gemeinsamer Invarianten (D3)")
print("=" * 110)
rho0, d0, _ = m.solve(0 * e1, X)
print(f"Vakuum (Massenfit, P = 0): rho0 = {rho0:.8f}, delta_e = {np.degrees(d0):.6f} Grad (Soll pi/12 - x + 2pi/3 = {np.degrees(D_TREE - X):.6f})")

# ------------------------------------------------------------------ D1
print("\nD1 (nicht blind): Invarianten eines Sektors entlang kappa * dirn(a) mit Massen-Nachfit")
def inv1(M):
    ev = np.linalg.eigvalsh(M)
    return {"||M||^2": np.sum(ev**2), "Tr M^3": np.sum(ev**3), "det": np.prod(ev), "||M^2||^2": np.sum(ev**4), "log|det|": np.log(abs(np.prod(ev)))}
def inv1_direct(M):
    return {"||M||^2": np.linalg.norm(M)**2, "Tr M^3": np.real(np.trace(M @ M @ M)), "det": np.real(np.linalg.det(M)),
            "||M^2||^2": np.linalg.norm(M @ M)**2, "log|det|": np.log(abs(np.linalg.det(M)))}
ref = inv1_direct(C(rho0, d0))
D1_fit, D1_nofit = 0.0, np.inf
for a_deg in (-30.0, 60.0, 150.0):
    for kap in (0.02, 0.0646, 0.15):
        P = kap * dirn(np.radians(a_deg))
        s = m.solve(P, X)
        if s is None:
            print(f"  a = {a_deg:+6.1f}, kappa = {kap:.4f}: kein Massenfit"); continue
        Mf = C(s[0], s[1]) + P
        vf = inv1_direct(Mf); vn = inv1_direct(C(rho0, d0) + P)
        rf = max(abs(vf[k] / ref[k] - 1) for k in ref); rn = max(abs(vn[k] / ref[k] - 1) for k in ref)
        D1_fit = max(D1_fit, rf); D1_nofit = min(D1_nofit, rn)
        print(f"  a = {a_deg:+6.1f}, kappa = {kap:.4f}: max. rel. Aenderung mit Nachfit {rf:.2e}, ohne Nachfit {rn:.2e}")
D1_ok = D1_fit < 1e-9 and D1_nofit >= 1e-4
print(f"  D1: mit Nachfit max {D1_fit:.2e} (< 1e-9), ohne Nachfit min {D1_nofit:.2e} (>= 1e-4) -> {'erfuellt' if D1_ok else 'nicht erfuellt'}")

# ------------------------------------------------------------------ D2
print("\nD2 (blind): Restsymmetrie am Baum und Schur-Unterraum in G_anti")
A0 = C(rho0, D_TREE); B0 = Nhat(np.pi / 6, 1)
# Korrektur nach dem ersten Lauf: am Baum ist b^2 = -o0*o2 exakt null (Wolfram k474b); Nhat liefert b = sqrt(Rundungsrest) ~ 3e-8.
print(f"  Baum N^: b numerisch {B0[0, 1]:.2e} (exakt 0, sqrt eines Rundungsrests) -> auf 0 gesetzt")
B0[0, 1] = B0[1, 0] = B0[1, 2] = B0[2, 1] = 0.0
h = 1e-6
dA = (C(rho0, D_TREE - h) - C(rho0, D_TREE + h)) / (2 * h)          # d/dx, delta_e = D_TREE - x
# N^ ist am Baum nicht analytisch in x: b = sb*sqrt(o0 sin x) ~ sqrt(x). Statt dB/dx (divergent) die zwei Quellrichtungen getrennt:
Bb = np.array([[0, 1, 0], [1, 0, -1], [0, -1, 0]], float)            # b-Richtung (~ sb*sqrt(x))
Bc = (Nhat(np.pi / 6 - h, 1) - Nhat(np.pi / 6 + h, 1)) / (2 * h); Bc = Bc - ip(Bb, Bc) / ip(Bb, Bb) * Bb   # c-Richtung (~ x)
print(f"  Quellen: dA/dx (geladen, ~x), dc/dx-Teil von N^ (~x): {np.round(Bc, 6).tolist()}, b-Teil von N^ (~ sb sqrt x)")
dB = Bc
def act(gm, K, M):
    return gm @ (np.conj(M) if K else M) @ gm.T
SIG = []
for perm in itertools.permutations(range(3)):
    for sg in itertools.product((1, -1), repeat=3):
        gm = np.zeros((3, 3))
        for i, pi in enumerate(perm): gm[pi, i] = sg[i]
        for K in (False, True):
            if np.abs(act(gm, K, A0) - A0).max() < 1e-10 and np.abs(act(gm, K, B0) - B0).max() < 1e-10:
                SIG.append((gm, K))
# +-1 global gleich wirkend: nur eine Vertretung je Klasse +-g
reps = []
for gm, K in SIG:
    if not any(K == K2 and (np.allclose(gm, g2) or np.allclose(gm, -g2)) for g2, K2 in reps): reps.append((gm, K))
print(f"  Stabilisator (vorzeichenbeh. Permutationen x {{1, K}}): {len(SIG)} Elemente, {len(reps)} bis auf globales Vorzeichen")
chis = []
for gm, K in reps:
    ca = ip(dA, act(gm, K, dA)) / ip(dA, dA); cb = ip(dB, act(gm, K, dB)) / ip(dB, dB)
    ra = np.abs(act(gm, K, dA) - ca * dA).max(); rb = np.abs(act(gm, K, dB) - cb * dB).max()
    cbb = ip(Bb, act(gm, K, Bb)) / ip(Bb, Bb); rbb = np.abs(act(gm, K, Bb) - cbb * Bb).max()
    chis.append(round(ca))
    print(f"  g = {gm.astype(int).tolist()}, K = {K}: chi(dA/dx) = {ca:+.6f} (Rest {ra:.1e}), chi(c-Teil N^) = {cb:+.6f} (Rest {rb:.1e}), "
          f"chi(b-Teil N^) = {cbb:+.6f} (Rest {rbb:.1e})")
    # Wirkung auf die Familie: g A(x) = A(?x), g N^(x, sb) = N^(x, ?sb)
    xx = X
    Ax = C(rho0, D_TREE - xx); gA = act(gm, K, Ax)
    dpl, dmi = np.abs(gA - Ax).max(), np.abs(gA - C(rho0, D_TREE + xx)).max()
    Bx = Nhat(np.pi / 6 - xx, 1); gB = act(gm, K, Bx)
    bpl, bmi = np.abs(gB - Bx).max(), np.abs(gB - Nhat(np.pi / 6 - xx, -1)).max()
    print(f"    Familie: g A(x) = A(x)? {dpl:.1e}, = A(-x)? {dmi:.1e};  g N^(x, +) = N^(x, +)? {bpl:.1e}, = N^(x, -)? {bmi:.1e}")
    P3f = -r2 * np.sin(xx) * j01; gP = act(gm, K, P3f)
    print(f"    F3-Stoerung P = -sqrt2 sin x j01: g P = +P? {np.abs(gP - P3f).max():.1e}, = -P? {np.abs(gP + P3f).max():.1e}; "
          f"Lage von g P in G_anti: {np.degrees(ganti(gP)[0]):+.4f} Grad")
nontriv = [(gm, K, c) for (gm, K), c in zip(reps, chis) if not (np.allclose(gm, np.eye(3)) and not K)]
x_odd = any(c == -1 for _, _, c in nontriv)
print(f"  Sigma nicht trivial: {len(nontriv) > 0}; x unter Sigma ungerade: {x_odd}")
# G_anti invariant?
for gm, K, c in nontriv:
    for nm, E in (("e1", e1), ("e2", e2), ("U", UML)):
        Y = act(gm, K, E)
        print(f"    Bild von {nm}: <e1> {ip(e1, Y):+.4f}, <e2> {ip(e2, Y):+.4f}, <U>/|U|^2 {ip(UML, Y)/ip(UML, UML):+.4f}")
def schur(basis):
    rows = []
    for gm, K, c in nontriv:
        cols = [np.r_[(act(gm, K, E) - c * E).real.ravel(), (act(gm, K, E) - c * E).imag.ravel()] for E in basis]
        rows.append(np.array(cols).T)
    Mx = np.vstack(rows) if rows else np.zeros((1, len(basis)))
    s, Vt = np.linalg.svd(Mx)[1:]
    s = np.r_[s, np.zeros(len(basis) - len(s))]
    null = Vt[s < 1e-9 * max(1, s.max())] if len(s) else Vt
    return s, null
s_g, null_g = schur([e1, e2])
print(f"  Schur in G_anti: Singulaerwerte {np.round(s_g, 10)}, Dimension {len(null_g)}")
a0 = None
for v in null_g:
    a0 = np.degrees(np.arctan2(v[1], v[0]))
    print(f"    Gerade: a0 = {a0:+.6f} Grad bzw. {a0 + (180 if a0 < 0 else -180):+.6f} Grad")
s_j, null_j = schur([j01, j12, j02])
print(f"  Kontrolle: Schur im ganzen Raum der Kantenstroeme (j01, j12, j02): Dimension {len(null_j)}; Basis {[np.round(v, 6).tolist() for v in null_j]}")
lines_ok = a0 is not None and min(abs(((a0 - t + 180) % 360) - 180) for t in (-30, 150)) < 0.5
D2_ok = len(nontriv) > 0 and x_odd and len(null_g) == 1 and lines_ok
# Staerke innerhalb Sigma frei: die Bedingung ist linear und homogen -> jedes c * v ist vertraeglich
if len(null_g) == 1:
    v = null_g[0]; Pv = v[0] * e1 + v[1] * e2
    res = max(np.abs(act(gm, K, cc * Pv) - c * cc * Pv).max() for gm, K, c in nontriv for cc in (-1.7, -0.3, 0.3, 1.7))
    print(f"  Staerke frei: Rest fuer c in (-1.7, -0.3, 0.3, 1.7): {res:.1e}")
print(f"  D2: {'erfuellt' if D2_ok else 'nicht erfuellt'}")

# Kontrolle: wo liegen die Kandidaten der Kette relativ zur Schur-Geraden (erste Ordnung)?
print("  Kandidaten der Kette (Lage in G_anti): F3 -30 Grad, W2D -30 - x/2 = %.4f Grad, W1 -30 - x = %.4f Grad, H251-Anker -27,7 Grad"
      % (-30 - np.degrees(X) / 2, -30 - np.degrees(X)))

# ------------------------------------------------------------------ D3
print("\nD3 (blind): Rang der Gradienten gemeinsamer Invarianten in den 6 Orientierungsrichtungen")
INV = {"Tr AB": lambda A, B: np.real(np.trace(A @ B)), "Tr A^2B": lambda A, B: np.real(np.trace(A @ A @ B)),
       "Tr AB^2": lambda A, B: np.real(np.trace(A @ B @ B)), "Tr A^2B^2": lambda A, B: np.real(np.trace(A @ A @ B @ B)),
       "Tr ABAB": lambda A, B: np.real(np.trace(A @ B @ A @ B)), "Im Tr A^2B^2AB": lambda A, B: np.imag(np.trace(A @ A @ B @ B @ A @ B))}
def gens(A):
    _, Ua = eig_sorted(A); G = []
    for k, l in ((0, 1), (0, 2), (1, 2)):
        for typ in ("re", "im"):
            H = np.zeros((3, 3), complex)
            if typ == "re": H[k, l] = H[l, k] = 1
            else: H[k, l] = -1j; H[l, k] = 1j
            G.append(Ua @ H @ Ua.conj().T)
    return G
def grad(A, B, G, eps=1e-5):
    out = np.zeros((len(INV), len(G)))
    for j, Xg in enumerate(G):
        Wp, Wm = expm(1j * eps * Xg), expm(-1j * eps * Xg)
        Bp, Bm = Wp @ B @ Wp.conj().T, Wm @ B @ Wm.conj().T
        for i, f in enumerate(INV.values()): out[i, j] = (f(A, Bp) - f(A, Bm)) / (2 * eps)
    return out
def rank(Gm, rel=1e-6):
    s = np.linalg.svd(Gm, compute_uv=False); return int(np.sum(s > rel * s.max())), s
# Datenpunkt
P3 = -r2 * np.sin(X) * j01
sol = m.solve(P3, X); Ad = C(sol[0], sol[1]) + P3; Bd = Nhat(np.pi / 6 - X, 1)
Gd = grad(Ad, Bd, gens(Ad)); rd, sd = rank(Gd)
print(f"  Datenpunkt (C_fit + P_F3, N^(pi/6 - x)): Rang {rd}, Singulaerwerte {np.array2string(sd, precision=3)}")
rd4, _ = rank(Gd[:4]); print(f"    nur I1..I4: Rang {rd4};  stationaere Kombination braucht {rd + 1} Invarianten, also {rd} abgestimmte Verhaeltnisse")
# Baum
Gt = gens(A0); Gtr = grad(A0, B0, Gt); rt, st = rank(Gtr)
print(f"  Baum (C(rho0, pi/12 + 2pi/3), N^(pi/6)): Rang {rt}, Singulaerwerte {np.array2string(st, precision=3)}")
# Sigma-ungerade Richtungen am Baum: X' = act(g, K, X) fuer K = False; fuer K = True ist exp(i e X) -> exp(-i e g conj(X) g^T)
def odd_dirs(G, A):
    T_ = []
    for gm, K, c in nontriv:
        Mg = np.zeros((len(G), len(G)))
        for j, Xg in enumerate(G):
            Y = -act(gm, K, Xg) if K else act(gm, K, Xg)
            for i, Xi in enumerate(G): Mg[i, j] = ip(Xi, Y) / ip(Xi, Xi)
        T_.append(Mg)
    # gemeinsamer Eigenraum zum Eigenwert -1 (alle Elemente; bei einem Element einfach)
    Mg = T_[0]; w, V = np.linalg.eig(Mg)
    return np.real(V[:, np.abs(w + 1) < 1e-8]), np.real(V[:, np.abs(w - 1) < 1e-8])
def odd_component(A, B, x_):
    G = gens(A); Vo, Ve = odd_dirs(G, A); Gm = grad(A, B, G)
    real_rows = Gm[:5]
    return np.linalg.norm(real_rows @ Vo) if Vo.size else 0.0, np.linalg.norm(real_rows @ Ve) if Ve.size else 0.0, Vo.shape[1], Ve.shape[1]
if nontriv:
    o_t, e_t, no, ne = odd_component(A0, B0, 0)
    print(f"  Baum: {no} Sigma-ungerade, {ne} gerade Richtungen; reelle Invarianten I1..I5: Gradient ungerade {o_t:.2e}, gerade {e_t:.2e}")
    def point(xx):
        A = C(rho0, D_TREE - xx) - r2 * np.sin(xx) * j01; B = Nhat(np.pi / 6 - xx, 1)
        return A, B
    # ungerade Richtungen am Baum festhalten (Basis aus dem Baum), Gradient am verschobenen Punkt
    G0 = gens(A0); Vo, Ve = odd_dirs(G0, A0)
    def odd_norm(xx):
        A, B = point(xx); Gm = grad(A, B, G0); return np.linalg.norm(Gm[:5] @ Vo)
    n1, n2 = odd_norm(X), odd_norm(X / 2)
    expo = np.log(n1 / n2) / np.log(2)
    print(f"  ungerader Gradient (Basis vom Baum) bei x: {n1:.4e}, bei x/2: {n2:.4e}, Exponent {expo:.4f}")
    D3_ok = rd == 4 and o_t < 1e-8 and 0.8 <= expo <= 1.2
else:
    D3_ok = False
print(f"  D3: {'erfuellt' if D3_ok else 'nicht erfuellt'}")

print("\nUrteil nach Vorab:", "trägt" if (D1_ok and D2_ok and D3_ok) else ("trägt teilweise" if D1_ok and (D2_ok or (len(null_g) == 1)) else "widerlegt"))
print("Ende k474.")
