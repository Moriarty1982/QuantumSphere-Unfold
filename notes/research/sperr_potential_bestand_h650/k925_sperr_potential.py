# H650 / k925: Sperr-Potential aus der Bestandsform des Heisenberg-Kompensators (Vorab_H650_Sperr_Potential_Bestand.md).
# Teil E (SymPy, exakt): Kriterium a und die Kanalformeln zu c. Teil N: Läufe, Saat 650.
# Startauswahl und Aufbau (M0, C, hitsC) wie k923 aus der Skript-Kette der Erkundung.
# Zwei Integratoren:
#   X (exakt)    : DOP853 in C (Koeffizienten aus scipy) direkt in t, keine Näherung; Zeitgrenze je Lauf WALL Sekunden,
#                  vorzeitiger Abbruch nach 1 s, wenn die Hochrechnung über der Zeitgrenze liegt ("nicht fertig").
#   A (adiabat.) : NÄHERUNG für sehr große Kopplung: Exponential-Mittelpunktregel exp(-i h (alpha M + beta C)), wobei J und m in
#                  alpha, beta aus dem blockdiagonalen (nicht schnell schwingenden) Anteil gebildet werden; nur zulässig, solange
#                  |beta| > SEP * |alpha| * ||M||. Wird an den von X fertig gerechneten Läufen geprüft.
# Aufruf: OMP_NUM_THREADS=1 python k925_sperr_potential.py [nachtrag]   (schreibt k925_out.txt, k925_daten.json; Läufe in $TMPDIR)
import os, sys, json, time, ctypes, subprocess, tempfile
import numpy as np
from multiprocessing import Pool

_me = os.path.abspath(__file__); HERE = os.path.dirname(_me)
LOG = []
def pl(*a):
    s = " ".join(str(x) for x in a); LOG.append(s); print(s, flush=True)
    open(os.path.join(HERE, 'k925_out.txt'), 'w').write("\n".join(LOG) + "\n")
def PF(b): return 'PASS' if b else 'FAIL'
OK = []
def check(name, cond, rest=None):
    OK.append(bool(cond)); pl(f"  [{PF(cond)}] {name}" + ("" if rest is None else f"   Rest: {rest}"))

