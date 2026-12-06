# Erkundung Punkt 20: OP5-Drei-Moden-Lauf (analysis/OP5_Triadic_Sonde_Field_Equation.md) mit dem flachen Aufbau.
# System (kappa=1, rho_vac=0): i u' = [M + C/t^3] u,  a^3 = tr(u^+ C u)/t,  u: n x 2, u^+u = I.
# Kriterien wie im OP5-Lauf: J = tr(u^+Cu) > 0, H > 0, a''/a > 0 bei t = 1/2; dann Integration.
import os, sys, itertools
import numpy as np
from scipy.integrate import solve_ivp
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'k_viertel.py')).read().split("for n in (8,16):")[0])
lines=[]
def p(*a):
    s=" ".join(str(x) for x in a); print(s); lines.append(s)

T0=0.5
def jets(M,C,u,t=T0):
    Ht=M+C/t**3
    ud=-1j*Ht@u; udd=-Ht@Ht@u
    J=np.trace(u.conj().T@C@u).real
    Jd=np.trace(ud.conj().T@C@u+u.conj().T@C@ud).real
    Jdd=np.trace(udd.conj().T@C@u+2*ud.conj().T@C@ud+u.conj().T@C@udd).real
    H=(Jd/J-1/t)/3 if J!=0 else np.nan
    acc=(Jdd/J-(Jd/J)**2+1/t**2)/3+H**2 if J!=0 else np.nan
    return J,Jd,Jdd,H,acc

def run(M,C,u,t1=6.0):
    n=M.shape[0]
    def rhs(t,y):
        U=y.reshape(n,2); return (-1j*(M+C/t**3)@U).ravel()
    ts=np.linspace(T0,t1,1101)
    sol=solve_ivp(rhs,(T0,t1),u.ravel().astype(complex),t_eval=ts,rtol=1e-10,atol=1e-12)
    J=np.array([np.trace(sol.y[:,k].reshape(n,2).conj().T@C@sol.y[:,k].reshape(n,2)).real for k in range(len(ts))])
    a3=J/ts
    pos=np.where(J<=0)[0]; tend=ts[pos[0]] if len(pos) else t1
    la=np.log(np.where(J>0,a3,np.nan))/3
    Hn=np.gradient(la,ts)
    neg=np.where((Hn<=0)&(ts<tend))[0]; texp=ts[neg[0]] if len(neg) else tend
    gram=np.max([np.abs(sol.y[:,k].reshape(n,2).conj().T@sol.y[:,k].reshape(n,2)-np.eye(2)).max() for k in range(0,len(ts),50)])
    return tend,texp,gram

def rand_u(n,rng):
    z=rng.normal(size=(n,2))+1j*rng.normal(size=(n,2)); q,_=np.linalg.qr(z); return q

# A: Original reproduzieren
sy=np.array([[0,-1j],[1j,0]])
M3=np.zeros((3,3),complex); M3[:2,:2]=sy
C3=np.diag([1,-1,0])/4
u3=np.zeros((3,2),complex); u3[:2,0]=np.array([2,-1+1j])/np.sqrt(6); u3[2,1]=1
J,Jd,Jdd,H,acc=jets(M3,C3,u3)
p(f"A Original (3 Moden, M = σ_y ⊕ 0, C = diag(1,−1,0)/4): J, J', J'' = {J:.6f}, {Jd:.6f}, {Jdd:.6f}; H = {H:.6f}, a''/a = {acc:.6f}  (Soll 1/12, 1/3, 1; 2/3, 4/9)")
tend,texp,g=run(M3,C3,u3); p(f"  Integration: J > 0 bis t = {tend:.3f}, H > 0 bis t = {texp:.3f}, Gram-Abweichung {g:.1e}")
p("  Hinweis: σ_y = i·J mit J = [[0,−1],[1,0]] = Vierteldrehung (Punkt 18: L(e8) = X ⊗ J); C mit Einträgen +1, −1, 0 = ternäre Zeitmatrix (Punkt 15).")

# B: 7D, M = i (n ×), Kreuzprodukt aus Punkt 19
C8=cd_mult(8); E8=np.eye(8)
phi=np.array([[C8(E8[i],E8[j]) for j in range(8)] for i in range(8)])[1:,1:,1:]
def crossM(nv): return np.einsum('i,jik->kj',nv,phi)   # (n×v)_k = Σ n_i v_j φ_ijk  -> Matrix K[k,j]
K7=crossM(np.eye(7)[6]); M7=1j*K7
p("B 7D: M = i·(e7 ×), Eigenwerte", np.round(np.linalg.eigvalsh(M7),6).tolist(), " (drei Vierteldrehungen auf den Fano-Geraden durch e7, Nullmode e7)")
# natürliche Wahl: Ebenen der Geraden durch e7: (1,6),(2,5),(3,4); +1 auf erster, −1 auf zweiter, 0 auf e7
pairs=[(0,5),(1,4),(2,3)]
tau=np.zeros(7); 
for a,b in pairs: tau[a]=1; tau[b]=-1
C7=np.diag(tau)/4
# Original eingebettet in Ebene (1,6) mit passender Orientierung
for (a,b) in pairs:
    s=K7[b,a]  # Vorzeichen der Drehung a->b
    u=np.zeros((7,2),complex); v=np.array([2,-1+1j])/np.sqrt(6)
    u[a,0]=v[0]; u[b,0]=v[1]*(1 if s>0 else -1)*(1) ; u[6,1]=1
    # Orientierung prüfen: M auf Ebene gleich σ_y?
    blk=M7[np.ix_([a,b],[a,b])]
    if not np.allclose(blk,sy): u[b,0]=np.conj(v[1]) if False else u[b,0]
    J,Jd,Jdd,H,acc=jets(M7,C7,u)
    p(f"  Ebene (e{a+1}, e{b+1}), Block von M = {np.round(blk,3).tolist()}: J = {J:.4f}, H = {H:.4f}, a''/a = {acc:.4f}")
