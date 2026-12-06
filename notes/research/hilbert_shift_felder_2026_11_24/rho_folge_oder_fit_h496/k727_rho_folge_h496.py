"""k727 (H496): Ist rho = 0,9993 im vollen Modell eine Folge oder ein Fit?  K0-K5 (Rechenteil) gemaess Vorab_H496.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k727_rho_folge_h496.py > k727_out.txt
Sympy (exakt) fuer die Spuren und die Determinante; mpmath (40 Stellen) fuer die Seed-Fits; numpy/scipy (strenge Toleranzen) fuer den Fit an die gemessenen Massen.
Definitionen des Bestands (Cmat, E1, E2, phi_from_masses, P0) aus k525_modell.py, per relativem Pfad geladen (wie k658/k726). Keine absoluten Pfade.
"""
import math, os, sys
import numpy as np
import sympy as sp
from mpmath import mp, mpf, mpc, matrix, sqrt, cos, sin, pi, findroot, nstr, acos, polyroots
from scipy.optimize import least_squares, brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "abhaengigkeiten_modellgroessen_k525"))
import k525_modell as km

mp.dps = 40
deg = np.degrees; rad = np.radians
s_ = lambda x, n=10: nstr(x, n)
P0 = km.P0
ME_, MMU_, MTAU_ = P0["me"], P0["mmu"], P0["mtau"]
X0 = P0["phi"]
print("=" * 118); print("H496 (k727)  rho = 0,9993: Folge oder Fit?  K0-K5 (Rechenteil) gemaess Vorab_H496.md (ohne Urteil)"); print("=" * 118)

# ============================================================================================== K1 symbolisch (sympy, exakt)
print("\nK1 (sympy, exakt): Spuren, Determinante, Hermitizitaet")
rho, d, kap, a, sg = sp.symbols("rho delta kappa a s", real=True)
R2s, R3s = sp.sqrt(2), sp.sqrt(3)
def Es(i, j):
    M = sp.zeros(3, 3); M[i, j] = 1; return M
Ts = sp.Matrix([[0, 0, 1], [-1, 0, 0], [0, -1, 0]])
K2s = sp.I * (-Es(0, 1) + Es(1, 0) + Es(1, 2) - Es(2, 1)) / R2s
E1s = K2s / R2s
E2s = sp.I * (Es(0, 1) - Es(1, 0) + Es(1, 2) - Es(2, 1)) / (2 * R3s) - sp.I * (Es(0, 2) - Es(2, 0)) / R3s
Cs = sp.eye(3) + rho / R2s * (sp.exp(sp.I * d) * Ts + sp.exp(-sp.I * d) * Ts * Ts)
Ps = sg * kap * (sp.cos(a) * E1s + sp.sin(a) * E2s)
Ms = Cs + Ps
simp = lambda x: sp.simplify(sp.expand_complex(sp.expand(x)))
print(f"  T^3 = 1: {Ts**3 == sp.eye(3)};  E1, E2 hermitesch: {E1s.is_hermitian}, {E2s.is_hermitian};  C hermitesch: {simp((Cs - Cs.H).norm()**2) == 0};  M = C + P hermitesch (s^2 = 1 gesetzt, s, kappa, a reell): {simp((Ms - Ms.H).norm()**2) == 0}")
tr = {}
for nm, x in [("Spur(C)", Cs.trace()), ("Spur(P)", Ps.trace()), ("Spur(C^2)", (Cs * Cs).trace()), ("Spur(C P)", (Cs * Ps).trace()), ("Spur(P^2)", (Ps * Ps).trace()),
              ("Spur(E1^2)", (E1s * E1s).trace()), ("Spur(E2^2)", (E2s * E2s).trace()), ("Spur(E1 E2)", (E1s * E2s).trace()),
              ("Spur(M)", Ms.trace()), ("Spur(M^2)", (Ms * Ms).trace()), ("Spur(M^3)", (Ms * Ms * Ms).trace())]:
    tr[nm] = simp(x); print(f"  {nm:12s} = {tr[nm]}")
detM = simp(Ms.det())
detM_s1 = sp.simplify(detM.subs(sg ** 2, 1))
print(f"  det(M)       = {detM}")
print(f"  (mit s^2 = 1) = {detM_s1}   -> kein Term in a und keine Abhaengigkeit von s: a und s gehen in das Spektrum nicht ein")
print(f"  det(C(rho, delta)) = {simp(Cs.det())}")
# Bedingung K_M = 2/3
Kc = sp.simplify(tr["Spur(C^2)"] / tr["Spur(C)"] ** 2)
KM = sp.simplify(tr["Spur(M^2)"].subs(sg ** 2, 1) / tr["Spur(M)"] ** 2)
print(f"  K_C = Spur(C^2)/Spur(C)^2 = {Kc};   K_M = Spur(M^2)/Spur(M)^2 = {KM}")
sol_rho2 = sp.solve(sp.Eq(KM, sp.Rational(2, 3)), rho ** 2)
print(f"  K_M = 2/3  <=>  rho^2 = {sol_rho2}   (geschlossen, unabhaengig von delta, a, s)  =>  c = 1/3, rho = sqrt(1 - kappa^2/3)")
print(f"  Entwicklung: rho - 1 = {sp.series(sp.sqrt(1 - kap ** 2 / 3) - 1, kap, 0, 6)}  (fuehrend -kappa^2/6)")
xx_ = sp.symbols("x", real=True)
print(f"  mit kappa = lam*6*sqrt(2/3)*sin(x/2), lam = 2/3:  kappa^2 = {sp.simplify((sp.Rational(2,3)*6*sp.sqrt(sp.Rational(2,3))*sp.sin(xx_/2))**2)},  rho^2 = 1 - (32/9) sin^2(x/2) mit x = phi: {sp.simplify(1 - (sp.Rational(2,3)*6*sp.sqrt(sp.Rational(2,3))*sp.sin(xx_/2))**2/3)}")
# Determinantenbedingung in x = cos delta
x_ = sp.symbols("x", real=True)
rho_cf = sp.sqrt(1 - kap ** 2 / 3)
Dseed = sp.symbols("D", real=True)
eq_det = sp.simplify(detM_s1.subs(rho, rho_cf) - Dseed)
print(f"  det M(rho_cf) - D = {sp.simplify(eq_det)}")
cond = sp.simplify(sp.expand((eq_det + 0) * 2 / sp.sqrt(2)))
print(f"  mit D = det der Seed-Eigenwerte = -1/2 + cos(3 theta)/sqrt2 (= det C(1, theta)):  rho^3 cos(3 delta) + (kappa^2 rho/2) cos(delta) = cos(3 theta)  [Probe unten, numerisch und exakt]")
chk = sp.simplify(sp.expand(detM_s1.subs(rho, rho_cf) - (-sp.Rational(1, 2)) - (sp.sqrt(2) / 2) * (rho_cf ** 3 * sp.cos(3 * d) + kap ** 2 * rho_cf / 2 * sp.cos(d))))
print(f"  exakte Probe  det M(rho_cf) + 1/2 - (sqrt2/2)[rho^3 cos3d + kappa^2 rho/2 cos d] = {chk}")

