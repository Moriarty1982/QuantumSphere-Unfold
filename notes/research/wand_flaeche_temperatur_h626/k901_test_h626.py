"""k901: Test H626 -- Wand u^2 = 0 mit Flaeche und Unruh-Temperatur: Nettozaehlung beta^2?
Vorab-Notiz: Vorab_H626_Wand_Flaeche_Temperatur.md. Aufruf: python k901_test_h626.py > k901_out.txt
"""
import itertools
import random

import mpmath as mp
import sympy as sp

mp.mp.dps = 30
res = {"PASS": 0, "FAIL": 0}
NMAX = 400  # Abbruch der Spinsummen; Glieder ~ exp(-0,75 n), Rest weit unter 1e-100


def check(name, ok, info=""):
    res["PASS" if ok else "FAIL"] += 1
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {info}")


def fm(x, n=15):
    return mp.nstr(x, n, strip_zeros=False)


def area(n):  # Casimir-Flaeche sqrt(j(j+1)), j = n/2
    return mp.sqrt(mp.mpf(n) / 2 * (mp.mpf(n) / 2 + 1))


AREAS = [area(n) for n in range(1, NMAX + 1)]
WT = {"M": lambda n: 2, "P": lambda n: n + 1}


def Z(X, g):
    return mp.fsum(WT[X](n) * mp.exp(-2 * mp.pi * g * AREAS[n - 1]) for n in range(1, NMAX + 1))


gam = {"T": mp.log(2) / (mp.pi * mp.sqrt(3))}
gam["M"] = mp.findroot(lambda g: Z("M", g) - 1, mp.mpf("0.2375"))
gam["P"] = mp.findroot(lambda g: Z("P", g) - 1, mp.mpf("0.274"))
gam["W"] = mp.log(3) / mp.pi
gL = gam["M"] / gam["T"]
beta = mp.sqrt((gL - 1) / (gL + 1))
B2 = beta**2
eta = mp.atanh(beta)
d = mp.log(3) / 2

# Verteilungen: Liste (p, g, a) je Zaehlung; W bis k = NMAX
dist = {"T": [(2 * mp.exp(-2 * mp.pi * gam["T"] * mp.sqrt(3) / 2), 2, mp.sqrt(3) / 2)],
        "W": [(2 * mp.mpf(3) ** (-k), 2, mp.mpf(k) / 2) for k in range(1, NMAX + 1)]}
for X in ("M", "P"):
    dist[X] = [(WT[X](n) * mp.exp(-2 * mp.pi * gam[X] * AREAS[n - 1]), WT[X](n), AREAS[n - 1]) for n in range(1, NMAX + 1)]
norm = {X: mp.fsum(p for p, g, a in dist[X]) for X in dist}
amean = {X: mp.fsum(p * a for p, g, a in dist[X]) for X in dist}
s = {X: -mp.fsum(p * mp.log(p / g) for p, g, a in dist[X]) for X in dist}
sig = {X: 2 * mp.pi * gam[X] for X in dist}

print("=== Bestandszahlen ===")
for X in "TMPW":
    print(f"gamma_{X} = {fm(gam[X])}")
print(f"gamma_L = {fm(gL)}")
print(f"beta_sym = {fm(beta)}")
print(f"beta^2 = {fm(B2)}")
print(f"eta = {fm(eta)}")
print(f"d = {fm(d)}")
for X in "TMPW":
    print(f"s_{X} = {fm(s[X])}")
for X in "TMPW":
    print(f"<a>_{X} = {fm(amean[X])}")

print("\n=== Teil a (Aufbau, nicht blind) ===")
T25 = mp.mpf(10) ** -25
check("gamma_M Soll 0,237532957965921", abs(gam["M"] - mp.mpf("0.237532957965921")) < 1e-15)
check("gamma_P Soll 0,274066858232830", abs(gam["P"] - mp.mpf("0.274066858232830")) < 1e-15)
check("beta Soll 0,549405640974529", abs(beta - mp.mpf("0.549405640974529")) < 1e-15)
for X in "TMPW":
    check(f"a Summe p = 1 ({X})", abs(norm[X] - 1) < T25, f"Rest {mp.nstr(norm[X] - 1, 3)}")
