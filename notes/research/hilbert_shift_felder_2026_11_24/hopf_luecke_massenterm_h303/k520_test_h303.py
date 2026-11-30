#!/usr/bin/env python3
"""k520: H303, Hopf-Luecke als Massenterm eines in der Tiefe rotierenden Feldes.
Aufruf ohne Argumente. Ausgabe nach stdout (abgelegt als k520_out.txt)."""
import random
import sympy as sp
import mpmath as mp

mp.mp.dps = 30
pr = print

# ---------------------------------------------------------------- Teil A
pr("Teil A1: a(j)^2 = (j+1/2)^2 - 1/4")
j = sp.symbols('j', positive=True)
pr("  Rest:", sp.simplify(j*(j+1) - ((j+sp.Rational(1, 2))**2 - sp.Rational(1, 4))))

pr("\nTeil A2: Modell K mit Phasengradient q laengs s (statt Drehung in der Zeit)")
# L = |d_t Phi|^2 - |d_s Phi|^2 - |d_perp Phi|^2 - m0^2 |Phi|^2 - lam |Phi|^4,  Phi = (v + h + i c)/sqrt2 * exp(i q s)
t, s, q, v, lam, m0sq, w, k, kp, A = sp.symbols('t s q v lambda m0sq omega k k_perp A', real=True)
h = sp.Function('h')(t, s)
c = sp.Function('c')(t, s)
Phi = (v + h + sp.I*c)/sp.sqrt(2)*sp.exp(sp.I*q*s)
Phib = (v + h - sp.I*c)/sp.sqrt(2)*sp.exp(-sp.I*q*s)
Lag = sp.diff(Phi, t)*sp.diff(Phib, t) - sp.diff(Phi, s)*sp.diff(Phib, s) - m0sq*Phi*Phib - lam*(Phi*Phib)**2
Lag = sp.expand(sp.simplify(Lag))
eps = sp.symbols('epsilon')
Le = sp.expand(Lag.subs({h: eps*h, c: eps*c}).doit())
L1 = Le.coeff(eps, 1)
L2 = Le.coeff(eps, 2)
tad = sp.simplify(L1.coeff(h))            # Tadpole in h
pr("  Tadpole (Koeffizient von h):", sp.factor(tad))
sol_v = sp.solve(sp.Eq(tad, 0), lam)[0]
pr("  Hintergrund: lambda v^2 =", sp.simplify(sol_v*v**2), " (=: A, verlangt m0^2 < -q^2)")
# Bewegungsgleichungen aus L2
def EL(L, f):
    return sp.diff(L, f) - sp.diff(sp.diff(L, sp.diff(f, t)), t) - sp.diff(sp.diff(L, sp.diff(f, s)), s)
L2s = L2.subs(m0sq, -q**2 - lam*v**2)
eh = sp.expand(EL(L2s, h)); ec = sp.expand(EL(L2s, c))
wave = sp.exp(sp.I*(k*s - w*t))
H0, C0 = sp.symbols('H0 C0')
def plug(e):
    e = e.subs({h: H0*wave, c: C0*wave}).doit()
    return sp.expand(sp.simplify(e/wave))
M = sp.Matrix([[plug(eh).coeff(H0), plug(eh).coeff(C0)], [plug(ec).coeff(H0), plug(ec).coeff(C0)]])
det = sp.factor(sp.simplify(M.det().subs(lam, A/v**2)))
pr("  Dispersion det =", det)
ziel = (w**2 - k**2 - 2*A)*(w**2 - k**2) - 4*q**2*k**2
pr("  Rest gegen (w^2-k^2-2A)(w^2-k^2) - 4 q^2 k^2:", sp.simplify(det - ziel), "| Rest gegen -Ziel:", sp.simplify(det + ziel))
kap = sp.symbols('kappa', positive=True)
stat = sp.factor(ziel.subs({w: 0, k: sp.I*kap}))
pr("  statisch (w = 0, k = i kappa):", stat, " => kappa^2 =", sp.solve(sp.Eq(stat/kap**2, 0), kap**2))
Ap, kq = sp.symbols('A_p k_p', positive=True)
minus = (kq**2 + Ap - sp.sqrt(Ap**2 + 4*q**2*kq**2))   # Schallzweig von (w^2-k^2-2A)(w^2-k^2) = 4 q^2 k^2
pr("  Schallzweig eingesetzt, Rest:", sp.simplify(ziel.subs({A: Ap, k: kq}).subs(w**2, minus) if False else sp.expand((minus - kq**2 - 2*Ap)*(minus - kq**2) - 4*q**2*kq**2)))
cpar = sp.simplify(sp.series(minus, kq, 0, 3).removeO()/kq**2)
pr("  Schall laengs s: omega^2/k^2 (k -> 0) =", cpar, " ; mit m_h^2 = 2A: c_par^2 = (m_h^2 - 4 q^2)/m_h^2 = kappa^2/m_h^2")
pr("  Stabilitaet (Landau): c_par^2 > 0 <=> 2|q| < m_h.")

