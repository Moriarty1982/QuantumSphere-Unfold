# k828 — Test H559: Die Stelle am H74-Deckel als Wand u^2 = 0
# Vorab-Notiz: Vorab_H559_Stelle_am_Deckel_als_Wand.md (vor der Rechnung committet).
# Aufruf: python3 k828_test_h559.py > k828_out.txt
import numpy as np
import sympy as sp
import mpmath as mp

mp.mp.dps = 40
PASS = 0
FAIL = 0


def check(name, ok, info=""):
    global PASS, FAIL
    if ok:
        PASS += 1
    else:
        FAIL += 1
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {info}")


# ---------------------------------------------------------------- Konstanten
tau0 = -2 * mp.atan(3 / mp.sqrt(2))
c = tau0 / (2 * mp.pi)
W1, W2 = mp.mpf("0.54907"), mp.mpf("0.54978")          # m_W-Fenster (k793)
EPS_LIST = [("1/2", 0.5), ("2/3", 2 / 3), ("3/4", 0.75), ("1", 1.0), ("5/4", 1.25), ("3/2", 1.5), ("2", 2.0),
            ("ln2", float(mp.log(2))), ("2ln2", float(2 * mp.log(2))), ("ln3", float(mp.log(3))),
            ("ln4", float(mp.log(4))), ("sqrt2", float(mp.sqrt(2))), ("sqrt3", float(mp.sqrt(3))),
            ("pi/2", float(mp.pi / 2)), ("5/3", 5 / 3)]   # k771-Liste, unveraendert
print("tau0 =", mp.nstr(tau0, 15), " c =", mp.nstr(c, 15))
beta4 = 2 / (4 + c)
print("beta_4^+ =", mp.nstr(beta4, 15), " eta_4^+ =", mp.nstr(mp.atanh(beta4), 12))

# ---------------------------------------------------------------- Teil a
print("\n=== Teil a: Deckel der Zwei-Moden-Stelle = u^2 = 0 (exakt) ===")
eta, eps, t = sp.symbols("eta epsilon t", positive=True)
ch = sp.cosh(2 * eta)
D = sp.Matrix([[ch**2, eps], [-eps, 1]])
S = ch**2 + 1
Dl = ch**2 - 1
jj = sp.Matrix([[1, 0], [0, -1]])
ii = sp.Matrix([[0, 1], [-1, 0]])
kk = jj * ii
check("a1 Wandalgebra: i^2=-1, j^2=k^2=+1, antikommutierend",
      ii**2 == -sp.eye(2) and jj**2 == sp.eye(2) and kk**2 == sp.eye(2) and ii * jj + jj * ii == sp.zeros(2))
u = D - S / 2 * sp.eye(2)
check("a2 D = (S/2) 1 + (Delta/2) j + eps i", sp.simplify(u - (Dl / 2 * jj + eps * ii)) == sp.zeros(2))
u2 = sp.simplify(u * u)
check("a3 u^2 = (Delta^2/4 - eps^2) 1", sp.simplify(u2 - (Dl**2 / 4 - eps**2) * sp.eye(2)) == sp.zeros(2))
ul = u.subs(eps, Dl / 2)
check("a4 am Deckel eps = Delta/2: u != 0, u^2 = 0 (Rang 1)",
      sp.simplify(ul * ul) == sp.zeros(2) and ul.subs(eta, sp.Rational(3, 5)).rank() == 1)
Kst = 4 * eps / Dl
check("a5 u = (Delta/2)(j + (K_St/2) i), K_St = 4 eps/Delta; Deckel <=> K_St = 2",
      sp.simplify(u - Dl / 2 * (jj + Kst / 2 * ii)) == sp.zeros(2) and sp.simplify(Kst.subs(eps, Dl / 2)) == 2)
check("a6 Delta = sinh^2(2 eta): Deckel = H74-Grenze eps = sinh^2(2eta)/2",
      sp.simplify((Dl - sp.sinh(2 * eta)**2).rewrite(sp.exp)) == 0)
