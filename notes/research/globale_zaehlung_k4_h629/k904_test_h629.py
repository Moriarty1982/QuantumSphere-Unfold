# -*- coding: utf-8 -*-
"""k904 - Test H629 (Vorab: Vorab_H629_Globale_Zaehlung_k4.md, Commit 13709c3).
Aufruf: python3 k904_test_h629.py > k904_out.txt
Das Skript liefert Zahlen und PASS/FAIL nach dem Wortlaut der Kriterien a-d; es faellt kein Urteil."""
import itertools
from fractions import Fraction
import mpmath as mp
import numpy as np
import sympy as sp

mp.mp.dps = 30


def P(s=""):
    print(s, flush=True)


def meminfo():
    try:
        with open("/proc/meminfo") as f:
            for line in f:
                if line.startswith("MemAvailable"):
                    return line.strip()
    except OSError as e:
        return f"nicht lesbar: {e}"
    return "nicht gefunden"


CHK = []


def chk(name, ok):
    CHK.append((name, bool(ok)))
    P(f"   [{'PASS' if ok else 'FAIL'}] {name}")


P("k904 - Test H629 (globale Bedingung auf dem Ring und Auswahl k = 4)")
P("Freier Arbeitsspeicher vor dem Lauf: " + meminfo())
P()

# =====================================================================================
P("== Teil a: beta_{k,s} = 2/(k + s c), c = tau0/(2 pi), tau0 = -2 atan(3/sqrt2) ==")
tau0_s = -2 * sp.atan(3 / sp.sqrt(2))
cos_t = sp.simplify(sp.expand_trig(sp.cos(tau0_s)))
P(f"   cos(tau0) = {cos_t} (sympy exakt)")
chk("a.1 cos(tau0) = -7/11 exakt", cos_t == sp.Rational(-7, 11))
tau0 = -2 * mp.atan(3 / mp.sqrt(2))
c = tau0 / (2 * mp.pi)
P(f"tau0 = {mp.nstr(tau0, 25)}")
P(f"c = {mp.nstr(c, 25)}")
# exakte Schranke: 3/sqrt2 > 1 <=> 9 > 2  =>  atan in (pi/4, pi/2)  =>  c in (-1/2, -1/4)
chk("a.2 (3/sqrt2)^2 = 9/2 > 1, also atan in (pi/4, pi/2) und c in (-1/2, -1/4)", sp.Rational(9, 2) > 1 and -0.5 < c < -0.25)
chk("a.3 Niven: cos(tau0) = -7/11 nicht in {0, +-1/2, +-1}, also tau0/pi irrational",
    cos_t not in (0, sp.Rational(1, 2), -sp.Rational(1, 2), 1, -1))
P("   Tabelle (20 Stellen); beta < 1 <=> k + s c > 2 (Nenner > 0 fuer k >= 1)")
adm = {1: [], -1: []}
for s in (1, -1):
    for k in range(1, 9):
        b = 2 / (k + s * c)
        P(f"beta_k{k}_s{'p' if s > 0 else 'm'} = {mp.nstr(b, 20)}   beta<1: {bool(b < 1)}")
        if b < 1:
            adm[s].append(k)
P(f"   zulaessig (k = 1..8): s=+1 {adm[1]}; s=-1 {adm[-1]}")
# exakte Ungleichungen: mit -1/2 < c < -1/4
lo, hi = Fraction(-1, 2), Fraction(-1, 4)
ex_p = (2 + hi < 2) and (3 + lo > 2)        # s=+1: k=2 faellt, k=3 traegt
ex_m = (1 - lo < 2) and (2 - hi > 2)        # s=-1: k=1 faellt, k=2 traegt
chk("a.4 exakt (Schranken in c, monoton in k): s=+1 genau k >= 3", ex_p and adm[1] == list(range(3, 9)))
chk("a.5 exakt: s=-1 genau k >= 2", ex_m and adm[-1] == list(range(2, 9)))
A_OK = all(o for n, o in CHK if n.startswith("a."))
P(f"KRITERIUM a: {'PASS' if A_OK else 'FAIL'} (nicht blind)")
P()

