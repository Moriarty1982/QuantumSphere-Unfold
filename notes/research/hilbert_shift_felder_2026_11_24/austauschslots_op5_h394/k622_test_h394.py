# k622 H394: Austauschslots der OP5-Triade, chi/g_Y. Python (SymPy exakt). Pfade relativ, kein Dateizugriff.
import itertools, sympy as sp
g=1  # Einheit g=|H12|
eps,lam,th=sp.symbols('epsilon lambda theta',real=True)
J=sp.Matrix([[0,1,0],[1,0,0],[0,0,1]])
target=sp.expand((lam-3)*(lam+1)**2)

def analyse(name,H,note=""):
    """H: hermitesche 3x3 (A,B,C), Diagonale Omega1=Omega2=0 gesetzt wenn nicht anders; C-Diagonale = eps (frei)."""
    H=sp.Matrix(H); Hf=H.copy(); Hf[2,2]=Hf[2,2]+eps
    print(f"--- {name} {note}")
    print("  H =",H.tolist())
    h12,h13,h23=[sp.simplify(sp.Abs(x)) for x in (H[0,1],H[0,2],H[1,2])]
    print("  |H12|,|H13|,|H23| =",h12,h13,h23)
    defect=sp.simplify(sum(sp.Abs(x)**2 for x in (H*J-J*H)))
    print("  Austauschdefekt ||[H,J]||_F^2 =",defect)
    if h12!=0: print("  chi/g (Norm |H13|/|H12|) =",sp.simplify(h13/h12), " numerisch",sp.N(h13/h12) if not h13.free_symbols else "symbolisch")
    cp=sp.expand(sp.Matrix(Hf-lam*sp.eye(3)).det()*(-1))
    print("  Charakteristisches Polynom (eps frei, -det(H-lam)):",sp.factor(cp))
    for ev in (0,1):
        Hv=Hf.subs(eps,ev) if ev==0 else Hf.subs(eps,1)
        try: spec=sp.Matrix(Hv).eigenvals()
        except Exception as e: spec={"nicht berechnet":1}
        print(f"  Spektrum bei eps={ev}:",{sp.simplify(k):v for k,v in spec.items()})
    # Ziel {3,-1,-1}: Koeffizientenvergleich
    cpl=sp.Poly(sp.expand(sp.Matrix(Hf-lam*sp.eye(3)).det()*(-1)),lam)
    tp=sp.Poly(target,lam)
    eqs=[sp.simplify(a-b) for a,b in zip(cpl.all_coeffs(),tp.all_coeffs())][1:]
    free=[s for s in sp.Set(*[]).free_symbols] if False else None
    syms=sorted(set().union(*[e.free_symbols for e in eqs])|set(),key=str)
    try:
        sol=sp.solve(eqs,syms,dict=True)
    except Exception as e: sol=f"solve-Fehler {e}"
    print("  Ziel {3g,-g,-g} erreichbar? Loesungen (in", [str(s) for s in syms],"):",sol)
    return

print("=== S1: Formen von T (3 Sonden A,B,C; Omega1=Omega2=0; eps = Omega_perp = freie Diagonale) ===")
# F1 S3-symmetrisch
analyse("F1 S3-symmetrisch (alle Paare gleich)",[[0,1,1],[1,0,1],[1,1,0]])
# F2 Generationszyklus aU+a*U^dagger, U e_i = e_{i+1}
a=sp.exp(sp.I*th)
U=sp.Matrix(3,3,lambda i,j:1 if i==(j+1)%3 else 0)
H2=sp.simplify(a*U+sp.conjugate(a)*U.T)
analyse("F2 Generationszyklus aU+a*U^+ (Phase theta)",H2.tolist())
print("  F2 Spektrum 2cos(theta+2pi k/3), theta=0:",sp.Matrix([[0,1,1],[1,0,1],[1,1,0]]).eigenvals())
analyse("F2' Kopien-Z3 (invariant unter Zyklus, theta=0) = F1",[[0,1,1],[1,0,1],[1,1,0]],"(identisch mit F1)")
# Fano / Oktonion L_x
lines=[(1,2,3),(1,4,5),(1,7,6),(2,4,6),(2,5,7),(3,4,7),(3,6,5)]
c={}
for (p,q,r) in lines:
    for (i,j,k) in [(p,q,r),(q,r,p),(r,p,q)]:
        c[(i,j,k)]=1; c[(j,i,k)]=-1
