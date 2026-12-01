"""k543c: Nachtrag zu H319, Teil E (lichtartige Mode gegen beta_sym -> 1; Faktor i zwischen Koide-Kern und Lichtpolarisation).
Aufruf: python k543c_mode_faktor_i.py > k543c_out.txt"""
import math
import sympy as sp
from scipy.optimize import brentq

P0 = math.log(3) / 2
WIN = (0.549074, 0.549784)


def rho(p, q2):
    if abs(q2) < 1e-14:
        return p
    if q2 > 0:
        q = math.sqrt(q2); return math.tanh(q * p) / q
    q = math.sqrt(-q2); return math.tan(q * p) / q


print("== E1: Mode mit Geschwindigkeit v_m = tan kappa, q^2 = cos 2 kappa, Lesart beta = rho(p0; q^2), p0 = 1/2 ln 3 ==")
print(f"   {'v_m':>8s} {'kappa Grad':>10s} {'q^2':>10s} {'beta':>10s}  Art")
for v in [0, 0.25, 0.5, 0.9, 0.99, 1.0, 1.01, 1.1, 2, 10, 1e9]:
    q2 = (1 - v * v) / (1 + v * v)
    art = "Spiegel (tanh)" if q2 > 1e-12 else ("Null (linear)" if abs(q2) < 1e-12 else "Verdrehung (tan)")
    print(f"   {v:8.4g} {math.degrees(math.atan(v)):10.4f} {q2:10.6f} {rho(P0, q2):10.7f}  {art}")
print(f"   Grenzen: v_m = 0: tanh p0 = {math.tanh(P0):.7f} (der Stoss selbst); v_m = 1: p0 = {P0:.7f}; v_m -> unendlich: tan p0 = {math.tan(P0):.7f}")
q_lo = brentq(lambda q: rho(P0, q) - WIN[0], 0, 0.5); q_hi = brentq(lambda q: rho(P0, q) - WIN[1], -0.5, 0)
vm = lambda q2: math.sqrt((1 - q2) / (1 + q2))
print(f"   Fenster von m_W: q^2 in [{q_hi:.6f}; {q_lo:.6f}], also v_m in [{vm(q_lo):.6f}; {vm(q_hi):.6f}]; "
      f"Zaehlpostulat (q^2 = -0,0018005): v_m = {vm(-0.0018005):.6f}")
print(f"   bei lichtartiger Mode (q^2 = 0) ist beta = Tiefe p = artanh(Stoss): beta = 0 bei Stoss 0; beta = 1 bei p = 1, Stoss = tanh 1 = {math.tanh(1):.6f}")
print(f"   bei fester Tiefe p0 ueberstreicht beta ueber alle Moden nur [{math.tanh(P0):.4f}; {math.tan(P0):.4f}]: weder 0 noch 1 ist ueber die Mode erreichbar")
for p in (0.1, 1.0, 1.5):
    print(f"   Tiefe {p}: v_m = 0: {math.tanh(p):.6f}; v_m = 1: {p:.6f}; v_m -> unendlich: {math.tan(p):.6f}")
print(f"   Gegenpol (beta = unendlich) ueber die Verdrehung erst bei Tiefe pi/2 = {math.pi / 2:.6f}")

print("\n== E2: Faktor i ==")
t, w, x = sp.symbols("t w x")
boost = lambda y, v: (y + v) / (1 + y * v)
rot = lambda y, v: (y + v) / (1 - y * v)
J = lambda y: 1 / y
Tach = lambda y: -1 / y
S = lambda y: sp.I * y
Sinv = lambda y: -sp.I * y
print("feste Punkte Schub:", sp.solve(sp.Eq(boost(t, w), t), t), "; Dualitaetsdrehung:", sp.solve(sp.Eq(rot(t, w), t), t),
      "; J:", sp.solve(sp.Eq(J(t), t), t), "; Tachyon-Abbildung t -> -1/t:", sp.solve(sp.Eq(Tach(t), t), t))
print("Dualitaetsdrehung um 90 Grad (z -> iz) auf der Hoehe: Grenzwert von (t + w)/(1 - t w) fuer w -> unendlich =", sp.limit(rot(t, w), w, sp.oo))
print("S J S^-1 (t) =", sp.simplify(S(J(Sinv(t)))), " (= Tachyon-Abbildung);  S Tach S^-1 (t) =", sp.simplify(S(Tach(Sinv(t)))), " (= J)")
print("S Schub(tanh eta) S^-1 (t) =", sp.simplify(S(boost(Sinv(t), w))), " = Drehung mit i w: Rest", sp.simplify(S(boost(Sinv(t), w)) - rot(t, sp.I * w)))
print("S bildet die festen Punkte ab: +1 ->", S(1), ", -1 ->", S(-1), ", i ->", S(sp.I), ", -i ->", S(-sp.I))
k = sp.symbols("kappa", real=True)
print("Hoehe h = (1 - t^2)/(1 + t^2) bei t = tan kappa:", sp.simplify((1 - sp.tan(k) ** 2) / (1 + sp.tan(k) ** 2) - sp.cos(2 * k)), "(Rest gegen cos 2 kappa)")
print("   also u^2 = n^2 cos 2 kappa (H317) = n^2 mal Hoehe des Kerns; Koide-Kern (kappa = 45 Grad): t = 1, h = 0: der Lichtpunkt P der Hoehenlinie")
print("   Lichtpolarisation t = -i, +i: h = (1 - t^2)/(1 + t^2) hat dort einen Pol (Nenner", (1 + sp.I ** 2), "): kein Punkt der reellen Hoehenlinie")
# Normen mit e^2 = -1: N(a + b e) = a^2 + b^2 (bilinear fortgesetzt)
N = lambda a, b: sp.simplify(a * a + b * b)
print("Normen (e^2 = -1, bilinear): Koide-Kern (1 + e)/sqrt2:", N(1 / sp.sqrt(2), 1 / sp.sqrt(2)), "; Lichtpolarisation 1 - i e:", N(1, -sp.I),
      "; cosh x - i e sinh x:", sp.simplify(N(sp.cosh(x), -sp.I * sp.sinh(x))))
# Quadrate: (a + b e)^2 = a^2 - b^2 + 2ab e
sq = lambda a, b: (sp.simplify(a * a - b * b), sp.simplify(2 * a * b))
print("Quadrate: ((1 + e)/sqrt2)^2 = (1-Teil, e-Teil)", sq(1 / sp.sqrt(2), 1 / sp.sqrt(2)), "= e (Achteldrehung); ((1 - i e)/2)^2 =", sq(sp.Rational(1, 2), -sp.I / 2),
      "= (1 - i e)/2 (Projektor)")
print("mit j = i e (j^2 = +1): 1 - i e = 1 - j; Koide-Kern in der Spiegel-Lesart (e -> j): (1 + j)/sqrt2 = sqrt2 mal Projektor (1 + j)/2")
print("Kernwinkel kappa = -i x: cos kappa = cosh x, sin kappa = -i sinh x; tan kappa = -i tanh x -> -i fuer x -> unendlich;"
      " Koide: tan kappa = 1 bei 45 Grad (endlich), Schub erreicht t = 1 erst bei unendlicher Rapiditaet")
