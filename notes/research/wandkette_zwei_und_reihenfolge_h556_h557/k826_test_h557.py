# -*- coding: utf-8 -*-
"""
k826 (H557): Legt die Wandkette fest, ob die Umkehr des Drehsinns (Bit H540) eine Umkehr der
Reihenfolge ist?  Kriterien laut Vorab_H557_Drehsinn_Bit_und_Reihenfolge.md (fest, hier nicht veraendert).
sympy exakt; keine absoluten Pfade.  Lauf:  python3 k826_test_h557.py > k826_out.txt
"""
import subprocess, itertools, random
import sympy as sp

print(subprocess.run(["free", "-m"], capture_output=True, text=True).stdout)

NP = NF = 0
def chk(name, cond):
    global NP, NF
    if cond: NP += 1
    else: NF += 1
    print(f"[{'PASS' if cond else 'FAIL'}] {name}")
    return cond

def zero(M):
    return all(sp.simplify(sp.expand_trig(e)) == 0 for e in sp.Matrix(M))

# ---------------- Wandalgebra ----------------
I2 = sp.eye(2)
i_ = sp.Matrix([[0, 1], [-1, 0]])
j_ = sp.diag(1, -1)
k_ = j_ * i_
th, rho, ell = sp.symbols('theta rho ell', real=True)
def d(t): return sp.cos(t/2)*I2 - sp.sin(t/2)*i_
def adj(X): return sp.Matrix([[X[1,1], -X[0,1]], [-X[1,0], X[0,0]]])
def Ad(g):
    gi = g.inv()
    return lambda X: g*X*gi
OPS = {
 'F0 Ad(i)': Ad(i_), 'F1 Ad(j)': Ad(j_), 'F2 Ad(k)': Ad(k_),
 'F3 Konj.(adj)': adj, 'F4 Transp.': lambda X: X.T,
 'F6 Inverse': lambda X: X.inv(), 'F7 kompl.Konj.': lambda X: X.conjugate(),
}
NAMES = list(OPS)

print("="*78); print("V0: Algebra-Kontrollen"); print("="*78)
chk("i^2=-1, j^2=1, k^2=1, k=j*i, ji=-ij", i_*i_==-I2 and j_*j_==I2 and k_*k_==I2 and k_==j_*i_ and j_*i_==-i_*j_)
chk("F3 = adj: 1->1, i->-i, j->-j, k->-k", adj(I2)==I2 and adj(i_)==-i_ and adj(j_)==-j_ and adj(k_)==-k_)
a = sp.symbols('a0:4'); b = sp.symbols('b0:4')
X = sp.Matrix(2,2,a); Y = sp.Matrix(2,2,b)
chk("adj(X) = det(X)*X^-1 (symbolisch)", zero(adj(X) - (X.det()*X.inv()).applyfunc(sp.simplify)))
chk("d(t)=exp(-t i/2) und d(t)d(u)=d(t+u)", zero(d(th)*d(ell)-d(th+ell)) and zero(d(th)-sp.simplify((-th*i_/2).exp())))

def is_auto(F): return zero(F(X*Y)-F(X)*F(Y))
def is_anti(F): return zero(F(X*Y)-F(Y)*F(X))
KIND = {}
print("\nArt jeder Operation (symbolische 2x2-Matrizen, F(XY) gegen F(X)F(Y) bzw. F(Y)F(X)):")
for n, F in OPS.items():
    au, an = is_auto(F), is_anti(F)
    KIND[n] = 'Automorphismus' if au and not an else ('Anti-Automorphismus' if an and not au else f'auto={au},anti={an}')
    print(f"  {n:18s} Automorphismus: {au!s:5}  Anti-Automorphismus: {an!s:5}")
exp_kind = {'F0 Ad(i)':'Automorphismus','F1 Ad(j)':'Automorphismus','F2 Ad(k)':'Automorphismus',
            'F3 Konj.(adj)':'Anti-Automorphismus','F4 Transp.':'Anti-Automorphismus',
            'F6 Inverse':'Anti-Automorphismus','F7 kompl.Konj.':'Automorphismus'}
