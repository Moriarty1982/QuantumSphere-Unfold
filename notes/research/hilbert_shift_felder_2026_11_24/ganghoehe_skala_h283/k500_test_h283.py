"""H283 (k500): Gibt die Ganghoehe der gekraeuselten Wand (H280) eine Skala fuer Massen oder fuer Lambda?

Teil A: Invarianz aller Wand-Lesarten unter Umskalierung (sympy, symbolisch; numpy, Matrix-Exponential als Kontrolle).
Teil B: feste Kandidatenliste aus L = pi und R = 2 pi / ln 3 gegen feste Ziele (mpmath).
Aufruf ohne Argumente. Vorab-Notiz: Vorab_H283_Ganghoehe_als_Skala.md.
"""
import numpy as np
import sympy as sp
import mpmath as mp
from scipy.linalg import expm

mp.mp.dps = 30
print("H283 (k500)  Ganghoehe der gekraeuselten Wand als Skala")
print()

# ---------------- Teil A ----------------
print("Teil A  Umskalierung s -> lam s, Spiegelstaerke m -> m/lam, Drehrate K -> K/lam")
s, m, K, lam = sp.symbols("s m K lam", positive=True)
q = sp.sqrt(m**2 - K**2 / 4)
ratio = m * sp.tanh(q * s) / q            # j-Anteil / 1-Anteil im mitgefuehrten Rahmen (H280, Spiegelstaerke m)
ueff2_rel = (m**2 - K**2 / 4) / m**2      # u_eff^2 in Einheiten der Spiegelstaerke
angle = K * s                             # Drehwinkel der Spiegelrichtung ueber die Strecke s
pitch_rel = (2 * sp.pi / K) * m           # Ganghoehe in Einheiten 1/m
pitch_phys = 2 * sp.pi / K                # Ganghoehe als Laenge
sub = {s: lam * s, m: m / lam, K: K / lam}
for name, expr in [("Verhaeltnis", ratio), ("u_eff^2/m^2", ueff2_rel), ("Drehwinkel", angle), ("Ganghoehe*m", pitch_rel)]:
    d = sp.simplify(expr.subs(sub, simultaneous=True) - expr)
    print(f"  {name:14s}: Rest nach Umskalierung = {d}")
print(f"  Ganghoehe als Laenge: 2 pi/K -> {sp.simplify(pitch_phys.subs(sub, simultaneous=True))}  (skaliert mit lam: keine feste Laenge)")
lim = sp.simplify(sp.limit(m * sp.tanh(sp.sqrt(m**2 - K**2 / 4) * s) / sp.sqrt(m**2 - K**2 / 4), K, 2 * m))
print(f"  K = 2m: Verhaeltnis = {lim};  bei s = p0/m: {sp.simplify(lim.subs(s, sp.log(3) / (2 * m)))}")
print(f"  Ganghoehe bei K = 2m in Wandtiefen p0/m: {sp.simplify((2*sp.pi/(2*m)) / (sp.log(3)/(2*m)))} = {float(2*sp.pi/sp.log(3)):.6f}")

# numerische Kontrolle mit 2x2-Einheiten (j^2 = +1, i^2 = -1, k = j i) wie H280
j = np.array([[1, 0], [0, -1]], float); i2 = np.array([[0, -1], [1, 0]], float); k = j @ i2
def readout(mv, Kv, sv):
    ue = mv * j + (Kv / 2) * i2
    P = expm(sv * ue)
    one = np.trace(P) / 2
    jpart = np.trace(j @ P) / 2
    return jpart / one
rng = np.random.default_rng(283)
worst = 0.0
for _ in range(200):
    mv, Kv, sv, lv = rng.uniform(0.2, 3), rng.uniform(0, 1.9), rng.uniform(0.05, 1.5), rng.uniform(0.1, 10)
    Kv = Kv * mv
    worst = max(worst, abs(readout(mv, Kv, sv) - readout(mv / lv, Kv / lv, sv * lv)))
print(f"  numerisch (200 Stichproben, Matrix-Exponential): max |Lesart - Lesart umskaliert| = {worst:.1e}")
print(f"  numerisch K = 2m, s = p0/m (m = 0.37, 4.2): {readout(0.37, 0.74, np.log(3)/2/0.37):.12f}, {readout(4.2, 8.4, np.log(3)/2/4.2):.12f}")
print("  => Alle Lesarten haengen nur von m s und K/m ab; die Ganghoehe ist pi/m, m hat im Bestand keinen Wert.")
print()

