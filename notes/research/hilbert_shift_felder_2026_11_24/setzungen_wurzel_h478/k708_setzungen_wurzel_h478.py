"""k708 (H478): Rechnung gemaess Vorab_H478.md. Teil K1, K2, K3. KEIN Urteil, keine K4-Auswertung.
Reelle Rechnung auf R^16 (Sedenionen, Cayley-Dickson (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c))), numpy.
Abweichung von der Vorab-Notiz: sympy ist hier nicht installiert; alle Rechnungen numerisch (Gegenprobe exakt in k708b)."""
import numpy as np, itertools, math
nrm = np.linalg.norm
TOL = 1e-12
rng = np.random.default_rng(708)

def conj(x):
    y = -x.copy(); y[0] = x[0]; return y
def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])
def LR(n, idx):
    E = np.eye(n)
    L = np.array([mul(E[idx], E[k]) for k in range(n)]).T
    R = np.array([mul(E[k], E[idx]) for k in range(n)]).T
    return L, R
def expm(A):
    s = max(0, int(np.ceil(np.log2(max(nrm(A), 1e-16)))) + 2)
    B = A / 2 ** s; T = np.eye(len(A)); S = T.copy()
    for k in range(1, 30):
        T = T @ B / k; S = S + T
    for _ in range(s): S = S @ S
    return S

N = 16; I = np.eye(N)
L8, R8 = LR(N, 8)
G = -L8 / 2 - R8
C16 = np.diag([1.0] * 8 + [-1.0] * 8)
JB = L8 @ C16; X = R8 @ C16; JL = np.linalg.inv(L8) @ R8
CB, CX, CL = (I + JB) / 2, (I + X) / 2, (I + JL) / 2
KER = [0, 8]
Pker = np.zeros((N, N)); Pker[0, 0] = Pker[8, 8] = 1
Kb = lambda M: M[np.ix_(KER, KER)]
sx = np.array([[0, 1], [1, 0.]])
vp = np.zeros(N); vp[0] = vp[8] = 1 / math.sqrt(2)
vm = np.zeros(N); vm[0] = 1 / math.sqrt(2); vm[8] = -1 / math.sqrt(2)
def pr(s): print(s)
def fm(M): return np.round(M, 12).tolist()

pr("=== k708 / H478: Rechnung ohne Urteil ===")
pr("Konstruktion: ||L8^2+1|| = %.1e, ||J_B^2-1|| = %.1e, ||X^2-1|| = %.1e, ||J_L^2-1|| = %.1e" % (
    nrm(L8 @ L8 + I), nrm(JB @ JB - I), nrm(X @ X - I), nrm(JL @ JL - I)))

pr("\n=== K1 ===")
pr("Kernbloecke (Zeilen/Spalten e0,e8):")
for nm, M in (("J_B", JB), ("X", X), ("L8*C16", L8 @ C16), ("L8", L8), ("C16", C16), ("G", G)):
    pr(f"  {nm:7s} = {fm(Kb(M))}")
