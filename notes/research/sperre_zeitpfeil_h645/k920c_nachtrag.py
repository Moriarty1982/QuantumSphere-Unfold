# Nachtrag zu k920, Teil c: dieselbe Gleichung in der Variablen θ, DOP853 als C-Code (Koeffizienten aus scipy),
# weil die Python-Fassung für λ J ~ 2e-5 etwa 1e7 Einheiten in θ braucht. Kein Boden im Nenner (kein Nenner mit J).
#   du/dθ = -i C u + (λ J / (t √15)) S u ,   dt/dθ = λ J / t ,   J = Tr u†C u ,  M0 = i S/√15
# Aufruf: OMP_NUM_THREADS=1 python k920c_nachtrag.py [Prozesse]   (nach k920; liest k920_daten.json, schreibt k920c_out.txt)
import os, sys, json, ctypes, tempfile, subprocess, numpy as np
from multiprocessing import Pool
from scipy.integrate._ivp import dop853_coefficients as co

_me = os.path.abspath(__file__); HERE = os.path.dirname(_me)
_erk = os.path.join(os.path.dirname(HERE), 'erkundung_flache_frames_sonden_2026_12_06')
_base = os.path.join(_erk, 'rueckwirkung_a3', 'k_rueckwirkung.py')
_src = open(_base).read().rsplit('if __name__=="__main__":', 1)[0]
_me920c, _here920c = _me, HERE
__file__ = _base; exec(_src); __file__ = _me920c; HERE = _here920c
lines.clear()