for n in NAMES: chk(f"Art {n} = {exp_kind[n]}", KIND[n]==exp_kind[n])
KIND['F7 kompl.Konj.'] = 'antilinear (Automorphismus der Algebra, auf der reellen Wandalgebra Identitaet)'

# ---------------- O1 Drehfamilie ----------------
def classify_pair(A, cand):  # cand: dict label->matrix
    for lab, M in cand.items():
        if zero(A - M): return lab
    return None

print("\n"+"="*78); print("O1 Drehfamilie D_s(theta) = d(s theta)"); print("="*78)
O1 = {}
for n, F in OPS.items():
    res = set()
    for s in (1, -1):
        lab = classify_pair(F(d(s*th)), {'umkehr': d(-s*th), 'fest': d(s*th)})
        res.add(lab)
    O1[n] = res.pop() if len(res)==1 else 'uneinheitlich'
    print(f"  {n:18s} -> {O1[n]}")
chk("O1: Ad(i) fest, Ad(j),Ad(k),F3,F4,F6 kehren um, F7 fest",
    O1['F0 Ad(i)']=='fest' and all(O1[n]=='umkehr' for n in ['F1 Ad(j)','F2 Ad(k)','F3 Konj.(adj)','F4 Transp.','F6 Inverse']) and O1['F7 kompl.Konj.']=='fest')

# ---------------- O2 Tiefen-Erzeuger / Wandloesung ----------------
print("\n"+"="*78); print("O2 u_eff(s) = j + s i (K=2, Rang 1), psi_s = d(2 s l) exp(rho u_eff(s))"); print("="*78)
def u(s): return j_ + s*i_
chk("u_eff(s)^2 = 0, det u = 0, Spur 0, Rang 1 (s=+-1)", all(u(s)*u(s)==sp.zeros(2) and u(s).det()==0 and u(s).trace()==0 and u(s).rank()==1 for s in (1,-1)))
def psi(s): return d(2*s*ell)*(I2 + rho*u(s))          # exp(rho u) = 1 + rho u (nilpotent)
chk("exp(rho u)=1+rho u (Nilpotenz) und det psi = 1", all(zero(sp.simplify((rho*u(s)).exp()) - (I2+rho*u(s))) and sp.simplify(psi(s).det()-1)==0 for s in (1,-1)))
def GL(s):  # Links-Erzeuger der Familie s:  d_rho psi = d u d^-1 psi
    return (d(2*s*ell)*u(s)*d(2*s*ell).inv()).applyfunc(sp.simplify)
chk("psi_s loest d_rho psi = [d u d^-1] psi (Linkswirkung, Familie s)", all(zero(sp.diff(psi(s),rho) - GL(s)*psi(s)) for s in (1,-1)))

def gen_eff(F, s):   # effektiver Erzeuger d/drho F(1+rho u)|_0  (fuer lineare F = F(u); fuer F6 = -u)
    return sp.diff(F(I2 + rho*u(s)), rho).subs(rho, 0).applyfunc(sp.simplify) if True else None
O2 = {}; O2u = {}
for n, F in OPS.items():
    labs = set()
    for s in (1, -1):
        g = gen_eff(F, s)
        lab = classify_pair(g, {'u(-s)': u(-s), 'u(s)': u(s), '-u(s)': -u(s), '-u(-s)': -u(-s)})
        labs.add(lab)
    lab = labs.pop() if len(labs)==1 else 'uneinheitlich'
    O2u[n] = lab
    O2[n] = {'u(-s)':'umkehr','u(s)':'fest','-u(s)':'heraus (Tiefenumkehr)','-u(-s)':'beides (s und Tiefe)'}.get(lab, lab)
    print(f"  {n:18s} F(u_eff(s)) = {lab:7s} -> {O2[n]}" + ("   [F6: u nilpotent, nicht invertierbar; Erzeuger via F6(exp(rho u))]" if 'F6' in n else ""))
