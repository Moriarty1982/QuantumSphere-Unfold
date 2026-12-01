"""k541 (Test H317): t und it als Tausch X, erster Stoss, Kopplung Kern -> Wand.
Vorab: Vorab_H317_Zeit_Tausch_Stoss.md (Commit 6bc9c2d). Wandprodukt wie k452/k505:
(a,b)(c,d) = (ac + g*conj(d) b, d a + b conj(c)), Vorzeichenfolge innen zuerst.
Aufruf aus diesem Ordner: python3 k541_test_h317.py > k541_out.txt
"""
import itertools
import numpy as np
import sympy as sp
import mpmath as mp
from scipy.linalg import expm

rng = np.random.default_rng(541)
TOL = 1e-12
P0 = np.log(3) / 2
FENSTER = (0.549074, 0.549784)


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


def Lop(x, gs):
    dim = len(x); E = np.eye(dim)
    return np.array([mul(x, E[j], gs) for j in range(dim)]).T


def name(gs):
    return "(" + ",".join("+" if g > 0 else "-" for g in gs) + ")"


# ---------------------------------------------------------------- Teil A
print("=== Teil A (exakt, nicht blind) ===")
a, b, s, t, A, B, kap, x, y, be = sp.symbols("a b s t A B kappa x y beta", real=True)
# 2-Wand-Darstellung (-,+): i^2=-1, k^2=+1, j=ik
I2 = sp.Matrix([[0, -1], [1, 0]]); K2 = sp.Matrix([[0, 1], [1, 0]]); J2 = I2 * K2
u = a * I2 + b * K2
print("A1 u^2 =", sp.simplify((u * u)[0, 0]), "* 1 ; (-u)^2 - u^2 =", sp.simplify((u * u - (-u) * (-u))[0, 0]))
uX = b * I2 + a * K2
print("A2 Erzeuger: X(u)^2 =", sp.simplify((uX * uX)[0, 0]), " => X(u)^2 = u^2 genau fuer a^2 = b^2:", sp.solve(sp.Eq((uX * uX)[0, 0], (u * u)[0, 0]), a))
# Kreisebene: z = x + i y, X: (x,y)->(y,x); fest bis aufs Vorzeichen
print("A2 Kreisebene: X fest bis Vorzeichen: (y,x)=+(x,y) -> x=y ; (y,x)=-(x,y) -> x=-y ; kappa = +-45 Grad")
K_of = sp.Rational(1, 3) + 1 / (6 * sp.cos(kap) ** 2)
print("A2 K(45 Grad) =", sp.simplify(K_of.subs(kap, sp.pi / 4)))
# Hoehenlinie: t' = A + B t^2, t(0)=0
q = sp.sqrt(A * B)
tsol = A * sp.tan(q * s) / q
S = sp.symbols("S")
ser = sp.series(A * sp.tan(sp.sqrt(A * B) * S) / sp.sqrt(A * B), S, 0, 8).removeO()
serW = sp.expand(ser.subs(S, sp.I * S) - sp.I * ser)
print("A2 Hoehenlinie: t(i s) - i t(s) bis s^7 =", sp.factor(serW))
print("   Koeffizient s^3:", sp.factor(serW.coeff(S, 3)), " => null fuer alle s genau bei B = 0 (A != 0)")
# A3 J_B: t -> 1/t
tt = sp.Function("tt")
w = sp.symbols("w")
# w = 1/t, w' = -t'/t^2 = -(A + B/w^2) w^2 = -(A w^2 + B)
print("A3 J_B (t -> 1/t): w' = -(B + A w^2), also (A,B) -> (-B,-A); a=(A+B)/2 -> -a, b=(A-B)/2 -> b ; u^2 = -AB -> -AB (fest)")
# A4 global
gam = (1 + be ** 2) / (1 - be ** 2)
gamW = sp.simplify(gam.subs(be ** 2, -be ** 2))
print("A4 gamma_L(beta^2 -> -beta^2) * gamma_L =", sp.simplify(gamW * gam))
g = sp.symbols("g", positive=True)
r = g / sp.sqrt(1 + g ** 2)
rW = sp.simplify(r.subs(g, 1 / g))
print("A4 m_W/m_Z = g/sqrt(1+g^2) -> ", rW, " ; Summe der Quadrate:", sp.simplify(r ** 2 + rW ** 2), " (cos <-> sin des Weinberg-Winkels)")
bs = 0.5494056; gL = (1 + bs ** 2) / (1 - bs ** 2)
print(f"A4 Zahlen: gamma_L = {gL:.7f}, m_W/m_Z = {gL/np.sqrt(1+gL**2):.6f}, Bild = {1/np.sqrt(1+gL**2):.6f}; fest nur gamma_L = 1 (beta = 0), dort 0.707107")

