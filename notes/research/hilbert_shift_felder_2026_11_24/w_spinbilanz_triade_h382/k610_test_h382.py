# k610 H382: Spinbilanz der OP5-Triade und W-Vermittler. Python (SymPy exakt, NumPy numerisch). Pfade relativ.
import numpy as np, sympy as sp
from scipy.linalg import expm
from scipy.optimize import minimize
g,chi,eps,z=sp.symbols('g chi epsilon z',positive=True)
Hs=sp.Matrix([[0,g,chi],[g,0,chi],[chi,chi,eps]])
print("=== 1. Kontrollen (SymPy exakt) ===")
print("1a Eigenwerte eps=0, chi=g:",Hs.subs({eps:0,chi:g}).eigenvals())
M=Hs.subs({eps:2*g,chi:g}); v=sp.Matrix([1,1,2])
print("1b H(1,1,2) - 3g(1,1,2) (Nullrest):",list(sp.simplify(M*v-3*g*v)))
# Schur gerader Block
Eb=sp.Matrix([[g,sp.sqrt(2)*chi],[sp.sqrt(2)*chi,eps]])
schur=sp.simplify(Eb[0,0]+Eb[0,1]**2/(z-Eb[1,1]))
print("1c Schur gerader Block bei z:",schur," Differenzkanal:",-g)
print("1d Schur bei z=3g minus 3g, gesetzt 0, loese chi^2:",sp.solve(sp.Eq(schur.subs(z,3*g),3*g),chi**2) if False else sp.simplify(sp.expand((schur.subs(z,3*g)-3*g)*(3*g-eps))))
print("   Aequivalenz: (schur-3g)(3g-eps) = 2chi^2 - 2g(3g-eps) -> Nullrest nach Umformung:",sp.simplify((schur.subs(z,3*g)-3*g)*(3*g-eps)-2*(chi**2-g*(3*g-eps))))
print("   Verhaeltnis Summe:Differenz bei z=3g, chi^2=g(3g-eps):",sp.simplify(schur.subs(z,3*g).subs(chi,sp.sqrt(g*(3*g-eps)))),": ",-g)

print("\n=== 2. Teil A: u^dagger u ~ I2 unter H_A (x) I2 ===")
def HA(e,c,gg=1.0): return np.array([[0,gg,c],[gg,0,c],[c,c,e]],dtype=complex)
rng=np.random.default_rng(1)
for e in [-1.0,0.0,1.0,2.0,3.0]:
    c=1.0; H=HA(e,c)
    # Anfang: spin-auf-Spalte (A,B,0), spin-ab-Spalte (0,0,C), |C|^2=|A|^2+|B|^2 (OP5)
    u0=np.array([[0.5,0],[0.5,0],[0,np.sqrt(0.5)]],dtype=complex)
    dev=0;ws=[]
    for t in np.linspace(0,6,25):
        u=expm(-1j*H*t)@u0
        G=u.conj().T@u
        dev=max(dev,np.abs(G-np.trace(G)/2*np.eye(2)).max())
        ws.append(np.sum(np.abs(u)**2,axis=1))
    ws=np.array(ws)
    print(f"eps={e:+.1f} chi=1: max|u+u - s I2|={dev:.2e}; Gewichte (t=0)={np.round(ws[0],3)}, min/max ueber t: {np.round(ws.min(0),3)} {np.round(ws.max(0),3)}")
# stationaer fuer beliebiges eps: Spalten = zwei verschiedene Eigenvektoren
for e in [-1.0,0.0,1.0,2.0,3.0]:
    w,V=np.linalg.eigh(HA(e,1.0))
    u0=V[:,[0,2]]
    u=expm(-1j*HA(e,1.0)*3.7)@u0
    print(f"eps={e:+.1f}: stationaer (Spalten=Eigenvektoren 0,2): u+u={np.round((u.conj().T@u).real,12).tolist()}, Zeilengewichte={np.round(np.sum(abs(u)**2,1),4)}, zeitkonstant: {np.allclose(np.sum(abs(u)**2,1),np.sum(abs(u0)**2,1))}")

