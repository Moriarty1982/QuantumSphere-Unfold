# k831 — Test H562: Deckel der Stelle als "ein Potential am Summenfeld" (Massenterm V = 1/2 m^2 (a q_M + b q_T)^2)
# Vorab-Notiz: Vorab_H562_Stelle_Summenfeld.md (vor der Rechnung festgeschrieben, Kriterien unveraendert).
# Aufruf: python3 k831_test_h562.py > k831_out.txt   (Pfade relativ zum Skriptordner; hier keine Dateizugriffe noetig)
import subprocess
import numpy as np
import sympy as sp
import mpmath as mp
from scipy.optimize import brentq
from sympy.calculus.euler import euler_equations

mp.mp.dps = 40
PASS = FAIL = 0


def check(name, ok, info=""):
    global PASS, FAIL
    PASS += bool(ok)
    FAIL += (not ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {info}")


def same_set(A, B):
    return len(A) == len(B) == 2 and ((sp.simplify(A[0] - B[0]) == 0 and sp.simplify(A[1] - B[1]) == 0)
                                      or (sp.simplify(A[0] - B[1]) == 0 and sp.simplify(A[1] - B[0]) == 0))


try:
    mem = subprocess.run(["free", "-g"], capture_output=True, text=True).stdout.splitlines()[1].split()
    print(f"# RAM vor dem Lauf (free -g): gesamt {mem[1]} GB, frei {mem[3]} GB, verfuegbar {mem[6]} GB")
except Exception as e:
    print("# RAM-Pruefung nicht moeglich:", e)

tau0 = -2 * mp.atan(3 / mp.sqrt(2))
c = tau0 / (2 * mp.pi)
W1, W2 = mp.mpf("0.54907"), mp.mpf("0.54978")
beta4 = 2 / (4 + c)
TWO_PI = 2 * mp.pi

# =============================================================== Teil a (exakt, sympy)
print("\n=== Teil a: L = 1/2(qM'^2 - k^2 qM^2) - 1/2(qT'^2 - k^2 qT^2) - 1/2 m^2 (a qM + b qT)^2 ===")
t = sp.symbols("t", real=True)
k, m = sp.symbols("k m", positive=True)
a, b = sp.symbols("a b", real=True)
qM, qT = sp.Function("qM")(t), sp.Function("qT")(t)
Lag = (sp.Rational(1, 2) * (qM.diff(t)**2 - k**2 * qM**2) - sp.Rational(1, 2) * (qT.diff(t)**2 - k**2 * qT**2)
       - sp.Rational(1, 2) * m**2 * (a * qM + b * qT)**2)
eqs = euler_equations(Lag, [qM, qT], t)
acc = sp.solve([e.lhs - e.rhs for e in eqs], [qM.diff(t, 2), qT.diff(t, 2)], dict=True)[0]
print("   Euler-Lagrange: qM'' =", sp.simplify(acc[qM.diff(t, 2)]), "; qT'' =", sp.simplify(acc[qT.diff(t, 2)]))
x1, x2 = sp.symbols("x1 x2")
rhs = sp.Matrix([acc[qM.diff(t, 2)], acc[qT.diff(t, 2)]]).subs({qM: x1, qT: x2})
Dm = sp.simplify(-rhs.jacobian([x1, x2]))          # q'' = -D q
I2 = sp.eye(2)
jj = sp.Matrix([[1, 0], [0, -1]]); ii = sp.Matrix([[0, 1], [-1, 0]]); kk = jj * ii
check("a1 D = [[k^2+m^2 a^2, m^2 a b],[-m^2 a b, k^2-m^2 b^2]] (aus Euler-Lagrange)",
      sp.simplify(Dm - sp.Matrix([[k**2 + m**2 * a**2, m**2 * a * b], [-m**2 * a * b, k**2 - m**2 * b**2]])) == sp.zeros(2))
check("a2 i^2 = -1, j^2 = 1, k^2 = 1 mit k = j i", ii * ii == -I2 and jj * jj == I2 and kk * kk == I2 and kk == sp.Matrix([[0, 1], [1, 0]]))
Sh = sp.simplify(Dm.trace() / 2)
u = sp.simplify(Dm - Sh * I2)
Dl2 = sp.simplify((u[0, 0] - u[1, 1]) / 2)     # Delta/2
es = sp.simplify((u[0, 1] + u[1, 0]) / 2)      # eps_s (k-Koeff)
ea = sp.simplify((u[0, 1] - u[1, 0]) / 2)      # eps_a (i-Koeff) = eps
print(f"   Zerlegung: S/2 = {Sh}, Delta/2 = {Dl2}, eps_s = {es}, eps = eps_a = {ea}")
check("a3 D = (S/2) 1 + (Delta/2) j + eps_s k + eps i mit S/2 = k^2 + m^2(a^2-b^2)/2, Delta/2 = m^2(a^2+b^2)/2, eps_s = 0, eps = m^2 a b",
      sp.simplify(Sh - (k**2 + m**2 * (a**2 - b**2) / 2)) == 0 and sp.simplify(Dl2 - m**2 * (a**2 + b**2) / 2) == 0
      and es == 0 and sp.simplify(ea - m**2 * a * b) == 0 and sp.simplify(Sh * I2 + Dl2 * jj + es * kk + ea * ii - Dm) == sp.zeros(2))
u2 = sp.simplify(u * u)
check("a4 u^2 = m^4 (a^2-b^2)^2 / 4 * 1", sp.simplify(u2 - m**4 * (a**2 - b**2)**2 / 4 * I2) == sp.zeros(2))
check("a4b u^2 = Delta^2/4 - eps^2", sp.simplify(u2[0, 0] - (Dl2**2 - ea**2)) == 0)
ev = sp.solve(sp.Eq(sp.det(Dm - sp.Symbol("lam") * I2), 0), sp.Symbol("lam"))
check("a5 Frequenzquadrate k^2 und k^2 + m^2 (a^2-b^2)",
      same_set(ev, [k**2, k**2 + m**2 * (a**2 - b**2)]))
D11 = Dm.subs({a: 1, b: 1}); u11 = u.subs({a: 1, b: 1})
check("a6 a=b=1: Rang u = 1, u^2 = 0, u != 0", u11.rank() == 1 and sp.simplify(u11 * u11) == sp.zeros(2) and u11 != sp.zeros(2))
N11 = sp.simplify(D11 - k**2 * I2)
check("a7 a=b=1: D - k^2 nilpotent und != 0 (Jordan-Block), N^2 = 0", N11 != sp.zeros(2) and sp.simplify(N11 * N11) == sp.zeros(2))
P, J = D11.jordan_form()
print("   jordan_form(D, a=b=1): J =", J.tolist())
check("a8 a=b=1: Jordan-Form = ein 2x2-Block zum Eigenwert k^2 (nicht diagonalisierbar)",
      J == sp.Matrix([[k**2, 1], [0, k**2]]) and not D11.is_diagonalizable())
check("a9 a=b=1: omega_w = k (S/2 = k^2), eps = m^2, Delta/2 = m^2",
      sp.simplify(Sh.subs({a: 1, b: 1}) - k**2) == 0 and sp.simplify(ea.subs({a: 1, b: 1}) - m**2) == 0 and sp.simplify(Dl2.subs({a: 1, b: 1}) - m**2) == 0)
check("a10 a=1, b=-1: eps = -m^2, u^2 = 0, Rang 1", sp.simplify(ea.subs({a: 1, b: -1}) + m**2) == 0
      and sp.simplify(u2.subs({a: 1, b: -1})) == sp.zeros(2) and u.subs({a: 1, b: -1}).rank() == 1)
u_a0 = u.subs(a, 0); u_b0 = u.subs(b, 0)
check("a11 a=0: eps = 0, D diagonal, u^2 = m^4 b^4/4 (Rang 2 fuer b != 0), Frequenzen k^2, k^2 - m^2 b^2",
      sp.simplify(ea.subs(a, 0)) == 0 and Dm.subs(a, 0).is_diagonal() and sp.simplify(u2.subs(a, 0)[0, 0] - m**4 * b**4 / 4) == 0
      and sp.simplify(Dm.subs(a, 0)[1, 1] - (k**2 - m**2 * b**2)) == 0)
check("a12 b=0: eps = 0, D diagonal, u^2 = m^4 a^4/4, Frequenzen k^2 + m^2 a^2, k^2",
      sp.simplify(ea.subs(b, 0)) == 0 and Dm.subs(b, 0).is_diagonal() and sp.simplify(u2.subs(b, 0)[0, 0] - m**4 * a**4 / 4) == 0
      and sp.simplify(Dm.subs(b, 0)[0, 0] - (k**2 + m**2 * a**2)) == 0)
# getrennte Potentiale
Lsep = (sp.Rational(1, 2) * (qM.diff(t)**2 - k**2 * qM**2) - sp.Rational(1, 2) * (qT.diff(t)**2 - k**2 * qT**2)
        - sp.Rational(1, 2) * m**2 * qM**2 - sp.Rational(1, 2) * m**2 * qT**2)
es_ = euler_equations(Lsep, [qM, qT], t)
acc2 = sp.solve([e.lhs - e.rhs for e in es_], [qM.diff(t, 2), qT.diff(t, 2)], dict=True)[0]
Dsep = sp.simplify(-sp.Matrix([acc2[qM.diff(t, 2)], acc2[qT.diff(t, 2)]]).subs({qM: x1, qT: x2}).jacobian([x1, x2]))
usep = sp.simplify(Dsep - Dsep.trace() / 2 * I2)
check("a13 getrennte Potentiale 1/2 m^2 qM^2 + 1/2 m^2 qT^2: D diagonal, eps = 0, omega^2 = k^2 + m^2 und k^2 - m^2, u^2 = m^4",
      Dsep == sp.diag(k**2 + m**2, k**2 - m**2) and sp.simplify((usep[0, 1] - usep[1, 0]) / 2) == 0
      and sp.simplify(usep * usep - m**4 * I2) == sp.zeros(2))
# lineares Wachstum am Deckel
w = sp.symbols("w")
v0 = sp.Matrix([-2 * sp.I * k / m**2, 0]); v1 = sp.Matrix([1, -1])
qv = sp.exp(sp.I * k * t) * (v0 + t * v1)
resid = sp.simplify(qv.diff(t, 2) + D11 * qv)
check("a14 Deckel a=b=1: q(t) = e^{ikt}(v0 + t v1) mit v1 = (1,-1), v0 = (-2ik/m^2, 0) loest q'' = -D q (Term t e^{ikt}: lineares Wachstum)",
      resid == sp.zeros(2, 1))
# Phi-Schreibweise
Phi = qM + sp.I * qT
kin = sp.Rational(1, 2) * sp.re(sp.expand(Phi.diff(t)**2 - k**2 * Phi**2))
qMr, qTr = sp.symbols("qMr qTr", real=True)
dMr, dTr = sp.symbols("dMr dTr", real=True)
Ph = qMr + sp.I * qTr; Phd = dMr + sp.I * dTr
kin_ = sp.Rational(1, 2) * sp.re(sp.expand(Phd**2 - k**2 * Ph**2))
check("a15 Phi = qM + i qT: kinetischer Teil 1/2 Re(Phi'^2 - k^2 Phi^2) = 1/2(qM'^2 - k^2 qM^2) - 1/2(qT'^2 - k^2 qT^2)",
      sp.simplify(kin_ - sp.Rational(1, 2) * (dMr**2 - k**2 * qMr**2 - dTr**2 + k**2 * qTr**2)) == 0)
check("a16 (qM + qT)^2 = 2 (Re e^{-i pi/4} Phi)^2, also V = m^2 (Re e^{-i pi/4} Phi)^2 fuer a=b=1",
      sp.simplify(sp.re(sp.expand(sp.exp(-sp.I * sp.pi / 4) * Ph)) - (qMr + qTr) / sp.sqrt(2)) == 0
      and sp.simplify(2 * ((qMr + qTr) / sp.sqrt(2))**2 - (qMr + qTr)**2) == 0)
# Uebersetzung
be, xx = sp.symbols("beta x", positive=True)
et = sp.symbols("eta", positive=True)
R = ((1 + be**2) / (1 - be**2))**2                     # (omega_M/omega_T)^2 = cosh^2 2eta
x_of_b = (1 + be**4) / (2 * be**2)
check("a17 omega_M^2/omega_T^2 = (k^2+m^2)/(k^2-m^2) = cosh^2(2 eta) mit tanh eta = beta  =>  x = k^2/m^2 = (1+beta^4)/(2 beta^2)",
      sp.simplify((x_of_b + 1) / (x_of_b - 1) - R) == 0
      and sp.simplify((sp.cosh(2 * et) - (1 + sp.tanh(et)**2) / (1 - sp.tanh(et)**2)).rewrite(sp.exp)) == 0)
check("a18 eps/omega_T^2 = m^2/(k^2-m^2) = 1/(x-1) = 2 beta^2/(1-beta^2)^2 = 1/2 sinh^2(2 eta)",
      sp.simplify(1 / (x_of_b - 1) - 2 * be**2 / (1 - be**2)**2) == 0
      and sp.simplify((sp.sinh(2 * et) - 2 * sp.tanh(et) / (1 - sp.tanh(et)**2)).rewrite(sp.exp)) == 0)
xN = (1 + beta4**4) / (2 * beta4**2)
epsN = 1 / (xN - 1)
print(f"   Kettenpunkt beta_4 = {mp.nstr(beta4, 15)}: x = k^2/m^2 = {mp.nstr(xN, 10)}, k/m = {mp.nstr(mp.sqrt(xN), 10)}, "
      f"eps/omega_T^2 = m^2/(k^2-m^2) = {mp.nstr(epsN, 10)}, 2x = {mp.nstr(2 * xN, 10)}")
check("a19 Kettenpunkt: eps/omega_T^2 = 1,238652 (H560) auf 6 Stellen", abs(epsN - mp.mpf("1.238652")) < 1e-6, f"({mp.nstr(epsN, 9)})")
check("a20 x >= 1 fuer alle beta in (0,1) (AM-GM), x(0,05) und x(0,99) endlich",
      bool(sp.simplify(x_of_b - 1 - (1 - be**2)**2 / (2 * be**2)) == 0) and all(((1 + bb**4) / (2 * bb**2)) >= 1 for bb in np.linspace(0.05, 0.99, 400)))

# =============================================================== Teil c
print("\n=== Teil c: kappa(beta) * L(beta) = 2 pi n + s tau0, kappa nach U2 (k/m = sqrt x) bzw. U1 (2 k^2/m^2 = 2x) ===")
LENS = [("Ring 2pi/beta", lambda bb: 2 * np.pi / bb, lambda bb: TWO_PI / bb),
        ("Blatt 4pi/beta", lambda bb: 4 * np.pi / bb, lambda bb: 2 * TWO_PI / bb),
        ("Meridian 2pi", lambda bb: 2 * np.pi + 0 * bb, lambda bb: TWO_PI),
        ("Ganghoehe pi", lambda bb: np.pi + 0 * bb, lambda bb: mp.pi),
        ("Tiefe ln3/2", lambda bb: np.log(3) / 2 + 0 * bb, lambda bb: mp.log(3) / 2)]
UNITS = [("U2", lambda bb: np.sqrt((1 + bb**4) / (2 * bb**2)), lambda bb: mp.sqrt((1 + bb**4) / (2 * bb**2))),
         ("U1", lambda bb: (1 + bb**4) / bb**2, lambda bb: (1 + bb**4) / bb**2)]
tau_f = float(tau0)
grid = np.linspace(0.05, 0.99, 94001)
sols = []   # (L, U, s, n, beta)
for ln, Lf, Lm in LENS:
    for un, Kf, Km in UNITS:
        val = Kf(grid) * Lf(grid)
        for s in (+1, -1):
            for n in range(0, 13):
                tgt = 2 * np.pi * n + s * tau_f
                g = val - tgt
                idx = np.where(np.sign(g[:-1]) * np.sign(g[1:]) < 0)[0]
                for i in idx:
                    r0 = brentq(lambda z: Kf(z) * Lf(z) - tgt, grid[i], grid[i + 1], xtol=1e-15)
                    r = mp.findroot(lambda z: Km(z) * Lm(z) - (2 * mp.pi * n + s * tau0), mp.mpf(r0))
                    sols.append((ln, un, s, n, r))
print(f"   Zahl aller Loesungen (beta in (0,05; 0,99), 5 L x 2 U x 2 s x n=0..12 = 260 Gleichungen): {len(sols)}")
print("   Tabelle (L | U | s | n | beta):")
for sl in sorted(sols, key=lambda z: z[4]):
    inw = W1 <= sl[4] <= W2
    print(f"     {sl[0]:15s} {sl[1]} s={'+' if sl[2] > 0 else '-'} n={sl[3]:2d}  beta = {mp.nstr(sl[4], 12)}{'   <-- IM FENSTER' if inw else ''}")
hits = [sl for sl in sols if W1 <= sl[4] <= W2]
wid = float(W2 - W1)
N_03_08 = sum(1 for sl in sols if 0.3 < sl[4] < 0.8)
N_loc = sum(1 for sl in sols if abs(float(sl[4]) - float(beta4)) < 0.05)
exp_glob = N_03_08 * wid / 0.5
exp_loc = N_loc / 0.1 * wid
print(f"   Fensterbreite {wid:.5f}; Loesungen in (0,3; 0,8): {N_03_08} -> Zufallserwartung {exp_glob:.4f} Treffer")
print(f"   Loesungen in beta_4 +- 0,05: {N_loc} (lokale Dichte {N_loc / 0.1:.1f} je Einheit) -> Zufallserwartung {exp_loc:.4f} Treffer")
print(f"   Treffer im Fenster (0,54907; 0,54978): {len(hits)}")
for h in hits:
    print(f"     TREFFER: L = {h[0]}, U = {h[1]}, s = {h[2]:+d}, n = {h[3]}, beta = {mp.nstr(h[4], 12)}")
print("   Fuenf naechste Loesungen zum Fenster:")
def wdist(sl):
    bb = sl[4]
    return 0 if W1 <= bb <= W2 else min(abs(bb - W1), abs(bb - W2))
for sl in sorted(sols, key=wdist)[:5]:
    print(f"     {sl[0]:15s} {sl[1]} s={'+' if sl[2] > 0 else '-'} n={sl[3]:2d} beta = {mp.nstr(sl[4], 10)}  Abstand zum Fenster {mp.nstr(wdist(sl), 4)}")
# Kontrollen (Handwerte der Vorab-Notiz, nicht blind)
print("   Kontrollen der Handwerte aus der Vorab-Notiz:")
def find(L, U, s, n):
    return [float(sl[4]) for sl in sols if sl[0].startswith(L) and sl[1] == U and sl[2] == s and sl[3] == n]
for (L, U, s, n, hand, tol) in [("Ring", "U2", +1, 2, 0.691, 5e-4), ("Ring", "U2", +1, 3, 0.527, 5e-4), ("Ring", "U2", +1, 4, 0.445, 5e-4),
                                ("Ring", "U2", -1, 2, 0.560, 5e-4), ("Ring", "U2", -1, 3, 0.464, 5e-4), ("Ring", "U1", +1, 7, 0.5475, 5e-4)]:
    f = find(L, U, s, n)
    ok = any(abs(v - hand) < tol for v in f)
    check(f"c-Kontrolle {L} {U} s={s:+d} n={n}: Hand {hand}", ok, f"(Rechnung: {[round(v, 5) for v in f]})")
check("c-Kontrolle: alle Handwerte ausserhalb des Fensters", all(not (W1 <= v <= W2) for v in sum([find("Ring", "U2", 1, 2), find("Ring", "U2", 1, 3), find("Ring", "U2", 1, 4), find("Ring", "U2", -1, 2), find("Ring", "U2", -1, 3), find("Ring", "U1", 1, 7)], []) ))
crit_c = (len(hits) > 0) and (exp_glob <= 1) and (exp_loc <= 1)
print(f"[KRITERIUM] H562c: Treffer im Fenster: {'ja' if hits else 'nein'} ({len(hits)}); Zufallserwartung global {exp_glob:.4f}, lokal {exp_loc:.4f}; "
      f"Kriterium {'erfuellt' if crit_c else 'NICHT erfuellt'}")

# =============================================================== Teil d (Bericht)
print("\n=== Teil d (Bericht, kein Kriterium) ===")
Lpos = (sp.Rational(1, 2) * (qM.diff(t)**2 - k**2 * qM**2) + sp.Rational(1, 2) * (qT.diff(t)**2 - k**2 * qT**2)
        - sp.Rational(1, 2) * m**2 * (a * qM + b * qT)**2)
ep = euler_equations(Lpos, [qM, qT], t)
accp = sp.solve([e.lhs - e.rhs for e in ep], [qM.diff(t, 2), qT.diff(t, 2)], dict=True)[0]
Dp = sp.simplify(-sp.Matrix([accp[qM.diff(t, 2)], accp[qT.diff(t, 2)]]).subs({qM: x1, qT: x2}).jacobian([x1, x2]))
evp = sp.solve(sp.Eq(sp.det(Dp - sp.Symbol("lam") * I2), 0), sp.Symbol("lam"))
print("   beide kinetischen Vorzeichen positiv, gleiches Potential: D =", Dp.tolist(), "; symmetrisch:", Dp == Dp.T)
check("d1 D symmetrisch, Frequenzquadrate k^2 und k^2 + m^2 (a^2 + b^2)",
      Dp == Dp.T and same_set(evp, [k**2, k**2 + m**2 * (a**2 + b**2)]))
check("d2 K_St = 4 eps / Delta = 4 m^2 / (2 m^2) = 2 am Deckel (a=b=1, Stelle mit negativem T-Vorzeichen)",
      sp.simplify(4 * ea.subs({a: 1, b: 1}) / (2 * Dl2.subs({a: 1, b: 1})) - 2) == 0)
sinh2 = mp.sinh(2 * mp.atanh(beta4))
print(f"   eps/omega_T^2 am Kettenpunkt = {mp.nstr(epsN, 10)} (= 1/2 sinh^2 2eta = {mp.nstr(sinh2**2 / 2, 10)}); k771-Fall (positive Vorzeichen): ")
print("   omega_2^2 = k^2 + m^2(a^2+b^2) = k^2 + 2m^2 (a=b=1), also omega_2^2/omega_1^2 = 1 + 2/x =",
      mp.nstr(1 + 2 / xN, 8), "bei beta_4; kein Deckel (D symmetrisch diagonalisierbar, u^2 = Delta^2/4 + eps_s^2 > 0 ausser m = 0).")
print("   Nebeneinander (keine Suche, kein Urteil):")
print(f"     (C) aus H543: C_req = 0,06504 / 0,33483 omega_T^2 (k771-konform, Var. b, eps = 1/2 / 1) bzw. 0,0379 / 0,1814 omega_T^2 (Var. a)")
print(f"     (T_U) aus H543: T_U,req = 2,1572 omega_T^-1")
print(f"     hier: eps/omega_T^2 = {mp.nstr(epsN, 8)}; U2-Zeit 1/m = 1/sqrt(eps) in 1/omega_T: {mp.nstr(1 / mp.sqrt(epsN), 8)}; "
      f"U1-Zeit 2k/m^2 = 2 sqrt(x/eps): {mp.nstr(2 * mp.sqrt(xN / epsN), 8)} (k829: 0,8985 / 2,4159)")

print(f"\nSUMME: {PASS} PASS, {FAIL} FAIL (Kriteriumszeile H562c getrennt oben; Zaehler enthaelt nur Rechenpruefungen)")