# Zufallssuche über Anfangsdaten und alle ternären τ (3^7)
rng=np.random.default_rng(7)
def scan(M,taus,nsamp,rng):
    best=[];ok=0;tot=0;okt=0
    for tau in taus:
        C=np.diag(tau)/4; hit=False
        for _ in range(nsamp):
            u=rand_u(M.shape[0],rng); J,Jd,Jdd,H,acc=jets(M,C,u); tot+=1
            if J>1e-9 and H>0 and acc>0: ok+=1; hit=True
        okt+=hit
    return ok,tot,okt
taus7=[np.array(t) for t in itertools.product([1,-1,0],repeat=7)]
ok,tot,okt=scan(M7,taus7,40,rng)
p(f"  Zufallssuche 3^7 = {len(taus7)} ternäre Zeitmatrizen × 40 Anfangsdaten: Anteil mit J, H, a''/a > 0: {ok/tot:.3f}; ternäre τ mit mindestens einem Treffer: {okt}/{len(taus7)}")
# nur Nullmode / nur zwei Vorzeichen
tau_nat=tau.copy()
for name,tt in [("τ = (+,+,+,−,−,−,0) (Geraden durch e7)",tau_nat),("τ ohne Null (+,+,+,−,−,−,+)",np.array([1,1,1,-1,-1,-1,1])),("τ = 0 überall",np.zeros(7))]:
    ok,tot,_=scan(M7,[tt],2000,rng); p(f"  {name}: Trefferquote {ok/tot:.3f}")
# generische Richtung n (G2-Bild)
nv=rng.normal(size=7); nv/=np.linalg.norm(nv); Mn=1j*crossM(nv)
ok,tot,_=scan(Mn,[tau_nat],2000,rng)
p(f"  M = i(n ×), n zufällig: Eigenwerte {np.round(np.linalg.eigvalsh(Mn),4).tolist()}, Trefferquote mit τ der Geraden durch e7: {ok/tot:.3f}")

# C: 16 Sonden / Sedenionen
S=cd_mult(16); E16=np.eye(16)
def Lmat(x): return np.array([S(x,E16[j]) for j in range(16)]).T
for name,x in [("x = e8 (Kern-Vierteldrehung, Bahnpartner e_k ↔ e_{k+8})",E16[8]),
               ("x = (e1 + e10)/√2 (Nullteiler, Assessor)",(E16[1]+E16[10])/np.sqrt(2)),
               ("x = e1",E16[1])]:
    L=Lmat(x); Ms=1j*L
    ev=np.round(np.linalg.eigvalsh(Ms),4)
    # Zeitmatrix: Paar (e_k,e_{k+8}) bekommt (+1,−1), Kernpaar (e0,e8) 0
    tau16=np.array([0]+[1]*7+[0]+[-1]*7)
    ok,tot,_=scan(Ms,[tau16],2000,rng)
    p(f"C 16D, M = i·L({name}): antisym. L: {np.allclose(L,-L.T)}, Eigenwerte {sorted(set(ev.tolist()))}, Nullmoden {int(np.sum(np.abs(ev)<1e-9))}; τ = Paare (+,−), Kern 0: Trefferquote {ok/tot:.3f}")
    # explizites Beispiel integrieren
    for _ in range(4000):
        u=rand_u(16,rng); J,Jd,Jdd,H,acc=jets(Ms,np.diag(tau16)/4,u)
        if J>1e-9 and H>0 and acc>0:
            tend,texp,g=run(Ms,np.diag(tau16)/4,u)
            p(f"   Beispiel: J = {J:.4f}, H = {H:.4f}, a''/a = {acc:.4f}; Integration: J > 0 bis t = {tend:.3f}, H > 0 bis t = {texp:.3f}, Gram {g:.1e}")
            break
# B-Beispiel integrieren
for _ in range(4000):
    u=rand_u(7,rng); J,Jd,Jdd,H,acc=jets(M7,C7,u)
    if J>1e-9 and H>0 and acc>0:
        tend,texp,g=run(M7,C7,u)
        p(f"B Beispiel 7D integriert: J = {J:.4f}, H = {H:.4f}, a''/a = {acc:.4f}; J > 0 bis t = {tend:.3f}, H > 0 bis t = {texp:.3f}, Gram {g:.1e}")
        break
# Zwei-Sonden-Ausschluss: ohne Nullmode und n = 2
ok,tot,_=scan(sy,[np.array([1,-1])],4000,rng)
p(f"Kontrolle 2 Moden (M = σ_y, C = σ_z/4, ohne Nullmode): Trefferquote der Ableitungs-Kriterien {ok/tot:.3f} (u ist 2×2 unitär ⇒ J = tr C = 0, also X⁰ = 0: Zwei-Sonden-Ausschluss)")
open(os.path.join(OUT,'k_op5_lauf_out.txt'),'w').write("\n".join(lines)+"\n")