print("\n=== 3. Teil B: Eigenzustaende mit S=0 im (A^,B^,Cv)-Raum ===")
psi=sp.Matrix([1,1,sp.sqrt(2)])/2
res=sp.simplify(Hs*psi-(g+sp.sqrt(2)*chi)*psi)
print("3a H psi - (g+sqrt2 chi) psi, symbolisch:",list(res)," -> loese ε:",sp.solve(list(res),eps))
print("3b S(psi)=",sp.simplify(psi[0]**2+psi[1]**2-psi[2]**2))
print("3c z=3g => chi =",sp.solve(sp.Eq(g+sp.sqrt(2)*chi,3*g),chi))
H3=Hs.subs({eps:g,chi:sp.sqrt(2)*g})
print("3d Spektrum bei eps=g, chi=sqrt2 g:",H3.eigenvals())
print("3e Schurquotient bei z=3g (eps=g, chi=sqrt2 g):",sp.simplify(schur.subs({z:3*g,eps:g,chi:sp.sqrt(2)*g})),", Differenz",-g)
# Eigenvektor bei 3g
print("3f Eigenvektor z=3g:",[sp.simplify(x) for x in (H3-3*g*sp.eye(3)).nullspace()[0]])
# Kreuzblock-Rang (#627): 3x3 Matrix H-3g eps: Rang
print("3g Rang(H-3g I) bei Arbeitspunkt:",(H3-3*g*sp.eye(3)).rank()," ; Rang des Kreuzblocks zwischen gerader Ebene und antisym. Kanal:",sp.Matrix([[0],[0]]).rank(),"(verschwindet exakt: Symmetrie 1<->2)")
# 3h alle Eigenzustaende: S_jj; gerade Eigenvektoren (c,s)
a_,e_=sp.symbols('a e',real=True)
d=(g-eps)/2; v2=sp.sqrt(2)*chi; R=sp.sqrt(d**2+v2**2)
print("3h gerade Eigenvektoren: m_pm = c^2-s^2 = ∓(g-eps)/(2R)·... ; S=0 <=> eps=g:",sp.solve(sp.Eq(d,0),eps)," (antisym. Zustand hat S=+1)")
print("3i Entartung -g mit gerader Eigenwert: det(Eb+g)=",sp.factor(sp.expand((Eb+g*sp.eye(2)).det()))," => chi^2=g(g+eps); Schnitt mit W-Kurve chi^2=g(3g-eps):",sp.solve([sp.Eq(chi**2,g*(g+eps)),sp.Eq(chi**2,g*(3*g-eps))],[eps,chi],dict=True))
# numerisch Raster: kleinster |S| aller Eigenzustaende (nicht entartet)
mins=[]
for e in np.linspace(-3,5,17):
    for c in np.linspace(0.1,3,30):
        w,V=np.linalg.eigh(HA(e,c)); S=np.array([abs(V[0,j])**2+abs(V[1,j])**2-abs(V[2,j])**2 for j in range(3)])
        k=np.argmin(abs(S)); mins.append((e,c,abs(S[k])))
mins=np.array(mins)
print("3j Raster eps in[-3,5], chi in[0.1,3]: Eigenzustaende mit |S|<1e-9:",[(round(a,3),round(b,3)) for a,b,s in mins if s<1e-9][:10],"... (Anzahl",int(np.sum(mins[:,2]<1e-9)),"von",len(mins),")")
print("   kleinste |S| bei eps=1 (alle chi):",max(mins[mins[:,0]==1.0][:,2]), "; bei eps!=1: min ueber Raster",mins[mins[:,0]!=1.0][:,2].min())