# Jordan-Struktur des Systems erster Ordnung am Deckel (Zahlenbeispiel eta = 3/5, exakt)
e0 = sp.Rational(3, 5)
Dn = D.subs(eps, Dl / 2).subs(eta, e0)
A = sp.Matrix(sp.BlockMatrix([[sp.zeros(2), sp.eye(2)], [-Dn, sp.zeros(2)]]))
ww = sp.sqrt((S / 2).subs(eta, e0))
B = A - sp.I * ww * sp.eye(4)
r1 = B.applyfunc(lambda x: sp.nsimplify(sp.N(x, 60), rational=False)).evalf(50).rank(iszerofunc=lambda x: abs(x) < 1e-30)
B2 = (B * B).evalf(50)
r2 = B2.rank(iszerofunc=lambda x: abs(x) < 1e-30)
check("a7 erste Ordnung am Deckel: Eigenwert i w_w mit Jordan-Block der Groesse 2", r1 == 3 and r2 == 2, f"(Rang {r1}, {r2})")
# lineares Wachstum: Norm von exp(A t) waechst ~ t am Deckel, beschraenkt darunter, exponentiell darueber
def growth(e_val, eps_val, T):
    Dm = np.array([[np.cosh(2 * e_val)**2, eps_val], [-eps_val, 1.0]])
    Am = np.block([[np.zeros((2, 2)), np.eye(2)], [-Dm, np.zeros((2, 2))]])
    lam = np.linalg.eigvals(Am)
    return max(lam.real), Am
e_val = 0.6
lid = 0.5 * np.sinh(2 * e_val)**2
import scipy.linalg as sla
n1 = [np.linalg.norm(sla.expm(growth(e_val, lid, 0)[1] * T)) for T in (50, 100, 200, 400)]
ratios = [n1[i + 1] / n1[i] for i in range(3)]
check("a8 am Deckel waechst |exp(At)| linear (Verdopplung je Zeitverdopplung)", all(1.7 < r < 2.3 for r in ratios),
      str([round(r, 3) for r in ratios]))
nb = [np.linalg.norm(sla.expm(growth(e_val, 0.9 * lid, 0)[1] * T)) for T in (50, 100, 200, 400)]
check("a9 unter dem Deckel beschraenkt, darueber exponentiell",
      max(nb) < 50 and growth(e_val, 1.1 * lid, 0)[0] > 1e-3, f"(max {max(nb):.2f}, Rate {growth(e_val, 1.1 * lid, 0)[0]:.4f})")

# ---------------------------------------------------------------- Teil b
print("\n=== Teil b: Druck zum Deckel ===")
# exakt: (w+ + w-)^2 = S + 2 sqrt(cosh^2 + eps^2), (w+ - w-)^2 = S - 2 sqrt(cosh^2 + eps^2)
disc = sp.sqrt(Dl**2 / 4 - eps**2)
wp2, wm2 = S / 2 + disc, S / 2 - disc
check("b1 w+^2 w-^2 = cosh^2 + eps^2", sp.simplify(sp.expand(wp2 * wm2) - (ch**2 + eps**2)) == 0)
Fp = S + 2 * sp.sqrt(ch**2 + eps**2)
Fm = S - 2 * sp.sqrt(ch**2 + eps**2)
dFp = sp.simplify(sp.diff(Fp, eta))
dFm = sp.simplify(sp.diff(Fm, eta))
# dFm = 2 ch ch' (1 - 1/sqrt(ch^2+eps^2)) > 0, weil ch^2 + eps^2 > 1
check("b2 d/deta (w+ - w-)^2 = 4 sinh(4eta)/2 * (1 - 1/sqrt(cosh^2+eps^2)) (Form)",
      sp.simplify(dFm - sp.diff(ch**2, eta) * (1 - 1 / sp.sqrt(ch**2 + eps**2))) == 0)
# am Deckel: cosh^2 + eps^2 = (S/2)^2, also (w+ - w-)^2 = S - 2 (S/2) = 0
check("b3 (w+ - w-)^2 = 0 genau am Deckel: cosh^2 + (Delta/2)^2 = (S/2)^2",
      sp.expand((ch**2 + (Dl / 2)**2) - (S / 2)**2) == 0)
ok_all = True
for name, ev in EPS_LIST:
    emin = 0.5 * np.arcsinh(np.sqrt(2 * ev))
    grid = np.linspace(emin + 1e-9, 3.0, 4001)
    chv = np.cosh(2 * grid)
    Sv = chv**2 + 1
    q = np.sqrt(chv**2 + ev**2)
    Ep = 0.5 * np.sqrt(Sv + 2 * q)
    Em = 0.5 * np.sqrt(np.clip(Sv - 2 * q, 0, None))
    ok = np.all(np.diff(Ep) > 0) and np.all(np.diff(Em) > 0)
    ok_all &= bool(ok)
