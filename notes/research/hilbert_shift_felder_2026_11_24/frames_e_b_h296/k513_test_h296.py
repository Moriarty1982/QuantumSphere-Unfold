"""k513 (Test H296): beta_sym als Verhaeltnis |B|/|E| der Frames; Feldtensor als Erzeuger der Wandalgebra.
Vorab: Vorab_H296_Frames_E_B.md (Commit 6635b0b). Aufruf aus diesem Ordner: python3 k513_test_h296.py > k513_out.txt
"""
import numpy as np
import mpmath as mp
import sympy as sp
from scipy.linalg import expm

mp.mp.dps = 30
np.set_printoptions(linewidth=200, suppress=True)
TOL = 1e-10
MZ = mp.mpf("91.1880")
MW, SMW = mp.mpf("80.3625"), mp.mpf("0.0077")  # PDG 2026 wie k358/k488
FENSTER = (mp.mpf("0.549074"), mp.mpf("0.549784"))
P0 = mp.log(3) / 2


def zaehl_gamma():
    Z = lambda g: mp.nsum(lambda k: 2 ** (1 - g * mp.sqrt(k * (k + 2) / 3)), [1, mp.inf]) - 1
    return mp.findroot(Z, 1.86)


GL = zaehl_gamma()
BETA = mp.sqrt((GL - 1) / (GL + 1))
X = BETA**2
print(f"Konstanten: gamma_L = {mp.nstr(GL, 12)}, beta_sym = {mp.nstr(BETA, 12)}, x = {mp.nstr(X, 10)}, p0 = {mp.nstr(P0, 10)}")


def mw(b):
    g = (1 + b**2) / (1 - b**2)
    return MZ * g / mp.sqrt(1 + g**2)


def zwert(b):
    return (mw(b) - MW) / SMW


def im_fenster(b):
    return FENSTER[0] <= b <= FENSTER[1]


# ---------------------------------------------------------------- Teil A1
print("\n=== A1 Feldtensor als Erzeuger ===")


def gen4(E, B):
    """dU/dtau = F U mit U = (U0, ux, uy, uz): dU0 = E.u, du = E U0 + u x B."""
    F = np.zeros((4, 4))
    F[0, 1:] = E
    F[1:, 0] = E
    Bx, By, Bz = B
    F[1:, 1:] = np.array([[0, Bz, -By], [-Bz, 0, Bx], [By, -Bx, 0]])
    return F


Kx, Ky, Jz = gen4([1, 0, 0], [0, 0, 0]), gen4([0, 1, 0], [0, 0, 0]), gen4([0, 0, 0], [0, 0, 1])
comm = lambda a, b: a @ b - b @ a
# Wandalgebra als reelle 2x2-Matrizen: i^2 = -1, j^2 = k^2 = +1, k = j i
wi = np.array([[0.0, -1.0], [1.0, 0.0]])
wj = np.array([[1.0, 0.0], [0.0, -1.0]])
wk = wj @ wi
print("Wandalgebra: i^2, j^2, k^2 =", (wi @ wi)[0, 0], (wj @ wj)[0, 0], (wk @ wk)[0, 0])
# Zuordnung Kx -> k/2, Ky -> j/2, Jz -> eps*i/2; eps aus den Kommutatoren bestimmen
best = None
for sx in (1, -1):
    for eps in (1, -1):
        rep = {"Kx": sx * wk / 2, "Ky": wj / 2, "Jz": eps * wi / 2}
        # Strukturkonstanten vergleichen
        res = 0.0
        pairs = [("Kx", "Ky"), ("Ky", "Jz"), ("Jz", "Kx")]
        g4 = {"Kx": Kx, "Ky": Ky, "Jz": Jz}
        for p, q in pairs:
            c4 = comm(g4[p], g4[q])
            # c4 = sum_r c_r g4[r]; Koeffizienten durch Ausgleich
            Bm = np.stack([g4[r].ravel() for r in ("Kx", "Ky", "Jz")], axis=1)
            coef = np.linalg.lstsq(Bm, c4.ravel(), rcond=None)[0]
            c2 = comm(rep[p], rep[q])
            res = max(res, np.abs(c2 - sum(coef[n] * rep[r] for n, r in enumerate(("Kx", "Ky", "Jz")))).max())
        if best is None or res < best[0]:
            best = (res, sx, eps)
