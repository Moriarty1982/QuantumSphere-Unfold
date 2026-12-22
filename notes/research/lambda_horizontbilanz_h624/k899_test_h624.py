"""k899: Test H624 -- Legt eine Horizontbilanz Lambda > 0 und die Epoche Omega_M = beta^2 fest?
Vorab-Notiz: Vorab_H624_Lambda_Horizontbilanz.md (Commit b22fdb1). Einheiten 8 pi G/3 = c = 1, H_Lambda = 1.
Aufruf: python k899_test_h624.py > k899_out.txt
"""
import random
import sympy as sp
import mpmath as mp

mp.mp.dps = 30
BETA = mp.mpf("0.549405640974529")
B2 = BETA**2
TOL = mp.mpf("5e-4")
res = {"PASS": 0, "FAIL": 0}


def check(name, ok, info=""):
    res["PASS" if ok else "FAIL"] += 1
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {info}")


print("=== Teil a (nicht blind, exakt) ===")
H, G, Om, rho, p, C, a = sp.symbols("H G Omega rho p C a", positive=True)
E_M = Om * 3 * H**2 / (8 * sp.pi * G) * sp.Rational(4, 3) * sp.pi / H**3
TS = (H / (2 * sp.pi)) * (sp.pi / (G * H**2))
check("a1 E_M/(T_H S_H) = Omega_M", sp.simplify(E_M / TS - Om) == 0)
# a2: erster Hauptsatz am scheinbaren Horizont R = 1/H: Energiefluss dE = 4 pi R^2 (rho+p) H R dt, T dS = (1/(2 pi R)) d(pi R^2/G)
t = sp.symbols("t")
Hf = sp.Function("H")(t)
R = 1 / Hf
flux = 4 * sp.pi * R**2 * (rho + p) * Hf * R  # dE/dt durch den Horizont
TdS = (1 / (2 * sp.pi * R)) * sp.diff(sp.pi * R**2 / G, t)
sol = sp.solve(sp.Eq(flux, TdS), sp.diff(Hf, t))[0]
check("a2 Hauptsatz <=> Hdot = -4 pi G (rho+p)", sp.simplify(sol + 4 * sp.pi * G * (rho + p)) == 0)
# Integration mit Staub rho = rho0/a^3, da/dt = a H: d(H^2)/da = -8 pi G rho0/a^4 => H^2 = 8 pi G rho/3 + C
rho0 = sp.symbols("rho0", positive=True)
H2 = sp.integrate(-8 * sp.pi * G * rho0 / a**4, a) + C
check("a2 H^2 = 8 pi G rho/3 + C (C frei)", sp.simplify(H2 - (8 * sp.pi * G * rho0 / (3 * a**3) + C)) == 0)
# a3: Ereignishorizont int^inf da/(a^2 H) konvergiert fuer C>0, divergiert fuer C=0 (Staub)
u = sp.symbols("u", positive=True)
conv = sp.integrate(1 / (u**2 * sp.sqrt(1 + u**-3)), (u, 1, sp.oo))
div0 = sp.integrate(1 / (u**2 * sp.sqrt(u**-3)), (u, 1, sp.oo))
check("a3 Ereignishorizont endlich fuer C>0", conv.is_finite is True or sp.N(conv) < sp.oo, f"Integral ab u=1: {sp.N(conv, 15)}")
check("a3 kein Ereignishorizont fuer C=0", div0 == sp.oo)
print("a3: fuer C<0 kehrt die Expansion um (H=0 bei endlichem a), kein Ereignishorizont der Expansion.")

print("\n=== Teil b: Katalog ===")
Hu = lambda u: mp.sqrt(1 + u**-3)
xu = lambda u: 1 / (1 + u**3)
ux = lambda x: ((1 - x) / x) ** (mp.mpf(1) / 3)
tt = lambda u: mp.mpf(2) / 3 * mp.asinh(u**1.5)
RE = lambda u: u * mp.quad(lambda v: 1 / (v**2 * Hu(v)), [u, 2 * u, 10 * u, mp.inf])
RP = lambda u: u * mp.quad(lambda v: 1 / mp.sqrt(v**4 + v), [0, u / 10, u])  # 1/(v^2 H) = 1/sqrt(v^4+v)
dRE = lambda u: Hu(u) * RE(u) - 1  # dR_E/dt

