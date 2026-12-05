"""k709 (Test H479): Ruht an der Wand zu M genau der 45-Grad-Strahl des Kerns?
Vorab: Vorab_H479.md. Aufruf ohne Argumente (nur numpy); Ausgabe nach stdout (k709_out.txt). Kein Urteil, nur Zahlen.
Wandprodukt unveraendert aus k494/k495 (mul, conj, Lmat, Rmat, Gmat)."""
import itertools
import numpy as np

rng = np.random.default_rng(709)
np.set_printoptions(precision=6, suppress=True, linewidth=150)


def conj(x):
    n = len(x)
    if n == 1:
        return x.copy()
    h = n // 2
    return np.concatenate([conj(x[:h]), -x[h:]])


def mul(x, y, gs):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    g, rest = gs[-1], gs[:-1]
    return np.concatenate([mul(a, c, rest) + g * mul(conj(d), b, rest), mul(d, a, rest) + mul(b, conj(c), rest)])


def E(n, k):
    e = np.zeros(n)
    e[k] = 1.0
    return e


def Lmat(u, gs):
    n = len(u)
    return np.array([mul(u, E(n, k), gs) for k in range(n)]).T


def Rmat(u, gs):
    n = len(u)
    return np.array([mul(E(n, k), u, gs) for k in range(n)]).T


def Gmat(X, gs):
    return -0.5 * Lmat(X, gs) - Rmat(X, gs)


def nullsp(M, tol=1e-9):
    """Orthonormale Basis des Kerns (reell oder komplex) per SVD."""
    U, s, Vh = np.linalg.svd(M)
    r = int((s > tol).sum())
    return Vh[r:].conj().T


GS = [+1, -1]
m = lambda x, y: mul(x, y, GS)
one, j, i = E(4, 0), E(4, 1), E(4, 2)
k = m(j, i)
ep, em = (one + j) / 2, (one - j) / 2
npl, nmi = m(m(em, i), ep), m(m(ep, i), em)
B4 = np.array([ep, em, npl, nmi]).T          # Spalten: e+, e-, n+, n-
co = lambda v: np.linalg.solve(B4, v)
names = ["1", "j", "i", "k"]


def fmt(v):
    return "(" + ", ".join(f"{names[q]}:{v[q]:+.4g}" for q in range(4)) + ")"


def Lu(a, b, c):  # u = a i + b j + c k
    return Lmat(a * i + b * j + c * k, GS)


print("H479 (k709)  Ruhender Strahl an der Wand zu M")
print("\n=== Verifikation (Konventionen aus k494/k495; Komponentenreihenfolge 1, j, i, k) ===")
print(f"  i^2 = {m(i, i)}, j^2 = {m(j, j)}, k^2 = {m(k, k)}")
print(f"  k = j*i = {m(j, i)} (k erzeugt als j*i; i*j = {m(i, j)})")
print(f"  e+ idempotent: {np.abs(m(ep, ep) - ep).max():.1e}, e- idempotent: {np.abs(m(em, em) - em).max():.1e}, e+ e- = {np.abs(m(ep, em)).max():.1e}")
print(f"  n+ = e- i e+ = {npl}  Soll (i-k)/2: Rest {np.abs(npl - (i - k) / 2).max():.1e}")
print(f"  n- = e+ i e- = {nmi}  Soll (i+k)/2: Rest {np.abs(nmi - (i + k) / 2).max():.1e}")
for _ in range(3):
    A, B = rng.normal(size=2)
    u = A * npl + B * nmi
    print(f"  u = A n+ + B n- (A={A:+.3f}, B={B:+.3f}): u^2 = {m(u, u)}, -AB = {-A * B:+.6f}")
Gj = Gmat(j, GS)
for nm_, v in (("e+", ep), ("e-", em), ("n+", npl), ("n-", nmi)):
    lam = (Gj @ v) @ v / (v @ v)
    print(f"  G_j {nm_} = {lam:+.4f} {nm_}  (Rest {np.abs(Gj @ v - lam * v).max():.1e})")