pr("\nTeil A3: Woerterbuch D3 (m_h = j + 1/2, 2q = 1/2)")
for jj in [0, sp.Rational(1, 2), 1, sp.Rational(3, 2), 2]:
    n = jj + sp.Rational(1, 2)
    k2 = n**2 - sp.Rational(1, 4)
    pr(f"  j = {jj}: kappa^2 = {k2} = j(j+1) = {jj*(jj+1)}, c_par^2 = {k2/n**2}, Lorentz-Faktor 1/sqrt(1-c^2) = {sp.sqrt(1/(1-k2/n**2))} = 2j+1")
pr("  j = 0: kappa = 0, c_par = 0: die Mode ohne Flaeche sitzt genau an der Landau-Schwelle.")
pr("  Noetig in K je Mode: A = n^2/2, m0^2 = -(A + q^2) = -(n^2/2 + 1/16) < 0 (tachyonischer Massenterm noetig).")

pr("\nTeil A4: D1 (H301, Drehung in der Zeit) gegen D3 (Drehung in der Tiefe)")
pr("  D1: gamma_L = 2 - m0^2/omega^2; Hopf-Wert <=> m0 = 0 bei laufender Drehung.")
pr("  D3: a^2 = n^2 - (2q)^2; Hopf-Wert (Spektrum j+1/2) <=> q = 0, keine Drehung; exaktes Spektrum <=> 2q = 1/2.")
pr("  Die Rollen sind vertauscht: in D3 ist die Luecke die Drehung selbst, nicht eine Masse.")

# ---------------------------------------------------------------- Teil B
def gam_M(mu, spec=None):
    f = (lambda n: mp.sqrt(n*n - mu*mu)) if spec is None else spec
    F = lambda g: mp.nsum(lambda kk: 2*mp.e**(-2*mp.pi*g*f((kk+1)/mp.mpf(2))), [1, mp.inf]) - 1
    return mp.findroot(F, mp.mpf('0.23'))
def gam_T(mu):
    return mp.log(2)/(2*mp.pi*mp.sqrt(1 - mu*mu))
def gL(mu):
    return gam_M(mu)/gam_T(mu)

pr("\nTeil B1: Familie a_mu(j) = sqrt((j+1/2)^2 - mu^2)")
c1 = (7 - 8*mp.log(2))/3
pr("  erste Ordnung (nicht blind): 2 - gamma_L = mu^2 (7 - 8 ln 2)/3, Koeffizient", mp.nstr(c1, 12))
pr("   mu     gamma_M        gamma_T        gamma_L        2-gamma_L      (2-gamma_L)/mu^2   Omega^2")
for m in ['0', '0.05', '0.1', '0.2', '0.3', '0.4', '0.45', '0.5']:
    mu = mp.mpf(m)
    gM, gT = gam_M(mu), gam_T(mu); g = gM/gT
    if mu == 0:
        pr(f"  {m:5s} {mp.nstr(gM,12):14s} {mp.nstr(gT,12):14s} {mp.nstr(g,12):14s} {mp.nstr(2-g,6):14s}")
    else:
        pr(f"  {m:5s} {mp.nstr(gM,12):14s} {mp.nstr(gT,12):14s} {mp.nstr(g,12):14s} {mp.nstr(2-g,10):14s} {mp.nstr((2-g)/mu**2,10):18s} {mp.nstr(mu**2/(2-g),10)}")
gLx = gL(mp.mpf('0.5'))
bet = mp.sqrt((gLx-1)/(gLx+1)); eta = mp.atanh(bet); gam = mp.cosh(eta)
pr("  gamma_L(1/2) =", mp.nstr(gLx, 15), " beta_sym =", mp.nstr(bet, 12))
Om = mp.mpf(1)/4/(2-gLx)
pr("  Omega^2(1/2) = (1/4)/(2-gamma_L) =", mp.nstr(Om, 12))
pr("  Nichtlinearitaet: (2-gamma_L)/mu^2 waechst von", mp.nstr(c1, 8), "auf", mp.nstr((2-gLx)*4, 8), " (", mp.nstr(((2-gLx)*4/c1-1)*100, 4), "% )")
pr("  Liste des Bestands fuer Omega^2 -> gamma_L = 2 - 1/(4 Omega^2), Fenster +-0,003 um", mp.nstr(gLx, 8))
lst = [("1", 1), ("3/4", mp.mpf(3)/4), ("2", 2), ("3/2", mp.mpf(3)/2), ("3", 3), ("gamma_L", gLx), ("1/beta^2", 1/bet**2),
       ("4/3", mp.mpf(4)/3), ("1/(1-beta^2)", 1/(1-bet**2)), ("3/(7-8 ln2)", 1/c1)]