# =====================================================================================
P("== Teil b: Holonomie H = M N d(2 pi k + s tau0) ==")
P("   d(theta): Spin j: d_j = exp(-i theta J_z); Spin 1/2 in k820-Basis d(theta) = cos(theta/2) 1 - sin(theta/2) i_g = exp(-theta i_g/2)")
P("   (Vorab schreibt 'd(theta) = exp(theta i/2)', k820 rechnet exp(-theta i/2); hier k820. Bedingungen sind unter theta -> -theta gleich.)")
P("   M, N, d kommutieren: H = d(Theta), Theta = A pi + B tau0 (A, B rational).")
P("   M = d(mu pi), mu in {0,+1,-1}; N = 1 (nu=0) oder d(-s tau0) (nu=1).")
P("   Varianten (A, B):")
VAR = {
    "V1 ein Umlauf (auch: L(2,1) 'halbe Faser, 1 Umlauf schliesst')": lambda k, s, mu, nu: (Fraction(2 * k + mu), Fraction(s * (1 - nu))),
    "V2 S3 geschlossener Lift (H^2, 2 Umlaeufe)": lambda k, s, mu, nu: (Fraction(2 * (2 * k + mu)), Fraction(2 * s * (1 - nu))),
    "V3 L(2,1) Blatt-Zeile n=2k (Theta = pi n + s tau0)": lambda k, s, mu, nu: (Fraction((2 * k) + mu), Fraction(s * (1 - nu))),
    "V4 L(2,1) Winkel verdoppelt, Monodromie einmal M (N d)^2": lambda k, s, mu, nu: (Fraction(4 * k + mu), Fraction(2 * s * (1 - nu))),
    "V5 L(2,1) Winkel halbiert M (N d)^(1/2)": lambda k, s, mu, nu: (Fraction(k + mu), Fraction(s * (1 - nu), 2)),
}
for n_, f_ in VAR.items():
    P(f"     {n_}: k=4, s=+1, mu=0, nu=0 -> (A,B) = {tuple(str(x) for x in f_(4, 1, 0, 0))}")
chk("b.0 V3 ist fuer alle k, s, mu, nu identisch mit V1", all(
    list(VAR.values())[0](k, s, mu, nu) == list(VAR.values())[2](k, s, mu, nu)
    for k in range(1, 9) for s in (1, -1) for mu in (0, 1, -1) for nu in (0, 1)))


def ms(two_j):
    return [Fraction(two_j, 2) - i for i in range(two_j + 1)]


def is_even_int(x):
    return x.denominator == 1 and x.numerator % 2 == 0


# exakte Entscheidung: tau0/pi irrational
def cond_E(two_j, A, B):
    return all(m * B == 0 and is_even_int(m * A) for m in ms(two_j))


def cond_P(two_j, A, B):
    v = ms(two_j)
    return all((v[i] - v[i + 1]) * B == 0 and is_even_int((v[i] - v[i + 1]) * A) for i in range(len(v) - 1))


def cond_G(two_j, A, B):
    return any(all(m * B == 0 and is_even_int(m * (A - r)) for m in ms(two_j)) for r in range(4))


def cond_pair(two_j, A, B):  # nur Spin 1/2: H(x)H auf span{CC,AA}
    inv = (B == 0 and A.denominator == 1)
    return {"PE (=1)": inv and A % 2 == 0, "PP (=Phase*1)": inv and A % 2 == 0, "PG (in {1, sigma_x})": inv, "PInv (Unterraum invariant)": inv}


# numerische Kontrolle mit Matrizen
def mat_d(two_j, theta):
    return np.diag([np.exp(-1j * float(m) * theta) for m in ms(two_j)])


t0f = float(tau0)
bad = 0
ncase = 0
i_g = np.array([[0, 1], [-1, 0]], float)
C_ = np.array([1, 1]) / np.sqrt(2)
Av = np.array([1, -1]) / np.sqrt(2)
W = np.column_stack([np.kron(C_, C_), np.kron(Av, Av)])


def d2(theta):
    return np.cos(theta / 2) * np.eye(2) - np.sin(theta / 2) * i_g