def Lx(x):  # x: dict index->wert; (L_x)_{kj}=sum_i x_i c_{ijk}; Im O eingeschraenkt
    M=sp.zeros(7,7)
    for (i,j,k),s in c.items():
        if i in x: M[k-1,j-1]+=x[i]*s
    return M
def restr(M,R): return sp.Matrix(3,3,lambda a,b:M[R[a]-1,R[b]-1])
print("\n  Fano/Quaternion: Hermitesches T = i P L_x P auf Sondenrichtungen R (Zusatzwahl: Faktor i fuer Hermitizitaet)")
pat={}
for R in itertools.combinations(range(1,8),3):
    isline=tuple(sorted(R)) in [tuple(sorted(l)) for l in lines]
    for m in range(1,8):
        T=sp.I*restr(Lx({m:1}),R)
        key=(isline,tuple(sorted([int(sp.Abs(T[0,1])),int(sp.Abs(T[0,2])),int(sp.Abs(T[1,2]))])))
        pat[key]=pat.get(key,0)+1
for k,v in sorted(pat.items()): print("   Tripel Gerade?",k[0],"Betraege (|T12|,|T13|,|T23|) sortiert",k[1],"Anzahl (Tripel,Richtung)",v)
print("  => Nur auf einer Fano-Geraden (Quaternion-Tripel) ist T != 0; sonst T=0 (kein Slot) oder hoechstens ein Paar (chi=0).")
Rline=(1,2,3)
xs=sp.symbols('x1 x2 x3',real=True)
Hq=sp.I*restr(Lx({1:xs[0],2:xs[1],3:xs[2]}),Rline)
print("  Gerade (e1,e2,e3), x=(x1,x2,x3): iL_x =",Hq.tolist())
Hq1=Hq.subs({xs[0]:1,xs[1]:1,xs[2]:1})
analyse("F3 Quaternion-Gerade, x ~ (1,1,1) (symmetrische Wahl)",Hq1.tolist(),"(Zusatzwahl: x)")
Hq3=Hq.subs({xs[0]:0,xs[1]:0,xs[2]:1})
analyse("F3' Quaternion-Gerade, x=e3 (ein Paar)",Hq3.tolist())
Hnl=sp.I*restr(Lx({1:1,2:1,4:1}),(1,2,4))
print("  F4 Nicht-Gerade (e1,e2,e4), x=e1+e2+e4: T =",Hnl.tolist()," (Nullmatrix: keine Slots)")
# Katalog: OP5_Common_Operator_Representation T_P = iA
om,mu,nu=sp.symbols('omega mu nu',real=True)
A=sp.Matrix([[0,-om,-mu],[om,0,-nu],[mu,nu,0]])
analyse("K1 T_P=iA (analysis/OP5_Common_Operator_Representation.md, sym. Wahl omega=mu=nu=1)",(sp.I*A).subs({om:1,mu:1,nu:1}).tolist(),"(= Fano-Gerade-Typ)")
# Katalog: Residual-Lift Familie  H=[[w1,g,c1],[g,w2,c2],[c1*,c2*,w3]], c1,2 = k e^{+-i delta/2}
k,de=sp.symbols('k delta',real=True)
c1=k*sp.exp(sp.I*de/2); c2=k*sp.exp(-sp.I*de/2)
Hrl=sp.Matrix([[0,1,c1],[1,0,c2],[sp.conjugate(c1),sp.conjugate(c2),0]])
print("--- K2 Residual-Lift-Familie (analysis/OP5_QAM_Residual_Lift.tex ~5025, deklariert, nicht nativ): c+ =",sp.simplify(sp.sqrt(2)*k*sp.cos(de/2)),", c- =",sp.simplify(sp.I*sp.sqrt(2)*k*sp.sin(de/2)))
print("  Austauschdefekt ||[H,J]||_F^2 =",sp.simplify(sum(sp.Abs(x)**2 for x in (Hrl*J-J*Hrl)))," ; chi/g = k (frei), delta=0 -> exchange-symmetrisch; k und omega_perp frei")
print("  => chi/g = k nicht festgelegt; sqrt2 nur per Wahl k=sqrt2 g.")

