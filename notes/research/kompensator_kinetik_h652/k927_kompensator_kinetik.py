# H652 / k927: Heisenberg-Kompensator mit eigener Kinetik (Vorab_H652_Kompensator_Kinetik.md).
# Teil a (SymPy, exakt): Tensorrechnung, Variation ohne N = 1 und X0 = t vorab, Bilanz, Grenzfall mu -> 0.
# Teil b, b', c (Zahlen): volle Gleichungen für u (16x2 komplex), H (16x16 hermitesch), P; DOP853 in C direkt in t.
#   Keine adiabatische oder gemittelte Näherung. Aufbau und Starts (Saat 650, 137 Starts) aus k925 (H650).
# Aufruf: OMP_NUM_THREADS=1 python k927_kompensator_kinetik.py {a|messen|lauf [WALL_KERN WALL_RAND]}
#   'a' beginnt k927_out.txt neu; 'messen' und 'lauf' hängen an.
import os, sys, json, time, ctypes, subprocess, tempfile
sys.dont_write_bytecode = True
import numpy as np
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
H650 = os.path.join(os.path.dirname(HERE), 'sperr_potential_bestand_h650')
OUT = os.path.join(HERE, 'k927_out.txt')
def pl(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True)
    with open(OUT, 'a') as fh: fh.write(s + "\n")
def PF(b): return 'PASS' if b else 'FAIL'
OK = []
def check(name, cond, rest=None):
    OK.append(bool(cond)); pl(f"  [{PF(cond)}] {name}" + ("" if rest is None else f"   Rest: {rest}"))