for two_j in (1, 2, 3, 4):
    one = np.eye(two_j + 1)
    for (vn, f), k, s, mu, nu in itertools.product(VAR.items(), range(1, 9), (1, -1), (0, 1, -1), (0, 1)):
        A, B = f(k, s, mu, nu)
        th = float(A) * np.pi + float(B) * t0f
        H = mat_d(two_j, th)
        e = np.allclose(H, one, atol=1e-9)
        p = np.allclose(H, H[0, 0] * one, atol=1e-9)
        g = any(np.allclose(H, mat_d(two_j, r * np.pi), atol=1e-9) for r in range(4))
        ncase += 1
        bad += (e != cond_E(two_j, A, B)) + (p != cond_P(two_j, A, B)) + (g != cond_G(two_j, A, B))
        if two_j == 1:
            HH = np.kron(d2(th), d2(th))
            M2 = W.T @ HH @ W
            inv = np.allclose(HH @ W, W @ M2, atol=1e-9)
            c_ = cond_pair(1, A, B)
            pe = inv and np.allclose(M2, np.eye(2), atol=1e-9)
            pg = inv and (np.allclose(M2, np.eye(2), atol=1e-9) or np.allclose(M2, [[0, 1], [1, 0]], atol=1e-9))
            pp = inv and np.allclose(M2, M2[0, 0] * np.eye(2), atol=1e-9)
            bad += (inv != c_["PInv (Unterraum invariant)"]) + (pe != c_["PE (=1)"]) + (pg != c_["PG (in {1, sigma_x})"]) + (pp != c_["PP (=Phase*1)"])
chk(f"b.1 exakte Regeln = Matrixrechnung (float, tol 1e-9) in {ncase} Faellen, Abweichungen: {bad}", bad == 0)

# Auswertung
CONDS = [("E H=1", cond_E), ("P H=Phase*1", cond_P), ("G H in <d(pi)>", cond_G)]
results = {}  # (two_j, var, cond, mu, nu, s) -> tuple of k
for two_j in (1, 2, 3, 4):
    for vn, f in VAR.items():
        for mu, nu, s in itertools.product((0, 1, -1), (0, 1), (1, -1)):
            for cn, fn in CONDS:
                results[(two_j, vn, cn, mu, nu, s)] = tuple(k for k in range(1, 9) if fn(two_j, *f(k, s, mu, nu)))
            if two_j == 1:
                for pn in cond_pair(1, Fraction(0), Fraction(0)):
                    results[(1, vn, "Paar " + pn, mu, nu, s)] = tuple(k for k in range(1, 9) if cond_pair(1, *f(k, s, mu, nu))[pn])
chk("b.2 alle Mengen haben in k die Periode 4 (k und k+4 gleich entschieden)",
    all(all((k in v) == (k + 4 in v) for k in range(1, 5)) for v in results.values()))


def fmt(v):
    if not v:
        return "leer"
    if v == tuple(range(1, 9)):
        return "alle"
    if v == (2, 4, 6, 8):
        return "gerade"
    if v == (1, 3, 5, 7):
        return "ungerade"
    return "{" + ",".join(map(str, v)) + "}"


P()
P("   Tabelle: Menge der k in 1..8 (s=+1; in Klammern s=-1, nur wenn verschieden). Spalten (mu, nu).")
cols = [(mu, nu) for mu in (0, 1, -1) for nu in (0, 1)]
keys = sorted({(j, v, cn) for (j, v, cn, _, _, _) in results}, key=lambda x: (x[0], x[1], x[2]))
for j, v, cn in keys:
    cells = []
    for mu, nu in cols:
        a, b = results[(j, v, cn, mu, nu, 1)], results[(j, v, cn, mu, nu, -1)]
        cells.append(f"({mu:+d},{nu}) {fmt(a)}" + (f" [s-: {fmt(b)}]" if a != b else ""))
    P(f"   2j={j} | {v[:2]} | {cn:30s}| " + " | ".join(cells))