print(f"Isomorphie so(2,1) -> Wandalgebra: Kx -> {best[1]:+d} k/2, Ky -> j/2, Jz -> {best[2]:+d} i/2; Rest der Kommutatoren {best[0]:.1e}")
A1_OK = best[0] < TOL
Ex, Ey, Bz = sp.symbols("E_x E_y B_z", real=True)
si, sj, sk = sp.Matrix([[0, -1], [1, 0]]), sp.Matrix([[1, 0], [0, -1]]), sp.Matrix([[0, -1], [1, 0]]).T * 0
sk = sj * si
u = (best[1] * Ex * sk + Ey * sj + best[2] * Bz * si) / 2
print("u^2 - (E^2 - B^2)/4 * 1 =", sp.simplify(u * u - (Ex**2 + Ey**2 - Bz**2) / 4 * sp.eye(2)).tolist(), "(symbolisch)")
# volle Spinorform f = (E + iB).sigma/2, f^2 = s/4
e = sp.symbols("e1:4", real=True)
b = sp.symbols("b1:4", real=True)
sig = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])]
f = sum(((e[n] + sp.I * b[n]) * sig[n] for n in range(3)), sp.zeros(2)) / 2
s_inv = sum(e[n] ** 2 - b[n] ** 2 for n in range(3)) + 2 * sp.I * sum(e[n] * b[n] for n in range(3))
print("f^2 - s/4 * 1 =", sp.simplify(f * f - s_inv / 4 * sp.eye(2)).tolist(), "mit s = E^2 - B^2 + 2i E.B")
print("Typen: E^2 > B^2 hyperbolisch (Spiegel), E^2 = B^2 parabolisch (Null-Einheit), E^2 < B^2 elliptisch (Verdrehung); Q = -u^2 = (B^2 - E^2)/4")

# ---------------------------------------------------------------- Teil A2
print("\n=== A2 Feldregel = Lorentz-Kraft ===")
SIG = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]


def spinor_gen(E, B):
    return sum((E[n] + 1j * B[n]) * SIG[n] for n in range(3)) / 2


def U_aus_spinor(Psi):
    Xm = Psi @ Psi.conj().T
    return np.real(np.array([np.trace(Xm) / 2] + [np.trace(Xm @ SIG[n]) / 2 for n in range(3)]))


A2_res = 0.0
for name, E, B in [("elektrisch", [0, 1, 0], [0, 0, 0]), ("magnetisch", [0, 0.6, 0], [0, 0, 1]), ("Nullfeld", [0, 1, 0], [0, 0, 1]),
                   ("allgemein", [0.3, 1, -0.2], [0.5, 0.1, 0.7])]:
    r = 0.0
    for tau in (0.3, float(P0), 1.0, 2.5):
        U4 = expm(gen4(E, B) * tau) @ np.array([1.0, 0, 0, 0])
        U2 = U_aus_spinor(expm(spinor_gen(E, B) * tau))
        r = max(r, np.abs(U4 - U2).max())
    A2_res = max(A2_res, r)
    print(f"  {name:11s}: max |U(4x4) - U(Spinor)| = {r:.1e}")
fN = spinor_gen([0, 1, 0], [0, 0, 1])
print("  Nullfeld: |f^2| =", np.abs(fN @ fN).max(), "; exp(f tau) = 1 + f tau exakt")
tau = sp.symbols("tau", positive=True)
FN = sp.Matrix(gen4([0, 1, 0], [0, 0, 1]).astype(int))
UN = (sp.eye(4) + FN * tau + FN * FN * tau**2 / 2) * sp.Matrix([1, 0, 0, 0])
print("  Nullfeld: F^3 =", (FN**3).tolist() == sp.zeros(4).tolist(), "; U(tau) =", list(UN), " (gamma = 1 + tau^2/2, gamma v_quer = tau)")
A2_OK = A2_res < TOL

# ---------------------------------------------------------------- Teil A3
print("\n=== A3 Frames auf der Achse b_S ===")