print("\n  Wirkung auf die Loesung psi_s = d(2 s l)(1+rho u_s)  (F6, F3, F4 drehen die Reihenfolge der Faktoren):")
O2psi = {}
for n, F in OPS.items():
    info = []
    for s in (1, -1):
        Phi = sp.simplify(F(psi(s)))
        same = {sg: zero(Phi - psi(sg)) for sg in (1, -1)}
        L = sp.simplify(sp.diff(Phi, rho)*Phi.inv()); R = sp.simplify(Phi.inv()*sp.diff(Phi, rho))
        Lm = [sg for sg in (1,-1) if zero(L-GL(sg))]
        Rm = [sg for sg in (1,-1) if zero(R-u(sg))]
        Rm2 = [sg for sg in (1,-1) if zero(R+u(sg))]
        info.append((s, same, Lm, Rm, Rm2, L))
    O2psi[n] = info
    s1 = info[0]
    print(f"  {n:18s} s=+1: F(psi_s)==psi_+1:{s1[1][1]!s:5} ==psi_-1:{s1[1][-1]!s:5} | Links-Erz. von F(psi) = d u d^-1 der Familie {s1[2] or 'keiner'} | "
          f"Rechts-Erz. Phi^-1 dPhi = +u_sigma fuer sigma={s1[3] or '-'}, = -u_sigma fuer sigma={s1[4] or '-'}")
print("  Nuechtern: F(psi_s)==psi_(-s) gilt nur fuer Ad(j) (Automorphismus). Bei F4 (Transposition) ist F(psi_s) = (1+rho u_(-s)) d(-2 s l) = die Reihenfolge-vertauschte Form;")
print("  sie loest d_rho Phi = u_(-s) Phi mit KONSTANTEM Erzeuger u_(-s) (Linkswirkung ohne d-Konjugation) bzw. Phi^-1 d_rho Phi = w (Rechtswirkung), nicht die Linksgleichung der Familie -s.")
chk("O2: F4(psi_s) hat Links-Erzeuger u_(-s) (konstant)", all(zero(sp.simplify(sp.diff(OPS['F4 Transp.'](psi(s)),rho)*OPS['F4 Transp.'](psi(s)).inv()) - u(-s)) for s in (1,-1)))
chk("O2: Ad(j): F1(psi_s) = psi_(-s) exakt", all(zero(OPS['F1 Ad(j)'](psi(s)) - psi(-s)) for s in (1,-1)))
chk("O2: F4(psi_s) != psi_(-s) (Reihenfolge)", not zero(OPS['F4 Transp.'](psi(1)) - psi(-1)))

print("\n  Ruhender Vektor Kern(u_eff(s)) und sein Bild unter F:")
def kern(M): ns = M.nullspace(); return ns[0]/ns[0].norm() if ns else None
Bm = sp.Matrix([1,-1])/sp.sqrt(2); Bp = sp.Matrix([1,1])/sp.sqrt(2)
def parallel(v, w): return sp.simplify(v[0]*w[1]-v[1]*w[0]) == 0
chk("Kern(u_eff(+1)) parallel B-,  Kern(u_eff(-1)) parallel B+ (H549)", parallel(kern(u(1)),Bm) and parallel(kern(u(-1)),Bp))
KERN = {}
for n, F in OPS.items():
    out = []
    for s in (1, -1):
        g = gen_eff(F, s)
        kk = kern(g)
        rel = 'Kern u(s)' if parallel(kk, kern(u(s))) else ('Kern u(-s)' if parallel(kk, kern(u(-s))) else 'anderer')
        out.append(f"s={s:+d}: Kern F(u)=({sp.simplify(kk[0])},{sp.simplify(kk[1])}) ~ {rel}")
    KERN[n] = out
    print(f"  {n:18s} " + " | ".join(out))
print("  (Ad(g): Kern F(u) = g*Kern(u) (Bild des ruhenden Vektors); F4/F3: Kern der transponierten/konjugierten Matrix.)")
for g_, nm in ((i_,'F0 Ad(i)'),(j_,'F1 Ad(j)'),(k_,'F2 Ad(k)')):
    chk(f"Kern(Ad(g) u) = g Kern(u), {nm}", all(parallel(g_*kern(u(s)), kern(OPS[nm](u(s)))) for s in (1,-1)))