for nm, o in lst:
    g = 2 - 1/(4*mp.mpf(o))
    pr(f"    Omega^2 = {nm:13s} = {mp.nstr(mp.mpf(o),8):10s} -> gamma_L = {mp.nstr(g,8):10s} Abstand {mp.nstr(g-gLx,4):>10s} {'IM FENSTER' if abs(g-gLx) < 0.003 else ''}")
pr("  nachtraeglich: 2 cos(pi/8) =", mp.nstr(2*mp.cos(mp.pi/8), 12), "gegen Omega^2 =", mp.nstr(Om, 12),
   "rel.", mp.nstr(2*mp.cos(mp.pi/8)/Om - 1, 4), "; gamma_L waere", mp.nstr(2 - 1/(8*mp.cos(mp.pi/8)), 12), "(Abstand", mp.nstr(2 - 1/(8*mp.cos(mp.pi/8)) - gLx, 4), ")")

pr("\nTeil B2 (blind): Liste Q, Mittel ueber p_j = 2 exp(-2 pi gamma_M a(j))")
gM = gam_M(mp.mpf('0.5'))
def avg(f):
    return mp.nsum(lambda kk: 2*mp.e**(-2*mp.pi*gM*mp.sqrt((kk/2)*(kk/2+1)))*f(kk/mp.mpf(2)), [1, mp.inf])
a = lambda jj: mp.sqrt(jj*(jj+1))
Q = {}
Q['Q1 <c^2>'] = avg(lambda jj: jj*(jj+1)/(jj+0.5)**2)
Q['Q2 <c>'] = avg(lambda jj: a(jj)/(jj+0.5))
Q['Q3 <1/(2j+1)>'] = avg(lambda jj: 1/(2*jj+1))
Q['Q4 <2j+1>'] = avg(lambda jj: 2*jj+1)
Q['Q5 <a>'] = avg(a)
Q['Q6 <j+1/2>'] = avg(lambda jj: jj+0.5)
Q['Q7 <a>/<j+1/2>'] = Q['Q5 <a>']/Q['Q6 <j+1/2>']
Q['Q8 <a>/a(1/2)'] = Q['Q5 <a>']/a(mp.mpf(1)/2)
Q['Q9 <j+1/2>'] = Q['Q6 <j+1/2>']
pr("  Summe p_j =", mp.nstr(avg(lambda jj: 1), 15), " p_(1/2) =", mp.nstr(2*mp.e**(-2*mp.pi*gM*a(mp.mpf(1)/2)), 10))
def ziele(b):
    gl = (1+b*b)/(1-b*b); e = mp.atanh(b)
    return {'beta': b, 'beta^2': b*b, '1/beta': 1/b, 'gamma': mp.cosh(e), 'gamma_L': gl, '1/gamma_L': 1/gl, '2-gamma_L': 2-gl, 'eta': e, '2eta': 2*e}
Z = ziele(bet)
treffer = 0
for nm, val in Q.items():
    best = min(Z.items(), key=lambda kv: abs(val/kv[1]-1))
    hit = abs(val/best[1]-1) < 1e-3
    treffer += hit
    pr(f"  {nm:16s} = {mp.nstr(val,10):14s} naechstes Ziel {best[0]:10s} = {mp.nstr(best[1],10):14s} rel. {mp.nstr(val/best[1]-1,3):>10s} {'TREFFER' if hit else ''}")
pr("  Treffer (rel. < 1e-3):", treffer)
pr("  Hopf-Grenzfall (mu = 0, p_k = 2^-k): <j+1/2> = 3/2, <2j+1> = 3, <1/(2j+1)> = 2 ln 2 - 1 =", mp.nstr(2*mp.log(2)-1, 10))

pr("\nTeil B3 (Kontrolle): 2000 zufaellige beta' in [0,30; 0,80]")
random.seed(303)
Qf = [float(x) for x in Q.values()]
cnt = 0
for _ in range(2000):
    b = mp.mpf(random.uniform(0.30, 0.80))
    zf = [float(x) for x in ziele(b).values()]
    if any(abs(qv/zv-1) < 1e-3 for qv in Qf for zv in zf):
        cnt += 1
pr("  Anteil der beta' mit mindestens einem Treffer:", cnt/2000)