def bvec(E, B):
    E, B = np.array(E, float), np.array(B, float)
    uu = (E @ E + B @ B) / 2
    return (E @ E - B @ B) / (2 * uu), E @ B / uu, np.linalg.norm(np.cross(E, B)) / uu


gl, be = float(GL), float(BETA)
A3_res = 0.0
print("  Frame | r70: (b_S, b_C, b_3) | nach Dualitaetsdrehung 45 Grad: (b_S, b_C, b_3) | |B|/|E| | E^2-Anteil")
for name, cth, t_soll in [("R", 1.0, 0.0), ("M", 1 / gl, be), ("P", 0.0, 1.0), ("T", -1 / gl, 1 / be)]:
    th = np.arccos(cth)
    E = np.array([0.0, 1.0, 0.0])
    B = np.array([0.0, np.cos(th), np.sin(th)])
    E2, B2 = (E + B) / np.sqrt(2), (B - E) / np.sqrt(2)  # E' + iB' = exp(-i pi/4)(E + iB)
    b0, b1 = bvec(E, B), bvec(E2, B2)
    t = np.linalg.norm(B2) / np.linalg.norm(E2)
    pE = E2 @ E2 / (E2 @ E2 + B2 @ B2)
    A3_res = max(A3_res, abs(b1[0] - cth), abs(b1[1]), abs(t - t_soll), abs(b1[2] - b0[2]))
    print(f"  {name}     | ({b0[0]:+.6f}, {b0[1]:+.6f}, {b0[2]:.6f}) | ({b1[0]:+.6f}, {b1[1]:+.6f}, {b1[2]:.6f}) | {t:.7f} | {pE:.6f}")
print(f"  Soll: |B|/|E| = 0, beta_sym, 1, 1/beta_sym; E^2-Anteil von M = 1/(1+x) = {1 / (1 + float(X)):.6f}; groesster Rest {A3_res:.1e}")
bsym = sp.symbols("beta", positive=True)
gam = (1 + bsym**2) / (1 - bsym**2)
print("  symbolisch: b_S(M) - 1/gamma_L =", sp.simplify((1 - bsym**2) / (1 + bsym**2) - 1 / gam),
      "; u_M/u_R - gamma_L =", sp.simplify((1 + bsym**2) / (1 - bsym**2) - gam),
      "; b_3 - 2 beta/(1+beta^2) =", sp.simplify((2 * bsym / (1 + bsym**2) - sp.tanh(2 * sp.atanh(bsym))).rewrite(sp.exp).rewrite(sp.log)))
print(f"  Zahlen fuer M: b_S = 1/gamma_L = {1 / gl:.6f}, u/|L| = gamma_L = {gl:.6f}, b_3 = {2 * be / (1 + be**2):.6f}, magnetischer Energieanteil = {be**2 / (1 + be**2):.6f}")
A3_OK = A3_res < TOL

# ---------------------------------------------------------------- Teil A4
print("\n=== A4 Invarianten ===")


def boost_feld(E, B, v):
    E, B, v = np.array(E, float), np.array(B, float), np.array(v, float)
    g = 1 / np.sqrt(1 - v @ v)
    n = v / np.linalg.norm(v)
    Ep = g * (E + np.cross(v, B)) - (g - 1) * (E @ n) * n
    Bp = g * (B - np.cross(v, E)) - (g - 1) * (B @ n) * n
    return Ep, Bp


A4_res = 0.0
E0, B0 = np.array([0.0, 1.0, 0.0]), np.zeros(3)
for v in (0.2, be, 0.9, 0.999999):
    Ep, Bp = boost_feld(E0, B0, [v, 0, 0])
    s1, s2 = Ep @ Ep - Bp @ Bp, Ep @ Bp
    t = np.linalg.norm(Bp) / np.linalg.norm(Ep)
    A4_res = max(A4_res, abs(s1 - 1) / (Ep @ Ep), abs(s2) / (Ep @ Ep), abs(t - v))
    print(f"  Schub v = {v:.6f}: E^2 - B^2 = {s1:.9f}, E.B = {s2:+.1e}, |B|/|E| = {t:.9f}, u/u_R = {(Ep @ Ep + Bp @ Bp):.6f}")
