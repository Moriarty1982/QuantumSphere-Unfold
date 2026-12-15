"""H612 (k885): Rate am 3-Zyklus der Julia-Abbildung F_c(w)=1/conj(w^2+c), c=-1+i*gamma, als Rate der Strafe lambda/|k|.
Lesarten R1 (gamma=0 exakt, lokaler Grad), R2 (Multiplikator bei gamma_M, gamma_T, gamma_P), R3 (Ljapunow-Exponent des Maßes
maximaler Entropie bei gamma=0). Ziele {1/4, 1/2, 1}, Toleranz 1e-3. Zufallskontrolle 2000 gamma in [0.05,0.40], Saat 612.
Aufruf: python3 k885_test_h612.py > k885_out.txt"""
import numpy as np, sympy as sp, mpmath as mp

mp.mp.dps = 40
out = []
def p(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s)
Z = [0.25, 0.5, 1.0]; TOL = 1e-3
G = {"gamma_M": 0.237533, "gamma_T": 0.127384, "gamma_P": 0.274067}

# --- R1: lokaler Grad von F^3 = conj(h^3) am Punkt 0 (gamma = 0)
w = sp.symbols('w')
h = lambda x: 1/(x**2 - 1)
h3 = sp.simplify(h(h(h(w))))
ser = sp.series(h3, w, 0, 9).removeO()
p("R1 h^3(w) =", sp.factor(h3))
p("R1 Reihe h^3 um 0:", sp.expand(ser))
lead = sp.Poly(sp.expand(ser), w).monoms()
deg = min(m[0] for m in lead if sp.Poly(sp.expand(ser), w).coeff_monomial(w**m[0]) != 0)
p("R1 lokaler Grad d =", deg, "; Rate 1/d =", sp.Rational(1, deg), "; F^3 = conj(h^3) (reelle Koeffizienten)")
p("R1 Treffer Ziel 1/4:", sp.Rational(1, deg) == sp.Rational(1, 4))

# --- R2: anziehender 3-Zyklus bei Bestandswerten von gamma
def cyc(g, start=0.1+0.1j):
    c = mp.mpc(-1, g)
    F = lambda z: 1/mp.conj(z*z + c)
    z = mp.mpc(start)
    for _ in range(3000):
        z = F(z)
    # Verfeinern: reelles 2D-Newton auf F^3(z) = z
    def eq(x, y):
        z0 = mp.mpc(x, y); z1 = F(F(F(z0))) - z0; return [mp.re(z1), mp.im(z1)]
    x, y = mp.findroot(eq, (mp.re(z), mp.im(z)))
    z0 = mp.mpc(x, y); orb = [z0, F(z0), F(F(z0))]
    res = abs(F(orb[2]) - z0)
    mu = mp.mpf(1)
    for zi in orb:
        mu *= 2*abs(zi)/abs(zi*zi + c)**2
    area = sum(mp.re(orb[i])*mp.im(orb[(i+1) % 3]) - mp.re(orb[(i+1) % 3])*mp.im(orb[i]) for i in range(3))/2
    return orb, mu, res, area
def rates(mu):
    m = float(mu); return {"|mu|": m, "|mu|^(1/3)": m**(1/3), "-ln|mu|/3": -np.log(m)/3, "-ln|mu|": -np.log(m)}
hitsR2 = []
for name, g in G.items():
    orb, mu, res, area = cyc(g)
    p(f"R2 {name} = {g}: Zyklus", ", ".join(mp.nstr(z, 12) for z in orb), f"; Residuum {mp.nstr(res, 3)}; Flaeche {mp.nstr(area, 9)}")
    p(f"   |mu| = {mp.nstr(mu, 15)} (anziehend: {mu < 1})")
    for k, v in rates(mu).items():
        d = min(abs(v - t) for t in Z); tt = min(Z, key=lambda t: abs(v - t))
        p(f"   {k:11s} = {v:.9f}   naechstes Ziel {tt}: Abstand {d:.3e}{'  TREFFER' if d < TOL else ''}")
        if d < TOL: hitsR2.append((name, k, v))
p("R2 Treffer:", hitsR2 if hitsR2 else "keine")

# --- R3: Ljapunow-Exponent des Maßes maximaler Entropie bei gamma = 0 (Urbildbaum, gleiche Gewichte)
hh = lambda z: 1.0/(z*z - 1.0)
dh = lambda z: np.abs(-2*z/(z*z - 1.0)**2)
N = 22
def levels(y0):
    z = np.array([y0], dtype=complex); L = np.zeros(1); m = []
    for n in range(N):
        r = np.sqrt(1.0 + 1.0/np.conj(z)); z = np.concatenate([r, -r]); L = np.concatenate([L, L]) + np.log(dh(z)); m.append(L.mean())
    return np.array(m)
chis = []
for y0 in [0.37+0.21j, -0.6+0.9j]:
    m = levels(y0)
    c3 = [(m[n+3] - m[n])/3 for n in range(10, N-3)]
    p(f"R3 Start {y0}: Drei-Schritt chi n=11..{N-3}:", ", ".join(f"{x:.6f}" for x in c3))
    chis += c3[-4:]
chi = float(np.mean(chis)); sp_ = float(max(chis) - min(chis))
p(f"R3 chi = {chi:.6f} (Spannweite {sp_:.2e}); ln2/chi = {np.log(2)/chi:.6f} (Dimension des Maßes, <= delta = 1,296)")
hitsR3 = []
for k, v in {"chi": chi, "1/chi": 1/chi, "ln2/chi": np.log(2)/chi, "chi/ln2": chi/np.log(2)}.items():
    d = min(abs(v - t) for t in Z); tt = min(Z, key=lambda t: abs(v - t))
    p(f"   {k:8s} = {v:.6f}   naechstes Ziel {tt}: Abstand {d:.3e}{'  TREFFER' if d < TOL else ''}")
    if d < TOL: hitsR3.append((k, v))
p("R3 Treffer:", hitsR3 if hitsR3 else "keine")

# --- Zufallskontrolle R2
rng = np.random.default_rng(612)
gs = rng.uniform(0.05, 0.40, 2000)
mp.mp.dps = 20
nh = 0; nfail = 0
for g in gs:
    try:
        _, mu, res, _ = cyc(float(g))
        if not (res < 1e-10 and mu < 1): nfail += 1; continue
    except Exception:
        nfail += 1; continue
    if any(min(abs(v - t) for t in Z) < TOL for v in rates(mu).values()): nh += 1
pr = nh/len(gs)
p(f"Zufallskontrolle: {nh} von {len(gs)} gamma mit Treffer (Anteil {pr:.4f}), nicht konvergiert {nfail}")
p("Nachtrag Fit-Hinweis: |mu(gamma)| stetig, jedes Ziel per Wahl von gamma erreichbar (nicht gerechnet).")

b1 = (len(hitsR2) + len(hitsR3) > 0) and pr <= 0.05
p("Kriterium b1:", "erfuellt" if b1 else "nicht erfuellt"); p("Kriterium b2 (R1 = 1/4):", sp.Rational(1, deg) == sp.Rational(1, 4))
