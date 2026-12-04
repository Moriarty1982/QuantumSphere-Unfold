#!/usr/bin/env python3
"""H439 / k669: Vorzeichen des J_B-Austauschs aus dem Bestand? T1 Paritaeten, T2 Impulsbilanz, T3 Fluss H319.
Aufruf: python3 k669_vorzeichen_h439.py | tee k669_out.txt   (keine festen Pfade)"""
import itertools
import numpy as np, sympy as sp

np.set_printoptions(precision=6, suppress=True, linewidth=140)
beta = 0.5494056; x = beta**2
def hdr(t): print("\n"+"="*8, t, "="*8)
print("beta =", beta, " x =", x)

# ---------- Modell wie H438 ----------
nh = np.array([0., 0., 1.])
def u_(E,B): return E@E+B@B
def S_(E,B): return np.cross(E,B)
def bS(E,B): return (E@E-B@B)/u_(E,B)
def b3(E,B): return 2*(nh@S_(E,B))/u_(E,B)
EM = np.array([1.,0,0])/np.sqrt(1+x); BM = np.array([0,beta,0])/np.sqrt(1+x)
M = (EM,BM)
print("u_M =", u_(*M), " S_M =", S_(*M), " b_S =", bS(*M), " b_3 =", b3(*M), " (S_M parallel z)")

# Operationen auf (E,B,e); e Einheitsvektor A->B
ops = {
 "P":   lambda E,B,e: (-E, B.copy(), -e),
 "Th":  lambda E,B,e: (E.copy(), -B, e.copy()),
 "C":   lambda E,B,e: (-E, -B, e.copy()),
 "J_B": lambda E,B,e: (B.copy(), E.copy(), e.copy()),
 "D":   lambda E,B,e: (-B, E.copy(), e.copy()),      # z -> iz: E' = E cos - B sin, B' = E sin + B cos bei pi/2
 "Spiegel h": lambda E,B,e: (-E, B.copy(), -e),      # Spiegel der Hand wirkt wie P
}
obs = {
 "S_A.e":   lambda E,B,e: S_(E,B)@e,
 "B_A.e":   lambda E,B,e: B@e,
 "E_A.e":   lambda E,B,e: E@e,
 "E_A.B_A": lambda E,B,e: E@B,
 "r_A=sign(b_S)": lambda E,B,e: np.sign(bS(E,B)),
}
rng = np.random.default_rng(669)
def sample():
    while True:
        E = rng.normal(size=3); B = rng.normal(size=3); e = rng.normal(size=3); e/=np.linalg.norm(e)
        if abs(bS(E,B)) > 0.05 and abs(S_(E,B)@e)>0.05 and abs(B@e)>0.05 and abs(E@e)>0.05 and abs(E@B)>0.05: return E,B,e
samples = [sample() for _ in range(200)]
def parity(op, f):
    rs = []
    for E,B,e in samples:
        a = f(E,B,e); bb = f(*ops[op](E,B,e))
        rs.append(bb/a)
    rs = np.array(rs)
    if np.allclose(rs, 1): return +1
    if np.allclose(rs, -1): return -1
    return 0   # weder gerade noch ungerade (Austausch / Umordnung)
hdr("T1 Paritaetstabelle (numerisch, 200 Zufallsstichproben; +1 gerade, -1 ungerade, 0 = weder noch)")
opn = list(ops)
print("%-16s"%"" + "".join("%11s"%o for o in opn))
PT = {}
for on,f in obs.items():
    PT[on] = [parity(o,f) for o in opn]
    print("%-16s"%on + "".join("%11s"%("%+d"%p if p else "tauscht") for p in PT[on]))