# ============================================================================================== Bausteine numerisch
def Cn(r, dl): return km.Cmat(r, dl)
def kappa_of(x): return P0["lam"] * 6 * math.sqrt(2 / 3) * math.sin(x / 2)
def a_of(x, a0=None, edge=-1): return math.radians(-P0["a0"]) + edge * x / 2
def Pn(x, sgn=1, t=1.0, a=None):
    k = kappa_of(x); aa = a_of(x) if a is None else a
    return t * sgn * k * (math.cos(aa) * km.E1 + math.sin(aa) * km.E2)

def fit_masses(P, masses, d0, r0=1.0):
    sq = np.sqrt(np.array(masses)); tgt = sq / sq[2]
    f = lambda q: np.sort(abs(np.linalg.eigvalsh(Cn(q[0], q[1]) + P)))
    res = lambda q: (f(q)[:2] / f(q)[2] - tgt[:2]) / tgt[:2]
    r = least_squares(res, [r0, d0], xtol=1e-15, ftol=1e-15, gtol=1e-15)
    if np.max(abs(r.fun)) > 1e-11: return None
    rr, dd = r.x
    if rr < 0: rr, dd = -rr, dd + math.pi
    return rr, dd % (2 * math.pi)

def Kmass_from_eigs(ev): ev = np.sort(abs(np.array(ev, float))); return (ev ** 2).sum() / ev.sum() ** 2
def KM_from_eigs(ev): ev = np.array(ev, float); return (ev ** 2).sum() / ev.sum() ** 2

# ============================================================================================== K0
print("\n" + "=" * 118 + "\nK0  voller Fit an die gemessenen Massen (me, mmu, mtau aus P0 = k525_modell)\n" + "=" * 118)
KAP0 = kappa_of(X0); A0 = a_of(X0)
print(f"  P0: lam = {P0['lam']}, phi = x = {X0}, a0 = {P0['a0']} Grad, a = -a0 - x/2 = {deg(A0):.6f} Grad;  kappa = lam*6*sqrt(2/3)*sin(x/2) = {KAP0:.12f}  (kappa^2 = {KAP0**2:.10e})")
print(f"  Massen (MeV): {ME_}, {MMU_}, {MTAU_}")
MEAS = (ME_, MMU_, MTAU_)
FIT_M = {}
for sgn in (+1, -1):
    r = fit_masses(Pn(X0, sgn), MEAS, km.START_D)
    FIT_M[sgn] = r
    print(f"  s = {sgn:+d}: rho = {r[0]:.10f}, delta_e = {deg(r[1]):.6f} Grad   (Start START_D = {deg(km.START_D):.4f} Grad)")
RHO_M, DEL_M = FIT_M[+1]
ev_m = np.linalg.eigvalsh(Cn(RHO_M, DEL_M) + Pn(X0))
print(f"  Soll: rho = 0,9993004, delta_e = 132,6377 Grad  ->  Abweichung rho: {RHO_M - 0.9993004:+.2e}, delta_e: {deg(DEL_M) - 132.6377:+.2e} Grad  (Rundung der Sollwerte)")
print(f"  Eigenwerte von M am Fitpunkt: {ev_m}  alle > 0: {bool(np.all(ev_m > 0))};  Summe = {ev_m.sum():.12f}")
print(f"  K der gemessenen Massen: K = (sum m)/(sum sqrt m)^2 = {(np.array(MEAS).sum())/ (np.sqrt(np.array(MEAS)).sum())**2:.10f} (K - 2/3 = {(np.array(MEAS).sum())/ (np.sqrt(np.array(MEAS)).sum())**2 - 2/3:+.3e})")
print(f"  K_M am Fitpunkt = Spur(M^2)/9 = {KM_from_eigs(ev_m):.10f} (K_M - 2/3 = {KM_from_eigs(ev_m) - 2/3:+.3e});  Kmass aus |lambda| = {Kmass_from_eigs(ev_m):.10f}")
print(f"  rho_cf(kappa) = sqrt(1 - kappa^2/3) = {math.sqrt(1 - KAP0**2/3):.10f};  rho_fit - rho_cf = {RHO_M - math.sqrt(1 - KAP0**2/3):+.3e}  (Fit an gemessene Massen, K der Massen nicht exakt 2/3)")

