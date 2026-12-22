"""k902: Test H627 -- Wand u^2 = 0 mit Waermestrom (zwei Temperaturen): beta^2 oder beta?
Vorab-Notiz: Vorab_H627_Wand_Waermestrom.md (Commit f30b165). Aufruf: python k902_test_h627.py > k902_out.txt
"""
import random

import mpmath as mp
import sympy as sp

mp.mp.dps = 30
res = {"PASS": 0, "FAIL": 0}
NMAX = 500  # Abbruch der Spinsummen; groesstes theta ~ 2,16, Glieder dann < exp(-0,34 n)


def check(name, ok, info=""):
    res["PASS" if ok else "FAIL"] += 1
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {info}".rstrip())


def fm(x, n=15):
    return mp.nstr(x, n, strip_zeros=False)


def short(x):
    return mp.nstr(x, 6)


# ---------------- Zaehlungen wie in H626 (k901) ----------------
AREAS = [mp.sqrt(mp.mpf(n) / 2 * (mp.mpf(n) / 2 + 1)) for n in range(1, NMAX + 1)]
STATES = {"T": [(2, AREAS[0])],
          "M": [(2, a) for a in AREAS],
          "P": [(n + 1, AREAS[n - 1]) for n in range(1, NMAX + 1)],
          "W": [(2, mp.mpf(k) / 2) for k in range(1, NMAX + 1)]}


def terms(X, g, theta):
    return [(w * mp.exp(-2 * mp.pi * g * a / theta), a) for w, a in STATES[X]]


def Z(X, g, theta=1):
    return mp.fsum(t for t, a in terms(X, g, theta))


gam = {"T": mp.log(2) / (mp.pi * mp.sqrt(3))}
gam["M"] = mp.findroot(lambda g: Z("M", g) - 1, mp.mpf("0.2375"))
gam["P"] = mp.findroot(lambda g: Z("P", g) - 1, mp.mpf("0.274"))
gam["W"] = mp.log(3) / mp.pi
gL = gam["M"] / gam["T"]
beta = mp.sqrt((gL - 1) / (gL + 1))
B2 = beta**2
eta = mp.atanh(beta)


def Zt(X, theta):
    return Z(X, gam[X], theta)


def amean(X, theta):
    tt = terms(X, gam[X], theta)
    return mp.fsum(t * a for t, a in tt) / mp.fsum(t for t, a in tt)


print("=== Bestandszahlen ===")
for X in "TMPW":
    print(f"gamma_{X} = {fm(gam[X])}")
print(f"gamma_L = {fm(gL)}")
print(f"beta_sym = {fm(beta)}")
print(f"beta^2 = {fm(B2)}")
print(f"eta = {fm(eta)}")

T25 = mp.mpf(10) ** -25
print("\n=== Teil a (Aufbau, nicht blind) ===")
check("beta Soll 0,549405640974529", abs(beta - mp.mpf("0.549405640974529")) < 1e-15)
check("beta^2 Soll 0,301846558334633", abs(B2 - mp.mpf("0.301846558334633")) < 1e-15)


def q(n, r):
    return (r**n - 1) / (r**n + 1)