print(f"  |B|/|E| = v exakt (Rest {A4_res:.1e}); s bleibt 1; P (|B|/|E| = 1) nur fuer v -> 1; T hat s < 0: von R aus mit keinem Schub erreichbar")
print("  Dualitaetsdrehung z -> exp(-i alpha) z: s -> exp(-2i alpha) s (symbolisch):",
      sp.simplify(sum(((e[n] + sp.I * b[n]) * sp.exp(-sp.I * sp.Symbol("alpha", real=True))) ** 2 for n in range(3)) - sp.exp(-2 * sp.I * sp.Symbol("alpha", real=True)) * s_inv))
A4_OK = A4_res < 1e-9

# ---------------------------------------------------------------- Teil A5
print("\n=== A5 Erzeuger als Frame-Zustand ===")
A5_res = 0.0
for t0 in (0.0, 0.3, be):
    for eta in (0.2, 0.7):
        # Vertreter E senkrecht B: E = (0,1,0), B = (0,0,t0); Schub laengs -x erhoeht |B|/|E|
        Ep, Bp = boost_feld([0, 1, 0], [0, 0, t0], [-np.tanh(eta), 0, 0])
        A5_res = max(A5_res, abs(Bp[2] / Ep[1] - (t0 + np.tanh(eta)) / (1 + t0 * np.tanh(eta))))
        # Vertreter E parallel B: E = (0,1,0), B = (0,t0,0); Dualitaetsdrehung E + iB -> exp(i eta)(E + iB)
        z = (np.array([0, 1, 0]) + 1j * np.array([0, t0, 0])) * np.exp(1j * eta)
        A5_res = max(A5_res, abs(z.imag[1] / z.real[1] - (t0 + np.tan(eta)) / (1 - t0 * np.tan(eta))))
print(f"  Schub (E senkrecht B): t -> (t + tanh)/(1 + t tanh); Dualitaetsdrehung (E parallel B): t -> (t + tan)/(1 - t tan); Rest {A5_res:.1e}")
a, bb, ts = sp.symbols("a b t", real=True)
# Schub-Erzeuger auf w = (E, B) in der Richtung, die t erhoeht: sK = -k bei k = j i (Vorzeichen = Schubrichtung, wie H285 A1).
# Lauf 1 (k513_out_lauf1_fehlerhaft.txt) benutzte +k und meldete deshalb in A5 einen Rest; nur diese Zeile und die b_3-Pruefung sind berichtigt.
sK = -sk
gen = a * si + bb * sK
w = sp.Matrix([1, ts])  # (E, B) mit t = B/E
dw = gen * w
tprime = sp.simplify((dw[1] * w[0] - dw[0] * w[1]) / w[0] ** 2)
print("  w' = (a i + b K) w, w = (E, B): t' =", sp.expand(tprime), "; Soll (a + b) + (a - b) t^2: Rest", sp.simplify(tprime - ((a + bb) + (a - bb) * ts**2)))
print("  (a i + b K)^2 =", sp.simplify(gen * gen).tolist(), "= (b^2 - a^2) 1; als Feld gelesen (A1): B = a, E = b, eigene Hoehe tau = a/b")
print("  Schub: tau = 0 (Zustand von R); Dualitaetsdrehung: tau = unendlich (Gegenpol); Null-Fluss a = b: tau = 1 (Zustand von P)")
A5_OK = A5_res < TOL and sp.simplify(tprime - ((a + bb) + (a - bb) * ts**2)) == 0

K1 = A1_OK and A2_OK and A3_OK and A4_OK and A5_OK
print(f"\nK1 (Woerterbuch exakt): A1 {A1_OK}, A2 {A2_OK}, A3 {A3_OK}, A4 {A4_OK}, A5 {bool(A5_OK)} -> {'erfuellt' if K1 else 'NICHT erfuellt'}")

# ---------------------------------------------------------------- Teil B
print("\n=== B Kandidaten: Erzeuger = Feldzustand eines Frames ===")