# ---------------------------------------------------------------- Teil B und D
print("\n=== Teil B / D: Kopplung Kern -> Wand ===")
GRID = list(range(0, 181, 5))


_TAB = {}


def tafel(gs):
    """Strukturtafel T[i,j] = e_i e_j des Musters (einmal je Muster berechnet)."""
    key = tuple(gs)
    if key not in _TAB:
        dim = 2 ** len(gs); E = np.eye(dim)
        _TAB[key] = np.array([[mul(E[i], E[j], gs) for j in range(dim)] for i in range(dim)])
    return _TAB[key]


def gens(nvec, kap, gs):
    dim = len(nvec)
    T = tafel(gs)
    e = np.zeros(dim); e[dim // 2] = 1
    one = np.zeros(dim); one[0] = 1
    z = np.cos(kap) * one + np.sin(kap) * e
    zb = np.cos(kap) * one - np.sin(kap) * e
    m = lambda p, r_: np.einsum("i,j,ijk->k", p, r_, T)
    L = lambda p: np.einsum("i,ijk->kj", p, T)
    out = {}
    out["E1 L(n z)"] = L(m(nvec, z))
    out["E2 L(z n)"] = L(m(z, nvec))
    out["E3 L(n)L(z)"] = L(nvec) @ L(z)
    out["E4 L(z)L(n)"] = L(z) @ L(nvec)
    out["E5 L(Im z + n)"] = L(np.sin(kap) * e + nvec)
    out["E6 L(n zbar)"] = L(m(nvec, zb))
    out["E7 L(n z^2)"] = L(m(nvec, m(z, z)))
    out["E8 L([n,z]/2)"] = L((m(nvec, z) - m(z, nvec)) / 2)
    out["E9 L(z(nz))"] = L(m(z, m(nvec, z)))
    out["E10 sym"] = (L(nvec) @ L(z) + L(z) @ L(nvec)) / 2
    out["E11 L(Im z)"] = L(np.sin(kap) * e)
    return out


def pruefe(M):
    """gibt (null?, linear?, skalar q2 oder None)"""
    dim = M.shape[0]
    M2 = M @ M
    null = np.linalg.norm(M2) <= TOL
    one = np.zeros(dim); one[0] = 1
    # Fluss nur pruefen, wo M^2 = 0 ist (sonst ist er nicht linear); spart Rechenzeit
    lin = bool(null) and np.linalg.norm(expm(P0 * M) @ one - (one + P0 * M @ one)) <= TOL
    q2 = M2[0, 0]
    skal = np.linalg.norm(M2 - q2 * np.eye(dim)) <= 1e-10
    return null, lin, (q2 if skal else None)


gesamt = {}
for nw in (2, 3, 4):
    dim = 2 ** nw
    for inner in itertools.product((1, -1), repeat=nw - 1):
        for gout in (1, -1):
            gs = list(inner) + [gout]
            ns = []
            for idx in range(1, dim // 2):
                v = np.zeros(dim); v[idx] = 1; ns.append(("e%d" % idx, v))
            for r_ in range(20):
                v = np.zeros(dim); v[1:dim // 2] = rng.normal(size=dim // 2 - 1); v /= np.linalg.norm(v); ns.append(("zuf%d" % r_, v))
            res = {}
            for nm, nv in ns:
                n2 = mul(nv, nv, gs)[0]
                for kd in GRID:
                    G = gens(nv, np.radians(kd), gs)
                    for key, M in G.items():
                        null, lin, q2 = pruefe(M)
                        d = res.setdefault(key, {"null": {}, "lin": {}, "skal": True, "q2fit": 0.0, "n": 0})
                        d["null"].setdefault(kd, []).append(null)
                        d["lin"].setdefault(kd, []).append(lin)
                        if q2 is None:
                            d["skal"] = False
                        else:
                            # Vergleich mit n^2 * (cos^2 - e^2 sin^2)
                            d["q2fit"] = max(d["q2fit"], abs(q2 - n2 * (np.cos(np.radians(kd)) ** 2 - gout * np.sin(np.radians(kd)) ** 2)))
            gesamt[(nw, tuple(gs))] = res
            zeile = []
            for key, d in res.items():
                immer = [k for k in GRID if all(d["null"][k])]
                manchmal = [k for k in GRID if any(d["null"][k]) and not all(d["null"][k])]
                linok = all(all(d["lin"][k]) for k in immer)
                txt = f"{key}: null fuer alle n bei {immer if immer else '-'}"
                if manchmal:
                    txt += f", fuer manche n bei {manchmal}"
                if immer:
                    txt += f", Fluss linear: {linok}"
                txt += f"; M^2 skalar: {d['skal']}"
                if d["skal"]:
                    txt += f", |q2 - n^2(cos^2 k - e^2 sin^2 k)| <= {d['q2fit']:.1e}"
                zeile.append(txt)
            print(f"\nMuster {name(gs)} (aeussere Wand {'Spiegel' if gout > 0 else 'Verdrehung'}, dim {dim}, {len(ns)} Richtungen)")
            for z_ in zeile:
                print("  " + z_)

# Zusammenfassung K2
print("\n=== Zusammenfassung K2 (E1 bis E4) ===")
ok_sp = True; ok_vd = True; aus = []
for (nw, gs), res in gesamt.items():
    for key in ["E1 L(n z)", "E2 L(z n)", "E3 L(n)L(z)", "E4 L(z)L(n)"]:
        d = res[key]
        immer = [k for k in GRID if all(d["null"][k])]
        irgend = [k for k in GRID if any(d["null"][k])]
        if gs[-1] > 0:
            gut = (immer == [45, 135]) and (irgend == [45, 135]) and all(all(d["lin"][k]) for k in immer)
            if not gut:
                ok_sp = False; aus.append((nw, name(gs), key, immer, irgend))
        else:
            if irgend:
                ok_vd = False; aus.append((nw, name(gs), key, immer, irgend))
print("Spiegel aussen: genau 45/135 Grad in allen Mustern, allen n, E1-E4:", ok_sp)
print("Verdrehung aussen: nie null:", ok_vd)
for a_ in aus:
    print("  Ausnahme:", a_)

print("\n=== Zusammenfassung Teil D (E5 bis E11), Spiegel aussen ===")
for key in ["E5 L(Im z + n)", "E6 L(n zbar)", "E7 L(n z^2)", "E8 L([n,z]/2)", "E9 L(z(nz))", "E10 sym", "E11 L(Im z)"]:
    mengen = {}
    for (nw, gs), res in gesamt.items():
        if gs[-1] < 0:
            continue
        d = res[key]
        immer = tuple(k for k in GRID if all(d["null"][k]))
        irgend = tuple(k for k in GRID if any(d["null"][k]))
        mengen.setdefault((immer, irgend), []).append(name(gs))
    for (immer, irgend), ms in mengen.items():
        print(f"  {key}: null fuer alle n bei {list(immer) if immer else '-'}; fuer manche n bei {list(irgend) if irgend else '-'}  [{len(ms)} Muster]")

# ---------------------------------------------------------------- Teil C
print("\n=== Teil C: Zahlen (nur Bericht) ===")
mp.mp.dps = 30
me, mmu, mtau = mp.mpf("0.51099895069"), mp.mpf("105.6583755"), mp.mpf("1776.93")
dtau = mp.mpf("0.09")


def Kf(m3):
    return (me + mmu + m3) / (mp.sqrt(me) + mp.sqrt(mmu) + mp.sqrt(m3)) ** 2


K = Kf(mtau); dK = abs(Kf(mtau + dtau) - Kf(mtau - dtau)) / 2
print(f"K (Polmassen, m_tau = 1776.93 +- 0.09) = {mp.nstr(K, 10)} +- {mp.nstr(dK, 3)} ; K - 2/3 = {mp.nstr(K - mp.mpf(2)/3, 4)}")
c2 = 1 / (6 * (K - mp.mpf(1) / 3)); cos2k = 2 * c2 - 1
print(f"cos^2 kappa = {mp.nstr(c2, 10)}, kappa = {mp.nstr(mp.degrees(mp.acos(mp.sqrt(c2))), 10)} Grad, cos 2kappa = {mp.nstr(cos2k, 5)}")


def rho(p, q2):
    if q2 == 0:
        return p
    if q2 > 0:
        qq = mp.sqrt(q2); return mp.tanh(qq * p) / qq
    qq = mp.sqrt(-q2); return mp.tan(qq * p) / qq


p0 = mp.log(3) / 2
for vz, lab in ((-1, "n^2 = -1 (Verdrehungs-Richtung): q2 = -cos 2kappa"), (1, "n^2 = +1 (Spiegel-Richtung): q2 = +cos 2kappa")):
    q2 = vz * cos2k
    dq = abs(vz) * dK * 6 * c2 ** 2 * 2
    print(f"{lab}: q2 = {mp.nstr(q2, 5)} +- {mp.nstr(dq, 3)}, beta = rho(p0; q2) = {mp.nstr(rho(p0, q2), 10)} (Fenster {FENSTER})")
print(f"zum Vergleich: p0 = {mp.nstr(p0, 10)}, Zaehlpostulat 0.5494056 entspricht q2 = -0.0018005")
for q2z in (mp.mpf("-0.0018005"), mp.mpf("0.0018005")):
    # q2 = +-cos2k -> K
    for vz in (-1, 1):
        ck = vz * q2z
        cc = (ck + 1) / 2
        Kz = mp.mpf(1) / 3 + 1 / (6 * cc)
        print(f"  q2 = {mp.nstr(q2z,6)} mit Vorzeichen {vz:+d}: K = {mp.nstr(Kz, 9)}, Abstand zum gemessenen K: {mp.nstr((Kz - K) / dK, 5)} sigma")
print(f"Fenster q2 in [-0.00864; +0.00420] entspricht |K - 2/3| bis etwa {mp.nstr(abs(mp.mpf(1)/3 + 1/(6*((0.00864+1)/2)) - mp.mpf(2)/3), 3)}")
print(f"Normierung bei Kern der Norm 1, kappa = 45 Grad: Komponentenverhaeltnis p0/sqrt2 = {mp.nstr(p0 / mp.sqrt(2), 8)} (ausserhalb), Betrag des Richtungsteils = p0 = {mp.nstr(p0, 8)}")
print(f"Stoss 1/2 in den Lesarten: tanh p = 1/2 -> p = {mp.nstr(mp.atanh(0.5), 8)}; HC-Zustand b = 1/2 -> x = 1/3, beta = 1/sqrt3 = {mp.nstr(1/mp.sqrt(3), 8)}")
