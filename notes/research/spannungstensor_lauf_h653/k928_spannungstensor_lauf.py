# H653 / k928: OP5-Sonden-Lauf mit dem tatsächlichen Spannungstensor der Kompensator-Kinetik
# (Vorab_H653_Spannungstensor_Lauf.md). Abgeleitet aus k927_kompensator_kinetik.py (H652).
# Teil a (SymPy, exakt): Spannungstensor für drei Wahlen von n; Variation mit L_H^(s) = N a^3 [mu a^(2s) Tr(Hdot^2)/(2N^2)
#   - lambda_H Tr(H-Lambda)^2] mit symbolischem s.
# Teil b, b', c (Zahlen): volle Gleichungen, DOP853 in C direkt in t; keine adiabatische oder gemittelte Näherung.
# Aufruf: OMP_NUM_THREADS=1 python k928_spannungstensor_lauf.py {a|messen|lauf}
#   'a' beginnt k928_out.txt neu; 'messen' und 'lauf' hängen an.
import os, sys, json, time, ctypes, subprocess, tempfile
sys.dont_write_bytecode = True
import numpy as np
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
H650 = os.path.join(os.path.dirname(HERE), 'sperr_potential_bestand_h650')
H652 = os.path.join(os.path.dirname(HERE), 'kompensator_kinetik_h652')
sys.path.insert(0, H652)
from k927_kompensator_kinetik import aufbau, reduktion, pct, TS, T0, TEND   # Aufbau, Starts, Reduktion, Stützstellen
OUT = os.path.join(HERE, 'k928_out.txt')
DAT = os.path.join(HERE, 'k928_daten.json')
def pl(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True)
    with open(OUT, 'a') as fh: fh.write(s + "\n")
OK = []
def check(name, cond, rest=None):
    OK.append(bool(cond)); pl(f"  [{'PASS' if cond else 'FAIL'}] {name}" + ("" if rest is None else f"   Rest: {rest}"))

