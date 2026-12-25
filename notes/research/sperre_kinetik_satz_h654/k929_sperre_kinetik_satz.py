# H654 / k929: Sperre des OP5-Sonden-Laufs mit Kompensator-Kinetik (Vorab_H654_Sperre_Kinetik_Satz.md, Beweis_H654.md).
# Teil a (SymPy, exakt): Hamilton-Form und Bilanz. Teil c: Schranke aus Satz 2 gegen die Läufe (Saat 650, Integrator aus k928).
# Teil d: Ausnahmelösungen aus Satz 4 (Saat 654).
# Aufruf: OMP_NUM_THREADS=1 python k929_sperre_kinetik_satz.py {a|c|d}  (dazu c_nach, d_nach: nachträgliche Proben zu Bilanz und d3; zusatz: Gegenproben)
#   Reihenfolge des Endlaufs: a, c, c_nach, d, d_nach, zusatz.
#   'a' beginnt k929_out.txt neu und k929_daten.json neu; 'c' und 'd' hängen an.
import os, sys, json, time, ctypes, subprocess, tempfile, pickle
sys.dont_write_bytecode = True
import numpy as np
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(RES, 'spannungstensor_lauf_h653'))
sys.path.insert(0, os.path.join(RES, 'kompensator_kinetik_h652'))
import k928_spannungstensor_lauf as k928                          # Integrator (C-Quelltext, Butcher-Tafel)
from k927_kompensator_kinetik import aufbau, reduktion, T0, TEND  # Aufbau, Starts, Reduktion

OUT = os.environ.get('K929_OUT', os.path.join(HERE, 'k929_out.txt'))
DAT = os.environ.get('K929_DAT', os.path.join(HERE, 'k929_daten.json'))
def pl(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True)
    with open(OUT, 'a') as fh: fh.write(s + "\n")
def speicher():
    with open('/proc/meminfo') as fh: mi = {l.split(':')[0]: int(l.split()[1]) for l in fh}
    return f"Freier Speicher: {mi['MemAvailable']/1e6:.1f} von {mi['MemTotal']/1e6:.1f} GB; {os.cpu_count()} Kerne; Last {os.getloadavg()[0]:.2f}"
def lade():
    if os.path.exists(DAT):
        with open(DAT) as fh: return json.load(fh)
    return {}
def speichere(D):
    with open(DAT, 'w') as fh: json.dump(D, fh, separators=(',', ':'), default=lambda o: o.item())

# ====================================================================================================== Teil a
def teil_a():
    import sympy as sp
    I = sp.I
    OK = []
    def check(name, cond, rest):
        OK.append(bool(cond)); pl(f"  [{'PASS' if cond else 'FAIL'}] {name}   Rest: {rest}")
    pl(f"\n################ Teil a (SymPy {sp.__version__}, exakt): n = 3, m = 2, q symbolisch ################")
    n, m = 3, 2
    t, kap, mu, q = sp.symbols('t kappa mu q', positive=True)
    lam, gam = sp.symbols('lambda_H gamma', real=True)
    def herm(pre):
        par, E = [], sp.zeros(n)
        for i in range(n):
            d = sp.Symbol(f'{pre}{i}{i}', real=True); E[i, i] = d; par.append((i, i, d))
        for i in range(n):
            for j in range(i + 1, n):
                x = sp.Symbol(f'{pre}x{i}{j}', real=True); y = sp.Symbol(f'{pre}y{i}{j}', real=True)
                E[i, j] = x + I*y; E[j, i] = x - I*y; par.append((i, j, (x, y)))
        return E, par
    M, _ = herm('m'); H, hpar = herm('h'); P, ppar = herm('p')
    C = sp.diag(*sp.symbols('c1:4', real=True))
    u = sp.Matrix(n, m, lambda i, k: sp.Symbol(f'u{i}{k}'))
    v = sp.Matrix(n, m, lambda i, k: sp.Symbol(f'v{i}{k}'))   # v = konjugierte Einträge von u, unabhängig
    tr = lambda X: sum(X[i, i] for i in range(X.shape[0]))
    ud = v.T                                                  # u^dagger
    J = tr(ud*C*u)
    E_u = tr(ud*(M + gam*H)*u)
    TrP2 = sp.expand(tr(P*P)); TrH2 = sp.expand(tr(H*H))
    sig = J/t
    K = TrP2/(2*mu*sig**q); V = lam*sig*TrH2
    calH = E_u + J/(kap*t**3) + K + V
    Js = sp.Symbol('J', positive=True)
    red = lambda e: e.xreplace({J: Js})
    def null(e):
        e = sp.expand(red(e), power_exp=False, power_base=False)
        e = sp.powsimp(sp.expand(sp.powsimp(sp.expand_power_base(sp.powdenest(e, force=True), force=True), force=True)), force=True)
        return sp.simplify(e)
    sigS = Js/t
    KS = TrP2/(2*mu*sigS**q); VS = lam*sigS*TrH2
    g = 1/(kap*t**3) - q*KS/(t*sigS) + lam*TrH2/t
    # rechte Seiten von (S)
    udot = -I*((M + gam*H)*u + g*C*u)                          # g enthält J als Symbol Js
    Kv = M + gam*H + g*C
    vdot = sp.Matrix(n, m, lambda i, k: I*sum(v[j, k]*Kv[j, i] for j in range(n)))   # v' = +i u^+ G, G hermitesch
    Hdot = P/(mu*sigS**q)
    Pdot = -2*lam*sigS*H - gam*(u*ud)
    # 1) dH/du^+
    rest = []
    for i in range(n):
        for k in range(m):
            d = sp.diff(calH, v[i, k])
            soll = ((M + gam*H)*u + g*C*u)[i, k]
            rest.append(null(d - soll))
    check("dcalH/du^+ = (M + gamma H + g C) u, also i u' = dcalH/du^+ (6 Komponenten)", all(r == 0 for r in rest), sorted(set(map(str, rest))))
    def grad(par):
        G = sp.zeros(n)
        for i, j, s in par:
            if i == j: G[i, i] = sp.diff(calH, s)
            else:
                dx, dy = sp.diff(calH, s[0]), sp.diff(calH, s[1])
                G[i, j] = (dx + I*dy)/2; G[j, i] = (dx - I*dy)/2    # aus d calH = Tr(G dP)
        return G
    GP = grad(ppar); GH = grad(hpar)
    r = [null(GP[i, j] - Hdot[i, j]) for i in range(n) for j in range(n)]
    check("dcalH/dP = P/(mu sigma^q) = H' (9 Einträge)", all(x == 0 for x in r), sorted(set(map(str, r))))
    r = [null(-GH[i, j] - Pdot[i, j]) for i in range(n) for j in range(n)]
    check("-dcalH/dH = -2 lambda sigma H - gamma u u^+ = P' (9 Einträge)", all(x == 0 for x in r), sorted(set(map(str, r))))
    # 2) N^2, J'
    N2 = tr(ud*u)
    dt_uv = lambda f: sum(sp.diff(f, u[i, k])*udot[i, k] + sp.diff(f, v[i, k])*vdot[i, k] for i in range(n) for k in range(m))
    r = null(dt_uv(N2)); check("d(u^+u)/dt = 0", r == 0, r)
    j = I*tr(ud*((M + gam*H)*C - C*(M + gam*H))*u)
    r = null(dt_uv(J) - j); check("J' = j = i Tr u^+[M + gamma H, C]u", r == 0, r)
    # 3) Bilanz
    dH = dt_uv(calH)
    for par, dot in ((hpar, Hdot), (ppar, Pdot)):
        for i, jj, s in par:
            if i == jj: dH += sp.diff(calH, s)*dot[i, i]
            else:
                dH += sp.diff(calH, s[0])*(dot[i, jj] + dot[jj, i])/2 + sp.diff(calH, s[1])*(dot[i, jj] - dot[jj, i])/(2*I)
    dH += sp.diff(calH, t)
    soll = -3*Js/(kap*t**4) + (q*KS - VS)/t
    r = null(dH - soll); check("d calH/dt entlang (S) = -3J/(kappa t^4) + (qK - V)/t", r == 0, r)
    pl(f"  Teil a gesamt: {sum(OK)} PASS, {len(OK) - sum(OK)} FAIL")
    speichere(dict(a=dict(PASS=sum(OK), FAIL=len(OK) - sum(OK))))