rJ, rX, rL = nrm(Kb(JB) - sx), nrm(Kb(X) - sx), nrm(Kb(L8 @ C16) - sx)
pr(f"K1a Reste ||J_B-sx|| = {rJ:.2e}, ||X-sx|| = {rX:.2e}, ||L8C16-sx|| = {rL:.2e}")
K1a = max(rJ, rX, rL) < TOL
pr(f"K1a erfüllt: {K1a}")
CBX = CB @ CX
Pvp = np.outer(vp, vp)
rk = np.linalg.matrix_rank(CBX, tol=1e-9)
rb = nrm(CBX - Pvp)
pr(f"K1b Rang(C_B C_X) = {rk}; ||C_B C_X - |v+><v+||| = {rb:.2e}; Rang(C_X C_B) = {np.linalg.matrix_rank(CX@CB, tol=1e-9)}, ||C_X C_B - |v+><v+||| = {nrm(CX@CB-Pvp):.2e}")
pr(f"K1b erfüllt: {rk == 1 and rb < TOL}")
rc = nrm(CL - Pker)
pr(f"K1c ||C_L - P_Kern|| = {rc:.2e}, Rang C_L = {np.linalg.matrix_rank(CL, tol=1e-9)}")
pr(f"K1c erfüllt: {rc < TOL}")
wp = vp @ ((I + C16) / 2) @ vp; wm = vp @ ((I - C16) / 2) @ vp
pr(f"K1d Gewichte von v+ unter C16: (1+C)/2: {wp:.12f}, (1-C)/2: {wm:.12f}")
pr(f"K1d erfüllt: {abs(wp - .5) < TOL and abs(wm - .5) < TOL}")
ep = (np.eye(2) + sx) / 2
vK = np.array([1, 1]) / math.sqrt(2)
re = nrm(ep - np.outer(vK, vK))
pr(f"K1e e+ = (1+sx)/2 = {fm(ep)}; ||e+ - |v+><v+||| = {re:.2e}")
pr(f"K1e erfüllt: {re < TOL}")

# gemeinsame Eigenraeume
ops = {"C16": C16, "J_B": JB, "X": X, "J_L": JL, "J_L.C16": JL @ C16}
pr("\nInvolutionen unter {C16, J_B, X, J_L, J_L.C16}: ||M^2-1||")
inv = {}
for nm, M in ops.items():
    r = nrm(M @ M - I); pr(f"  {nm:8s} {r:.2e}  symmetrisch: {nrm(M-M.T)<TOL}")
    if r < 1e-9: inv[nm] = M
pr("Paare (vertauschend) und gemeinsame Eigenraeume (Dimensionen (+,+),(-,-),(+,-),(-,+)):")
ones = []
for (a, A), (b, B) in itertools.combinations(inv.items(), 2):
    cm = nrm(A @ B - B @ A)
    if cm > 1e-9:
        pr(f"  [{a},{b}] ||[A,B]|| = {cm:.2e}: vertauschen nicht"); continue
    dims = {}
    for sa, sb in ((1, 1), (-1, -1), (1, -1), (-1, 1)):
        P = (I + sa * A) / 2 @ ((I + sb * B) / 2)
        d = int(np.linalg.matrix_rank(P, tol=1e-9)); dims[(sa, sb)] = d
        if d == 1:
            u, s, vt = np.linalg.svd(P); v = u[:, 0]
            v = v / v[np.argmax(np.abs(v))]
            ones.append((a, b, sa, sb, v))
    pr(f"  [{a},{b}] ||[A,B]|| = {cm:.1e}: " + ", ".join(f"({'+' if k[0]>0 else '-'},{'+' if k[1]>0 else '-'}) {d}" for k, d in dims.items()) + f"  (Summe {sum(dims.values())})")
pr("Gemeinsame Eigenraeume der Dimension 1:")
for a, b, sa, sb, v in ones:
    nz = np.where(np.abs(v) > 1e-9)[0].tolist()
    inker = all(i in KER for i in nz)
    s = f"  ({a}={sa:+d}, {b}={sb:+d}): Traeger {nz}, Vektor-Einträge {np.round(v[nz],6).tolist()}"
    if inker:
        s += f"; liegt im Kern, Winkel = {math.degrees(math.atan2(v[8], v[0])) % 180:.6f} Grad (mod 180)"
    pr(s)
if not ones: pr("  (keine)")

# ================= K2
pr("\n=== K2 ===")
pr("Konvention: (e^{tG} f)(x) = f(e^{-tG} x); Orbit-Spann numerisch: f_t an vielen Zufallspunkten ausgewertet, Rang per SVD (rel. Schwelle 1e-9).")
GK = Kb(G)
pr(f"G_K (Kernblock von G) = {fm(GK)}; Eigenwerte = {np.round(np.linalg.eigvals(GK),12).tolist()}; ||G_K + G_K^T|| = {nrm(GK+GK.T):.2e}")
pr(f"  -> Drehgenerator, Rate |lambda| = {abs(np.linalg.eigvals(GK)[0].imag):.12f} (3/2 = 1.5)")