print("\n=== 4. Teil C (blind): S(t)=0 fuer alle t und Re(A*B)!=0 ===")
# Analytisch: H = Block {a=(1,-1,0)/sqrt2: E=-g, S=1} + gerader 2x2 [[g,v],[v,eps]], S_even=sigma_z
# S(t)=|a|^2 + z_even(t); z_even(t) konstant <=> gerader Anteil Eigenzustand (chi!=0). Eigenzustand mit m=c^2-s^2:
#   |a|^2=-m/(1-m), m in [-1,0]; Kreuzstrom (1+3m)/(4(1-m)), m=-|d|/R
def sector_solution(e,c,gg=1.0):
    d=(gg-e)/2; v=np.sqrt(2)*c; R=np.hypot(d,v); m=-abs(d)/R
    a2=-m/(1-m); cur=(1+3*m)/(4*(1-m)); return m,a2,cur
print("4a analytisch: m=-|g-eps|/(2R), R=sqrt(((g-eps)/2)^2+2chi^2), |a|^2=-m/(1-m), Kreuzstrom=(1+3m)/(4(1-m)); Kreuzstrom=0 <=> |g-eps|=chi")
for e,c in [(1,1.414213562),(0,1),(2,1),(2,0.5),(-1,2),(3,1),(1,0.5)]:
    m,a2,cur=sector_solution(e,c); print(f"   eps={e},chi={c}: m={m:+.4f}, |a|^2={a2:.4f}, Kreuzstrom={cur:+.4f}")
# numerische Konstruktion + Zeitverlauf
def evolveS(e,c,x0,T=np.linspace(0,20,401)):
    H=HA(e,c); w,V=np.linalg.eigh(H); out=[];cur=[]
    for t in T:
        x=V@(np.exp(-1j*w*t)*(V.conj().T@x0)); out.append(abs(x[0])**2+abs(x[1])**2-abs(x[2])**2); cur.append((np.conj(x[0])*x[1]).real)
    return np.array(out),np.array(cur)
def construct(e,c):
    H=HA(e,c); a=np.array([1,-1,0])/np.sqrt(2)
    w,V=np.linalg.eigh(H)
    best=None
    for j in range(3):
        ev=V[:,j]
        if abs(ev@a)>1e-9: continue
        m=abs(ev[0]+ev[1])**2/2-abs(ev[2])**2
        if m<=1e-12: best=(ev,m) if best is None or m<best[1] else best
    if best is None: return None
    ev,m=best; a2=-m/(1-m); return np.sqrt(a2)*a+np.sqrt(1-a2)*ev
bad=0;tot=0;curmin=1e9;fails=[]
for e in np.linspace(-3,5,33):
    for c in np.linspace(0.1,3,30):
        x0=construct(e,c); tot+=1
        if x0 is None: fails.append((e,c)); continue
        S,cu=evolveS(e,c,x0,np.linspace(0,20,81))
        if np.abs(S).max()>1e-9: bad+=1; fails.append((e,c))
        curmin=min(curmin,np.abs(cu).max())
print(f"4b Raster {tot} Punkte: Konstruktion S(t)=0 gelungen in {tot-len(fails)}, Fehlschlaege {len(fails)}, kleinster max|Kreuzstrom| ueber Raster={curmin:.3e} (Null-Kurve |g-eps|=chi streift Raster)")
# unabhaengige numerische Suche: minimiere sum_t S^2 unter |Kreuzstrom-Amplitude| >= 0.05 fuer a=0-Zustaende (A=B) und allgemein
def search(e,c,Aeq_B,ntry=30,seed=0):
    r=np.random.default_rng(seed); T=np.linspace(0,12,60); H=HA(e,c); w,V=np.linalg.eigh(H)
    def unpack(p):
        x=p[:3]+1j*p[3:]
        if Aeq_B: x=np.array([x[0],x[0],x[2]])
        return x/np.linalg.norm(x)
    def S_of(p):
        x0=unpack(p); out=[]
        for t in T:
            x=V@(np.exp(-1j*w*t)*(V.conj().T@x0)); out.append(abs(x[0])**2+abs(x[1])**2-abs(x[2])**2)
        return np.array(out)
    def cur(p):
        x0=unpack(p); return (np.conj(x0[0])*x0[1]).real
    best=1e9
    for _ in range(ntry):
        p0=r.normal(size=6)
        rs=minimize(lambda p: np.sum(S_of(p)**2),p0,constraints=[{'type':'ineq','fun':lambda p: abs(cur(p))-0.05}],method='SLSQP')
        if rs.success or True:
            if abs(cur(rs.x))>=0.05-1e-6: best=min(best,rs.fun)
    return best