# ====================================================================================================== Teil a
def teil_a():
    import sympy as sp
    I = sp.I; t = sp.Symbol('t', real=True)
    pl("################ Teil a (SymPy " + sp.__version__ + ", exakt) ################")
    pl("-- a-i: Metrik diag(-N^2, a1^2, a2^2, a3^2), H nur von t, A = 0; L = -(kappa_c^2/4) sqrt(-g) Tr(X_mn X^mn), X_mn = n_n D_m H - n_m D_n H --")
    pl("   Hdot steht als reeller Skalar (X_mn = (n_n d_m0 - n_m d_n0) Hdot faktorisiert exakt; Hdot^2 -> Tr Hdot^2).")
    pl("   Energiedichte rho = -(1/(a1 a2 a3)) dL/dN, Druck p_i = (a_i/(N a1 a2 a3)) dL/da_i (orthonormale Komponenten, T = -2/sqrt(-g) dS/dg^mn).")
    N, a1, a2, a3, kc, a = sp.symbols('N a1 a2 a3 kappa_c a', positive=True)
    Hd = sp.Symbol('Hdot', real=True)
    g = sp.diag(-N**2, a1**2, a2**2, a3**2); gi = g.inv(); DH = [Hd, 0, 0, 0]
    faelle = (
        ("n_mu = (-1,1,0,0) fest (kovariant)", gi*sp.Matrix([-1, 1, 0, 0]), sp.Matrix([-1, 1, 0, 0]), -1,
         kc**2*a2*a3*Hd**2/(2*N*a1), kc**2*Hd**2/(2*N**2*a1**2), (-1, 1, 1), sp.Rational(1, 3)),
        ("n^mu = (1,1,0,0) fest (kontravariant)", sp.Matrix([1, 1, 0, 0]), g*sp.Matrix([1, 1, 0, 0]), 1,
         kc**2*a1**3*a2*a3*Hd**2/(2*N), kc**2*a1**2*Hd**2/(2*N**2), (3, 1, 1), sp.Rational(5, 3)),
        ("n im orthonormalen Rahmen fest, n^mu = (1/N, 1/a1, 0, 0)", sp.Matrix([1/N, 1/a1, 0, 0]), g*sp.Matrix([1/N, 1/a1, 0, 0]), 0,
         kc**2*a1*a2*a3*Hd**2/(2*N), kc**2*Hd**2/(2*N**2), (1, 1, 1), sp.Integer(1)))
    for name, nu, nd, s, L_hand, rho_hand, p_hand, mittel_hand in faelle:
        pl(f"  Fall: {name}")
        X = sp.Matrix(4, 4, lambda m, v: nd[v]*DH[m] - nd[m]*DH[v])
        XX = sum(gi[m, m]*gi[v, v]*X[m, v]**2 for m in range(4) for v in range(4))
        L = sp.factor(-(kc**2)/4*N*a1*a2*a3*XX)
        rho = sp.simplify(-sp.diff(L, N)/(a1*a2*a3))
        p = [sp.simplify(ai*sp.diff(L, ai)/(N*a1*a2*a3)) for ai in (a1, a2, a3)]
        n2 = sp.simplify((nd.T*nu)[0])
        pl(f"    Werkzeug: L = {L};  rho = {rho};  (p1,p2,p3) = {tuple(p)};  n^2 = {n2}")
        r = sp.simplify(L - L_hand); check("Lagrange-Funktion wie Handwert", r == 0, r)
        r = sp.simplify(rho - rho_hand); check("Energiedichte wie Handwert", r == 0, r)
        for i in range(3):
            r = sp.simplify(p[i] - p_hand[i]*rho_hand); check(f"Druck p{i+1} = {p_hand[i]} rho", r == 0, r)
        iso = {a1: a, a2: a, a3: a}
        gew = sp.simplify(a*sp.diff(sp.log(sp.simplify(L.subs(iso))), a))
        check(f"isotropes Gewicht: L ~ a^(3+2s) mit s = {s}", sp.simplify(gew - (3 + 2*s)) == 0, f"Exponent {gew}")
        mitt = sp.simplify(sum(p).subs(iso)/(3*rho.subs(iso)))
        check(f"mittlerer Druck = {mittel_hand} rho (= (1+2s/3) rho)", mitt == mittel_hand and mittel_hand == 1 + sp.Rational(2*s, 3), mitt)
        if s == 0: check("n ist für alle a1 ein Null-Vektor", n2 == 0, n2)
        else: check("n ist nur bei a1 = 1 (N = 1) null", sp.simplify(n2.subs({N: 1, a1: 1})) == 0 and n2 != 0, n2)

    pl("\n-- a-ii: Variation der reduzierten Wirkung (n = 3 Moden, u 3x2), N, X0 frei, s symbolisch --")
    s = sp.Symbol('s', real=True)
    kap, rv, lam, gam, mu = sp.symbols('kappa rho_vac lambda_H gamma mu')
    n, nc = 3, 2
    c = sp.symbols('c1:4', real=True); C = sp.diag(*c)
    def herm(pref, fun):
        mk = (lambda nm: sp.Function(nm, real=True)(t)) if fun else (lambda nm: sp.Symbol(nm, real=True))
        d = [mk(f'{pref}{i}{i}') for i in range(n)]; od = {}
        for i in range(n):
            for j in range(i + 1, n): od[(i, j)] = (mk(f'{pref}x{i}{j}'), mk(f'{pref}y{i}{j}'))
        H = sp.Matrix(n, n, lambda i, j: d[i] if i == j else (od[(i, j)][0] + I*od[(i, j)][1] if i < j else od[(j, i)][0] - I*od[(j, i)][1]))
        return H, d, od
    M, _, _ = herm('m', False); Lam, _, _ = herm('L', False); H, hd, hod = herm('h', True)
    hv = hd + [v for k in hod for v in hod[k]]
    Fn = lambda nm: sp.Function(nm)(t)
    Na, a_, b0, q, r_, Z = (Fn(x) for x in ('N', 'a', 'b0', 'q', 'r', 'Z'))
    Na = sp.Function('N', positive=True)(t); a_ = sp.Function('a', positive=True)(t)
    f = Fn('f')
    P = sp.Matrix(n, nc, lambda i, k: Fn(f'P{i}{k}')); Pc = sp.Matrix(n, nc, lambda i, k: Fn(f'Pc{i}{k}'))
    U = sp.Matrix(n, nc, lambda i, k: Fn(f'U{i}{k}')); Uc = sp.Matrix(n, nc, lambda i, k: Fn(f'Uc{i}{k}'))
    tr = lambda X: sum(X[i, i] for i in range(X.shape[0]))
    X0 = tr(Pc.T*C*P)
    kin = I/2*sum(Pc[i, k]*P[i, k].diff(t) - Pc[i, k].diff(t)*P[i, k] for i in range(n) for k in range(nc))
    Hdm = H.diff(t)
    T2 = tr(Hdm*Hdm); V2 = tr((H - Lam)*(H - Lam))
    L = (-3/kap*(a_**2*b0.diff(t) + Na*a_*b0**2) - Na*a_**3*rv + a_**3*(kin - Na*tr(Pc.T*(M + gam*H)*P))
         + Na*a_**3*(mu*a_**(2*s)*T2/(2*Na**2) - lam*V2) + q*(Na - X0.diff(t)) + 3*r_*(a_ - b0*X0))
    def EL(y): return sp.diff(L, y) - sp.diff(sp.diff(L, y.diff(t)), t)
    sub = {}
    for i in range(n):
        for k in range(nc):
            sub[P[i, k]] = a_**sp.Rational(-3, 2)*U[i, k]; sub[Pc[i, k]] = a_**sp.Rational(-3, 2)*Uc[i, k]
    su = lambda e: e.subs(sub, simultaneous=True).doit()
    ex = lambda e: sp.expand(sp.powsimp(sp.expand(e)))
    rho = U*Uc.T
    elh = {v: su(EL(v)) for v in hv}
    E = sp.zeros(n)
    for i in range(n):
        E[i, i] = elh[hd[i]]
        for j in range(i + 1, n):
            x, y = hod[(i, j)]
            E[i, j] = (elh[x] + I*elh[y])/2; E[j, i] = (elh[x] - I*elh[y])/2
    PH = mu*a_**(3 + 2*s)*Hdm/Na
    soll = -PH.diff(t) - Na*(2*lam*a_**3*(H - Lam) + gam*rho)
    res = (E - soll).applyfunc(ex)
    check("H-Gleichung: d/dt(mu a^(3+2s) Hdot/N) = -N [2 lambda a^3 (H - Lambda) + gamma rho], 9 Einträge", res == sp.zeros(n), 0 if res == sp.zeros(n) else res)
    bad = []
    for i in range(n):
        for k in range(nc):
            e = su(EL(Pc[i, k]))
            so_ = a_**sp.Rational(3, 2)*(I*U[i, k].diff(t) - (Na*(M + gam*H)*U)[i, k] + (q.diff(t) - 3*r_*b0)/a_**3*(C*U)[i, k])
            bad.append(sp.simplify(ex(e - so_)))
    check("Sondengleichung: i u' = N (M + gamma H) u - f C u, f = (q' - 3 r b0)/a^3, 6 Komponenten", all(x == 0 for x in bad), set(bad))
    def udot(fv):
        HH = Na*(M + gam*H) - fv*C
        V = -I*HH*U; Vc = (I*(Uc.T*HH)).T
        d = {}
        for i in range(n):
            for k in range(nc): d[U[i, k].diff(t)] = V[i, k]; d[Uc[i, k].diff(t)] = Vc[i, k]
        return d
    pH = (1 + 2*s/3)*mu*a_**(2*s)*T2/(2*Na**2) - lam*V2
    Ea = su(EL(a_))
    Ea = Ea.subs({r_: 2*a_*(a_.diff(t) - Na*b0)/(kap*Z)}).subs(b0, a_/Z).doit().subs(Z.diff(t), Na).doit()
    Ea = sp.expand(sp.powsimp(sp.expand(Ea.subs(udot(f)).doit())))
    fsol = sp.solve(Ea, f)
    JU = tr(Uc.T*C*U)
    Uc00 = sp.solve(sp.Eq(JU, a_**3*Z), Uc[0, 0])[0]
    gsoll = rv/Z + 1/(kap*Z**3) - pH/Z
    def nullq(e):
        num = sp.numer(sp.together(e))
        num = sp.expand(num.subs(Uc[0, 0], Uc00))
        num = sp.numer(sp.together(num))
        return sp.simplify(sp.expand(sp.powsimp(sp.expand(num))))
    diff = nullq(-fsol[0]/Na - gsoll)
    check("a-Gleichung: g = -f/N = rho_vac/X0 + 1/(kappa X0^3) - p_H/X0, p_H = (1+2s/3) mu a^(2s) Tr(Hdot^2)/(2N^2) - lambda Tr(H-Lambda)^2  (auf J = a^3 X0)", len(fsol) == 1 and diff == 0, diff)
    qN = sp.solve(su(EL(Na)), q)[0]
    qsoll = 3*a_*b0**2/kap + a_**3*rv + tr(Uc.T*(M + gam*H)*U) + a_**3*(mu*a_**(2*s)*T2/(2*Na**2) + lam*V2)
    rr = sp.simplify(ex(qN - qsoll))
    check("N-Gleichung: q = 3 a b0^2/kappa + a^3 rho_vac + u^+(M + gamma H)u + a^3 (mu a^(2s) Tr Hdot^2/(2N^2) + lambda Tr(H-Lambda)^2)", rr == 0, rr)
    fg = -Na*gsoll
    Hdd = {}
    lhs = PH.diff(t)
    rhsH = -Na*(2*lam*a_**3*(H - Lam) + gam*rho)
    for i in range(n):
        v = hd[i]; Hdd[v.diff(t, 2)] = sp.solve(sp.Eq(lhs[i, i], rhsH[i, i]), v.diff(t, 2))[0]
        for j in range(i + 1, n):
            x, y = hod[(i, j)]
            Hdd[x.diff(t, 2)] = sp.solve(sp.Eq((lhs[i, j] + lhs[j, i])/2, (rhsH[i, j] + rhsH[j, i])/2), x.diff(t, 2))[0]
            Hdd[y.diff(t, 2)] = sp.solve(sp.Eq((lhs[i, j] - lhs[j, i])/(2*I), (rhsH[i, j] - rhsH[j, i])/(2*I)), y.diff(t, 2))[0]
    qrec = qsoll.subs(b0, a_/Z); rrec = 2*a_*(a_.diff(t) - Na*a_/Z)/(kap*Z)
    kons = qrec.diff(t) - 3*rrec*a_/Z - a_**3*fg
    kons = kons.subs(Hdd).doit().subs(Z.diff(t), Na).doit().subs(udot(fg)).doit()
    Jd = sp.expand(JU.diff(t).subs(udot(fg)).doit())
    kons = kons.subs(a_.diff(t), (Jd - a_**3*Na)/(3*a_**2*Z))
    num = nullq(kons)
    check("Konsistenz: q' - 3 r b0 = a^3 f auf der Zwangsfläche J = a^3 X0 (System geschlossen)", num == 0, 0 if num == 0 else 'ungleich 0')

    pl("\n-- a-iii: Bilanz (N = 1, X0 = t, rho_vac = 0), s symbolisch --")
    pH1 = (1 + 2*s/3)*mu*a_**(2*s)*T2/2 - lam*V2
    g1 = 1/(kap*t**3) - pH1/t
    ud1 = {k: v.subs(Na, 1) for k, v in udot(-g1*Na).items()}
    m_tot = tr(Uc.T*(M + gam*H)*U)
    EH = a_**3*(mu*a_**(2*s)*T2/2 + lam*V2)
    Hdd1 = {k: v.subs(Na, 1).doit() for k, v in Hdd.items()}
    Jd1 = sp.expand(JU.diff(t).subs(ud1).doit())
    bil = (m_tot + EH).diff(t) + Jd1/(kap*t**3) - pH1*JU/t**2
    bil = bil.subs(Hdd1).doit().subs(ud1).doit().subs(a_.diff(t), (Jd1/t - JU/t**2)/(3*a_**2)).doit()
    Uc00 = sp.solve(sp.Eq(JU, a_**3*t), Uc[0, 0])[0]
    num = nullq(bil)
    check("d(m_tot + E_H)/dt = -J'/(kappa t^3) + p_H^(s) J/t^2", num == 0, 0 if num == 0 else 'ungleich 0')
    pl(f"  Teil a gesamt: {sum(OK)} PASS, {len(OK)-sum(OK)} FAIL")
    pl("  Gleichungen des Laufs (N = 1, X0 = t, Lambda = 0, kappa = 1, rho_vac = 0; J = tr u^+Cu, a^3 = J/t):")
    pl("    H' = P/(mu a^(3+2s));  P' = -2 lambda (J/t) H - gamma u u^+;  i u' = [M + gamma H + g C] u;  g = 1/t^3 - [(1+2s/3) Tr P^2/(2 mu a^(6+2s)) - lambda Tr H^2]/t")