class Poly:
    def __init__(s, n, d=None): s.n = n; s.d = dict(d or {})
    def __add__(s, o):
        r = dict(s.d)
        for k, v in o.d.items(): r[k] = r.get(k, 0) + v
        return Poly(s.n, r)
    def scale(s, c): return Poly(s.n, {k: c * v for k, v in s.d.items()})
    def lap(s):
        r = {}
        for k, v in s.d.items():
            for i in range(s.n):
                if k[i] >= 2:
                    kk = list(k); kk[i] -= 2; kk = tuple(kk)
                    r[kk] = r.get(kk, 0) + v * k[i] * (k[i] - 1)
        return Poly(s.n, r)
    def r2(s):
        r = {}
        for k, v in s.d.items():
            for i in range(s.n):
                kk = list(k); kk[i] += 2; kk = tuple(kk); r[kk] = r.get(kk, 0) + v
        return Poly(s.n, r)
    def ev(s, X):  # X: (m, n)
        out = np.zeros(len(X))
        for k, v in s.d.items(): out += v * np.prod(X ** np.array(k), axis=1)
        return out
    def norm(s): return max([abs(v) for v in s.d.values()] + [0])
def linpow(a, k):
    n = len(a); P = Poly(n, {tuple([0] * n): 1.0})
    for _ in range(k):
        r = {}
        for key, v in P.d.items():
            for i in range(n):
                if a[i] != 0:
                    kk = list(key); kk[i] += 1; kk = tuple(kk); r[kk] = r.get(kk, 0) + v * a[i]
        P = Poly(n, r)
    return P
