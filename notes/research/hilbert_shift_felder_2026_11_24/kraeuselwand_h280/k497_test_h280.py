"""k497 (Test H280): gekraeuselte Spiegelwand, psi' = j(theta(s)) psi mit j(theta) = j cos(theta) + k sin(theta).
Vorab: Vorab_H280_Gekraeuselte_Spiegelwand.md (Commit 48bda9c). Aufruf ohne Argumente; Ausgabe nach stdout (k497_out.txt)."""
import numpy as np
import mpmath as mp
from scipy.integrate import solve_ivp
from scipy.linalg import expm
from scipy.optimize import brentq
from scipy.special import j0

mp.mp.dps = 30
rng = np.random.default_rng(280)
LO, HI = mp.mpf("0.549074"), mp.mpf("0.549784")
ID = np.eye(2)
J = np.diag([1.0, -1.0])
I = np.array([[0.0, -1.0], [1.0, 0.0]])
K_ = J @ I


def jth(th):
    return J * np.cos(th) + K_ * np.sin(th)


def zaehl(g):
    return mp.nsum(lambda k: 2 ** (1 - g * mp.sqrt(k * (k + 2) / 3)), [1, mp.inf]) - 1


GL = mp.findroot(zaehl, 1.8647)
BS = mp.sqrt((GL - 1) / (GL + 1))
P0 = mp.log(3) / 2
p0 = float(P0)


def f(r):
    r = mp.mpf(r)
    if r > 0:
        return mp.tan(mp.sqrt(r) * P0) / mp.sqrt(r)
    if r < 0:
        return mp.tanh(mp.sqrt(-r) * P0) / mp.sqrt(-r)
    return P0


def flow(theta, s_end, rtol=1e-11):
    rhs = lambda s, y: (jth(theta(s)) @ y.reshape(2, 2)).ravel()
    sol = solve_ivp(rhs, (0.0, s_end), ID.ravel(), rtol=rtol, atol=1e-13, method="DOP853")
    return sol.y[:, -1].reshape(2, 2)


def ueff2(eps, K):
    T = 2 * np.pi / K
    tr = np.trace(flow(lambda s: eps * np.sin(K * s), T, rtol=1e-9)) / 2
    return (np.arccosh(abs(tr)) / T) ** 2 if abs(tr) >= 1 else -(np.arccos(tr) / T) ** 2, tr


print("H280 (k497)  Gekraeuselte Spiegelwand")
print(f"Einheiten (2x2): j^2 = {(J @ J)[0, 0]:+.0f}, i^2 = {(I @ I)[0, 0]:+.0f}, k = j i, k^2 = {(K_ @ K_)[0, 0]:+.0f};  exp(-th i/2) j exp(th i/2) - j(th), th = 0.7: {np.abs(expm(-0.35 * I) @ J @ expm(0.35 * I) - jth(0.7)).max():.1e}")

print("\nTeil A  M1, gleichmaessig gedreht: theta = K s")
resA, resR = 0.0, 0.0
for _ in range(40):
    K, s = rng.uniform(0.1, 5), rng.uniform(0.1, 1.5)
    M = flow(lambda x: K * x, s)
    ue = J + K / 2 * I
    resA = max(resA, np.abs(M - expm(-K * s / 2 * I) @ expm(s * ue)).max())
    resA = max(resA, np.abs(ue @ ue - (1 - K * K / 4) * ID).max())
    Mc = expm(s * ue)
    rat = (np.trace(J @ Mc) / 2) / (np.trace(Mc) / 2)
    resR = max(resR, abs(rat - float(f(K * K / 4 - 1) if False else (mp.tanh(mp.sqrt(1 - K * K / 4) * s) / mp.sqrt(1 - K * K / 4) if K < 2 else mp.tan(mp.sqrt(K * K / 4 - 1) * s) / mp.sqrt(K * K / 4 - 1)))))
