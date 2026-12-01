"""k475 (Test H258): Kopien-Amplituden als eigener Freiheitsgrad, S3-aequivariante Kopplung P = lambda L(o - o_Baum) an die Kantenstroeme.
Vorab: Vorab_H258_Kopien_Freiheitsgrad.md (Commit c5742dc). Maschinerie k471 (ganzes Skript, Ausgabe unterdrueckt) eingebunden.
Aufruf aus diesem Ordner: python3 k475_test_h258.py > k475_out.txt
"""
import os, io, contextlib, itertools
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
K471 = os.path.join(HERE, "..", "k2_spinorfeld_h254", "k471_test_h254.py")
ns = {"__name__": "k471_import", "__file__": K471}
cwd = os.getcwd(); os.chdir(os.path.dirname(K471))
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(K471).read(), ns)
os.chdir(cwd)
g = ns
m, X, e1, e2, ip, ganti, kstar, run, angles, z, rv, DM31 = (g[k] for k in ("m", "X", "e1", "e2", "ip", "ganti", "kstar", "run", "angles", "z", "rv", "DM31"))
j01, j12, j02, UML = g["j01"], g["j12"], g["j02"], g["UML"]
C = m.k370["C"]; T = m.T
r2 = np.sqrt(2)
JB = [j01, j12, j02]

def act(gm, K, M): return gm @ (np.conj(M) if K else M) @ gm.T
def ocopies(d): return np.array([np.cos(d + 2 * np.pi * k / 3) for k in range(3)])

def model(lab, P):
    rr = run(P)
    if rr is None: print(f"    {lab}: kein Massenfit"); return None
    V = rr[1]; S12, S23, S13, J, dl, a21, a31 = angles(V); zz = z(S12, S23, S13)
    print(f"    {lab}: th13 {S13:.5f} ({zz[0]:+.2f}s), th12 {S12:.5f} ({zz[1]:+.2f}s), th23 {S23:.5f} ({zz[2]:+.2f}s), dCP {np.degrees(dl):+.2f}")
    return zz

print("=" * 110)
print("H258 (k475)  Kopien-Amplituden als eigener Freiheitsgrad: S3-aequivariante Kopplung an die Kantenstroeme")
print("=" * 110)

# ------------------------------------------------------------------ Ortsgruppe: Normalisator der Familie C(rho, delta)
fam = [T, T @ T, -T, -T @ T]
G_s = []
for perm in itertools.permutations(range(3)):
    for sg in itertools.product((1, -1), repeat=3):
        if sg[0] == -1: continue                      # globales Vorzeichen wirkt trivial
        gm = np.zeros((3, 3))
        for i, pi in enumerate(perm): gm[pi, i] = sg[i]
        for K in (False, True):
            if any(np.allclose(act(gm, K, T), F) for F in fam):
                G_s.append((gm, K))
print(f"Ortsgruppe (vorzeichenbeh. Permutationen x {{1,K}}, bis auf globales Vorzeichen), die C(rho, .) auf die Familie abbildet: {len(G_s)} Elemente")
def rep_e(gm, K):                                   # Wirkung auf span(j01, j12, j02), 3x3 reell
    Mx = np.zeros((3, 3))
    for j, Jb in enumerate(JB):
        Y = act(gm, K, Jb)
        sol = np.linalg.lstsq(np.array([Jx.imag.ravel() for Jx in JB]).T, Y.imag.ravel(), rcond=None)[0]
        assert np.abs(sum(c * Jx for c, Jx in zip(sol, JB)) - Y).max() < 1e-12
        Mx[:, j] = sol
    return Mx
REPS = [(gm, K, rep_e(gm, K)) for gm, K in G_s]
def same(A, B): return np.allclose(A, B, atol=1e-12)
def order(Mx):
    P_ = np.eye(3)
    for n in range(1, 7):
        P_ = P_ @ Mx
        if same(P_, np.eye(3)): return n
    return None
# Kopiengruppe auf R^3: Verschiebung c (o_k -> Platz k+1), Spiegelung r: k -> -k
Sc = np.zeros((3, 3)); Rr = np.zeros((3, 3))
for k in range(3): Sc[(k + 1) % 3, k] = 1; Rr[(-k) % 3, k] = 1
D = np.array([[1, -1, 0], [1, 1, -2]], float).T; D[:, 0] /= np.linalg.norm(D[:, 0]); D[:, 1] /= np.linalg.norm(D[:, 1])   # Dublett-Basis (sum 0)