# ====================================================================================================== Teil E
def teil_E():
    import sympy as sp
    pl("\n################ Teil E (SymPy, exakt), n = 3 Moden, u 3x2 ################")
    t = sp.Symbol('t', real=True); I = sp.I
    kap, rv, lam, gam = sp.symbols('kappa rho_vac lambda_H gamma')
    n, nc = 3, 2
    c = sp.symbols('c1:4', real=True); C = sp.diag(*c)
    def herm(pref, fun):
        mk = (lambda nm: sp.Function(nm, real=True)(t)) if fun else (lambda nm: sp.Symbol(nm, real=True))
        d = [mk(f'{pref}{i}{i}') for i in range(n)]; od = {}
        for i in range(n):
            for j in range(i + 1, n): od[(i, j)] = (mk(f'{pref}x{i}{j}'), mk(f'{pref}y{i}{j}'))
        H = sp.Matrix(n, n, lambda i, j: d[i] if i == j else (od[(i, j)][0] + I*od[(i, j)][1] if i < j else od[(j, i)][0] - I*od[(j, i)][1]))
        return H, d + [v for k in od for v in od[k]]
    M, _ = herm('m', False); Lam, _ = herm('L', False); H, hv = herm('h', True)
    Fn = lambda nm: sp.Function(nm)(t)
    N, a, b0, q, r, Z = (Fn(s) for s in ('N', 'a', 'b0', 'q', 'r', 'Z'))
    f = Fn('f')
    P  = sp.Matrix(n, nc, lambda i, k: Fn(f'P{i}{k}')); Pc = sp.Matrix(n, nc, lambda i, k: Fn(f'Pc{i}{k}'))
    U  = sp.Matrix(n, nc, lambda i, k: Fn(f'U{i}{k}')); Uc = sp.Matrix(n, nc, lambda i, k: Fn(f'Uc{i}{k}'))
    tr = lambda X: sum(X[i, i] for i in range(X.shape[0]))
    X0 = tr(Pc.T*C*P)
    kin = I/2*sum(Pc[i, k]*P[i, k].diff(t) - Pc[i, k].diff(t)*P[i, k] for i in range(n) for k in range(nc))
    strafe = tr((H - Lam)*(H - Lam))
    L = (-3/kap*(a**2*b0.diff(t) + N*a*b0**2) - N*a**3*rv + a**3*(kin - N*tr(Pc.T*(M + gam*H)*P)) - N*a**3*lam*strafe
         + q*(N - X0.diff(t)) + 3*r*(a - b0*X0))
    def EL(y): return sp.diff(L, y) - sp.diff(sp.diff(L, y.diff(t)), t)
    def zero(e): return sp.simplify(sp.powsimp(sp.expand(sp.powsimp(sp.expand(e))))) == 0
    sub = {}
    for i in range(n):
        for k in range(nc):
            sub[P[i, k]] = a**sp.Rational(-3, 2)*U[i, k]; sub[Pc[i, k]] = a**sp.Rational(-3, 2)*Uc[i, k]
    su = lambda e: e.subs(sub, simultaneous=True).doit()
    rho = U*Uc.T                       # rho = u u^+  (Uc = konjugiert, unabhängig variiert)
    G = Uc.T*U                         # u^+u
    pl("-- a1: H-Gleichungen (9 reelle Komponenten, ohne Kinetik) --")
    eqs = [su(EL(h)) for h in hv]
    sol = sp.solve(eqs, hv, dict=True)[0]
    Hs = H.subs(sol)
    Hsoll = Lam - gam*rho/(2*lam*a**3)
    res = (Hs - Hsoll).applyfunc(lambda e: sp.simplify(sp.expand(e)))
    check("H = Lambda - gamma rho/(2 lambda_H a^3), alle 9 Einträge", res == sp.zeros(n), res.norm() if res != sp.zeros(n) else 0)
    def mit_H(e): return e.subs(sol, simultaneous=True).doit()
    pl("-- a2: Sondengleichung --")
    bad = []
    for i in range(n):
        for k in range(nc):
            E = mit_H(su(EL(Pc[i, k])))
            soll = a**sp.Rational(3, 2)*(I*U[i, k].diff(t) - (N*(M + gam*Hsoll)*U)[i, k] + (q.diff(t) - 3*r*b0)/a**3*(C*U)[i, k])
            res_ = sp.simplify(sp.expand(E - soll)); bad.append(res_)
    check("i u' = N (M + gamma H) u - f C u mit f = (q' - 3 r b0)/a^3, alle 6 Komponenten", all(x == 0 for x in bad), set(bad))
    zus = (gam*Hsoll*U - (gam*Lam*U - gam**2/(2*lam*a**3)*U*G)).applyfunc(lambda e: sp.simplify(sp.expand(e)))
    check("gamma H u = gamma Lambda u - (gamma^2/(2 lambda_H a^3)) u (u^+u); mit u^+u = s*1_2: Zusatz = gamma Lambda plus Vielfaches der Eins auf u",
          zus == sp.zeros(n, nc), 0 if zus == sp.zeros(n, nc) else zus)
    pl("-- a3: Erhaltung von Tr rho^2 --")
    check("Tr rho^2 = Tr (u^+u)^2", sp.expand(tr(rho*rho) - tr(G*G)) == 0, sp.expand(tr(rho*rho) - tr(G*G)))
    g11, g22, gx, gy = sp.symbols('g11 g22 gx gy', real=True)
    Gm = sp.Matrix([[g11, gx + I*gy], [gx - I*gy, g22]])
    rst = sp.expand(2*tr(Gm*Gm) - tr(Gm)**2 - ((g11 - g22)**2 + 4*(gx**2 + gy**2)))
    check("2 Tr G^2 - (tr G)^2 = (G11-G22)^2 + 4|G12|^2, also Tr rho^2 = (tr u^+u)^2/2 genau für u^+u = s*1_2", rst == 0, rst)
    Cg = sp.Symbol('cg', real=True)
    lr, gr, ar = sp.symbols('lr gr ar', real=True)
    Hu = (M + gr*(Lam - gr*rho/(2*lr*ar**3))) + Cg*C                 # hermitesch, weil rho = u u^+
    # u' = -i Hu u,  u^+' = +i u^+ Hu
    Ud = -I*Hu*U; Uch = (I*(Uc.T*Hu)).T
    rhod = Ud*Uc.T + U*Uch.T
    d_tr = sp.expand(2*tr(rho*rhod))
    check("d/dt Tr rho^2 = 0 unter i u' = (M + gamma H(rho) + g C) u (g beliebig)", sp.simplify(d_tr) == 0, sp.simplify(d_tr))
    Gd = Uch.T*U + Uc.T*Ud
    Gd = Gd.applyfunc(sp.expand)
    check("d/dt (u^+u) = 0 (also bleibt u^+u = s*1_2)", Gd == sp.zeros(2), 0 if Gd == sp.zeros(2) else Gd)
    pl("-- a4: a-Gleichung, Kopplung g --")
    def udot(fv, Nv):
        HH = Nv*(M + gam*Hsoll) - fv*C
        V = -I*HH*U; Vc = (I*(Uc.T*HH)).T
        d = {}
        for i in range(n):
            for k in range(nc): d[U[i, k].diff(t)] = V[i, k]; d[Uc[i, k].diff(t)] = Vc[i, k]
        return d
    Ea = mit_H(su(EL(a)))
    Ea = Ea.subs({r: 2*a*(a.diff(t) - N*b0)/(kap*Z)}).subs(b0, a/Z).doit().subs(Z.diff(t), N).doit()
    Ea = Ea.subs(udot(f, N)).doit()
    Ea = sp.expand(sp.powsimp(sp.expand(Ea)))
    fsol = sp.solve(Ea, f)
    JU = tr(Uc.T*C*U); R2 = tr(rho*rho)
    X, J = sp.symbols('X0 J', positive=True)
    gsoll = rv/Z + 1/(kap*Z**3) + gam**2*R2*Z/(4*lam*JU**2)          # mit a^3 = J/X0
    fs = fsol[0]
    diff = sp.together(-fs/N - gsoll).subs(a, (JU/Z)**sp.Rational(1, 3))
    diff = sp.simplify(sp.powsimp(sp.powdenest(diff, force=True), force=True))
    check("a-Gleichung: g = -f/N = rho_vac/X0 + 1/(kappa X0^3) + gamma^2 Tr(rho^2) X0/(4 lambda_H J^2)   (a^3 = J/X0)", len(fsol) == 1 and diff == 0, diff)
    s = sp.Symbol('s', positive=True)
    pl("  => mit Tr rho^2 = (tr u^+u)^2/2:  g = rho_vac/X0 + 1/(kappa X0^3) + gamma^2 (tr u^+u)^2 X0/(8 lambda_H J^2);  in X0 = t, N = 1:  g = 1/(kappa t^3) + c t/J^2 (rho_vac = 0), c = gamma^2 (tr u^+u)^2/(8 lambda_H)")
    pl("     Vergleich mit Handrechnung der Vorab-Notiz: gleiches Vorzeichen und gleicher Vorfaktor. lambda_K = -gamma^2/(8 lambda_H).")
    pl("-- a5: System geschlossen (q' - 3 r b0 = a^3 f mit a' aus J = a^3 X0) --")
    fg = -N*(rv/Z + 1/(kap*Z**3) + gam**2*R2/(4*lam*Z*a**6))
    Uc00 = sp.solve(sp.Eq(JU, a**3*Z), Uc[0, 0])[0]
    e5 = sp.numer(sp.together(sp.expand(Ea.subs(f, fg).doit()).subs(Uc[0, 0], Uc00)))
    check("f (als Funktion von a) löst die a-Gleichung auf der Zwangsfläche J = a^3 X0", sp.expand(e5) == 0, 0 if sp.expand(e5) == 0 else 'ungleich 0')
    qN = sp.solve(mit_H(su(EL(N))), q)[0]
    pl(f"  q aus der N-Gleichung: q = 3 a b0^2/kappa + a^3 rho_vac + u^+(M + gamma Lambda)u - gamma^2 Tr rho^2/(4 lambda_H a^3)")
    qsoll = 3*a*b0**2/kap + a**3*rv + tr(Uc.T*(M + gam*Lam)*U) - gam**2*R2/(4*lam*a**3)
    check("q-Formel", sp.simplify(sp.expand(qN - qsoll)) == 0, sp.simplify(sp.expand(qN - qsoll)))
    qrec = qsoll.subs(b0, a/Z); rrec = 2*a*(a.diff(t) - N*a/Z)/(kap*Z)
    kons = qrec.diff(t) - 3*rrec*a/Z - a**3*fg
    kons = kons.subs(Z.diff(t), N).doit().subs(udot(fg, N)).doit()
    Jd = sp.expand(JU.diff(t).subs(udot(fg, N)).doit())
    kons = kons.subs(a.diff(t), (Jd - a**3*N)/(3*a**2*Z))
    num = sp.numer(sp.together(sp.expand(kons).subs(Uc[0, 0], Uc00)))
    check("Konsistenz mit Zwang J = a^3 X0", sp.expand(num) == 0, 0 if sp.expand(num) == 0 else 'ungleich 0')

    pl("\n-- c: Kanäle. H = sum_k h_k X_k (X_k orthonormal bzgl. Tr, Lambda im Kanal) --")
    hk, Lk, pk, tt, J_, kk = sp.symbols('h_k Lambda_k p_k t J kappa')
    lagh = -(gam*hk*pk + lam*a**3*(hk - Lk)**2)
    hs = sp.solve(sp.diff(lagh, hk), hk)[0]
    check("je Komponente: h_k = Lambda_k - gamma p_k/(2 lambda_H a^3), p_k = Tr(X_k rho)", sp.simplify(hs - (Lk - gam*pk/(2*lam*a**3))) == 0, sp.simplify(hs - (Lk - gam*pk/(2*lam*a**3))))
    r_ = sp.simplify(lagh.subs(hk, hs) - (-gam*Lk*pk + gam**2*pk**2/(4*lam*a**3)))
    check("ausintegriert: -gamma Lambda_k p_k + gamma^2 p_k^2/(4 lambda_H a^3), Summe gibt ||P rho||^2", r_ == 0, r_)
    pl("  Also g_C = rho_vac/X0 + 1/(kappa X0^3) + gamma^2 ||P rho||^2 X0/(4 lambda_H J^2); Sondengleichung: H u = [M + gamma Lambda + g C - (gamma^2 X0/(2 lambda_H J)) P(rho)] u")
    pl("  (in g geht nur der Momentanwert von ||P rho||^2 ein, auch wenn er nicht erhalten ist: die a-Variation enthält keine Zeitableitung.)")
    pl("  Mit c := gamma^2 (tr u^+u)^2/(8 lambda_H), tr u^+u = 2 (gamma^2/(2 lambda_H) = c), T = Tr C^2, T_M = Tr M^2, m = tr u^+Mu, t = X0, kappa = 1, Lambda = 0:")
    pl("    alle    : ||P rho||^2 = 2 (konstant);        g = 1/t^3 + c t/J^2;            Zusatz: Vielfaches der Eins")
    pl("    {1}     : ||P rho||^2 = 4/n;                 g = 1/t^3 + (2/n) c t/J^2;      Zusatz: Vielfaches der Eins")
    pl("    spurfrei: ||P rho||^2 = 2 - 4/n;             g = 1/t^3 + (1 - 2/n) c t/J^2;  Zusatz: rho - (2/n)1, wirkt auf u als Vielfaches der Eins")
    pl("    {C}     : ||P rho||^2 = J^2/T;               C-Koeffizient gesamt 1/t^3 - c t/(2T)  (linear, kein J)")
    pl("    {M}     : ||P rho||^2 = m^2/T_M;             g = 1/t^3 + c m^2 t/(2 T_M J^2); M-Koeffizient 1 - c t m/(T_M J)")
    pl("    {1,C}   : ||P rho||^2 = 4/n + J^2/T;         C-Koeffizient 1/t^3 + (2/n) c t/J^2 - c t/(2T)")
    pl("    {C,M}   : ||P rho||^2 = J^2/T + m^2/T_M;     C-Koeffizient 1/t^3 - c t/(2T) + c m^2 t/(2 T_M J^2); M-Koeffizient 1 - c t m/(T_M J)   (Tr CM = 0)")
    pl("  Die Faktoren 1/2, 1/3, 1/6 von (tr u^+u)^2 der Vorab-Notiz gelten für n = 3; im 16-Moden-Lauf sind es 1/2, 1/16, 7/16 (also c_eff = c, c/8, 7c/8).")
    # Formelprobe für die C-Koeffizienten: sympy
    ct, T_, TM, m_, J2, tv, cc = sp.symbols('c T T_M m J t c', positive=True)
    for nm, norm2, projC, projM, soll_C, soll_M in (
            ('{C}', J2**2/T_, J2/T_, 0, -cc*tv/(2*T_), 1),
            ('{M}', m_**2/TM, 0, m_/TM, cc*m_**2*tv/(2*TM*J2**2), 1 - cc*tv*m_/(TM*J2)),
            ('{1,C}', sp.Symbol('w') + J2**2/T_, J2/T_, 0, cc*tv*sp.Symbol('w')/(2*J2**2) - cc*tv/(2*T_), 1),
            ('{C,M}', J2**2/T_ + m_**2/TM, J2/T_, m_/TM, -cc*tv/(2*T_) + cc*m_**2*tv/(2*TM*J2**2), 1 - cc*tv*m_/(TM*J2))):
        kC = cc*norm2*tv/(2*J2**2) - cc*tv/J2*projC; kM = 1 - cc*tv/J2*projM
        rr = (sp.simplify(kC - soll_C), sp.simplify(kM - soll_M))
        check(f"Kanal {nm}: C- und M-Koeffizient", rr == (0, 0), rr)
    return