# ====================================================================================================== Zahlen
CSRC = r'''
#include <math.h>
#include <string.h>
#include <time.h>
#include "coef.h"
/* D = Dimension des invarianten Unterraums (8 oder 12), Basis: Eigenbasis von C darauf.
   y: u (ur[k][i] = y[D k+i], ui = y[2D+D k+i]); H ab 4D; P ab 4D+D*D; w bei 4D+2D*D (Bilanzintegral).
   hermitesch H = R + iI als reelle DxD-Matrix A = R + I (zeilenweise; R = (A+A^T)/2, I = (A-A^T)/2, Summe A^2 = Tr H^2). */
#define DD (D*D)
#define NU (4*D)
#define NW (NU+2*DD)
#define NY (((NW+1)+7)/8*8)
typedef struct { int mode, s; double lam, mu, gam, c; double CD[D]; double MrT[DD], MiT[DD]; } Par;
typedef struct { double J, mtot, EH, trH2, trP2, g; } Obs;
/* a^3 = J/t; fa = 1/a^(3+2s) (in H'), fk = 1/a^(6+2s) (kinetische Dichte Tr P^2 fk/(2 mu)) */
static inline void potenzen(int s, double J, double t, double *fa, double *fk){
  double i3=t/J;
  if(s==0){ *fa=i3; *fk=i3*i3; return; }
  double i1=cbrt(i3), i2=i1*i1;          /* 1/a, 1/a^2 */
  if(s==-1){ *fa=i1; *fk=i2*i2; }        /* 1/a, 1/a^4 */
  else { *fa=i3*i2; *fk=i3*i3*i2; }      /* 1/a^5, 1/a^8 */
}
static void rhs(const Par *restrict P, double t, const double *restrict y, double *restrict d, Obs *o){
  const double *u=y, *h=y+NU, *p=y+NU+DD;
  double Kr[DD], Ki[DD];  /* (M + gam H)^T zeilenweise = Spalten */
  double J=0;
  for(int i=0;i<D;i++) J+=P->CD[i]*(u[i]*u[i]+u[2*D+i]*u[2*D+i]+u[D+i]*u[D+i]+u[3*D+i]*u[3*D+i]);
  double trH2=0, trP2=0, g;
  if(P->mode==0){
    double hg=0.5*P->gam, T[DD];
    for(int i=0;i<D;i++) for(int j=0;j<D;j++) T[D*j+i]=h[D*i+j];
    for(int i=0;i<DD;i++){ Kr[i]=P->MrT[i]+hg*(T[i]+h[i]); Ki[i]=P->MiT[i]+hg*(T[i]-h[i]); }
    for(int i=0;i<DD;i++){ trH2+=h[i]*h[i]; trP2+=p[i]*p[i]; }
    double fa,fk; potenzen(P->s,J,t,&fa,&fk);
    double pH_ = (1.0+2.0*P->s/3.0)*trP2*fk/(2*P->mu) - P->lam*trH2;
    g = 1.0/(t*t*t) - pH_/t;
  } else {  /* H650: H eliminiert (nur globale Phase auf u), g = 1/t^3 + c t/J^2 */
    memcpy(Kr,P->MrT,sizeof(Kr)); memcpy(Ki,P->MiT,sizeof(Ki));
    g = 1.0/(t*t*t) + P->c*t/(J*J);
  }
  double Ku[4*D];
  for(int k=0;k<2;k++){ double *mr=Ku+D*k, *mi=Ku+2*D+D*k; const double *ur=u+D*k, *ui=u+2*D+D*k;
    for(int i=0;i<D;i++){ mr[i]=0; mi[i]=0; }
    for(int j=0;j<D;j++){ const double *cr=Kr+D*j, *ci=Ki+D*j; double a=ur[j], b=ui[j];
      for(int i=0;i<D;i++){ mr[i]+=cr[i]*a-ci[i]*b; mi[i]+=cr[i]*b+ci[i]*a; } } }
  double mtot=0; for(int i=0;i<4*D;i++) mtot+=u[i]*Ku[i];
  if(d){
    double Jd=0;
    for(int k=0;k<2;k++){ const double *ur=u+D*k, *ui=u+2*D+D*k, *mr=Ku+D*k, *mi=Ku+2*D+D*k;
      for(int i=0;i<D;i++){ double hr=mr[i]+g*P->CD[i]*ur[i], hi=mi[i]+g*P->CD[i]*ui[i];
        d[D*k+i]=hi; d[2*D+D*k+i]=-hr; Jd+=2*P->CD[i]*(ur[i]*hi-ui[i]*hr); } }
    if(P->mode==0){
      double *dh=d+NU, *dp=d+NU+DD;
      double fa,fk; potenzen(P->s,J,t,&fa,&fk);
      double fh=fa/P->mu, fp=2*P->lam*J/t;
      for(int i=0;i<DD;i++) dh[i]=fh*p[i];
      /* A[i][j] = Re rho_ij + Im rho_ij */
      for(int i=0;i<D;i++){ double s0=P->gam*(u[i]+u[2*D+i]), d0=P->gam*(u[2*D+i]-u[i]), s1=P->gam*(u[D+i]+u[3*D+i]), d1=P->gam*(u[3*D+i]-u[D+i]);
        for(int j=0;j<D;j++) dp[D*i+j]=-fp*h[D*i+j]-(s0*u[j]+d0*u[2*D+j]+s1*u[D+j]+d1*u[3*D+j]); }
      double pH = (1.0+2.0*P->s/3.0)*trP2*fk/(2*P->mu) - P->lam*trH2;
      d[NW]=-Jd/(t*t*t) + pH*J/(t*t);
      for(int i=NW+1;i<NY;i++) d[i]=0;
    }
  }
  if(o){ o->J=J; o->mtot=mtot; o->trH2=trH2; o->trP2=trP2; o->g=g;
    double fa,fk; potenzen(P->s,J,t,&fa,&fk);
    o->EH = P->mode==0 ? (J/t)*(trP2*fk/(2*P->mu) + P->lam*trH2) : 0; }
}
static double now(void){ struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t); return t.tv_sec+1e-9*t.tv_nsec; }
typedef double v4 __attribute__((vector_size(32), may_alias));
static void rkstep(int n, const Par *P, double t, const double *y, double h, double *yn, double K[13][NY]){
  double z[NY] __attribute__((aligned(64)));
  for(int s=1;s<13;s++){
    const double *aa = s<12 ? RKA[s] : RKB; int nr = s<12 ? s : 12;
    int idx[12]; double co[12]; int m=0;
    for(int r=0;r<nr;r++) if(aa[r]!=0){ idx[m]=r; co[m]=h*aa[r]; m++; }
    for(int i=0;i<n;i+=4){
      v4 acc=*(const v4*)(y+i);
      for(int q=0;q<m;q++) acc+=co[q]*(*(const v4*)(K[idx[q]]+i));
      *(v4*)(z+i)=acc; }
    if(s<12) rhs(P,t+RKC[s]*h,z,K[s],0);
  }
  memcpy(yn,z,sizeof(double)*n);
}
static double errnorm(int n, double K[13][NY], double h, const double *y, const double *yn, double rtol){
  double e5[NY] __attribute__((aligned(64))), e3[NY] __attribute__((aligned(64)));
  for(int i=0;i<n;i+=4){ v4 a5={0,0,0,0}, a3={0,0,0,0};
    for(int r=0;r<13;r++){ double a=RKE5[r], b=RKE3[r]; if(a==0&&b==0) continue; v4 k=*(const v4*)(K[r]+i); a5+=a*k; a3+=b*k; }
    *(v4*)(e5+i)=a5; *(v4*)(e3+i)=a3; }
  double s5=0,s3=0, atol=rtol*1e-3, ret=0;
  for(int i=0;i<2*D;i++){ int j=i+2*D; double sc=atol+rtol*sqrt(fmax(y[i]*y[i]+y[j]*y[j],yn[i]*yn[i]+yn[j]*yn[j])), is=1/(sc*sc);
    s5+=(e5[i]*e5[i]+e5[j]*e5[j])*is; s3+=(e3[i]*e3[i]+e3[j]*e3[j])*is; }
  if(s5!=0 || s3!=0) ret=fabs(h)*s5/sqrt((s5+0.01*s3)*2*D);
  if(n>NU){
    for(int b=NU;b<NW;b+=DD){  /* H, P: gemeinsame Skala je Matrix (Frobeniusnorm/4) */
      double nn=0, a5=0, a3=0; for(int i=0;i<DD;i++){ nn+=yn[b+i]*yn[b+i]; a5+=e5[b+i]*e5[b+i]; a3+=e3[b+i]*e3[b+i]; }
      double sc=rtol*fmax(1e-3,sqrt(nn)/4); a5/=sc*sc; a3/=sc*sc;
      if(a5!=0 || a3!=0) ret=fmax(ret,fabs(h)*a5/sqrt((a5+0.01*a3)*DD)); }
    double sc=rtol*fmax(1.0,fabs(yn[NW])), a5=e5[NW]*e5[NW]/(sc*sc), a3=e3[NW]*e3[NW]/(sc*sc);
    if(a5!=0 || a3!=0) ret=fmax(ret,fabs(h)*a5/sqrt(a5+0.01*a3));
  }
  return ret;
}
/* res: 0 code (0 Ende, 1 J<1e-10, 3 Zeitgrenze, 4 Hochrechnung, 5 Schrittweite<1e-14*t), 1 tfin, 2 Schritte, 3 sec, 4 J0, 5 minJ, 6 t(minJ),
   7 TrP2(minJ), 8 E_kin(minJ), 9 min TrP2 an inneren lokalen Minima von J, 10 Zahl der Minima, 11 max |H|_F, 12 J(tfin), 13 max rel. Bilanzabw.,
   14 t(J<1e-6), 15 t(J<1e-8), 16 t(J<1e-10), 17 |u^+u-1| max, 18 min TrP2/(2mu) an Minima, 19 g am Ende, 20 min TrP2 an Minima mit J<J0/2 */
void run(int mode, int s_, double lam, double mu, double gam, double c, const double *Mr, const double *Mi, const double *cd,
         const double *y0, double tend, double rtol, double wall, double jstop, int hoch, int nts, const double *ts, double *Jg, double *Ek, double *res){
  Par P; P.mode=mode; P.s=s_; P.lam=lam; P.mu=mu; P.gam=gam; P.c=c;
  for(int i=0;i<D;i++){ P.CD[i]=cd[i]; for(int j=0;j<D;j++){ P.MrT[D*j+i]=Mr[D*i+j]; P.MiT[D*j+i]=Mi[D*i+j]; } }
  int n = mode==0 ? NY : NU;
  double K[13][NY] __attribute__((aligned(64))); double y[NY] __attribute__((aligned(64))), yn[NY] __attribute__((aligned(64))), fn[NY] __attribute__((aligned(64)));
  memset(y,0,sizeof(y)); memset(yn,0,sizeof(yn)); memset(K,0,sizeof(K)); memset(fn,0,sizeof(fn));
  memcpy(y,y0,sizeof(double)*NW);
  double t=0.5, h=1e-5; Obs o,on,op;
  rhs(&P,t,y,K[0],&o);
  double J0=o.J, t0w=now(), E0=o.mtot+o.EH, scale=fmax(1.0,fabs(o.mtot)+fabs(o.EH)), phi=0;
  for(int i=0;i<21;i++) res[i]=0;
  res[4]=J0; res[5]=J0; res[6]=t; res[7]=o.trP2; res[9]=INFINITY; res[18]=INFINITY; res[20]=INFINITY; res[11]=sqrt(o.trH2);
  res[14]=res[15]=res[16]=NAN;
  for(int i=0;i<nts;i++){ Jg[i]=NAN; Ek[i]=NAN; }
  Jg[0]=J0; { double fa,fk; potenzen(s_,J0,t,&fa,&fk); Ek[0]= mode==0? (J0/t)*o.trP2*fk/(2*mu):0; }
  int it=1, code=-1; long long steps=0, rej=0; op=o;
  while(code<0){
    double target = it<nts ? ts[it] : tend; if(target>tend) target=tend;
    double hh=h; int snap=0; if(t+hh>=target){ hh=target-t; snap=1; }
    rkstep(n,&P,t,y,hh,yn,K);
    rhs(&P,t+hh,yn,fn,&on);
    memcpy(K[12],fn,sizeof(double)*n);
    double en=errnorm(n,K,hh,y,yn,rtol);
    if(!(en<1.0)){ h = hh*(isfinite(en)? fmax(0.2,0.9*pow(en,-0.125)) : 0.2); rej++;
      if(h<1e-14*t){ code=5; break; }
      if((rej&63)==0 && now()-t0w>wall){ code=3; break; }
      continue; }
    steps++; phi += hh*fabs(on.g);
    double fac = en==0?10.0:fmin(10.0,0.9*pow(en,-0.125));
    if(!snap || hh*fac>h) h=hh*fac;
    if(steps>1 && o.J<=on.J && o.J<op.J){ res[10]+=1; if(o.trP2<res[9]) res[9]=o.trP2; if(mode==0){ double v=o.trP2/(2*mu); if(v<res[18]) res[18]=v; } if(o.J<J0/2 && o.trP2<res[20]) res[20]=o.trP2; }
    op=o;
    t = snap?target:t+hh; memcpy(y,yn,sizeof(double)*n); memcpy(K[0],fn,sizeof(double)*n); o=on;
    if(on.J<res[5]){ res[5]=on.J; res[6]=t; res[7]=on.trP2; { double fa,fk; potenzen(s_,on.J,t,&fa,&fk); res[8]= mode==0? (on.J/t)*on.trP2*fk/(2*mu):0; } }
    { double hn=sqrt(on.trH2); if(hn>res[11]) res[11]=hn; }
    if(mode==0){ double s=fabs(on.mtot)+fabs(on.EH); if(s>scale) scale=s;
      double dv=fabs(on.mtot+on.EH-E0-y[NW])/scale; if(dv>res[13]) res[13]=dv; }
    if(isnan(res[14]) && on.J<1e-6) res[14]=t;
    if(isnan(res[15]) && on.J<1e-8) res[15]=t;
    if(isnan(res[16]) && on.J<1e-10) res[16]=t;
    { double n0=0,n1=0,xr=0,xi=0; for(int i=0;i<D;i++){ double a=y[i],b=y[2*D+i],cc=y[D+i],e=y[3*D+i];
        n0+=a*a+b*b; n1+=cc*cc+e*e; xr+=a*cc+b*e; xi+=a*e-b*cc; }
      double gd=fmax(fmax(fabs(n0-1),fabs(n1-1)),sqrt(xr*xr+xi*xi)); if(gd>res[17]) res[17]=gd; }
    if(snap && it<nts){ Jg[it]=on.J; { double fa,fk; potenzen(s_,on.J,t,&fa,&fk); Ek[it]= mode==0? (on.J/t)*on.trP2*fk/(2*mu):0; } it++; }
    if(jstop>0 && on.J<jstop){ code=1; break; }
    if(t>=tend-1e-12){ code=0; break; }
    if((steps&63)==0){ double el=now()-t0w;
      if(el>wall) code=3;
      else if(hoch && el>1.5){ double need=fabs(on.g)*(tend*tend-t*t)/(2*t); if(el*need/phi > 2*wall) code=4; } }
  }
  res[0]=code; res[1]=t; res[2]=(double)steps; res[3]=now()-t0w; res[12]=o.J; res[19]=o.g;
}
'''