# ============================================================================================== K1 numerisch: Seed-Massen
print("\n" + "=" * 118 + "\nK1/K2  Seed-Massen aus K = 2/3 exakt, phi aus m_e/m_mu (rho = 1), Skala aus m_mu; mpmath 40 Stellen\n" + "=" * 118)
R2 = sqrt(mpf(2))
def lam_b(th, k): return 1 + R2 * cos(th + 2 * pi * k / 3)
ratio_em = mpf(ME_) / mpf(MMU_)
th_seed = findroot(lambda t: (lam_b(t, 1) / lam_b(t, 2)) ** 2 - ratio_em, mpf("0.2222"), tol=mpf(10) ** -38)
phi_seed = pi / 12 - th_seed
phi_km = km.phi_from_masses(ME_, MMU_, 2.0 / 3.0)
print(f"  theta (ungestoerte Form, K = 2/3, m_e/m_mu = {ME_}/{MMU_}) = {s_(th_seed, 25)};  phi_seed = pi/12 - theta = {s_(phi_seed, 20)}")
print(f"  phi_from_masses (k525, scipy) = {phi_km:.15f}; Differenz zu mpmath {float(phi_km - phi_seed):+.2e};  P0['phi'] = {X0} (Differenz {X0 - float(phi_seed):+.2e})")
lE, lM, lT = lam_b(th_seed, 1), lam_b(th_seed, 2), lam_b(th_seed, 0)
print(f"  Seed-Eigenwerte (sqrt m_j ~ 1 + sqrt2 cos(theta + 2 pi k/3), k = 1, 2, 0): {s_(lE,15)}, {s_(lM,15)}, {s_(lT,15)}; Summe = {s_(lE+lM+lT,15)}; Summe Quadrate = {s_(lE**2+lM**2+lT**2,15)} (6 <=> K = 2/3)")
mm_seed = mpf(MMU_); me_seed = mm_seed * (lE / lM) ** 2; mt_seed = mm_seed * (lT / lM) ** 2
print(f"  Skala aus m_mu: m_e = {s_(me_seed,12)}, m_mu = {s_(mm_seed,12)}, m_tau(Koide) = {s_(mt_seed,12)} MeV  (gemessen {MTAU_} +- 0.09: {float(mt_seed) - MTAU_:+.4f} MeV = {(float(mt_seed) - MTAU_)/0.09:+.3f} sigma)")
mt2 = mpf(MTAU_); mm2 = mt2 * (lM / lT) ** 2; me2 = mt2 * (lE / lT) ** 2
print(f"  Kontrolle Skala aus m_tau = {MTAU_}: m_mu = {s_(mm2,12)} (gem. {MMU_}), m_e = {s_(me2,12)} (gem. {ME_}); m_tau/m_mu Koide {s_(mt_seed/mm_seed,12)} (Skala unabhaengig)")
KSEED = mpf(float(KAP0))
kap_seed = P0["lam"] * 6 * math.sqrt(2 / 3) * math.sin(float(phi_seed) / 2)
kap_seed_mp = mpf(2) / 3 * 6 * sqrt(mpf(2) / 3) * sin(phi_seed / 2)
a_seed = -mp.radians(30) - phi_seed / 2
print(f"  kappa_seed = lam*6*sqrt(2/3)*sin(phi_seed/2) = {s_(kap_seed_mp, 20)} (kappa^2 = {s_(kap_seed_mp**2, 12)});  a = -30 Grad - phi/2 = {s_(mp.degrees(a_seed), 12)} Grad;  x = phi = {s_(phi_seed, 12)}")

# mpmath-Matrizen
T3 = matrix([[0, 0, 1], [-1, 0, 0], [0, -1, 0]])
def Em(i, j):
    M = matrix(3, 3); M[i, j] = 1; return M
Ij = mpc(0, 1)
K2m = Ij * (-Em(0, 1) + Em(1, 0) + Em(1, 2) - Em(2, 1)) / R2
E1m = K2m / R2
E2m = Ij * (Em(0, 1) - Em(1, 0) + Em(1, 2) - Em(2, 1)) / (2 * sqrt(mpf(3))) - Ij * (Em(0, 2) - Em(2, 0)) / sqrt(mpf(3))
Id3 = mp.eye(3)
def Cm(r, dl): return Id3 + r / R2 * (mp.expj(dl) * T3 + mp.expj(-dl) * T3 * T3)
def Pm(kp, aa, sgn=1): return sgn * kp * (cos(aa) * E1m + sin(aa) * E2m)
def evm(r, dl, kp, aa, sgn=1):
    M = Cm(r, dl) + Pm(kp, aa, sgn)
    ev = mp.eigh(M, eigvals_only=True)
    return sorted([ev[i] for i in range(3)], key=lambda z: abs(z))
# Konsistenz mit numpy-Definition
Mn = Cn(0.97, 1.3) + Pn(X0); Mm = Cm(mpf("0.97"), mpf("1.3")) + Pm(mpf(KAP0), mpf(float(A0)))
print(f"  Konsistenz mpmath-Matrizen vs km.Cmat/E1/E2: max |Delta| = {max(abs(complex(Mm[i,j]) - Mn[i,j]) for i in range(3) for j in range(3)):.2e}")

closed_rho = sqrt(1 - kap_seed_mp ** 2 / 3)
theta = th_seed
print("\n  Seed-Fit (mpmath, Eigenwert-Verhaeltnisse e/tau, mu/tau, rho und delta frei), Klassen delta ~ theta + {0, 120, 240} Grad, beide Vorzeichen s:")
SEEDFIT = {}
for sgn in (+1, -1):
    for cls in (0, 1, 2):
        f = lambda r, dl: (lambda ev: (ev[0] / ev[2] - lE / lT, ev[1] / ev[2] - lM / lT))(evm(r, dl, kap_seed_mp, a_seed, sgn))
        sol = findroot(f, (mpf(1), theta + 2 * pi * cls / 3), tol=mpf(10) ** -35, maxsteps=100)
        r_, d_ = sol[0], sol[1]
        ev = evm(r_, d_, kap_seed_mp, a_seed, sgn)
        SEEDFIT[(sgn, cls)] = (r_, d_, ev)
        print(f"   s = {sgn:+d}, Klasse {cls}: rho = {s_(r_, 22)}, delta_e = {s_(mp.degrees(d_) % 360, 18)} Grad; Eigenwerte {[s_(e,12) for e in ev]} (alle > 0: {all(e > 0 for e in ev)}, Summe {s_(sum(ev),14)})")
        print(f"      rho - sqrt(1 - kappa^2/3) = {s_(r_ - closed_rho, 4)} (gefordert < 1e-12: {abs(r_ - closed_rho) < mpf(10)**-12});  Eigenwerte - Seed: {[s_(ev[0]-lE,3), s_(ev[1]-lM,3), s_(ev[2]-lT,3)]}")
RS, DS, EVS = SEEDFIT[(+1, 1)]
print(f"  => rho_seed (Klasse der Messung, delta_e ~ 132,6 Grad) = {s_(RS, 20)};  1 - rho_seed = {s_(1 - RS, 10)};  kappa^2/6 = {s_(kap_seed_mp**2/6, 10)};  geschlossene Form sqrt(1 - kappa^2/3) = {s_(closed_rho, 20)};  Rest = {s_(RS - closed_rho, 4)}")
print(f"     K_M(seed) = Spur(M^2)/9 = {s_(sum(e**2 for e in EVS)/9, 20)} (2/3 = {s_(mpf(2)/3,20)})")

