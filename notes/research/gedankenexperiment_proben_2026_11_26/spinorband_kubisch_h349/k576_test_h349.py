"""k576 (Test H349): x^3-Lichtlinie als Band, an den aeusseren Punkten verklebt.
Vorab: Vorab_H349_Spinorband_Kubisch.md (Commit a045d99).
K-1 Naht (Tangente, Kruemmung, Gesamtdrehung); K-2 Holonomie der drei Klebungen, Wirkung auf die Bilineare; K-3 Bedingung K*S = pi/2 + n pi.
Aufruf: python k576_test_h349.py > k576_out.txt
"""
import numpy as np
import sympy as sp
from scipy.integrate import quad

t = sp.symbols("t", real=True)
y = t**3
yp, ypp = sp.diff(y, t), sp.diff(y, t, 2)
kap = ypp / (1 + yp**2)**sp.Rational(3, 2)
print("== K-1: Naht ==")
for te in (-1, 1):
    print(f"  t = {te:+d}: Tangentenwinkel = {sp.N(sp.atan(yp.subs(t, te))*180/sp.pi, 8)} Grad, Kruemmung = {sp.nsimplify(kap.subs(t, te))} = {float(kap.subs(t, te)):+.6f}")
dth = sp.atan(yp.subs(t, 1)) - sp.atan(yp.subs(t, -1))
print(f"  Gesamtdrehung der Tangente = {sp.simplify(dth)}  -> verklebte Kurve C^1, nicht C^2 (Kruemmungssprung {float(2*kap.subs(t,1)):.6f})")
L_arc = quad(lambda s: np.sqrt(1 + 9 * s**4), -1, 1)[0]
print(f"  Bogenlaenge (gleiche Achsenskala) = {L_arc:.6f}; Sehne = 2 sqrt2 = {2*np.sqrt(2):.6f}")
for lam in (0.5, 2.0):
    print(f"    Achsenskala lambda = {lam}: Bogenlaenge = {quad(lambda s: np.sqrt(1 + 9 * lam**2 * s**4), -1, 1)[0]:.6f} (haengt an der Skala)")

print("\n== K-2: Holonomie ==")
gS = sp.Matrix([[0, 1], [1, 0]])
gD = sp.Matrix([[0, -1], [1, 0]])  # (E,B) -> (-B, E)? Spalten: E->B, B->-E
gD = sp.Matrix([[0, -1], [1, 0]])
I2 = sp.eye(2)
print(f"  G0: g = 1, Ordnung 1 (Ring)")
print(f"  GS: det = {gS.det()}, g^2 = {gS**2 == I2} -> Ordnung 2, nicht orientierbar (Moebius)")
print(f"  GD: det = {gD.det()}, g^2 = {list(gD**2)}, g^4 = 1: {gD**4 == I2} -> Ordnung 4, g^2 = -1")
e, b = sp.symbols("e b", real=True)
def bil(v):
    E, Bv = v
    return sp.Matrix([sp.expand(E**2 - Bv**2), sp.expand(2 * E * Bv)])
v = sp.Matrix([e, b])
s0 = bil(v)
for name, g in (("GS", gS), ("GD", gD)):
    s1 = bil(g * v)
    M = sp.Matrix([[sp.diff(s1[i], c) for c in ()] for i in range(2)]) if False else None
    print(f"  {name}: (E^2-B^2, 2EB) -> ({s1[0]}, {s1[1]})  [vorher ({s0[0]}, {s0[1]})]")
al = sp.symbols("alpha", real=True)
R = sp.Matrix([[sp.cos(al), -sp.sin(al)], [sp.sin(al), sp.cos(al)]])
s1 = bil(R * v)
rot2 = sp.Matrix([[sp.cos(2*al), -sp.sin(2*al)], [sp.sin(2*al), sp.cos(2*al)]]) * s0
print(f"  Drehung um alpha in der E/B-Ebene dreht die Bilineare um 2 alpha: Rest = {sp.simplify(s1 - rot2).T}")
print("  -> GD (alpha = 90 Grad) = Kugeldrehung um 180 Grad; zwei Durchlaeufe = 360 Grad auf der Kugel, Feld -1 (Spinor gegen die Kugel)")
for ang in (45, 135):
    w = sp.Matrix([sp.cos(sp.rad(ang)), sp.sin(sp.rad(ang))])
    w2 = gD * w
    print(f"  Lichtrichtung {ang} Grad -> {sp.N(sp.atan2(w2[1], w2[0])*180/sp.pi, 6)} Grad")
print("  Spinor-Huelle von GD (Phase alpha/2): e^{i pi/4}, Ordnung 8 (nur Anmerkung)")

print("\n== K-3: gedrehte Spiegelwand laengs der Schleife, Bedingung K S = pi/2 + n pi ==")
B = 0.5494056
Sl = {"1/2 ln 3": 0.5 * np.log(3), "1": 1.0, "beta_sym": B, "artanh beta_sym": np.arctanh(B), "ln 3": np.log(3),
      "pi (Ganghoehe H283)": np.pi, "Bogenlaenge x^3": L_arc, "Sehne 2 sqrt2": 2 * np.sqrt(2)}
treffer = []
for k, S in Sl.items():
    Ks = [(np.pi / 2 + n * np.pi) / S for n in range(3)]
    best = min(Ks, key=lambda x: abs(x - 2))
    hit = abs(best - 2) < 0.01
    treffer += [k] if hit else []
    print(f"  S = {k:22s} = {S:8.5f}: K(n=0,1,2) = {', '.join(f'{x:7.4f}' for x in Ks)}; naechstes an 2: {best:.4f}{'  TREFFER' if hit else ''}")
print(f"  Treffer |K-2| < 0,01: {treffer}")
print(f"  K = 2 braucht S = (pi/2 + n pi)/2 = {', '.join(f'{(np.pi/2+n*np.pi)/2:.5f}' for n in range(3))}")
