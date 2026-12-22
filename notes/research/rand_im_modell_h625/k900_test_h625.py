"""k900: Test H625 -- Rand im Modell: Clausius-Bilanz an der Zaehlflaeche mit Entropiefaktor c.
Vorab-Notiz: Vorab_H625_Rand_im_Modell.md (Commit 0c35a1a). Aufruf: python k900_test_h625.py > k900_out.txt
"""
import random
import sympy as sp
import mpmath as mp

mp.mp.dps = 30
res = {"PASS": 0, "FAIL": 0}


def check(name, ok, info=""):
    res["PASS" if ok else "FAIL"] += 1
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {info}")


print("=== b1 (nicht blind, exakt): Clausius mit S = c A/4G am scheinbaren Horizont ===")
t = sp.symbols("t")
G, c, rho, p, C, rho0, a = sp.symbols("G c rho p C rho0 a", positive=True)
Hf = sp.Function("H")(t)
R = 1 / Hf
flux = 4 * sp.pi * R**2 * (rho + p) * Hf * R
TdS = (1 / (2 * sp.pi * R)) * sp.diff(c * sp.pi * R**2 / G, t)
sol = sp.solve(sp.Eq(flux, TdS), sp.diff(Hf, t))[0]
check("b1 Hdot = -4 pi G (rho+p)/c", sp.simplify(sol + 4 * sp.pi * G * (rho + p) / c) == 0)
H2 = sp.integrate(-8 * sp.pi * G * rho0 / (c * a**4), a) + C  # d(H^2)/da = 2 Hdot/(a H), Staub
check("b1 H^2 = 8 pi G rho/(3c) + C", sp.simplify(H2 - (8 * sp.pi * G * rho0 / (3 * c * a**3) + C)) == 0)
x = sp.symbols("x", positive=True)  # x = 1 - C/H^2
OmM = sp.simplify((8 * sp.pi * G * rho / (3 * sp.Symbol("Hq"))).subs(rho, c * x * 3 * sp.Symbol("Hq") / (8 * sp.pi * G)))
check("b1 Omega_M (lokales G) = c x", sp.simplify(OmM - c * x) == 0)
# q = -1 - Hdot/H^2 mit Staub: Hdot = -(3/2) (H^2 - C) => q = -1 + (3/2) x
check("b1 q = 3x/2 - 1 (C=0: q = 1/2)", sp.simplify((-1 + sp.Rational(3, 2) * x).subs(x, 1) - sp.Rational(1, 2)) == 0)

print("\n=== Zahlen des Bestands ===")
gT = mp.log(2) / (mp.pi * mp.sqrt(3))
f = lambda g: mp.nsum(lambda n: 2 * mp.exp(-2 * mp.pi * g * mp.sqrt((n / 2) * (n / 2 + 1))), [1, mp.inf]) - 1
gM = mp.findroot(f, mp.mpf("0.2375"))
gL = gM / gT
beta = mp.sqrt((gL - 1) / (gL + 1))
B2 = beta**2
eta = mp.atanh(beta)
print(f"gamma_T = {mp.nstr(gT, 15)}  gamma_M = {mp.nstr(gM, 15)}  gamma_L = {mp.nstr(gL, 15)}")
print(f"beta_sym = {mp.nstr(beta, 15)}  beta^2 = {mp.nstr(B2, 15)}  eta = {mp.nstr(eta, 12)}")
check("Bestandswerte reproduziert", abs(gM - mp.mpf("0.237532957965921")) < 1e-14 and abs(beta - mp.mpf("0.549405640974529")) < 1e-14)
check("cosh 2 eta = gamma_L (Definition)", abs(mp.cosh(2 * eta) - gL) < mp.mpf(10) ** -25)
TOL = mp.mpf("5e-4")

FORMS = {
    "c1 1/gL": 1 / gL, "c2 gL": gL, "c3 2/(1+gL)": 2 / (1 + gL), "c4 2gL/(1+gL)": 2 * gL / (1 + gL),
    "c5 gL^-1/2": gL ** -0.5, "c6 gL^1/2": gL**0.5, "c7 (gL-1)/(gL+1)": (gL - 1) / (gL + 1),
    "c8 1-1/gL": 1 - 1 / gL, "c9 gL-1": gL - 1,
}
print("\n=== b2: C = 0, Omega_M = c zu jeder Zeit ===")
hit2 = []
for n, cv in FORMS.items():
    ok = abs(cv - B2) <= TOL
    hit2 += [n] if ok else []
    print(f"{n:18s} c = {mp.nstr(cv, 15)}   c - beta^2 = {mp.nstr(cv - B2, 6)}   {'TREFFER' if ok else ''}")
print(f"b2 Treffer: {hit2}")
print(f"Kennzahlen: c3 = 1/cosh^2 eta: {mp.nstr(FORMS['c3 2/(1+gL)'] - 1 / mp.cosh(eta) ** 2, 3)};  c4 = 1 + beta^2: {mp.nstr(FORMS['c4 2gL/(1+gL)'] - 1 - B2, 3)};  c8 = 2 beta^2/(1+beta^2): {mp.nstr(FORMS['c8 1-1/gL'] - 2 * B2 / (1 + B2), 3)}")