P()
P("   k-abhaengige Faelle (Menge weder leer noch alle):")
dep = {kk: v for kk, v in results.items() if v not in ((), tuple(range(1, 9)))}
kinds = sorted({fmt(v) for v in dep.values()})
P(f"   Anzahl {len(dep)} von {len(results)}; vorkommende Mengen: {kinds}")
par = sum(1 for v in dep.values() if fmt(v) in ("gerade", "ungerade"))
P(f"   davon reine Paritaet: {par}; nicht durch Paritaet beschreibbar (mod 4): {len(dep) - par}")
for vn in VAR:
    sub = sorted({fmt(v) for kk, v in dep.items() if kk[1] == vn})
    P(f"   {vn[:2]}: k-abhaengige Mengen {sub if sub else 'keine'}")

P()
P("   Auswahlen nach Kriterium b (s=+1: echte Teilmenge der k = 3..8, kleinstes Element 4):")
sel = []
for (j, v, cn, mu, nu, s), ks in sorted(results.items(), key=lambda x: str(x[0])):
    if s != 1:
        continue
    k3 = tuple(k for k in ks if k >= 3)
    if k3 and k3 != tuple(range(3, 9)) and min(k3) == 4:
        sel.append((j, v, cn, mu, nu, k3))
for j, v, cn, mu, nu, k3 in sel:
    others = {f"({m2:+d},{n2})": fmt(tuple(k for k in results[(j, v, cn, m2, n2, 1)] if k >= 3)) for m2, n2 in cols if (m2, n2) != (mu, nu)}
    P(f"   2j={j} {v[:2]} {cn} mu={mu:+d} nu={nu}: k>=3 -> {list(k3)}; dieselbe Bedingung bei anderen (mu,nu): {others}")
P(f"   Zahl solcher Faelle: {len(sel)}")
groups = sorted({(j, v, cn) for j, v, cn, *_ in sel}, key=str)
robust = []
for j, v, cn in groups:
    all_cells = [tuple(k for k in results[(j, v, cn, m2, n2, 1)] if k >= 3) for m2, n2 in cols]
    good = [bool(x) and x != tuple(range(3, 9)) and min(x) == 4 for x in all_cells]
    if all(good):
        robust.append((j, v, cn))
    P(f"   Gruppe 2j={j} {v[:2]} {cn}: traegt Auswahl in {sum(good)} von 6 (mu,nu)-Wahlen")
chk(f"b.3 (Wortlaut 'erfuellt'): es gibt eine Auswahl mit kleinstem Element 4, die unter allen M-/N-Wahlen bestehen bleibt ({len(robust)} Gruppen)", len(robust) > 0)
chk(f"b.4 (Wortlaut 'bedingt erfuellt'): es gibt eine Auswahl bei einer bestimmten Wahl ({len(sel)} Faelle)", len(sel) > 0)
P("KRITERIUM b: " + ("PASS (erfuellt)" if robust else ("FAIL (nicht erfuellt); 'bedingt erfuellt' trifft zu: PASS" if sel else "FAIL (nicht erfuellt, auch nicht bedingt)")))
P(f"n_b_cases = {len(results)}")
P(f"n_b_dep = {len(dep)}")
P(f"n_b_parity = {par}")
P(f"n_b_mod4 = {len(dep) - par}")
P(f"n_b_members = {sum(len(v) for v in results.values())}")
P(f"n_b_sel = {len(sel)}")
P(f"n_b_robust = {len(robust)}")
P()
P("   Zusatz Klein-Gruppe: auf dem Paarraum span{CC,AA} ist keine Abbildung von J_B, X, J_L (16-dim, H570) definiert;")
P("   ersatzweise <sigma_x, sigma_z> bis auf Phase (offen: kein Woerterbuch Kern <-> Paarraum, H579).")
sx = np.array([[0, 1], [1, 0]])
sz = np.diag([1, -1])
klein = {"1": np.eye(2), "sigma_x": sx, "sigma_z": sz, "sigma_x sigma_z": sx @ sz}
chk("b.5 <sigma_x, sigma_z> hat bis auf Phase Exponent 2 (jedes Quadrat = +-1)",
    all(np.allclose(M @ M, np.eye(2)) or np.allclose(M @ M, -np.eye(2)) for M in klein.values()))