print("Hinweis: B_A.e und E_A.e werden unter J_B ineinander getauscht (0 = nicht gerade/ungerade, E_A.e <-> B_A.e).")
# symbolisch
Es = sp.Matrix(sp.symbols('Ex Ey Ez', real=True)); Bs = sp.Matrix(sp.symbols('Bx By Bz', real=True)); es = sp.Matrix(sp.symbols('ex ey ez', real=True))
symops = {"P":(-Es,Bs,-es),"Th":(Es,-Bs,es),"C":(-Es,-Bs,es),"J_B":(Bs,Es,es),"D":(-Bs,Es,es)}
print("\nSymbolisch (f(op(E,B,e)) - s*f(E,B,e) vereinfacht; s=+1 gerade, -1 ungerade):")
fS  = lambda E,B,e: E.cross(B).dot(e)
fE  = lambda E,B,e: E.dot(e)
fEB = lambda E,B,e: E.dot(B)
fbS = lambda E,B,e: E.dot(E)-B.dot(B)   # Vorzeichen von b_S = Vorzeichen dieser Groesse (u>0)
for nm,f in (("S_A.e",fS),("E_A.e",fE),("E_A.B_A",fEB),("E^2-B^2 (r_A)",fbS)):
    row=[]
    for on,(E2,B2,e2) in symops.items():
        a = f(Es,Bs,es); b = f(E2,B2,e2)
        row.append("%s:%s" % (on, "+1" if sp.simplify(b-a)==0 else ("-1" if sp.simplify(b+a)==0 else "tauscht")))
    print("  %-14s"%nm, "  ".join(row))
print("  B_A.e: P -1, Th -1, C -1 (B_A.e unter P: B fest, e->-e), J_B tauscht mit E_A.e: ", sp.simplify(fE(Bs,Es,es) - Bs.dot(es)))
print("  Pruefe E_A.e unter P:", sp.simplify(fE(-Es,Bs,-es)-fE(Es,Bs,es)), "(0 => gerade); B_A.e unter P:", sp.simplify(Bs.dot(-es)+Bs.dot(es)), "(0 => ungerade)")

hdr("T1b Kandidaten h, s, r_A: Paritaeten (P, Th, C, J_B) -- ANNAHME s=sign(c): P +1, Th -1, C +1, J_B +1")
print("ANNAHME (zuerst so angesetzt): h: P -1, Th +1, C +1, J_B +1;  s: P +1, Th -1, C +1, J_B +1;  r_A: gemessen oben (J_B kehrt r_A um)")
cols = ["P","Th","C","J_B"]
idx = [opn.index(c) for c in cols]
vec = {
 "h": (-1,+1,+1,+1),
 "s": (+1,-1,+1,+1),
 "r_A": tuple(PT["r_A=sign(b_S)"][i] for i in idx),
 "S_A.e": tuple(PT["S_A.e"][i] for i in idx),
}
for k,v in vec.items(): print("  %-6s (P,Th,C,J_B) = %s" % (k, v))
print("Alle Produkte aus {h,s,r_A} (inkl. 1) mit Paritaetsvektor = dem von sign(S_A.e):")
zul = []
for sel in itertools.product((0,1), repeat=3):
    name = "*".join(n for n,sx in zip(("h","s","r_A"),sel) if sx) or "1"
    v = np.ones(4,int)
    for n,sx in zip(("h","s","r_A"),sel):
        if sx: v = v*np.array(vec[n])
    ok = tuple(v)==vec["S_A.e"]
    print("  %-10s %s   %s" % (name, tuple(int(q) for q in v), "<== zulaessig" if ok else ""))
    if ok: zul.append(name)
print("zulaessige Regeln: sign(S_A.e) = sigma *", zul, " (sigma = +-1 frei, eine Lesart/Konvention)")
print("Ohne r_A (nur {1,h,s,h*s}): zulaessig?", [n for n in zul if "r_A" not in n] or "keines")
print("h*s*r_A, h*r_A usw. enthalten h (P-ungerade): P-Parität von sign(S_A.e) ist +1 -> h allein oder mit ungeradem h-Anteil unzulaessig (H424-Falle).")
print("Folgerung J_B: Unter J_B wird A zu T (r_A -> -r_A) und S_A.e -> -S_A.e: Rolle und Vorzeichen kippen gemeinsam; die Regel sign(S_A.e)=sigma s r_A ist J_B-kovariant (s fest).")
E,B,e = samples[0]
print("Stichprobe: r_A=%+d -> nach J_B %+d ; S_A.e=%+.4f -> %+.4f ; S_A.e*r_A=%+.4f -> %+.4f (Produkt S.e*r_A invariant? Betrag %.4f)" % (
    np.sign(bS(E,B)), np.sign(bS(B,E)), S_(E,B)@e, S_(B,E)@e, (S_(E,B)@e)*np.sign(bS(E,B)), (S_(B,E)@e)*np.sign(bS(B,E)), abs(S_(E,B)@e)))
