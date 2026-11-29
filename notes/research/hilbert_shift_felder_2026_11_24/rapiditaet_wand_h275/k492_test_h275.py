"""k492 (Test H275): Rapiditaet aus der Wand zwischen innerem und aeusserem Feld.
Vorab: Vorab_H275_Rapiditaet_aus_Wand.md (Commits 18d612f, Nachtrag danach). Aufruf ohne Argumente; Ausgabe nach stdout (k492_out.txt)."""
import numpy as np
import mpmath as mp
from scipy.integrate import solve_ivp

mp.mp.dps = 30
MZ, SMZ = mp.mpf("91.1880"), mp.mpf("0.0020")
MW, SMW = mp.mpf("80.3625"), mp.mpf("0.0077")  # PDG 2026 wie k358/k488
STEP = mp.mpf("5.74e-5")
LO, HI = mp.mpf("0.549074"), mp.mpf("0.549784")


def gl(b):
    return (1 + b**2) / (1 - b**2)


def zrow(name, b, note=""):
    b = mp.mpf(b)
    if 0 < b < 1:
        g = gl(b)
        m = MZ * g / mp.sqrt(1 + g**2)
        s = mp.sqrt(SMW**2 + (g / mp.sqrt(1 + g**2) * SMZ) ** 2)
        z = mp.nstr((m - MW) / s, 4)
        ms = mp.nstr(m, 8)
    else:
        z, ms = "-", "-"
    inn = "ja" if LO <= b <= HI else "nein"
    print(f"  {name:52s} beta = {mp.nstr(b, 10):>13s}  m_W = {ms:>9s}  z = {z:>8s}  2s: {inn:4s} {note}")
    return LO <= b <= HI


def zaehl(g):
    return mp.nsum(lambda k: 2 ** (1 - g * mp.sqrt(k * (k + 2) / 3)), [1, mp.inf]) - 1


GL = mp.findroot(zaehl, 1.8647)
BSYM = mp.sqrt((GL - 1) / (GL + 1))
ETA0 = mp.atanh(mp.mpf(1) / 2)
print("H275 (k492)  Rapiditaet aus der Wand innen/aussen")
print(f"gamma_L = {mp.nstr(GL, 12)}  beta_sym = {mp.nstr(BSYM, 12)}  (1/2)ln3 = {mp.nstr(ETA0, 12)}  artanh(1/2)-(1/2)ln3 = {mp.nstr(ETA0 - mp.log(3) / 2, 3)}")
print()

# ---------------- Teil A ----------------
print("Teil A: Additivitaet")
rng = np.random.default_rng(275)
# A1 BPS-Fluss = Boost-Fluss
res = 0
for _ in range(200):
    a, s = rng.uniform(-3, 3, 2)
    lhs = np.tanh(a + s)
    rhs = (np.tanh(a) + np.tanh(s)) / (1 + np.tanh(a) * np.tanh(s))
    res = max(res, abs(lhs - rhs))
sol = solve_ivp(lambda s, y: 1 - y**2, [0, float(ETA0)], [0.0], rtol=1e-13, atol=1e-15)
print(f"  A1 Kink phi' = (1-phi^2)/w: Verschiebung = Moebius/Einstein-Addition, max. Rest (200 Proben) = {res:.2e}")
print(f"  A1 BPS-Fluss von der Wandmitte bis s = (1/2)ln3 numerisch: phi = {sol.y[0, -1]:.13f} (soll 0.5)")


# A2 Transfermatrix einer Stufe k1 -> k2 (flussnormiert): Boost mit eta = (1/2) ln(k1/k2)
def step(k1, k2):
    return np.array([[k1 + k2, k2 - k1], [k2 - k1, k1 + k2]], dtype=complex) / (2 * np.sqrt(k1 * k2))


def boost(eta):
    return np.array([[np.cosh(eta), -np.sinh(eta)], [-np.sinh(eta), np.cosh(eta)]], dtype=complex)


S3 = np.diag([1, -1]).astype(complex)
r1 = r2 = r3 = 0
for _ in range(200):
    k = np.exp(rng.uniform(-2, 2, 3))
    M1, M2 = step(k[0], k[1]), step(k[1], k[2])
    e1, e2 = 0.5 * np.log(k[0] / k[1]), 0.5 * np.log(k[1] / k[2])
    r1 = max(r1, np.abs(M1 - boost(e1)).max(), abs(np.linalg.det(M1) - 1), np.abs(M1.conj().T @ S3 @ M1 - S3).max())
    r2 = max(r2, np.abs(M2 @ M1 - boost(e1 + e2)).max())
    ra, rb = np.tanh(e1), np.tanh(e2)
    M = M2 @ M1
    r3 = max(r3, abs(-M[1, 0] / M[1, 1] - (ra + rb) / (1 + ra * rb)))