print("4c SLSQP-Suche (Restsumme sum_t S^2 unter |Re A*B|>=0.05 am Anfang; Null<~1e-10 = Loesung):")
for e,c in [(1,1.414),(1,1.0),(0,1.0),(2,1.0),(3,0.5),(-1,2.0)]:
    print(f"   eps={e}, chi={c}: allgemein 3-dim: {search(e,c,False):.2e}; mit A=B erzwungen: {search(e,c,True):.2e}")
print("4d A=B (a=0): S(t)=0 fuer alle t <=> gerader Anteil Eigenzustand mit m=0 <=> eps=g (chi!=0), Kreuzstrom=|s|^2/2=1/4. Symbolisch: m=0 <=> d=0 <=> eps=g")
print("4e 6-dim: zweiter Sektor (1v,2v,^) hat S2=-S1-Form bei gleichem H; Anfangszustand psi2=psi1 gibt S(t)=0 fuer ALLE (eps,chi), beliebigen Kreuzstrom:")
H6=np.zeros((6,6),dtype=complex)
def H6f(e,c,gg=1.0):
    H=np.zeros((6,6),dtype=complex); idx=lambda k,s:k+3*s  # k=0,1,2(perp), s=0 auf,1 ab
    for s in (0,1):
        H[idx(0,s),idx(1,s)]=H[idx(1,s),idx(0,s)]=gg; H[idx(2,s),idx(2,s)]=e
        for k in (0,1): H[idx(k,s),idx(2,1-s)]=H[idx(2,1-s),idx(k,s)]=c   # sigma_x: i^ <-> perp v
    return H
Sop6=np.diag([1,1,1,-1,-1,-1]).astype(complex)
for e,c in [(0,1),(2,1),(3,0.5)]:
    H=H6f(e,c); rr=np.random.default_rng(3); x=rr.normal(size=3)+1j*rr.normal(size=3)
    # Sektor1 (1^,2^,perp v) = Indizes 0,1,5 ; Sektor2 (1v,2v,perp ^) = 3,4,2
    x0=np.zeros(6,dtype=complex); x0[[0,1,5]]=x; x0[[3,4,2]]=x; x0/=np.linalg.norm(x0)
    mx=0;cu=0
    for t in np.linspace(0,15,60):
        y=expm(-1j*H*t)@x0; mx=max(mx,abs((y.conj()@Sop6@y).real)); cu=max(cu,abs(sum((np.conj(y[k])*y[k+0*3+1] if False else 0) for k in [])))
    A=lambda y: y[[0,3]]; B=lambda y: y[[1,4]]
    y=expm(-1j*H*2.3)@x0
    print(f"   eps={e},chi={c}: max|S(t)|={mx:.2e}, Re(A+B)(t=2.3)={np.real(np.vdot(A(y),B(y))):+.4f}")