check("b4 E+ und E- steigen auf dem stabilen Bereich streng mit eta, alle 15 eps", ok_all)

# Stelle mit Vermittler: M (+), T (-), V (sigma_V), Kopplung eps an M-T und M-V (k771 Variante b)
def modes(e_val, ev, sV):
    wM2, wT2, wV2 = np.cosh(2 * e_val)**2, 1.0, 2 * np.sinh(2 * e_val)
    Sig = np.diag([1.0, -1.0, sV])
    C = np.array([[0, ev, ev], [ev, 0, 0], [ev, 0, 0]], float)
    Dm = np.diag([wM2, wT2, wV2]) + Sig @ C          # q'' = -Dm q  (Sigma^-1 = Sigma)
    lam, V = np.linalg.eig(Dm)
    return lam, V, Sig


def stable(lam):
    return np.all(np.abs(lam.imag) < 1e-10) and np.all(lam.real > 0)


def energies(e_val, ev, sV):
    lam, V, Sig = modes(e_val, ev, sV)
    if not stable(lam):
        return None
    w = np.sqrt(lam.real)
    kre = np.array([np.sign((V[:, n].real @ Sig @ V[:, n].real)) for n in range(3)])
    return 0.5 * w.sum(), 0.5 * (kre * w).sum(), kre


for sV, lab in ((+1.0, "V positiv"), (-1.0, "V negativ")):
    print(f"-- Vermittler {lab}")
    jordan_all, push_plain, push_signed, rows = True, True, True, []
    for name, ev in EPS_LIST:
        grid = np.linspace(1e-4, 3.0, 30001)
        st = np.array([stable(modes(g, ev, sV)[0]) for g in grid])
        if not st.any():
            rows.append((name, None))
            continue
        # oberer stabiler Bereich: groesstes zusammenhaengendes Stueck bis zum Gitterende
        idx = len(grid) - 1
        while idx > 0 and st[idx - 1]:
            idx -= 1
        e_edge = grid[idx]
        n_islands = int(np.sum(np.diff(st.astype(int)) == 1) + (1 if st[0] else 0))
        # Art des Randes: knapp darunter komplexes Paar (Jordan-Punkt) oder negativer Eigenwert (Nullmode)?
        if idx == 0:
            kind = "kein Rand (stabil ab 0)"
        else:
            lam_b = modes(grid[idx - 1], ev, sV)[0]
            kind = "Jordan (komplexes Paar)" if np.max(np.abs(lam_b.imag)) > 1e-10 else "Nullmode (Eigenwert < 0)"
        if idx > 0 and not kind.startswith("Jordan"):
            jordan_all = False
        sub = grid[idx:][::10]
        En = [energies(g, ev, sV) for g in sub]
        Ep = np.array([x[0] for x in En])
        Es = np.array([x[1] for x in En])
        up_p = bool(np.all(np.diff(Ep) > 0))
        up_s = bool(np.all(np.diff(Es) > 0))
        push_plain &= up_p
        push_signed &= up_s
        rows.append((name, e_edge, kind, n_islands, up_p, up_s, tuple(int(x) for x in En[-1][2])))
    for r in rows:
        if r[1] is None:
            print(f"   eps={r[0]:6s} nirgends stabil")
        else:
            print(f"   eps={r[0]:6s} Rand eta={r[1]:.5f} beta={np.tanh(r[1]):.5f} {r[2]:26s} stabile Stuecke={r[3]} "
                  f"E_plain steigt={r[4]} E_signiert steigt={r[5]} Krein={r[6]}")
    print(f"   Zusammenfassung {lab}: Rand ueberall Jordan={jordan_all}, E_plain steigt ueberall={push_plain}, "
          f"E_signiert steigt ueberall={push_signed}")
    if sV > 0:
        res_pos = (jordan_all, push_plain, push_signed)
    else:
        res_neg = (jordan_all, push_plain, push_signed)
b5 = (res_pos[0] and (res_pos[1] or res_pos[2])) or (res_neg[0] and (res_neg[1] or res_neg[2]))
check("b5 mit Vermittler: in mindestens einer Vorzeichen-Lesart Rand = Jordan-Punkt und Druck dorthin (Kriterium H559b)", b5,
      f"(V+: {res_pos}, V-: {res_neg})")