print(f"  Spektrum G_j: {np.sort(np.linalg.eigvals(Gj).real)}")
print(f"  Produkte: n+ e+ = n+? {np.abs(m(npl, ep) - npl).max():.1e}; e- n+ = n+? {np.abs(m(em, npl) - npl).max():.1e}; n+ e- = 0? {np.abs(m(npl, em)).max():.1e}; e+ n+ = 0? {np.abs(m(ep, npl)).max():.1e}")
print(f"  Zusatz: Anti-Kommutation i j + j i = {m(i, j) + m(j, i)}, j k + k j = {m(j, k) + m(k, j)}, i k + k i = {m(i, k) + m(k, i)}")
# Quadrat beliebiger u in span{i,j,k}
res = 0.0
for _ in range(100):
    a, b, c = rng.normal(size=3)
    u = a * i + b * j + c * k
    res = max(res, np.abs(m(u, u) - (-a * a + b * b + c * c) * one).max())
print(f"  u = a i + b j + c k: u^2 = (-a^2 + b^2 + c^2) * 1, max Rest {res:.1e}  => Nullkegel: a^2 = b^2 + c^2")

# ---------------------------------------------------------------- K1
print("\n=== K1: Kern von L_u auf der 4-dim. Algebra, u = A n+ + B n- ===")
print("  Basis-Koordinaten (e+, e-, n+, n-) der Kern-Vektoren; Spannvergleich mit span{e-, n+} (B=0), span{e+, n-} (A=0)")


def span_eq(V, W, tol=1e-9):
    if V.shape[1] != W.shape[1]:
        return False
    return np.linalg.matrix_rank(np.hstack([V, W]), tol=tol) == V.shape[1]


S_Bnull = np.array([em, npl]).T
S_Anull = np.array([ep, nmi]).T
for A, B in [(1, 0), (0, 1), (1, 1), (1, -1), (2, 0.5), (1, 1e-3), (-3, 0)]:
    u = A * npl + B * nmi
    L = Lmat(u, GS)
    N = nullsp(L)
    cb = np.array([co(N[:, q]) for q in range(N.shape[1])]) if N.shape[1] else np.zeros((0, 4))
    extra = ""
    if N.shape[1]:
        extra = f"; = span{{e-,n+}}: {span_eq(N, S_Bnull)}; = span{{e+,n-}}: {span_eq(N, S_Anull)}"
    print(f"  (A,B) = ({A},{B}): u^2 = {m(u, u)[0]:+.4g}, dim Kern = {N.shape[1]}, Rang = {np.linalg.matrix_rank(L, tol=1e-9)}{extra}")
    for q in range(N.shape[1]):
        print(f"      Kern-Vektor {q + 1} in (e+, e-, n+, n-): {cb[q]}")
# Rang von L_u in Abhaengigkeit von A,B (Raster)
bad = []
for A in (-2, -1, -0.5, 0, 0.5, 1, 2):
    for B in (-2, -1, -0.5, 0, 0.5, 1, 2):
        if A == 0 and B == 0:
            continue
        d = nullsp(Lmat(A * npl + B * nmi, GS)).shape[1]
        if (d > 0) != (A * B == 0):
            bad.append((A, B, d))
print(f"  Raster A,B in {{-2..2}}: Kern nicht trivial genau bei A*B = 0?  Abweichungen: {bad if bad else 'keine'}")

# ---------------------------------------------------------------- K2
print("\n=== K2: u = a i + b j + c k != 0 mit L_u (x*1 + y*j) = 0 fuer ein (x,y) != 0 ===")
P12 = np.eye(4)[:, :2]  # span{1, j}


def smin(a, b, c):
    return np.linalg.svd(Lu(a, b, c) @ P12, compute_uv=False)[-1]


# dichtes Raster auf der Einheitssphaere (a,b,c)
nth, nph = 361, 720
best = []
vals = np.zeros((nth, nph))
for ti, th in enumerate(np.linspace(0, np.pi, nth)):
    for pi_, ph in enumerate(np.linspace(0, 2 * np.pi, nph, endpoint=False)):
        vals[ti, pi_] = smin(np.cos(th), np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph))
print(f"  Raster: {nth} x {nph} Punkte auf der Sphaere (a = cos th, b = sin th cos ph, c = sin th sin ph); kleinster sigma_min = {vals.min():.3e}")
# lokale Minima verfeinern (Nelder-Mead-artig per einfacher Koordinatensuche)


def refine(p, it=60):
    p = np.array(p, float)
    f = lambda q: smin(*(q / np.linalg.norm(q)))
    step = 0.01
    fb = f(p)
    for _ in range(it * 10):
        imp = False
        for d in np.vstack([np.eye(3), -np.eye(3)]):
            q = p + step * d
            fq = f(q)
            if fq < fb:
                p, fb, imp = q, fq, True
        if not imp:
            step /= 2
            if step < 1e-13:
                break
    return p / np.linalg.norm(p), fb