def kanal_zahlen(Mx, Cm):
    """Numerische Probe der Projektionen für n = 16 und n = 3 (orthonormale Basen)."""
    pl("\n-- c (Zahlenprobe): ||P rho||^2 aus orthonormalen Basen --")
    rng = np.random.default_rng(6500)
    for n, C_, M_ in ((3, np.diag([1, -1, 0])/4.0, None), (16, Cm, Mx)):
        if M_ is None:
            A = rng.normal(size=(3, 3)) + 1j*rng.normal(size=(3, 3)); M_ = A + A.conj().T
            M_ = M_ - np.trace(M_).real/3*np.eye(3); M_ = M_ - np.trace(M_ @ C_).real/np.trace(C_ @ C_).real*C_
        v = rng.normal(size=(n, 2)) + 1j*rng.normal(size=(n, 2)); v, _ = np.linalg.qr(v); rho = v @ v.conj().T
        one = np.eye(n)/np.sqrt(n); Xc = C_/np.sqrt(np.trace(C_ @ C_).real); Xm = M_/np.sqrt(np.trace(M_ @ M_).real)
        J = np.trace(rho @ C_).real; m = np.trace(rho @ M_).real; T = np.trace(C_ @ C_).real; TM = np.trace(M_ @ M_).real
        p2 = lambda B: sum(np.trace(X @ rho).real**2 for X in B)
        alle = np.trace(rho @ rho).real
        vals = {'alle': (alle, 2.0), '{1}': (p2([one]), 4/n), 'spurfrei': (alle - p2([one]), 2 - 4/n), '{C}': (p2([Xc]), J**2/T),
                '{M}': (p2([Xm]), m**2/TM), '{1,C}': (p2([one, Xc]), 4/n + J**2/T), '{C,M}': (p2([Xc, Xm]), J**2/T + m**2/TM)}
        d = max(abs(a - b) for a, b in vals.values())
        check(f"n = {n}: ||P rho||^2 für 7 Kanäle = Formel (Tr C = {np.trace(C_).real:.0e}, Tr M = {np.trace(M_).real:.0e}, Tr CM = {np.trace(C_ @ M_).real:.0e}; T = {T:.6g}, T_M = {TM:.6g})", d < 1e-12, f"{d:.1e}")

# ====================================================================================================== Aufbau Teil N
def aufbau():
    base = os.path.join(os.path.dirname(HERE), 'erkundung_flache_frames_sonden_2026_12_06', 'rueckwirkung_a3', 'k_rueckwirkung.py')
    src = open(base).read().rsplit('if __name__=="__main__":', 1)[0]
    g = {'__name__': 'basis', '__file__': base}
    import contextlib, io
    with contextlib.redirect_stdout(io.StringIO()): exec(src, g)
    Cp = g['Cp']; cd = np.rint(4*np.diag(Cp).real)/4.0
    assert np.abs(Cp - np.diag(cd)).max() < 1e-13
    Sint = np.rint((g['M0']/1j).real*np.sqrt(15)).astype(int); M0x = 1j*Sint/np.sqrt(15); assert np.abs(M0x - g['M0']).max() < 1e-13
    return g, cd, M0x

T0, TEND = 0.5, 32.0
TS = np.unique(np.concatenate([np.geomspace(T0, TEND, 193), [0.6, 1.0, 2.0, 4.0, 16.0, 32.0]]))
WALL = 30.0
SEP = 100.0
CH = ['alle', '1', 'spurfrei', 'C', 'M', '1C', 'CM']
END = {0: 'bis 32', 1: 'J < 1e-8', 3: f'nicht fertig (Zeitgrenze {WALL:.0f} s)', 4: 'nicht fertig (Hochrechnung > Zeitgrenze, nach 1 s beendet)', 5: 'Löserabbruch'}