def harm(f, k, n):
    """Harmonische Projektion eines homogenen Polynoms vom Grad k in n Variablen:
    H f = sum_j (-1)^j Gamma(n/2+k-1-j) / (4^j j! Gamma(n/2+k-1)) r^{2j} Lap^j f."""
    if k < 2: return f
    res = Poly(n); cur = f
    for j in range(k // 2 + 1):
        c = (-1) ** j * math.exp(math.lgamma(n / 2 + k - 1 - j) - math.lgamma(n / 2 + k - 1)) / (4 ** j * math.factorial(j))
        t = cur
        for _ in range(j): t = t.r2()
        res = res + t.scale(c)
        cur = cur.lap()
    return res

def orbit_rank(h, A, n, nt=60, npts=400, extra=None):
    """A: Generator (n x n), Wirkung f(e^{-tA}x). Rueckgabe: Rang des Orbits, Rang der Vereinigung mit 'extra' (Liste Poly) ."""
    Xp = rng.normal(size=(npts, n))
    ts = rng.uniform(0, 8, nt)
    rows = np.array([h.ev(Xp @ expm(-t * A).T) for t in ts])  # f(e^{-tA} x): x als Zeile -> (e^{-tA} x)^T = x e^{-tA}^T
    def rk(M):
        s = np.linalg.svd(M, compute_uv=False); return int(np.sum(s > 1e-9 * s[0])) if s[0] > 1e-14 else 0
    ro = rk(rows)
    ru = rk(np.vstack([rows] + [e.ev(Xp)[None, :] for e in extra])) if extra else None
    return ro, ru, Xp

def modes(k, i0, i1, n):
    """Re, Im (x_i0 + i x_i1)^k als Poly in n Variablen."""
    re, im = {}, {}
    for m in range(k + 1):
        key = [0] * n; key[i0] = k - m; key[i1] = m; key = tuple(key)
        c = math.comb(k, m)
        if m % 4 == 0: re[key] = re.get(key, 0) + c
        elif m % 4 == 2: re[key] = re.get(key, 0) - c
        elif m % 4 == 1: im[key] = im.get(key, 0) + c
        else: im[key] = im.get(key, 0) - c
    return [Poly(n, re), Poly(n, im)]

pr("\n-- K2 Kern, 2 Variablen (x0, x8); Start v+ = 45 Grad, Kontrolle (a) e0 = 0 Grad --")
K2ok = True
for name, a in (("v+ (45 Grad)", np.array([1, 1]) / math.sqrt(2)), ("e0 (0 Grad)  ", np.array([1.0, 0.0]))):
    for k in range(0, 6):
        h = harm(linpow(a, k), k, 2)
        lap = h.lap().norm()
        ro, ru, _ = orbit_rank(h, GK, 2, extra=modes(k, 0, 1, 2))
        # Dimension des Mode-Raums selbst
        mo = modes(k, 0, 1, 2)
        _, rm, _ = orbit_rank(mo[0], GK, 2, extra=[mo[1]])
        gleich = (ro == ru == rm)
        pr(f"  {name} k={k}: |Lap h_k|_max = {lap:.1e}; dim Orbit-Spann = {ro}; dim Mode-Spann {{Re,Im w0^k}} = {rm}; dim(Orbit + Moden) = {ru}; Spann gleich: {gleich}")
        if name.startswith("v+"):
            exp = 1 if k == 0 else 2
            K2ok &= (ro == exp and gleich)
pr(f"K2 (Kern, v+) erfüllt (Dim 1 für k=0, Dim 2 = Moden für k>=1): {K2ok}")

pr("\n-- K2 Kontrolle (b): Quaternionen R^4, e = e2 (Index n/2), G = -L_e/2 - R_e --")
L2, R2 = LR(4, 2); G4 = -L2 / 2 - R2
pr(f"G4 = {fm(G4)}; Kern {{e0,e2}}-Block: {fm(G4[np.ix_([0,2],[0,2])])}; Eigenwerte {np.round(np.linalg.eigvals(G4),6).tolist()}")
pr(f"Kern invariant unter G4: {nrm(G4 @ np.diag([1,0,1,0.]) - np.diag([1,0,1,0.]) @ G4 @ np.diag([1,0,1,0.])) < 1e-12}")
for label, a4, i0, i1 in (("Start (e0+e1)/sqrt2 (ausserhalb Kern)", np.array([1, 1, 0, 0]) / math.sqrt(2), 0, 2),
                          ("Start (e0+e2)/sqrt2 = v+ im Kern, 4-Var.-Projektion", np.array([1, 0, 1, 0]) / math.sqrt(2), 0, 2)):
    pr(f"  {label}")
    for k in range(1, 4):
        h = harm(linpow(a4, k), k, 4)
        ro, ru, Xp = orbit_rank(h, G4, 4, extra=modes(k, i0, i1, 4))
        mo = modes(k, i0, i1, 4); _, rm, _ = orbit_rank(mo[0], G4, 4, extra=[mo[1]])
        # Anteil des Orbits ausserhalb des Kern-Mode-Raums: Rang der Vereinigung minus Rang des Mode-Raums
        pr(f"    k={k}: |Lap h_k|_max = {h.lap().norm():.1e}; dim Orbit-Spann = {ro}; dim Mode-Raum = {rm}; dim(Orbit+Moden) = {ru}; Orbit im Mode-Raum: {ru == rm}; Orbit = Mode-Raum: {ro == ru == rm}")
        # Zusatz: h_k als Funktion nur von (x0,x2)?
        dep = [kk for kk, v in h.d.items() if abs(v) > 1e-12 and (kk[1] > 0 or kk[3] > 0)]
        pr(f"           h_k enthält Monome mit x1 oder x3: {len(dep)>0}")

# ================= K3
pr("\n=== K3 ===")
i2 = Kb(L8); j2 = Kb(JB); k2 = j2 @ i2
pr(f"i = {fm(i2)}; j = {fm(j2)}; k = j.i = {fm(k2)}; i^2 = {fm(i2@i2)}, j^2 = {fm(j2@j2)}, k^2 = {fm(k2@k2)}")
pr(f"Antikommutatoren {{i,j}}, {{i,k}}, {{j,k}}: {[round(nrm(A@B+B@A),12) for A,B in ((i2,j2),(i2,k2),(j2,k2))]}")
def ann(v, trans=False):
    """Loese (a i + b j + c k) v = 0 (bzw. mit u^T)."""
    cols = []
    for M in (i2, j2, k2):
        cols.append((M.T if trans else M) @ v)
    A = np.array(cols).T  # 2x3
    u, s, vt = np.linalg.svd(A)
    r = int(np.sum(s > 1e-12))
    ns = vt[r:]
    return r, ns, A
def lineinfo(ns):
    return ns[0] / ns[0][np.argmax(np.abs(ns[0]))]
def usq(c):
    u = c[0] * i2 + c[1] * j2 + c[2] * k2
    return u @ u
def refl(phi):
    return np.array([[math.cos(2 * phi), math.sin(2 * phi)], [math.sin(2 * phi), -math.cos(2 * phi)]])
def nplus_minus(S):
    ep_, em_ = (np.eye(2) + S) / 2, (np.eye(2) - S) / 2
    return {"n+ = e- i e+": em_ @ i2 @ ep_, "n- = e+ i e-": ep_ @ i2 @ em_}
def coords(U):
    """U in span{i,j,k}? Koordinaten (a,b,c) und Rest."""
    B = np.array([i2.ravel(), j2.ravel(), k2.ravel()]).T
    c, *_ = np.linalg.lstsq(B, U.ravel(), rcond=None)
    return c, nrm(B @ c - U.ravel())
K3res = {}
for name, deg, Sname in (("45 Grad (v+)", 45, "j = J_B|Kern"), ("0 Grad (e0)", 0, "C = diag(1,-1)"), ("20 Grad", 20, "Spiegelung S_20")):
    phi = math.radians(deg); v = np.array([math.cos(phi), math.sin(phi)])
    S = refl(phi)
    pr(f"\n-- Strahl {name}, v = {np.round(v,10).tolist()}; Spiegelung S_phi = {fm(S)} ({Sname}) --")
    for tr in (False, True):
        r, ns, A = ann(v, tr)
        lbl = "u^T v = 0" if tr else "u v = 0  "
        c = lineinfo(ns)
        u2 = usq(c)
        pr(f"  {lbl}: Rang = {r}, Dim Lösungsraum = {len(ns)}; Basis (a,b,c) = {np.round(c,10).tolist()}; u^2 = {fm(u2)} (u^2 = -a^2+b^2+c^2 = {-c[0]**2+c[1]**2+c[2]**2:.2e}); Null: {abs(-c[0]**2+c[1]**2+c[2]**2) < 1e-12}")
        # Vergleich mit n± aus Idempotenten von S_phi
        for nn, U in nplus_minus(S).items():
            cc, res = coords(U)
            prop = nrm(np.cross(np.append(cc, 0)[:3], c)) if True else 0
            par = nrm(np.cross(cc, c)) / max(nrm(cc), 1e-300) if nrm(cc) > 1e-12 else float('nan')
            pr(f"       {nn}: Koordinaten (a,b,c) = {np.round(cc,10).tolist()} (Rest in span {res:.1e}), n^2 = {fm(U@U)}, proportional zur Annullatorlinie: {par < 1e-9}")
    K3res[deg] = None
pr("\nZusatz: Ob 45 Grad besonders ist -> der Annullator ist für JEDEN Strahl eine Nullgerade (siehe u^2 oben); nur bei 45 Grad ist S_phi = j = J_B|Kern.")
pr("Zusatz: Idempotente-Spiegelung S_phi und i antikommutieren? ||{S_phi, i}|| für 0, 20, 45 Grad: " + str([round(nrm(refl(math.radians(d)) @ i2 + i2 @ refl(math.radians(d))), 12) for d in (0, 20, 45)]))
pr("\n=== Ende k708 (kein Urteil, K4 nicht ausgewertet) ===")