# a1 exakt: b = tanh eta, gamma_L = (1+b^2)/(1-b^2), e^(2 eta) = (1+b)/(1-b)
b = sp.symbols("b", positive=True)
sgL = (1 + b**2) / (1 - b**2)
se2 = (1 + b) / (1 - b)
r1 = sp.simplify((sgL - 1) / (sgL + 1) - b**2)
r2 = sp.simplify((se2 - 1) / (se2 + 1) - b)
r3 = sp.simplify((sp.sqrt(se2) ** 2 - 1) / (sp.sqrt(se2) ** 2 + 1) - b)
check("a1 exakt (sympy): q1(gamma_L) - beta^2 = 0", r1 == 0, f"Rest {r1}")
check("a1 exakt (sympy): q1(e^(2 eta)) - beta = 0", r2 == 0, f"Rest {r2}")
check("a1 exakt (sympy): q2(e^eta) - beta = 0", r3 == 0, f"Rest {r3}")
r4 = sp.simplify((se2 + 1 / se2) / 2 - sgL)  # cosh 2 eta, mit e^(2 eta) = (1+b)/(1-b)
check("a1 exakt (sympy): cosh 2 eta = (e^(2 eta) + e^(-2 eta))/2 = (1+b^2)/(1-b^2)", r4 == 0, f"Rest {r4}")
for name, v, t in (("q1(gamma_L) = beta^2", q(1, gL), B2), ("q1(e^(2 eta)) = beta", q(1, mp.exp(2 * eta)), beta),
                   ("q2(e^eta) = beta", q(2, mp.exp(eta)), beta), ("gamma_L = cosh 2 eta", mp.cosh(2 * eta), gL)):
    check(f"a1 numerisch: {name}", abs(v - t) < T25, f"Rest {mp.nstr(v - t, 3)}")

# a2: M-Register (unten p+, oben p-), T-Register umgekehrt (L4)
pp, pm = 1 / (1 + b**2), b**2 / (1 + b**2)
net = sp.simplify(pp**2 - pm**2 - (1 - b**2) / (1 + b**2))
net2 = sp.simplify(pp**2 - pm**2 - 1 / sgL)
back = sp.simplify(pm**2 / pp**2 - b**4)
check("a2 exakt (sympy): p+ + p- = 1", sp.simplify(pp + pm - 1) == 0)
check("a2 exakt (sympy): p+^2 - p-^2 = (1-beta^2)/(1+beta^2)", net == 0, f"Rest {net}")
check("a2 exakt (sympy): p+^2 - p-^2 = 1/gamma_L", net2 == 0, f"Rest {net2}")
check("a2 exakt (sympy): Rueckweg/Hinweg = p-^2/p+^2 = beta^4", back == 0, f"Rest {back}")
npp, npm = 1 / (1 + B2), B2 / (1 + B2)
netv, backv = npp**2 - npm**2, npm**2 / npp**2
check("a2 numerisch: Netto = 1/gamma_L", abs(netv - 1 / gL) < T25, f"Rest {mp.nstr(netv - 1 / gL, 3)}")
check("a2 numerisch: Rueckweg/Hinweg = beta^4", abs(backv - B2**2) < T25)
print(f"a2 Netto = {fm(netv)}")
print(f"a2 Rueckweg/Hinweg = {fm(backv)}")

# a3
S_H626 = {"T": mp.log(2), "M": mp.mpf("1.96385499609293"), "P": mp.mpf("2.51459390180837"), "W": mp.mpf(3) / 2 * mp.log(3)}
sX = {}
for X in "TMPW":
    z1 = Zt(X, 1)
    der = -mp.diff(lambda u: mp.log(Z(X, gam[X], 1 / u)), 1)
    tt = terms(X, gam[X], 1)
    ent = -mp.fsum(t * mp.log(t / w) for (t, a), (w, a2) in zip(tt, STATES[X]))
    sX[X] = der
    print(f"Z_{X}(1) = {fm(z1)}")
    print(f"s_{X} = {fm(der)}")
    check(f"a3 Z_{X}(1) = 1", abs(z1 - 1) < T25, f"Rest {mp.nstr(z1 - 1, 3)}")
    check(f"a3 -dlnZ/d(1/theta) = Entropie je Flaeche ({X})", abs(der - ent) < T25, f"Rest {mp.nstr(der - ent, 3)}")
    # Sollwerte aus H626 sind fuer M und P nur auf 15 Stellen notiert
    tol_s = T25 if X in "TW" else mp.mpf("1e-14")
    check(f"a3 s_{X} = s_{X} aus H626", abs(der - S_H626[X]) < tol_s, f"Rest {mp.nstr(der - S_H626[X], 3)}")