hit = {}
for mu, nu, s, k in itertools.product((0, 1, -1), (0, 1), (1, -1), range(1, 9)):
    A, B = list(VAR.values())[0](k, s, mu, nu)
    th = float(A) * np.pi + float(B) * t0f
    HH = np.kron(d2(th), d2(th))
    M2 = W.T @ HH @ W
    name = None
    if np.allclose(HH @ W, W @ M2, atol=1e-9):
        for n_, G_ in klein.items():
            r = np.trace(G_.conj().T @ M2) / 2
            if abs(abs(r) - 1) < 1e-9 and np.allclose(M2, r * G_, atol=1e-9):
                name = n_
    hit[(mu, nu, s, k)] = name
for mu, nu in cols:
    P(f"   V1 (mu={mu:+d}, nu={nu}): H(x)H = Klein-Element, k=1..8: s=+1 {[hit[(mu, nu, 1, k)] for k in range(1, 9)]}")
chk("b.6 Bild von H(x)H in der Klein-Gruppe haengt nicht von k ab (V1)",
    all(len({hit[(mu, nu, s, k)] for k in range(1, 9)}) == 1 for mu, nu in cols for s in (1, -1)))
P()

# =====================================================================================
P("== Teil c: Ring-Zaehlgleichung ==")
NJ = 2000
A_area = [mp.sqrt(mp.mpf(n) / 2 * (mp.mpf(n) / 2 + 1)) for n in range(1, NJ + 1)]


def gam_count(weight):
    f = lambda g: mp.fsum(weight(n) * mp.exp(-2 * mp.pi * g * A_area[n - 1]) for n in range(1, NJ + 1)) - 1
    return mp.findroot(f, mp.mpf("0.25"))


g_M = gam_count(lambda n: 2)
g_P = gam_count(lambda n: n + 1)
g_T = mp.findroot(lambda g: 2 * mp.exp(-2 * mp.pi * g * A_area[0]) - 1, mp.mpf("0.13"))
for n_, v in (("gamma_T", g_T), ("gamma_M", g_M), ("gamma_P", g_P)):
    P(f"{n_} = {mp.nstr(v, 25)}")
chk("c.1 gamma_T, gamma_M, gamma_P wie in der Vorab-Notiz (15 Stellen)",
    all(abs(a - mp.mpf(b)) < mp.mpf("1e-14") for a, b in ((g_T, "0.127384023140948"), (g_M, "0.237532957965921"), (g_P, "0.274066858232830"))))
GAM = {"T": g_T, "M": g_M, "P": g_P}


def F_mp(k, s, cc, area, g, rng, gamma):
    """Summe - 1 (mpmath); A1, A3 geschlossen, A2 abgeschnitten."""
    D = k + s * cc
    e = s * cc
    x = 2 * mp.pi * gamma / D
    q = mp.exp(-x)
    if area in ("A1", "A3"):
        S = mp.exp(-x * abs(e)) + mp.exp(-x * (1 + e)) / (1 - q)
        if rng == "Z":
            S += mp.exp(-x * (1 - e)) / (1 - q)
        if area == "A3":
            S *= mp.exp(-mp.pi * gamma)
        return g * S - 1
    N = int(mp.ceil(mp.mpf(80) / x)) + 2
    y = 2 * mp.pi * gamma

    def term(n):
        nu = abs(n + e) / D
        return mp.exp(-y * mp.sqrt(nu * (nu + 1)))

    S = mp.fsum(term(n) for n in range(0, N))
    if rng == "Z":
        S += mp.fsum(term(-n) for n in range(1, N))
    return g * S - 1


def tail_bound(k, s, cc, g, rng, gamma):
    D = k + s * cc
    x = 2 * mp.pi * gamma / D
    N = int(mp.ceil(mp.mpf(80) / x)) + 2
    b = g * mp.exp(-x * (N - abs(cc))) / (1 - mp.exp(-x))
    return b * (2 if rng == "Z" else 1)


mb = max(tail_bound(mp.mpf(k), s, c, 2, "Z", g_) for k in (0.5, 4, 12) for s in (1, -1) for g_ in GAM.values())
P(f"   A2: Abschneiden bei n < N = ceil(80 D/(2 pi gamma)) + 2; Fehlerschranke (a >= nu, geometrische Reihe) max {mp.nstr(mb, 3)}")
chk("c.2 Abschneidefehler A2 < 1e-30", mb < mp.mpf("1e-30"))