# ====================================================================================================== Teil c
# Kopie des C-Integrators aus k928: rechte Seite, DOP853-Schritt und Fehlernorm unverändert übernommen;
# geändert: zweites Quadratur-Feld y[NW+1] für das Bilanzintegral aus Satz 1 (mit derselben Fehlerskala wie y[NW]),
# und eine neue Laufschleife mit Ausgaben je Gitterpunkt und an den inneren Minima von J.
RUN = r'''
/* G: nts Zeilen zu (5+DD): J, E_u, Tr H^2, Tr P^2, Bilanzintegral, P.
   hist: 2400 Klassen von log10(-lr) in [-3, 9], lr = log10(Schranke (2b)/J) an inneren Minima von J (angenommene Schritte, t >= t1).
   res: 0 code, 1 tfin, 2 Schritte, 3 sec, 4 J0, 5 minJ, 6 t(minJ), 7 letzter Gitterindex, 8 min p (t >= t1), 9 Zahl Minima,
        10 max lr, 11 Zahl lr > 0, 12 max |u^+u - 1|, 13 Int beta (Schritte), 14 Phi(t1) */
#define ROW (5+DD)
static void rec(double *G, int it, const double *y, const Obs *o){
  double *r=G+(size_t)ROW*it; r[0]=o->J; r[1]=o->mtot; r[2]=o->trH2; r[3]=o->trP2; r[4]=y[NW+1];
  memcpy(r+5,y+NU+DD,sizeof(double)*DD); }
void run929(int s_, double lam, double mu, double gam, const double *Mr, const double *Mi, const double *cd,
         const double *y0, double tend, double rtol, double wall, double jstop, int nts, const double *ts, int i1,
         double m0, double N2, double *G, double *hist, double *res){
  Par P; P.mode=0; P.s=s_; P.lam=lam; P.mu=mu; P.gam=gam; P.c=0;
  for(int i=0;i<D;i++){ P.CD[i]=cd[i]; for(int j=0;j<D;j++){ P.MrT[D*j+i]=Mr[D*i+j]; P.MiT[D*j+i]=Mi[D*i+j]; } }
  int n = NY;
  double K[13][NY] __attribute__((aligned(64))); double y[NY] __attribute__((aligned(64))), yn[NY] __attribute__((aligned(64))), fn[NY] __attribute__((aligned(64)));
  memset(y,0,sizeof(y)); memset(yn,0,sizeof(yn)); memset(K,0,sizeof(K)); memset(fn,0,sizeof(fn));
  memcpy(y,y0,sizeof(double)*NW);
  double q=1.0+2.0*s_/3.0;
  double t=ts[0], h=1e-5; Obs o,on,op;
  rhs(&P,t,y,K[0],&o);
  double t0w=now(), phi1=0, I=0, Iprev=0, tprev=t;
  for(int i=0;i<15;i++) res[i]=0;
  res[4]=o.J; res[5]=o.J; res[6]=t; res[8]=INFINITY; res[10]=-INFINITY;
  rec(G,0,y,&o);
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
    steps++;
    double fac = en==0?10.0:fmin(10.0,0.9*pow(en,-0.125));
    if(!snap || hh*fac>h) h=hh*fac;
    double tn = snap?target:t+hh;
    /* o bei t ist ein inneres Minimum von J, wenn op.J > o.J-Vorgänger und on.J >= o.J */
    if(phi1>0 && steps>1 && tprev>=ts[i1] && o.J<=on.J && o.J<op.J){
      double lr = log10(t) + (o.trP2>0 ? log10(o.trP2/(2*mu*phi1))/q : -INFINITY) - (I/q)/log(10.0) - log10(o.J);
      res[9]+=1;
      if(lr>res[10]) res[10]=lr;
      if(lr>0) res[11]+=1;
      else { double v=log10(-lr); int b=(int)floor((v+3.0)*200.0); if(!(b>=0)) b=0; if(b>2399) b=2399; hist[b]+=1; }
    }
    op=o;
    Iprev=I;
    if(phi1>0){ double b0=q/t + 2*fabs(gam)*N2/sqrt(o.trP2), b1=q/tn + 2*fabs(gam)*N2/sqrt(on.trP2); I += 0.5*(tn-t)*(b0+b1); }
    tprev=t; t = tn; memcpy(y,yn,sizeof(double)*n); memcpy(K[0],fn,sizeof(double)*n); o=on;
    if(on.J<res[5]){ res[5]=on.J; res[6]=t; }
    if(t>=ts[i1]){ double p=sqrt(on.trP2); if(p<res[8]) res[8]=p; }
    { double n0=0,n1=0,xr=0,xi=0; for(int i=0;i<D;i++){ double a=y[i],b=y[2*D+i],cc=y[D+i],e=y[3*D+i];
        n0+=a*a+b*b; n1+=cc*cc+e*e; xr+=a*cc+b*e; xi+=a*e-b*cc; }
      double gd=fmax(fmax(fabs(n0-1),fabs(n1-1)),sqrt(xr*xr+xi*xi)); if(gd>res[12]) res[12]=gd; }
    if(snap && it<nts){ rec(G,it,y,&on);
      if(it==i1) phi1 = on.mtot + on.J/(t*t*t) + on.EH + m0 + fabs(gam)*N2*sqrt(on.trH2);
      res[7]=it; it++; }
    if(jstop>0 && on.J<jstop){ code=1; break; }
    if(t>=tend-1e-12){ code=0; break; }
    if((steps&63)==0 && now()-t0w>wall) code=3;
  }
  res[0]=code; res[1]=t; res[2]=(double)steps; res[3]=now()-t0w; res[13]=I; res[14]=phi1;
}
'''

def quelltext():
    src = k928.CSRC
    src = src[:src.index('/* res: 0 code (0 Ende')]
    def ers(alt, neu):
        nonlocal src
        assert src.count(alt) == 1, alt
        src = src.replace(alt, neu)
    ers("for(int i=NW+1;i<NY;i++) d[i]=0;",
        "{ double sg=J/t, Kk=sg*trP2*fk/(2*P->mu), Vv=P->lam*sg*trH2; d[NW+1]=-3*J/(t*t*t*t) + ((1.0+2.0*P->s/3.0)*Kk - Vv)/t; }\n      for(int i=NW+2;i<NY;i++) d[i]=0;")
    ers("#define NY (((NW+1)+7)/8*8)", "#define NY (((NW+2)+7)/8*8)")
    ers("if(a5!=0 || a3!=0) ret=fmax(ret,fabs(h)*a5/sqrt(a5+0.01*a3));\n  }",
        "if(a5!=0 || a3!=0) ret=fmax(ret,fabs(h)*a5/sqrt(a5+0.01*a3));\n"
        "    sc=rtol*fmax(1.0,fabs(yn[NW+1])); a5=e5[NW+1]*e5[NW+1]/(sc*sc); a3=e3[NW+1]*e3[NW+1]/(sc*sc);\n"
        "    if(a5!=0 || a3!=0) ret=fmax(ret,fabs(h)*a5/sqrt(a5+0.01*a3));\n  }")
    return src + RUN

def build():
    from scipy.integrate._ivp import dop853_coefficients as dc
    d = os.path.join(os.environ.get('TMPDIR', tempfile.gettempdir()), 'k929_c'); os.makedirs(d, exist_ok=True)
    arr = lambda nm, v: f"static const double {nm}[{len(v)}]={{" + ",".join(float(x).hex() for x in v) + "};\n"
    hdr = "static const double RKA[12][12]={" + ",".join("{" + ",".join(float(x).hex() for x in dc.A[i, :12]) + "}" for i in range(12)) + "};\n"
    hdr += arr('RKB', dc.B[:12]) + arr('RKC', dc.C[:12]) + arr('RKE3', dc.E3) + arr('RKE5', dc.E5)
    open(os.path.join(d, 'coef.h'), 'w').write(hdr); open(os.path.join(d, 'k929.c'), 'w').write(quelltext())
    so = {}
    for D in (8, 12):
        so[D] = os.path.join(d, f'k929_{D}.so')
        subprocess.run(['gcc', '-O3', '-march=native', '-ffp-contract=fast', f'-DD={D}', '-shared', '-fPIC', '-o', so[D], os.path.join(d, 'k929.c'), '-lm'], check=True)
    return so

TG = np.unique(np.concatenate([np.geomspace(T0, TEND, 4001), [0.55]]))
I1 = int(np.argmax(TG >= 0.55))
LAM, MU, GAM = 0.5, 1.0, 1.0
TOL = 1e-6

_G = {}
def init(so, cd, m0, U):
    _G.update(lib={D: ctypes.CDLL(p) for D, p in so.items()}, cd=np.ascontiguousarray(cd, float), m0=m0, U=U)

def integriere(i, s, rtol=1e-9, wall=150.0):
    cd, m0, u = _G['cd'], _G['m0'], _G['U'][i]
    Q, ev, _ = reduktion(u, m0, cd); D = Q.shape[1]
    ur = Q.conj().T @ u; Mred = Q.conj().T @ m0 @ Q
    y = np.zeros(4*D + 2*D*D)
    y[:4*D] = np.concatenate([ur.real[:, 0], ur.real[:, 1], ur.imag[:, 0], ur.imag[:, 1]])
    J0 = float(np.real(np.vdot(u, cd[:, None]*u)))
    H = -GAM*(ur @ ur.conj().T)/(2*LAM*(J0/T0))
    y[4*D:4*D + D*D] = (H.real + H.imag).ravel()
    Mr = np.ascontiguousarray(Mred.real, float); Mi = np.ascontiguousarray(Mred.imag, float); Cr = np.ascontiguousarray(ev, float)
    N2 = float(np.real(np.vdot(u, u))); mnorm = N2*float(np.linalg.norm(m0, 2))
    G = np.full((len(TG), 5 + D*D), np.nan); hist = np.zeros(2400); res = np.zeros(15)
    P = lambda a: a.ctypes.data_as(ctypes.c_void_p); d = ctypes.c_double
    _G['lib'][D].run929(ctypes.c_int(s), d(LAM), d(MU), d(GAM), P(Mr), P(Mi), P(Cr), P(y), d(TEND), d(rtol), d(wall), d(1e-10),
                        ctypes.c_int(len(TG)), P(TG), ctypes.c_int(I1), d(mnorm), d(N2), P(G), P(hist), P(res))
    return dict(G=G, hist=hist, res=res, Q=Q, D=D, J0=J0, N2=N2, mnorm=mnorm)

def auswertung(z, s):
    """Kennzahlen eines Laufs auf dem Gitter ab t1"""
    q = 1 + 2*s/3
    G, res = z['G'], z['res']
    kl = int(res[7])
    r = dict(end=int(res[0]), tfin=float(res[1]), steps=float(res[2]), sec=float(res[3]), J0=z['J0'], minrel=float(res[5]/res[4]),
             gram=float(res[12]), D=z['D'], ngit=max(0, kl - I1 + 1))
    if kl <= I1: return r, None
    t = TG[I1:kl + 1]; g = G[I1:kl + 1]
    J, Eu, trH2, trP2, w2 = g[:, 0], g[:, 1], g[:, 2], g[:, 3], g[:, 4]
    sig = J/t; p = np.sqrt(trP2); h = np.sqrt(trH2)
    K = trP2/(2*MU*sig**q); V = LAM*sig*trH2
    calH = Eu + J/t**3 + K + V
    bil = calH - calH[0] - (w2 - w2[0])
    Phi = calH + z['mnorm'] + abs(GAM)*z['N2']*h
    with np.errstate(divide='ignore'):
        beta = q/t + 2*abs(GAM)*z['N2']/p
    Ib = np.concatenate([[0.0], np.cumsum(0.5*np.diff(t)*(beta[1:] + beta[:-1]))])
    d2 = (K + V - Phi)/np.abs(Phi)
    d3 = np.log(np.abs(Phi)) - np.log(abs(Phi[0])) - Ib
    # Vorzeichenwechsel einzelner Komponenten von P in der Modellbasis (16 x 16), auf dem Gitter
    D, Q = z['D'], z['Q']
    A = g[:, 5:].reshape(-1, D, D)
    Pred = 0.5*(A + A.transpose(0, 2, 1)) + 0.5j*(A - A.transpose(0, 2, 1))
    cross = 0; komp = 0
    iu = np.triu_indices(16); iu1 = np.triu_indices(16, 1)
    stueck = 1000
    teile = []
    for a in range(0, len(t), stueck):
        F = Q @ Pred[a:a + stueck] @ Q.conj().T
        teile.append(np.concatenate([F[:, iu[0], iu[1]].real, F[:, iu1[0], iu1[1]].imag], axis=1))
    X = np.concatenate(teile)
    S = np.where(np.abs(X) > 1e-8*p[:, None], np.sign(X), 0)
    for c in range(S.shape[1]):
        v = S[:, c]; v = v[v != 0]
        nw = int(np.sum(v[1:] != v[:-1])) if v.size > 1 else 0
        cross += nw; komp += nw > 0
    r.update(bil=float(np.max(np.abs(bil))/np.max(np.abs(calH))), d2=float(np.max(d2)), d3=float(np.max(d3)),
             v2=int(np.sum(d2 > TOL)), v3=int(np.sum(d3 > np.log1p(TOL))), phimin=float(Phi.min()), kvmin=float((K + V).min()),
             pmin=float(res[8]), pmin_git=float(p.min()), Ib=float(Ib[-1]), Ib_schritte=float(res[13]),
             nmin=int(res[9]), lrmax=float(res[10]) if res[9] > 0 else None, lrpos=int(res[11]), pwechsel=cross, pkomp=komp)
    return r, dict(t=t, J=J, Phi=Phi, Ib=Ib, p=p, q=q)