cands = []
for ti in range(nth):
    for pi_ in range(nph):
        v = vals[ti, pi_]
        if v < 0.05:
            nb = [vals[min(max(ti + dt, 0), nth - 1), (pi_ + dp) % nph] for dt in (-1, 0, 1) for dp in (-1, 0, 1) if (dt, dp) != (0, 0)]
            if v <= min(nb):
                th, ph = np.linspace(0, np.pi, nth)[ti], 2 * np.pi * pi_ / nph
                cands.append(np.array([np.cos(th), np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph)]))
sols = []
for p in cands:
    q, fq = refine(p)
    if fq < 1e-7:
        if q[0] < 0:
            q = -q
        if not any(np.abs(q - s[0]).max() < 1e-4 for s in sols):
            sols.append((q, fq))
print(f"  lokale Minima im Raster: {len(cands)}; davon verfeinert mit sigma_min < 1e-7 (bis auf Vorzeichen): {len(sols)}")
for q, fq in sols:
    a, b, c = q
    Nn = nullsp(Lu(a, b, c) @ P12, 1e-7)
    ang = [np.degrees(np.arctan2(Nn[1, t], Nn[0, t])) % 180 for t in range(Nn.shape[1])]
    print(f"    (a,b,c) = ({a:+.6f}, {b:+.6f}, {c:+.6f}), sigma_min = {fq:.1e}, u^2 = {(-a * a + b * b + c * c):+.2e}, a:b:c = 1:{b / a:+.6f}:{c / a:+.6f}; "
          f"Kern in span{{1,j}}: dim {Nn.shape[1]}, Winkel von (x,y) in der Ebene (1,j): {np.round(ang, 5)} Grad")
# Vergleich mit n+- (a=1, b=0, c=-+1)
print(f"  Vergleich: n+ ~ (a,b,c) = (1, 0, -1)/sqrt2, n- ~ (1, 0, +1)/sqrt2; e- = (1 - j)/2 liegt bei -45 Grad = 135 Grad, e+ bei +45 Grad")
for nm_, uu in (("n+", (1, 0, -1)), ("n-", (1, 0, 1))):
    N = nullsp(Lu(*uu) @ P12)
    print(f"    L_{nm_} auf span{{1,j}}: Kern-Dim {N.shape[1]}, Winkel (x,y): {[round(float(np.degrees(np.arctan2(N[1, t], N[0, t])) % 180), 5) for t in range(N.shape[1])]}")

print("\n  Nullkegel u^2 = 0 in span{i,j,k}: u = (1, cos phi, sin phi) i,j,k-Koeffizienten (a=1, b=cos phi, c=sin phi)")
print("  phi[Grad]  dim ker L_u (4-dim)  dim ker(L_u|span{1,j})  Rang L_u")
rows = []
for phd in list(range(0, 360, 15)) + [90.0, 270.0, 180.0]:
    ph = np.radians(phd)
    L = Lu(1, np.cos(ph), np.sin(ph))
    N = nullsp(L)
    N2 = nullsp(L @ P12)
    print(f"  {phd:7.1f}   {N.shape[1]}                   {N2.shape[1]}                       {np.linalg.matrix_rank(L, tol=1e-9)}")
dims = set()
for ph in np.linspace(0, 2 * np.pi, 7200, endpoint=False):
    L = Lu(1, np.cos(ph), np.sin(ph))
    dims.add((nullsp(L).shape[1], nullsp(L @ P12).shape[1]))
print(f"  Feinraster 7200 Winkel: auftretende (dim ker L_u, dim ker L_u|span{{1,j}}) = {sorted(dims)}")
print("  Kern von L_u (4-dim) fuer Nullelemente, in (e+, e-, n+, n-); phi = 0, 90, 180, 270, 45, 135, 30:")
for phd in (0, 90, 180, 270, 45, 135, 30):
    ph = np.radians(phd)
    N = nullsp(Lu(1, np.cos(ph), np.sin(ph)))
    print(f"    phi = {phd:3d}: dim {N.shape[1]}, Basis in (e+,e-,n+,n-):")
    for q in range(N.shape[1]):
        print(f"        {np.array(co(N[:, q]))}")