def build():
    from scipy.integrate._ivp import dop853_coefficients as dc
    d = os.path.join(os.environ.get('TMPDIR', tempfile.gettempdir()), 'k928_c'); os.makedirs(d, exist_ok=True)
    arr = lambda nm, v: f"static const double {nm}[{len(v)}]={{" + ",".join(float(x).hex() for x in v) + "};\n"
    hdr = "static const double RKA[12][12]={" + ",".join("{" + ",".join(float(x).hex() for x in dc.A[i, :12]) + "}" for i in range(12)) + "};\n"
    hdr += arr('RKB', dc.B[:12]) + arr('RKC', dc.C[:12]) + arr('RKE3', dc.E3) + arr('RKE5', dc.E5)
    open(os.path.join(d, 'coef.h'), 'w').write(hdr); open(os.path.join(d, 'k928.c'), 'w').write(CSRC)
    so = {}
    for D in (8, 12):
        so[D] = os.path.join(d, f'k928_{D}.so')
        subprocess.run(['gcc', '-O3', '-march=native', '-ffp-contract=fast', f'-DD={D}', '-shared', '-fPIC', '-o', so[D], os.path.join(d, 'k928.c'), '-lm'], check=True)
    return so

_LIB = None; CD = None; M0x = None; U0 = None
def init(so, cd, m0, U):
    global _LIB, CD, M0x, U0
    _LIB = {D: ctypes.CDLL(p) for D, p in so.items()}; CD = np.ascontiguousarray(cd, float); M0x = m0; U0 = U