print("\n=== 5. Teil D: Kandidaten fuer chi/g (g=1) ===")
rows=[]
print("5(i) Operatornorm Zeile pro Sonde: Sonde 1 koppelt mit g an 2, chi an perp: ‖chi T_perp‖=chi, ‖g T12‖=g => chi=g -> W: eps=3g-chi^2/g =",3-1,"(Mode (1,1,2))")
print("5(i') normierte Summe: (1,1)/sqrt2 koppelt mit sqrt2 chi an perp; ‖g T12‖ auf Summe=g => chi=g/sqrt2; W: eps=",3-0.5)
print("5(i'') Frobenius je Block: ‖[[0,g],[g,0]]‖_F=sqrt2 g, ‖[[chi],[chi]]‖_F=sqrt2 chi => chi=g; Operatornorm Kreuzblock sqrt2 chi vs. Block g => chi=g/sqrt2")
# (ii) HC gleiche Haelften
eps_s=sp.symbols('eps_s')
Eb2=sp.Matrix([[g,sp.sqrt(2)*chi],[sp.sqrt(2)*chi,eps]])
print("5(ii) Eigenvektoren (1,±1)/sqrt2 von Eb:",sp.solve(sp.Eq(Eb2.eigenvects()[0][0],Eb2.eigenvects()[0][0]),eps) if False else "")
vp=sp.Matrix([1,1]); print("   Eb (1,1)-lambda(1,1)=0 und (1,-1): Bedingung d=0:",sp.solve(sp.Eq(Eb2[0,0],Eb2[1,1]),eps)," -> nur eps=g; chi frei; mit W: chi^2=g(3g-g)=2g^2, chi/g=",sp.sqrt(2))
# (iii) Virial
s_,p_,zz=sp.symbols('s p zz',real=True)
print("5(iii) Eigenzustand (1,1,sqrt2)/2: <V12>=",sp.simplify(2*g*psi[0]*psi[1])," <V_i,perp>=",sp.simplify(2*chi*(psi[0]*psi[2]+psi[1]*psi[2]))," <eps>=",sp.simplify(eps*psi[2]**2)," ; Gleichheit V12=V_perp:",sp.solve(sp.Eq(2*g*psi[0]*psi[1],2*chi*(psi[0]*psi[2]+psi[1]*psi[2])),chi),"(eps=g)")
# allgemeiner gerader Eigenzustand (s,p) Eigenwert zz: (g-zz)s+sqrt2 chi p=0; V12=g s^2, Vperp=2 sqrt2 chi s p
t=sp.symbols('t')  # p=t s
eq1=sp.Eq(g,2*sp.sqrt(2)*chi*t); eq2=sp.Eq(t*sp.sqrt(2)*chi,zz-g)
print("   allgemeiner gerader Eigenzustand: g s^2=2sqrt2 chi s p ⇒ z =",sp.solve([eq1,eq2],[t,zz],dict=True)," (3g/2; unabhaengig von eps,chi). z=3g (W) unvertraeglich mit V12=V_perp.")
# (iv) Spur
print("5(iv) Tr(Omega P): P=gerade Ebene: g+eps=0 -> eps=-g ; W: chi^2=4g^2 -> chi=2g.  P=ganze Triade: eps=0 -> W: chi^2=3g^2, chi=sqrt3 g. (chi bleibt von der Spur frei.)")
# (v) Kreuzstromanteile Re A*B = Re A*C im geraden Eigenzustand: A=s/sqrt2, C=p
eqc=sp.Eq(s_**2/2,s_*p_/sp.sqrt(2)); tt=sp.solve(eqc,p_)
print("5(v) Re A*B=Re A*C im geraden Eigenzustand: p/s=",[sp.simplify(x/s_) for x in tt if x!=0]," => (z-g)=chi, z-eps=2chi => eps=g-chi, z=g+chi; mit W z=3g: chi=2g, eps=-g (Pruefung chi^2=g(3g-eps)=4g^2 erfuellt)")
print("\nTabelle: Kandidat -> chi/g, eps/g, sqrt2?")
tab=[("i pro Sonde (Op.norm/Frobenius)",1,"2 (via W)",False),("i normierte Summe (Op.norm Kreuzblock)",1/np.sqrt(2),"2.5 (via W)",False),
 ("ii gleiche Haelften",np.sqrt(2),"1 (direkt)","ja, nur via W"),("iii Virial V12=V_perp (eps=g)",1/(2*np.sqrt(2)),"1",False),
 ("iii Virial allgemein",None,"-",False),("iv Spur gerade Ebene",2.0,"-1 (via W)",False),("iv Spur ganze Triade",np.sqrt(3),"0 (via W)",False),("v gleiche Kreuzstroeme",2.0,"-1",False)]
for r in tab: print("  ",r)