# ---------------- Teil B ----------------
print("Teil B  feste Kandidaten gegen feste Ziele")
L = mp.pi
R = 2 * mp.pi / mp.log(3)
print(f"  L = pi = {mp.nstr(L, 12)};  R = 2 pi/ln 3 = {mp.nstr(R, 12)}")
Kmin, Kmax = mp.mpf("1.9957916"), mp.mpf("2.0086216")
Rlo, Rhi = R * 2 / Kmax, R * 2 / Kmin
print(f"  R im W-Fenster von K: [{mp.nstr(Rlo, 8)}, {mp.nstr(Rhi, 8)}]  (relativ {mp.nstr((Rhi-Rlo)/R*100, 4)} %)")

me, mmu, mtau, dmtau = mp.mpf("0.51099895000"), mp.mpf("105.6583755"), mp.mpf("1776.93"), mp.mpf("0.09")
mass = {"m_mu/m_e": mmu / me, "m_tau/m_mu": mtau / mmu, "m_tau/m_e": mtau / me}
MPl, MPlr, v = mp.mpf("1.220890e19"), mp.mpf("2.435323e18"), mp.mpf("246.21965")
Lam, lP = mp.mpf("1.1056e-52"), mp.mpf("1.616255e-35")
logs = {"ln(M_Pl/v)": (mp.log(MPl / v), mp.mpf("1e-5")),
        "ln(Mbar_Pl/v)": (mp.log(MPlr / v), mp.mpf("1e-5")),
        "ln(Lambda l_P^2)": (mp.log(Lam * lP**2), mp.log(1.03))}
for kname, val in mass.items():
    print(f"  Ziel {kname:12s} = {mp.nstr(val, 10)}")
for kname, (val, sig) in logs.items():
    print(f"  Ziel {kname:16s} = {mp.nstr(val, 10)}  (sigma {mp.nstr(sig, 3)})")

hits = 0
print("  B1 linear: R^n")
for n in range(1, 5):
    c = R**n
    best = min(mass.items(), key=lambda kv: abs(mp.log(c / kv[1])))
    for kname, val in mass.items():
        dev = c / val - 1
        hit = abs(dev) <= mp.mpf("1e-3")
        hits += hit
        if kname == best[0]:
            print(f"    R^{n} = {mp.nstr(c, 10):>14s}  naechstes Ziel {kname:11s}: rel. Abw. {mp.nstr(dev, 4):>10s}  Treffer: {hit}")
print("    Moden laengs der Wendel: Massen K n = 2n (Einheit Spiegelstaerke): 2, 4, 6, ... nur ganzzahlige O(1)-Verhaeltnisse")
print("  B2 exponentiell: e^{nR}, e^{n pi}")
for bname, b in [("R", R), ("pi", L)]:
    for n in range(1, 4):
        c = mp.e**(n * b)
        best = min(mass.items(), key=lambda kv: abs(mp.log(c / kv[1])))
        for kname, val in mass.items():
            dev = c / val - 1
            hit = abs(dev) <= mp.mpf("1e-3")
            hits += hit
        dev = c / best[1] - 1
        sh = ""
        if bname == "R":
            sh = f";  im K-Fenster e^{{nR}} in [{mp.nstr(mp.e**(n*Rlo), 6)}, {mp.nstr(mp.e**(n*Rhi), 6)}]"
        print(f"    e^({n}{bname}) = {mp.nstr(c, 10):>14s}  naechstes Ziel {best[0]:11s}: rel. Abw. {mp.nstr(dev, 4):>10s}{sh}")
print("  B3 Windungszahl n = Ziel/b")
for kname, (val, sig) in logs.items():
    for bname, b in [("pi", L), ("R", R)]:
        x = val / b
        n = mp.nint(x)
        diff = val - n * b
        tol = max(3 * sig, mp.mpf("0.01"))
        hit = abs(diff) <= tol
        hits += hit
        extra = ""
        if bname == "R":
            extra = f";  n R im K-Fenster [{mp.nstr(n*Rlo, 8)}, {mp.nstr(n*Rhi, 8)}]"
        print(f"    {kname:16s} / {bname:2s} = {mp.nstr(x, 8):>11s}, n = {int(n):4d}, Ziel - n b = {mp.nstr(diff, 5):>9s}, Toleranz {mp.nstr(tol, 3)}, Treffer: {hit}{extra}")
print(f"  Treffer insgesamt (36 Vergleiche): {hits}")

# Look-elsewhere: Wahrscheinlichkeit eines Zufallstreffers in B3 bei gleichverteilter Lage
pB3 = sum(2 * max(3 * sig, mp.mpf("0.01")) / b for (_, sig) in logs.values() for b in (L, R))
print(f"  Look-elsewhere B3: erwartete Zufallstreffer = {mp.nstr(pB3, 3)}")