def lauf(job):
    """job = dict(i, s, lam, mu, rtol, tend, wall, jstop, hoch)"""
    j = dict(s=-1, lam=0.5, mu=1.0, rtol=1e-9, tend=TEND, wall=150.0, jstop=1e-10, hoch=0); j.update(job)
    u = U0[j['i']]
    Q, ev, _ = reduktion(u, M0x, CD); D = Q.shape[1]
    ur = Q.conj().T @ u; Mred = Q.conj().T @ M0x @ Q
    y = np.zeros(4*D + 2*D*D)
    y[:4*D] = np.concatenate([ur.real[:, 0], ur.real[:, 1], ur.imag[:, 0], ur.imag[:, 1]])
    J = float(np.real(np.vdot(u, CD[:, None]*u)))
    H = -(ur @ ur.conj().T)/(2*j['lam']*(J/T0))
    y[4*D:4*D + D*D] = (H.real + H.imag).ravel()
    Mr = np.ascontiguousarray(Mred.real, float); Mi = np.ascontiguousarray(Mred.imag, float); Cr = np.ascontiguousarray(ev, float)
    ts = np.ascontiguousarray(TS, float); Jg = np.empty(len(TS)); Ek = np.empty(len(TS)); res = np.zeros(21)
    P = lambda a: a.ctypes.data_as(ctypes.c_void_p); d = ctypes.c_double
    _LIB[D].run(ctypes.c_int(0), ctypes.c_int(j['s']), d(j['lam']), d(j['mu']), d(1.0), d(0.0), P(Mr), P(Mi), P(Cr), P(y), d(j['tend']), d(j['rtol']),
             d(j['wall']), d(j['jstop']), ctypes.c_int(j['hoch']), ctypes.c_int(len(ts)), P(ts), P(Jg), P(Ek), P(res))
    k = ('end', 'tfin', 'steps', 'sec', 'J0', 'minJ', 'tmin', 'trP2min', 'Ekmin', 'trP2loc', 'nloc', 'maxH', 'Jfin', 'bil',
         't6', 't8', 't10', 'gram', 'kinloc', 'gfin', 'trP2tief')
    r = dict(zip(k, res.tolist())); r['end'] = int(r['end']); r['Jg'] = Jg; r['i'] = j['i']; r['D'] = D
    return r