def fluss(A, B, s):
    """t(s) = A tan(sqrt(AB) s)/sqrt(AB), von R (t = 0) aus; None, wenn vorher ein Pol liegt."""
    AB = A * B
    if AB == 0:
        return A * s
    if AB > 0:
        q = mp.sqrt(AB)
        if q * s >= mp.pi / 2:
            return None
        return A * mp.tan(q * s) / q
    q = mp.sqrt(-AB)
    return A * mp.tanh(q * s) / q


def gewichte(tau, norm):
    if tau is None:  # Gegenpol
        return mp.mpf(1), mp.mpf(0)
    if norm == "NA":
        return tau / (1 + tau), 1 / (1 + tau)
    if norm == "NE":
        return tau / mp.sqrt(1 + tau**2), 1 / mp.sqrt(1 + tau**2)
    return tau, mp.mpf(1)  # NI


def lesart(tau, norm, s):
    a_, b_ = gewichte(tau, norm)
    return fluss(a_ + b_, a_ - b_, s)


def fixpunkte(frame, norm, s):
    tau_of = (lambda bta: bta) if frame == "M" else (lambda bta: 1 / bta)

    def g(bta):
        v = lesart(tau_of(bta), norm, s)
        return None if v is None else v - bta

    out = []
    N = 4000
    prev_b, prev_v = None, None
    for n in range(1, N):
        bta = mp.mpf(n) / N
        v = g(bta)
        if v is not None and prev_v is not None and v * prev_v < 0:
            try:
                r = mp.findroot(lambda z: g(z), (prev_b, bta), solver="anderson")
                if 0 < r < 1 and abs(g(r)) < mp.mpf(10) ** (-20):
                    out.append(r)
            except Exception as exc:  # noqa: BLE001
                print("    findroot-Fehler", frame, norm, exc)
        prev_b, prev_v = bta, v
    return out


BLIND = {("M", "NE", "p0"), ("M", "NI", "p0"), ("T", "NE", "p0"), ("T", "NI", "p0"),
         ("M", "NA", "1"), ("M", "NE", "1"), ("M", "NI", "1"), ("T", "NA", "1"), ("T", "NE", "1"), ("T", "NI", "1")}
print("  Frame g | Norm | Tiefe | beta | z (m_W) | im 2-sigma-Fenster | blind")
kand = []
for frame, tau in [("R", mp.mpf(0)), ("M", "fix"), ("P", mp.mpf(1)), ("T", "fix"), ("Gegenpol", None)]:
    for norm in ("NA", "NE", "NI"):
        for sname, s in (("p0", P0), ("1", mp.mpf(1))):
            if tau == "fix":
                werte = fixpunkte(frame, norm, s)
            else:
                v = lesart(tau, norm, s)
                werte = [] if v is None else [v]
            bl = "blind" if (frame, norm, sname) in BLIND else "nicht blind"
            if not werte:
                print(f"  {frame:8s} | {norm} | {sname:2s} | keine Loesung in (0, 1) bzw. Pol vor der Tiefe | - | - | {bl}")
            for v in werte:
                zz = zwert(v) if 0 < v < 1 else None
                kand.append((frame, norm, sname, v))
                print(f"  {frame:8s} | {norm} | {sname:2s} | {mp.nstr(v, 9)} | {mp.nstr(zz, 4) if zz is not None else '-'} | {'JA' if im_fenster(v) else 'nein'} | {bl}")

treffer = [k for k in kand if im_fenster(k[3])]
treffer_ohne_P = [k for k in treffer if k[0] != "P"]
n_mt = len([k for k in kand if k[0] in ("M", "T") and mp.mpf("0.5") <= k[3] <= mp.mpf("0.6")])
lam = n_mt * (FENSTER[1] - FENSTER[0]) / mp.mpf("0.1")
print(f"  Treffer im Fenster: {[(k[0], k[1], k[2], mp.nstr(k[3], 9)) for k in treffer]}")
print(f"  Treffer mit g != P: {len(treffer_ohne_P)}; Kandidaten mit g in (M, T) in [0,5; 0,6]: {n_mt}; lambda = {mp.nstr(lam, 4)}, p = {mp.nstr(1 - mp.e ** (-lam), 4)}")
K2 = len(treffer_ohne_P) > 0 and (1 - mp.e ** (-lam)) < 0.05
print(f"K2 (Kandidat mit g != P im Fenster, p < 0,05): {'erfuellt' if K2 else 'NICHT erfuellt'}")