# ---------------- O3 Paarraum ----------------
print("\n"+"="*78); print("O3 Paarraum R^2 x R^2, T_s(theta) = d(s theta) x d(s theta)"); print("="*78)
kr = sp.kronecker_product
C = sp.Matrix([1,1])/sp.sqrt(2); A = sp.Matrix([1,-1])/sp.sqrt(2)
CC, AA = kr(C,C), kr(A,A)
BP = ((CC+AA)/sp.sqrt(2)).applyfunc(sp.simplify); BM = ((CC-AA)/sp.sqrt(2)).applyfunc(sp.simplify)
def T(s, t=th): return kr(d(s*t), d(s*t))
dT0 = sp.diff(T(1), th).subs(th, 0)
Bq = (dT0*BM); Bq = (Bq/Bq.norm()).applyfunc(sp.simplify)
print("  B+ =", list(BP), " B- =", list(BM), " B' =", list(Bq))
chk("B+,B-,B' orthonormal", all(sp.simplify((x.T*y)[0]-(1 if x is y else 0))==0 for x in (BP,BM,Bq) for y in (BP,BM,Bq)))
chk("B+ fest unter T_s(theta) (s=+-1)", all(zero(T(s)*BP-BP) for s in (1,-1)))
for s in (1,-1):
    chk(f"T_{s:+d}(th) B- = cos(s th) B- + sin(s th) B',  T B' = -sin(s th) B- + cos(s th) B'",
        zero(T(s)*BM - (sp.cos(s*th)*BM + sp.sin(s*th)*Bq)) and zero(T(s)*Bq - (-sp.sin(s*th)*BM + sp.cos(s*th)*Bq)))
    for sg, nm in ((1,'B-+iB\''),(-1,'B--iB\'')):
        v = BM + sg*sp.I*Bq
        ev = sp.cos(s*th) - sg*sp.I*sp.sin(s*th)
        chk(f"  s={s:+d}: T(th) ({nm}) = e^({-sg*s:+d} i th) ({nm})", zero(T(s)*v - ev*v))
ASY = (kr(sp.Matrix([1,0]),sp.Matrix([0,1])) - kr(sp.Matrix([0,1]),sp.Matrix([1,0])))/sp.sqrt(2)
chk("antisymmetrischer Vektor fest; R^4 = B+ + B- + B' + antisym.", zero(T(1)*ASY-ASY))

print("\n  Induzierte Operationen auf T_s:")
def induced(nm, s):
    if nm.startswith('F0'): g=i_; G=kr(g,g); return G*T(s)*G.inv()
    if nm.startswith('F1'): g=j_; G=kr(g,g); return G*T(s)*G.inv()
    if nm.startswith('F2'): g=k_; G=kr(g,g); return G*T(s)*G.inv()
    if nm.startswith('F3'): a_=adj(d(s*th)); return kr(a_,a_)
    if nm.startswith('F4'): return T(s).T
    if nm.startswith('F6'): return T(s).inv()
    if nm.startswith('F7'): return T(s).conjugate()
O3r = {}
for n in NAMES:
    labs=set()
    for s in (1,-1):
        M = induced(n,s)
        labs.add(classify_pair(M, {'umkehr':T(-s),'fest':T(s)}))
    O3r[n] = labs.pop() if len(labs)==1 else 'uneinheitlich'
    print(f"  {n:18s} T_s -> {O3r[n]}")
chk("O3 (reell): Ad(i),F7 fest; Ad(j),Ad(k),F3,F4,F6 kehren um",
    O3r['F0 Ad(i)']=='fest' and O3r['F7 kompl.Konj.']=='fest' and all(O3r[n]=='umkehr' for n in ['F1 Ad(j)','F2 Ad(k)','F3 Konj.(adj)','F4 Transp.','F6 Inverse']))

print("\n  Wirkung von i x i, j x j, k x k auf die Basis (B+, B-, B'):")
BASIS4 = sp.Matrix.hstack(BP,BM,Bq)
LIFT = {}
for g_, nm in ((i_,'i x i'),(j_,'j x j'),(k_,'k x k')):
    G = kr(g_,g_); Mb = (BASIS4.T*G*BASIS4).applyfunc(sp.simplify)
    LIFT[nm]=Mb
    print(f"  {nm}: Matrix in (B+,B-,B') = {Mb.tolist()}  -> Eigenwerte auf (B+,B-,B') = ({Mb[0,0]},{Mb[1,1]},{Mb[2,2]}); ebene (B-,B') {'gedreht um pi' if Mb[1,1]==-1 and Mb[2,2]==-1 else 'gespiegelt (det -1)'}")