CSRC = r'''
#include <math.h>
#include <string.h>
#include <time.h>
#include "coef.h"
#define NY 64
/* y[16*k... ]: ur[k][i] = y[k*16+i], ui = y[32+k*16+i]; k = Spalte */
typedef struct { int ch; double c; double B, iJ0; const double *Mr, *Mi; int hasRe; double CD[16]; double MrT[256], MiT[256]; } Par;
typedef struct { double J, m, alpha, beta; } Obs;
static void rhs(const Par *P, double t, const double *y, double *d, Obs *o){
  double Mur[32], Mui[32];
  double J=0, m=0;
  for(int k=0;k<2;k++){
    double *mr=Mur+16*k, *mi=Mui+16*k; const double *ur=y+16*k, *ui=y+32+16*k;
    for(int i=0;i<16;i++){ mr[i]=0; mi[i]=0; }
    /* M u, spaltenweise (M transponiert abgelegt, damit die innere Schleife vektorisiert) */
    for(int j=0;j<16;j++){ const double *ci=P->MiT+16*j; double a=ur[j], b=ui[j];
      if(P->hasRe){ const double *cr=P->MrT+16*j; for(int i=0;i<16;i++){ mr[i]+=cr[i]*a-ci[i]*b; mi[i]+=cr[i]*b+ci[i]*a; } }
      else for(int i=0;i<16;i++){ mr[i]-=ci[i]*b; mi[i]+=ci[i]*a; } }
    for(int i=0;i<16;i++){ J+=P->CD[i]*(ur[i]*ur[i]+ui[i]*ui[i]); m+=ur[i]*mr[i]+ui[i]*mi[i]; }
  }
  double alpha=1.0, beta=1.0/(t*t*t), c=P->c, T=0.875, TM=16.0;
  switch(P->ch){
    case 0: if(c!=0) beta+=c*t/(J*J); break;
    case 1: beta+=c*t/(8*J*J); break;
    case 2: beta+=0.875*c*t/(J*J); break;
    case 3: beta-=c*t/(2*T); break;
    case 4: beta+=c*m*m*t/(2*TM*J*J); alpha-=c*t*m/(TM*J); break;
    case 5: beta+=c*t/(8*J*J)-c*t/(2*T); break;
    case 6: beta+=c*m*m*t/(2*TM*J*J)-c*t/(2*T); alpha-=c*t*m/(TM*J); break;
  }
  if(d){
    for(int k=0;k<2;k++){ const double *mr=Mur+16*k, *mi=Mui+16*k, *ur=y+16*k, *ui=y+32+16*k;
      for(int i=0;i<16;i++){ double hr=alpha*mr[i]+beta*P->CD[i]*ur[i], hi=alpha*mi[i]+beta*P->CD[i]*ui[i];
        d[16*k+i]=hi; d[32+16*k+i]=-hr; } }
  }
  if(o){ o->J=J; o->m=m; o->alpha=alpha; o->beta=beta; }
}
static double now(void){ struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t); return t.tv_sec+1e-9*t.tv_nsec; }
static double errnorm(double K[13][NY], double h, const double *y, const double *yn, double rtol, double atol){
  double e5[NY], e3[NY];
  for(int i=0;i<NY;i++){ e5[i]=0; e3[i]=0; }
  for(int r=0;r<13;r++){ double a=RKE5[r], b=RKE3[r]; if(a!=0) for(int i=0;i<NY;i++) e5[i]+=a*K[r][i]; if(b!=0) for(int i=0;i<NY;i++) e3[i]+=b*K[r][i]; }
  double s5=0,s3=0;
  for(int i=0;i<32;i++){ double sc=atol+rtol*sqrt(fmax(y[i]*y[i]+y[i+32]*y[i+32],yn[i]*yn[i]+yn[i+32]*yn[i+32]));
    s5+=(e5[i]*e5[i]+e5[i+32]*e5[i+32])/(sc*sc); s3+=(e3[i]*e3[i]+e3[i+32]*e3[i+32])/(sc*sc); }
  if(s5==0 && s3==0) return 0;
  return fabs(h)*s5/sqrt((s5+0.01*s3)*32);
}
static void rkstep(const Par *P, double t, const double *y, double h, double *yn, double K[13][NY]){
  double z[NY];
  for(int s=1;s<12;s++){
    for(int i=0;i<NY;i++) z[i]=0;
    for(int r=0;r<s;r++){ double a=RKA[s][r]; if(a!=0) for(int i=0;i<NY;i++) z[i]+=a*K[r][i]; }
    for(int i=0;i<NY;i++) z[i]=y[i]+h*z[i];
    rhs(P,t+RKC[s]*h,z,K[s],0);
  }
  for(int i=0;i<NY;i++) z[i]=0;
  for(int r=0;r<12;r++){ double b=RKB[r]; if(b!=0) for(int i=0;i<NY;i++) z[i]+=b*K[r][i]; }
  for(int i=0;i<NY;i++) yn[i]=y[i]+h*z[i];
}
/* res: 0 ende, 1 tfin, 2 Schritte, 3 sec, 4 J0, 5 max|1/J-1/J0|, 6 Verletzungen (>B), 7 min J, 8 Normdrift, 9 max|y^+y - I| (Gram), 10 Punkte,
        11 Spanne ||P rho||^2 (max-min), 12 Start ||P rho||^2 */
void run(int ch, double c, double B, const double *Mr, const double *Mi, const double *cd, const double *u0, double tend,
         double rtol, double wall, double jstop, int nts, const double *ts, double *Jg, double *res){
  Par P; P.ch=ch; P.c=c; P.B=B; P.hasRe=0;
  for(int i=0;i<16;i++){ P.CD[i]=cd[i]; for(int j=0;j<16;j++){ P.MrT[16*j+i]=Mr[16*i+j]; P.MiT[16*j+i]=Mi[16*i+j]; if(Mr[16*i+j]!=0) P.hasRe=1; } }
  double y[NY], yn[NY], K[13][NY], fn[NY];
  memcpy(y,u0,sizeof(y));
  double t=0.5, h=1e-5; Obs o,on;
  rhs(&P,t,y,K[0],&o);
  double J0=o.J, iJ0=1.0/J0, atol=rtol*1e-3, t0w=now(), phi=0, pmin=1e300, pmax=-1e300;
  memset(res,0,13*sizeof(double)); res[4]=J0; res[7]=J0;
  for(int i=0;i<nts;i++) Jg[i]=NAN;
  Jg[0]=J0; int it=1; long long steps=0, rej=0; int code=-1;
  while(code<0){
    double target = it<nts ? ts[it] : tend; if(target>tend) target=tend;
    double hh=h; int snap=0; if(t+hh>=target){ hh=target-t; snap=1; }
    rkstep(&P,t,y,hh,yn,K);
    rhs(&P,t+hh,yn,fn,&on);
    memcpy(K[12],fn,sizeof(fn));
    double en=errnorm(K,hh,y,yn,rtol,atol);
    if(!(en<1.0)){ h = hh*(isfinite(en)? fmax(0.2,0.9*pow(en,-0.125)) : 0.2); rkstep(&P,t,y,0,yn,K); rhs(&P,t,y,K[0],0); rej++;
      if(h<1e-14){ code=5; break; }
      if((rej&255)==0 && now()-t0w>wall){ code=3; break; }
      continue; }
    steps++; phi += hh*(fabs(on.beta)+fabs(on.alpha));
    double fac = en==0?10.0:fmin(10.0,0.9*pow(en,-0.125));
    if(!snap || hh*fac>h) h=hh*fac;
    t = snap?target:t+hh; memcpy(y,yn,sizeof(y)); memcpy(K[0],fn,sizeof(fn)); o=on;
    if(on.J<res[7]) res[7]=on.J;
    { double dev=fabs(1.0/on.J-iJ0); if(dev>res[5]) res[5]=dev; if(B>0 && (dev>B*(1+1e-9) || on.J<=0)) res[6]+=1; }
    { double q=0;
      double n0=0,n1=0,xr=0,xi=0; for(int i=0;i<16;i++){ double a=y[i],b=y[32+i],cc=y[16+i],d=y[48+i];
        n0+=a*a+b*b; n1+=cc*cc+d*d; xr+=a*cc+b*d; xi+=a*d-b*cc; }
      double nd=fabs(n0+n1-2.0); if(nd>res[8]) res[8]=nd;
      double gd=fmax(fmax(fabs(n0-1),fabs(n1-1)),hypot(xr,xi)); if(gd>res[9]) res[9]=gd;
      double tr1=n0+n1, J=on.J, m=on.m;
      switch(ch){ case 0: case 2: q=n0*n0+n1*n1+2*(xr*xr+xi*xi); if(ch==2) q-=tr1*tr1/16; break; case 1: q=tr1*tr1/16; break;
        case 3: q=J*J/0.875; break; case 4: q=m*m/16; break; case 5: q=tr1*tr1/16+J*J/0.875; break; case 6: q=J*J/0.875+m*m/16; break; }
      if(q<pmin) pmin=q; if(q>pmax) pmax=q; if(steps==1) res[12]=q; }
    res[10]+=1;
    if(snap && it<nts){ Jg[it]=on.J; it++; }
    if(jstop>0 && on.J<jstop){ code=1; break; }
    if(t>=tend-1e-12){ code=0; break; }
    if((steps&255)==0){ double el=now()-t0w;
      if(el>wall) code=3;
      else if(el>1.0 && (ch!=3 && c!=0)){ double need = fabs(on.beta)*(tend*tend-t*t)/(2*t); if(el*need/phi > wall) code=4; } }
  }
  res[0]=code; res[1]=t; res[2]=(double)steps; res[3]=now()-t0w; res[11]=pmax-pmin;
}
'''