# ---------------------------------------------------------------- Teil C
print("\n=== C1 Ladung im Nullfeld: Lesarten der Tiefe p0 ===")
for pname, par in (("Vektorparameter tau = p0", P0), ("Spinorparameter p0 (tau = 2 p0)", 2 * P0)):
    g_ = 1 + par**2 / 2
    vq, vl = par / g_, (par**2 / 2) / g_
    vt = mp.sqrt(1 - 1 / g_**2)
    half = mp.sqrt((g_ - 1) / (g_ + 1))
    print(f"  {pname}: gamma = {mp.nstr(g_, 8)}; |v| = {mp.nstr(vt, 8)} ({'JA' if im_fenster(vt) else 'nein'}); v_quer = {mp.nstr(vq, 8)} ({'JA' if im_fenster(vq) else 'nein'}); "
          f"v_laengs = {mp.nstr(vl, 8)}; gamma v_quer = {mp.nstr(par, 8)}; tanh(zeta/2) = {mp.nstr(half, 8)} ({'JA' if im_fenster(half) else 'nein'}); "
          f"Spinorverhaeltnis tau/2 = {mp.nstr(par / 2, 8)} ({'JA' if im_fenster(par / 2) else 'nein'})")
print("  Nur das Spinorverhaeltnis (gleich sinh(zeta/2)) ist gleich der Tiefe; keine Geschwindigkeit der Ladung liegt im Fenster.")

print("\n=== C2 Gleiche Tiefenschritte R, M, P, T ===")
bq = sp.symbols("beta", positive=True)
poly = sp.factor(bq**3 + bq**2 - 3 * bq + 1)
print("  t(s) = beta, t(2s) = 1, t(3s) = 1/beta mit t' = 1 + B t^2  =>  ", poly, "= 0, B = (1 - beta - beta^2)/beta")
for r in sp.solve(poly, bq):
    Bv = sp.simplify((1 - r - r**2) / r)
    print(f"    beta = {r} = {float(r):.6f}, B = {Bv}; im Fenster: {'JA' if im_fenster(mp.mpf(float(r))) else 'nein'}")
# numerische Kontrolle
bt = mp.sqrt(2) - 1
print("    Kontrolle (reine Drehung, t = tan s): tan(pi/8), tan(pi/4), tan(3pi/8) =", mp.nstr(mp.tan(mp.pi / 8), 8), mp.nstr(mp.tan(mp.pi / 4), 8), mp.nstr(mp.tan(3 * mp.pi / 8), 8), "; 1/beta =", mp.nstr(1 / bt, 8))

print("\n=== C3 Zaehlpostulat in dieser Sprache ===")
Bz_ = mp.findroot(lambda B_: fluss(mp.mpf(1), B_, P0) - BETA, mp.mpf("0.002"))
tau_z = (1 + Bz_) / (1 - Bz_)
print(f"  NA, Tiefe p0: t = beta_sym verlangt B/A = {mp.nstr(Bz_, 8)}, also eigene Hoehe des Erzeugers tau = {mp.nstr(tau_z, 9)} (u^2 = {mp.nstr(-Bz_, 6)}; Fenster B/A in "
      f"[{mp.nstr(mp.findroot(lambda B_: fluss(mp.mpf(1), B_, P0) - FENSTER[0], mp.mpf('-0.004')), 4)}; {mp.nstr(mp.findroot(lambda B_: fluss(mp.mpf(1), B_, P0) - FENSTER[1], mp.mpf('0.008')), 4)}])")
print(f"  Lorentz-Lesart: tau = 1 exakt (Feld von P), beta = p0 = {mp.nstr(P0, 9)}, z = {mp.nstr(zwert(P0), 4)}; Zaehlpostulat z = {mp.nstr(zwert(BETA), 4)}")

print("\n=== Urteil nach Vorab-Notiz ===")
print("K1", "erfuellt" if K1 else "nicht erfuellt", "| K2", "erfuellt" if K2 else "nicht erfuellt", "=>",
      "traegt" if (K1 and K2) else ("traegt teilweise" if K1 else "widerlegt"))