print("\n=== S2: Psi_perp mit Traeger n; jede Komponente gleich mit g an A und B gekoppelt ===")
def reduced(n,perp_perp):
    N=2+n
    H=sp.zeros(N,N); H[0,1]=H[1,0]=g
    for kk in range(n):
        for a_ in (0,1): H[a_,2+kk]=H[2+kk,a_]=g
    if perp_perp:
        for i1 in range(n):
            for i2 in range(i1+1,n): H[2+i1,2+i2]=H[2+i2,2+i1]=g
    s=sp.Matrix([1,1]+[0]*n)/sp.sqrt(2); p=sp.Matrix([0,0]+[1]*n)/sp.sqrt(n)
    d=sp.Matrix([1,-1]+[0]*n)/sp.sqrt(2)
    chi_even=sp.simplify((s.T*H*p)[0]); eps_=sp.simplify((p.T*H*p)[0]); gs=sp.simplify((s.T*H*s)[0])
    spec=H.eigenvals()
    return H,gs,chi_even,eps_,spec
print(" chi_eff := (s|H|p)/sqrt2 mit s=(A+B)/sqrt2, p=Summe der n perp-Moden/sqrt(n); H_ss=g (Differenzkanal -g)")
for n in (1,2,3,4,7):
    for pp in (False,True):
        H,gs,ce,e_,spec=reduced(n,pp)
        chi=sp.simplify(ce/sp.sqrt(2))
        print(f" n={n} perp-perp-Kopplung={'g (vollstaendiger Graph)' if pp else 'keine'}: H_ss={gs}, chi_eff=(s|H|p)/sqrt2={chi} (=sqrt(n) g? {sp.simplify(chi-sp.sqrt(n))==0}), eps=(p|H|p)={e_} ((n-1)g? {e_==n-1}), eps=g? {e_==1}, chi=sqrt2 g? {sp.simplify(chi-sp.sqrt(2))==0}")
        print("     Spektrum:",{kk:v for kk,v in spec.items()}, "; Spektrum exakt {3g, -g (N-1 mal)}?", spec=={3:1,-1:n+1})
print(" Allgemein vollstaendiger Graph K_N (N=n+2): Ω_△+g = g*J_N (Rang eins), Spektrum {(N-1)g, -g (N-1)x}; 3g <=> N=4 <=> n=2.")
print(" Ohne perp-perp-Kopplung: eps frei (0). Mit eps=g von H382 und chi=sqrt(n) g: Zielspektrum nur bei n=2: chi^2=2g^2 (H382).")
# Gegenprobe: ε=g, chi²=ng² -> gerader Block, Eigenwerte
nn=sp.symbols('n',positive=True)
Eb=sp.Matrix([[1,sp.sqrt(2*nn)],[sp.sqrt(2*nn),1]])  # eps=g (nur falls ε=g gesetzt), chi=sqrt(n)g -> sqrt2*chi=sqrt(2n)
print(" gerader Block bei eps=g, chi=sqrt(n) g: Eigenwerte =",{sp.simplify(k_):v for k_,v in Eb.eigenvals().items()}," -> 3 und -1 nur bei n=2:",sp.solve(sp.Eq(1+sp.sqrt(2*nn),3),nn))
print(" mit perp-perp-Kopplung g: eps=(n-1)g -> eps=g nur bei n=2 (H382-Bedingung eps=g und chi=sqrt2 g erfuellt, aber nur durch dieselbe Wahl n=2 UND perp-perp=g)")