def F_np(k, s, cc, area, g, rng, gamma, N=900):
    """float64; k, cc broadcastbar."""
    k = np.atleast_1d(np.asarray(k, float))
    cc = np.atleast_1d(np.asarray(cc, float))
    k, cc = np.broadcast_arrays(k, cc)
    D = k + s * cc
    e = s * cc
    x = 2 * np.pi * gamma / D
    if area in ("A1", "A3"):
        q1 = -np.expm1(-x)
        S = np.exp(-x * np.abs(e)) + np.exp(-x * (1 + e)) / q1
        if rng == "Z":
            S = S + np.exp(-x * (1 - e)) / q1
        if area == "A3":
            S = S * np.exp(-np.pi * gamma)
        return g * S - 1
    y = 2 * np.pi * gamma
    n = np.arange(0, N, dtype=float)
    out = np.zeros(k.shape)
    for i0 in range(0, k.size, 400):
        ee = e[i0:i0 + 400, None]
        DD = D[i0:i0 + 400, None]
        nu = np.abs(n + ee) / DD
        S = np.exp(-y * np.sqrt(nu * (nu + 1))).sum(axis=1)
        if rng == "Z":
            nu = np.abs(-n[1:] + ee) / DD
            S = S + np.exp(-y * np.sqrt(nu * (nu + 1))).sum(axis=1)
        out[i0:i0 + 400] = g * S - 1
    return out


EQS = [(area, g, rng, gn) for area in ("A1", "A2", "A3") for g in (1, 2) for rng in ("Z", "N0") for gn in ("T", "M", "P")]
grid = np.linspace(0.5, 12.0, 2301)
cf = float(c)
roots = {}
nonmono = 0
maxres = mp.mpf(0)
ends = {}
for s in (1, -1):
    for area, g, rng, gn in EQS:
        gam = GAM[gn]
        v = F_np(grid, s, cf, area, g, rng, float(gam))
        nonmono += int(np.sum(np.diff(v) < -1e-12))
        ends[(s, area, g, rng, gn)] = (v[0], v[-1])
        idx = np.nonzero(np.signbit(v[:-1]) != np.signbit(v[1:]))[0]
        rl = []
        for i in idx:
            f = lambda k: F_mp(k, s, c, area, g, rng, gam)
            r = mp.findroot(f, (mp.mpf(float(grid[i])), mp.mpf(float(grid[i + 1]))), solver="anderson", tol=mp.mpf("1e-26"), maxsteps=60)
            maxres = max(maxres, abs(f(r)))
            rl.append(r)
        roots[(s, area, g, rng, gn)] = rl
chk(f"c.3 Summe auf dem Gitter (Schritt 0.005) monoton wachsend in k (Verletzungen: {nonmono}); analytisch: d nu/dk < 0, also hoechstens eine Wurzel", nonmono == 0)
chk(f"c.4 Residuen aller Wurzeln < 1e-22 (max {mp.nstr(maxres, 3)})", maxres < mp.mpf("1e-22"))


def near(r):
    n = int(mp.nint(r))
    return n, r - n


def key(s, area, g, rng, gn):
    return f"kstar_s{'p' if s > 0 else 'm'}_{area}_g{g}_{rng}_{gn}"


for s in (1, -1):
    P()
    P(f"   -- s = {s:+d}: alle 36 Gleichungen (Wurzel in (0.5, 12]) --")
    for area, g, rng, gn in EQS:
        rl = roots[(s, area, g, rng, gn)]
        if not rl:
            a_, b_ = ends[(s, area, g, rng, gn)]
            P(f"{key(s, area, g, rng, gn)} : keine Wurzel (Summe-1 bei k=0.5: {a_:+.4f}, bei k=12: {b_:+.4f})")
            continue
        for r in rl:
            n, d = near(r)
            P(f"{key(s, area, g, rng, gn)} = {mp.nstr(r, 22)}   naechste ganze Zahl {n}, Abstand {mp.nstr(d, 6)}, k*-4 = {mp.nstr(r - 4, 6)}, beta(k*) = {mp.nstr(2 / (r + s * c), 8)}")
