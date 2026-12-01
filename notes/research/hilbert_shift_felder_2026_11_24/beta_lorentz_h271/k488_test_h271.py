"""k488 (Test H271): Fehlerkorridor von beta_sym und beta_sym als Lorentz-Bild von 1/2.
Vorab: Vorab_H271_Beta_sym_Lorentz.md (Commit 66be8de). Aufruf ohne Argumente; Ausgabe nach stdout (k488_out.txt)."""
import math
import itertools
import mpmath as mp

mp.mp.dps = 30
MZ, SMZ = mp.mpf("91.1880"), mp.mpf("0.0020")
MW, SMW = mp.mpf("80.3625"), mp.mpf("0.0077")  # PDG 2026 wie k358
PHI = mp.mpf("0.0395773")
STEP = mp.mpf("5.74e-5")


def gl(b):
    return (1 + b**2) / (1 - b**2)


def mw(b):
    g = gl(b)
    return MZ * g / mp.sqrt(1 + g**2)


def dmw_dmz(b):
    g = gl(b)
    return g / mp.sqrt(1 + g**2)


# Zaehlpostulat r67
def zaehl(g):
    return mp.nsum(lambda k: 2 ** (1 - g * mp.sqrt(k * (k + 2) / 3)), [1, mp.inf]) - 1


GL = mp.findroot(zaehl, 1.8647)
BSYM = mp.sqrt((GL - 1) / (GL + 1))
lo = mp.findroot(lambda b: mw(b) - (MW - 2 * SMW), 0.549)
hi = mp.findroot(lambda b: mw(b) - (MW + 2 * SMW), 0.549)
lo1 = mp.findroot(lambda b: mw(b) - (MW - SMW), 0.549)
hi1 = mp.findroot(lambda b: mw(b) - (MW + SMW), 0.549)
W = hi - lo
print("H271 (k488)  Fehlerkorridor von beta_sym, Lorentz-Lesarten von 1/2")
print(f"gamma_L = {mp.nstr(GL, 14)}  beta_sym = {mp.nstr(BSYM, 14)}")
print(f"Kontrolle gamma_L = (1+b^2)/(1-b^2): {mp.nstr(gl(BSYM), 14)}")
print(f"m_W-Fenster (PDG 2026 80.3625 +- 0.0077): 1sigma beta in [{mp.nstr(lo1, 9)}; {mp.nstr(hi1, 9)}], 2sigma [{mp.nstr(lo, 9)}; {mp.nstr(hi, 9)}], Breite w = {mp.nstr(W, 6)}")
print(f"relativ: 2sigma-Fenster = beta_sym {mp.nstr((lo / BSYM - 1) * 100, 4)} % / +{mp.nstr((hi / BSYM - 1) * 100, 4)} %")
print()


def row(name, b, note=""):
    b = mp.mpf(b)
    m = mw(b)
    s = mp.sqrt(SMW**2 + (dmw_dmz(b) * SMZ) ** 2)
    z = (m - MW) / s
    in1 = lo1 <= b <= hi1
    in2 = lo <= b <= hi
    print(f"{name:34s} beta = {mp.nstr(b, 12):>16s}  m_W = {mp.nstr(m, 9):>11s}  z = {mp.nstr(z, 3):>6s}  1s:{'ja ' if in1 else 'nein'} 2s:{'ja ' if in2 else 'nein'}  Schritte {mp.nstr((b - BSYM) / STEP, 4):>8s}  {note}")
    return b, m, z, in2


print("A1 / B: Kandidaten")
res = {}
res["Zaehlpostulat"] = row("beta_sym (Zaehlpostulat r67)", BSYM)
res["2^(1-gL)"] = row("2^(1-gamma_L)", 2 ** (1 - GL), "nachtraeglich k396")
F1 = mp.findroot(lambda b: b - 2 ** (1 - gl(b)), 0.5493)
res["F1"] = row("F1 b = 2^(1-gamma(b))", F1)
F3 = mp.findroot(lambda b: b - (1 - b**2) / (1 + b**2), 0.6)
res["F3"] = row("F3 b = 1/gamma(b+b)", F3, f"= sqrt(2)-1? {mp.nstr(F3 - (mp.sqrt(2) - 1), 3)}")
half = mp.mpf(1) / 2
res["L1"] = row("L1 artanh(1/2) = ln3/2", mp.atanh(half), "NICHT BLIND")
res["L2"] = row("L2 tanh(1/2)", mp.tanh(half))
res["L3"] = row("L3 1/2 (+) 1/2 = 4/5", mp.mpf(4) / 5)
res["L4"] = row("L4 tanh(artanh(1/2)/2)", mp.tanh(mp.atanh(half) / 2))
res["L5a"] = row("L5 gamma(1/2) = 2/sqrt3", 2 / mp.sqrt(3))
res["L5b"] = row("L5 1/gamma(1/2) = sqrt3/2", mp.sqrt(3) / 2)
res["L6"] = row("L6 sqrt((2-1)/(2+1)) = 1/sqrt3", 1 / mp.sqrt(3))
res["L7a"] = row("L7 Doppler(1/2) = sqrt3", mp.sqrt(3))
res["L7b"] = row("L7 1/Doppler(1/2) = 1/sqrt3", 1 / mp.sqrt(3))
res["L8"] = row("L8 arctan(1/2)", mp.atan(half))
for sg in (1, -1):
    res[f"V1{sg}"] = row(f"V1 tanh(artanh(1/2) {'+' if sg > 0 else '-'} phi)", mp.tanh(mp.atanh(half) + sg * PHI))
    res[f"V2{sg}"] = row(f"V2 (1/2 {'+' if sg > 0 else '-'} phi)/(1 {'+' if sg > 0 else '-'} phi/2)", (half + sg * PHI) / (1 + sg * PHI / 2))