chk("i x i = diag(1,-1,-1), j x j = diag(1,-1,+1), k x k = diag(1,+1,-1) auf (B+,B-,B')",
    LIFT['i x i']==sp.diag(1,-1,-1) and LIFT['j x j']==sp.diag(1,-1,1) and LIFT['k x k']==sp.diag(1,1,-1))
print("  -> j x j und k x k sind Spiegelungen der (B-,B')-Ebene (kehren den Drehsinn um); i x i ist die Drehung um pi (laesst ihn fest).")
print("     Sie bilden die komplexe Eigenlinie B-+iB' auf B--iB' ab (andere Eigenlinie) - im komplexen 2-dim Pfadmodell ist diese zweite Linie nicht enthalten.")

# komplexes Pfadmodell
print("\n  Komplexes Pfadmodell U_s(f) = |B+><B+| + e^{i s pi f}|B-><B-| (Basis B+,B-):")
f_ = sp.symbols('f', real=True)
def Ub(s, f=f_): return sp.diag(1, sp.exp(sp.I*s*sp.pi*f))
V = sp.Matrix.hstack(sp.Matrix([1,1])/sp.sqrt(2), sp.Matrix([1,-1])/sp.sqrt(2))   # Spalten B+,B- in CC/AA-Basis
def Ucc(M): return (V*M*V.T).applyfunc(sp.simplify)
chk("U_s(1)=X in CC/AA-Basis (k788 P1)", all(zero(Ucc(Ub(s,1)) - sp.Matrix([[0,1],[1,0]])) for s in (1,-1)))
# induzierte Matrizen auf {B+,B-}
Mind = {}
for g_, nm, key in ((i_,'F0 Ad(i)','i x i'),(j_,'F1 Ad(j)','j x j'),(k_,'F2 Ad(k)','k x k')):
    Mind[nm] = LIFT[key][:2,:2]
    print(f"  {nm}: induzierte Matrix auf {{B+,B-}} = {Mind[nm].tolist()}  (Eigenwerte {Mind[nm][0,0]}, {Mind[nm][1,1]})")
O3c = {}; O3cF = {}
def apply_pfad(n, M_b):
    if n in Mind: return Mind[n]*M_b*Mind[n].inv()
    if n.startswith('F4'): return (V*M_b*V.T).T.applyfunc(sp.simplify)   # Transposition in CC/AA-Basis (dann zurueck)
    if n.startswith('F6'): return M_b.inv()
    if n.startswith('F7'): return M_b.conjugate()
    return None
for n in NAMES:
    if n.startswith('F3'):
        O3c[n]='nicht definiert'; continue
    labs=set()
    for s in (1,-1):
        M = apply_pfad(n, Ub(s))
        if n.startswith('F4'): M = (V.T*M*V).applyfunc(sp.simplify)   # zurueck in B+-/B--Basis
        labs.add(classify_pair(M, {'umkehr':Ub(-s),'fest':Ub(s)}))
    O3c[n] = labs.pop() if len(labs)==1 else 'uneinheitlich'
print("  U_s -> ", {n:O3c[n] for n in NAMES})
chk("Pfadmodell: Ad(i),Ad(j),Ad(k),Transposition fest; Inverse und kompl. Konjugation kehren um; F3 nicht definiert",
    all(O3c[n]=='fest' for n in ['F0 Ad(i)','F1 Ad(j)','F2 Ad(k)','F4 Transp.']) and O3c['F6 Inverse']=='umkehr' and O3c['F7 kompl.Konj.']=='umkehr' and O3c['F3 Konj.(adj)']=='nicht definiert')
print("  Unterschied reell/komplex: Ad(j), Ad(k), F4 (und F3) kehren T_s um (reelles Bild, wirkt ueber B'), lassen U_s fest (2-dim Modell: diag(1,+-1) vertauscht mit diag(1,e^{i phi})).")
print("                             F7 laesst T_s fest (T reell), kehrt aber U_s um. F6 kehrt in beiden um.")