# Bei phi = 0: u = i + j...; b=cos phi => phi=0 ist u = i + j.

# Schnitt mit span{1,j} im Nullkegel: gibt es Nullelemente mit j-Anteil, die ruhende Vektoren haben?
cnt = 0
for ph in np.linspace(0, 2 * np.pi, 36000, endpoint=False):
    if abs(np.sin(ph)) < 1e-9 and False:
        continue
    L = Lu(1, np.cos(ph), np.sin(ph))
    if smin(1, np.cos(ph), np.sin(ph)) < 1e-9 * 1:
        cnt += 1
print(f"  Nullelemente (36000 Winkel phi) mit ruhendem Vektor in span{{1,j}}: {cnt} Treffer (sigma_min < 1e-9); Treffer mit b = cos phi != 0: "
      f"{sum(1 for ph in np.linspace(0, 2 * np.pi, 36000, endpoint=False) if smin(1, np.cos(ph), np.sin(ph)) < 1e-9 and abs(np.cos(ph)) > 1e-6)}")
for ph in np.linspace(0, 2 * np.pi, 36000, endpoint=False):
    if smin(1, np.cos(ph), np.sin(ph)) < 1e-9:
        print(f"      phi = {np.degrees(ph):8.3f} Grad: (a,b,c) = (1, {np.cos(ph):+.5f}, {np.sin(ph):+.5f})")

# ---------------------------------------------------------------- K3
print("\n=== K3: Woerterbuecher Kern -> Wand ===")
print("  Kern-Strahl v_kappa = cos(kappa) 1 + sin(kappa) e8; G_K = [[0, 3/2], [-3/2, 0]]")
GK = np.array([[0, 1.5], [-1.5, 0]])
ew, EV = np.linalg.eig(GK)
for q in range(2):
    v = EV[:, q] / EV[0, q]
    print(f"  G_K Eigenwert {ew[q]:+.4f}: Eigenvektor ~ (1, {v[1]:+.4f}) i.e. 1 {'+' if v[1].imag >= 0 else '-'} {abs(v[1]):.0f} i*e8")
print("  Konvention: G_K(x,y)^T = (3/2 y, -3/2 x); (1 - i e8) = (1, -i): G_K -> -(3/2) i (1, -i). Eigenwert -(3/2)i  <->  G_j e+ = -3/2  =>  (1 - i e8) -> 2 e+ passt (DW).")
print("  (1 + i e8): Eigenwert +(3/2) i <-> G_j e- = +3/2 => (1 + i e8) -> 2 e-.  DW' (vertauscht) ist die gegenlaeufige Zuordnung.")

nullcone = lambda ph: Lu(1, np.cos(ph), np.sin(ph))
PH = np.linspace(0, 2 * np.pi, 7200, endpoint=False)
LCONE = [nullcone(ph) for ph in PH]


def rest_curve(Dv):
    """min ueber Nullkegel (reell) von |L_u Dv|, u normiert (a=1) und u = j-freie Randrichtungen a=0 (nur u=0 -> ausgeschlossen)."""
    return np.array([np.linalg.norm(L @ Dv) for L in LCONE])