def lauf(job):
    i, s, rtol, wall = job
    z = integriere(i, s, rtol, wall)
    r, _ = auswertung(z, s); r.update(i=i, s=s, rtol=rtol)
    return r, z['hist']

END = {0: 'bis t = 8', 1: 'J < 1e-10 (beendet)', 3: 'nicht fertig (Zeitgrenze 150 s)', 5: 'Schrittweite < 1e-14 t (Löserabbruch)'}

def median_lr(hist, nlrpos):
    """Median von lr = log10(Schranke/J) aus dem Histogramm von log10(-lr) (Klassenbreite 0,005)"""
    tot = hist.sum()
    if tot == 0: return None
    c = np.cumsum(hist[::-1])            # von grob (lr sehr negativ) zu scharf
    k = int(np.searchsorted(c, 0.5*(tot + nlrpos)))
    b = len(hist) - 1 - min(k, len(hist) - 1)
    return float(-10**(-3 + (b + 0.5)/200))

def teil_c():
    U, cd, m0, same = aufbau(); so = build(); N = len(U); t_all = time.time()
    pl("\n################ Teil c: Schranke aus Satz 2 gegen die Läufe (Saat 650, (lambda_H, mu) = (1/2, 1), gamma = 1, kappa = 1) ################")
    pl(speicher())
    pl(f"Starts gleich k925_daten.json: {same}; N = {N}; N^2 = u^+u = 2; ||M|| = {np.linalg.norm(m0, 2):.12g}; Gitter: {len(TG)} Zeitpunkte (geometrisch 0,5 bis 8, dazu t1 = {TG[I1]:g}).")
    pl("Integrator: Kopie des C-Integrators aus k928 (rechte Seite, DOP853, Fehlernorm unverändert), rtol = 1e-9, Start H(t0) = -gamma rho_u/(2 lambda a^3), P(t0) = 0; Zeitgrenze 150 s je Lauf, KEIN Extrapolations-Abbruch; Ende bei J < 1e-10 wie k928.")
    pl("Änderungen an der Kopie: Bilanzintegral Int[-3J/t^4 + (qK - V)/t] als zusätzliche Quadratur-Variable mit eigener Fehlerkontrolle (dadurch Schrittfolge nicht bitgleich zu k928);")
    pl("  Schritte enden auf allen Gitterpunkten; an jedem inneren Minimum von J unter den angenommenen Schritten (t >= t1) wird log10(Schranke (2b)/J) mit Int beta als Trapez über die Schritte gebildet.")
    pl("Kriterien (ii), (iii) und die Bilanz werden auf dem Gitter ab t1 ausgewertet, Int beta dort als Trapez auf dem Gitter.")
    J0 = np.array([float(np.real(np.vdot(u, cd[:, None]*u))) for u in U]); order = np.argsort(J0)
    idx = [int(order[N//10]), int(order[N//2]), int(order[9*N//10])]
    pl("\n-- Laufzeit vorab an drei Starts (J0 am 10./50./90. Perzentil; Zeitgrenze hier 40 s) --")
    with Pool(4, initializer=init, initargs=(so, cd, m0, U)) as pool:
        for r, _ in pool.map(lauf, [(i, s, 1e-9, 40.0) for s in (-1, 0, 1) for i in idx], chunksize=1):
            pl(f"  s = {r['s']:+d}, Start {r['i']}: Ende {r['end']}, t = {r['tfin']:.4g}, {r['sec']:.2f} s, Schritte {r['steps']:.3g}")
    D = lade(); D['c'] = dict(N=N, ngit=len(TG), s={})
    for s in (-1, 0, 1):
        t1w = time.time()
        with Pool(4, initializer=init, initargs=(so, cd, m0, U)) as pool:
            erg = pool.map(lauf, [(i, s, 1e-9, 150.0) for i in range(N)], chunksize=1)
        R = [e[0] for e in erg]; hist = sum(e[1] for e in erg)
        pl(f"\n== s = {s:+d} (q = {1 + 2*s/3:.4g}) ==  {N} Läufe, {time.time() - t1w:.0f} s Wanduhr")
        for e, txt in END.items():
            m = [r for r in R if r['end'] == e]
            if m: pl(f"   {txt}: {len(m)}" + ("" if e == 0 else f"; erreichtes t: min {min(r['tfin'] for r in m):.4g}, Median {np.median([r['tfin'] for r in m]):.4g}, max {max(r['tfin'] for r in m):.4g}; Starts {[r['i'] for r in m]}"))
        W = [r for r in R if 'bil' in r]
        ohne = [r['i'] for r in R if 'bil' not in r]
        pl(f"   ausgewertet (t > t1 erreicht): {len(W)} von {N}" + (f"; ohne Auswertung: {ohne}" if ohne else "") + f"; Gitterpunkte ab t1 zusammen: {sum(r['ngit'] for r in W)}")
        v2 = [r for r in W if r['v2'] > 0]; v3 = [r for r in W if r['v3'] > 0]
        pl(f"   (ii)  K + V <= Phi:            Läufe mit Verletzung {len(v2)} (Punkte {sum(r['v2'] for r in W)}); größtes (K+V-Phi)/|Phi| = {max(r['d2'] for r in W):.3e}")
        pl(f"   (iii) Phi <= Phi(t1) e^Int(beta): Läufe mit Verletzung {len(v3)} (Punkte {sum(r['v3'] for r in W)}); größtes ln Phi - ln Phi(t1) - Int beta = {max(r['d3'] for r in W):.3e} (am Punkt t1 selbst ist der Wert 0)")
        pl(f"   kleinstes Phi {min(r['phimin'] for r in W):.4g}, kleinstes K+V {min(r['kvmin'] for r in W):.4g}")
        b = [r['bil'] for r in W]
        pl(f"   (i)   Bilanz max|calH - calH(t1) - Int| / max|calH|: Median {np.median(b):.3e}, Maximum {max(b):.3e} (Start {W[int(np.argmax(b))]['i']}); über 1e-6: {sum(x > 1e-6 for x in b)} Läufe")
        pm = [r['pmin'] for r in W]
        pl(f"   kleinstes p ab t1 (alle angenommenen Schritte): {min(pm):.4e} (Start {W[int(np.argmin(pm))]['i']}); Median der Lauf-Minima {np.median(pm):.4g}; kleinstes auf dem Gitter {min(r['pmin_git'] for r in W):.4e}")
        Ib = np.array([r['Ib'] for r in W]); Ibf = np.array([r['Ib'] for r in W if r['end'] == 0])
        pl(f"   Int beta von t1 bis Laufende (Trapez Gitter): Median {np.median(Ib):.4g}, Spannweite {Ib.min():.4g} bis {Ib.max():.4g}; nur fertige Läufe: " +
           (f"Median {np.median(Ibf):.4g}, {Ibf.min():.4g} bis {Ibf.max():.4g}" if len(Ibf) else "-"))
        pl(f"   Läufe mit Int beta > 100 (Faktor e^Int > 1e43, Ungleichung (iii) dort praktisch leer): {int(np.sum(Ib > 100))}; davon unendlich: {int(np.sum(~np.isfinite(Ib)))}")
        pl(f"   Int beta über die Schritte statt über das Gitter: Median {np.median([r['Ib_schritte'] for r in W]):.4g}")
        nmin = sum(r['nmin'] for r in W); lrpos = sum(r['lrpos'] for r in W)
        lrmax = max(r['lrmax'] for r in W if r['lrmax'] is not None)
        med = median_lr(hist, lrpos)
        pl(f"   innere Minima von J ab t1 (angenommene Schritte): {nmin}; log10[Schranke (2b)/J] dort: Median {med:.4g} (aus Histogramm, relative Auflösung 1,2 %), Maximum {lrmax:.4g}; Minima mit Schranke > J: {lrpos}")
        pw = [r for r in W if r['pwechsel'] > 0]
        pl(f"   Vorzeichenwechsel einzelner Komponenten von P (Modellbasis 16x16, Re/Im, auf dem Gitter, also untere Zahl; Schwelle 1e-8 p): in {len(pw)} von {len(W)} Läufen; Wechsel zusammen {sum(r['pwechsel'] for r in W)}, Median je Lauf {np.median([r['pwechsel'] for r in W]):.0f}")
        mr = [r['minrel'] for r in R]
        pl(f"   min J/J0 (alle Schritte, ganzer Lauf): kleinstes {min(mr):.4g} (Start {R[int(np.argmin(mr))]['i']}), Median {np.median(mr):.4g};  |u^+u - 1| max {max(r['gram'] for r in R):.1e}")
        S = dict(fertig=sum(r['end'] == 0 for r in R), ausgewertet=len(W), v2=len(v2), v3=len(v3), bil_med=float(np.median(b)), bil_max=float(max(b)),
                 pmin=float(min(pm)), Ib_med=float(np.median(Ib)), Ib_min=float(Ib.min()), Ib_max=float(Ib.max()), lr_med=med, lr_max=lrmax, nmin=nmin,
                 pwechsel_laeufe=len(pw), minrel=float(min(mr)))
        verl = sorted({r['i'] for r in v2} | {r['i'] for r in v3})
        if verl:
            pl(f"   Verletzungen: Starts {verl} werden mit rtol 1e-11 (Zeitgrenze 600 s) wiederholt:")
            with Pool(4, initializer=init, initargs=(so, cd, m0, U)) as pool:
                nach = [e[0] for e in pool.map(lauf, [(i, s, 1e-11, 600.0) for i in verl], chunksize=1)]
            for r in nach:
                a = next(x for x in R if x['i'] == r['i'])
                pl(f"     Start {r['i']}: rtol 1e-9: d2 {a['d2']:.3e}, d3 {a['d3']:.3e}, t = {a['tfin']:.4g} | rtol 1e-11: d2 {r.get('d2', float('nan')):.3e}, d3 {r.get('d3', float('nan')):.3e}, Punkte verletzt {r.get('v2', 0)}/{r.get('v3', 0)}, t = {r['tfin']:.4g}")
            S['nach'] = nach
        else:
            pl("   Keine Verletzung: keine Wiederholung mit rtol 1e-11 nötig.")
        S['laeufe'] = [{k: (None if isinstance(v, float) and not np.isfinite(v) else (float(f'{v:.6g}') if isinstance(v, float) else v)) for k, v in r.items() if k not in ('s', 'rtol')} for r in R]
        D['c']['s'][str(s)] = S; speichere(D)
    pl(f"\nTeil c Laufzeit {time.time() - t_all:.0f} s Wanduhr")

def teil_c_nach():
    """nachträglich (nicht Teil des Urteils): Bilanz an einer festen Stichprobe bei engerer Toleranz"""
    U, cd, m0, same = aufbau(); so = build(); D = lade(); t0w = time.time()
    fertig = [{r['i'] for r in D['c']['s'][str(s)]['laeufe'] if r['end'] == 0 and r['sec'] < 20} for s in (-1, 0, 1)]
    gem = sorted(fertig[0] & fertig[1] & fertig[2]); idx = gem[::max(1, len(gem)//12)][:12]
    pl("\n-- [NACHTRÄGLICH, nicht Teil des Urteils] Bilanz (i) bei engerer Toleranz --")
    pl(f"   Stichprobe: jeder {max(1, len(gem)//12)}-te der {len(gem)} Starts, die bei allen drei s in unter 20 s fertig sind: {idx}; rtol 1e-9, 1e-11, 1e-12, Zeitgrenze 600 s; dieselben Gleichungen und derselbe Integrator.")
    D['c_nach'] = {}
    for s in (-1, 0, 1):
        for rtol in (1e-9, 1e-11, 1e-12):
            with Pool(4, initializer=init, initargs=(so, cd, m0, U)) as pool:
                R = [e[0] for e in pool.map(lauf, [(i, s, rtol, 600.0) for i in idx], chunksize=1)]
            b = [r['bil'] for r in R if 'bil' in r]
            pl(f"   s = {s:+d}, rtol {rtol:g}: fertig {sum(r['end'] == 0 for r in R)}/{len(idx)}; Bilanz Median {np.median(b):.3e}, Maximum {max(b):.3e}; Verletzungen (ii)/(iii): {sum(r['v2'] > 0 for r in R)}/{sum(r['v3'] > 0 for r in R)}; |u^+u - 1| max {max(r['gram'] for r in R):.1e}")
            D['c_nach'][f'{s}_{rtol:g}'] = dict(idx=idx, bil_med=float(np.median(b)), bil_max=float(max(b)), fertig=sum(r['end'] == 0 for r in R))
    speichere(D); pl(f"   Laufzeit {time.time() - t0w:.0f} s Wanduhr")

# ====================================================================================================== Teil d
T_, LAMd, MUd, GAMd, KAP = 1.0, 0.5, 1.0, 1.0, 1.0
XS = (0.2, 0.4, 0.6)

def herm_zufall(rng, n):
    A = np.zeros((n, n), complex)
    for i in range(n):
        A[i, i] = 0.3*rng.standard_normal()
        for j in range(i + 1, n):
            A[i, j] = 0.3*(rng.standard_normal() + 1j*rng.standard_normal())/np.sqrt(2); A[j, i] = np.conj(A[i, j])
    return A

def matrizen():
    """Variante 'n3': Kompression von M, C des Laufs auf drei Richtungen (je ein C-Eigenvektor zu -1/4, 0, +1/4, Zufall Saat 654);
       Variante 'n16': M, C des Laufs in voller Größe."""
    _, cd, m0, _ = aufbau()
    rng = np.random.default_rng(654)
    Q = np.zeros((16, 3), complex)
    for k, e in enumerate((-0.25, 0.0, 0.25)):
        v = (rng.standard_normal(16) + 1j*rng.standard_normal(16))*(cd == e); Q[:, k] = v/np.linalg.norm(v)
    M3 = Q.conj().T @ m0 @ Q; M3 = (M3 + M3.conj().T)/2
    return {'n3': (M3, np.diag([-0.25, 0.0, 0.25]).astype(complex)), 'n16': (m0.astype(complex), np.diag(cd).astype(complex))}

def daten(M, C):
    """neun Datensätze (je s drei) aus default_rng(654): H_T, u_T mit J = 0 und j_T < 0, u^+u-Spur = 2 wie die Lauf-Starts"""
    rng = np.random.default_rng(654); n = M.shape[0]; c = np.real(np.diag(C)); out = []
    for s in (-1, 0, 1):
        for k in range(3):
            H = herm_zufall(rng, n); verworfen = 0
            while True:
                u = (rng.standard_normal((n, 2)) + 1j*rng.standard_normal((n, 2)))
                wp = np.sum(c[:, None].clip(min=0)*np.abs(u)**2); wm = np.sum((-c[:, None]).clip(min=0)*np.abs(u)**2)
                u = np.where((c > 0)[:, None], u*np.sqrt(wm/wp), u)        # positive Zeilen umskalieren: J = 0
                u = u*np.sqrt(2/np.real(np.vdot(u, u)))
                A = M + GAMd*H
                jT = np.real(1j*np.vdot(u, (A @ C - C @ A) @ u))
                if jT < 0: break
                verworfen += 1
            out.append(dict(s=s, k=k + 1, H=H, u=u, jT=float(jT), J=float(np.real(np.vdot(u, C @ u))), verworfen=verworfen))
    return out

class Sys:
    def __init__(self, M, C, q):
        self.M, self.C, self.q, self.n = M, C, q, M.shape[0]
    def pack(self, u, H, s, R): return np.concatenate([u.real.ravel(), u.imag.ravel(), H.real.ravel(), H.imag.ravel(), [s], R.real.ravel(), R.imag.ravel()])
    def unpack(self, y):
        n = self.n; a = 2*n; b = a + 2*a if False else 4*n
        u = (y[:2*n] + 1j*y[2*n:4*n]).reshape(n, 2)
        H = (y[b:b + n*n] + 1j*y[b + n*n:b + 2*n*n]).reshape(n, n); s = y[b + 2*n*n]
        o = b + 2*n*n + 1
        R = (y[o:o + n*n] + 1j*y[o + n*n:o + 2*n*n]).reshape(n, n)
        return u, H, s, R
    def teile(self, x, u, H, s, R):
        q, C = self.q, self.C; t = T_ + x**3; e = int(round(5 - 3*q))
        A = self.M + GAMd*H
        trR2 = np.real(np.vdot(R, R)); trH2 = np.real(np.vdot(H, H))
        G = x*x/(KAP*t**3) - q*x**e*trR2/(2*MUd*t*abs(s)**(q + 1)) + x*x*LAMd*trH2/t
        du = -3j*(x*x*(A @ u) + G*(C @ u))
        dH = 3*x**e*R/(MUd*np.sign(s)*abs(s)**q)
        j = np.real(1j*np.vdot(u, (A @ C - C @ A) @ u))
        xds = 3*j/t - 3*s - 3*x**3*s/t
        xdR = -3*R - 3*GAMd*(u @ u.conj().T) - 6*LAMd*x**3*s*H
        return du, dH, xds, xdR
    def R_rhs(self, x, y):
        u, H, s, R = self.unpack(y)
        du, dH, xds, xdR = self.teile(x, u, H, s, R)
        return self.pack(du, dH, xds/x, xdR/x)
    def J(self, u): return float(np.real(np.vdot(u, self.C @ u)))
    # ursprüngliches System (S) in t
    def rhs_S_teile(self, t, u, H, P):
        q = self.q; sig = self.J(u)/t; sq = np.sign(sig)*abs(sig)**q
        trP2 = np.real(np.vdot(P, P)); trH2 = np.real(np.vdot(H, H))
        # qK/(t sigma) = q Tr P^2/(2 mu t |sigma|^(q+1))
        g = 1/(KAP*t**3) - q*trP2/(2*MUd*t*abs(sig)**(q + 1)) + LAMd*trH2/t
        du = -1j*((self.M + GAMd*H) @ u + g*(self.C @ u))
        dH = P/(MUd*sq)
        dP = -2*LAMd*sig*H - GAMd*(u @ u.conj().T)
        return du, dH, dP
    def S_rhs(self, t, y):
        u, H, P = (y[:2*self.n].reshape(self.n, 2), y[2*self.n:2*self.n + self.n**2].reshape(self.n, self.n), y[2*self.n + self.n**2:].reshape(self.n, self.n))
        du, dH, dP = self.rhs_S_teile(t, u, H, P)
        return np.concatenate([du.ravel(), dH.ravel(), dP.ravel()])

# ------------------------------------------------------------------------------------------------ C-Fassung von (R) und (S)
CSRC_D = r'''
#include <math.h>
#include <string.h>
#include <stdlib.h>
#include <time.h>
#include <complex.h>
#include "coef.h"
typedef double complex cx;
#define NN (N*N)
#define NR (4*N+4*NN+1)   /* (R): u (N x 2), H, s, R */
#define NS (4*N+4*NN)     /* (S): u, H, P */
typedef struct { int sys, e; double q, T, lam, mu, gam, kap; cx M[NN], C[NN]; } Par;
static double now(void){ struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t); return t.tv_sec+1e-9*t.tv_nsec; }
/* C diagonal */
static double jwert(const Par *P, const double *y){ const cx *u=(const cx*)y; double J=0;
  for(int i=0;i<N;i++) J+=creal(P->C[N*i+i])*(creal(u[2*i]*conj(u[2*i]))+creal(u[2*i+1]*conj(u[2*i+1]))); return J; }
static void rhs(const Par *P, double z, const double *y, double *d){
  const cx *u=(const cx*)y, *H=(const cx*)(y+4*N); cx *du=(cx*)d, *dH=(cx*)(d+4*N);
  cx Au[2*N]; double c[N]; for(int i=0;i<N;i++) c[i]=creal(P->C[N*i+i]);
  for(int i=0;i<N;i++){ cx a=0,b=0; for(int k=0;k<N;k++){ cx m=P->M[N*i+k]+P->gam*H[N*i+k]; a+=m*u[2*k]; b+=m*u[2*k+1]; } Au[2*i]=a; Au[2*i+1]=b; }
  double trH2=0; for(int i=0;i<NN;i++) trH2+=creal(H[i]*conj(H[i]));
  if(P->sys==0){
    double x=z, t=P->T+x*x*x, s=y[4*N+2*NN], q=P->q; const cx *R=(const cx*)(y+4*N+2*NN+1); cx *dR=(cx*)(d+4*N+2*NN+1);
    double trR2=0; for(int i=0;i<NN;i++) trR2+=creal(R[i]*conj(R[i]));
    double xe=1; for(int k=0;k<P->e;k++) xe*=x;
    double G=x*x/(P->kap*t*t*t) - q*xe*trR2/(2*P->mu*t*pow(fabs(s),q+1)) + x*x*P->lam*trH2/t;
    double j=0;  /* j = i tr u^+[A,C]u = 2 Im (Cu)^+(Au) */
    for(int i=0;i<N;i++) for(int k=0;k<2;k++) j+= 2*c[i]*cimag(conj(u[2*i+k])*Au[2*i+k]);
    for(int i=0;i<N;i++) for(int k=0;k<2;k++) du[2*i+k]=-3*I*(x*x*Au[2*i+k]+G*c[i]*u[2*i+k]);
    double fh=3*xe/(P->mu*copysign(pow(fabs(s),q),s));
    for(int i=0;i<NN;i++) dH[i]=fh*R[i];
    d[4*N+2*NN]=(3*j/t-3*s-3*x*x*x*s/t)/x;
    for(int i=0;i<N;i++) for(int k=0;k<N;k++){ cx rho=u[2*i]*conj(u[2*k])+u[2*i+1]*conj(u[2*k+1]);
      dR[N*i+k]=(-3*R[N*i+k]-3*P->gam*rho-6*P->lam*x*x*x*s*H[N*i+k])/x; }
  } else {
    double t=z, q=P->q; const cx *Pm=(const cx*)(y+4*N+2*NN); cx *dP=(cx*)(d+4*N+2*NN);
    double sig=jwert(P,y)/t, sq=copysign(pow(fabs(sig),q),sig), trP2=0;
    for(int i=0;i<NN;i++) trP2+=creal(Pm[i]*conj(Pm[i]));
    double g=1/(P->kap*t*t*t) - q*trP2/(2*P->mu*t*pow(fabs(sig),q+1)) + P->lam*trH2/t;
    for(int i=0;i<N;i++) for(int k=0;k<2;k++) du[2*i+k]=-I*(Au[2*i+k]+g*c[i]*u[2*i+k]);
    for(int i=0;i<NN;i++) dH[i]=Pm[i]/(P->mu*sq);
    for(int i=0;i<N;i++) for(int k=0;k<N;k++){ cx rho=u[2*i]*conj(u[2*k])+u[2*i+1]*conj(u[2*k+1]);
      dP[N*i+k]=-2*P->lam*sig*H[N*i+k]-P->gam*rho; }
  }
}
/* DOP853 mit den Koeffizienten, der Fehlernorm und der Schrittweitensteuerung von scipy; Schritte enden auf allen Ausgabepunkten.
   out: npts Zeilen der Länge n. res: 0 code (0 Ende, 3 Zeitgrenze, 5 Schrittweite), 1 erreichtes z, 2 Schritte, 3 sec, 4 erreichte Punkte,
   5 Schritte mit falschem Vorzeichen von J (nur (R), ab |x| = 2 eps), 6 min |s| */
void run(int sys, double q, double T, double lam, double mu, double gam, double kap, const double *M, const double *C,
         const double *y0, double z0, int npts, const double *pts, double rtol, double atol, double wall, double *out, double *res){
  Par P; P.sys=sys; P.q=q; P.e=(int)lround(5-3*q); P.T=T; P.lam=lam; P.mu=mu; P.gam=gam; P.kap=kap;
  memcpy(P.M,M,sizeof(P.M)); memcpy(P.C,C,sizeof(P.C));
  int n = sys==0 ? NR : NS;
  static double K[13][NR], y[NR], yn[NR], tmp[NR];
  memcpy(y,y0,sizeof(double)*n);
  double t=z0, dir = pts[npts-1]>z0 ? 1 : -1, habs=1e-6*(sys==0?1:0.1), t0w=now(); long long steps=0, rej=0;
  for(int i=0;i<7;i++) res[i]=0;
  res[6]=INFINITY;
  rhs(&P,t,y,K[0]);
  int it=0, code=-1;
  while(code<0){
    double target=pts[it], h=habs; int snap=0;
    if(h>=fabs(target-t)){ h=fabs(target-t); snap=1; }
    double hs=dir*h;
    for(int s=1;s<12;s++){
      for(int i=0;i<n;i++) tmp[i]=0;
      for(int r=0;r<s;r++){ double a=RKA[s][r]; if(a==0) continue; for(int i=0;i<n;i++) tmp[i]+=a*K[r][i]; }
      for(int i=0;i<n;i++) tmp[i]=y[i]+hs*tmp[i];
      rhs(&P,t+RKC[s]*hs,tmp,K[s]); }
    for(int i=0;i<n;i++) tmp[i]=0;
    for(int r=0;r<12;r++){ double a=RKB[r]; if(a==0) continue; for(int i=0;i<n;i++) tmp[i]+=a*K[r][i]; }
    for(int i=0;i<n;i++) yn[i]=y[i]+hs*tmp[i];
    double tn = snap?target:t+hs;
    rhs(&P,tn,yn,K[12]);
    double s5=0,s3=0;
    for(int i=0;i<n;i++){ double e5=0,e3=0; for(int r=0;r<13;r++){ e5+=RKE5[r]*K[r][i]; e3+=RKE3[r]*K[r][i]; }
      double sc=atol+rtol*fmax(fabs(y[i]),fabs(yn[i])); e5/=sc; e3/=sc; s5+=e5*e5; s3+=e3*e3; }
    double en = (s5==0&&s3==0)?0: h*s5/sqrt((s5+0.01*s3)*n);
    if(!(en<1.0)){ habs = h*(isfinite(en)? fmax(0.2,0.9*pow(en,-0.125)) : 0.2); rej++;
      if(habs<1e-15*fmax(1e-3,fabs(t))){ code=5; break; }
      if((rej&63)==0 && now()-t0w>wall){ code=3; break; }
      continue; }
    steps++;
    double fac = en==0?10.0:fmin(10.0,0.9*pow(en,-0.125));
    if(!snap || h*fac>habs) habs=h*fac;
    t=tn; memcpy(y,yn,sizeof(double)*n); memcpy(K[0],K[12],sizeof(double)*n);
    if(sys==0){ double J=jwert(&P,y), s=y[4*N+2*NN]; if(fabs(s)<res[6]) res[6]=fabs(s);
      if(fabs(t)>=2*fabs(z0) && !(J*(-dir)>0 && t*t*t*s*(-dir)>0)) res[5]+=1; }
    if(snap){ memcpy(out+(size_t)n*it,y,sizeof(double)*n); it++; if(it==npts) code=0; }
    if(code<0 && (steps&255)==0 && now()-t0w>wall) code=3;
  }
  res[0]=code; res[1]=t; res[2]=(double)steps; res[3]=now()-t0w; res[4]=it;
}
'''

_DSO = {}
def build_d():
    from scipy.integrate._ivp import dop853_coefficients as dc
    d = os.path.join(os.environ.get('TMPDIR', tempfile.gettempdir()), 'k929_c'); os.makedirs(d, exist_ok=True)
    arr = lambda nm, v: f"static const double {nm}[{len(v)}]={{" + ",".join(float(x).hex() for x in v) + "};\n"
    hdr = "static const double RKA[12][12]={" + ",".join("{" + ",".join(float(x).hex() for x in dc.A[i, :12]) + "}" for i in range(12)) + "};\n"
    hdr += arr('RKB', dc.B[:12]) + arr('RKC', dc.C[:12]) + arr('RKE3', dc.E3) + arr('RKE5', dc.E5)
    open(os.path.join(d, 'coef.h'), 'w').write(hdr); open(os.path.join(d, 'k929d.c'), 'w').write(CSRC_D)
    for n in (3, 16):
        _DSO[n] = os.path.join(d, f'k929d_{n}.so')
        subprocess.run(['gcc', '-O3', '-march=native', '-ffp-contract=fast', '-fcx-limited-range', f'-DN={n}', '-shared', '-fPIC', '-o', _DSO[n], os.path.join(d, 'k929d.c'), '-lm'], check=True)

def cpack(*teile): return np.concatenate([np.asarray(a, complex).ravel().view(float) if np.iscomplexobj(a) else np.atleast_1d(np.asarray(a, float)) for a in teile])
def cunpack(sy, y, sys_):
    n = sy.n; u = y[:4*n].view(complex).reshape(n, 2); H = y[4*n:4*n + 2*n*n].view(complex).reshape(n, n); o = 4*n + 2*n*n
    if sys_ == 0: return u, H, float(y[o]), y[o + 1:o + 1 + 2*n*n].view(complex).reshape(n, n)
    return u, H, y[o:o + 2*n*n].view(complex).reshape(n, n)

def crun(sy, sys_, y0, z0, pts, rtol, atol, wall):
    lib = ctypes.CDLL(_DSO[sy.n]); pts = np.ascontiguousarray(pts, float); y0 = np.ascontiguousarray(y0, float)
    M = np.ascontiguousarray(sy.M, complex); C = np.ascontiguousarray(sy.C, complex)
    out = np.full((len(pts), len(y0)), np.nan); res = np.zeros(7)
    P = lambda a: a.ctypes.data_as(ctypes.c_void_p); d = ctypes.c_double
    lib.run(ctypes.c_int(sys_), d(sy.q), d(T_), d(LAMd), d(MUd), d(GAMd), d(KAP), P(M), P(C), P(y0), d(z0), ctypes.c_int(len(pts)), P(pts),
            d(rtol), d(atol), d(wall), P(out), P(res))
    return out, res

def y0_R(sy, d):
    u, H = d['u'], d['H']
    return cpack(u.astype(complex), H.astype(complex), d['jT']/T_, (-GAMd*(u @ u.conj().T)).astype(complex))

WALL_D = 150.0
D3X = np.concatenate([-np.linspace(0.05, 0.6, 25)[::-1], np.linspace(0.05, 0.6, 25)])
GX = (0.1, 0.05, 0.02, 0.01, 0.005)

def loese_R(sy, d, eps, vz, betraege, rtol=1e-12, wall=WALL_D):
    """(R) von x = vz*eps nach vz*0,6; Zustände an den Beträgen |x|. Rückgabe {x: y oder None}, res"""
    pts = sorted(set(float(b) for b in betraege) | {0.6})
    out, res = crun(sy, 0, y0_R(sy, d), vz*eps, [vz*b for b in pts], rtol, rtol*1e-2, wall)
    k = int(res[4])
    return {round(vz*b, 12): (out[i].copy() if i < k else None) for i, b in enumerate(pts)}, res

def scipy_probe(sy, d, eps, vz, betraege, wall=30.0):
    """Gegenlauf mit scipy DOP853 (dieselben Toleranzen), Zeitgrenze"""
    from scipy.integrate import DOP853
    u, H = d['u'], d['H']
    so = DOP853(sy.R_rhs, vz*eps, sy.pack(u, H, d['jT']/T_, -GAMd*(u @ u.conj().T)), vz*0.6, rtol=1e-12, atol=1e-14)
    t = time.time(); W = {}; rest = sorted(betraege)
    while so.status == 'running' and rest and time.time() - t < wall:
        so.step(); dense = None
        while rest and abs(so.t) >= rest[0] - 1e-15:
            dense = dense or so.dense_output(); x = vz*rest.pop(0)
            W[round(x, 12)] = sy.J(sy.unpack(dense(x))[0])
    return W

def fall(job):
    var, M, C, d, rtol = job
    s = d['s']; q = 1 + 2*s/3; sy = Sys(M, C, q); jT = d['jT']; t0w = time.time()
    r = dict(var=var, s=s, k=d['k'], jT=jT, JuT=d['J'], verworfen=d['verworfen'], N2=float(np.real(np.vdot(d['u'], d['u']))), rtol=rtol)
    wurzel = [float(np.cbrt(v)) for v in (1e-2, 1e-4, 1e-6)]
    betr = sorted(set(XS) | set(GX) | set(wurzel) | set(float(abs(x)) for x in D3X))
    sol = {}; lauf_ = {}
    for eps in (1e-3, 1e-4):
        for vz in (-1, 1):
            W, res = loese_R(sy, d, eps, vz, betr, rtol=rtol)
            sol[eps, vz] = W
            lauf_[f'{eps:g}_{vz:+d}'] = dict(code=int(res[0]), x=float(res[1]), schritte=float(res[2]), sec=float(res[3]), falsch=float(res[5]), min_s=float(res[6]))
    r['lauf'] = lauf_
    hol = lambda eps, x: sol[eps, 1 if x > 0 else -1].get(round(float(x), 12))
    def Jbeide(eps, x):
        y = hol(eps, x)
        if y is None: return None
        u, H, sv, R = cunpack(sy, y, 0)
        return sy.J(u), (T_ + x**3)*x**3*sv
    # d1
    werte, diffJ, diffT, diffa, fehlt = {}, 0.0, 0.0, 0.0, []
    for x in [v*z for v in XS for z in (-1, 1)]:
        A, B = Jbeide(1e-3, x), Jbeide(1e-4, x)
        if A is None or B is None: fehlt.append(x); continue
        diffJ = max(diffJ, abs(A[0] - B[0])/abs(B[0])); diffT = max(diffT, abs(A[1] - B[1])/abs(B[1]))
        diffa = max(diffa, abs(B[0] - B[1])/abs(B[0]))
        werte[f'{x:+.1f}'] = dict(J3=A[0], J4=B[0], Jt3=A[1], Jt4=B[1])
    r.update(werte=werte, fehlt=fehlt, eps_diff_trace=diffJ, eps_diff_txs=diffT, J_gegen_txs=diffa)
    r['vorzeichen'] = all(v['falsch'] == 0 for v in lauf_.values())
    r['grenz'] = {}
    for x in GX:
        a, b = Jbeide(1e-4, -x), Jbeide(1e-4, x)
        r['grenz'][f'{x:g}'] = [None if a is None else (a[0]/(-x**3))/jT - 1, None if b is None else (b[0]/x**3)/jT - 1]
    r['J_klein'] = {}
    for x in [v*z for v in GX for z in (-1, 1)]:
        B = Jbeide(1e-4, x)
        if B is not None: r['J_klein'][round(x, 6)] = B[0]
    # nachträglich (nicht Teil des Urteils): eps-Unterschied an den kleinen |x|
    dg = []
    for x in [v*z for v in GX for z in (-1, 1)]:
        A, B = Jbeide(1e-3, x), Jbeide(1e-4, x)
        if A is not None and B is not None: dg.append(abs(A[0] - B[0])/abs(B[0]))
    r['eps_diff_klein'] = [len(dg), max(dg) if dg else None]
    # nachträglich: ist x = -0,6 nicht erreicht, (S) ab dem größten erreichten |x| < 0,6 starten
    if hol(1e-4, -0.6) is None:
        erreicht = [x for x in (0.4, 0.2, 0.1, 0.05, 0.02, 0.01, 0.005) if hol(1e-4, -x) is not None]
        if erreicht:
            x0 = erreicht[0]; y = hol(1e-4, -x0); u, H, sv, R = cunpack(sy, y, 0)
            yS = cpack(u.copy(), H.copy(), ((-x0)**3*R).astype(complex))
            zx = [x0/2, x0/4]
            W2, res2 = loese_R(sy, d, 1e-4, -1, zx, rtol=rtol)
            out, res = crun(sy, 1, yS, T_ - x0**3, [T_ - z**3 for z in zx], rtol, rtol*1e-4, 60.0)
            v2 = []
            for i, z in enumerate(zx):
                if i >= int(res[4]) or W2.get(round(-z, 12)) is None: continue
                Js = sy.J(cunpack(sy, out[i], 1)[0]); Jr = sy.J(cunpack(sy, W2[round(-z, 12)], 0)[0])
                v2.append([float(z**3), float(abs(Js - Jr)/abs(Jr)), float(Js), float(Jr)])
            r['d2_nach'] = dict(x0=x0, werte=v2)
    # Gegenlauf scipy (eps = 1e-4)
    ab = []; anz = 0
    for vz in (-1, 1):
        for x, Js in scipy_probe(sy, d, 1e-4, vz, XS).items():
            B = Jbeide(1e-4, x)
            if B is not None: ab.append(abs(Js - B[0])/abs(B[0])); anz += 1
    r['scipy'] = [anz, max(ab) if ab else None]
    # d2: ursprüngliches System vorwärts von x = -0,6
    abw = {f'{v:g}': None for v in (1e-2, 1e-4, 1e-6)}
    y6 = hol(1e-4, -0.6)
    if y6 is not None:
        u, H, sv, R = cunpack(sy, y6, 0)
        yS = cpack(u.copy(), H.copy(), ((-0.6)**3*R).astype(complex))
        out, res = crun(sy, 1, yS, T_ - 0.6**3, [T_ - v for v in (1e-2, 1e-4, 1e-6)], rtol, rtol*1e-4, WALL_D)
        r['d2_lauf'] = dict(code=int(res[0]), t=float(res[1]), schritte=float(res[2]), sec=float(res[3]))
        for i, (v, w) in enumerate(zip((1e-2, 1e-4, 1e-6), wurzel)):
            if i >= int(res[4]): continue
            Js = sy.J(cunpack(sy, out[i], 1)[0]); B = Jbeide(1e-4, -w)
            if B is not None: abw[f'{v:g}'] = [float(abs(Js - B[0])/abs(B[0])), float(Js), float(B[0])]
    r['d2'] = abw
    # d3: Rest der ursprünglichen Gleichungen auf der regularisierten Lösung, 50 Punkte
    for eps in (1e-4, 1e-3):
        rest_an, rest_num, n_pkt = [0.0]*3, [0.0]*3, 0
        for x in D3X:
            y = hol(eps, x)
            if y is None: continue
            n_pkt += 1
            t = T_ + x**3
            u, H, sv, R = cunpack(sy, y, 0); P = x**3*R
            soll = sy.rhs_S_teile(t, u, H, P)
            du, dH, xds, xdR = sy.teile(x, u, H, sv, R)
            an = (du/(3*x*x), dH/(3*x*x), (3*x*x*R + x**2*xdR)/(3*x*x))
            # zentraler Differenzenquotient 4. Ordnung; Schrittweite an die örtliche Änderungsrate von u angepasst,
            # Nachbarzustände durch kurze Integration von (R) vom Punkt x aus (nach beiden Seiten)
            h = min(4e-4, 0.01/max(1.0, np.linalg.norm(du)/np.linalg.norm(u)))
            st = {}
            for richt in (-1, 1):
                out, res = crun(sy, 0, y.copy(), x, [x + richt*h, x + richt*2*h], rtol, rtol*1e-2, 60.0)
                for k in (1, 2):
                    u_, H_, s_, R_ = cunpack(sy, out[k - 1], 0); st[richt*k] = (u_, H_, (x + richt*k*h)**3*R_)
            num = [(st[-2][i] - 8*st[-1][i] + 8*st[1][i] - st[2][i])/(12*h)/(3*x*x) for i in range(3)]
            for i in range(3):
                nz = np.linalg.norm(soll[i])
                rest_an[i] = max(rest_an[i], float(np.linalg.norm(an[i] - soll[i])/nz))
                rest_num[i] = max(rest_num[i], float(np.linalg.norm(num[i] - soll[i])/nz))
        r[f'd3_an_{eps:g}'] = rest_an; r[f'd3_num_{eps:g}'] = rest_num; r[f'd3_n_{eps:g}'] = n_pkt
    r['sec'] = time.time() - t0w
    return r

def zusatz_eps(job):
    """nachträglich: Unterschied der J-Werte für kleinere eps"""
    var, M, C, d = job
    sy = Sys(M, C, 1 + 2*d['s']/3); W = {}
    for eps in (1e-4, 1e-5, 1e-6, 1e-7, 1e-8):
        W[eps] = {}
        for vz in (-1, 1):
            Y, _ = loese_R(sy, d, eps, vz, XS)
            for x, y in Y.items():
                if y is not None and round(abs(x), 6) in XS: W[eps][x] = sy.J(cunpack(sy, y, 0)[0])
    e = sorted(W, reverse=True); Z = {}
    for a, b in zip(e[:-1], e[1:]):
        k = sorted(set(W[a]) & set(W[b]))
        Z[f'{a:g}/{b:g}'] = float(max(abs(W[a][x] - W[b][x])/abs(W[b][x]) for x in k)) if k else None
    return Z

def teil_d():
    t_all = time.time(); Ms = matrizen()
    pl("\n################ Teil d: Ausnahmelösungen aus Satz 4 (Saat 654; T = 1, lambda_H = 1/2, mu = 1, gamma = 1, kappa = 1) ################")
    pl(speicher())
    pl("Abweichung/Klarstellung zur Vorab-Notiz: 'n = 3' und 'M und C des Laufs' passen nicht zusammen (M, C des Laufs sind 16 x 16; die exakte Reduktion gibt 8 oder 12).")
    pl("  Deshalb beide Lesarten, beide vollständig nach d1 bis d3: Variante n3 = Kompression von M, C des Laufs auf je einen C-Eigenvektor zu -1/4, 0, +1/4 (Zufall Saat 654);")
    pl("  Variante n16 = M, C des Laufs in voller Größe. Das Urteil 'erfüllt' verlangt hier beide Varianten.")
    pl("Daten: H_T Diagonale 0,3 N(0,1), Nebendiagonale 0,3 (N + i N)/sqrt 2; u_T komplex normalverteilt, Zeilen mit c > 0 so umskaliert, dass J = 0, dann Spur u^+u = 2 (wie die Lauf-Starts); j_T > 0 wird verworfen und neu gezogen.")
    pl("ABWEICHUNG von der Vorab-Notiz: nicht scipy DOP853, sondern eine C-Fassung von DOP853 (Koeffizienten, Fehlernorm, Schrittweitensteuerung wie scipy), weil die Lösungen zum Teil")
    pl("  sehr steif werden und scipy in Minuten nicht bis |x| = 0,6 kommt. Gleiche Toleranzen: rtol 1e-12, atol 1e-14, für (S) in d2 atol 1e-16. Statt eines dichten Ausgangs enden die Schritte auf den Ausgabepunkten;")
    pl("  d3-Differenzenquotient mit angepasster Schrittweite aus kurzen Integrationen um den Punkt. Gegenlauf scipy DOP853 (Zeitgrenze 30 s je Richtung) an x = +-0,2/0,4/0,6, soweit er sie erreicht.")
    pl(f"Start Y0 bei x = -+eps, eps = 1e-3 und 1e-4; d2 startet aus der Lösung mit eps = 1e-4; d3 für beide eps (Urteil mit eps = 1e-4). Zeitgrenze {WALL_D:.0f} s je Integration.")
    build_d()
    jobs = []
    for var, (M, C) in Ms.items():
        for d in daten(M, C): jobs.append((var, M, C, d, 1e-12))
        com = np.linalg.norm(M @ C - C @ M)
        pl(f"  Variante {var}: ||[M, C]||_F = {com:.4g}, ||M|| = {np.linalg.norm(M, 2):.4g}")
    M3 = Ms['n3'][0]
    pl("  M (Variante n3) = " + "; ".join(f"[{i+1},{j+1}] = ({M3[i, j].real:.17g}, {M3[i, j].imag:.17g})" for i in range(3) for j in range(i, 3)))
    for var, M, C, d, _ in jobs:
        if var == 'n3' and d['k'] == 1:
            pl(f"  Datensatz für Wolfram, s = {d['s']:+d}: j_T = {d['jT']:.17g}")
            pl("    u_T = " + "; ".join(f"[{i+1},{k+1}] = ({d['u'][i, k].real:.17g}, {d['u'][i, k].imag:.17g})" for i in range(3) for k in range(2)))
            pl("    H_T = " + "; ".join(f"[{i+1},{j+1}] = ({d['H'][i, j].real:.17g}, {d['H'][i, j].imag:.17g})" for i in range(3) for j in range(i, 3)))
    ck = os.path.join(os.environ.get('TMPDIR', tempfile.gettempdir()), 'k929_d.pkl')
    if os.environ.get('K929_WIEDER') and os.path.exists(ck):       # nur Ausgabe neu aus den gespeicherten Ergebnissen
        with open(ck, 'rb') as fh: R = pickle.load(fh)
    else:
        with Pool(4) as pool: R = pool.map(fall, jobs, chunksize=1)
        with open(ck, 'wb') as fh: pickle.dump(R, fh)
    urteil = {}
    for r in R:
        s = r['s']
        pl(f"\n-- {r['var']}, s = {s:+d}, Datensatz {r['k']}: j_T = {r['jT']:.6g}, J(u_T) = {r['JuT']:.1e}, u^+u-Spur {r['N2']:.12g}, verworfene Züge {r['verworfen']} --  ({r['sec']:.0f} s)")
        cod = {0: 'fertig', 3: 'Zeitgrenze', 5: 'Schrittweite zu klein'}
        pl("   (R): " + "; ".join(f"eps_{k}: {cod[v['code']]}, bis x = {v['x']:.5g}, {v['schritte']:.3g} Schritte, min |s| = {v['min_s']:.3g}, Schritte mit falschem Vorzeichen {v['falsch']:.0f}" for k, v in r['lauf'].items()))
        for x in sorted(r['werte'], key=float):
            w = r['werte'][x]
            pl(f"   x = {x}: J (Tr u^+Cu) = {w['J4']:.15g} [eps 1e-4] / {w['J3']:.15g} [eps 1e-3];  t x^3 s = {w['Jt4']:.15g} / {w['Jt3']:.15g}")
        d1 = r['vorzeichen'] and not r['fehlt'] and r['eps_diff_trace'] < 1e-6 and r['eps_diff_txs'] < 1e-6
        d2 = all(v is not None and v[0] < 1e-3 for v in r['d2'].values())
        d3 = r['d3_n_0.0001'] == 50 and max(r['d3_an_0.0001'] + r['d3_num_0.0001']) < 1e-6
        urteil[(r['var'], s, r['k'])] = (d1, d2, d3)
        pl(f"   d1: Vorzeichen (J > 0 für x < 0, J < 0 für x > 0, alle Schritte ab |x| = 2 eps, soweit erreicht): {r['vorzeichen']}; nicht erreichte x: {r['fehlt']}; rel. Unterschied der beiden eps an den erreichten x: " + (f"Tr u^+Cu {r['eps_diff_trace']:.3e}, t x^3 s {r['eps_diff_txs']:.3e}; Tr gegen t x^3 s bei eps 1e-4: {r['J_gegen_txs']:.3e}" if r['werte'] else "keine erreichten x") + f" -> {'PASS' if d1 else 'FAIL'}")
        fm = lambda v: '-' if v is None else f'{v:.2e}'
        pl(f"       [nachträglich] rel. eps-Unterschied an |x| = {GX} ({r['eps_diff_klein'][0]} erreichte Werte): {fm(r['eps_diff_klein'][1])}")
        if 'd2_nach' in r:
            n_ = r['d2_nach']
            pl(f"       [nachträglich] (S) ab x = -{n_['x0']:g} vorwärts: " + (", ".join(f"t - T = -{a:.3g}: rel. {b:.3e} (J = {c_:.6e} / {d_:.6e})" for a, b, c_, d_ in n_['werte']) or "keine Vergleichspunkte erreicht"))
        pl("       J/((t - T) j_T) - 1 (eps 1e-4; x<0 / x>0): " + ", ".join(f"|x| = {k}: {fm(v[0])} / {fm(v[1])}" for k, v in r['grenz'].items()))
        pl(f"       Gegenlauf scipy: {r['scipy'][0]} Werte erreicht, größter rel. Unterschied zur C-Fassung {fm(r['scipy'][1])}")
        dl = r.get('d2_lauf')
        pl("   d2: (S) von t = 0,784 vorwärts" + (f" ({cod[dl['code']]}, bis t - T = {dl['t'] - T_:.3e}, {dl['schritte']:.3g} Schritte)" if dl else " (nicht gerechnet: x = -0,6 nicht erreicht)") + ": " +
           ", ".join(f"t - T = -{k}: " + ("nicht erreicht" if v is None else f"rel. {v[0]:.3e} (J = {v[1]:.10e} / {v[2]:.10e})") for k, v in r['d2'].items()) + f" -> {'PASS' if d2 else 'FAIL'}")
        pl(f"   d3: {r['d3_n_0.0001']} von 50 Punkten erreicht; größter rel. Rest (du/dt, dH/dt, dP/dt), eps 1e-4: analytisch {', '.join(f'{v:.2e}' for v in r['d3_an_0.0001'])}; Differenzenquotient {', '.join(f'{v:.2e}' for v in r['d3_num_0.0001'])} -> {'PASS' if d3 else 'FAIL'}")
        pl(f"       eps 1e-3 (Bericht, {r['d3_n_0.001']} Punkte): analytisch {', '.join(f'{v:.2e}' for v in r['d3_an_0.001'])}; Differenzenquotient {', '.join(f'{v:.2e}' for v in r['d3_num_0.001'])}")
    pl("\n-- Teil d Zusammenfassung (Schwellen der Vorab-Notiz: d1 1e-6, d2 1e-3, d3 1e-6) --")
    for var in Ms:
        for s in (-1, 0, 1):
            u = [urteil[(var, s, k)] for k in (1, 2, 3)]
            pl(f"  {var}, s = {s:+d}: d1 {sum(a[0] for a in u)}/3, d2 {sum(a[1] for a in u)}/3, d3 {sum(a[2] for a in u)}/3")
    pl("\n-- Werte für die Wolfram-Gegenprobe (Variante n3, Datensatz 1, J = Tr u^+Cu, eps = 1e-4) --")
    for r in R:
        if r['var'] == 'n3' and r['k'] == 1:
            for x, w in sorted(r['werte'].items(), key=lambda kv: float(kv[0])):
                pl(f"{name_wert(r['s'], float(x))} = {w['J4']:.15e}")
            if r['s'] == 1:
                pl("   [nachträglich] s = +1: die vorgeschriebenen x = +-0,2/0,4/0,6 werden nicht erreicht; Ersatzpaare an kleinem |x| (nicht Teil des Urteils):")
                for x, nm in ((-0.01, 'xm001'), (-0.005, 'xm0005'), (0.005, 'xp0005'), (0.01, 'xp001')):
                    if x in r['J_klein']: pl(f"sp1_nachtraeglich_J_{nm} = {r['J_klein'][x]:.15e}")
    # nachträglich
    schlecht = [(j, r) for j, r in zip(jobs, R) if not r['fehlt'] and max(r['eps_diff_trace'], r['eps_diff_txs']) >= 1e-6]
    if schlecht:
        pl(f"\n-- NACHTRÄGLICH (nicht Teil des Urteils): {len(schlecht)} Fälle, die alle x erreichen und eps-Unterschied >= 1e-6 haben; dieselbe Startvorschrift mit kleineren eps (rtol 1e-12), größter rel. Unterschied von J an x = +-0,2/0,4/0,6 --")
        with Pool(4) as pool: Z = pool.map(zusatz_eps, [j[:4] for j, _ in schlecht], chunksize=1)
        for (j, r), z in zip(schlecht, Z):
            pl(f"  {r['var']}, s = {r['s']:+d}, Datensatz {r['k']}: " + ", ".join(f"eps {k}: " + ("-" if v is None else f"{v:.2e}") for k, v in z.items()))
    pl("\n-- [NACHTRÄGLICH, nicht Teil des Urteils] J/((t - T) j_T) - 1 = t s/j_T - 1 bei sehr kleinem |x| (eps = 1e-7, aus der Variablen s, ohne Auslöschung in Tr u^+Cu) --")
    for j, r in zip(jobs, R):
        var, M, C, d = j[:4]; sy = Sys(M, C, 1 + 2*d['s']/3); xs = (1e-3, 3e-4, 1e-4, 3e-5); teile = []
        for vz in (-1, 1):
            Y, _ = loese_R(sy, d, 1e-7, vz, xs, wall=30.0)
            werte = []
            for x in xs:
                y = Y.get(round(vz*x, 12))
                werte.append('-' if y is None else f"{(T_ + (vz*x)**3)*cunpack(sy, y, 0)[2]/d['jT'] - 1:.2e}")
            teile.append(f"x {'<' if vz < 0 else '>'} 0: " + " / ".join(werte))
        pl(f"  {var}, s = {d['s']:+d}, Datensatz {d['k']}: |x| = 1e-3 / 3e-4 / 1e-4 / 3e-5;  " + ";  ".join(teile))
    D = lade(); D['d'] = R; speichere(D)
    pl(f"\nTeil d Laufzeit {time.time() - t_all:.0f} s Wanduhr")

def name_wert(s, x):
    return f"s{ {-1: 'm1', 0: '0', 1: 'p1'}[s]}_J_x{'m' if x < 0 else 'p'}{int(round(abs(x)*10)):02d}".replace(' ', '')

def teil_d_nach():
    """nachträglich (nicht Teil des Urteils): Differenzenquotient in d3 mit kleinerer Schrittweite, wo er allein die Schwelle verfehlt"""
    D = lade(); Ms = matrizen(); build_d()
    pl("\n-- [NACHTRÄGLICH, nicht Teil des Urteils] d3-Differenzenquotient mit verkleinerter Schrittweite (eps 1e-4), in den Fällen: analytischer Rest < 1e-6, Differenzenquotient >= 1e-6 --")
    for r in D['d']:
        if not (max(r['d3_an_0.0001']) < 1e-6 and max(r['d3_num_0.0001']) >= 1e-6): continue
        M, C = Ms[r['var']]; d = [d for d in daten(M, C) if d['s'] == r['s'] and d['k'] == r['k']][0]; sy = Sys(M, C, 1 + 2*r['s']/3)
        zeile = []; sol = {}
        for vz in (-1, 1):
            sol[vz], _ = loese_R(sy, d, 1e-4, vz, [abs(x) for x in D3X])
        for f in (1.0, 0.25, 0.0625):
            rest = [0.0]*3; n_ = 0
            for x in D3X:
                y = sol[1 if x > 0 else -1].get(round(float(x), 12))
                if y is None: continue
                n_ += 1
                u, H, sv, R = cunpack(sy, y, 0); soll = sy.rhs_S_teile(T_ + x**3, u, H, x**3*R); du = sy.teile(x, u, H, sv, R)[0]
                h = f*min(4e-4, 0.01/max(1.0, np.linalg.norm(du)/np.linalg.norm(u))); st = {}
                for richt in (-1, 1):
                    out, _ = crun(sy, 0, y.copy(), x, [x + richt*h, x + richt*2*h], 1e-12, 1e-14, 60.0)
                    for k in (1, 2):
                        u_, H_, s_, R_ = cunpack(sy, out[k - 1], 0); st[richt*k] = (u_, H_, (x + richt*k*h)**3*R_)
                for i in range(3):
                    num = (st[-2][i] - 8*st[-1][i] + 8*st[1][i] - st[2][i])/(12*h)/(3*x*x)
                    rest[i] = max(rest[i], float(np.linalg.norm(num - soll[i])/np.linalg.norm(soll[i])))
            zeile.append(f"h x {f:g}: " + ", ".join(f"{v:.2e}" for v in rest) + f" ({n_} Punkte)")
        pl(f"  {r['var']}, s = {r['s']:+d}, Datensatz {r['k']}: " + ";  ".join(zeile))

def teil_zusatz():
    """Gegenproben: C-Fassung gegen Python-Formeln, C-Integrator gegen k928, Wertepaare gegen Wolfram, (nachträglich) d2 bei engeren Toleranzen"""
    import re
    pl("\n################ Zusatzprüfungen ################")
    Ms = matrizen(); build_d(); rng = np.random.default_rng(1)
    pl("-- C-Fassung von (R) und (S) gegen die Python-Formeln: rel. Abweichung eines Schritts der Länge 1e-10 (Differenzenquotient) an Zufallszuständen --")
    for var, (M, C) in Ms.items():
        for s in (-1, 0, 1):
            sy = Sys(M, C, 1 + 2*s/3); d = daten(M, C)[3*(s + 1)]; u, H = d['u'], d['H']; h = 1e-10
            u2 = u + 0.1*(rng.standard_normal(u.shape) + 0j); R = herm_zufall(rng, sy.n)
            y0 = cpack(u2, H, -0.2, R); out, _ = crun(sy, 0, y0, 0.3, [0.3 + h], 1e-12, 1e-14, 10)
            a = cunpack(sy, (out[0] - y0)/h, 0); du, dH, a1, a2 = sy.teile(0.3, u2, H, -0.2, R)
            eR = max(np.linalg.norm(a[0] - du)/np.linalg.norm(du), np.linalg.norm(a[1] - dH)/np.linalg.norm(dH), abs(a[2] - a1/0.3)/abs(a1/0.3), np.linalg.norm(a[3] - a2/0.3)/np.linalg.norm(a2/0.3))
            yS = cpack(u2, H, R); out, _ = crun(sy, 1, yS, 0.9, [0.9 + h], 1e-12, 1e-16, 10)
            b = cunpack(sy, (out[0] - yS)/h, 1); soll = sy.rhs_S_teile(0.9, u2, H, R)
            eS = max(np.linalg.norm(b[i] - soll[i])/np.linalg.norm(soll[i]) for i in range(3))
            pl(f"   Variante {var}, s = {s:+d}: (R) {eR:.1e}, (S) {eS:.1e}")
    pl("-- C-Integrator aus Teil c gegen die gespeicherten Werte von k928 (s = -1 und +1, (0.5, 1), Start 37, t = 1 und 2) --")
    U, cd, m0, _ = aufbau(); init(build(), cd, m0, U)
    with open(os.path.join(RES, 'spannungstensor_lauf_h653', 'k928_daten.json')) as fh: K = json.load(fh)
    for s in (-1, 1):
        z = integriere(37, s)
        for tt in (1.0, 2.0):
            a = z['G'][int(np.argmin(abs(TG - tt))), 0]; b = K['laeufe'][f's = {s:+d}, (0.5, 1)'][37]['Jg'][int(np.argmin(abs(np.array(K['TS']) - tt)))]
            pl(f"   s = {s:+d}, t = {tt:g}: J = {a:.10e} (k929) / {b:.10e} (k928), rel. {abs(a - b)/abs(b):.1e}")
    pl("-- Werte-Vergleich Python gegen Wolfram (vergleich.json, Schwelle relativ 1e-6) --")
    with open(os.path.join(HERE, 'vergleich.json')) as fh: V = json.load(fh)
    for e in V:
        w = []
        for k in ('main', 'cross'):
            with open(OUT if k == 'main' and os.path.exists(OUT) and re.search(e[k]['pattern'], open(OUT).read()) else os.path.join(HERE, e[k]['path'])) as fh:
                w.append(float(re.search(e[k]['pattern'], fh.read()).group(1)))
        ok = abs(w[0] - w[1]) <= max(float(e['rel'])*max(map(abs, w)), float(e['abs']))
        pl(f"   {e['name']}: Python {w[0]} Wolfram {w[1]} rel. {abs(w[0] - w[1])/abs(w[1]):.2e} {'PASS' if ok else 'FAIL'}")
    pl("-- [NACHTRÄGLICH] zum FAIL s0_J_xm04: NDSolve lieferte den Wert aus der Interpolation zwischen seinen Schritten. Mit x = -0,4 als Endpunkt")
    pl(f"   (k929b_gegenprobe.wl, Block 5) gibt Wolfram 0.00030901150634279895; rel. Abstand zum Python-Wert {abs(0.00030901150634279895/3.090115062846302e-04 - 1):.1e}. Der FAIL bleibt stehen. --")
    pl("-- Lesehilfe zu den eps-Unterschieden in Teil d: Beim Start mit Y0 bei x = vz*eps ist J(u) = t x^3 s - T vz eps^3 s0, also J ~ j_T (x^3 - vz eps^3).")
    pl("   Daraus folgt der immer gleiche rel. Unterschied 7,99e-3 an |x| = 0,005 und etwa 1,25e-7 an |x| = 0,2 (eps = 1e-3 gegen 1e-4), ebenso J/((t-T) j_T) - 1 = -8e-6 an |x| = 0,005.")
    pl("   Bei q = 5/3 ist außerdem H' bei x = 0 nicht null: Der Start H(vz*eps) = H_T verschiebt H um O(eps), eine andere Lösung derselben Familie. --")
    pl("\n-- [NACHTRÄGLICH, nicht Teil des Urteils] d2 mit engeren Toleranzen (eps = 1e-7) in den zwei Fällen, in denen (S) von x = -0,6 gerechnet wurde, die Schwelle 1e-3 aber verfehlt (s = 0) --")
    wz = [float(np.cbrt(v)) for v in (1e-2, 1e-4, 1e-6)]
    for var, kk in (('n3', 1), ('n16', 3)):
        M, C = Ms[var]; d = [d for d in daten(M, C) if d['s'] == 0 and d['k'] == kk][0]; sy = Sys(M, C, 1.0)
        for rtol in (1e-12, 1e-13, 1e-14):
            Y, _ = loese_R(sy, d, 1e-7, -1, wz + [0.6], rtol=rtol, wall=120)
            u, H, sv, R = cunpack(sy, Y[-0.6], 0)
            out, res = crun(sy, 1, cpack(u.copy(), H.copy(), ((-0.6)**3*R).astype(complex)), T_ - 0.216, [T_ - v for v in (1e-2, 1e-4, 1e-6)], rtol, rtol*1e-4, 120)
            t = []
            for i, (v, x) in enumerate(zip((1e-2, 1e-4, 1e-6), wz)):
                if i >= int(res[4]): t.append(f"t-T=-{v:g}: nicht erreicht"); continue
                a = sy.J(cunpack(sy, out[i], 1)[0]); b = sy.J(cunpack(sy, Y[round(-x, 12)], 0)[0]); t.append(f"t-T=-{v:g}: rel. {abs(a - b)/abs(b):.2e}")
            pl(f"   {var}, s = 0, Datensatz {kk}, rtol {rtol:g}: " + ", ".join(t) + f" ({res[2]:.3g} Schritte)")

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == 'a':
        open(OUT, 'w').close(); pl("H654 / k929: Sperre des OP5-Sonden-Laufs mit Kompensator-Kinetik als Satz oder Gegenbeispiel"); pl(speicher()); teil_a()
    elif mode == 'c': teil_c()
    elif mode == 'c_nach': teil_c_nach()
    elif mode == 'd': teil_d()
    elif mode == 'd_nach': teil_d_nach()
    elif mode == 'zusatz': teil_zusatz()