NCPU = os.cpu_count()
def pooled(jobs, name, so, cd, m0, U):
    t = time.time()
    with Pool(NCPU, initializer=init, initargs=(so, cd, m0, U)) as pool: R = pool.map(lauf, jobs, chunksize=1)
    pl(f"   [{name}: {len(jobs)} Läufe, {time.time()-t:.0f} s Wanduhr]")
    return R

KERN = [(0.5, 1.0), (0.5, 0.01), (0.5, 100.0), (5.0, 1.0)]
def tag(s, lam, mu): return f"s = {s:+d}, ({lam:g}, {mu:g})"
END = {0: 'bis t = 8', 1: 'J < 1e-10 (beendet)', 3: 'nicht fertig (Zeitgrenze)', 4: 'nicht fertig (Hochrechnung > 2 x Zeitgrenze, nach 1,5 s beendet)', 5: 'Schrittweite < 1e-14 t (Löserabbruch)'}
def J0s(U, cd): return np.array([float(np.real(np.vdot(u, cd[:, None]*u))) for u in U])
def speicher():
    with open('/proc/meminfo') as fh: mi = {l.split(':')[0]: int(l.split()[1]) for l in fh}
    return f"Freier Speicher: {mi['MemAvailable']/1e6:.1f} von {mi['MemTotal']/1e6:.1f} GB; {NCPU} Kerne; Last {os.getloadavg()[0]:.2f}"