print("Unter D: r_A -> -r_A, S_A.e gerade: eine Regel sigma s r_A braeuchte dort s ungerade (s unter D ist nicht vorgegeben; offene Zusatzbedingung).")
print("Ausserdem: r_A ist J_B-ungerade und Th/P/C-gerade; s ist J_B-gerade, Th-ungerade. Das Produkt s*r_A hat genau die Paritaeten von S_A.e; das Vorzeichen sigma in S_A.e = sigma s r_A ist durch keine der Symmetrien festgelegt (alle 4 Paritaeten sind sigma-unabhaengig).")

# ================= T2 =================
hdr("T2 J_B^2 = 1, Impulsbilanz, Poisson-Folgen")
E,B,e = samples[1]
print("J_B^2 = 1 auf Stichprobe: |J_B(J_B(E,B)) - (E,B)| =", np.abs(np.array(ops["J_B"](*ops["J_B"](E,B,e)[:2],e)[0])-E).max(), np.abs(np.array(ops["J_B"](*ops["J_B"](E,B,e)[:2],e)[1])-B).max())
th = np.pi/3
ehat = np.array([np.sin(th),0,np.cos(th)])
uM = u_(*M); SM = S_(*M); bb3 = b3(*M)
print("theta =", np.degrees(th), "deg; e =", ehat, "; S_M.e =", SM@ehat, "; b_3 u cos(th)/2 =", bb3*uM*np.cos(th)/2)
def JBs(st): return (st[1].copy(), st[0].copy())
def impuls_folge(njump):
    A = M; out = []
    for _ in range(njump):
        A2 = JBs(A)
        dSA = S_(*A2)-S_(*A)
        out.append((dSA@ehat, -(-dSA)@ehat*(-1)))   # (A: dS_A.e ; B: dS_B.(-e) mit dS_B = -dS_A)
        A = A2
    return np.array(out)
# (a) Sprung + Ruecksprung
imp = impuls_folge(2)
print("(a) Sprung, Ruecksprung: dS_A.e =", imp[:,0], " Summe A =", imp[:,0].sum())
dSA1 = S_(*JBs(M))-S_(*M); dSB1 = -dSA1
print("    Sprung 1: Impuls auf A (laengs e) =", dSA1@ehat, " auf B (laengs -e, positiv=Anziehung) =", dSB1@(-ehat), " erwartet -b3 u cos th =", -bb3*uM*np.cos(th))
dSA2 = S_(*M)-S_(*JBs(M)); dSB2 = -dSA2
print("    Rueck.  2: Impuls auf A =", dSA2@ehat, " auf B =", dSB2@(-ehat))
print("    Summe nach Sprung+Ruecksprung: A =", (dSA1+dSA2)@ehat, " B =", (dSB1+dSB2)@(-ehat), " (exakt 0)")
print("    Gesamtimpuls A+B je Sprung (dS_A+dS_B).e =", (dSA1+dSB1)@ehat)
print("    Kumulierter Impuls P_A(n) nach n Spruengen: n ungerade: -b3 u cos(th) =", -bb3*uM*np.cos(th), "; n gerade: 0  =>  P_A(n) in {0, -b3 u cos th}, |P_A| <= b3 u cos th")
# (b) Poisson
GAM = 1.0; NJ = 10**4; NREP = 20
rng2 = np.random.default_rng(2026_12_04)
c = bb3*uM*np.cos(th)
means=[]; Ts=[]; sums=[]; zeitmittel_f=[]
for rep in range(NREP):
    dt = rng2.exponential(1/GAM, size=NJ)
    T = dt.sum()
    n = np.arange(1, NJ+1)
    Pend = -c if NJ%2==1 else 0.0           # kumulierter Impuls nach NJ Spruengen
    # Kontrolle durch explizite Summation
    A = M; tot = 0.0
    for _ in range(NJ):
        A2 = JBs(A); tot += (S_(*A2)-S_(*A))@ehat; A = A2
    assert abs(tot-Pend) < 1e-9
    # Zeitmittel der Kraft = Impulssumme / T ; zusaetzlich Verweilanteil f im gesprungenen Zustand
    odd_time = dt[0::2].sum()   # Zustand nach Sprung 1 ist gesprungen, dauert dt[1]; Konvention: dt[k] = Verweilzeit vor Sprung k+1 -> gesprungen in dt[1::2]
    f = dt[1::2].sum()/T
    means.append(tot/T); Ts.append(T); zeitmittel_f.append(f)
    sums.append(tot)