# ------------------------------------------------------------------ Zuordnungen: (t, s) mit t^3 = 1, s^2 = 1, s t s = t^-1, t nichttrivial
pairs = []
for (gt, Kt, Mt) in REPS:
    if order(Mt) != 3: continue
    for (gs, Ks, Ms) in REPS:
        if order(Ms) != 2: continue
        if same(Ms @ Mt @ Ms, Mt @ Mt): pairs.append(((gt, Kt, Mt), (gs, Ks, Ms)))
print(f"Zulaessige Zuordnungen (Bilder von Verschiebung und Spiegelung): {len(pairs)}")

x = X
do_exact = ocopies(np.pi / 6 - x) - ocopies(np.pi / 6)
do_lin = np.array([0.5, 0.5, -1.0]) * x
o_vac = ocopies(np.pi / 6 - x); o_tree = ocopies(np.pi / 6)
print(f"Delta o exakt = {np.round(do_exact, 6).tolist()}, erste Ordnung (x/2, x/2, -x) = {np.round(do_lin, 6).tolist()}")

rows = []
print("\nC1/C2 (blind): aequivariante L: Dublett -> Kantenstroeme je Zuordnung")
for n, ((gt, Kt, Mt), (gs, Ks, Ms)) in enumerate(pairs):
    # Unbekannte L (3x2) in Basis (j01, j12, j02) x Dublett D: L D^T Sc D = Mt L, L D^T Rr D = Ms L
    Sd, Rd = D.T @ Sc @ D, D.T @ Rr @ D
    eqs = []
    for Mc, Mo in ((Sd, Mt), (Rd, Ms)):
        # vec(L Mc - Mo L) = (Mc^T kron I - I kron Mo) vec(L)
        eqs.append(np.kron(Mc.T, np.eye(3)) - np.kron(np.eye(2), Mo))
    A = np.vstack(eqs); s, Vt = np.linalg.svd(A)[1:]
    s = np.r_[s, np.zeros(6 - len(s))]; null = Vt[s < 1e-10]
    if len(null) == 0:
        rows.append(None); print(f"  Z{n:02d}: t: K={Kt} g={gt.astype(int).tolist()}, s: K={Ks} g={gs.astype(int).tolist()}: dim 0"); continue
    L = null[0].reshape(2, 3).T                      # vec spaltenweise -> 3x2
    def toP(o, L=L): c = L @ (D.T @ o); return sum(ci * Jb for ci, Jb in zip(c, JB))
    U_part = max(abs(ip(UML, toP(D[:, i]))) for i in range(2))
    # Normierung: ||L u||_F = 2 fuer Einheitsvektor u im Dublett (wie Knotenkopie: Amplitude d -> sqrt2 d auf einer Kante)
    nrm = np.linalg.norm(toP(D[:, 0])); L = L * 2 / nrm
    iso = abs(np.linalg.norm(toP(D[:, 1], L)) - 2)
    def toP(o, L=L): c = L @ (D.T @ o); return sum(ci * Jb for ci, Jb in zip(c, JB))
    a_lin = np.degrees(ganti(toP(do_lin))[0]); a_ex, k_ex = ganti(toP(do_exact))[:2]; a_ex = np.degrees(a_ex)
    def wrapw(a): return -40 <= a <= -18
    inwin = wrapw(a_ex) or wrapw(((a_ex + 360) % 360) - 180)
    rows.append(dict(n=n, L=L, toP=toP, a_lin=a_lin, a_ex=a_ex, k=k_ex, inwin=inwin, dim=len(null), Kt=Kt, gt=gt, Ks=Ks, gs=gs, Mt=Mt))
    print(f"  Z{n:02d}: t: K={Kt!s:5} g={gt.astype(int).tolist()}, s: K={Ks!s:5} g={gs.astype(int).tolist()}: dim {len(null)}, "
          f"Umlauf-Anteil {U_part:.1e}, Isometrie-Rest {iso:.1e}; Lage 1. Ordnung {a_lin:+8.3f}, bei x {a_ex:+8.3f} Grad, kappa {k_ex:.5f}, "
          f"Fenster (bis aufs Vorzeichen): {inwin}")
ok_rows = [r for r in rows if r]
C1_ok = len(ok_rows) > 0 and all(r["dim"] == 1 for r in ok_rows)
lines = sorted(set(round(((r["a_lin"] + 90) % 180) - 90, 3) for r in ok_rows))
print(f"  C1: alle zulaessigen Zuordnungen dim 1: {C1_ok}.  Geraden (mod 180) in erster Ordnung: {lines}")
win_rows = [r for r in ok_rows if r["inwin"]]
print(f"  C2: Zuordnungen mit Lage im Fenster (bis aufs Vorzeichen von lambda): {len(win_rows)} von {len(ok_rows)}")