for X in "TMPW":
    r = s[X] - 2 * mp.pi * gam[X] * amean[X]
    check(f"a s_X = 2 pi gamma_X <a>_X ({X})", abs(r) < T25, f"Rest {mp.nstr(r, 3)}")
check("a s_T = ln 2", abs(s["T"] - mp.log(2)) < T25)
k = sp.symbols("k", integer=True, positive=True)
pk = 2 * sp.Rational(1, 3) ** k
S1 = sp.summation(pk, (k, 1, sp.oo))
Sk = sp.summation(pk * k, (k, 1, sp.oo))
# -sum p ln(p/g) mit ln(p_k/2) = -k ln 3
SW = sp.log(3) * Sk
check("a W exakt (sympy): Summe p = 1", sp.simplify(S1 - 1) == 0, f"= {S1}")
check("a W exakt (sympy): <k> = 3/2", sp.simplify(Sk - sp.Rational(3, 2)) == 0, f"= {Sk}")
check("a W exakt (sympy): s_W = (3/2) ln 3", sp.simplify(SW - sp.Rational(3, 2) * sp.log(3)) == 0, f"= {SW}")
check("a W numerisch: s_W = (3/2) ln 3", abs(s["W"] - mp.mpf(3) / 2 * mp.log(3)) < T25)
for X in "TMPW":
    for ref in "MT":
        check(f"a einseitiger Entropiefaktor c_{X} = sigma_{X}/sigma_{ref} = gamma_{X}/gamma_{ref}",
              abs(sig[X] / sig[ref] - gam[X] / gam[ref]) < T25)
check("a (sigma_M - sigma_T)/(sigma_M + sigma_T) = beta^2", abs((sig["M"] - sig["T"]) / (sig["M"] + sig["T"]) - B2) < T25)

TOL = mp.mpf("5e-4")

# ---------------- Familien: (Name, Wert, Identitaet laut Vorab-Notiz) ----------------
sM, sT = sig["M"], sig["T"]
num = [("sM+sT", sM + sT), ("sM-sT", sM - sT), ("sM", sM), ("sT", sT)]
den = [("sM", sM), ("sT", sT), ("sM+sT", sM + sT), ("sqrt(sM sT)", mp.sqrt(sM * sT)), ("(sM+sT)/2", (sM + sT) / 2)]
b1 = [(f"({nn})/({dn})", nv / dv, nn == "sM-sT" and dn == "sM+sT") for nn, nv in num for dn, dv in den]

b2 = []
amean_list = dict(amean)
for lab, lst in (("s", s), ("a", amean_list)):
    for X, Y in itertools.combinations("MTPW", 2):
        hi, lo = (X, Y) if lst[X] >= lst[Y] else (Y, X)
        h, l = lst[hi], lst[lo]
        H, L = f"{lab}_{hi}", f"{lab}_{lo}"
        b2 += [(f"({H}-{L})/({H}+{L})", (h - l) / (h + l), False), (f"1-{L}/{H}", 1 - l / h, False),
               (f"{L}/{H}", l / h, False), (f"{L}/({H}+{L})", l / (h + l), False)]


def hb(x):
    q = 1 / (1 + mp.exp(x))
    return -q * mp.log(q) - (1 - q) * mp.log(1 - q)


XS = [("d", d), ("2d", 2 * d), ("pi d", mp.pi * d), ("2pi d", 2 * mp.pi * d), ("eta", eta), ("2eta", 2 * eta),
      ("pi eta", mp.pi * eta), ("2pi eta", 2 * mp.pi * eta), ("ln gL", mp.log(gL))]
b3 = []
for xn, x in XS:
    b3 += [(f"tanh(x/2), x={xn}", mp.tanh(x / 2), xn == "ln gL"), (f"tanh^2(x/2), x={xn}", mp.tanh(x / 2) ** 2, xn == "2eta"),
           (f"1/(1+e^x), x={xn}", 1 / (1 + mp.exp(x)), False), (f"h(x)/ln2, x={xn}", hb(x) / mp.log(2), False),
           (f"1-h(x)/ln2, x={xn}", 1 - hb(x) / mp.log(2), False)]
n_thermal = len(b3)
KT = [("cosh eta", mp.cosh(eta)), ("e^eta", mp.exp(eta)), ("e^2eta", mp.exp(2 * eta)), ("sqrt3", mp.sqrt(3)), ("3", mp.mpf(3)),
      ("cosh d", mp.cosh(d)), ("cosh 2d", mp.cosh(2 * d))]