def build():
    from scipy.integrate._ivp import dop853_coefficients as dc
    d = os.path.join(os.environ.get('TMPDIR', tempfile.gettempdir()), 'k925_c'); os.makedirs(d, exist_ok=True)
    arr = lambda nm, v: f"static const double {nm}[{len(v)}]={{" + ",".join(float(x).hex() for x in v) + "};\n"
    hdr = "static const double RKA[12][12]={" + ",".join("{" + ",".join(float(x).hex() for x in dc.A[i, :12]) + "}" for i in range(12)) + "};\n"
    hdr += arr('RKB', dc.B) + arr('RKC', dc.C[:12]) + arr('RKE3', dc.E3) + arr('RKE5', dc.E5)
    open(os.path.join(d, 'coef.h'), 'w').write(hdr); open(os.path.join(d, 'k925.c'), 'w').write(CSRC)
    so = os.path.join(d, 'k925.so')
    subprocess.run(['gcc', '-O3', '-march=native', '-ffp-contract=fast', '-shared', '-fPIC', '-o', so, os.path.join(d, 'k925.c'), '-lm'], check=True)
    return so

_LIB = None
CD = None; M0x = None
def init(so, cd, m0):
    global _LIB, CD, M0x
    _LIB = ctypes.CDLL(so); CD = np.ascontiguousarray(cd, float); M0x = m0

def bound(c_eff, Mm):
    """Bemerkung 4 (Beweis_H648): |1/J - 1/J0| <= (2D/t0 + 2 J_max/t0^4)/|c_eff|, D = ||M|| N^2, J_max = ||C|| N^2 = 1/2."""
    D = float(np.linalg.norm(Mm, 2))*2.0
    return (2*D/T0 + 2*0.5/T0**4)/abs(c_eff) if c_eff else 0.0

def c_eff_of(ch, c): return {'alle': c, '1': c/8, 'spurfrei': 0.875*c}.get(ch, 0.0)

def exakt(job):
    """job = (ch, c, u0, Mm oder None, rtol, tend, wall, jstop)"""
    ch, c, u0, Mm, rtol, tend, wall, jstop = job
    Mm = M0x if Mm is None else Mm
    u = np.ascontiguousarray(np.concatenate([u0.real[:, 0], u0.real[:, 1], u0.imag[:, 0], u0.imag[:, 1]]), float)
    Mr = np.ascontiguousarray(Mm.real, float); Mi = np.ascontiguousarray(Mm.imag, float)
    ts = np.ascontiguousarray(TS, float); Jg = np.empty(len(TS)); res = np.zeros(13)
    B = bound(c_eff_of(ch, c), Mm)
    P = lambda a: a.ctypes.data_as(ctypes.c_void_p)
    d = ctypes.c_double
    _LIB.run(ctypes.c_int(CH.index(ch)), d(c), d(B), P(Mr), P(Mi), P(CD), P(u), d(tend), d(rtol), d(wall), d(jstop), ctypes.c_int(len(ts)), P(ts), P(Jg), P(res))
    k = ('end', 'tfin', 'steps', 'sec', 'J0', 'dev', 'viol', 'minJ', 'nrm', 'gram', 'npts', 'pspan', 'p0')
    r = dict(zip(k, res.tolist())); r['end'] = int(r['end']); r['B'] = B; r['Jg'] = Jg
    return r

def koeff(ch, c, t, J, m):
    al, be = 1.0, t**-3
    if ch == 'alle': be += c*t/J**2
    elif ch == '1': be += c*t/(8*J**2)
    elif ch == 'spurfrei': be += 0.875*c*t/J**2
    elif ch == 'M': be += c*m*m*t/(32*J**2); al -= c*t*m/(16*J)
    elif ch == '1C': be += c*t/(8*J**2) - c*t/1.75
    elif ch == 'CM': be += c*m*m*t/(32*J**2) - c*t/1.75; al -= c*t*m/(16*J)
    return al, be

def adiab(job):
    """job = (ch, c, u0, Mm oder None, hmax). Näherung, siehe Kopf."""
    ch, c, u0, Mm, hmax = job
    Mm = M0x if Mm is None else Mm
    nM = float(np.linalg.norm(Mm, 2)); C = np.diag(CD)
    B = bound(c_eff_of(ch, c), Mm)
    u = u0.astype(complex).copy(); t = T0
    J0 = float(np.real(np.vdot(u, CD[:, None]*u))); m0 = float(np.real(np.vdot(u, Mm @ u)))
    def eig(al, be):
        E, V = np.linalg.eigh(al*Mm + be*C)
        lab = np.concatenate([[0], np.cumsum(np.diff(E) > abs(be)/8)])
        return E, V, lab[:, None] == lab[None, :]
    def diag_part(V, mask, v):
        w = V.conj().T @ v; ww = w.conj() @ w.T
        Cv = (V.conj().T @ (CD[:, None]*V))*mask; Mv = (V.conj().T @ (Mm @ V))*mask
        return float(np.real(np.sum(Cv*ww))), float(np.real(np.sum(Mv*ww)))
    Jb, mb = J0, m0
    for _ in range(4):
        al, be = koeff(ch, c, t, Jb, mb); E, V, mk = eig(al, be); Jb, mb = diag_part(V, mk, u)
    Jg = np.full(len(TS), np.nan); Jg[0] = J0; Jbg = np.full(len(TS), np.nan); Jbg[0] = Jb
    res = dict(end=0, J0=J0, Jb0=Jb, dev=abs(1/J0 - 1/J0), viol=0, minJ=J0, sepmin=np.inf, B=B, nsteps=0)
    it = 1
    while it < len(TS):
        nsub = max(1, int(np.ceil((TS[it] - t)/hmax))); h = (TS[it] - t)/nsub
        for _ in range(nsub):
            al, be = koeff(ch, c, t, Jb, mb); E, V, mk = eig(al, be)
            uh = V @ (np.exp(-0.5j*h*E)[:, None]*(V.conj().T @ u)); Jh, mh = diag_part(V, mk, uh)
            al, be = koeff(ch, c, t + h/2, Jh, mh); E, V, mk = eig(al, be)
            sep = abs(be)/max(abs(al)*nM, 1e-300); res['sepmin'] = min(res['sepmin'], sep)
            u = V @ (np.exp(-1j*h*E)[:, None]*(V.conj().T @ u)); t += h; res['nsteps'] += 1
            Jb, mb = diag_part(V, mk, u)
            J = float(np.real(np.vdot(u, CD[:, None]*u)))
            res['minJ'] = min(res['minJ'], J)
            if J > 0:
                dev = abs(1/J - 1/J0); res['dev'] = max(res['dev'], dev)
                if B and dev > B*(1 + 1e-9): res['viol'] += 1
            elif B: res['viol'] += 1
            if sep < SEP: res['end'] = 2; break
            if J < 1e-8: res['end'] = 1; break
        if res['end']: break
        t = TS[it]; Jg[it] = float(np.real(np.vdot(u, CD[:, None]*u))); Jbg[it] = Jb; it += 1
    res['tfin'] = float(t); res['Jg'] = Jg; res['Jbg'] = Jbg
    res['gram'] = float(np.abs(u.conj().T @ u - np.eye(2)).max())
    return res

def pooled(fn, jobs, name, so, cd, m0):
    t = time.time()
    with Pool(4, initializer=init, initargs=(so, cd, m0)) as pool: R = pool.map(fn, jobs, chunksize=1)
    print(f"   [{name}: {len(jobs)} Läufe, {time.time()-t:.0f} s]", flush=True)
    return R

def pct(v):
    v = np.asarray([x for x in v if np.isfinite(x)], float)
    return "-" if v.size == 0 else "/".join(f"{x:.4g}" for x in np.percentile(v, [10, 50, 90]))