# ====================================================================================================== Teil a
def teil_a():
    import sympy as sp
    I = sp.I; t = sp.Symbol('t', real=True)
    pl("################ Teil a (SymPy, exakt) ################")
    pl("-- a-i: Tensorrechnung, Metrik diag(-N^2, a^2, a^2, a^2), H nur von t, A = 0 --")
    N_, a_, kc = sp.symbols('N a kappa_c', positive=True)
    n0, n1, n2, n3, Hd = sp.symbols('n0 n1 n2 n3 Hdot', real=True)   # n^mu (kontravariant)
    g = sp.diag(-N_**2, a_**2, a_**2, a_**2); gi = g.inv()
    nu = sp.Matrix([n0, n1, n2, n3]); nd = g*nu
    DH = [Hd, 0, 0, 0]
    X = sp.Matrix(4, 4, lambda m, v: nd[v]*DH[m] - nd[m]*DH[v])
    XX = sp.expand(sum(gi[m, al]*gi[v, be]*X[m, v]*X[al, be] for m in range(4) for v in range(4) for al in range(4) for be in range(4)))
    n2_ = sum(gi[m, v]*nd[m]*nd[v] for m in range(4) for v in range(4))
    DD = sum(gi[m, v]*DH[m]*DH[v] for m in range(4) for v in range(4)); nD = sum(nu[m]*DH[m] for m in range(4))
    r = sp.simplify(XX - 2*(n2_*DD - nD**2)); check("X X = 2 [n^2 (DH)^2 - (n.DH)^2]", r == 0, r)
    r = sp.simplify(XX - (-2*a_**2*(n1**2 + n2**2 + n3**2)*Hd**2/N_**2)); check("X X = -2 a^2 |n^i|^2 Hdot^2/N^2 (beliebiges n)", r == 0, r)
    r = sp.simplify(XX.subs({n1: 0, n2: 0, n3: 0})); check("zeitartiges n ohne Raumanteil: Term identisch null", r == 0, r)
    th, ph = sp.symbols('theta phi', real=True)
    nullsub = {n0: 1/N_, n1: sp.sin(th)*sp.cos(ph)/a_, n2: sp.sin(th)*sp.sin(ph)/a_, n3: sp.cos(th)/a_}
    r = sp.simplify(n2_.subs(nullsub)); check("Null-n mit N n^0 = 1 und a|n^i| = 1: n^2 = 0", r == 0, r)
    L_null = sp.simplify((-(kc**2)/4*XX).subs(nullsub))
    r = sp.simplify(L_null - kc**2*Hd**2/(2*N_**2)); check("Null-n: -(kappa_c^2/4) X X = kappa_c^2 Hdot^2/(2 N^2), also mu = kappa_c^2 > 0 (mal N a^3)", r == 0, r)
    # Spannungstensor: Variation nach g^{mu nu} bei festem n_mu (Zusatzprüfung zur Aussage der Vorab-Notiz)
    nl = sp.Matrix(sp.symbols('p0 p1 p2 p3', real=True))
    G = sp.Matrix(4, 4, lambda i, j: sp.Symbol(f'G{min(i,j)}{max(i,j)}', real=True))
    XL = sp.Matrix(4, 4, lambda m, v: nl[v]*DH[m] - nl[m]*DH[v])
    Lm = -(kc**2)/4*sum(G[m, al]*G[v, be]*XL[m, v]*XL[al, be] for m in range(4) for v in range(4) for al in range(4) for be in range(4))
    mink = {G[i, j]: (0 if i != j else (-1 if i == 0 else 1)) for i in range(4) for j in range(i, 4)}
    gm = sp.diag(-1, 1, 1, 1)
    def Tmn(m, v):
        d = sp.diff(Lm, G[m, v]); d = d if m == v else d/2
        return sp.expand((-2*d + gm[m, v]*Lm).subs(mink).subs({nl[0]: -1, nl[1]: 1, nl[2]: 0, nl[3]: 0}))
    T = sp.Matrix(4, 4, Tmn)
    rho = kc**2*Hd**2/2
    pl(f"  Zusatz (nicht in den Kriterien): T_mu_nu bei N = a = 1, n_mu = (-1,1,0,0): {T.tolist()}")
    check("Zusatz: T = diag(rho, -rho, rho, rho) mit rho = kappa_c^2 Hdot^2/2 (NICHT proportional n_mu n_nu)", T == sp.diag(rho, -rho, rho, rho))
    pl("  => Abweichung von der Vorab-Notiz (Punkt 1, Nebensatz): T ist für das homogene Profil nicht ~ n_mu n_nu; Mittel der drei Drücke = rho/3, L_H der Notiz hat Druck = rho.")

    pl("\n-- a-ii: Variation der reduzierten Wirkung (n = 3 Moden, u 3x2), N, X0 frei --")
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
    N, a, b0, q, r_, Z = (Fn(s) for s in ('N', 'a', 'b0', 'q', 'r', 'Z'))
    f = Fn('f')
    P = sp.Matrix(n, nc, lambda i, k: Fn(f'P{i}{k}')); Pc = sp.Matrix(n, nc, lambda i, k: Fn(f'Pc{i}{k}'))
    U = sp.Matrix(n, nc, lambda i, k: Fn(f'U{i}{k}')); Uc = sp.Matrix(n, nc, lambda i, k: Fn(f'Uc{i}{k}'))
    tr = lambda X: sum(X[i, i] for i in range(X.shape[0]))
    X0 = tr(Pc.T*C*P)
    kin = I/2*sum(Pc[i, k]*P[i, k].diff(t) - Pc[i, k].diff(t)*P[i, k] for i in range(n) for k in range(nc))
    Hdm = H.diff(t)
    T2 = tr(Hdm*Hdm); V2 = tr((H - Lam)*(H - Lam))
    L = (-3/kap*(a**2*b0.diff(t) + N*a*b0**2) - N*a**3*rv + a**3*(kin - N*tr(Pc.T*(M + gam*H)*P))
         + N*a**3*(mu*T2/(2*N**2) - lam*V2) + q*(N - X0.diff(t)) + 3*r_*(a - b0*X0))
    def EL(y): return sp.diff(L, y) - sp.diff(sp.diff(L, y.diff(t)), t)
    sub = {}
    for i in range(n):
        for k in range(nc):
            sub[P[i, k]] = a**sp.Rational(-3, 2)*U[i, k]; sub[Pc[i, k]] = a**sp.Rational(-3, 2)*Uc[i, k]
    su = lambda e: e.subs(sub, simultaneous=True).doit()
    ex = lambda e: sp.expand(sp.powsimp(sp.expand(e)))
    rho = U*Uc.T
    # H-Gleichung als Matrix
    elh = {v: su(EL(v)) for v in hv}
    E = sp.zeros(n)
    for i in range(n):
        E[i, i] = elh[hd[i]]
        for j in range(i + 1, n):
            x, y = hod[(i, j)]
            E[i, j] = (elh[x] + I*elh[y])/2; E[j, i] = (elh[x] - I*elh[y])/2
    PH = mu*a**3*Hdm/N
    soll = -PH.diff(t) - N*(2*lam*a**3*(H - Lam) + gam*rho)
    res = (E - soll).applyfunc(ex)
    check("H-Gleichung: d/dt(mu a^3 Hdot/N) = -N [2 lambda a^3 (H - Lambda) + gamma rho], 9 Einträge", res == sp.zeros(n), 0 if res == sp.zeros(n) else res)
    bad = []
    for i in range(n):
        for k in range(nc):
            e = su(EL(Pc[i, k]))
            s_ = a**sp.Rational(3, 2)*(I*U[i, k].diff(t) - (N*(M + gam*H)*U)[i, k] + (q.diff(t) - 3*r_*b0)/a**3*(C*U)[i, k])
            bad.append(sp.simplify(ex(e - s_)))
    check("Sondengleichung: i u' = N (M + gamma H) u - f C u, f = (q' - 3 r b0)/a^3, 6 Komponenten", all(x == 0 for x in bad), set(bad))
    def udot(fv):
        HH = N*(M + gam*H) - fv*C
        V = -I*HH*U; Vc = (I*(Uc.T*HH)).T
        d = {}
        for i in range(n):
            for k in range(nc): d[U[i, k].diff(t)] = V[i, k]; d[Uc[i, k].diff(t)] = Vc[i, k]
        return d
    pH = mu*T2/(2*N**2) - lam*V2
    Ea = su(EL(a))
    Ea = Ea.subs({r_: 2*a*(a.diff(t) - N*b0)/(kap*Z)}).subs(b0, a/Z).doit().subs(Z.diff(t), N).doit()
    Ea = sp.expand(sp.powsimp(sp.expand(Ea.subs(udot(f)).doit())))
    fsol = sp.solve(Ea, f)
    JU = tr(Uc.T*C*U)
    gsoll = rv/Z + 1/(kap*Z**3) - pH/Z
    diff = sp.simplify(sp.expand(-fsol[0]/N - gsoll))
    diff = sp.simplify(sp.powsimp(sp.powdenest(sp.together(diff.subs(a, (JU/Z)**sp.Rational(1, 3))), force=True), force=True))
    check("a-Gleichung: g = -f/N = rho_vac/X0 + 1/(kappa X0^3) - p_H/X0, p_H = mu Tr(Hdot^2)/(2N^2) - lambda Tr(H-Lambda)^2  (a^3 = J/X0)", len(fsol) == 1 and diff == 0, diff)
    # Konsistenz: q aus der N-Gleichung, q' - 3 r b0 = a^3 f
    qN = sp.solve(su(EL(N)), q)[0]
    qsoll = 3*a*b0**2/kap + a**3*rv + tr(Uc.T*(M + gam*H)*U) + a**3*(mu*T2/(2*N**2) + lam*V2)
    rr = sp.simplify(ex(qN - qsoll))
    check("N-Gleichung: q = 3 a b0^2/kappa + a^3 rho_vac + u^+(M + gamma H)u + a^3 (mu Tr Hdot^2/(2N^2) + lambda Tr(H-Lambda)^2)", rr == 0, rr)
    fg = -N*gsoll
    Hdd = {}
    lhs = PH.diff(t)          # = -N(2 lambda a^3 (H-Lambda) + gamma rho); nach Hddot auflösen
    rhsH = -N*(2*lam*a**3*(H - Lam) + gam*rho)
    for i in range(n):
        v = hd[i]; Hdd[v.diff(t, 2)] = sp.solve(sp.Eq(lhs[i, i], rhsH[i, i]), v.diff(t, 2))[0]
        for j in range(i + 1, n):
            x, y = hod[(i, j)]
            ex_ = sp.solve(sp.Eq((lhs[i, j] + lhs[j, i])/2, (rhsH[i, j] + rhsH[j, i])/2), x.diff(t, 2))[0]
            ey_ = sp.solve(sp.Eq((lhs[i, j] - lhs[j, i])/(2*I), (rhsH[i, j] - rhsH[j, i])/(2*I)), y.diff(t, 2))[0]
            Hdd[x.diff(t, 2)] = ex_; Hdd[y.diff(t, 2)] = ey_
    qrec = qsoll.subs(b0, a/Z); rrec = 2*a*(a.diff(t) - N*a/Z)/(kap*Z)
    kons = qrec.diff(t) - 3*rrec*a/Z - a**3*fg
    kons = kons.subs(Hdd).doit().subs(Z.diff(t), N).doit().subs(udot(fg)).doit()
    Jd = sp.expand(JU.diff(t).subs(udot(fg)).doit())
    kons = kons.subs(a.diff(t), (Jd - a**3*N)/(3*a**2*Z))
    Uc00 = sp.solve(sp.Eq(JU, a**3*Z), Uc[0, 0])[0]
    num = sp.expand(sp.numer(sp.together(sp.expand(kons).subs(Uc[0, 0], Uc00))))
    check("Konsistenz: q' - 3 r b0 = a^3 f auf der Zwangsfläche J = a^3 X0 (System geschlossen)", num == 0, 0 if num == 0 else 'ungleich 0')

    pl("\n-- a-iii: Bilanz (N = 1, X0 = t, rho_vac = 0) --")
    one = {N: 1}
    J = JU
    aa = a
    ne = lambda e: e.subs(N, 1).doit()
    pH1 = mu*T2/2 - lam*V2
    g1 = 1/(kap*t**3) - pH1/t
    ud1 = {k: v.subs(N, 1) for k, v in udot(-g1*N).items()}
    m_tot = tr(Uc.T*(M + gam*H)*U)
    EH = aa**3*(mu*T2/2 + lam*V2)
    Hdd1 = {k: v.subs(N, 1).doit() for k, v in Hdd.items()}
    Jd1 = sp.expand(J.diff(t).subs(ud1).doit())
    bil = (m_tot + EH).diff(t) + Jd1/(kap*t**3) - pH1*J/t**2
    bil = bil.subs(Hdd1).doit().subs(ud1).doit().subs(aa.diff(t), (Jd1/t - J/t**2)/(3*aa**2)).doit()
    num = sp.expand(sp.numer(sp.together(sp.expand(bil).subs(aa, (sp.Symbol('A3'))).subs(sp.Symbol('A3'), aa))))
    # J = a^3 t auf der Zwangsfläche benutzen
    Uc00 = sp.solve(sp.Eq(J, aa**3*t), Uc[0, 0])[0]
    num = sp.expand(sp.numer(sp.together(num.subs(Uc[0, 0], Uc00))))
    check("d(m_tot + E_H)/dt = -J'/(kappa t^3) + p_H J/t^2", num == 0, 0 if num == 0 else 'ungleich 0')

    pl("\n-- a-iv: Grenzfall mu -> 0, H auf dem Minimum --")
    Jc, X = sp.symbols('J X0', positive=True)
    Trr, aS = sp.symbols('Trrho2 a_s', positive=True)
    Hmin = Lam - gam*rho/(2*lam*a**3)
    pmin = sp.simplify(sp.expand(-lam*tr((Hmin - Lam)*(Hmin - Lam)) + gam**2*tr(rho*rho)/(4*lam*a**6)))
    check("p_H(mu=0, H = Lambda - gamma rho/(2 lambda a^3)) = -gamma^2 Tr rho^2/(4 lambda a^6)", pmin == 0, pmin)
    gg = 1/(kap*X**3) + rv/X - (-gam**2*Trr/(4*lam*(Jc/X)**2))/X
    g650 = rv/X + 1/(kap*X**3) + gam**2*Trr*X/(4*lam*Jc**2)
    r = sp.simplify(gg - g650); check("g(mu=0) = g aus H650 (1/(kappa X0^3) + gamma^2 Tr rho^2 X0/(4 lambda J^2) + rho_vac/X0)", r == 0, r)
    pl(f"  Teil a gesamt: {sum(OK)} PASS, {len(OK)-sum(OK)} FAIL")
    pl("  Gleichungen des Laufs (N = 1, X0 = t, Lambda = 0, kappa = 1, rho_vac = 0; J = tr u^+Cu, a^3 = J/t):")
    pl("    H' = P t/(mu J);  P' = -2 lambda (J/t) H - gamma u u^+;  i u' = [M + gamma H + g C] u;  g = 1/t^3 - Tr P^2 t/(2 mu J^2) + lambda Tr H^2/t")