# a3 Kontrolle geschlossene Formen T, W
for th in (mp.mpf(1), gL, mp.exp(eta)):
    x = mp.mpf(3) ** (-1 / th)
    check(f"Kontrolle W geschlossen, theta = {short(th)}",
          abs(Zt("W", th) - 2 * x / (1 - x)) < T25 and abs(amean("W", th) - 1 / (2 * (1 - x))) < T25)

# a4
r_L1 = gL                        # T_M / T_T (L1)
r_L2 = gam["T"] / gam["M"]       # T_M / T_T (L2: T_X ~ 1/gamma_X)
print(f"a4 T_M/T_T nach L1 = {fm(r_L1)}  (warm: M)")
print(f"a4 T_M/T_T nach L2 = {fm(r_L2)}  (warm: T)")
check("a4 L1 und L2 geben fuer (M, T) entgegengesetzte Stromrichtung", r_L1 > 1 and r_L2 < 1)

# ---------------- Familien ----------------
R = [("gamma_L", gL), ("gP/gT", gam["P"] / gam["T"]), ("gP/gM", gam["P"] / gam["M"]), ("gW/gT", gam["W"] / gam["T"]),
     ("gW/gM", gam["W"] / gam["M"]), ("gW/gP", gam["W"] / gam["P"]), ("cosh eta", mp.cosh(eta)), ("e^eta", mp.exp(eta)),
     ("e^2eta", mp.exp(2 * eta)), ("sqrt3", mp.sqrt(3)), ("3", mp.mpf(3))]
assert all(v > 1 for n, v in R)
MARKED = {("q1", "gamma_L"), ("q1", "e^2eta"), ("q2", "e^eta")}

b1 = []
for rn, r in R:
    forms = [("q1", q(1, r)), ("q2", q(2, r)), ("q3", q(3, r)), ("q4", q(4, r)), ("Carnot", 1 - 1 / r),
             ("CA", 1 - 1 / mp.sqrt(r)), ("Sdot", (r - 1) ** 2 / r)]
    b1 += [(f"{fn}({rn})", v, (fn, rn) in MARKED) for fn, v in forms]

b2 = []
for rn, r in R:
    for n in (2, 4):
        Tw = ((r**n + 1) / 2) ** (mp.mpf(1) / n)
        b2 += [(f"w{n}({rn})", (Tw - 1) / (r - 1), False), (f"Tw{n}/Th({rn})", Tw / r, False),
               (f"1-Tc/Tw{n}({rn})", 1 - 1 / Tw, False)]

RB3 = [x for x in R if x[0] in ("gamma_L", "gP/gT", "gP/gM", "cosh eta", "e^eta")]
a1X = {X: amean(X, 1) for X in "MPW"}
b3 = []
for X in "MPW":
    for rn, r in RB3:
        ar = amean(X, r)
        hi, lo = amean(X, mp.sqrt(r)), amean(X, 1 / mp.sqrt(r))
        zr = Zt(X, r)
        b3 += [(f"{X}: Q({rn})", (ar - a1X[X]) / (ar + a1X[X]), False), (f"{X}: Qs({rn})", (hi - lo) / (hi + lo), False),
               (f"{X}: 1-a(1)/a(r) ({rn})", 1 - a1X[X] / ar, False), (f"{X}: lnZ({rn})", mp.log(zr), False),
               (f"{X}: 1-1/Z({rn})", 1 - 1 / zr, False)]
assert len(b1) == 77 and len(b2) == 66 and len(b3) == 75

KS = [("cosh eta", mp.cosh(eta)), ("gamma_L", gL), ("e^eta", mp.exp(eta))]
KS = KS + [("1/(" + n + ")", 1 / v) for n, v in KS]
base = [(f, n, v) for f, fam in (("b1", b1), ("b2", b2), ("b3", b3)) for n, v, i in fam if not i]
b4 = [(f"[{f}] {n} * {kn}", v * kv, False) for f, n, v in base for kn, kv in KS]

fams = {"b1": b1, "b2": b2, "b3": b3, "b4": b4}
TARGETS = [("beta^2", "B2", B2, (0.2, 0.4)), ("beta", "B", beta, (0.45, 0.65))]
TOL = mp.mpf("5e-4")
EXACT = mp.mpf(10) ** -20

