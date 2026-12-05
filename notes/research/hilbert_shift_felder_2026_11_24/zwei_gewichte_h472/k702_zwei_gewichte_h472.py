"""k702 (Test H472): zwei Gewichte w = 0 (M) und w = 1 (Kern); Tausch w -> 2 - w.
Vorab: Vorab_H472.md (Commit 83002a7). Aufruf aus diesem Ordner: python3 k702_zwei_gewichte_h472.py > k702_out.txt"""
import numpy as np
import sympy as sp
import mpmath as mp

mp.mp.dps = 25
print("=" * 100); print("H472 (k702)  zwei Gewichte, Tausch w -> 2 - w"); print("=" * 100)

# ---------- A
k, w = sp.symbols('k w', real=True)
pair = lambda ww: (k + ww, -(k + 2 - ww))
lp, lm = pair(w)
refl = (-lm, -lp)                     # D -> -D: Eigenwerte negieren, Rollen tauschen
print("\nTeil A")
print(f"  D -> -D bildet Paar(w) auf {tuple(sp.simplify(x) for x in refl)} ab; Paar(2-w) = {tuple(sp.simplify(x) for x in pair(2 - w))};"
      f" gleich: {all(sp.simplify(a - b) == 0 for a, b in zip(refl, pair(2 - w)))}")
area2 = (k + 1)**2 - (1 - w)**2
print(f"  Flaeche^2(w) - Flaeche^2(2-w) = {sp.simplify(area2 - area2.subs(w, 2 - w))}  (haengt nur von |1-w| ab)")
print(f"  Fixpunkte von w -> 2-w: {sp.solve(sp.Eq(w, 2 - w), w)}")