print(f"  psi(s) = exp(-K s i/2) exp(s (j + K/2 i)): Rest {resA:.1e};  u_eff^2 = 1 - K^2/4;  Verhaeltnis j-Anteil/1-Anteil im mitgefuehrten Rahmen = tanh(q s)/q bzw. tan: Rest {resR:.1e}")
M2 = expm(p0 * (J + I))
print(f"  K = 2: exp(s(j+i)) - (1 + s(j+i)) = {np.abs(M2 - (ID + p0 * (J + I))).max():.1e};  Verhaeltnis bei Tiefe 1/2 ln 3 = {(np.trace(J @ M2) / 2) / (np.trace(M2) / 2):.12f}")
rlo = mp.findroot(lambda r: f(r) - LO, -0.004)
rhi = mp.findroot(lambda r: f(r) - HI, 0.008)
rz = mp.findroot(lambda r: f(r) - BS, 0.002)
Kof = lambda r: 2 * mp.sqrt(1 + r)
print(f"  Fenster aus dem Korridor: K in [{mp.nstr(Kof(rlo), 8)}, {mp.nstr(Kof(rhi), 8)}] (Breite {mp.nstr((Kof(rhi) - Kof(rlo)) / 2 * 100, 3)} % von 2);  Zaehlpostulat entspraeche K = {mp.nstr(Kof(rz), 9)}")
print(f"  Drehwinkel der Spiegelrichtung ueber die Tiefe 1/2 ln 3 bei K = 2: {2 * p0:.6f} rad = ln 3 = {np.degrees(2 * p0):.3f} Grad;  Periode der Kraeuselung (volle Drehung) = pi = {np.pi / p0:.4f} Wandtiefen")

print("\nTeil B  M2, sinusfoermig: theta = eps sin(K s)")
eps_l = np.linspace(0.25, 3 * np.pi, 38)
K_l = np.linspace(0.2, 6.0, 30)
grid = np.array([[ueff2(e, K)[0] for K in K_l] for e in eps_l])
ell = grid < 0
print(f"  Karte {len(eps_l)} x {len(K_l)} (eps in [0.25, 3 pi], K in [0.2, 6]): u_eff^2 in [{grid.min():.4f}, {grid.max():.4f}];  elliptische Punkte (u_eff^2 < 0): {int(ell.sum())} von {grid.size}")
print("  schnelle Kraeuselung, K = 60: u_eff^2 gegen J0(eps)^2")
for e in (0.5, 1.5, 2.404825557695773, 3.5, 5.0):
    v, tr = ueff2(e, 60.0)
    print(f"    eps = {e:.4f}: u_eff^2 = {v:+.6f}, J0(eps)^2 = {j0(e) ** 2:.6f}, Differenz {v - j0(e) ** 2:+.1e}")
print("  Bandkanten (u_eff^2 = 0, |Sp M|/2 = 1) entlang eps bei festem K:")
edges = []
for K in (0.5, 1.0, 2.0, 4.0, 6.0, 20.0):
    es = np.linspace(0.05, 3 * np.pi, 400)
    vals = np.array([abs(ueff2(e, K)[1]) - 1 for e in es])
    sg = np.where(np.sign(vals[:-1]) != np.sign(vals[1:]))[0]
    roots = [brentq(lambda e: abs(ueff2(e, K)[1]) - 1, es[q], es[q + 1], xtol=1e-9) for q in sg[:4]]
    edges.append((K, roots))
    mn = es[np.argmin(vals)]
    print(f"    K = {K:5.1f}: Vorzeichenwechsel bei eps = {[round(r, 5) for r in roots]};  min(|Sp M|/2 - 1) = {vals.min():+.3e} bei eps = {mn:.4f}")
print(f"  erste Nullstelle von J0: 2.404826 (Grenzfall K -> inf: u_eff^2 = J0(eps)^2 beruehrt 0, wird nicht negativ)")
print("  Stichproben u_eff^2: " + ", ".join(f"(eps = {e}, K = {K}): {ueff2(e, K)[0]:+.6f}" for e, K in ((0.5, 2.0), (1.0, 2.0), (2.0, 2.0), (1.0, 0.5))))
print("  Beruehrpunkte (Minimum von |Sp M|/2 - 1 entlang eps): ist M dort die Einheit (kein Fluss) oder ein Jordan-Block (linearer Fluss)?")
from scipy.optimize import minimize_scalar
for K, lo, hi in ((2.0, 1.5, 4.0), (6.0, 1.5, 3.5), (60.0, 2.0, 2.8)):
    res = minimize_scalar(lambda e: abs(ueff2(e, K)[1]) - 1, bounds=(lo, hi), method="bounded", options={"xatol": 1e-10})
    M = flow(lambda x: res.x * np.sin(K * x), 2 * np.pi / K, rtol=1e-11)
    print(f"    K = {K:5.1f}: eps = {res.x:.6f}, |Sp M|/2 - 1 = {res.fun:+.2e}, max|M - 1| = {np.abs(M - ID).max():.2e}")