for f, fam in fams.items():
    if f != "b4":
        print(f"\n=== {f}: {len(fam)} Werte (Wert, Abstand zu beta^2, Abstand zu beta) ===")
        for n, v, i in fam:
            mark = "".join(f"  TREFFER {tn}" for tn, _, t, _ in TARGETS if abs(v - t) <= TOL) + ("  (Identitaet, vorab markiert)" if i else "")
            print(f"  {n:30s} {fm(v)}  {short(abs(v - B2)):>12s} {short(abs(v - beta)):>12s}{mark}")

extra_id, qual, hits_all = [], [], {}
for f, fam in fams.items():
    for tn, tk, t, (lo_, hi_) in TARGETS:
        print(f"\n--- Familie {f}, Ziel {tn} ({len(fam)} Werte) ---")
        rows = []
        for n, v, i in fam:
            auto = abs(v - t) < EXACT
            if auto and not i:
                extra_id.append((f, tn, n, v - t))
            rows.append((n, v, i or auto, abs(v - t) <= TOL))
        hits = [r for r in rows if r[3]]
        nonid_hits = [r for r in hits if not r[2]]
        # Identitaeten (vorab markiert, gleich fuer welches Ziel) zaehlen nicht als Nicht-Identitaets-Werte
        nonid = sorted((r for r in rows if not r[2]), key=lambda r: abs(r[1] - t))
        rng = random.Random(627)
        vals = sorted(float(r[1]) for r in nonid)
        targets = [rng.uniform(lo_, hi_) for _ in range(20000)]
        cnt = sum(1 for z in targets if any(abs(v - z) <= 5e-4 for v in vals))
        share = cnt / 20000
        if nonid_hits and share < 0.01:
            qual.append((f, tn))
        hits_all[(f, tn)] = nonid_hits
        print(f"{f}_{tk} Trefferzahl = {len(hits)}")
        print(f"{f}_{tk} Treffer ohne Identitaet = {len(nonid_hits)}")
        for n, v, ident, _ in hits:
            print(f"   Treffer: {n} = {fm(v)}  Abstand {short(abs(v - t))}  Identitaet: {'ja' if ident else 'nein'}")
        print(f"{f}_{tk} naechster Wert ohne Identitaet = {fm(nonid[0][1])}  ({nonid[0][0]}), Abstand {short(abs(nonid[0][1] - t))}")
        print(f"{f}_{tk} fuenf naechste Werte ohne Identitaet:")
        for n, v, _, hit in nonid[:5]:
            print(f"   {n} = {fm(v)}  Abstand {short(abs(v - t))}{'  TREFFER' if hit else ''}")
        print(f"{f}_{tk} naechste Nicht-Treffer:")
        for n, v, _, _ in [r for r in nonid if not r[3]][:2]:
            print(f"   {n} = {fm(v)}  Abstand {short(abs(v - t))}")
        print(f"{f}_{tk} Zufallsanteil = {share:.5f}  ({cnt} von 20000, {len(vals)} Werte ohne Identitaet)")

print("\n=== Identitaeten auf 1e-20, die nicht vorab markiert sind ===")
print(f"Anzahl = {len(extra_id)}")
for f, tn, n, diff in extra_id:
    print(f"  {f} Ziel {tn}: {n}, Rest {mp.nstr(diff, 3)}")

print("\n=== Zusatz d (nicht im Urteil) ===")
print("Warme Seite je Lesart:")
print("  L1 (v470): T_M = gamma_L T_T, T_P = gamma_L T_M  -> P waermer als M, M waermer als T")
print("  L2 (ein Flaechenquant, T_X ~ 1/gamma_X): " + " > ".join(sorted("TMPW", key=lambda X: gam[X])))
print("  L3 (Frame-Faktoren): nur das Verhaeltnis r > 1 ist gesetzt, welche Seite warm ist, legt die Vorab-Notiz nicht fest")
print("  L4 (Theta_T = -Theta_M): T besetzt invertiert; netto fliesst Anregung von T nach M (a2)")
print("  L0 (r10.2): r = 1, keine warme Seite")
print("Werte bei r = 1 (L0):")
one = mp.mpf(1)
for fn, v in (("q1", q(1, one)), ("q2", q(2, one)), ("q3", q(3, one)), ("q4", q(4, one)), ("Carnot", 0 * one), ("CA", 0 * one), ("Sdot", 0 * one)):
    print(f"  {fn} = {mp.nstr(v, 6)}")