# K2: delta aus der Determinantenbedingung
print("\nK2  delta_e: geschlossene Bedingung  rho^3 cos(3 delta) + (kappa^2 rho/2) cos(delta) = cos(3 theta)  mit rho = sqrt(1 - kappa^2/3), in x = cos(delta) ein Polynom 3. Grades:")
rr = closed_rho; k2 = kap_seed_mp ** 2
cub = [4 * rr ** 3, mpf(0), -3 * rr ** 3 + k2 * rr / 2, -cos(3 * theta)]
roots = polyroots(cub, maxsteps=200, extraprec=200)
print(f"  4 rho^3 x^3 + (-3 rho^3 + kappa^2 rho/2) x - cos(3 theta) = 0; Wurzeln x = cos(delta): {[s_(r_,15) for r_ in roots]}")
cls_deltas = sorted([(mp.degrees(acos(mp.re(r_))), mp.re(r_)) for r_ in roots if abs(mp.im(r_)) < mpf(10) ** -30], key=lambda z: z[0])
for dg, xr in cls_deltas:
    print(f"    delta = {s_(dg, 18)} Grad (und {s_(360 - dg, 18)} Grad), cos = {s_(xr, 15)}")
print(f"  Seed-Fit (Klasse 1) delta_e = {s_(mp.degrees(DS) % 360, 18)} Grad; theta = {s_(mp.degrees(theta), 18)} Grad; delta_e - 120 Grad - theta = {s_(mp.degrees(DS) - 120 - mp.degrees(theta), 10)} Grad = {s_(DS - 2*pi/3 - theta, 10)} rad")
delta_closed = min(cls_deltas, key=lambda z: abs(z[0] - mp.degrees(DS)))
print(f"  Wurzel der Determinantenbedingung naechst zur Klasse: {s_(delta_closed[0], 18)} Grad; Rest zum Seed-Fit = {s_(delta_closed[0] - mp.degrees(DS), 4)} Grad")
# Probe: det(M) und Spur(M^3) numerisch
Mseed = Cm(RS, DS) + Pm(kap_seed_mp, a_seed)
print(f"  Probe: det M am Seed-Fit = {s_(mp.re(mp.det(Mseed)), 18)};  Produkt der Seed-Eigenwerte = {s_(lE*lM*lT, 18)};  -1/2 + cos(3 theta)/sqrt2 = {s_(-mpf(1)/2 + cos(3*theta)/R2, 18)}")
print(f"  Probe: Spur(M^3) am Seed-Fit = {s_(mp.re(sum((Mseed*Mseed*Mseed)[i,i] for i in range(3))), 18)};  Summe Seed-Eigenwerte^3 = {s_(lE**3+lM**3+lT**3, 18)}")
# Unterschied Seed - gemessen
print("\n  Unterschied Seed-Fit gegen Fit an gemessene Massen (Klasse der Messung, s = +1):")
print(f"    rho:     seed {s_(RS,14)}  gemessen {RHO_M:.14f}  Differenz seed - gemessen = {float(RS) - RHO_M:+.4e}")
print(f"    delta_e: seed {float(mp.degrees(DS)):.8f} Grad  gemessen {deg(DEL_M):.8f} Grad  Differenz seed - gemessen = {float(mp.degrees(DS)) - deg(DEL_M):+.4e} Grad ({float(DS) - DEL_M:+.4e} rad)")
print("  Unsicherheit aus m_tau = 1776,93 +- 0,09 MeV (gemessene Massen, P bei phi = P0): Fit mit m_tau -/+ 0,09:")
FITU = {}
for nm, mt in (("m_tau-0.09", MTAU_ - 0.09), ("m_tau", MTAU_), ("m_tau+0.09", MTAU_ + 0.09)):
    r = fit_masses(Pn(X0), (ME_, MMU_, mt), DEL_M); FITU[nm] = r
    print(f"    {nm:11s} = {mt:.2f}: rho = {r[0]:.10f}, delta_e = {deg(r[1]):.6f} Grad")
dr = abs(FITU["m_tau-0.09"][0] - FITU["m_tau+0.09"][0]) / 2; dd_ = abs(FITU["m_tau-0.09"][1] - FITU["m_tau+0.09"][1]) / 2
print(f"    => Unsicherheit aus m_tau: sigma(rho) = {dr:.3e}, sigma(delta_e) = {dd_:.3e} rad = {deg(dd_):.3e} Grad")
print(f"    Seed - gemessen in sigma: rho {(float(RS) - RHO_M)/dr:+.3f} sigma, delta_e {(float(DS) - DEL_M)/dd_:+.3f} sigma")
print(f"    (zur Einordnung: der Seed-Fit hat m_tau(Koide) = {s_(mt_seed,10)} MeV, {(float(mt_seed) - MTAU_)/0.09:+.3f} sigma)")
# zusaetzlich: Seed-Massen mit phi = P0 phi (statt phi_seed) -> Rest der geschlossenen Form unabhaengig von phi
kk = mpf(KAP0)
def seed_fit_with_kappa(kp, aa, cls=1):
    f = lambda r, dl: (lambda ev: (ev[0] / ev[2] - lE / lT, ev[1] / ev[2] - lM / lT))(evm(r, dl, kp, aa, 1))
    sol = findroot(f, (mpf(1), theta + 2 * pi * cls / 3), tol=mpf(10) ** -35, maxsteps=100); return sol[0], sol[1]
r_k, d_k = seed_fit_with_kappa(kk, mpf(float(A0)))
print(f"  Variante P mit kappa(P0['phi']) statt kappa(phi_seed): rho = {s_(r_k, 18)}, sqrt(1 - kappa^2/3) = {s_(sqrt(1-kk**2/3), 18)}, Rest = {s_(r_k - sqrt(1-kk**2/3), 3)} (Seed-Massen aus phi_seed unveraendert)")

# Unabhaengigkeit von a (und s)
print("\n  Unabhaengigkeit von a und s (numerisch, Seed-Fit-Eigenwerte bei gleichem (rho, delta)):")
for aa_deg in (0, 30, 77.7, -123.4):
    ev = evm(RS, DS, kap_seed_mp, mp.radians(aa_deg), 1)
    ev2 = evm(RS, DS, kap_seed_mp, mp.radians(aa_deg), -1)
    print(f"    a = {aa_deg:8.2f} Grad: max|Eigenwert - Seed| s=+1: {s_(max(abs(ev[0]-lE),abs(ev[1]-lM),abs(ev[2]-lT)),3)};  s=-1: {s_(max(abs(ev2[0]-lE),abs(ev2[1]-lM),abs(ev2[2]-lT)),3)}")