conds = {
    "B1 q=0": lambda u: xu(u) - mp.mpf(2) / 3,
    "B2 rho_M=rho_L": lambda u: xu(u) - mp.mpf(1) / 2,
    "B3 H t = 1": lambda u: Hu(u) * tt(u) - 1,
    "B4 R_P = R_E": lambda u: RP(u) - RE(u),
    # B5: d/dt (R_E^2) = 2 R_E (H R_E - 1) maximal -> Ableitung nach t null; d/dt = u H d/du
    "B5 dS_E/dt max": lambda u: mp.diff(lambda v: RE(v) * dRE(v), u),
    # B6: d/dt (u^-3 R_E^3) = 0 <=> dR_E/dt = H R_E <=> -1 = 0?  -> allgemein: R_E' /R_E = H  <=> H R_E - 1 = H R_E (nie)
    "B6 E_M(R_E) max": lambda u: dRE(u) - Hu(u) * RE(u),
    "B7 x H^2 R_E^2 = 1": lambda u: xu(u) * Hu(u) ** 2 * RE(u) ** 2 - 1,
    "B8 x H^2 R_P^2 = 1": lambda u: xu(u) * Hu(u) ** 2 * RP(u) ** 2 - 1,
    "B9 t = R_E": lambda u: tt(u) - RE(u),
    "B10 R_E^2 = 1/2": lambda u: RE(u) ** 2 - mp.mpf(1) / 2,
}
grid = [mp.mpf(10) ** (mp.mpf(k) / 20) for k in range(-60, 41)]  # u von 1e-3 bis 1e2
roots = {}
for name, f in conds.items():
    vals = [f(uu) for uu in grid]
    rs = []
    for i in range(len(grid) - 1):
        if vals[i] == 0 or vals[i] * vals[i + 1] < 0:
            r = mp.findroot(f, (grid[i], grid[i + 1]), solver="anderson", tol=1e-20)
            rs.append(xu(r))
    roots[name] = rs
    if rs:
        for xr in rs:
            print(f"{name:22s} x* = {mp.nstr(xr, 15)}   x* - beta^2 = {mp.nstr(xr - B2, 6)}")
    else:
        print(f"{name:22s} keine Loesung in u in [1e-3, 1e2]; Werte an den Raendern: {mp.nstr(vals[0], 6)}, {mp.nstr(vals[-1], 6)}")
print(f"Ziel beta^2 = {mp.nstr(B2, 12)}; (ln3/2)^2 = {mp.nstr((mp.log(3)/2)**2, 12)}; beta_S^2 = {mp.nstr(mp.mpf('0.549417509080936')**2, 12)}")
allx = [x for rs in roots.values() for x in rs]
hits = [x for x in allx if abs(x - B2) <= TOL]
check("b Treffer |x* - beta^2| <= 5e-4", len(hits) > 0, f"Treffer: {len(hits)}; naechster Abstand {mp.nstr(min(abs(x - B2) for x in allx), 6)}")
check("B1 = 2/3, B2 = 1/2 (Kontrolle)", abs(roots['B1 q=0'][0] - mp.mpf(2)/3) < 1e-15 and abs(roots['B2 rho_M=rho_L'][0] - 0.5) < 1e-15)
# B1-Gleichwertigkeiten: d(1/H)/dt = 3x/2 ; dS_H/dt ~ x sqrt(1-x)
xs = sp.symbols("x", positive=True)
check("B1 dS_H/dt maximal bei x = 2/3", sp.solve(sp.diff(xs * sp.sqrt(1 - xs), xs), xs) == [sp.Rational(2, 3)])

random.seed(624)
n = 0
N = 5000
for _ in range(N):
    z = random.uniform(0.2, 0.4)
    if any(abs(x - z) <= TOL for x in allx):
        n += 1
print(f"Zufallskontrolle: {n} von {N} zufaelligen Zielen in [0,2; 0,4] haben einen Katalogwert innerhalb 5e-4 (Anteil {n/N:.4f})")

print("\n=== Teil d: Rueckwaertssuche bei x = beta^2 (geht nicht in das Urteil ein) ===")
g_L = mp.mpf("1.8646998")  # gamma_L des Bestands (Zaehlpostulat); Lauf 1 hatte irrtuemlich 1/sqrt(1-beta^2)
cat = {"1/2": .5, "2/3": mp.mpf(2)/3, "3/4": .75, "1": 1, "3/2": 1.5, "2": 2, "3": 3, "beta": BETA, "1/beta": 1/BETA, "beta^2": B2,
       "gamma_L": g_L, "1/gamma_L": 1/g_L, "ln3/2": mp.log(3)/2, "ln3": mp.log(3), "sqrt3/2": mp.sqrt(3)/2, "sqrt3": mp.sqrt(3),
       "2/9": mp.mpf(2)/9, "pi/4": mp.pi/4}


def quantities(x):
    uu = ux(x)
    h, re, rp, t_ = Hu(uu), RE(uu), RP(uu), tt(uu)
    return {"H t": h*t_, "H R_E": h*re, "H R_P": h*rp, "R_P/R_E": rp/re, "t/R_E": t_/re, "x H^2 R_E^2": x*h*h*re*re,
            "x H^2 R_P^2": x*h*h*rp*rp, "R_E^2": re*re}


def nhits(q):
    out = []
    for k, v in q.items():
        for c, w in cat.items():
            if abs(v / w - 1) <= 1e-3:
                out.append((k, c, v))
    return out


q0 = quantities(B2)
for k, v in q0.items():
    best = min(cat.items(), key=lambda cw: abs(v / cw[1] - 1))
    print(f"{k:14s} = {mp.nstr(v, 12)}   naechste Katalogzahl {best[0]} (rel. Abstand {mp.nstr(v / best[1] - 1, 4)})")
h0 = nhits(q0)
print(f"Treffer (rel. <= 1e-3) bei beta^2: {len(h0)} {[(k, c) for k, c, _ in h0]}")
mp.mp.dps = 15
cnt = 0
tot = 0
M = 5000
for _ in range(M):
    hh = nhits(quantities(mp.mpf(random.uniform(0.2, 0.4))))
    tot += len(hh)
    cnt += 1 if hh else 0
print(f"Kontrolle: {cnt} von {M} zufaelligen x haben mindestens einen Treffer (Anteil {cnt/M:.4f}), mittlere Trefferzahl {tot/M:.4f}")
print(f"\nSumme: {res['PASS']} PASS, {res['FAIL']} FAIL")