rr = 1 + mp.mpf("1e-12")
for n in (2, 4):
    Tw = ((rr**n + 1) / 2) ** (one / n)
    Tw1 = one
    print(f"  w{n} = 0/0 bei r = 1, Grenzwert r -> 1 numerisch (r = 1+1e-12): {mp.nstr((Tw - 1) / (rr - 1), 9)}")
    print(f"  Tw{n}/Th = {mp.nstr(Tw1, 6)},  1-Tc/Tw{n} = {mp.nstr(1 - 1 / Tw1, 6)}")
for X in "MPW":
    ar, zr = amean(X, 1), Zt(X, 1)
    print(f"  {X}: Q = {mp.nstr((ar - a1X[X]) / (ar + a1X[X]), 3)}, Qs = 0, 1-a(1)/a(r) = {mp.nstr(1 - a1X[X] / ar, 3)}, "
          f"lnZ = {mp.nstr(mp.log(zr), 3)}, 1-1/Z = {mp.nstr(1 - 1 / zr, 3)}")

print("\n=== Vergleichswerte (Gegenprobe k902b) ===")
VAL = {(f, n): v for f, fam in fams.items() for n, v, i in fam}
PICK = [("b1", "q1(gamma_L)"), ("b1", "q1(e^2eta)"), ("b1", "q2(e^eta)"), ("b1", "q1(e^eta)"), ("b1", "q2(gamma_L)"),
        ("b1", "Sdot(sqrt3)"), ("b1", "Carnot(gP/gT)"), ("b2", "1-Tc/Tw2(sqrt3)"), ("b2", "w2(gW/gM)"), ("b2", "1-Tc/Tw2(e^eta)"),
        ("b2", "1-Tc/Tw2(3)"), ("b2", "w4(gP/gM)"), ("b2", "w4(cosh eta)"),
        ("b3", "M: 1-a(1)/a(r) (e^eta)"), ("b3", "M: 1-a(1)/a(r) (gamma_L)"), ("b3", "P: 1-1/Z(gP/gM)"), ("b3", "P: Q(gP/gT)"),
        ("b3", "M: 1-1/Z(cosh eta)"), ("b3", "W: 1-1/Z(e^eta)"), ("b3", "W: 1-1/Z(gamma_L)"), ("b3", "M: 1-1/Z(gamma_L)"),
        ("b3", "P: Qs(gamma_L)"), ("b3", "W: Qs(gP/gT)"), ("b3", "M: lnZ(gP/gM)"), ("b3", "P: lnZ(cosh eta)"), ("b3", "W: Q(cosh eta)"),
        ("b4", "[b3] M: 1-1/Z(gamma_L) * 1/(cosh eta)"), ("b4", "[b2] w2(sqrt3) * 1/(gamma_L)")]
for k, key in enumerate(PICK, 1):
    print(f"V{k:02d} = {fm(VAL[key])}   # {key[0]} {key[1]}")

print("\n=== Kriterium b (Wortlaut) ===")
check("b: ein Nicht-Identitaets-Wert trifft beta^2 oder beta UND Zufallsanteil der Familie fuer dieses Ziel < 1 %", bool(qual),
      f"qualifizierende (Familie, Ziel): {qual}; Nicht-Identitaets-Treffer: "
      + str({f"{f}/{t}": len(v) for (f, t), v in hits_all.items()}))
print(f"\nPASS: {res['PASS']}, FAIL: {res['FAIL']}")