# ====================================================================================================== Zahlen
T0, TEND = 0.5, 8.0
TS = np.unique(np.concatenate([np.geomspace(T0, TEND, 129), [0.6, 1.0, 2.0, 4.0]]))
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
typedef struct { int mode; double lam, mu, gam, c; double CD[D]; double MrT[DD], MiT[DD]; } Par;
typedef struct { double J, mtot, EH, trH2, trP2, g; } Obs;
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
    g = 1.0/(t*t*t) - trP2*t/(2*P->mu*J*J) + P->lam*trH2/t;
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
      double fh=t/(P->mu*J), fp=2*P->lam*J/t;
      for(int i=0;i<DD;i++) dh[i]=fh*p[i];
      /* A[i][j] = Re rho_ij + Im rho_ij */
      for(int i=0;i<D;i++){ double s0=P->gam*(u[i]+u[2*D+i]), d0=P->gam*(u[2*D+i]-u[i]), s1=P->gam*(u[D+i]+u[3*D+i]), d1=P->gam*(u[3*D+i]-u[D+i]);
        for(int j=0;j<D;j++) dp[D*i+j]=-fp*h[D*i+j]-(s0*u[j]+d0*u[2*D+j]+s1*u[D+j]+d1*u[3*D+j]); }
      double pH = trP2*t*t/(2*P->mu*J*J) - P->lam*trH2;
      d[NW]=-Jd/(t*t*t) + pH*J/(t*t);
      for(int i=NW+1;i<NY;i++) d[i]=0;
    }
  }
  if(o){ o->J=J; o->mtot=mtot; o->trH2=trH2; o->trP2=trP2; o->g=g;
    o->EH = P->mode==0 ? trP2*t/(2*P->mu*J) + P->lam*J*trH2/t : 0; }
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
void run(int mode, double lam, double mu, double gam, double c, const double *Mr, const double *Mi, const double *cd,
         const double *y0, double tend, double rtol, double wall, double jstop, int hoch, int nts, const double *ts, double *Jg, double *Ek, double *res){
  Par P; P.mode=mode; P.lam=lam; P.mu=mu; P.gam=gam; P.c=c;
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
  Jg[0]=J0; Ek[0]= mode==0? o.trP2*t/(2*mu*J0):0;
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
    if(on.J<res[5]){ res[5]=on.J; res[6]=t; res[7]=on.trP2; res[8]= mode==0? on.trP2*t/(2*mu*on.J):0; }
    { double hn=sqrt(on.trH2); if(hn>res[11]) res[11]=hn; }
    if(mode==0){ double s=fabs(on.mtot)+fabs(on.EH); if(s>scale) scale=s;
      double dv=fabs(on.mtot+on.EH-E0-y[NW])/scale; if(dv>res[13]) res[13]=dv; }
    if(isnan(res[14]) && on.J<1e-6) res[14]=t;
    if(isnan(res[15]) && on.J<1e-8) res[15]=t;
    if(isnan(res[16]) && on.J<1e-10) res[16]=t;
    { double n0=0,n1=0,xr=0,xi=0; for(int i=0;i<D;i++){ double a=y[i],b=y[2*D+i],cc=y[D+i],e=y[3*D+i];
        n0+=a*a+b*b; n1+=cc*cc+e*e; xr+=a*cc+b*e; xi+=a*e-b*cc; }
      double gd=fmax(fmax(fabs(n0-1),fabs(n1-1)),sqrt(xr*xr+xi*xi)); if(gd>res[17]) res[17]=gd; }
    if(snap && it<nts){ Jg[it]=on.J; Ek[it]= mode==0? on.trP2*t/(2*mu*on.J):0; it++; }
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
    d = os.path.join(os.environ.get('TMPDIR', tempfile.gettempdir()), 'k927_c'); os.makedirs(d, exist_ok=True)
    arr = lambda nm, v: f"static const double {nm}[{len(v)}]={{" + ",".join(float(x).hex() for x in v) + "};\n"
    hdr = "static const double RKA[12][12]={" + ",".join("{" + ",".join(float(x).hex() for x in dc.A[i, :12]) + "}" for i in range(12)) + "};\n"
    hdr += arr('RKB', dc.B[:12]) + arr('RKC', dc.C[:12]) + arr('RKE3', dc.E3) + arr('RKE5', dc.E5)
    open(os.path.join(d, 'coef.h'), 'w').write(hdr); open(os.path.join(d, 'k927.c'), 'w').write(CSRC)
    so = {}
    for D in (8, 12):
        so[D] = os.path.join(d, f'k927_{D}.so')
        subprocess.run(['gcc', '-O3', '-march=native', '-ffp-contract=fast', f'-DD={D}', '-shared', '-fPIC', '-o', so[D], os.path.join(d, 'k927.c'), '-lm'], check=True)
    return so

# Exakte Reduktion: kleinster unter M0 und C invarianter Unterraum V, der die Spalten von u0 enthält. Wegen
# H(t0) ~ u u^+ und P' = -2 lambda (J/t) H - gamma u u^+ bleiben u, H, P für alle t in V (Eindeutigkeit der Lösung).
def reduktion(u, m0, cd):
    C = np.diag(cd)
    Q, _ = np.linalg.qr(u)
    while True:
        a, s, _ = np.linalg.svd(np.hstack([Q, m0 @ Q, C @ Q]), full_matrices=False); Qn = a[:, s > 1e-9]
        if Qn.shape[1] == Q.shape[1]: break
        Q = Qn
    e, V = np.linalg.eigh(Q.conj().T @ C @ Q); Q = Q @ V
    ev = np.rint(4*e)/4
    res = max(np.abs(m0 @ Q - Q @ (Q.conj().T @ m0 @ Q)).max(), np.abs(C @ Q - Q*ev).max(), np.abs(u - Q @ (Q.conj().T @ u)).max())
    assert res < 1e-12
    return Q, ev, res

_LIB = None; CD = None; M0x = None; U0 = None
def init(so, cd, m0, U):
    global _LIB, CD, M0x, U0
    _LIB = {D: ctypes.CDLL(p) for D, p in so.items()}; CD = np.ascontiguousarray(cd, float); M0x = m0; U0 = U

def lauf(job):
    """job = dict(i, mode, lam, mu, c, h0, rtol, tend, wall, jstop, hoch)"""
    j = dict(mode=0, lam=0.5, mu=1.0, c=0.0, h0='min', rtol=1e-9, tend=TEND, wall=10.0, jstop=1e-10, hoch=0); j.update(job)
    u = U0[j['i']]
    Q, ev, _ = reduktion(u, M0x, CD); D = Q.shape[1]
    ur = Q.conj().T @ u; Mred = Q.conj().T @ M0x @ Q
    y = np.zeros(4*D + 2*D*D)
    y[:4*D] = np.concatenate([ur.real[:, 0], ur.real[:, 1], ur.imag[:, 0], ur.imag[:, 1]])
    if j['mode'] == 0 and j['h0'] == 'min':
        J = float(np.real(np.vdot(u, CD[:, None]*u)))
        H = -(ur @ ur.conj().T)/(2*j['lam']*(J/T0))
        y[4*D:4*D + D*D] = (H.real + H.imag).ravel()
    Mr = np.ascontiguousarray(Mred.real, float); Mi = np.ascontiguousarray(Mred.imag, float); Cr = np.ascontiguousarray(ev, float)
    ts = np.ascontiguousarray(TS, float); Jg = np.empty(len(TS)); Ek = np.empty(len(TS)); res = np.zeros(21)
    P = lambda a: a.ctypes.data_as(ctypes.c_void_p); d = ctypes.c_double
    _LIB[D].run(ctypes.c_int(j['mode']), d(j['lam']), d(j['mu']), d(1.0), d(j['c']), P(Mr), P(Mi), P(Cr), P(y), d(j['tend']), d(j['rtol']),
             d(j['wall']), d(j['jstop']), ctypes.c_int(j['hoch']), ctypes.c_int(len(ts)), P(ts), P(Jg), P(Ek), P(res))
    k = ('end', 'tfin', 'steps', 'sec', 'J0', 'minJ', 'tmin', 'trP2min', 'Ekmin', 'trP2loc', 'nloc', 'maxH', 'Jfin', 'bil',
         't6', 't8', 't10', 'gram', 'kinloc', 'gfin', 'trP2tief')
    r = dict(zip(k, res.tolist())); r['end'] = int(r['end']); r['Jg'] = Jg; r['Ek'] = Ek; r['i'] = j['i']; r['D'] = D
    return r

def aufbau():
    sys.path.insert(0, H650)
    import k925_sperr_potential as k925
    g, cd, m0 = k925.aufbau()
    U = g['hitsC'](650, g['Cp'])
    ref = json.load(open(os.path.join(H650, 'k925_daten.json')))
    same = len(U) == ref['N']
    for u, st in zip(U, ref['starts']):
        v = np.zeros((16, 2), complex)
        for a, b, x, y in st: v[a, b] = x + 1j*y
        same = same and np.abs(u - v).max() < 1e-12
    return U, cd, m0, same

NCPU = os.cpu_count()
def pooled(jobs, name, so, cd, m0, U):
    t = time.time()
    with Pool(NCPU, initializer=init, initargs=(so, cd, m0, U)) as pool: R = pool.map(lauf, jobs, chunksize=1)
    pl(f"   [{name}: {len(jobs)} Läufe, {time.time()-t:.0f} s Wanduhr]")
    return R

KERN = [(0.5, 1.0), (0.5, 0.01), (0.5, 100.0), (5.0, 1.0)]
RAND = [(-0.5, 1.0, 'min'), (-0.5, -1.0, 'min'), (0.5, -1.0, 'min'), (0.5, 1.0, 'null')]
def tag(lam, mu, h0='min'): return f"({lam:g}, {mu:g})" + ("" if h0 == 'min' else ", H=0,P=0")
END = {0: 'bis t = 8', 1: 'J < 1e-10 (beendet)', 3: 'nicht fertig (Zeitgrenze)', 4: 'nicht fertig (Hochrechnung > 2 x Zeitgrenze, nach 1,5 s beendet)', 5: 'Schrittweite < 1e-14 t (Löserabbruch)'}

def messen():
    U, cd, m0, same = aufbau(); so = build()
    J0 = np.array([float(np.real(np.vdot(u, cd[:, None]*u))) for u in U])
    order = np.argsort(J0)
    idx = [int(order[len(U)//10]), int(order[len(U)//2]), int(order[9*len(U)//10])]
    pl("\n################ Rechenzeit vorab (drei Starts je Kern-Konfiguration: J0 am 10./50./90. Perzentil) ################")
    with open('/proc/meminfo') as fh: mi = {l.split(':')[0]: int(l.split()[1]) for l in fh}
    pl(f"Freier Speicher: {mi['MemAvailable']/1e6:.1f} von {mi['MemTotal']/1e6:.1f} GB; {NCPU} Kerne; Starts gleich k925: {same}; {len(U)} Starts")
    jobs = [dict(i=i, lam=l, mu=m, wall=40.0) for l, m in KERN for i in idx]
    R = pooled(jobs, 'messen', so, cd, m0, U)
    for j, r in zip(jobs, R):
        pl(f"  {tag(j['lam'], j['mu'])} Start {r['i']} J0={r['J0']:.3e}, D={r['D']}: Ende {r['end']}, t={r['tfin']:.4g}, J={r['Jfin']:.3e}, minJ/J0={r['minJ']/r['J0']:.3g}, Schritte {r['steps']:.3g}, {r['sec']:.2f} s, Bilanz {r['bil']:.1e}, |u^+u-1| {r['gram']:.1e}")

def pct(v):
    v = np.asarray([x for x in v if np.isfinite(x)], float)
    return "-" if v.size == 0 else "/".join(f"{x:.3g}" for x in np.percentile(v, [10, 50, 90]))

def bericht(name, R):
    n = len(R); fx = [r for r in R if r['end'] == 0]; nf = [r for r in R if r['end'] != 0]
    pl(f"\n== {name} ==  ({n} Läufe)")
    for e, txt in END.items():
        s = [r for r in R if r['end'] == e]
        if s: pl(f"   {txt}: {len(s)}; t_Ende 10/50/90 % {pct([r['tfin'] for r in s])}; J dort 10/50/90 % {pct([r['Jfin'] for r in s])}")
    z = {q: sum(np.isfinite(r[q]) for r in R) for q in ('t6', 't8', 't10')}
    pl(f"   Anteil fertig bis t = 8: {len(fx)}/{n} = {100*len(fx)/n:.1f} %")
    imin = min(range(n), key=lambda k: R[k]['minJ']); irel = min(range(n), key=lambda k: R[k]['minJ']/R[k]['J0'])
    pl(f"   kleinstes J (alle Schritte aller Läufe): {R[imin]['minJ']:.4e} (Start {R[imin]['i']}, t = {R[imin]['tmin']:.4g}); min J/J0: kleinstes {R[irel]['minJ']/R[irel]['J0']:.4g} (Start {R[irel]['i']}), 10/50/90 % {pct([r['minJ']/r['J0'] for r in R])}")
    pl(f"   Läufe mit J < 1e-6 / 1e-8 / 1e-10: {z['t6']} / {z['t8']} / {z['t10']}")
    for r in [r for r in R if np.isfinite(r['t6'])][:6]:
        pl(f"      Schwellenzeiten Start {r['i']}: {r['t6']:.12g} / {r['t8']:.12g} / {r['t10']:.12g}")
    pl(f"   max |H|_F: größtes {max(r['maxH'] for r in R):.4g}; 10/50/90 % {pct([r['maxH'] for r in R])}")
    loc = [r['trP2loc'] for r in R if r['nloc'] > 0]; tief = [r['trP2tief'] for r in R if np.isfinite(r['trP2tief'])]
    pl(f"   Tr P^2 an inneren lokalen Minima von J: kleinstes {min(loc) if loc else float('nan'):.3e} ({len(loc)} Läufe mit Minima, zusammen {int(sum(r['nloc'] for r in R))}); nur Minima mit J < J0/2: kleinstes {min(tief) if tief else float('nan'):.3e} ({len(tief)} Läufe)")
    pl(f"   Tr P^2 am globalen Minimum von J (ohne Läufe mit Minimum am Start): kleinstes {min((r['trP2min'] for r in R if r['tmin'] > T0), default=float('nan')):.3e}; Minimum am Start in {sum(r['tmin'] <= T0 for r in R)} Läufen")
    if fx:
        av = [((r['Jg'][-1]/TEND)/(r['J0']/T0))**(1/3) for r in fx]
        pl(f"   a(8)/a(t0) 10/50/90 % {pct(av)}, min {min(av):.4g}, max {max(av):.4g}; < 1 in {sum(x < 1 for x in av)} von {len(av)}")
    pl(f"   Bilanz (Integralform, max |m_tot+E_H - Start - Integral| / max(1, |m_tot|+E_H)): 50 % {np.median([r['bil'] for r in R]):.1e}, max {max(r['bil'] for r in R):.1e};  |u^+u-1| max {max(r['gram'] for r in R):.1e}")
    pl(f"   Schritte 50 % {np.median([r['steps'] for r in R]):.3g}, max {max(r['steps'] for r in R):.3g}; Rechenzeit Summe {sum(r['sec'] for r in R):.0f} s")
    return dict(N=n, fx=len(fx), minJ=R[imin]['minJ'], minrel=R[irel]['minJ']/R[irel]['J0'], n6=z['t6'], n8=z['t8'], n10=z['t10'])

def clean(x): return None if not np.isfinite(x) else float(x)
def packR(R): return [{k: ([clean(v) for v in val] if k in ('Jg', 'Ek') else (val if k in ('end', 'i', 'D') else clean(val))) for k, val in r.items()} for r in R]

def lauf_alle(wk, wr):
    U, cd, m0, same = aufbau(); so = build(); t_all = time.time()
    J0 = np.array([float(np.real(np.vdot(u, cd[:, None]*u))) for u in U]); N = len(U)
    order = np.argsort(-J0); five = [int(i) for i in order[:5]]
    pl("\n################ Teil b, b', c (Läufe, Saat 650) ################")
    pl(f"Starts gleich k925_daten.json: {same}; N = {N}; J0 min {J0.min():.3e}, Median {np.median(J0):.3e}, max {J0.max():.3e}")
    red = [reduktion(u, m0, cd) for u in U]; dims = [q.shape[1] for q, _, _ in red]
    pl(f"Exakte Reduktion auf den unter M0 und C invarianten Unterraum der Startspalten (u, H, P bleiben darin): Dimension 8 in {dims.count(8)}, 12 in {dims.count(12)} Starts; größter Invarianz-Rest {max(r for _, _, r in red):.1e}")
    pl(f"DOP853 in C, direkt in t (keine Umparametrisierung, keine Näherung), rtol 1e-9; t = 1/2 bis 8; Zeitgrenze je Lauf: Kern {wk:g} s, Rand {wr:g} s; Ende auch bei J < 1e-10.")
    D = dict(TS=TS.tolist(), N=N, J0=J0.tolist(), wall=[wk, wr], five=five, C4=(4*cd).astype(int).tolist(),
             Sint=np.rint((m0/1j).real*np.sqrt(15)).astype(int).tolist(), laeufe={}, zus={})
    D['starts'] = [[[int(a), int(b), float(u[a, b].real), float(u[a, b].imag)] for a in range(16) for b in range(2) if abs(u[a, b]) > 0] for u in U]
    def dump(): json.dump(D, open(os.path.join(HERE, 'k927_daten.json'), 'w'), separators=(',', ':'), default=lambda o: o.item())

    # c zuerst (klein, mit großer Zeitgrenze)
    pl("\n################ c: Grenzfall mu -> 0 (fünf größte J0, lambda = 1/2) ################")
    pl(f"Starts {five}, J0 = " + ", ".join(f"{J0[i]:.6g}" for i in five))
    jobs = [dict(i=i, mode=1, c=1.0, tend=2.0, wall=300, rtol=1e-11, jstop=0) for i in five]
    jobs += [dict(i=i, lam=0.5, mu=m, tend=2.0, wall=150, rtol=1e-10, jstop=0) for m in (1e-2, 1e-3) for i in five]
    R = pooled(jobs, 'c', so, cd, m0, U)
    ref, r2, r3 = R[:5], R[5:10], R[10:]
    mx = {}
    for nm, S in (('1e-2', r2), ('1e-3', r3)):
        ds = []
        for i, a, b in zip(five, ref, S):
            for tp in (1.0, 2.0):
                k = int(np.argmin(np.abs(TS - tp)))
                d = abs(b['Jg'][k] - a['Jg'][k])/abs(a['Jg'][k]) if np.isfinite(b['Jg'][k]) else float('nan')
                ds.append(d)
                pl(f"  mu = {nm}, Start {i}, t = {tp:g}: J = {b['Jg'][k]:.10e}, H650 = {a['Jg'][k]:.10e}, rel. {d:.4e}")
        mx[nm] = float(np.max(ds)) if np.all(np.isfinite(ds)) else float('nan')
        pl(f"  mu = {nm}: erreichtes t {[round(r['tfin'], 4) for r in S]}, Ende {[r['end'] for r in S]}, Sekunden {[round(r['sec'], 1) for r in S]}")
    pl(f"  H650-Referenz: Ende {[r['end'] for r in ref]}, Sekunden {[round(r['sec'], 1) for r in ref]}")
    pl(f"  größte relative Abweichung: mu = 1e-2: {mx['1e-2']:.4e};  mu = 1e-3: {mx['1e-3']:.4e}")
    D['c'] = dict(max=mx, ref=packR(ref), mu2=packR(r2), mu3=packR(r3)); dump()
    pl("  Zusatz (nachträglich, nach Blick auf den ersten Durchlauf von c; ohne Kriterium): noch kleinere mu, gleiche Starts")
    D['c']['zusatz'] = {}
    for m in (1e-5, 1e-7, 1e-9):
        S = pooled([dict(i=i, lam=0.5, mu=m, tend=2.0, wall=120, rtol=1e-10, jstop=0) for i in five], f'c Zusatz mu = {m:g}', so, cd, m0, U)
        ds = [abs(b['Jg'][k] - a['Jg'][k])/abs(a['Jg'][k]) for a, b in zip(ref, S) for k in (int(np.argmin(np.abs(TS - 1.0))), int(np.argmin(np.abs(TS - 2.0))))]
        D['c']['zusatz'][f'{m:g}'] = [clean(x) for x in ds]
        pl(f"  mu = {m:g}: größte rel. Abw. {np.nanmax(ds):.4e} (Median {np.nanmedian(ds):.4e}), erreichtes t {[round(r['tfin'], 3) for r in S]}")
    dump()

    pl("\n################ b: Kern-Konfigurationen (lambda_H, mu) ################")
    for l, m in KERN:
        R = pooled([dict(i=i, lam=l, mu=m, wall=wk, hoch=1) for i in range(N)], tag(l, m), so, cd, m0, U)
        D['zus'][tag(l, m)] = bericht(tag(l, m), R); D['laeufe'][tag(l, m)] = packR(R); dump()

    pl("\n################ b': Rand-Konfigurationen (Bericht ohne Wertung) ################")
    for l, m, h0 in RAND:
        R = pooled([dict(i=i, lam=l, mu=m, h0=h0, wall=wr, hoch=1) for i in range(N)], tag(l, m, h0), so, cd, m0, U)
        D['zus'][tag(l, m, h0)] = bericht(tag(l, m, h0), R); D['laeufe'][tag(l, m, h0)] = packR(R); dump()

    pl("\n################ Kontrollen ################")
    for l, m in KERN:
        S = D['laeufe'][tag(l, m)]
        idx = [r['i'] for r in sorted((r for r in S if r['end'] == 0), key=lambda r: r['sec'])[:8]]
        if not idx: pl(f"  {tag(l, m)}: keine fertigen Läufe"); continue
        a = pooled([dict(i=i, lam=l, mu=m, wall=120) for i in idx], 'rtol 1e-9', so, cd, m0, U)
        b = pooled([dict(i=i, lam=l, mu=m, wall=240, rtol=1e-11) for i in idx], 'rtol 1e-11', so, cd, m0, U)
        d = [float(np.nanmax(np.abs(x['Jg'] - y['Jg'])/np.abs(y['Jg']))) for x, y in zip(a, b)]
        pl(f"  {tag(l, m)}: rtol 1e-11 gegen 1e-9 an {len(idx)} schnellsten fertigen Läufen: max rel. Abw. J über alle Stützstellen {max(d):.2e}, fertig {sum(r['end']==0 for r in b)}; Bilanz max {max(r['bil'] for r in b):.1e}")
    # C gegen scipy (Python), t = 0,6
    from scipy.integrate import DOP853
    Cd = cd[:, None]
    for l, m in ((0.5, 1.0), (5.0, 1.0)):
        u = U[five[0]]; init(so, cd, m0, U)
        J00 = J0[five[0]]
        y0 = np.concatenate([u.ravel(), (-(u @ u.conj().T)*T0/(2*l*J00)).ravel(), np.zeros(256)]).astype(complex)
        def fun(t, y):
            v = y[:32].reshape(16, 2); H = y[32:288].reshape(16, 16); P = y[288:].reshape(16, 16)
            J = np.real(np.vdot(v, Cd*v)); g = 1/t**3 - np.vdot(P, P).real*t/(2*m*J*J) + l*np.vdot(H, H).real/t
            return np.concatenate([(-1j*(m0 @ v + H @ v + g*Cd*v)).ravel(), (P*t/(m*J)).ravel(), (-2*l*J/t*H - v @ v.conj().T).ravel()])
        s = DOP853(fun, T0, y0, 0.6, rtol=1e-11, atol=1e-14)
        while s.status == 'running': s.step()
        vv = s.y[:32].reshape(16, 2); Jp = float(np.real(np.vdot(vv, Cd*vv)))
        r = lauf(dict(i=five[0], lam=l, mu=m, tend=0.6, wall=300, rtol=1e-11))
        k6 = int(np.argmin(np.abs(TS - 0.6)))
        pl(f"  C gegen scipy/numpy (volle komplexe Matrizen), {tag(l, m)}, Start {five[0]}, t = 0,6: J = {r['Jg'][k6]:.12e} / {Jp:.12e}, rel. {abs(r['Jg'][k6]-Jp)/abs(Jp):.1e}")

    pl("\n################ Werte für die Wolfram-Gegenprobe ################")
    three = five[:3]; D['gegen_idx'] = three
    keys = [(nm, i, c, l, m) for nm, i in zip(('P0', 'P1', 'P2'), three) for c, l, m in (('A', 0.5, 1.0), ('B', 5.0, 1.0))]
    rs = pooled([dict(i=i, lam=l, mu=m, tend=2.0, wall=600, rtol=1e-11, jstop=0) for nm, i, c, l, m in keys], 'Wolfram-Werte', so, cd, m0, U)
    for nm, i in zip(('P0', 'P1', 'P2'), three):
        pl(f"{nm} (Start {i}), J0 = {J0[i]:.12g}; u0 " + "; ".join(f"[{a+1},{b+1}] = ({x:.17g}, {y:.17g})" for a, b, x, y in D['starts'][i]))
    for (nm, i, c, l, m), r in zip(keys, rs):
        for tp, lab in ((0.6, '06'), (1.0, '1'), (2.0, '2')):
            k = int(np.argmin(np.abs(TS - tp))); pl(f"{nm}_{c}_J{lab} = {r['Jg'][k]:.12e}")
    dump()
    pl(f"\nLaufzeit 'lauf' {time.time()-t_all:.0f} s Wanduhr")

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == 'a':
        open(OUT, 'w').close(); pl("H652 / k927: Kompensator mit eigener Kinetik"); teil_a()
    elif mode == 'messen': messen()
    elif mode == 'lauf': lauf_alle(float(sys.argv[2]), float(sys.argv[3]))