def real_dict(name, e8img):
    print(f"\n  Woerterbuch {name}: 1 -> 1, e8 -> {e8img[0]}")
    img = e8img[1]
    for lab, s in (("v+ = (1 + e8)/sqrt2", 1), ("v- = (1 - e8)/sqrt2", -1)):
        w = (one + s * img) / np.sqrt(2)
        c = co(w)
        wp, wm = c[0] ** 2, c[1] ** 2
        sw = (wp / (wp + wm), wm / (wp + wm)) if wp + wm > 1e-15 else (float('nan'), float('nan'))
        print(f"    D({lab}) in (e+, e-, n+, n-) = {c};  Seitengewichte e+ : e- = {sw[0]:.6f} : {sw[1]:.6f}")
    hits = []
    kap = np.arange(0, 180, 0.5)
    mins = []
    for kd in kap:
        w = np.cos(np.radians(kd)) * one + np.sin(np.radians(kd)) * img
        r = rest_curve(w / np.linalg.norm(w))
        mins.append(r.min())
    mins = np.array(mins)
    print(f"    Raster 0.5 Grad (360 Winkel kappa in [0,180)) x 7200 Nullelemente: kleinstes min|L_u D(v)| = {mins.min():.3e} bei kappa = {kap[mins.argmin()]}")
    # Verfeinerung: Winkel kappa, bei denen Minimum ~0
    fine = np.arange(0, 180, 0.01)
    fm = []
    for kd in fine:
        w = np.cos(np.radians(kd)) * one + np.sin(np.radians(kd)) * img
        w = w / np.linalg.norm(w)
        fm.append(min(np.linalg.norm(L @ w) for L in LCONE[::10]))
    fm = np.array(fm)
    loc = [q for q in range(len(fine)) if fm[q] < 1e-2 and fm[q] <= fm[q - 1] and fm[q] <= fm[(q + 1) % len(fine)]]
    print(f"    Feinraster 0.01 Grad (Nullkegel auf 720 Winkeln): kleinstes Minimum {fm.min():.3e}; lokale Minima < 1e-2 bei kappa = {[round(float(fine[q]), 2) for q in loc]}")
    # Exakte Bedingung per Probe bei 45 und 135 Grad
    for kd in (45, 135, 0, 90):
        w = np.cos(np.radians(kd)) * one + np.sin(np.radians(kd)) * img
        r = rest_curve(w / np.linalg.norm(w))
        print(f"      kappa = {kd:3d}: min_u |L_u D(v)|/|D(v)| = {r.min():.3e} (bei phi = {np.degrees(PH[r.argmin()]):.2f} Grad)")


real_dict("D1", ("j", j))
real_dict("D2", ("i", i))
real_dict("D3", ("k", k))

print("\n  Woerterbuch DW (komplex-linear): (1 - i_c e8) -> 2 e+, (1 + i_c e8) -> 2 e-; also 1 -> 1, e8 -> i_c j.")
print("  D(v_kappa) = cos(kappa) + i_c sin(kappa) j = e^{+i kappa} e+ + e^{-i kappa} e-;  DW': e^{-i kappa} e+ + e^{+i kappa} e-.")
for nm_, sg in (("DW", +1), ("DW'", -1)):
    for lab, kd in (("v+ (45 Grad)", 45), ("v- (135 Grad = -45 Grad bis Vorzeichen)", -45)):
        kk = np.radians(kd)
        cp, cm = np.exp(1j * sg * kk), np.exp(-1j * sg * kk)
        print(f"    {nm_}: D({lab}) = ({cp:.6f}) e+ + ({cm:.6f}) e-;  Seitengewichte |e+|^2 : |e-|^2 = {abs(cp)**2 / (abs(cp)**2 + abs(cm)**2):.6f} : {abs(cm)**2 / (abs(cp)**2 + abs(cm)**2):.6f}")
print("  (Seitengewichte sind fuer jeden reellen kappa 1/2 : 1/2, da |e^{i kappa}| = 1.)")

# komplexer Nullkegel: u = (s^2 + t^2) i + (s^2 - t^2) j + 2 s t k, [s:t] in P^1(C); u^2 = -a^2+b^2+c^2 = 0
Lc = [Lmat(i, GS).astype(complex), Lmat(j, GS).astype(complex), Lmat(k, GS).astype(complex)]


def Lcone(s, t):
    return (s * s + t * t) * Lc[0] + (s * s - t * t) * Lc[1] + 2 * s * t * Lc[2]


def dw_rest(kappa, sg=+1):
    """Gibt (min |L_u w| ueber komplexen Nullkegel, [s:t]) fuer w = e^{i sg kappa} e+ + e^{-i sg kappa} e-.
    L_u w ist quadratisch in t (s = 1); Suche ueber alle Nullstellen der Komponenten plus t = infinity."""
    w = np.exp(1j * sg * kappa) * ep + np.exp(-1j * sg * kappa) * em
    # Komponenten p_q(t) = c0 + c1 t + c2 t^2 durch Auswertung an drei Punkten
    ts = np.array([0.0, 1.0, -1.0])
    vals = np.array([Lcone(1, t) @ w for t in ts])  # 3 x 4
    c0 = vals[0]
    c2 = (vals[1] + vals[2]) / 2 - vals[0]
    c1 = (vals[1] - vals[2]) / 2
    cand = [(1.0, 0.0), (0.0, 1.0)]
    for q in range(4):
        co_ = [c2[q], c1[q], c0[q]]
        if max(abs(x) for x in co_) > 1e-12:
            for r in np.roots(np.trim_zeros(np.array(co_), 'f')):
                cand.append((1.0, r))
    best = (1e9, None)
    for (s, t) in cand:
        uu = Lcone(s, t)
        nrm = np.sqrt(abs(s) ** 2 + abs(t) ** 2) ** 2  # Skala von u: |s|^2+|t|^2 Groesse
        r = np.linalg.norm(uu @ w) / nrm
        if r < best[0]:
            best = (r, (s, t))
    return best