def lage(r):
    """a(32)/a(t0) und Exponent d ln a/d ln t (Fit auf [4, 32]) aus a^3 = J/t."""
    J = r['Jg']; i = len(TS) - 1
    if not (np.isfinite(J[i]) and J[i] > 0): return None, None
    ar = ((J[i]/TEND)/(J[0]/T0))**(1/3); m = (TS >= 4) & (J > 0)
    ex = np.polyfit(np.log(TS[m]), np.log(J[m]/TS[m])/3, 1)[0]
    return ar, ex

# ====================================================================================================== Teil N
def teil_N():
    pl("\n################ Teil N (Läufe, Saat 650) ################")
    g, cd, m0 = aufbau(); so = build(); init(so, cd, m0)
    U = g['hitsC'](650, g['Cp']); N = len(U)
    J0s = np.array([float(np.real(np.vdot(u, cd[:, None]*u))) for u in U])
    pl(f"Saat 650, hitsC wie k923 (Klasse B, e8, H > 0 und ä > 0 bei t0 = 0,5 mit g = 1/t^3, Ablesung a^3 = J/t), {len(g['plus'])*len(g['minus'])*400} Ziehungen: {N} Treffer")
    pl(f"J0 min {J0s.min():.3e}, 10 % {np.percentile(J0s,10):.3e}, Median {np.median(J0s):.3e}, max {J0s.max():.3e};  ||M0|| = {np.linalg.norm(m0,2):.12g}, tr u^+u = 2, t_end = {TEND}")
    pl(f"Schranke (Bemerkung 4): |1/J - 1/J0| <= B = (2D/t0 + 2 J_max/t0^4)/|c| mit D = ||M|| tr u^+u = 2, J_max = 1/2: B = {bound(1,m0):.10g}/|c|, gleichwertig J >= 1/(1/J0 + B)")
    pl(f"X: DOP853 in C, direkt in t, rtol 1e-9, atol 1e-12, Zeitgrenze {WALL:.0f} s je Lauf, 4 Prozesse. A: adiabatische Näherung, Schritt <= 0,05, nur bei |beta| > {SEP:.0f} |alpha| ||M||.")
    ergebnis = {}

    def auswerten(tag, ch, c, us, Mms=None, mit_A=True, jstop=1e-8):
        Mms = Mms or [None]*len(us)
        X = pooled(exakt, [(ch, c, u, Mm, 1e-9, TEND, WALL, jstop) for u, Mm in zip(us, Mms)], 'X ' + tag, so, cd, m0)
        A = None
        if mit_A:
            A = pooled(adiab, [(ch, c, u, Mm, 0.05) for u, Mm in zip(us, Mms)], 'A ' + tag, so, cd, m0)
        ne = len(us)
        pl(f"\n== {tag} ==  ({ne} Läufe)")
        for e, txt in END.items():
            s = [r for r in X if r['end'] == e]
            if s: pl(f"   X {txt}: {len(s)}; t_Ende 10/50/90 % {pct([r['tfin'] for r in s])}")
        fx = [i for i in range(ne) if X[i]['end'] == 0]
        fa = [i for i in range(ne) if A is not None and A[i]['end'] == 0]
        if A is not None:
            pl(f"   A: bis 32: {len(fa)}; Trennungsbedingung verletzt (nicht anwendbar): {sum(r['end']==2 for r in A)}; J < 1e-8: {sum(r['end']==1 for r in A)}")
        nur_a = [i for i in fa if i not in fx]
        fertig = sorted(set(fx) | set(fa))
        pl(f"   t = 32 erreicht: X allein {len(fx)} von {ne} = {100*len(fx)/ne:.1f} %;  X oder A {len(fertig)} von {ne} = {100*len(fertig)/ne:.1f} % (davon nur A: {len(nur_a)});  in keinem Verfahren: {ne-len(fertig)}")
        best = {i: (X[i] if i in fx else A[i]) for i in fertig}
        viol_x = int(sum(r['viol'] for r in X)); viol_a = int(sum(r['viol'] for r in A)) if A else 0
        rv_x = sum(r['viol'] > 0 for r in X); rv_a = sum(r['viol'] > 0 for r in A) if A else 0
        if c_eff_of(ch, c):
            pl(f"   Schranke B = {X[0]['B']:.6g} (je Lauf bei Lambda verschieden: max {max(r['B'] for r in X):.6g}). Verletzungen X: {viol_x} Punkte in {rv_x} Läufen (geprüft {int(sum(r['npts'] for r in X))} Schritte, auch in nicht fertigen Läufen);  A: {viol_a} Punkte in {rv_a} Läufen")
            pl(f"   max |1/J - 1/J0| / B:  X {max(r['dev']/r['B'] for r in X):.4g}" + (f";  A (nur anwendbare) {max((r['dev']/r['B'] for r in A if r['end']==0), default=0):.4g}" if A else ""))
        minJ = [best[i]['minJ'] for i in fertig]
        unten = sum((X[i]['minJ'] < 1e-8 or (A is not None and A[i]['end'] == 1)) for i in range(ne))
        positiv = sum(best[i]['minJ'] > 1e-8 for i in fertig)
        pl(f"   J unter 1e-8 (X oder A): {unten} von {ne};  J > 1e-8 bis t = 32: {positiv} von {ne} = {100*positiv/ne:.1f} %")
        pl(f"   min J bis Ende (fertige Läufe) 10/50/90 % {pct(minJ)}; min J / J0 {pct([best[i]['minJ']/best[i]['J0'] for i in fertig])}")
        la = [lage(best[i]) for i in fertig]
        av = [x for x, _ in la if x is not None]; ex = [y for _, y in la if y is not None]
        if av:
            pl(f"   a(32)/a(t0) 10/50/90 % {pct(av)}, min {min(av):.4g}, max {max(av):.4g}; a(32) < a(t0) in {sum(x < 1 for x in av)} von {len(av)}")
            pl(f"   Exponent d ln a/d ln t auf [4, 32] 10/50/90 % {pct(ex)}, min {min(ex):.5f}, max {max(ex):.5f}")
        steps = [r['steps'] for r in X]
        pl(f"   X: Schritte Median {np.median(steps):.3g}, max {max(steps):.3g}; Laufzeit Summe {sum(r['sec'] for r in X):.0f} s; Normdrift max {max(r['nrm'] for r in X):.2e}, |u^+u - 1| max {max(r['gram'] for r in X):.2e}")
        if A: pl(f"   A: |u^+u - 1| max {max(r['gram'] for r in A):.2e}; kleinstes |beta|/(|alpha| ||M||) in anwendbaren Läufen {min((r['sepmin'] for r in A if r['end']==0), default=float('nan')):.3g}")
        sp_ = max(r['pspan']/max(abs(r['p0']), 1e-30) for r in X)
        pl(f"   ||P rho||^2 längs X (alle Läufe): größte relative Spanne {sp_:.3e}; Median {np.median([r['pspan']/max(abs(r['p0']),1e-30) for r in X]):.3e}")
        both = [i for i in fx if i in fa]
        if both:
            d32 = [abs(X[i]['Jg'][-1] - A[i]['Jg'][-1])/abs(X[i]['Jg'][-1]) for i in both]
            dall = [float(np.nanmax(np.abs(X[i]['Jg'] - A[i]['Jg'])/np.abs(X[i]['Jg']))) for i in both]
            db = [float(np.nanmax(np.abs(X[i]['Jg'] - A[i]['Jbg'])/np.abs(X[i]['Jg']))) for i in both]
            pl(f"   Prüfung A gegen X an {len(both)} gemeinsamen Läufen: rel. Abw. J(32) Median {np.median(d32):.2e}, max {max(d32):.2e}; größte über alle Stützstellen Median {np.median(dall):.2e}, max {max(dall):.2e} (mittlerer Anteil Jbar: Median {np.median(db):.2e}, max {max(db):.2e})")
        ergebnis[tag] = dict(N=ne, fx=len(fx), fany=len(fertig), viol=viol_x + viol_a, unten=unten, pos=positiv,
                             av=av, ex=ex, minJ=minJ, minJall=[min(X[i]['minJ'], A[i]['minJ'] if A else 1e9) for i in range(ne)])
        def pack(r): return {k: (None if k in ('Jg', 'Jbg') else v) for k, v in r.items() if k not in ('Jg', 'Jbg')}
        RUNS[tag] = dict(X=[pack(r) for r in X], A=[pack(r) for r in A] if A else None,
                         J32=[None if not np.isfinite(X[i]['Jg'][-1]) else float(X[i]['Jg'][-1]) for i in range(ne)])
        return X, A

    pl("\n################ b: volle Bestandsform (C = alle hermiteschen Matrizen), Lambda = 0 ################")
    pl("Kontrolle c = 0 (kein Kompensator-Beitrag; Lauf endet bei J < 1e-8):")
    auswerten("c = 0", 'alle', 0.0, U, mit_A=False, jstop=1e-8)
    for c in (1.0, 0.1, 0.01, -1.0):
        auswerten(f"c = {c:g}", 'alle', c, U)

    pl("\n################ Zusatz ohne Wertung: Lambda positiv semidefinit, ||gamma Lambda|| = 1, in M aufgenommen, c = 1 ################")
    Ms = []
    for i in range(N):
        rng = np.random.default_rng([650, i]); A_ = rng.normal(size=(16, 16)) + 1j*rng.normal(size=(16, 16))
        L_ = A_ @ A_.conj().T; L_ /= np.linalg.norm(L_, 2); Ms.append(m0 + L_)
    pl("Je Lauf eigene Matrix Lambda = A A^+/||A A^+|| (A komplex Gauß, Saat [650, i]).")
    auswerten("Lambda, c = 1", 'alle', 1.0, U, Mms=Ms)

    pl("\n################ c: die sechs anderen Kanäle, gamma^2/lambda_H wie im vollen Fall mit c = 1 ################")
    for ch, nm in (('1', '{1}'), ('spurfrei', 'spurfrei'), ('C', '{C}'), ('M', '{M}'), ('1C', '{1,C}'), ('CM', '{C,M}')):
        auswerten(f"Kanal {nm}", ch, 1.0, U, mit_A=(ch != 'C'))

    pl("\n################ Kontrollen ################")
    for c, lab in ((0.01, 'c = 0.01'), (1.0, 'c = 1')):
        fx = [i for i, r in enumerate(RUNS[lab]['X']) if r['end'] == 0]
        idx = sorted(fx, key=lambda i: RUNS[lab]['X'][i]['sec'])[:10]
        a_ = pooled(exakt, [('alle', c, U[i], None, 1e-9, TEND, 4*WALL, 0) for i in idx], 'tol9', so, cd, m0)
        b_ = pooled(exakt, [('alle', c, U[i], None, 1e-11, TEND, 8*WALL, 0) for i in idx], 'tol11', so, cd, m0)
        d = [float(np.nanmax(np.abs(x['Jg'] - y['Jg'])/np.abs(y['Jg']))) for x, y in zip(a_, b_)]
        pl(f"Toleranz, {lab}: rtol 1e-11 gegen 1e-9 an 10 Läufen (die 10 schnellsten fertigen): fertig {sum(r['end']==0 for r in b_)} von 10; max rel. Abw. J über alle Stützstellen {max(d):.2e}")
    idx = [i for i, r in enumerate(RUNS['c = 1']['X']) if r['end'] != 0][:10]
    a_ = pooled(adiab, [('alle', 1.0, U[i], None, 0.05) for i in idx], 'h 0.05', so, cd, m0)
    b_ = pooled(adiab, [('alle', 1.0, U[i], None, 0.0125) for i in idx], 'h 0.0125', so, cd, m0)
    d = [float(np.nanmax(np.abs(x['Jg'] - y['Jg'])/np.abs(y['Jg']))) for x, y in zip(a_, b_)]
    pl(f"Schrittweite A, c = 1, 10 nur mit A fertige Läufe: h 0,05 gegen 0,0125, max rel. Abw. J {max(d):.2e}")
    # C-Code gegen scipy DOP853 (Python), kurze Strecke
    from scipy.integrate import DOP853
    order = np.argsort(-J0s)
    for ch, c in (('alle', 1.0), ('alle', -1.0), ('M', 1.0), ('CM', 1.0)):
        u = U[order[0]]
        def fun(t, y):
            v = y.reshape(16, 2); J = np.real(np.vdot(v, cd[:, None]*v)); m = np.real(np.vdot(v, m0 @ v))
            al, be = koeff(ch, c, t, J, m); return (-1j*(al*(m0 @ v) + be*(cd[:, None]*v))).ravel()
        s = DOP853(fun, T0, u.ravel().astype(complex), 0.6, rtol=1e-12, atol=1e-15)
        while s.status == 'running': s.step()
        vv = s.y.reshape(16, 2); Jp = float(np.real(np.vdot(vv, cd[:, None]*vv)))
        r = exakt((ch, c, u, None, 1e-11, 0.6, 600, 0))
        i6 = int(np.argmin(np.abs(TS - 0.6)))
        pl(f"C gegen scipy, Kanal {ch}, c = {c:g}, größtes J0, t = 0,6: J = {r['Jg'][i6]:.12e} / {Jp:.12e}, rel. {abs(r['Jg'][i6]-Jp)/abs(Jp):.1e}")

    pl("\n################ Werte für die Wolfram-Gegenprobe ################")
    five = [int(i) for i in order[:5]]
    pl(f"5 Starts mit größtem J0 (Auswahl wegen Rechenzeit): Indizes {five}")
    par = {}
    for nm, i in zip(('P0', 'P1', 'P2', 'P3', 'P4'), five):
        u = U[i]
        par[nm] = [[int(a), int(b), float(u[a, b].real), float(u[a, b].imag)] for a in range(16) for b in range(2) if abs(u[a, b]) > 0]
        pl(f"{nm} (Start {i}): u0 " + "; ".join(f"[{a+1},{b+1}] = ({x:.17g}, {y:.17g})" for a, b, x, y in par[nm]) + f"; J0 = {J0s[i]:.6g}")
    keys = [(nm, i, c) for nm, i in zip(par, five) for c in (1.0, 0.1, -1.0)]
    rs = pooled(exakt, [('alle', c, U[i], None, 1e-12, 2.0, 600, 0) for nm, i, c in keys], 'Wolfram-Werte', so, cd, m0)
    for (nm, i, c), r in zip(keys, rs):
        tag = {1.0: 'c1', 0.1: 'c01', -1.0: 'cm1'}[c]
        for tp, lab in ((0.6, '06'), (1.0, '1'), (2.0, '2')):
            k = int(np.argmin(np.abs(TS - tp))); pl(f"{nm}_{tag}_J{lab} = {r['Jg'][k]:.12e}")

    D = dict(TS=TS.tolist(), N=N, J0=J0s.tolist(), C4=(4*cd).astype(int).tolist(), Sint=np.rint((m0/1j).real*np.sqrt(15)).astype(int).tolist(),
             starts=[[[int(a), int(b), float(u[a, b].real), float(u[a, b].imag)] for a in range(16) for b in range(2) if abs(u[a, b]) > 0] for u in U],
             gegen=par, gegen_idx=five, laeufe=RUNS)
    bild_daten(D, U, order, so, cd, m0)
    D['anteile'] = {k: dict(N=v['N'], pos=v['pos'], unten=v['unten'], fany=v['fany'], fx=v['fx']) for k, v in ergebnis.items()}
    json.dump(D, open(os.path.join(HERE, 'k925_daten.json'), 'w'), separators=(',', ':'))
    return ergebnis