P()
summ = {}
for s in (1, -1):
    allr = [(r, e) for e in EQS for r in roots[(s,) + e]]
    none = [e for e in EQS if not roots[(s,) + e]]
    h4 = [(r, e) for r, e in allr if abs(r - 4) <= mp.mpf("1e-3")]
    hint = [(r, e) for r, e in allr if 1 <= near(r)[0] <= 11 and abs(near(r)[1]) <= mp.mpf("1e-3")]
    d4 = sorted(allr, key=lambda t: abs(t[0] - 4))[:5]
    di = sorted(allr, key=lambda t: abs(near(t[0])[1]))[:5]
    summ[s] = (len(allr), len(none), h4, hint)
    P(f"   s={s:+d}: Wurzeln {len(allr)}, Gleichungen ohne Wurzel {len(none)}; Treffer |k*-4|<=1e-3: {len(h4)}; Kontrolle 1 (innerhalb 1e-3 einer ganzen Zahl 1..11): {len(hint)}")
    for r, e in hint:
        P(f"      ganzzahlnah: {key(s, *e)} = {mp.nstr(r, 15)} (Abstand {mp.nstr(near(r)[1], 6)})")
    P("      naechste an 4: " + "; ".join(f"{e[0]} g={e[1]} {e[2]} gamma_{e[3]}: {mp.nstr(r, 10)} ({mp.nstr(r - 4, 4)})" for r, e in d4))
    P("      naechste an irgendeiner ganzen Zahl: " + "; ".join(f"{e[0]} g={e[1]} {e[2]} gamma_{e[3]}: {mp.nstr(r, 10)} ({mp.nstr(near(r)[1], 4)})" for r, e in di))
P(f"n_roots_sp = {summ[1][0]}")
P(f"n_roots_sm = {summ[-1][0]}")
P(f"n_noroot_sp = {summ[1][1]}")
P(f"n_noroot_sm = {summ[-1][1]}")
P(f"n_hit4_sp = {len(summ[1][2])}")
P(f"n_hit4_sm = {len(summ[-1][2])}")
P(f"n_hitint_sp = {len(summ[1][3])}")
P(f"n_hitint_sm = {len(summ[-1][3])}")
P()

P("   Kontrolle 2: 2000 zufaellige c in (-1/2, 1/2), numpy default_rng(629), s=+1, 36 Gleichungen.")
P("   Da die Summe in k monoton waechst: Treffer bei m <=> F(m-1e-3) <= 0 <= F(m+1e-3) (gleichwertig zur Gitter+Bisektion-Logik).")
rng_ = np.random.default_rng(629)
cs = rng_.uniform(-0.5, 0.5, 2000)
hit_m = {m: np.zeros(2000, bool) for m in range(1, 12)}
cnt4 = np.zeros(2000, int)
for area, g, rng, gn in EQS:
    gam = float(GAM[gn])
    for m in range(1, 12):
        lo_ = F_np(m - 1e-3, 1, cs, area, g, rng, gam)
        hi_ = F_np(m + 1e-3, 1, cs, area, g, rng, gam)
        h = (lo_ <= 0) & (hi_ >= 0)
        hit_m[m] |= h
        if m == 4:
            cnt4 += h
p4 = hit_m[4].mean()
pany = np.zeros(2000, bool)
for m in hit_m:
    pany |= hit_m[m]
P(f"ctrl2_share_hit4 = {p4:.6f}")
P(f"ctrl2_share_hitint = {pany.mean():.6f}")
P(f"   Saetze mit Treffer bei 4: {int(hit_m[4].sum())}; mit Treffer bei irgendeiner ganzen Zahl 1..11: {int(pany.sum())}; mittlere Trefferzahl bei 4 je Satz: {cnt4.mean():.4f}")
P("   je ganze Zahl: " + ", ".join(f"{m}: {hit_m[m].mean():.4f}" for m in range(1, 12)))
# Probe der Endpunktlogik gegen Wurzeln am echten c
okl = True
for e in EQS:
    for m in range(1, 12):
        lo_ = F_np(m - 1e-3, 1, cf, e[0], e[1], e[2], float(GAM[e[3]]))[0]
        hi_ = F_np(m + 1e-3, 1, cf, e[0], e[1], e[2], float(GAM[e[3]]))[0]
        okl &= (lo_ <= 0 <= hi_) == any(abs(r - m) <= mp.mpf("1e-3") for r in roots[(1,) + e])