for nm_, sg in (("DW", +1), ("DW'", -1)):
    print(f"\n  {nm_}: komplexe Nullerzeuger u = (s^2+t^2) i + (s^2-t^2) j + 2 s t k, [s:t] in P^1(C); Suche ueber Nullstellen der Komponenten von L_u D(v_kappa)")
    kap = np.arange(0, 180, 0.5)
    rr = np.array([dw_rest(np.radians(kd), sg)[0] for kd in kap])
    print(f"    Raster 0.5 Grad: kleinstes Restmass {rr.min():.3e} bei kappa = {kap[rr.argmin()]}; Anzahl kappa mit Rest < 1e-9: {(rr < 1e-9).sum()}")
    for kd in (0, 45, 90, 135):
        r, st = dw_rest(np.radians(kd), sg)
        print(f"      kappa = {kd:3d}: min_u |L_u D(v)|/(|D(v)| |u|-Skala) = {r:.3e}")
    # reelle Null-Erzeuger (t/s reell oder s=0 -> j-Anteil) fuer DW
    # Fuer reelle Koeffizienten (a,b,c) reell: u = a i + b j + c k mit a = 1:
    rr2 = []
    for kd in kap:
        w = np.exp(1j * sg * np.radians(kd)) * ep + np.exp(-1j * sg * np.radians(kd)) * em
        rr2.append(min(np.linalg.norm(L.astype(complex) @ w) for L in LCONE[::5]))
    print(f"    Nur reelle Null-Erzeuger u (a=1,b=cos phi,c=sin phi, 1440 Winkel): kleinstes Restmass ueber kappa-Raster {min(rr2):.3e} bei kappa = {kap[int(np.argmin(rr2))]}")
    # Restmass bei komplexem kappa = -+ i artanh... : G_K-Eigenvektoren: w = e+ bzw. e-
    for lab, w in (("e+ (Eigenvektor 1 - i e8)", ep), ("e- (Eigenvektor 1 + i e8)", em)):
        r = min(np.linalg.norm(Lcone(1, t) @ w) / (1 + abs(t) ** 2) for t in np.concatenate([np.linspace(-5, 5, 20001), [1e6]]))
        # nur reelle t zur Kontrolle: Nullerzeuger n+- sind t = +-1 ...
        print(f"    Kontrolle: Rest fuer w = {lab}: min ueber reelle t = {r:.3e}")