print("  Direkte Lesart bei Tiefe 1/2 ln 3 (j-Anteil/1-Anteil von psi(p0), j = mittlere Spiegelrichtung; ersetzt die Formel tanh(q p)/q, die nur bei Hinweg-Rate 1 gilt):")
for e, K in ((0.0, 2.0), (0.5, 2.0), (1.0, 2.0), (2.0, 2.0), (1.0, 0.5), (1.0, 20.0), (2.4048, 60.0), (3.5, 60.0)):
    M = flow(lambda x: e * np.sin(K * x), p0)
    rat = (np.trace(J @ M) / 2) / (np.trace(M) / 2)
    print(f"    eps = {e}, K = {K}: Lesart = {rat:.8f}, im Korridor: {float(LO) <= rat <= float(HI)};  zum Vergleich tanh(J0(eps) p0) = {np.tanh(j0(e) * p0):.8f}")
print("  => Eine symmetrische Kraeuselung schwaecht den Spiegel (Lesart unter 1/2) und erzeugt keine Verdrehung.")

print("\nTeil C  M3, Kraeuselung quer zur Wand: p = p0 + sigma z, z normalverteilt")
gauss = lambda fn, sg: mp.quad(lambda z: fn(P0 + sg * z) * mp.exp(-z * z / 2) / mp.sqrt(2 * mp.pi), [-8, 0, 8])
th0 = mp.tanh(P0)
print(f"  Reihe: <tanh> = tanh p0 - sigma^2 tanh p0 (1 - tanh^2 p0) + O(sigma^4) = 1/2 - (3/8) sigma^2;  <tan> = tan p0 + sigma^2 tan p0 (1 + tan^2 p0) + ...")
for sg in (0.05, 0.1, 0.2, 0.3):
    a, b = gauss(mp.tanh, sg), gauss(mp.tan, sg) if sg <= 0.1 else mp.nan
    print(f"    sigma = {sg}: <tanh> = {mp.nstr(a, 9)} (Reihe {mp.nstr(mp.mpf(1) / 2 - mp.mpf(3) / 8 * sg ** 2, 9)}), <p> = {mp.nstr(P0, 9)}, <tan> = {mp.nstr(b, 9) if sg <= 0.1 else 'divergiert (Pol von tan in Reichweite)'}")
print("  => Spiegel-Lesart sinkt unter 1/2, Verdrehungs-Lesart steigt ueber 0.612; beide entfernen sich vom Korridor; die lineare Lesart bleibt.")

print("\nTeil D  M4, zufaellige Rauigkeit laengs der Tiefe: theta Zufallsweg, <dtheta^2> = 2 D ds")
h, n = 2e-3, 600000
ch, sh = np.cosh(h), np.sinh(h)
for D in (0.1, 1.0, 4.0, 10.0, 100.0):
    v = np.array([1.0, 0.3])
    lg = 0.0
    dth = rng.normal(scale=np.sqrt(2 * D * h), size=n)
    for q in range(n):
        v = np.array([(ch + sh) * v[0], (ch - sh) * v[1]])
        c, s_ = np.cos(dth[q] / 2), np.sin(dth[q] / 2)
        v = np.array([c * v[0] + s_ * v[1], -s_ * v[0] + c * v[1]])
        if q % 500 == 0:
            nr = np.hypot(*v)
            lg += np.log(nr)
            v /= nr
    lam = (lg + np.log(np.hypot(*v))) / (n * h)
    print(f"    D = {D:6.1f}: Ljapunow-Exponent = {lam:.4f}  (glatte Wand: 1;  1/D = {1 / D:.4f})")
print("  => im Mittel exponentiell mit kleinerer Rate (fuer grosses D etwa 1/D): eine rauhe Spiegelwand bleibt ein Spiegel, schwaecher; kein linearer Fluss.")

print("\nTeil E  Kandidaten fuer K aus dem Bestand (Liste fest), Tiefe 1/2 ln 3")
print(f"  Korridor [{LO}, {HI}];  Zaehlpostulat {mp.nstr(BS, 12)}")
for nm_, K in (("1/2 (G auf Richtungen)", 0.5), ("1 (Rechtsgewicht von G)", 1.0), ("3/2 (G auf Kern)", 1.5), ("2 (Spinor-Verdopplung)", 2.0), ("3 (Verhaeltnis 3:1)", 3.0)):
    r = mp.mpf(K) ** 2 / 4 - 1
    v = f(r)
    print(f"    K = {nm_:26s}: u_eff^2 = {mp.nstr(-r, 6):>8s}, Lesart = {mp.nstr(v, 10)}, im Korridor: {LO <= v <= HI}")