means=np.array(means); Ts=np.array(Ts); zeitmittel_f=np.array(zeitmittel_f)
print("(b) Poisson Gamma=1, %d Spruenge, %d Wiederholungen (Seed 20261204): Gesamtzeit T = %.1f +- %.1f" % (NJ,NREP,Ts.mean(),Ts.std(ddof=1)))
print("    kumulierter Impuls nach 10^4 Spruengen (gerade) : alle =", sorted(set(np.round(sums,12))))
# Kontrolle mit ungerader Sprungzahl: Impulssumme -c, Zeitmittel -c/T
mo = []
for rep in range(NREP):
    dt = rng2.exponential(1/GAM, size=NJ+1); mo.append(-c/dt.sum())
mo=np.array(mo); print("    Variante 10^4+1 Spruenge (ungerade): Impulssumme -c, Zeitmittel der Kraft = %.4e +- %.1e (Formel -c/T = %.4e)" % (mo.mean(), mo.std(ddof=1), -c/Ts.mean()))
print("    Zeitmittel der Kraft auf A: Mittel =", means.mean(), " Std =", means.std(ddof=1), "  (Formel: Impuls/T, |.|<= b3 u cos th/T = %.3e)" % (c/Ts.mean()))
print("    Verweilanteil f im gesprungenen Zustand: Mittel %.4f, Std %.4f (Erwartung 0.5)" % (zeitmittel_f.mean(), zeitmittel_f.std(ddof=1)))
# Zeitaufgeloeste Schwankung: Impulssumme zu festen Zeiten T0 -> Varianz
Tgrid = [0.5, 1, 2, 5, 20, 100]
print("    Impulssumme P_A(T0) zu fester Zeit T0 (alternierend => P_A in {0,-c}), Monte-Carlo 4000 Pfade vs Formel:")
print("      T0     Mittel_MC    Mittel_Formel=-c(1-e^{-2G T0})/2   Var_MC       Var_Formel = (c^2/4)(1-e^{-4 G T0})")
for T0 in Tgrid:
    cnt = rng2.poisson(GAM*T0, size=4000)
    P = np.where(cnt%2==1, -c, 0.0)
    print("     %6.1f  %+.5f     %+.5f                    %.5f      %.5f" % (T0, P.mean(), -c*(1-np.exp(-2*GAM*T0))/2, P.var(), c*c/4*(1-np.exp(-4*GAM*T0))))
print("    Formeln: P_A(T0) = -c * 1[N(T0) ungerade], N Poisson(Gamma T0); P(ungerade) = (1-e^{-2 Gamma T0})/2; E[P] = -c(1-e^{-2GT0})/2 -> -c/2; Var[P] = c^2 p(1-p) = (c^2/4)(1-e^{-4 Gamma T0}) -> c^2/4, c = b3 u cos th.")
print("    Mittlere Kraft ueber Zeit T: <F>_T = P_A(T)/T -> 0 (O(1/T)); Varianz der zeitgemittelten Kraft Var = c^2/(4 T^2) -> 0; Mittel der Impulssumme nicht null (-c/2 stationaer, Offset bleibt beschraenkt): kein Zyklusmittel ungleich 0.")
print("    Mit c = b3 u cos th: b3 =", bb3, " u =", uM, " cos th =", np.cos(th), " c =", c, " c^2/4 =", c*c/4)