chk("c.5 Endpunktlogik stimmt beim echten c mit den Wurzeln ueberein", okl)
ex = len(summ[1][2]) >= 1 and p4 < 0.01
P(f"   Bedingung 'Treffer bei 4 fuer s=+1': {len(summ[1][2]) >= 1}; 'Zufallsanteil < 0.01': {bool(p4 < 0.01)}; 'keiner bei anderer ganzer Zahl in derselben Gleichung': automatisch (hoechstens eine Wurzel)")
P(f"KRITERIUM c: {'PASS' if ex else 'FAIL'}")
P()

# =====================================================================================
P("== Teil d: Drehsinn ==")
diff_b = [(j, v, cn, mu, nu) for (j, v, cn, mu, nu, s), ks in results.items() if s == 1
          and bool([k for k in ks if k in adm[1]]) != bool([k for k in results[(j, v, cn, mu, nu, -1)] if k in adm[-1]])]
same_sets = all(results[kk] == results[kk[:5] + (-1,)] for kk in results if kk[5] == 1)
P(f"   b: Mengen fuer s=+1 und s=-1 identisch: {same_sets}; Bedingungen, die nur bei einem Drehsinn ein zulaessiges k haben: {len(diff_b)}")
only2 = [kk for kk, ks in results.items() if kk[5] == -1 and ks and [k for k in ks if k in adm[-1]] == [2]]
P(f"   b: Bedingungen, deren zulaessige k bei s=-1 nur k=2 sind: {len(only2)}")
diff_c_int = []
diff_c_real = []
for e in EQS:
    ip = [near(r)[0] for r in roots[(1,) + e] if abs(near(r)[1]) <= mp.mpf("1e-3") and near(r)[0] in range(3, 12)]
    im = [near(r)[0] for r in roots[(-1,) + e] if abs(near(r)[1]) <= mp.mpf("1e-3") and near(r)[0] in range(2, 12)]
    if bool(ip) != bool(im):
        diff_c_int.append((e, ip, im))
    rp = [r for r in roots[(1,) + e] if 2 / (r + c) < 1]
    rm = [r for r in roots[(-1,) + e] if 2 / (r - c) < 1]
    if bool(rp) != bool(rm):
        diff_c_real.append((e, rp, rm))
P(f"   c, Lesart 'zulaessiges k = ganze Zahl mit beta<1, Treffer 1e-3': Gleichungen nur fuer einen Drehsinn: {len(diff_c_int)}")
for e, ip, im in diff_c_int:
    P(f"      {e}: s=+1 {ip}, s=-1 {im}")
P(f"   c, Zusatzlesart 'reelle Wurzel mit beta<1': Gleichungen nur fuer einen Drehsinn: {len(diff_c_real)}")
for e, rp, rm in diff_c_real:
    P(f"      {e}: s=+1 {[mp.nstr(r, 6) for r in rp]}, s=-1 {[mp.nstr(r, 6) for r in rm]}")
P("   nebeneinander (c): Wurzel s=+1 / s=-1 je Gleichung")
for e in EQS:
    a_ = [mp.nstr(r, 10) for r in roots[(1,) + e]]
    b_ = [mp.nstr(r, 10) for r in roots[(-1,) + e]]
    P(f"      {e[0]} g={e[1]} {e[2]:2s} gamma_{e[3]}: {a_ if a_ else '-'} / {b_ if b_ else '-'}")
dd = bool(diff_b) or bool(diff_c_int)
P(f"KRITERIUM d (b und c mit ganzzahligem k): {'PASS' if dd else 'FAIL'}; mit Zusatzlesart reeller Wurzeln waere die Zahl einseitiger Gleichungen {len(diff_c_real)}")
P()
P("== Kriterium e: siehe k904_bestand.txt ==")
P()
P(f"Pruefzeilen: {len(CHK)}; PASS {sum(o for _, o in CHK)}; FAIL {sum(not o for _, o in CHK)}")
for n_, o in CHK:
    if not o:
        P("   FAIL: " + n_)