# ============================================================================================== K3
print("\n" + "=" * 118 + "\nK3  alle Loesungen (rho > 0, delta_e in [0, 360)) zu den Seed-Massen\n" + "=" * 118)
sE, sM, sT = float(lE), float(lM), float(lT)
SEEDV = np.array([sE, sM, sT]); SEEDTGT = SEEDV / sT
kp_f = float(kap_seed_mp); a_f = float(a_seed); xs = float(phi_seed)
def evals_num(r, dl, t=1.0, sgn=1): return np.linalg.eigvalsh(Cn(r, dl) + t * sgn * kp_f * (math.cos(a_f) * km.E1 + math.sin(a_f) * km.E2))
def fit_seed(P, d0, r0):
    f = lambda q: np.sort(abs(np.linalg.eigvalsh(Cn(q[0], q[1]) + P)))
    res = lambda q: (f(q)[:2] / f(q)[2] - SEEDTGT[:2]) / SEEDTGT[:2]
    r = least_squares(res, [r0, d0], xtol=1e-15, ftol=1e-15, gtol=1e-15)
    if np.max(abs(r.fun)) > 1e-9: return None
    rr, dd = r.x
    if rr < 0: rr, dd = -rr, dd + math.pi
    return rr, deg(dd) % 360.0
print("  (A) Raster wie H429 `solutions` (7,5-Grad-Raster x rho0 in {0.5, 1, 1.5} + benannte Starts), s = +1:")
Pn1 = kp_f * (math.cos(a_f) * km.E1 + math.sin(a_f) * km.E2)
sols = {}
starts = [rad(x) for x in np.arange(0, 360, 7.5)] + [km.START_D, km.START_D - 2 * math.pi / 3, km.START_D + 2 * math.pi / 3, math.pi / 12 - xs, -km.START_D, -(math.pi / 12 - xs)]
for d0 in starts:
    for r0 in (0.5, 1.0, 1.5, 2.0, 2.5):
        try: r = fit_seed(Pn1, d0, r0)
        except Exception: r = None
        if r is None: continue
        sols[(round(r[0], 5), round(r[1], 3) % 360.0)] = r
RAST = sorted(sols.values(), key=lambda z: (z[0], z[1]))
for r in RAST:
    ev = evals_num(r[0], rad(r[1]))
    print(f"    rho = {r[0]:.8f}, delta_e = {r[1]:10.5f} Grad, Eigenwerte {np.round(ev, 5)}, Summe {ev.sum():.6f}, Vorzeichen {''.join('+' if e > 0 else '-' for e in ev)}")
print(f"    Anzahl Raster-Loesungen: {len(RAST)}; nach rho: " + ", ".join(f"{k}: {sum(1 for r in RAST if round(r[0],3)==k)}" for k in sorted(set(round(r[0], 3) for r in RAST))))
sols_h = {}
for d0 in starts:
    for r0 in (0.5, 1.0, 1.5):
        try: r = fit_seed(Pn1, d0, r0)
        except Exception: r = None
        if r is None: continue
        sols_h[(round(r[0], 5), round(r[1], 3) % 360.0)] = r
print(f"    Mit genau den Start-rho0 von H429 {{0.5, 1, 1.5}}: {len(sols_h)} Loesungen, nach rho: " + ", ".join(f"{k}: {sum(1 for r in sols_h.values() if round(r[0],3)==k)}" for k in sorted(set(round(r[0], 3) for r in sols_h.values()))) + "  (rho0 = 2, 2.5 ergaenzt die fehlenden des rho ~ 2,19-Zweigs)")

print("\n  (B) exakt: Eigenwerte von M = eps_j * c * s_j (s_j Seed-Eigenwerte, eps_j = +-1), Spur M = 3 => c = 3/sum(eps_j s_j). Spur(M^2) = 6 c^2 => rho^2 = (6 c^2 - 3 - kappa^2)/3; det M = c^3 prod(eps) prod(s) => Kubik in x = cos(delta).")
import itertools
patt = {(1, 1, 1): "+++", (-1, 1, 1): "-++ (e neg.)", (1, -1, 1): "+-+ (mu neg.)", (1, 1, -1): "++- (tau neg., c < 0)"}
EXACT = []
prodS = sE * sM * sT
for eps, name in patt.items():
    c = 3.0 / np.dot(eps, SEEDV)
    rho2 = (6 * c * c - 3 - kp_f ** 2) / 3
    if rho2 <= 0: print(f"    Muster {name}: rho^2 = {rho2:.6f} <= 0, keine Loesung"); continue
    rho_ = math.sqrt(rho2)
    Dp = c ** 3 * np.prod(eps) * prodS
    # (sqrt2/2)[rho^3 cos3d + kappa^2 rho/2 cos d] = D - 1 + 3 rho^2/2 + kappa^2/2
    rhs = (Dp - 1 + 1.5 * rho2 + kp_f ** 2 / 2) * math.sqrt(2)
    cub_ = [4 * rho_ ** 3, 0.0, -3 * rho_ ** 3 + kp_f ** 2 * rho_ / 2, -rhs]
    xr = np.roots(cub_)
    print(f"    Muster {name}: c = {c:.8f}, rho = {rho_:.8f}, Kubik-Wurzeln x = cos(delta): {np.round(xr, 8)}")
    for x_r in xr:
        if abs(x_r.imag) > 1e-9 or abs(x_r.real) > 1 + 1e-12: print(f"       Wurzel {x_r:.8f} nicht reell/ausserhalb [-1,1] -> keine delta-Loesung"); continue
        dg = math.degrees(math.acos(max(-1.0, min(1.0, x_r.real))))
        for dd_v in sorted({dg % 360, (-dg) % 360}):
            ev = evals_num(rho_, rad(dd_v))
            mass_ok = np.allclose(np.sort(abs(ev)) / np.sort(abs(ev))[2], np.sort(SEEDTGT), rtol=0, atol=1e-10)
            EXACT.append(dict(pat=name, eps=eps, c=c, rho=rho_, delta=dd_v, ev=np.sort(ev), ok=mass_ok))
            print(f"       delta = {dd_v:10.5f} Grad: Eigenwerte {np.round(np.sort(ev),5)}, Massenverhaeltnisse = Seed: {mass_ok}")