print(f"  A2 Stufe = Boost in SU(1,1), det = 1, M^+ s3 M = s3: max. Rest = {r1:.2e}")
print(f"  A2 zwei Stufen ohne Zwischenphase: eta addiert sich, max. Rest = {r2:.2e}; r12 = (r1+r2)/(1+r1 r2), max. Rest = {r3:.2e}")
print(f"  A2 Verhaeltnis 3:1: r = (3-1)/(3+1) = {np.tanh(0.5 * np.log(3)):.15f}, eta = (1/2)ln3")
# A3 Bestand
x = BSYM**2
etab = -mp.log(BSYM)
eps = mp.atanh(BSYM)
print(f"  A3 Bestand: 1/gamma_L = {mp.nstr(1 / GL, 12)}, tanh(-ln beta) = {mp.nstr(mp.tanh(etab), 12)}, Rest = {mp.nstr(1 / GL - mp.tanh(etab), 3)}")
print(f"  A3 eps = artanh(beta) = {mp.nstr(eps, 12)}, eta_b = -ln(beta) = {mp.nstr(etab, 12)}, eta_b + ln tanh(eps) = {mp.nstr(etab + mp.log(mp.tanh(eps)), 3)};"
      f" sinh(2 eps) sinh(eta_b) = {mp.nstr(mp.sinh(2 * eps) * mp.sinh(etab), 12)} (Kramers-Wannier-Form: 1)")
print(f"  A3 glatter Fall (k395/k396): b = 1/2 -> eta_b = (1/2)ln3, x = e^(-2 eta_b) = {mp.nstr(mp.e ** (-2 * ETA0), 12)}, beta = {mp.nstr(mp.e ** (-ETA0), 12)} = 1/sqrt3")
print(f"  A3 gemessen (Zaehlpostulat): Wellenzahlverhaeltnis 1/x = {mp.nstr(1 / x, 10)}; in der Lesart L1 e^(2 beta) = {mp.nstr(mp.e ** (2 * BSYM), 10)}"
      f"  (Korridor e^(2 beta) in [{mp.nstr(mp.e ** (2 * LO), 8)}; {mp.nstr(mp.e ** (2 * HI), 8)}])")


# A4 Casimir mit Teilreflexion
def lif(p):
    return mp.quad(lambda k: k**2 * mp.log(1 - p * mp.e ** (-2 * k)), [0, 1, 5, 40])


I1 = lif(1)
print("  A4 Casimir-Spalt mit konstanten Reflexionsamplituden (Lifshitz): E/E_ideal")
for p in (mp.mpf(-1), mp.mpf(1) / 4, mp.mpf(1) / 2):
    num = lif(p) / I1
    print(f"     r1 r2 = {mp.nstr(p, 4):>6s}: Integral {mp.nstr(num, 12)}   Li4(r1 r2)/zeta(4) = {mp.nstr(mp.polylog(4, p) / mp.zeta(4), 12)}")
# gleiche Rapiditaetssumme, verschiedenes Produkt
tot = 2 * ETA0
pairs = [(ETA0, ETA0), (tot * mp.mpf("0.25"), tot * mp.mpf("0.75")), (tot * mp.mpf("0.1"), tot * mp.mpf("0.9"))]
for e1, e2 in pairs:
    p = mp.tanh(e1) * mp.tanh(e2)
    print(f"     eta1+eta2 = ln3 fest, eta1 = {mp.nstr(e1, 5)}: r1 r2 = {mp.nstr(p, 8)}, E/E_ideal = {mp.nstr(mp.polylog(4, p) / mp.zeta(4), 10)}")
for ra, rb in ((mp.mpf(1) / 2, mp.mpf(1) / 2), (mp.mpf(1) / 4, mp.mpf(1)), (mp.mpf(1) / 3, mp.mpf(3) / 4)):
    p = ra * rb
    print(f"     r1 r2 = 1/4 fest, r1 = {mp.nstr(ra, 4)}: eta1+eta2 = {mp.nstr(mp.atanh(ra) + (mp.atanh(rb) if rb < 1 else mp.inf), 6)}, E/E_ideal = {mp.nstr(mp.polylog(4, p) / mp.zeta(4), 10)}")
print()

# ---------------- Teil B ----------------
print("Teil B: glatte Wand zwischen Wellenzahlen k1 : k2 = 3 : 1 (innen : aussen), Breite a")
k1, k2 = 3.0, 1.0


def k2of(xx, a):
    return k2**2 + (k1**2 - k2**2) / (1 + np.exp(-xx / a))