for kn, kv in KT:
    b3 += [(f"1-1/k, k={kn}", 1 - 1 / kv, False), (f"1-1/sqrt(k), k={kn}", 1 - 1 / mp.sqrt(kv), False),
           (f"(k-1)/(k+1), k={kn}", (kv - 1) / (kv + 1), False)]

assert len(b1) == 20 and len(b2) == 48 and n_thermal == 45 and len(b3) == 66

KS = [("cosh eta", mp.cosh(eta)), ("gamma_L", gL), ("e^eta", mp.exp(eta)), ("1/cosh eta", 1 / mp.cosh(eta)),
      ("1/gamma_L", 1 / gL), ("e^-eta", mp.exp(-eta))]


def is_id(v):
    return abs(v - B2) < mp.mpf(10) ** -20


base = [(f, n, v) for f, fam in (("b1", b1), ("b2", b2), ("b3", b3)) for n, v, i in fam if not (i or is_id(v))]
b4 = [(f"[{f}] {n} * {kn}", v * kv, False) for f, n, v in base for kn, kv in KS]

fams = {"b1": b1, "b2": b2, "b3": b3, "b4": b4}
extra_id, qual, summary = [], [], {}
for f, fam in fams.items():
    print(f"\n=== {f}: {len(fam)} Werte ===")
    rows = []
    for n, v, i in fam:
        auto = is_id(v)
        if auto and not i:
            extra_id.append((f, n))
        ident = i or auto
        hit = abs(v - B2) <= TOL
        rows.append((n, v, ident, hit))
        if f != "b4":
            mark = ("TREFFER" if hit else "") + (" (Identitaet)" if ident else "")
            print(f"  {n:34s} {fm(v)}   Abstand {mp.nstr(abs(v - B2), 6):>12s}  {mark}")
    hits = [r for r in rows if r[3]]
    nonid_hits = [r for r in hits if not r[2]]
    nonid = sorted((r for r in rows if not r[2]), key=lambda r: abs(r[1] - B2))
    random.seed(626)
    vals = sorted(float(r[1]) for r in rows if not r[2])
    targets = [random.uniform(0.2, 0.4) for _ in range(20000)]
    cnt = sum(1 for z in targets if any(abs(v - z) <= 5e-4 for v in vals))
    share = cnt / 20000
    summary[f] = (len(hits), len(nonid_hits), nonid[0], share)
    if nonid_hits and share < 0.01:
        qual.append(f)
    print(f"{f} Trefferzahl = {len(hits)}")
    print(f"{f} Treffer ohne Identitaet = {len(nonid_hits)}")
    for n, v, ident, _ in hits:
        print(f"   Treffer: {n} = {fm(v)}  Abstand {mp.nstr(abs(v - B2), 6)}  Identitaet: {'ja' if ident else 'nein'}")
    print(f"{f} naechster Wert ohne Identitaet = {fm(nonid[0][1])}  ({nonid[0][0]}), Abstand {mp.nstr(abs(nonid[0][1] - B2), 6)}")
    print(f"{f} fuenf naechste Werte ohne Identitaet:")
    for n, v, _, hit in nonid[:5]:
        print(f"   {n} = {fm(v)}  Abstand {mp.nstr(abs(v - B2), 6)}{'  TREFFER' if hit else ''}")
    print(f"{f} naechste Nicht-Treffer:")
    for n, v, _, _ in [r for r in nonid if not r[3]][:3]:
        print(f"   {n} = {fm(v)}  Abstand {mp.nstr(abs(v - B2), 6)}")
    print(f"{f} Zufallsanteil = {share:.5f}  ({cnt} von 20000, {len(vals)} Werte ohne Identitaet)")

print(f"\nZusaetzliche (nicht vorab markierte) Identitaeten auf 1e-20: {len(extra_id)} {extra_id}")
print()
tot = sum(summary[f][1] for f in summary)
check("b: mindestens ein Nicht-Identitaets-Treffer (in einer Familie mit Zufallsanteil < 1 %)", bool(qual),
      f"Nicht-Identitaets-Treffer gesamt {tot}; qualifizierende Familien: {qual}")
print(f"\nPASS: {res['PASS']}  FAIL: {res['FAIL']}")