# ------------------------------------------------------------------ C3: Vertraeglichkeit mit der Restsymmetrie am Baum
print("\nC3 (blind): Baum-Stabilisator Kopien (o_k -> -o_{1-k}) <-> sigma = (0<->2) o K auf den Orten, -1 <-> P -> -P")
Sb = np.zeros((3, 3))
for k in range(3): Sb[(1 - k) % 3, k] = -1                      # (Sb o)_{1-k} = -o_k
print(f"  Kontrolle: Sb o_Baum = o_Baum: {np.allclose(Sb @ o_tree, o_tree)};  Sb o(pi/6 - x) = o(pi/6 + x): {np.allclose(Sb @ o_vac, ocopies(np.pi/6 + x))}")
gsig = np.array([[0, 0, 1], [0, 1, 0], [1, 0, 0]], float); Msig = rep_e(gsig, True)
C3_rows = []
for r in ok_rows:
    Lfull = lambda o, r=r: r["L"] @ (D.T @ o)
    res = {}
    for sgn in (+1, -1):
        res[sgn] = max(np.abs(Lfull(Sb @ D[:, i]) - sgn * Msig @ Lfull(D[:, i])).max() for i in range(2))
    ok = min(res.values()) < 1e-10
    if ok: C3_rows.append((r, min(res, key=res.get)))
    print(f"  Z{r['n']:02d}: L Sb = +sigma L: Rest {res[+1]:.1e};  L Sb = -sigma L: Rest {res[-1]:.1e}  -> vertraeglich: {ok}")
uniq_lines = sorted(set(round(((r["a_lin"] + 90) % 180) - 90, 3) for r, _ in C3_rows))
C3_ok = len(uniq_lines) == 1
print(f"  C3: vertraegliche Zuordnungen {len(C3_rows)}, ihre Geraden {uniq_lines} -> eindeutige Gerade: {C3_ok}")

# ------------------------------------------------------------------ C4 und volles Modell
print("\nC4 (blind): Staerke mit Normierung ||L u||_F = 2 und volles Modell")
C4_ok = False; chosen = None
cand_rows = [r for r, _ in C3_rows] if C3_ok else win_rows
for r in cand_rows:
    for lam in (+1, -1):
        P = lam * r["toP"](do_exact)
        a, kap = ganti(P)[:2]; a = np.degrees(a)
        if not -40 <= a <= -18: continue
        ks = kstar(np.radians(a))
        print(f"  Z{r['n']:02d}, lambda = {lam:+d}: Lage {a:+.4f} Grad, kappa {kap:.6f}, kappa*(a) {ks:.6f}, Verhaeltnis {kap/ks:.4f}")
        zz = model("eigene Staerke", P)
        model("Staerke nach Regel (iv)", P * ks / kap)
        if abs(kap / ks - 1) <= 0.10 and (C3_ok and r in [q for q, _ in C3_rows]): C4_ok = True
        chosen = chosen or (r, lam, P, kap, ks)

# ------------------------------------------------------------------ C5: ohne Bezug auf den Baum
print("\nC5 (blind): P = lambda L(o) ohne Abzug des Baums")
C5_ok = None
if chosen:
    r, lam, P, kap, ks = chosen
    Pt = lam * r["toP"](o_vac); at, kt = ganti(Pt)[:2]
    print(f"  Baum-Anteil: |L(o_vac)| = {kt:.4f} (gegen kappa {kap:.4f}), Lage {np.degrees(at):+.3f} Grad")
    zz = model("lambda wie oben, ganzes o", Pt)
    C5_ok = zz is None or abs(zz[0]) > 3 or abs(zz[1]) > 3
    print(f"  C5: Baum-Anteil zerstoert die Mischung: {C5_ok}")

verdict = ("trägt" if (C1_ok and C3_ok and C4_ok and any(r['inwin'] for r, _ in C3_rows)) else
           ("trägt teilweise" if (C1_ok and len(win_rows) > 0) else "widerlegt"))
print(f"\nUrteil nach Vorab: {verdict}  (C1 {C1_ok}, C2 {len(win_rows)} im Fenster, C3 {C3_ok}, C4 {C4_ok}, C5 {C5_ok})")
print("Ende k475.")