def bild_daten(D, U, order, so, cd, m0):
    """J(t) für 6 Starts: die ersten 6 (nach Index) mit J0 über dem 40. Perzentil, c = 0 und c = 0.1."""
    J0 = np.array(D['J0'])
    X1 = D['laeufe']['c = 0.1']['X']
    idx = [i for i in range(len(U)) if J0[i] > np.percentile(J0, 60) and X1[i]['end'] == 0][:6]
    a_ = pooled(exakt, [('alle', 0.0, U[i], None, 1e-9, TEND, 600, 1e-8) for i in idx], 'Bild c=0', so, cd, m0)
    b_ = pooled(exakt, [('alle', 0.1, U[i], None, 1e-9, TEND, 600, 0) for i in idx], 'Bild c=0.1', so, cd, m0)
    clean = lambda v: [None if not np.isfinite(x) else float(x) for x in v]
    D['bild'] = dict(idx=idx, c0=[clean(r['Jg']) for r in a_], c0end=[[r['tfin'], 1e-8] for r in a_], c01=[clean(r['Jg']) for r in b_])

def nachtrag():
    """Nachträglich (nach dem Hauptlauf, ohne Kriterium): {M}, {C,M}: ist J -> 0 echt? {1,C}: Schranke. Liest k925_daten.json, hängt an k925_out.txt an."""
    from scipy.integrate import solve_ivp
    LOG.extend(open(os.path.join(HERE, 'k925_out.txt')).read().rstrip("\n").split("\n"))
    D = json.load(open(os.path.join(HERE, 'k925_daten.json')))
    g, cd, m0 = aufbau(); init(build(), cd, m0); U = g['hitsC'](650, g['Cp'])
    pl("\n################ Nachtrag (nachträglich, ohne Kriterium) ################")
    pl("Kanäle {M}, {C,M}: Erreicht J wirklich null? Ende bei J < 1e-6, 1e-8, 1e-10 (C-Code, rtol 1e-11), dazu scipy DOP853 bis J = 1e-6 (rtol 1e-11).")
    for ch in ('M', 'CM'):
        for i in (0, 37, 100):
            ts = [exakt((ch, 1.0, U[i], None, 1e-11, TEND, 60, js))['tfin'] for js in (1e-6, 1e-8, 1e-10)]
            u = U[i]
            def fun(t, y):
                v = y.reshape(16, 2); J = np.real(np.vdot(v, cd[:, None]*v)); m = np.real(np.vdot(v, m0 @ v))
                al, be = koeff(ch, 1.0, t, J, m); return (-1j*(al*(m0 @ v) + be*(cd[:, None]*v))).ravel()
            def ev(t, y):
                v = y.reshape(16, 2); return np.real(np.vdot(v, cd[:, None]*v)) - 1e-6
            ev.terminal = True
            so_ = solve_ivp(fun, (T0, TEND), u.ravel().astype(complex), method='DOP853', rtol=1e-11, atol=1e-14, events=ev)
            v = so_.y[:, -1].reshape(16, 2); J = np.real(np.vdot(v, cd[:, None]*v)); m = np.real(np.vdot(v, m0 @ v))
            pl(f"  Kanal {ch}, Start {i}: t(J<1e-6/1e-8/1e-10) = {ts[0]:.9f}/{ts[1]:.9f}/{ts[2]:.9f}; scipy t(J=1e-6) = {so_.t[-1]:.9f}, dort m^2/J = {m*m/J:.4g}")
    pl("  Befund: die Zeiten laufen auf einen endlichen Wert zu; J erreicht null, dort divergieren die Koeffizienten (m/J, m^2/J^2) und die Gleichung endet.")
    B = (8/1.0)*(2*2.0/T0 + 2*0.5/T0**4) + (4/0.875)*2*0.5
    X = D['laeufe']['Kanal {1,C}']['X']; A = D['laeufe']['Kanal {1,C}']['A']
    dX = max(r['dev'] for r in X); dA = max(r['dev'] for r in A)
    pl("Kanal {1,C} (von Hand): g = 1/t^3 + c t/(8 J^2) - c t/(2T) und m' = -g J' geben Phi = 1/J: Phi' = (8/(c t))(m' + J'/t^3) - (4/T) J',")
    pl(f"  also |1/J - 1/J0| <= (8/c)(2D/t0 + 2 J_max/t0^4) + (4/T) 2 J_max = {B:.6g} bei c = 1. Numerisch max |1/J - 1/J0|: X {dX:.4g}, A {dA:.4g}; Verletzungen: {sum(r['dev'] > B for r in X + A)}.")
    pl("  Grund: der Anteil {1} trägt das c t/J^2 (Sperre), der Anteil {C} nur einen Term ohne J. Diese Schranke stand nicht in der Vorab-Notiz.")