print("\n=== b3: C > 0, Epoche x* = beta^2/c gegen den Katalog aus H624 (k899_out.txt) ===")
CAT = {"B1": mp.mpf(2) / 3, "B2": mp.mpf(1) / 2, "B3": mp.mpf("0.262875350332402"), "B4": mp.mpf(8) / 9, "B5": mp.mpf("0.997467988238"),
       "B7": mp.mpf("0.556083923219699"), "B8": mp.mpf("0.00279331159688236"), "B9": mp.mpf("0.194635313587953"), "B10": mp.mpf("0.883939893295323")}
hit3, best3, n3 = [], None, 0
for n, cv in FORMS.items():
    xs = B2 / cv
    if xs > 1 or abs(xs - 1) < mp.mpf(10) ** -20:
        print(f"{n:18s} x* = {mp.nstr(xs, 12)}  (x* >= 1: keine Epoche mit C > 0)")
        continue
    d = {k: abs(v - xs) for k, v in CAT.items()}
    km = min(d, key=d.get)
    n3 += len(CAT)
    hit3 += [(n, k) for k, v in d.items() if v <= TOL]
    if best3 is None or d[km] < best3[0]:
        best3 = (d[km], n, km)
    print(f"{n:18s} x* = {mp.nstr(xs, 12)}   naechster Katalogwert {km} = {mp.nstr(CAT[km], 10)}, Abstand {mp.nstr(d[km], 6)};  q(x*) = {mp.nstr(1.5 * xs - 1, 6)}")
print(f"b3 Treffer: {len(hit3)} von {n3};  kleinster Abstand {mp.nstr(best3[0], 6)} ({best3[1]}, {best3[2]})")

print("\n=== b4 (blind): gemischter Vergleich c*k gegen beta^2 ===")
KS = {"cosh eta": mp.cosh(eta), "1/cosh eta": 1 / mp.cosh(eta), "gamma_L": gL, "1/gamma_L": 1 / gL, "e^eta": mp.exp(eta), "e^-eta": mp.exp(-eta)}
prods, hit4 = [], []
for n, cv in FORMS.items():
    if n.startswith("c7"):
        continue
    row = []
    for kn, k in KS.items():
        v = cv * k
        prods.append((v, n, kn))
        row.append(f"{mp.nstr(v, 9)}")
        if abs(v - B2) <= TOL:
            hit4.append((n, kn, v))
    print(f"{n:18s} " + "  ".join(row))
print("Spalten: " + ", ".join(KS))
bp = min(prods, key=lambda z: abs(z[0] - B2))
print(f"b4 Treffer: {len(hit4)} von {len(prods)}: {[(a, b, mp.nstr(v, 12)) for a, b, v in hit4]}")
print(f"b4 kleinster Abstand ausserhalb exakter Identitaeten: siehe Liste; naechstes Produkt {bp[1]} * {bp[2]} = {mp.nstr(bp[0], 15)}, Abstand {mp.nstr(abs(bp[0] - B2), 6)}")
srt = sorted(prods, key=lambda z: abs(z[0] - B2))[:5]
for v, n, kn in srt:
    print(f"   {n} * {kn} = {mp.nstr(v, 15)}  Abstand {mp.nstr(abs(v - B2), 6)}")
random.seed(625)
pv = [float(v) for v, _, _ in prods]
cnt = sum(1 for _ in range(5000) if any(abs(v - z) <= 5e-4 for v in pv for z in [random.uniform(0.2, 0.4)]))
print(f"Zufallskontrolle: zufaelliges Ziel in [0,2; 0,4] trifft eines der {len(pv)} Produkte in {cnt} von 5000 Zuegen (Anteil {cnt / 5000:.4f})")

nondef2 = [n for n in hit2 if not n.startswith("c7")]
check("b Kriterium: beta^2 ohne Einsetzen (b2 ohne c7, oder b3, oder b4)", bool(nondef2) or bool(hit3) or bool(hit4),
      f"b2 ohne c7: {len(nondef2)}, b3: {len(hit3)}, b4: {len(hit4)}")

print("\n=== Zusatz d: Folgen der Form c7 ===")
print("C = 0: Omega_M = beta^2 zu jeder Zeit, a ~ t^(2/3), q = 1/2, H t = 2/3 (keine Beschleunigung).")
print("C > 0: Omega_M(t) = beta^2 x(t) < beta^2; beta^2 nur als Grenzwert x -> 1 (fruehe Zeit).")
for xv in ["0.9", "2/3", "0.5", "0.301846558334633"]:
    xx = mp.mpf(eval(xv)) if "/" in xv else mp.mpf(xv)
    print(f"   x = {mp.nstr(xx, 6)}: Omega_M = {mp.nstr(B2 * xx, 8)}, q = {mp.nstr(1.5 * xx - 1, 6)}")
print(f"\nBilanz: {res['PASS']} PASS, {res['FAIL']} FAIL")