def scatter(a, from_inside):
    L = 45 * a
    kin, kout = (k1, k2) if from_inside else (k2, k1)
    # Einfall von innen: Welle laeuft nach -x (aussen liegt bei x -> -inf)
    sgn = -1.0 if from_inside else 1.0
    xe, xs = (-L, L) if from_inside else (L, -L)
    y0 = [np.exp(1j * sgn * kout * xe), 1j * sgn * kout * np.exp(1j * sgn * kout * xe)]
    sol = solve_ivp(lambda xx, y: [y[1], -k2of(xx, a) * y[0]], [xe, xs], np.array(y0, dtype=complex), method="DOP853", rtol=1e-12, atol=1e-14)
    u, du = sol.y[0, -1], sol.y[1, -1]
    A = 0.5 * (u + du / (1j * sgn * kin)) * np.exp(-1j * sgn * kin * xs)
    B = 0.5 * (u - du / (1j * sgn * kin)) * np.exp(1j * sgn * kin * xs)
    return abs(B / A), abs(1 / A), kin, kout


print("   a*k2    |r| ODE         |r| Eckart      Rest      |t| innen->aussen  Fluss-Rest   |t| aussen->innen  Fluss-Rest")
for a in (0.001, 0.01, 0.1, 0.3, 1.0, 3.0):
    ri, ti, kin, kout = scatter(a, True)
    ro, to, kin2, kout2 = scatter(a, False)
    eck = float(mp.sinh(mp.pi * a * (k1 - k2)) / mp.sinh(mp.pi * a * (k1 + k2)))
    f1 = ri**2 + (kout / kin) * ti**2 - 1
    f2 = ro**2 + (kout2 / kin2) * to**2 - 1
    print(f"  {a:6.3f}  {ri:.12f}  {eck:.12f}  {abs(ri - eck):.1e}   {ti:.10f}      {f1:+.1e}     {to:.10f}      {f2:+.1e}")
print(f"  Grenzfaelle: scharf |r| = 1/2, |t| = 3/2 bzw. 1/2;  glatt (WKB) |r| -> 0, |t| -> sqrt3 = {3**0.5:.10f} bzw. 1/sqrt3 = {3**-0.5:.10f}")
print()

# ---------------- Teil C ----------------
print("Teil C: Kandidaten einer Wand mit Verhaeltnis 3 : 1, als beta gelesen (Liste vorab fest)")
hits = {}
hits["C1"] = zrow("C1 Reflexionsamplitude r = 1/2", mp.mpf(1) / 2)
hits["C2"] = zrow("C2 glatte Amplitude e^(-eta) = 1/sqrt3", 1 / mp.sqrt(3))
hits["C3"] = zrow("C3 eta = (1/2)ln3 (Tiefe in w, Anschluss 1 in der Mitte)", ETA0, "nicht blind (H271)")
hits["C4"] = zrow("C4 Tiefe in Compton-Einheiten 1/m: ln3", mp.log(3))
hits["C5"] = zrow("C5 Gegenrichtung tanh(1/2)", mp.tanh(mp.mpf(1) / 2))
OM = mp.lambertw(1)
hits["C6"] = zrow("C6 Wechselschleife beta = e^(-beta) (Omega)", OM)
sg = mp.log(1 + mp.sqrt(2))
hits["C7i"] = zrow("C7 Sinus-Gordon, psi = 1/2, eigene Flusseinheit", sg)
hits["C7ii"] = zrow("C7 Sinus-Gordon, Anschluss-Normierung (2/pi)", sg * 2 / mp.pi)
# phi^6: phi^2 = (1+tanh s)/2, phi' = phi(1-phi^2); Feldwert 1/2 -> tanh s = -1/2
s6 = mp.atanh(mp.mpf(1) / 2)
slope6 = (1 / mp.sqrt(2)) * (1 - mp.mpf(1) / 2)  # dphi/ds an der Stelle phi^2 = 1/2
hits["C8i"] = zrow("C8 phi^6-Wand, phi = 1/2, eigene Flusseinheit", s6)
hits["C8ii"] = zrow("C8 phi^6-Wand, Anschluss-Normierung", s6 * slope6)
hits["C9"] = zrow("C9 Zaehlpostulat (Vergleich)", BSYM)
print(f"  Abstand C3 - C9 = {mp.nstr(ETA0 - BSYM, 6)} ({mp.nstr((ETA0 - BSYM) / STEP, 4)} Schritte)")
print(f"  Zaehlsumme bei gamma((1/2)ln3) = {mp.nstr(zaehl(gl(ETA0)), 6)} (0 waere das Zaehlpostulat)")
print()