# ---------------- O4 Ablesung V8 ----------------
print("\n"+"="*78); print("O4 Ablesung V8 (Teildurchgang f=1/2, Eingang B-, Shunt pi/2): P_s = (1+s)/2"); print("="*78)
Hm = sp.Matrix([[1,1],[1,-1]])/sp.sqrt(2)
def P_V8(Ucc_mat, shunt=True):
    G = sp.zeros(4); e = sp.I if shunt else 1
    G[0,0]=e; G[1,1]=e; G[2:4,2:4]=Ucc_mat
    psi0 = kr(sp.Matrix([1,1])/sp.sqrt(2), sp.Matrix([1,-1])/sp.sqrt(2))   # Eingang B-
    p = kr(Hm, I2)*G*psi0
    return sp.nsimplify(sp.simplify(sp.re(sp.expand(p[0]*sp.conjugate(p[0]) + p[1]*sp.conjugate(p[1])))))
half = sp.Rational(1,2)
chk("V8 Referenz: P(Ub_s(1/2)) = (1+s)/2", all(P_V8(Ucc(Ub(s,half)))==sp.Rational(1+s,2) for s in (1,-1)))
O4 = {}; O4P = {}
for n in NAMES:
    if n.startswith('F3'): O4[n]='nicht definiert'; continue
    Ps=[]
    for s in (1,-1):
        M = apply_pfad(n, Ub(s,half))
        Mcc = Ucc(M) if not n.startswith('F4') else M
        Ps.append(P_V8(Mcc))
    O4P[n]=Ps
    lab = 'fest' if Ps==[1,0] else ('umkehr' if Ps==[0,1] else 'andere')
    O4[n]=lab
    print(f"  {n:18s} P(s=+1), P(s=-1) nach Anwendung = {Ps}  -> {lab}")
chk("O4: Ad(i),Ad(j),Ad(k),F4,F7? -> P wie V8 bzw. umgekehrt gemaess O3c", all(O4[n]==O3c[n] for n in NAMES if n!='F3 Konj.(adj)'))

# ---------------- Teil a: Tabelle ----------------
print("\n"+"="*78); print("TEIL a: Tabelle Operation x Objekt"); print("="*78)
def short(x): return x.split(' ')[0]
hdr = f"{'Operation':16s}| {'Art':20s}| {'O1 d(s th)':11s}| {'O2 u_eff(s)':22s}| {'O3 reell T_s':12s}| {'O3 Pfad U_s':15s}| {'O4 V8':14s}"
print(hdr); print('-'*len(hdr))
for n in NAMES:
    print(f"{n:16s}| {KIND[n].split(' (')[0][:19]:20s}| {O1[n]:11s}| {O2[n]:22s}| {O3r[n]:12s}| {O3c[n]:15s}| {O4.get(n):14s}")

# ---------------- Teil b: Sigma ----------------
print("\n"+"="*78); print("TEIL b: Sigma"); print("="*78)
def sigma(cols, strict):
    S=[]
    for n in NAMES:
        ok=True
        for col in cols:
            v = col[n]
            if v=='nicht definiert': continue
            if v=='umkehr': continue
            if v.startswith('beides') and not strict: continue
            ok=False
        if ok: S.append(n)
    return S
def kind_of(n): return KIND[n].split(' (')[0]
variants = {
 'A (alle: O1,O2,O3 reell,O3 Pfad,O4)': [O1,O2,O3r,O3c,O4],
 'B (nur reelles Bild: O1,O2,O3 reell)': [O1,O2,O3r],
 'C (O1,O2,O3 Pfad,O4; ohne reelles T)': [O1,O2,O3c,O4],
}
SIG={}
for vn, cols in variants.items():
    for strict in (False, True):
        S = sigma(cols, strict); SIG[(vn,strict)] = S
        nm = "Sigma'" if strict else "Sigma "
        print(f"  Variante {vn}: {nm} = {S if S else '{} (leer)'}")
        for n in S: print(f"       {n}: {kind_of(n)}")
print("  (Sigma: O2 'umkehr' oder 'beides'; Sigma': O2 streng u_eff(s)->u_eff(-s).)")