# ================= T3 =================
hdr("T3 Fluss H319: F = a V_i + c V_j, a=1, c=-1/v")
t, a_, c_, b_ = sp.symbols('t a c beta', real=True)
Vi, Vk, Vj = (1+t**2)/2, (1-t**2)/2, t
v = 2*b_/(1+b_**2)
F = Vi - Vj/v
print("F(t) =", sp.simplify(F), " = ", sp.factor(sp.simplify(F)))
fp = sp.solve(sp.Eq(F,0), t); print("feste Punkte:", fp)
for p in fp: print("  Steigung dF/dt bei", p, "=", sp.simplify(sp.diff(F,t).subs(t,p)), "(< 0: stabil, > 0: instabil)")
push = lambda f: sp.simplify((-1/t**2*f).subs(t,1/t))
print("J: t->1/t Pushforward J_*F =", sp.simplify(push(F)), "; J_*F + F =", sp.simplify(push(F)+F), "(0 => J-ungerade)")
print("(a,c) -> (-a,-c): F' =", sp.simplify(-F))
bnum = beta
Fn = sp.lambdify(t, F.subs(b_, bnum))
print("Vorzeichen dt/dtau fuer t zwischen beta=%.5f und 1/beta=%.5f:" % (beta,1/beta))
for tv in np.linspace(beta+1e-3, 1/beta-1e-3, 7):
    print("   t=%.4f  dt/dtau(a=1,c=-1/v)=%+.5f   unter (a,c)->(-a,-c): %+.5f   dtheta/dtau=2 F/(1+t^2)=%+.5f" % (tv, Fn(tv), -Fn(tv), 2*Fn(tv)/(1+tv**2)))
print("=> a=1,c=-1/v: t faellt von T (t=1/beta) nach M (t=beta): Laufrichtung T -> M, M stabil (zieht an), T instabil (stoesst ab). Umkehr (a,c)->(-a,-c) kehrt Laufrichtung und Stabilitaet um (M: Quelle, T: Senke). Ja: umgekehrt.")
print("J: t->1/t bildet M<->T ab, F -> -F: das Bild des Flusses ist der Fluss mit umgekehrter Zeit: aus 'T->M' wird 'M->T' in den Bildkoordinaten. Rolle 'Senke' haengt an (sign(c), Lage von M): sign(c)*(Rolle der Sonde) ist J-invariant.")
print("Kombination J ∘ Flusszeitumkehr: F invariant (F -> -F -> F). Rolle Senke = Punkt, auf den F zuläuft; sign(c) -> -sign(c) vertauscht Senke und Quelle.")
print("Kopplung an die Sonden: H319 setzt das Gewicht c/a=-1/v (beta umgeschrieben); sign(c)=-1 (bei a=1) legt T->M fest, entspricht einem 'Vorzeichen s=sign(c)' des Zeitflusses, nicht einer Raumrichtung.")
print("\nGibt F eine Ortsrichtung?")
print("  F ist ein Vektorfeld auf der 1-dim. Mannigfaltigkeit t (RP^1): Tangentialraum dim 1, Wert F(t) ist EIN Skalar; Erzeuger V_i,V_k,V_j spannen sl(2,R) (3 Parameter a,b,c), kein R^3-Vektor im Raum.")
print("  Moegliche 3-Vektoren aus F: (a,b,c) ist Element der Lie-Algebra mit Norm u^2=b^2+c^2-a^2 (Killing), kein Ortsvektor; Ortsrichtungen e, S_A, nh kommen nur von aussen (S_M || z, e gewaehlt).")
print("  Ergebnis: NEIN, kein Ausdruck aus F, t und beta liefert einen Ortsvektor oder ein Skalarprodukt S.e; die Hoehenlinie t=tan(theta/2) ist die Kugel-Koordinate (b_S,b_3)=(cos theta, sin theta) mit b_3=2 n.S/u>0 fuer 0<t<infty: der Fluss laeuft ueber theta in (theta_M, pi-theta_M) und aendert das Vorzeichen von n.S nicht.")
print("  Zahlen: v=%.7f, c/a=%.7f, Rate (1/beta-beta)/2=%.7f, theta_M=%.5f deg" % (2*beta/(1+x), -(1+x)/(2*beta), (1/beta-beta)/2, np.degrees(2*np.arctan(beta))))