EXACT.sort(key=lambda z: (z["rho"], z["delta"]))
print(f"\n  exakte Loesungen: {len(EXACT)} (alle Massenverhaeltnisse = Seed: {all(z['ok'] for z in EXACT)}); je rho: " + ", ".join(f"{k}: {sum(1 for z in EXACT if round(z['rho'],3)==k)}" for k in sorted(set(round(z['rho'], 3) for z in EXACT))))
# Abgleich mit Raster
miss = [z for z in EXACT if not any(abs(z["rho"] - r[0]) < 1e-5 and abs(((z["delta"] - r[1] + 180) % 360) - 180) < 1e-3 for r in RAST)]
extra = [r for r in RAST if not any(abs(z["rho"] - r[0]) < 1e-5 and abs(((z["delta"] - r[1] + 180) % 360) - 180) < 1e-3 for z in EXACT)]
print(f"  im Raster nicht gefunden: {[(round(z['rho'],5), round(z['delta'],3)) for z in miss]};  Raster ohne exaktes Gegenstueck: {[(round(r[0],5), round(r[1],3)) for r in extra]}")

# Fortsetzung t: 1 -> 0 (Staerke t P, Massenziel fest), je Loesung
print("\n  Fortsetzung der Stoerung t*P von t = 1 nach t = 0 (Seed-Massenverhaeltnisse fest, Spurbedingung Spur M = 3 fest; kappa -> t kappa):")
def branch_at(t, eps, c, dprev):
    k2t = (t * kp_f) ** 2
    rho2 = (6 * c * c - 3 - k2t) / 3
    if rho2 <= 0: return None
    rho_ = math.sqrt(rho2)
    Dp = c ** 3 * np.prod(eps) * prodS
    rhs = (Dp - 1 + 1.5 * rho2 + k2t / 2) * math.sqrt(2)
    xr = np.roots([4 * rho_ ** 3, 0.0, -3 * rho_ ** 3 + k2t * rho_ / 2, -rhs])
    cands = []
    for x_r in xr:
        if abs(x_r.imag) < 1e-10 and abs(x_r.real) <= 1 + 1e-12:
            dg = math.acos(max(-1.0, min(1.0, x_r.real)))
            cands += [dg, 2 * math.pi - dg]
    if not cands: return ("noroot", rho_, None)
    dn = min(cands, key=lambda z: abs((z - dprev + math.pi) % (2 * math.pi) - math.pi))
    if abs((dn - dprev + math.pi) % (2 * math.pi) - math.pi) > 0.2: return ("jump", rho_, dn)
    return ("ok", rho_, dn)
CONT = []
for z in EXACT:
    eps, c = z["eps"], z["c"]; dprev = rad(z["delta"]); status = "ok"; tl = 1.0; last = (z["rho"], dprev)
    N = 20000
    tgrid = np.linspace(1.0, 0.0, N + 1)
    for t in tgrid[1:]:
        res = branch_at(t, eps, c, dprev)
        if res is None: status = "rho2<=0"; break
        if res[0] != "ok": status = res[0]; break
        dprev = res[2]; tl = t; last = (res[1], res[2])
    if status == "ok":
        CONT.append((z, "t=0 erreicht", 0.0, last[0], deg(last[1]) % 360))
    else:
        # Bisektion des Endpunkts zwischen tl und tl - dt
        lo, hi = tl, tl - 1.0 / N
        dl_lo = last[1]
        for _ in range(60):
            mid = 0.5 * (lo + hi); res = branch_at(mid, eps, c, dl_lo)
            if res is not None and res[0] == "ok": lo = mid; dl_lo = res[2]
            else: hi = mid
        rr_ = branch_at(lo, eps, c, dl_lo)
        CONT.append((z, f"endet ({status})", lo, rr_[1], deg(rr_[2]) % 360))
for z, st, tend, r_end, d_end in CONT:
    print(f"    Start t=1: Muster {z['pat']:22s} rho = {z['rho']:.6f}, delta = {z['delta']:9.4f} Grad -> {st:26s} t_end = {tend:.6f}, rho = {r_end:.6f}, delta = {d_end:9.4f} Grad; rho(0) falls erreicht: {math.sqrt((6*z['c']**2-3)/3):.6f}")
n_at1 = [x for x in CONT if x[1] == "t=0 erreicht" and abs(x[3] - 1.0) < 1e-6]
print(f"\n  Zaehlung: an t = 0 mit rho(0) = 1 haengen {len(n_at1)} Loesungen (Muster +++ ), Endpunkte delta(0) in Grad: {sorted(round(x[4], 6) for x in n_at1)}  (theta = {float(mp.degrees(theta)):.6f}, theta + 120 = {float(mp.degrees(theta))+120:.6f}, theta + 240 = {float(mp.degrees(theta))+240:.6f}, und gespiegelt)")
print(f"  an t = 0 erreicht mit rho(0) != 1: {[ (x[0]['pat'], round(x[3],5), round(x[4],4)) for x in CONT if x[1]=='t=0 erreicht' and abs(x[3]-1)>=1e-6]}")
print(f"  enden vor t = 0: {[(x[0]['pat'], round(x[0]['rho'],4), round(x[0]['delta'],3), x[1], round(x[2],6)) for x in CONT if x[1]!='t=0 erreicht']}")
print("  Die anderen Zweige bei t = 0 (Stoerung ausgeschaltet; C allein, Muster der Eigenvorzeichen bleibt fest, da die Eigenwerte eps_j c s_j von t unabhaengig sind):")
for eps, name in patt.items():
    c = 3.0 / np.dot(eps, SEEDV); r0_ = math.sqrt((6 * c * c - 3) / 3)
    print(f"    Muster {name:24s}: rho(0) = {r0_:.6f}, K_C(0) = (1 + rho^2)/3 = {(1+r0_**2)/3:.6f}, K_C(0) - 2/3 = {(1+r0_**2)/3-2/3:+.4e}; Eigenwerte {np.round(np.sort(np.array(eps)*c*SEEDV),5)}; K der Massen (|lambda|) = {Kmass_from_eigs(np.array(eps)*c*SEEDV):.12f}; N_C = {9*(1-r0_**2):+.4f}")