for e in (1, -1):
    res[f"V3{e}"] = row(f"V3 tanh(artanh(1/2) gamma_L^{e})", mp.tanh(mp.atanh(half) * GL**e))
print()
print("Frame-Liste Fr (Bild von 1/2 je Frame):")
print("  R  (Ruheframe): 1/2 direkt -> m_W", mp.nstr(mw(half), 8), "GeV")
print("  M  (Materie-Frame, Rapiditaet <-> Geschwindigkeit wie Maske H45): artanh(1/2) =", mp.nstr(mp.atanh(half), 12), "(= L1); Gegenrichtung tanh(1/2) =", mp.nstr(mp.tanh(half), 12), "(= L2)")
print("  T  (Dual-Frame, z -> iz, Rapiditaet <-> Winkel): arctan(1/2) =", mp.nstr(mp.atan(half), 12), "(= L8); tan(1/2) =", mp.nstr(mp.tan(half), 12))
print("  P  (Lichtpunkt, v = 1): artanh(1) divergent, kein endliches Bild")
print("  Zeitumkehr z -> conj(z): reelle Werte unveraendert (1/2)")
print()
print("Konsistenz L1 gegen Zaehlpostulat:")
d = mp.atanh(half) - BSYM
print(f"  ln3/2 - beta_sym = {mp.nstr(d, 6)} (relativ {mp.nstr(d / BSYM, 4)}), Delta m_W = {mp.nstr((mw(mp.atanh(half)) - mw(BSYM)) * 1000, 4)} MeV")
print(f"  e^(2 beta_sym) = {mp.nstr(mp.e ** (2 * BSYM), 10)} (L1 hiesse e^(2 beta) = 3)")
print(f"  gamma_L bei beta = ln3/2: {mp.nstr(gl(mp.atanh(half)), 12)} gegen {mp.nstr(GL, 12)}")
print(f"  Abstand L1 - F1 = {mp.nstr(mp.atanh(half) - F1, 4)}")
print(f"  Zaehlsumme bei gamma(ln3/2): {mp.nstr(zaehl(gl(mp.atanh(half))), 6)} (0 waere exakt)")
print()


# ---------------- A2: Zufallsbasis ----------------
def safe(f):
    def g(x):
        try:
            y = f(x)
            if isinstance(y, complex) or y != y or abs(y) == float("inf"):
                return None
            return y
        except (ValueError, ZeroDivisionError, OverflowError):
            return None
    return g


U = {
    "artanh": safe(lambda x: math.atanh(x)), "tanh": safe(math.tanh), "arctan": safe(math.atan), "tan": safe(math.tan),
    "arcsin": safe(math.asin), "sin": safe(math.sin), "cos": safe(math.cos), "sqrt": safe(math.sqrt), "sq": safe(lambda x: x * x),
    "inv": safe(lambda x: 1 / x), "ln": safe(math.log), "exp": safe(lambda x: math.exp(x) if x < 50 else float("inf")),
    "expm": safe(lambda x: math.exp(-x) if x > -50 else float("inf")),
    "gamma": safe(lambda v: 1 / math.sqrt(1 - v * v)), "invgamma": safe(lambda v: math.sqrt(1 - v * v)),
    "dbl": safe(lambda v: 2 * v / (1 + v * v)), "dopp": safe(lambda v: math.sqrt((1 + v) / (1 - v))),
    "invdopp": safe(lambda v: math.sqrt((1 - v) / (1 + v))), "two1m": safe(lambda x: 2 ** (1 - x) if x > -1000 else float("inf")),
    "twom": safe(lambda x: 2 ** (-x) if x > -1000 else float("inf")), "onem": safe(lambda x: 1 - x), "half": safe(lambda x: x / 2),
}
assert len(U) == 22
gLf = float(GL)
A = {"a": {"1/2": 0.5}}
A["b"] = dict(A["a"], **{"1/3": 1 / 3, "2/3": 2 / 3, "1/4": 0.25, "3/4": 0.75, "1": 1.0, "2": 2.0, "3": 3.0})
A["c"] = dict(A["b"], **{"ln2": math.log(2), "ln3": math.log(3), "pi/4": math.pi / 4, "pi/6": math.pi / 6, "1/sqrt2": 2**-0.5,
                         "1/sqrt3": 3**-0.5, "sqrt3/2": 3**0.5 / 2, "gL": gLf, "1/gL": 1 / gLf})