# ---------------- Teil c: E2 ----------------
print("\n"+"="*78); print("TEIL c: Einbettung E2  psi = c_Im + c_Re j,  c = a + b i  (H546)"); print("="*78)
bas = [I2, i_, j_, i_*j_]   # a1, b1 (Im), a2, b2 (Re): c_Im = a1+b1 i, c_Re j = (a2+b2 i) j
def coords4(M):
    sol = sp.Matrix.hstack(*[b.reshape(4,1) for b in bas]).solve(M.reshape(4,1)); return sol
Bm4 = sp.Matrix.hstack(*[b.reshape(4,1) for b in bas])
E2 = {}
for n in NAMES:
    if n.startswith('F6'): E2[n]='nicht linear (nur Gruppenelemente)'; continue
    cols=[coords4(OPS[n](b)) for b in bas]
    M = sp.Matrix.hstack(*cols)
    blocks_ok = M[0:2,2:4]==sp.zeros(2) and M[2:4,0:2]==sp.zeros(2)
    Mi, Mr = M[0:2,0:2], M[2:4,2:4]
    def lab(Q):
        t={ str(sp.eye(2).tolist()):'fest', str(sp.diag(1,-1).tolist()):'konjugiert (b->-b)', str(sp.diag(-1,1).tolist()):'-konjugiert', str((-sp.eye(2)).tolist()):'negiert'}
        return t.get(str(Q.tolist()), 'Mischung '+str(Q.tolist()))
    li, lr = lab(Mi), lab(Mr)
    anti = lambda x: 'konjugiert' in x
    cls = 'gemeinsam (beide antilinear)' if anti(li) and anti(lr) else ('beide linear (fest/Vorzeichen)' if not anti(li) and not anti(lr) else 'einseitig (genau ein Sektor antilinear)')
    if not blocks_ok: cls='Sektoren gemischt'
    E2[n]=(li,lr,cls)
    print(f"  {n:18s} c_Im: {li:20s} c_Re: {lr:20s} -> {cls}")
chk("E2 (H546): F1,F2 gemeinsam antilinear; F3,F4 einseitig (c_Im konj.; c_Re negiert bzw. fest); F0 beide linear",
    E2['F1 Ad(j)'][2].startswith('gemeinsam') and E2['F2 Ad(k)'][2].startswith('gemeinsam') and E2['F3 Konj.(adj)'][2].startswith('einseitig') and E2['F4 Transp.'][2].startswith('einseitig') and E2['F0 Ad(i)'][2].startswith('beide linear')
    and E2['F4 Transp.'][:2]==('konjugiert (b->-b)','fest') and E2['F3 Konj.(adj)'][:2]==('konjugiert (b->-b)','negiert'))
print("  Elemente von Sigma in E2:")
for vn in variants:
    for strict in (False, True):
        S=SIG[(vn,strict)]
        if S: print(f"    {vn} {'Sigma' + chr(39) if strict else 'Sigma'}: " + "; ".join(f"{n} -> {E2[n] if isinstance(E2[n],str) else E2[n][2]}" for n in S))

# ---------------- Auswertung ----------------
print("\n"+"="*78); print("AUSWERTUNG gegen H557a / H557b (Wortlaut der Vorab-Notiz; kein Gesamturteil)"); print("="*78)
for vn in variants:
    for strict in (False, True):
        S=SIG[(vn,strict)]
        kinds = sorted({ ('Automorphismus' if kind_of(n).startswith('Automorphismus') else ('Anti-Automorphismus' if kind_of(n).startswith('Anti') else 'antilinear')) for n in S})
        a_ok = len(S)>0
        # H557b: nur Operationen EINER Art
        b_ok = a_ok and len(kinds)==1
        print(f"  Variante {vn}, {'Sigma'+chr(39) if strict else 'Sigma'}: |Sigma|={len(S)}; Arten={kinds}; H557a (Sigma nicht leer): {'erfuellt' if a_ok else 'nicht erfuellt'}; H557b (nur eine Art): {'erfuellt' if b_ok else 'nicht erfuellt'}")
print("  Hinweis: F7 ist in der reellen Wandalgebra die Identitaet (auf O1 fest) und gehoert deshalb in keine Sigma-Variante, in der O1 vorkommt.")

print("\n"+"="*78)
print(f"KONTROLLEN: {NP} PASS, {NF} FAIL")