def messen():
    U, cd, m0, same = aufbau(); so = build(); J0 = J0s(U, cd); order = np.argsort(J0)
    idx = [int(order[len(U)//10]), int(order[len(U)//2]), int(order[9*len(U)//10])]
    pl("\n################ Rechenzeit vorab (drei Starts je Kern-Konfiguration und s: J0 am 10./50./90. Perzentil; Zeitgrenze hier 40 s) ################")
    pl(f"{speicher()}; Starts gleich k925: {same}; {len(U)} Starts")
    for s in (-1, 1):
        jobs = [dict(i=i, s=s, lam=l, mu=m, wall=40.0) for l, m in KERN for i in idx]
        R = pooled(jobs, f'messen s = {s:+d}', so, cd, m0, U)
        for j, r in zip(jobs, R):
            pl(f"  {tag(s, j['lam'], j['mu'])} Start {r['i']} J0={r['J0']:.3e}, D={r['D']}: Ende {r['end']}, t={r['tfin']:.4g}, J={r['Jfin']:.3e}, minJ/J0={r['minJ']/r['J0']:.3g}, Schritte {r['steps']:.3g}, {r['sec']:.2f} s, Bilanz {r['bil']:.1e}, |u^+u-1| {r['gram']:.1e}")

def aav(r): return ((r['Jg'][-1]/TEND)/(r['J0']/T0))**(1/3)

def bericht(name, R):
    n = len(R); fx = [r for r in R if r['end'] == 0]
    pl(f"\n== {name} ==  ({n} Läufe)")
    for e, txt in END.items():
        s = [r for r in R if r['end'] == e]
        if s: pl(f"   {txt}: {len(s)}; t_Ende 10/50/90 % {pct([r['tfin'] for r in s])}; J dort 10/50/90 % {pct([r['Jfin'] for r in s])}")
    z = {q: sum(np.isfinite(r[q]) for r in R) for q in ('t6', 't8', 't10')}
    pl(f"   Anteil fertig bis t = 8: {len(fx)}/{n} = {100*len(fx)/n:.1f} %")
    imin = min(range(n), key=lambda k: R[k]['minJ']); irel = min(range(n), key=lambda k: R[k]['minJ']/R[k]['J0'])
    pl(f"   kleinstes J (alle angenommenen Schritte aller Läufe): {R[imin]['minJ']:.4e} (Start {R[imin]['i']}, t = {R[imin]['tmin']:.6g}); ohne Start 108: {min(r['minJ'] for r in R if r['i'] != 108):.4e}")
    pl(f"   min J/J0: kleinstes {R[irel]['minJ']/R[irel]['J0']:.4g} (Start {R[irel]['i']}), Median {np.median([r['minJ']/r['J0'] for r in R]):.4g}, 10/50/90 % {pct([r['minJ']/r['J0'] for r in R])}")
    pl(f"   Läufe mit J < 1e-6 / 1e-8 / 1e-10: {z['t6']} / {z['t8']} / {z['t10']}")
    for r in [r for r in R if np.isfinite(r['t6'])][:10]:
        pl(f"      Schwellenzeiten (1e-6 / 1e-8 / 1e-10) Start {r['i']}: {r['t6']:.12g} / {r['t8']:.12g} / {r['t10']:.12g}")
    for r in R:
        if r['i'] == 108:
            pl(f"   Start 108: J0 = {r['J0']:.4e}, Ende: {END[r['end']]}, t_Ende = {r['tfin']:.6g}, J dort = {r['Jfin']:.4e}, min J = {r['minJ']:.4e} (t = {r['tmin']:.6g}), min J/J0 = {r['minJ']/r['J0']:.4g}")
    loc = [r['trP2loc'] for r in R if r['nloc'] > 0]; tief = [r['trP2tief'] for r in R if np.isfinite(r['trP2tief'])]
    pl(f"   Tr P^2 an inneren lokalen Minima von J: kleinstes {min(loc) if loc else float('nan'):.3e} ({len(loc)} Läufe mit Minima, zusammen {int(sum(r['nloc'] for r in R))}); nur tiefe Minima J < J0/2: kleinstes {min(tief) if tief else float('nan'):.3e} ({len(tief)} Läufe)")
    pl(f"   max |H|_F: größtes {max(r['maxH'] for r in R):.4g}; 10/50/90 % {pct([r['maxH'] for r in R])}")
    if fx:
        av = [aav(r) for r in fx]
        pl(f"   a(8)/a(t0) (fertige Läufe) 10/50/90 % {pct(av)}, min {min(av):.4g}, max {max(av):.4g}; < 1 in {sum(x < 1 for x in av)} von {len(av)}")
    pl(f"   Bilanz (Integralform, max |m_tot+E_H - Start - Integral| / max(1, |m_tot|+E_H)): 50 % {np.median([r['bil'] for r in R]):.1e}, max {max(r['bil'] for r in R):.1e};  |u^+u-1| max {max(r['gram'] for r in R):.1e}")
    pl(f"   Schritte 50 % {np.median([r['steps'] for r in R]):.3g}, max {max(r['steps'] for r in R):.3g}; Rechenzeit Summe {sum(r['sec'] for r in R):.0f} s")
    return dict(N=n, fx=len(fx), minJ=R[imin]['minJ'], minrel=R[irel]['minJ']/R[irel]['J0'], n6=z['t6'], n8=z['t8'], n10=z['t10'],
                ende={str(e): sum(r['end'] == e for r in R) for e in END})

def clean(x): return None if not np.isfinite(x) else float(x)
def packR(R): return [{k: ([None if not np.isfinite(v) else float(f'{v:.8g}') for v in val] if k == 'Jg' else (val if k in ('end', 'i', 'D') else clean(val))) for k, val in r.items()} for r in R]

def lauf_alle():
    U, cd, m0, same = aufbau(); so = build(); t_all = time.time(); J0 = J0s(U, cd); N = len(U)
    five = [int(i) for i in np.argsort(-J0)[:5]]
    pl("\n################ Teil b, b', c (Läufe, Saat 650) ################")
    pl(speicher())
    pl(f"Starts gleich k925_daten.json: {same}; N = {N}; J0 min {J0.min():.3e}, Median {np.median(J0):.3e}, max {J0.max():.3e}")
    red = [reduktion(u, m0, cd) for u in U]; dims = [q.shape[1] for q, _, _ in red]
    pl(f"Exakte Reduktion wie k927: Dimension 8 in {dims.count(8)}, 12 in {dims.count(12)} Starts; größter Invarianz-Rest {max(r for _, _, r in red):.1e}")
    pl("Einstellungen wie im Endlauf von k927: DOP853 in C, direkt in t (keine Umparametrisierung, keine Näherung), rtol = 1e-9 (u: atol = rtol*1e-3 je Komponente; H, P, Bilanzintegral wie k927),")
    pl("  t = 1/2 bis 8, Anfangsschritt 1e-5; Zeitgrenze je Lauf 150 s; Extrapolations-Abbruch: nach 1,5 s, wenn verbrauchte Zeit * |g|(64-t^2)/(2t) / (Integral |g| dt) > 2 * 150 s;")
    pl("  Ende auch bei J < 1e-10; Löserabbruch bei Schrittweite < 1e-14 t; Pool mit " + str(NCPU) + " Prozessen, ein Lauf je Kern.")
    pl("Start: H(t0) = -gamma rho_u/(2 lambda a^3), P(t0) = 0 (wie k927).")
    pl("Gegenüber k927 im Integrator geändert: H' = P/(mu a^(3+2s)), p_H^(s) in g (a^3 = J/t; Potenzen über cbrt); dazu nur die Diagnosen E_H und Bilanzintegrand passend zu s.")
    D = dict(TS=TS.tolist(), N=N, J0=J0.tolist(), wall=150, rtol=1e-9, five=five, laeufe={}, zus={})
    D['starts'] = [[[int(a), int(b), float(u[a, b].real), float(u[a, b].imag)] for a in range(16) for b in range(2) if abs(u[a, b]) > 0] for u in U]
    def dump(): json.dump(D, open(DAT, 'w'), separators=(',', ':'), default=lambda o: o.item())
    for s, titel in ((-1, "b: Kern-Konfigurationen (lambda_H, mu), s = -1"), (1, "b': s = +1, dieselben Konfigurationen (Bericht ohne Wertung)")):
        pl(f"\n################ {titel} ################")
        for l, m in KERN:
            R = pooled([dict(i=i, s=s, lam=l, mu=m, wall=150, hoch=1) for i in range(N)], tag(s, l, m), so, cd, m0, U)
            D['zus'][tag(s, l, m)] = bericht(tag(s, l, m), R); D['laeufe'][tag(s, l, m)] = packR(R); dump()
            pl(f"   Zwischenstand {time.time()-t_all:.0f} s")

    pl("\n################ c: (1/2, 1), s = -1, 0, +1 ################")
    K = json.load(open(os.path.join(H652, 'k927_daten.json')))
    S = {-1: D['laeufe'][tag(-1, 0.5, 1.0)], 0: K['laeufe']['(0.5, 1)'], 1: D['laeufe'][tag(1, 0.5, 1.0)]}
    pl("s = 0 NICHT neu gerechnet: aus kompensator_kinetik_h652/k927_daten.json (Konfiguration (0.5, 1), dieselben Starts, gleiche Einstellungen, anderer Lauf auf anderer Maschinenlast).")
    assert np.allclose(K['J0'], J0, rtol=1e-12) and np.allclose(K['TS'], TS)
    gemeinsam = [k for k in range(N) if all(S[s][k]['end'] == 0 for s in S)]
    for s in (-1, 0, 1):
        v = np.array([r['minJ']/r['J0'] for r in S[s]]); w = v[gemeinsam]
        pl(f"  s = {s:+d}: fertig {sum(r['end']==0 for r in S[s])}/{N}; min J/J0 über alle 137 Starts (nicht fertige nur bis zu ihrem Ende): Median {np.median(v):.4g}, Minimum {v.min():.4g}; "
           f"nur die {len(gemeinsam)} Starts, die bei allen drei s fertig sind: " + (f"Median {np.median(w):.4g}, Minimum {w.min():.4g}" if gemeinsam else "-"))
    k2 = int(np.argmin(np.abs(TS - 2.0)))
    pl("  J(t=2) an den fünf Starts mit größtem J0 ('-' = t = 2 nicht erreicht):")
    for i in five:
        pl(f"    Start {i} (J0 = {J0[i]:.6g}): " + ", ".join(f"s={s:+d}: " + (f"{S[s][i]['Jg'][k2]:.6e}" if S[s][i]['Jg'][k2] is not None and np.isfinite(S[s][i]['Jg'][k2]) else "-") for s in (-1, 0, 1)))
    D['c'] = dict(gemeinsam=gemeinsam); dump()

    pl("\n################ Kontrollen ################")
    pl("Konvergenz an fünf Starts: vorab nach J0 gewählt (die fünf größten J0: " + str(five) + "), nicht nach Ergebnis; rtol 1e-9 (150 s) gegen 1e-11 (600 s), ohne Extrapolations-Abbruch.")
    pl("Zusatz: dieselbe Prüfung an den fünf schnellsten fertigen Läufen je Konfiguration (wie k927, dort acht).")
    D['konv'] = {}
    for s in (-1, 1):
        for l, m in KERN:
            fast = [r['i'] for r in sorted((r for r in D['laeufe'][tag(s, l, m)] if r['end'] == 0), key=lambda r: r['sec'])[:5]]
            for lab, idx in (('fünf größte J0', five), ('fünf schnellste fertige', fast)):
                if not idx: pl(f"  {tag(s, l, m)}, {lab}: keine fertigen Läufe"); continue
                a = pooled([dict(i=i, s=s, lam=l, mu=m, wall=150) for i in idx], 'rtol 1e-9', so, cd, m0, U)
                b = pooled([dict(i=i, s=s, lam=l, mu=m, wall=600, rtol=1e-11) for i in idx], 'rtol 1e-11', so, cd, m0, U)
                d, tg_, rmin = [], [], []
                for x, y in zip(a, b):
                    mask = np.isfinite(x['Jg']) & np.isfinite(y['Jg'])
                    d.append(float(np.max(np.abs(x['Jg'][mask] - y['Jg'][mask])/np.abs(y['Jg'][mask])))); tg_.append(float(TS[mask][-1]))
                    rmin.append(abs(x['minJ'] - y['minJ'])/y['minJ'] if x['end'] == y['end'] == 0 else float('nan'))
                D['konv'][tag(s, l, m) + ', ' + lab] = dict(idx=idx, dJ=d, tgemeinsam=tg_, dmin=[clean(q) for q in rmin])
                fin = [q for q in rmin if np.isfinite(q)]
                pl(f"  {tag(s, l, m)}, {lab} {idx}: max rel. Abw. J an den gemeinsam erreichten Stützstellen {max(d):.2e} (je Start {', '.join(f'{q:.1e}' for q in d)}; gemeinsam bis t = {[round(q, 3) for q in tg_]}); "
                   f"fertig {sum(r['end']==0 for r in a)} / {sum(r['end']==0 for r in b)}; min J rel. Abw. {max(fin) if fin else float('nan'):.2e}; min J/J0 bei 1e-11: {min(r['minJ']/r['J0'] for r in b):.4g}; Bilanz bei 1e-11 max {max(r['bil'] for r in b):.1e}")
    dump()
    kontrollen2(U, cd, m0, so, five, J0, D); dump()
    wolframwerte(U, cd, m0, so, five, J0, D); dump()
    pl(f"\nLaufzeit 'lauf' {time.time()-t_all:.0f} s Wanduhr")

def kontrollen2(U, cd, m0, so, five, J0, D):
    from scipy.integrate import DOP853
    Cd = cd[:, None]; init(so, cd, m0, U); k6 = int(np.argmin(np.abs(TS - 0.6)))
    for s in (-1, 1):
        for l, m in ((0.5, 1.0), (5.0, 1.0)):
            i = five[0]; u = U[i]
            y0 = np.concatenate([u.ravel(), (-(u @ u.conj().T)*T0/(2*l*J0[i])).ravel(), np.zeros(256)]).astype(complex)
            def fun(t, y):
                v = y[:32].reshape(16, 2); H = y[32:288].reshape(16, 16); P = y[288:].reshape(16, 16)
                J = np.real(np.vdot(v, Cd*v)); a = (J/t)**(1/3)
                g = 1/t**3 - ((1 + 2*s/3)*np.vdot(P, P).real/(2*m*a**(6 + 2*s)) - l*np.vdot(H, H).real)/t
                return np.concatenate([(-1j*(m0 @ v + H @ v + g*Cd*v)).ravel(), (P/(m*a**(3 + 2*s))).ravel(), (-2*l*J/t*H - v @ v.conj().T).ravel()])
            so_ = DOP853(fun, T0, y0, 0.6, rtol=1e-11, atol=1e-14)
            while so_.status == 'running': so_.step()
            vv = so_.y[:32].reshape(16, 2); Jp = float(np.real(np.vdot(vv, Cd*vv)))
            r = lauf(dict(i=i, s=s, lam=l, mu=m, tend=0.6, wall=300, rtol=1e-11))
            pl(f"  C gegen scipy/numpy (volle komplexe 16er-Matrizen), {tag(s, l, m)}, Start {i}, t = 0,6: J = {r['Jg'][k6]:.12e} / {Jp:.12e}, rel. {abs(r['Jg'][k6]-Jp)/abs(Jp):.1e}")
    K = json.load(open(os.path.join(H652, 'k927_daten.json')))
    for i in five:
        r = lauf(dict(i=i, s=0, lam=0.5, mu=1.0, tend=0.6, wall=300))
        a = K['laeufe']['(0.5, 1)'][i]['Jg'][k6]
        pl(f"  neuer C-Code mit s = 0 gegen k927_daten.json, (0.5, 1), Start {i}, t = 0,6: {r['Jg'][k6]:.12e} / {a:.12e}, rel. {abs(r['Jg'][k6]-a)/abs(a):.1e}")

def wolframwerte(U, cd, m0, so, five, J0, D):
    pl("\n################ Werte für die Wolfram-Gegenprobe (s = -1, rtol 1e-11) ################")
    three = five[:3]; D['gegen_idx'] = three
    keys = [(nm, i, c, l, m) for nm, i in zip(('P0', 'P1', 'P2'), three) for c, l, m in (('A', 0.5, 1.0), ('B', 5.0, 1.0))]
    rs = pooled([dict(i=i, s=-1, lam=l, mu=m, tend=2.0, wall=900, rtol=1e-11, jstop=0) for nm, i, c, l, m in keys], 'Wolfram-Werte', so, cd, m0, U)
    for nm, i in zip(('P0', 'P1', 'P2'), three):
        pl(f"{nm} (Start {i}), J0 = {J0[i]:.12g}; u0 " + "; ".join(f"[{a+1},{b+1}] = ({x:.17g}, {y:.17g})" for a, b, x, y in D['starts'][i]))
    for (nm, i, c, l, m), r in zip(keys, rs):
        for tp, lab in ((0.6, '06'), (1.0, '1'), (2.0, '2')):
            k = int(np.argmin(np.abs(TS - tp))); pl(f"{nm}_{c}_J{lab} = {r['Jg'][k]:.12e}")

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == 'a':
        open(OUT, 'w').close(); pl("H653 / k928: OP5-Lauf mit dem Spannungstensor der Kompensator-Kinetik"); teil_a()
    elif mode == 'messen': messen()
    elif mode == 'lauf': lauf_alle()