print("\n=== S3: M16 / P_C7 M16 P_C7 zwischen Sondenrichtungen ===")
print(" M16 hat im Bestand keine Matrix (nur 'Kompensatormatrix 16x16', Prosa-Definition 16_master_model.tex:297-301; Nomenklatur 08_nomenclature.tex:62).")
print(" => Matrixelemente zwischen Sondenrichtungen: NICHT DEFINIERT.")
print(" Bedingt (12_structural_core.tex:~570-600, Lemma diag. Selbsttraversal): M|_{im C}=lambda0 id => liegen die drei Sondenrichtungen in im C: P M P = lambda0 P, diagonal, keine Slots (chi=g=0).")
l0,lp,lm=sp.symbols('lambda0 lambda_plus lambda_minus',real=True)
av,bv=sp.symbols('a b',positive=True)
cv=sp.Matrix([av,av,bv]); Cp=cv*cv.T/(2*av**2+bv**2)   # C = Projektor auf Einheitsvektor in Sondenebene
print(" Modell (analysis/OP5_Common_Operator_Representation.md 4.1): M=lm I+(lp-lm)C, C Rang-1-Projektor auf c=(a,a,b)/norm (nicht im Bestand gesetzt):")
Mp=sp.simplify(lm*sp.eye(3)+(lp-lm)*Cp)
print("   P M P =",Mp.tolist())
print("   Slots: g=(lp-lm)a^2/N, chi=(lp-lm)ab/N, eps-g-Differenz =(lp-lm)(b^2-a^2)/N; chi/g = b/a  (frei; = sqrt2 nur bei b=sqrt2 a, d.h. Wahl des Vektors v, H383)")
print("   Liegen alle Sondenrichtungen in im C (c ~ jede Richtung), ist C=P: M=lp*I -> diagonal.")

print("\n=== Teil C: Tabelle Kandidat x (im Bestand definiert? | chi/g_Y | =sqrt2? | eps=g? | Zusatzwahl) ===")
rows=[
("F1 S3-symmetrisches T (alle Paare gleich)","nein: keine Matrix im Bestand (eigene Annahme, alle Paare gleich)","1","nein","nur mit eps=g (gesetzt): Spektrum {1±sqrt2,-1}g, Ziel {3,-1,-1} nicht","eps frei; chi/g=1 fest, aber !=sqrt2"),
("F2 Generationszyklus aU+a*U^+ / Kopien-Z3","Form ja (generation-coupling.tex:169-207), aber als L auf Generationen, nicht als T","1 (Betrag)","nein","eps frei","Phase theta frei; Ziel nicht"),
("F3 Fano-Gerade L_x (Quaternion-Tripel), x~(1,1,1)","L_x nativ (Oktonionen); Einschraenkung auf Sonden nicht im Bestand","1 (T=iA, Spektrum {0,±sqrt3})","nein","eps frei; Austauschsymmetrie J_s verletzt (A12 antisymmetrisch)","x, Faktor i, Zuordnung Sonden<->Richtungen"),
("F3' L_x, x=e3 / Nicht-Gerade","L_x ja; Zuordnung nein","chi=0 bzw. T=0","nein","-","-"),
("K1 T_P=iA (OP5_Common_Operator_Representation 4.2)","ja als Vergleichsbeispiel (hermitesch, rein imaginaer), nicht nativ","frei (|a|-Verhaeltnisse omega:mu:nu)","nur bei Wahl","eps frei","omega,mu,nu"),
("K2 Residual-Lift-Familie H=[[w1,g,c1],..]","deklariert, nicht nativ","k (frei)","nur Wahl k=sqrt2 g","omega_perp frei","k, delta"),
("S2 Psi_perp Traeger n, gleiche Kopplung g, kein perp-perp","Dimension n im Bestand NICHT festgelegt (native-operator-link.tex:182-185)","sqrt(n)","n=2","eps frei (0)","n=2 (Dimension) UND eps=g"),
("S2' wie S2, alle Moden paarweise g (K_{n+2})","n nicht festgelegt","sqrt(n)","n=2","eps=(n-1)g; =g nur n=2; Spektrum {(n+1)g,-g,...}: 3g nur n=2","n=2 und perp-perp=g (= 4 gleich gekoppelte Moden)"),
("S3 P_C7 M16 P_C7","NEIN: M16 ohne Matrix; bedingt M|imC=lambda0 id => keine Slots","nicht definiert","-","-","Vektor c in Sondenebene (b/a) = H383-Setzung"),
]
print(" | ".join(["Kandidat","im Bestand definiert?","chi/g_Y","=sqrt2?","eps=g? / Spektrum","Zusatzwahl"]))
for r in rows: print(" | ".join(r))