# ---------------- Teil D ----------------
print("Teil D: Grenze der Additivitaet (N gleiche Stufen, Summe (1/2)ln3, zufaellige Zwischenphasen, 2000 Ziehungen)")
e0 = float(ETA0)
for N in (2, 4, 8):
    vals = []
    for _ in range(2000):
        M = np.eye(2, dtype=complex)
        for j in range(N):
            M = boost(e0 / N) @ M
            if j < N - 1:
                th = rng.uniform(0, 2 * np.pi)
                M = np.diag([np.exp(1j * th), np.exp(-1j * th)]) @ M
        vals.append(np.arctanh(abs(M[1, 0] / M[1, 1])))
    vals = np.array(vals)
    print(f"  N = {N}: artanh|r| Mittel {vals.mean():.5f}, Median {np.median(vals):.5f}, min {vals.min():.5f}, max {vals.max():.6f}; Summe = {e0:.6f};"
          f" Anteil innerhalb 1e-3 der Summe: {np.mean(vals > e0 - 1e-3):.4f}")
M = boost(e0 / 2) @ boost(e0 / 2)
print(f"  Phase 0 (Anschluss): artanh|r| = {np.arctanh(abs(M[1, 0] / M[1, 1])):.15f}")
print()

# ---------------- Teil E ----------------
print("Teil E: Turm v_(n+1) = artanh v_n (nach innen), tanh nach aussen, Start 1/2")
stock = {
    "gamma_L": GL, "1/gamma_L": 1 / GL, "beta_sym": BSYM, "x": x, "p1 = 2^(1-gamma_L)": 2 ** (1 - GL), "p+": (1 + 1 / GL) / 2,
    "sin^2 theta_W": 1 / (1 + GL**2), "sin theta_W": 1 / mp.sqrt(1 + GL**2), "cos theta_W": GL / mp.sqrt(1 + GL**2),
    "phi": mp.mpf("0.0395773"), "1/sqrt3": 1 / mp.sqrt(3), "2/9": mp.mpf(2) / 9, "2/3": mp.mpf(2) / 3,
}
tower = []
v = mp.mpf(1) / 2
inward = [v]
while v < 1 and len(inward) < 8:
    v = mp.atanh(v)
    inward.append(v)
v = mp.mpf(1) / 2
outward = []
for _ in range(6):
    v = mp.tanh(v)
    outward.append(v)
print("  nach innen: " + ", ".join(mp.nstr(t, 9) for t in inward))
print(f"  Zahl der Werte < 1 ab 1/2: {sum(1 for t in inward if t < 1)}; erster Wert > 1 im Schritt {next(i for i, t in enumerate(inward) if t >= 1)}")
print("  nach aussen: " + ", ".join(mp.nstr(t, 9) for t in outward))
nh = 0
for lab, t in [(f"innen {i}", t) for i, t in enumerate(inward)] + [(f"aussen {i + 1}", t) for i, t in enumerate(outward)]:
    for name, sv in stock.items():
        rel = abs(t / sv - 1)
        if rel < mp.mpf("1e-3"):
            nh += 1
            taut = " (tautologisch: gleiche Abbildung wie H45)" if False else ""
            print(f"    Treffer {lab} = {mp.nstr(t, 9)} ~ {name} = {mp.nstr(sv, 9)}: rel. {mp.nstr(rel, 3)}{' STRENG' if rel < mp.mpf('1e-4') else ''}{taut}")
print(f"  Treffer gesamt (rel. < 1e-3): {nh}")
print(f"  Stufe unter beta: artanh((1/2)ln3) = {mp.nstr(mp.atanh(ETA0), 10)} gegen eps = artanh(beta_sym) = {mp.nstr(eps, 10)} (Differenz {mp.nstr(mp.atanh(ETA0) - eps, 3)})")
print(f"  Stufe ueber beta: tanh(beta_sym) = {mp.nstr(mp.tanh(BSYM), 10)}; Korridor tanh(beta) in [{mp.nstr(mp.tanh(LO), 8)}; {mp.nstr(mp.tanh(HI), 8)}]")
for st in (0.45, 0.48, 0.5, 0.52, 0.55, 0.6):
    v, n = mp.mpf(st), 1
    while True:
        v = mp.atanh(v)
        if v >= 1:
            break
        n += 1
    print(f"    Start {st}: {n} Werte < 1")
print()
print("Kontrolle der Trefferdichte")
print(f"  ln(1+sqrt2) = {mp.nstr(sg, 10)}, cos theta_W (Zaehlpostulat) = {mp.nstr(stock['cos theta_W'], 10)}, rel. {mp.nstr(abs(sg / stock['cos theta_W'] - 1), 3)};"
      f" als m_W: {mp.nstr(sg * MZ, 8)} GeV, z = {mp.nstr((sg * MZ - MW) / mp.sqrt(SMW**2 + (sg * SMZ) ** 2), 3)}")