lof, hif, bs = float(lo), float(hi), float(BSYM)
wf = hif - lof


def enumerate_grammar(atoms, ops, depth):
    vals = {}
    for an, av in atoms.items():
        vals.setdefault(round(av, 12), f"{an}")
    frontier = [(an, av) for an, av in atoms.items()]
    for d in range(depth):
        new = []
        for (en, ev) in frontier:
            for on, of in ops.items():
                y = of(ev)
                if y is None or isinstance(y, complex):
                    continue
                name = f"{on}({en})"
                key = round(y, 12)
                if key not in vals:
                    vals[key] = name
                new.append((name, y))
        frontier = new
    return vals


print("A2: Zufallsbasis (Grammatik vorab fest; Dichte in [0.50; 0.60], Fenster w = %.6g)" % wf)
for st in ("a", "b", "c"):
    for dep in (1, 2):
        vals = enumerate_grammar(A[st], U, dep)
        dens = sum(1 for v in vals if 0.5 <= v <= 0.6) / 0.10
        lam = dens * wf
        p = 1 - math.exp(-lam)
        hits = sorted((v, n) for v, n in vals.items() if lof <= v <= hif)
        print(f"  Stufe {st}, Tiefe {dep}: {len(vals):6d} Werte, {int(round(dens * 0.1)):5d} in [0.5;0.6], lambda = {lam:.4f}, p = {p:.4f}, Treffer {len(hits)}: "
              + "; ".join(f"{n} = {v:.8f}" for v, n in hits[:12]) + (" ..." if len(hits) > 12 else ""))
print()

print("N: verschachtelte Boosts aus 1/2 (Tiefe 1..3, 8 Lorentz-Operationen)")
LOR = {k: U[k] for k in ("artanh", "tanh", "gamma", "invgamma", "dbl", "dopp", "invdopp")}
LOR["halfboost"] = safe(lambda v: math.tanh(math.atanh(v) / 2))
allN = {}
count = 0
for dep in (1, 2, 3):
    for seq in itertools.product(LOR, repeat=dep):
        x = 0.5
        ok = True
        for on in seq:
            x = LOR[on](x)
            if x is None or isinstance(x, complex):
                ok = False
                break
        count += 1
        if ok:
            allN.setdefault(round(x, 12), "(".join(reversed(seq)) + "(1/2" + ")" * dep)
densN = sum(1 for v in allN if 0.5 <= v <= 0.6) / 0.10
lamN = densN * wf
print(f"  {count} Ausdruecke, {len(allN)} verschiedene Werte, {int(round(densN * 0.1))} in [0.5;0.6], lambda = {lamN:.4f}, p = {1 - math.exp(-lamN):.4f}")
hitsN = sorted((v, n) for v, n in allN.items() if lof <= v <= hif)
for v, n in hitsN:
    print(f"  Treffer: {n} = {v:.10f}")
near = sorted(allN.items(), key=lambda kv: abs(kv[0] - bs))[:6]
print("  naechste Werte zu beta_sym:", "; ".join(f"{n} = {v:.8f}" for v, n in near))
for dep in (1, 2):
    sub = {}
    for seq in itertools.product(LOR, repeat=dep):
        x = 0.5
        for on in seq:
            x = LOR[on](x) if x is not None else None
        if x is not None and not isinstance(x, complex):
            sub[round(x, 12)] = 1
    for d0 in range(1, dep):
        pass
    dn = sum(1 for v in sub if 0.5 <= v <= 0.6) / 0.10
    print(f"  nur genau Tiefe {dep}: {len(sub)} Werte, {int(round(dn * 0.1))} in [0.5;0.6], p = {1 - math.exp(-dn * wf):.4f}")
print()
print("Festschreibung m_W (fuer kuenftige Messung, kein Nachjustieren):")
for k in ("Zaehlpostulat", "F1", "L1"):
    b, m, z, _ = res[k]
    print(f"  {k:14s} beta = {mp.nstr(b, 10)}  m_W = {mp.nstr(m, 8)} GeV  (Unsicherheit aus m_Z {mp.nstr(dmw_dmz(b) * SMZ * 1000, 3)} MeV)")
print(f"  Spanne Zaehlpostulat - L1: {mp.nstr((res['Zaehlpostulat'][1] - res['L1'][1]) * 1000, 4)} MeV; Zaehlpostulat - F1: {mp.nstr((res['Zaehlpostulat'][1] - res['F1'][1]) * 1000, 4)} MeV")