# ---------------------------------------------------------------- K4
print("\n=== K4: drei Waende, aeusserer Spiegel X = e4 (g3 = +1), Muster (g1, g2, +1) ===")
X = E(8, 4)
for g12 in itertools.product((+1, -1), repeat=2):
    gs = list(g12) + [+1]
    mm = lambda x, y: mul(x, y, gs)
    e0 = E(8, 0)
    Ep, Em = (e0 + X) / 2, (e0 - X) / 2
    Gx = Gmat(X, gs)
    ev = np.sort(np.linalg.eigvals(Gx).real)
    print(f"\n  Muster {tuple(gs)}: X^2 = {mm(X, X)[0]:+.0f}; Spektrum G_X: {np.round(ev, 6)}  (Soll -3/2, -1/2 x3, +1/2 x3, +3/2)")
    print(f"      G e+ = {((Gx @ Ep) @ Ep) / (Ep @ Ep):+.4f} e+  (Rest {np.abs(Gx @ Ep - ((Gx @ Ep) @ Ep) / (Ep @ Ep) * Ep).max():.1e}), G e- = {((Gx @ Em) @ Em) / (Em @ Em):+.4f} e-")
    for lam in (-0.5, +0.5):
        V = nullsp(Gx - lam * np.eye(8))
        print(f"    Eigenraum G_X = {lam:+.1f}: Dimension {V.shape[1]}; Einheitsvektoren-Traeger: {sorted(set(int(q) for q in np.nonzero(np.abs(V).max(axis=1) > 1e-9)[0]))}")
        # Basisvektoren: Standardbasis des Eigenraums = Projektion der Einheitsvektoren
        proj = V @ V.T
        basis = []
        for q in range(8):
            if np.linalg.norm(proj[:, q]) > 1e-9:
                basis.append(proj[:, q])
        # unabhaengige Auswahl
        sel = []
        for b_ in basis:
            if np.linalg.matrix_rank(np.array(sel + [b_]), tol=1e-9) > len(sel):
                sel.append(b_)
        tests = [("Basis", b_) for b_ in sel] + [("zufaellig", V @ rng.normal(size=V.shape[1])) for _ in range(20)]
        nP, nM, v2 = [], [], []
        for lab, v in tests:
            v = v / np.linalg.norm(v)
            nP.append(np.linalg.norm(mm(v, Ep)))
            nM.append(np.linalg.norm(mm(v, Em)))
            v2.append(np.abs(mm(v, v)).max())
        nb = len(sel)
        print(f"      Basisvektoren (aus Projektion, {nb}):  |v e+| = {np.round(nP[:nb], 6)}, |v e-| = {np.round(nM[:nb], 6)}, max|v^2| = {max(v2[:nb]):.1e}")
        print(f"      20 Zufallskombinationen: |v e+| in [{min(nP[nb:]):.3e}, {max(nP[nb:]):.3e}], |v e-| in [{min(nM[nb:]):.3e}, {max(nM[nb:]):.3e}], max|v^2| = {max(v2[nb:]):.1e}")
        print(f"      (Hinweis: L_v e+ = v*e+ ; 'Seite ruht' heisst Norm 0.)  Fuer links-Wirkung auch e*v: |e+ v| max {max(np.linalg.norm(mm(Ep, t[1] / np.linalg.norm(t[1]))) for t in tests):.3e}, |e- v| max {max(np.linalg.norm(mm(Em, t[1] / np.linalg.norm(t[1]))) for t in tests):.3e}")
    # Umgekehrt: u ohne 1-Anteil mit L_u e- = 0 bzw. L_u e+ = 0 (u in span{e1..e7})
    for lab, S in (("L_u e- = 0", Em), ("L_u e+ = 0", Ep)):
        M = np.array([mm(E(8, q), S) for q in range(1, 8)]).T  # 8 x 7, Spalten: e_q * S
        Nn = nullsp(M)
        M8 = np.array([mm(E(8, q), S) for q in range(0, 8)]).T
        N8 = nullsp(M8)
        eq = {}
        for lam in (-0.5, +0.5):
            V = nullsp(Gx - lam * np.eye(8))
            Nfull = np.vstack([np.zeros((1, Nn.shape[1])), Nn])
            eq[lam] = (Nn.shape[1] == V.shape[1]) and (np.linalg.matrix_rank(np.hstack([Nfull, V]), tol=1e-9) == V.shape[1])
        print(f"    {{u ohne 1-Anteil : {lab}}}: Dimension {Nn.shape[1]} (mit 1-Anteil erlaubt: {N8.shape[1]}); gleich Eigenraum G_X=-1/2: {eq[-0.5]}, gleich Eigenraum G_X=+1/2: {eq[+0.5]}")
        # Elemente mit u^2 = 0 im Raum prüfen: u^2 fuer Zufallsvektoren
        vv = [np.concatenate([[0], Nn @ rng.normal(size=Nn.shape[1])]) for _ in range(20)]
        print(f"        u^2 fuer 20 Zufallselemente des Raums: max|u^2| = {max(np.abs(mm(v, v)).max() for v in vv):.1e}")

# ---------------------------------------------------------------- K5
print("\n=== K5: Zahlen ===")
kap = np.pi / 4
Kk = 2 / 3 + (np.tan(kap) ** 2 - 1) / 6
print(f"  K(kappa = 45 Grad) = 2/3 + (tan^2 kappa - 1)/6 = {Kk:.15f}  (2/3 = {2 / 3:.15f})")
print(f"  (1/2) ln 3 = {0.5 * np.log(3):.9f};  artanh(1/2) = {np.arctanh(0.5):.9f}")
for kd in (0, 30, 40, 45, 50, 60, 90):
    kk = np.radians(kd)
    if abs(np.cos(kk)) > 1e-12:
        print(f"  kappa = {kd:3d}: K - 2/3 = {(np.tan(kk) ** 2 - 1) / 6:+.6f}")