CSRC = r'''
#include <math.h>
#include <string.h>
#include <time.h>
#define N 65   /* 32 komplexe u (Re, Im) und t */
static double S[16][16], cd[16], A[12][12], B[12], E3[13], E5[13], lam;
static double now(void){struct timespec t; clock_gettime(CLOCK_MONOTONIC,&t); return t.tv_sec+1e-9*t.tv_nsec;}
void setup(const double*s,const double*c,const double*a,const double*b,const double*e3,const double*e5){
  for(int i=0;i<16;i++){cd[i]=c[i];for(int j=0;j<16;j++)S[i][j]=s[16*i+j]/sqrt(15.0);}
  memcpy(A,a,sizeof A);memcpy(B,b,sizeof B);memcpy(E3,e3,sizeof E3);memcpy(E5,e5,sizeof E5);}
/* Layout: y[4*i+0..3] = Re u_i1, Im u_i1, Re u_i2, Im u_i2 ; y[64] = t */
static double Jof(const double*y){double J=0;for(int i=0;i<16;i++){const double*u=y+4*i;J+=cd[i]*(u[0]*u[0]+u[1]*u[1]+u[2]*u[2]+u[3]*u[3]);}return J;}
static void rhs(const double*y,double*f){
  double J=Jof(y), w=lam*fabs(J)/y[64];
  for(int i=0;i<16;i++){
    double s0=0,s1=0,s2=0,s3=0;
    for(int j=0;j<16;j++){double a=S[i][j];const double*u=y+4*j;s0+=a*u[0];s1+=a*u[1];s2+=a*u[2];s3+=a*u[3];}
    const double*u=y+4*i; double c=cd[i];
    f[4*i]=c*u[1]+w*s0; f[4*i+1]=-c*u[0]+w*s1; f[4*i+2]=c*u[3]+w*s2; f[4*i+3]=-c*u[2]+w*s3;}
  f[64]=w;}
static double K[13][N];
static void rk(const double*y,const double*f0,double h,double*ynew,double*fnew){
  double tmp[N]; memcpy(K[0],f0,sizeof(double)*N);
  for(int s=1;s<12;s++){for(int n=0;n<N;n++)tmp[n]=0;
    for(int r=0;r<s;r++){double a=A[s][r];if(a!=0)for(int n=0;n<N;n++)tmp[n]+=a*K[r][n];}
    for(int n=0;n<N;n++)tmp[n]=y[n]+h*tmp[n]; rhs(tmp,K[s]);}
  for(int n=0;n<N;n++)tmp[n]=0;
  for(int r=0;r<12;r++){double b=B[r];if(b!=0)for(int n=0;n<N;n++)tmp[n]+=b*K[r][n];}
  for(int n=0;n<N;n++)ynew[n]=y[n]+h*tmp[n];
  rhs(ynew,fnew); memcpy(K[12],fnew,sizeof(double)*N);}
/* J'_t = i Tr u†[M0,C]u ; Vorzeichen gleich dJ/dθ = Σ 2 c Re(conj u * du/dθ) */
static double dJ(const double*y,const double*f){double d=0;for(int i=0;i<16;i++){for(int k=0;k<4;k++)d+=2*cd[i]*y[4*i+k]*f[4*i+k];}return d;}
/* out: hit, abort, Jmin, t(Jmin), t_end, J_end, Schritte, Sekunden, Normdrift, theta_end */
void run(const double*u0,double lam_,double thr,double t0,double tend,double rtol,double atol,double wall,double*out){
  lam=lam_; double y[N],f[N],yn[N],fn[N],ym[N],fm[N]; memcpy(y,u0,sizeof(double)*64); y[64]=t0;
  double n0=0;for(int n=0;n<64;n++)n0+=y[n]*y[n];
  double start=now(), h=1e-3, th=0, Jmin=Jof(y), tmin=t0; long steps=0; int hit=0, abrt=0; rhs(y,f);
  while(1){
    rk(y,f,h,yn,fn); double e5=0,e3=0;
    for(int n=0;n<N;n++){double a=0,b=0;for(int r=0;r<13;r++){a+=E5[r]*K[r][n];b+=E3[r]*K[r][n];}
      double sc=atol+rtol*fmax(fabs(y[n]),fabs(yn[n])); a/=sc;b/=sc;e5+=a*a;e3+=b*b;}
    double err=(e5==0&&e3==0)?0:fabs(h)*e5/sqrt((e5+0.01*e3)*N);
    if(err>=1){h*=fmax(0.2,0.9*pow(err,-0.125));continue;}
    double hu=h; double hn=h*(err==0?10:fmin(10,0.9*pow(err,-0.125)));
    int done=0;
    if(yn[64]>=tend){double a=0,b=hu;for(int k=0;k<50;k++){double m=0.5*(a+b);rk(y,f,m,ym,fm);if(ym[64]<tend)a=m;else b=m;}
      hu=b;rk(y,f,hu,yn,fn);done=1;}
    if(dJ(y,f)<0&&dJ(yn,fn)>=0){double a=0,b=hu;for(int k=0;k<40;k++){double m=0.5*(a+b);rk(y,f,m,ym,fm);if(dJ(ym,fm)<0)a=m;else b=m;}
      rk(y,f,b,ym,fm);double J=Jof(ym);if(J<Jmin){Jmin=J;tmin=ym[64];}
      if(J<=thr){hu=b;memcpy(yn,ym,sizeof ym);memcpy(fn,fm,sizeof fm);}}
    double J=Jof(yn); if(J<Jmin){Jmin=J;tmin=yn[64];}
    memcpy(y,yn,sizeof y);memcpy(f,fn,sizeof f);th+=hu;h=hn;steps++;
    if(J<=thr){hit=1;break;} if(done)break;
    if((steps&1023)==0&&now()-start>wall){abrt=1;break;}
  }
  double n1=0;for(int n=0;n<64;n++)n1+=y[n]*y[n];
  out[0]=hit;out[1]=abrt;out[2]=Jmin;out[3]=tmin;out[4]=y[64];out[5]=Jof(y);out[6]=(double)steps;out[7]=now()-start;out[8]=fabs(sqrt(n1)-sqrt(n0));out[9]=th;
}
'''
_d = tempfile.mkdtemp(); open(os.path.join(_d, 'k.c'), 'w').write(CSRC)
subprocess.check_call(['gcc', '-O3', '-march=native', '-shared', '-fPIC', os.path.join(_d, 'k.c'), '-o', os.path.join(_d, 'k.so'), '-lm'])
LIB = ctypes.CDLL(os.path.join(_d, 'k.so'))
cd = np.rint(4 * np.diag(Cp).real) / 4.0
Sint = np.rint((M0 / 1j).real * np.sqrt(15))
def P(a): return np.ascontiguousarray(a, dtype=float).ctypes.data_as(ctypes.POINTER(ctypes.c_double))
_keep = [np.ascontiguousarray(a, dtype=float) for a in (Sint, cd, co.A[:12, :12], co.B[:12], co.E3[:13], co.E5[:13])]
LIB.setup(*[a.ctypes.data_as(ctypes.POINTER(ctypes.c_double)) for a in _keep])
def run(u0, lam, thr, tend, rtol, wall):
    y = np.empty(64); v = u0.ravel(); y[0::2] = v.real; y[1::2] = v.imag
    out = np.zeros(10); d = ctypes.c_double
    LIB.run(y.ctypes.data_as(ctypes.POINTER(d)), d(lam), d(thr), d(T0_), d(tend), d(rtol), d(rtol * 1e-3), d(wall), out.ctypes.data_as(ctypes.POINTER(d)))
    return dict(hit=bool(out[0]), abort=bool(out[1]), Jmin=out[2], tmin=out[3], tfin=out[4], Jfin=out[5], steps=int(out[6]), sec=out[7], nrm=out[8], theta=out[9])