# fuer den Zweig '+++' auch rho(t) - 1 Kontrolle
print("  Kontrolle Zweig +++ (Klasse der Messung): rho(t)-1 = -t^2 kappa^2/6 - ..., delta(t) - delta(0) in Grad:")
zz = [z for z in EXACT if z['pat'] == '+++' and abs(z['delta'] - 132.6377) < 0.05][0]
dprev = rad(zz['delta']); d_start = None
rows = []
for t in np.linspace(1, 0, 2001)[1:]:
    res = branch_at(t, zz['eps'], zz['c'], dprev); dprev = res[2]
    rows.append((t, res[1], dprev))
d0_ = rows[-1][2]
for t_chk in (1.0, 0.5, 0.25, 0.1, 0.0):
    tt_, r_, d_ = min(rows, key=lambda z: abs(z[0] - t_chk)) if t_chk < 1 else (1.0, zz['rho'], rad(zz['delta']))
    print(f"    t = {t_chk:5.2f}: rho - 1 = {r_ - 1:+.6e}, delta - delta(0) = {deg(d_ - d0_):+.6f} Grad")

# ============================================================================================== K4
print("\n" + "=" * 118 + "\nK4  Kette ohne Zirkel; Selbstkonsistenz-Variante; rho = 1 festgehalten\n" + "=" * 118)
print("  Kette (Reihenfolge der Eingaben):")
print(f"   (1) phi aus (m_e/m_mu, K = 2/3) an der UNGESTOERTEN Form (rho = 1, P = 0): phi = {s_(phi_seed, 15)}   [phi_from_masses]")
print(f"   (2) P aus phi, lam = 2/3, a0 = 30 Grad, Bit s: kappa = {float(kap_seed_mp):.12f}, a = {float(mp.degrees(a_seed)):.6f} Grad (a und s gehen ins Spektrum nicht ein)")
print(f"   (3) Seed-Massen (K = 2/3 exakt, phi, Skala m_mu): m_tau(Koide) = {s_(mt_seed,10)} MeV; Seed-Eigenwerte = Brannen-Wurzeln zu theta = pi/12 - phi")
print(f"   (4) (rho, delta_e) aus 'M = C + P hat die Seed-Eigenwerte': rho = sqrt(1 - kappa^2/3) = {s_(closed_rho,15)}, delta_e aus der Kubik (K2): {s_(delta_closed[0],15)} Grad")
print("   => P haengt von phi ab, phi nicht von (rho, delta_e): kein Zirkel; (rho, delta_e) sind Ausgabe, nicht Eingabe.")
print("\n  Selbstkonsistenz-Variante: phi' := pi/12 - delta_e,bare + Klasse (delta_e,bare = delta_e - 120 Grad der Klasse der Messung); Fit an die GEMESSENEN Massen:")
def delta_of_x(x, d0):
    r = fit_masses(Pn(x, +1), MEAS, d0); return r
xcur = X0; dcur = km.START_D; hist = []
for it in range(12):
    r = delta_of_x(xcur, dcur)
    dbare = (r[1] - 2 * math.pi / 3) % (2 * math.pi)
    xnew = math.pi / 12 - dbare
    hist.append((it, xcur, r[0], deg(r[1]), xnew))
    print(f"    Iter {it}: x = {xcur:.10f} -> kappa = {kappa_of(xcur):.8f}, rho = {r[0]:.9f}, delta_e = {deg(r[1]):.6f} Grad -> x' = pi/12 - (delta_e - 120) = {xnew:.10f} (x' - x = {xnew - xcur:+.3e})")
    if abs(xnew - xcur) < 1e-14: break
    xcur = xnew; dcur = r[1]
print(f"    Start x = phi = {X0}; Fixpunkt x_f = {xcur:.10f}; Abstand zu phi: {xcur - X0:+.4e} rad ({(xcur - X0)/0.00000078:+.0f} sigma_phi mit 7,8e-7); relativ {(xcur-X0)/X0:+.3%}")
print(f"    Hinweis: ohne P (rho=1, P=0) waere delta_e,bare = theta = pi/12 - phi exakt; P verschiebt delta_e um {deg(DEL_M - 2*math.pi/3 - (math.pi/12 - X0)):+.4f} Grad (= {DEL_M - 2*math.pi/3 - (math.pi/12 - X0):+.5e} rad); die Verschiebung ist ~kappa^2-gross, die Rueckkopplung ist nicht klein: kappa waechst um {(kappa_of(xcur)/kappa_of(X0)-1):+.2%} (nur berichtet).")
# Variante: Fit an Seed-Massen statt gemessene
xcur2 = float(phi_seed); dcur2 = float(DS)
for it in range(12):
    kp_x = kappa_of(xcur2); Px = Pn(xcur2, +1)
    f = lambda q: np.sort(abs(np.linalg.eigvalsh(Cn(q[0], q[1]) + Px)))
    res = lambda q: (f(q)[:2] / f(q)[2] - SEEDTGT[:2]) / SEEDTGT[:2]
    rr_ = least_squares(res, [1.0, dcur2], xtol=1e-15, ftol=1e-15, gtol=1e-15)
    xnew = math.pi / 12 - ((rr_.x[1] - 2 * math.pi / 3) % (2 * math.pi))
    if abs(xnew - xcur2) < 1e-14: xcur2 = xnew; break
    xcur2 = xnew; dcur2 = rr_.x[1]
print(f"    Variante mit festen Seed-Massenverhaeltnissen: Fixpunkt x_f = {xcur2:.10f} (Abstand zu phi_seed {xcur2 - float(phi_seed):+.4e} rad)")

print("\n  rho = 1 festgehalten, mit P (kappa aus phi, Massen gemessen); Verweis H495 C4. Klassen delta_t = 2/9 + {0,120,240} Grad, s = +1 (s = -1 identisch):")
MMUf, MEf, MTf = MMU_, ME_, MTAU_
P1 = Pn(X0, +1)
for cn, off in (("2/9", 0.0), ("2/9+120", 2 * math.pi / 3), ("2/9+240", 4 * math.pi / 3)):
    dt = 2.0 / 9.0 + off
    ev = np.linalg.eigvalsh(Cn(1.0, dt) + P1); evs_ = np.sort(abs(ev))
    r_ = (evs_[1] / evs_[0]) ** 2; mt_ = MMUf * (evs_[2] / evs_[1]) ** 2
    print(f"   (a) Klasse {cn:8s} delta = 2/9 fest: m_mu/m_e = {r_:.4f} ({r_/(MMUf/MEf)-1:+.3%}), m_tau = {mt_:.3f} MeV ({(mt_-MTf)/0.09:+.0f} sigma); K der Massen = {Kmass_from_eigs(ev):.8f} (K-2/3 = {Kmass_from_eigs(ev)-2/3:+.3e}); K_M = {KM_from_eigs(ev):.8f}; Eigenwerte {np.round(ev,5)}")