RUNS = {}
def main():
    t_all = time.time()
    pl("H650 / k925: Sperr-Potential aus der Bestandsform des Heisenberg-Kompensators")
    with open('/proc/meminfo') as fh: mi = {l.split(':')[0]: int(l.split()[1]) for l in fh}
    pl(f"Freier Arbeitsspeicher vor dem Lauf: verfügbar {mi['MemAvailable']/1e6:.2f} GB von {mi['MemTotal']/1e6:.2f} GB; OMP_NUM_THREADS = {os.environ.get('OMP_NUM_THREADS')}")
    teil_E()
    g, cd, m0 = aufbau(); kanal_zahlen(m0, np.diag(cd))
    nE, fE = sum(OK), len(OK) - sum(OK)
    pl(f"Teil E: {nE} PASS, {fE} FAIL")
    E = teil_N()
    # ------------------------------------------------------------------ Schlusszeilen
    cs = ('c = 1', 'c = 0.1', 'c = 0.01', 'c = -1')
    a_ok = fE == 0
    viol = sum(E[k]['viol'] for k in cs)
    anyf = {k: 100*E[k]['fany']/E[k]['N'] for k in cs}; xf = {k: 100*E[k]['fx']/E[k]['N'] for k in cs}
    ctrl = E['c = 0']['unten'] == E['c = 0']['N']
    b_ok = viol == 0 and all(v >= 90 for v in anyf.values()) and ctrl
    b_x = viol == 0 and all(v >= 90 for v in xf.values()) and ctrl
    c_ok = E['c = 1']['pos'] == E['c = 1']['N'] and viol == 0
    pl("\n################ Kriterien (nach Wortlaut der Vorab-Notiz) ################")
    pl(f"Kriterium a: {PF(a_ok)}  (SymPy-Reste 0; die Wolfram-Gegenprobe k925b steht getrennt)")
    pl("Kriterium b: " + PF(b_ok) + f"  (Schranken-Verletzungen {viol}; t = 32 erreicht (X oder Näherung A): " + ", ".join(f"{k}: {anyf[k]:.1f} %" for k in cs)
       + f"; Kontrolle c = 0: J < 1e-8 in {E['c = 0']['unten']} von {E['c = 0']['N']}).  Nur mit dem exakten Integrator X: {PF(b_x)} (" + ", ".join(f"{k}: {xf[k]:.1f} %" for k in cs) + ")")
    pl(f"Kriterium c: {PF(c_ok)}  (volle Bestandsform, c = 1: J > 1e-8 bis t = 32 in {E['c = 1']['pos']} von {E['c = 1']['N']}; Kanäle: "
       + ", ".join(f"{k[6:]} {E[k]['pos']}/{E[k]['N']}" for k in E if k.startswith('Kanal')) + ")")
    pl("Angesagt in b (a(32) < a(t0) in allen Läufen, Exponent nahe -1/3): " + "; ".join(
        f"{k}: {sum(x<1 for x in E[k]['av'])}/{len(E[k]['av'])}, Median-Exponent {np.median(E[k]['ex']):.5f}" for k in cs))
    pl(f"\nGesamtlaufzeit {time.time()-t_all:.0f} s")

if __name__ == "__main__":
    if sys.argv[1:] == ['nachtrag']: nachtrag()
    else: main()