def job(a): return run(*a)

if __name__ == "__main__":
    OUT = []
    def pl(s):
        OUT.append(s); print(s, flush=True); open(os.path.join(HERE, 'k920c_out.txt'), 'w').write("\n".join(OUT) + "\n")
    D = json.load(open(os.path.join(HERE, 'k920_daten.json')))
    lam = D['c_suche']['lam']; hits = D['c_suche']['hits']
    U5 = hitsC(538, Cp)
    pl("H645 / k920c: Nachtrag zu Teil c, DOP853 in θ als C-Code, Ereignis J = 1e-10, bis t = 32, Grenze 1800 s je Lauf")
    pl(f"gemeinsames λ = {lam:.10g}, Indizes {hits}")
    for i in hits:
        r = run(U5[i], lam, 1e-10, 1.0, 1e-9, 600)
        pl(f"Abgleich Index {i} bei t = 1 (rtol 1e-9): J = {r['Jfin']:.12e}, min J = {r['Jmin']:.12e}")
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    tols = (1e-9, 1e-7, 1e-11)
    res = {}
    with Pool(n) as pool:
        args = [(U5[i], lam, 1e-10, 32.0, tol, 1800) for tol in tols for i in hits]
        for (tol, i), r in zip([(t, i) for t in tols for i in hits], pool.imap(job, args)):
            res[f"{i}/{tol:g}"] = r
            pl(f"Index {i}, rtol {tol:g}: 1e-10 erreicht: {'ja' if r['hit'] else 'nein'}; min J = {r['Jmin']:.10e} bei t = {r['tmin']:.6f}; Ende t = {r['tfin']:.4f}, J = {r['Jfin']:.10e}; θ_Ende = {r['theta']:.4e}; Abbruch: {'ja' if r['abort'] else 'nein'}; {r['sec']:.1f} s, {r['steps']} Schritte, |Norm-Drift| {r['nrm']:.2e}")
    for k, i in enumerate(hits):
        r = res[f"{i}/1e-09"]
        pl(f"c (Nachtrag, rtol 1e-9): Lauf {k+1}: " + ("erreicht" if r['hit'] else ("unentschieden" if r['abort'] else "umgekehrt")))
    json.dump(res, open(os.path.join(HERE, 'k920c_daten.json'), 'w'), indent=1)