# ---------- B
print("\nTeil B")
x1, x2, x3, x4 = sp.symbols('x1:5', real=True)
X = sp.Matrix([x1, x2, x3, x4])
euler = lambda u: sp.simplify(sum(v * sp.diff(u, v) for v in (x1, x2, x3, x4)) / u)
w0 = x1 + sp.I * x2
JB = sp.Matrix([[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])   # i*conj(z) auf dem Kern z = x1 + i x2
rng = np.random.default_rng(472)
Q, _ = np.linalg.qr(rng.normal(size=(4, 4))); Qr = sp.Matrix(np.round(Q, 6)).applyfunc(sp.nsimplify)
for k_ in (1, 2, 3):
    u = w0**k_
    uJ = u.subs(dict(zip((x1, x2, x3, x4), list(JB * X))), simultaneous=True)
    uQ = u.subs(dict(zip((x1, x2, x3, x4), list(Qr * X))), simultaneous=True)
    r2 = x1**2 + x2**2 + x3**2 + x4**2
    kel = r2**(-(k_ + 1)) * u
    print(f"  k={k_}: Euler-Grad w0^k {euler(u)}, nach J_B {euler(uJ)}, nach zufaelliger linearer Abbildung {euler(sp.expand(uQ))}, Kelvin {euler(kel)}")
print(f"  J_B w0 = {sp.simplify(w0.subs({x1: x2, x2: x1}, simultaneous=True))} = i*conj(w0): {sp.simplify(w0.subs({x1: x2, x2: x1}, simultaneous=True) - sp.I*sp.conjugate(w0)) == 0}"
      "  -> J_B tauscht die zwei Moden groesster Ladung (m = +j <-> -j), nicht innen <-> aussen")
jm = sp.Matrix([[1, 0], [0, -1]]); im = sp.Matrix([[0, -1], [1, 0]])
D = jm / 2; P = (jm * im - im) / 2; Kk = -im - P
print(f"  2x2 (H371): [D,P]+P = {sp.simplify(D*P-P*D+P)}, [D,K]-K = {sp.simplify(D*Kk-Kk*D-Kk)}, [P,K]-2D = {sp.simplify(P*Kk-Kk*P-2*D)}, P^2 = {P*P}")
Wy = im
print(f"  Weyl-Element = Verdrehungseinheit i: i D i^-1 + D = {sp.simplify(Wy*D*Wy.inv()+D)}, i P i^-1 - K = {sp.simplify(Wy*P*Wy.inv()-Kk)}, i K i^-1 - P = {sp.simplify(Wy*Kk*Wy.inv()-P)}")
C = sp.Matrix([[1, 0], [0, -1]])
print(f"  Vergleich mit Zeitumkehr C = diag(1,-1) auf dem Kern: i ist Drehung um 90 Grad (det {im.det()}, i^2 = {im*im}), C Spiegelung (det {C.det()})")
kap = sp.symbols('kappa', real=True)
z = sp.Matrix([sp.cos(kap), sp.sin(kap)]); zi = im * z
wpl = lambda v: v[0]**2 / (v[0]**2 + v[1]**2)
print(f"  Gewicht w+ = cos^2 kappa; nach i: {sp.simplify(wpl(zi))} = 1 - w+  -> Verteilung unter i fest <=> cos^2 = sin^2 <=> 45 Grad (= Z2)")
print(f"  i*C = {im*C}: Spiegelung an der Achse {sp.atan2(1, 1)*180/sp.pi} bzw. 135 Grad  (= zweite Zeitumkehr 45 Grad gegen C, H380/T1)")
ev = (im * C).eigenvects()
print(f"  Eigenvektoren von i*C: {[(e[0], list(e[2][0])) for e in ev]}")

# ---------- C
print("\nTeil C: p(w) = Anteil des Spin-1/2-Terms der Zaehlung mit Gewicht w")
def p_of(wv, kmax=3000):
    s = (1 - mp.mpf(wv))**2
    if s >= 4:
        return None
    a1 = mp.sqrt(4 - s)
    f = lambda x: sum(2 * x**(mp.sqrt((kk + 1)**2 - s) / a1) for kk in range(1, kmax)) - 1
    x = mp.findroot(f, mp.mpf('0.26'))
    return float(2 * x)
ws = np.round(np.arange(-0.9, 2.95, 0.1), 2)
ps = {}
for wv in ws:
    ps[wv] = p_of(wv)
print("  w    : " + " ".join(f"{v:6.2f}" for v in ws[::3]))
print("  p(w) : " + " ".join(f"{ps[v]:6.4f}" for v in ws[::3]))
pv = np.array([ps[v] for v in ws])
print(f"  Wertebereich p auf [-0.9, 2.9]: [{pv.min():.6f}, {pv.max():.6f}];  p(1) = {p_of(1):.6f}, p(0) = {p_of(0):.6f}, p(3/2) = {p_of(1.5):.6f}")
print("  K(wN,wD) = 2/3 <=> 1 - p(wN) = p(wD).  Fuer wN in {0,2}: noetig p(wD) = 1 - p(0) = %.6f" % (1 - p_of(0)))
print(f"  erreichbar? min p = {pv.min():.6f} > {1 - p_of(0):.6f}: {pv.min() > 1 - p_of(0)}  -> K3 {'nicht erfuellt' if pv.min() > 1 - p_of(0) + 1e-6 else 'erfuellt'}")
print(f"  Loesungen 1 - p(wN) = p(wD) im Scan: nur p = 1/2 beidseitig, also wN = wD = 1 ? max|1-p-p| bei w=1: {abs(1 - 2*p_of(1)):.2e}")
print(f"  Kontrolle K(1,1) = {(1 + (1 - p_of(1))/p_of(1))/3:.6f}, K(0,0) = {(1 + (1 - p_of(0))/p_of(0))/3:.6f}, K(0,1) = {(1 + (1 - p_of(0))/p_of(1))/3:.6f}, K(1,0) = {(1 + (1 - p_of(1))/p_of(0))/3:.6f}")

# ---------- D
print("\nTeil D: Spin-0-Element g0 = (1-w)/2 + J/2 in der Ebene (1, J), J^2 = 1")
for wv in (0, 1, sp.Rational(3, 2), 2):
    a = (1 - sp.Integer(wv)) / 2 if wv != sp.Rational(3, 2) else (1 - wv) / 2
    b = sp.Rational(1, 2)
    sq = (a*a + b*b, 2*a*b)        # (a + bJ)^2 = (a^2+b^2) + 2ab J
    idem = sp.simplify(sq[0] - a) == 0 and sp.simplify(sq[1] - b) == 0
    print(f"   w={str(wv):4s}: g0 = {a} + {b} J; g0^2 = {sq[0]} + {sq[1]} J; idempotent: {idem}; Norm a^2-b^2 = {a*a-b*b}; Flaeche(j=0)^2 = {sp.Rational(1,4)-((1-sp.nsimplify(wv))/2)**2}")
print("  w=0: g0 = C (Kernprojektor), Flaeche 0; w=2: g0 = -(1-C); w=1: g0 = J/2, Flaeche 1/2.")
print("\nEnde k702.")