# (b) rho = 1, delta frei an m_mu/m_e
tt_ = math.sqrt(ME_ / MMU_)
for cn, off in (("2/9", 0.0), ("2/9+120", 2 * math.pi / 3), ("2/9+240", 4 * math.pi / 3)):
    dt = 2.0 / 9.0 + off
    g = lambda dl: (lambda e: e[0] / e[1] - tt_)(np.sort(abs(np.linalg.eigvalsh(Cn(1.0, dl) + P1)))) / tt_
    xs_ = np.linspace(dt - 0.05, dt + 0.05, 2001); vs = [g(x) for x in xs_]; db = None
    for a_, b_, va, vb in zip(xs_[:-1], xs_[1:], vs[:-1], vs[1:]):
        if va * vb < 0: db = brentq(g, a_, b_, xtol=1e-16, rtol=1e-15); break
    if db is None: print(f"   (b) Klasse {cn}: keine Loesung im Fenster"); continue
    ev = np.linalg.eigvalsh(Cn(1.0, db) + P1); evs_ = np.sort(abs(ev)); mt_ = MMUf * (evs_[2] / evs_[1]) ** 2
    print(f"   (b) Klasse {cn:8s} rho = 1, delta frei (an m_e/m_mu): delta = {deg(db)%360:.5f} Grad; m_tau = {mt_:.3f} MeV ({(mt_-MTf)/0.09:+.0f} sigma); K der Massen = {Kmass_from_eigs(ev):.8f} (K-2/3 = {Kmass_from_eigs(ev)-2/3:+.3e})")
print(f"   Allgemein bei rho = 1: Spur(M^2) = 6 + kappa^2 => K_M = 2/3 + kappa^2/9 = 2/3 + {KAP0**2/9:.4e} (alle Eigenwerte > 0 vorausgesetzt, dann K der Massen = K_M).")
print(f"   Der Fit mit rho frei kompensiert genau das: rho^2 = 1 - kappa^2/3 gibt K_M = 2/3 (Seed-Massen); bei den gemessenen Massen K der Massen = 2/3 {(np.array(MEAS).sum())/ (np.sqrt(np.array(MEAS)).sum())**2 - 2/3:+.2e}.")

# ============================================================================================== K5 Rechenteil
print("\n" + "=" * 118 + "\nK5 (Rechenteil)  N aus H471: K = 2/3 - N/(3 a^2), a = Spur des sqrt(m)-Vektors (= Summe der Eigenwerte = 3), N = a^2 (2 - 3K) (N = a^2 - b^2, N = 0 <=> lichtartig)\n" + "=" * 118)
def Nof(ev): ev = np.array(ev, float); a2 = ev.sum() ** 2; K = (ev ** 2).sum() / a2; return a2 * (2 - 3 * K), K
print("  Allgemein: K_C = (1 + rho^2)/3  =>  N_C = 9 (1 - rho^2);   K_M = (3 + 3 rho^2 + kappa^2)/9 =>  N_M = 3 (3 - 3 rho^2 - kappa^2) = 9 (1 - rho^2) - 3 kappa^2  (exakt aus den Spuren von K1; a = 3 fuer C und M)")
evC = np.linalg.eigvalsh(Cn(RHO_M, DEL_M)); NC, KC = Nof(evC)
print(f"  C allein bei rho = {RHO_M:.7f} (Fit): Eigenwerte {np.round(evC,6)}; K_C = {KC:.10f} (= (1+rho^2)/3 = {(1+RHO_M**2)/3:.10f}); N_C = {NC:.6e}; 9(1-rho^2) = {9*(1-RHO_M**2):.6e}; K_C - 2/3 = {KC-2/3:+.4e}")
NC2, KC2 = Nof(np.linalg.eigvalsh(Cn(0.9993004, DEL_M)))
print(f"  C allein bei rho = 0,9993004 exakt: K_C - 2/3 = {KC2-2/3:+.4e}, N_C = {NC2:.6e}")
evMm = np.linalg.eigvalsh(Cn(RHO_M, DEL_M) + Pn(X0)); NM, KMm = Nof(evMm)
print(f"  M am Fitpunkt (gemessene Massen): Eigenwerte {np.round(evMm,6)}; K_M = {KMm:.10f} (K_M - 2/3 = {KMm-2/3:+.4e}); N_M = {NM:.6e}; Formel 9(1-rho^2) - 3 kappa^2 = {9*(1-RHO_M**2) - 3*KAP0**2:.6e}")
print(f"     Aufteilung: 9(1-rho^2) = {9*(1-RHO_M**2):.6e}, 3 kappa^2 = {3*KAP0**2:.6e}; N_M/N_C = {NM/NC:.4f}  (N_M ist {abs(NM)/abs(NC):.3f} mal so gross wie N_C; Rest N_M entspricht K der gemessenen Massen - 2/3)")
evMs = np.array([float(e) for e in EVS]); NMs, KMs = Nof(evMs)
print(f"  M am Seed-Fitpunkt: K_M - 2/3 = {KMs-2/3:+.3e}, N_M = {NMs:.3e}  (Null bis auf Rechengenauigkeit der Seed-Fit-Eigenwerte)")
Nref = Nof(np.linalg.eigvalsh(Cn(1.0, 2.0 / 9.0)))
print(f"  C bei rho = 1 (ungestoerte Form): N_C = {Nref[0]:.3e}, K_C - 2/3 = {Nref[1]-2/3:+.3e}")
print("  Fazit (nur Rechnung): die lichtartige Bedingung N = 0 gilt fuer C allein nur bei rho = 1; fuer M gilt sie bei rho^2 = 1 - kappa^2/3. Beides sind verschiedene Matrizen; die Seed-Massen (K = 2/3) erfuellen N = 0 fuer M, nicht fuer C.")
print("\nEnde k727.")