# ---------------------------------------------------------------- Teil c
print("\n=== Teil c: zweite Beziehung ===")
# c1: Delta/2 = 1
g1 = mp.sqrt(3)
b1 = mp.sqrt((g1 - 1) / (g1 + 1))
print(f"c1: sinh^2(2eta) = 2 -> cosh 2eta = sqrt3, beta = {mp.nstr(b1, 12)}, eps = 1; im Fenster: {W1 < b1 < W2}")
# c2: Delta = 4 w_w, w_w^2 = S/2 -> (x-1)^2 = 8 (x+1), x = cosh^2
x = sp.symbols("x", positive=True)
sol = sp.solve(sp.Eq((x - 1)**2, 8 * (x + 1)), x)
g2 = mp.sqrt(mp.mpf(sp.N(sol[0], 30)))
b2 = mp.sqrt((g2 - 1) / (g2 + 1))
print(f"c2: cosh^2 = {sol[0]} -> cosh 2eta = {mp.nstr(g2, 10)}, beta = {mp.nstr(b2, 12)}; im Fenster: {W1 < b2 < W2}")
c12 = (W1 < b1 < W2) or (W1 < b2 < W2)
# c3: Raste
lat = []
for s in (+1, -1):
    for k in range(1, 61):
        b = 2 / (k + s * c)
        if 0 < b < 1:
            lat.append((float(mp.atanh(b)), float(b), k, s))
lat.sort()
def raste(emin, both):
    for e, b, k, s in lat:
        if (both or s == +1) and e >= emin:
            return e, b, k, s
print("c3: Raste je eps (kleinster Gitterpunkt eta_k^s >= eta_min(eps))")
hits, comps, n4p, n4b = 0, 0, 0, 0
for name, ev in EPS_LIST:
    emin = 0.5 * np.arcsinh(np.sqrt(2 * ev))
    bmin = np.tanh(emin)
    rp = raste(emin, False)
    rb = raste(emin, True)
    near = min(lat, key=lambda L: abs(L[1] - bmin))
    comps += len(lat)
    hit = (float(W1) < bmin < float(W2)) or abs(near[1] - bmin) <= 3.6e-4
    hits += hit
    n4p += (rp[2] == 4)
    n4b += (rb[2] == 4 and rb[3] == 1)
    print(f"   eps={name:6s} eta_min={emin:.5f} beta_min={bmin:.5f} | s=+1: k={rp[2]} beta={rp[1]:.5f} | beide: k={rb[2]} s={rb[3]:+d} "
          f"beta={rb[1]:.5f} | naechster Gitterpunkt k={near[2]} s={near[3]:+d} Abstand {abs(near[1]-bmin):.5f} {'TREFFER' if hit else ''}")
print(f"   k=4,s=+1 gewaehlt: nur s=+1: {n4p}/15, beide Familien: {n4b}/15; Treffer eta_min auf Gitter/Fenster: {hits} bei {comps} Vergleichen")
def lidval(b):
    b = mp.mpf(b)
    return (2 * b / (1 - b * b))**2 / 2
b5p = 2 / (5 + c); b4m = 2 / (4 - c); b3p = 2 / (3 + c)
print(f"   eps-Intervall fuer k=4 (nur s=+1): ({mp.nstr(lidval(b5p), 8)}; {mp.nstr(lidval(beta4), 10)}]")
print(f"   eps-Intervall fuer k=4,s=+1 (beide Familien): ({mp.nstr(lidval(b4m), 8)}; {mp.nstr(lidval(beta4), 10)}]   (beta_4^- = {mp.nstr(b4m, 10)})")
print(f"   Fenster als eps-Intervall am Deckel: ({mp.nstr(lidval(W1), 8)}; {mp.nstr(lidval(W2), 8)})")
check("c  Kriterium H559c: eine der Beziehungen c1-c3 legt beta im Fenster fest", bool(c12 or hits > 0), "(erwartet: nicht erfuellt)")

# ---------------------------------------------------------------- Teil d
print("\n=== Teil d: schwache Kopplung (H74-Lesart) ===")
for ev in (1e-1, 1e-2, 1e-3):
    emin = 0.5 * np.arcsinh(np.sqrt(2 * ev))
    rp = raste(emin, False)
    print(f"   eps={ev:g}: eta_min={emin:.5f}, Raste s=+1: k={rp[2]}, beta={rp[1]:.5f}")
print("   fuer eps -> 0: eta_min -> 0, die Raste laeuft zu grossen k (beta -> 0)")

print(f"\nSUMME: {PASS} PASS, {FAIL} FAIL (der Check 'c' ist das Kriterium H559c, FAIL dort = nicht erfuellt)")
