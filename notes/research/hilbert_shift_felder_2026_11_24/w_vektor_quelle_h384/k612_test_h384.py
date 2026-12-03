"""H384 k612: Ist der W-Kopplungsvektor v = (1,1,sqrt2)/2 der Koide-Kern bei 45 Grad (Z2) in der Triade? SymPy exakt.
Basis (e1,e2,e3) = (A_up, B_up, C_down). S = diag(1,1,-1), P12 = Tausch e1<->e2, s=(e1+e2)/sqrt2, d=(e1-e2)/sqrt2,
v=(1,1,sqrt2)/2, J_v = 2|v><v| - 1.  Vorab: Vorab_H384.md."""
import sympy as sp, itertools
r2 = sp.sqrt(2); R = sp.Rational
g, lam, kap = sp.symbols('g lambda kappa', positive=True)
S = sp.diag(1, 1, -1)
P12 = sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 1]])
e1, e2, e3 = [sp.eye(3)[:, i] for i in range(3)]
s = (e1 + e2)/r2; d = (e1 - e2)/r2
v = sp.Matrix([1, 1, r2])/2
Jv = 2*v*v.T - sp.eye(3)
Bm = sp.Matrix.hstack(s, e3)          # gerade Ebene (s, e3)
def even(M):  # Einschraenkung auf die gerade Ebene (s,e3)
    return sp.simplify(Bm.T*M*Bm)
def ang(vec):  # Winkel in (s,e3) gegen s, Grad, mod 180
    a = sp.atan2(vec[1], vec[0])
    return sp.nsimplify(sp.simplify(a*180/sp.pi % 180))

print("=== Teil A (nicht blind: Kontrolle der Beobachtung) ===")
H = sp.Matrix([[0, g, r2*g], [g, 0, r2*g], [r2*g, r2*g, g]])
print("H - 2g(1/2 + J_v) =", sp.simplify(H - 2*g*(R(1, 2)*sp.eye(3) + Jv)).tolist())
print("H - (-g + 4g|v><v|) =", sp.simplify(H - (-g*sp.eye(3) + 4*g*v*v.T)).tolist())
print("J_v^2 - 1 =", sp.simplify(Jv*Jv - sp.eye(3)).tolist(), "; J_v =", Jv.tolist())
print("Spektrum von 1/2 + J_v:", (R(1, 2)*sp.eye(3) + Jv).eigenvals(), "  Spektrum H:", H.eigenvals())
vs = (v.T*s)[0]; ve = (v.T*e3)[0]; vd = (v.T*d)[0]
print("v in (s,e3): <v|s> =", sp.simplify(vs), ", <v|e3> =", sp.simplify(ve), ", <v|d> =", vd, " -> Winkel gegen s:", sp.simplify(sp.atan2(ve, vs)*180/sp.pi), "Grad; v = (s+e3)/sqrt2:", sp.simplify(v - (s + e3)/r2).tolist())
print("P12 v = v:", sp.simplify(P12*v - v).tolist(), "; <v|S|v> =", sp.simplify((v.T*S*v)[0]), " (fair: Gewichte der S-Eigenraeume 1/2:1/2 auf der geraden Ebene: e3-Gewicht", sp.simplify(ve**2), ", s-Gewicht", sp.simplify(vs**2), ")")
print("S auf der geraden Ebene:", even(S).tolist(), "; P12 auf d:", sp.simplify((d.T*P12*d)[0]), "(s: ", sp.simplify((s.T*P12*s)[0]), ")")
# Kanalrest fuer v_kappa
a_ = sp.cos(kap)/r2; b_ = sp.sin(kap)
gk = lam*a_**2; chk = lam*a_*b_; epk = lam*(b_**2 - a_**2)
rest = sp.simplify(chk**2 - gk*(3*gk - epk))
print("v_kappa = cos(k) s + sin(k) e3:  g, chi, eps =", sp.simplify(gk), sp.simplify(chk), sp.simplify(epk))
print("Kanalrest chi^2 - g(3g - eps) =", sp.factor(sp.trigsimp(rest)), "  = -lambda^2 cos^2(k) cos(2k)?", sp.simplify(rest + lam**2*sp.cos(kap)**2*sp.cos(2*kap)) == 0)
print("  normiert auf g^2:", sp.simplify(rest/gk**2), "  (= -4 cos2k/cos^2k?)", sp.simplify(rest/gk**2 + 4*sp.cos(2*kap)/sp.cos(kap)**2) == 0)
Kk = (sp.tan(kap)**2 - 1)/6   # K - 2/3 aus H380
print("K(k) - 2/3 = (tan^2 k - 1)/6 = ", sp.simplify(Kk), "; Quotient Kanalrest/(K-2/3) =", sp.simplify(sp.trigsimp(rest/Kk)), "  (positiver Faktor mal 1: gleiche Nullstellen)")
print("  Kanalrest = 6 lambda^2 cos^4(k) * (K-2/3):", sp.simplify(sp.expand_trig(rest - 6*lam**2*sp.cos(kap)**4*Kk)) == 0)
print("  Nullstellen Kanalrest k in [0,pi):", sp.solve(sp.Eq(sp.cos(2*kap), 0), kap), "; Nullstellen K-2/3: tan^2 k = 1 -> gleiche")
# Kanalquotient (Eigenwerte gerader Kanal : Differenzkanal) fuer Rang-eins-Block
Bk = sp.Matrix([[0, gk, chk], [gk, 0, chk], [chk, chk, epk]])
wk = sp.Matrix([a_, a_, b_])
print("Block - (lambda w w^T - g*1) =", sp.simplify(Bk - (lam*wk*wk.T - gk*sp.eye(3))).tolist(), " -> Eigenwerte {lambda - g, -g, -g}, lambda - g = lambda(1 - cos^2k/2) (|w|=1)")
print("Differenzkanal (e1-e2): Eigenwert", sp.simplify(((d.T*Bk*d)[0])), "= -g:", sp.simplify((d.T*Bk*d)[0] + gk) == 0)
Q = sp.simplify(1 - 2/sp.cos(kap)**2)
print("Kanalquotient Q(k) = (lambda - g)/(-g) = 1 - 2/cos^2k =", Q, "; Q = -3 <=> cos^2 k = 1/2:", sp.solve(sp.Eq(Q, -3), sp.cos(kap)**2))
# Antikommutator {J_vk, S} auf der geraden Ebene
vk = sp.Matrix([sp.cos(kap), sp.sin(kap)])
Jk = 2*vk*vk.T - sp.eye(2); Se = sp.diag(1, -1)
print("{J_vk,S}|gerade Ebene =", sp.simplify(Jk*Se + Se*Jk).tolist(), " -> verschwindet nur bei cos 2k = 0")
print("{J_v,S}|gerade Ebene (k=45):", even(Jv*S + S*Jv).tolist(), "; J_v|gerade Ebene =", even(Jv).tolist(), "; J_v d =", sp.simplify(Jv*d + d).tolist(), "(=0: J_v d = -d)")
print("<v|S|v> fuer v_k =", sp.simplify((vk.T*Se*vk)[0]), "(= cos 2k)")

print("\n=== Teil B1 (blind): Woerter Laenge <= 3 ===")
Pi_e = s*s.T + e3*e3.T
gens = {
 "P12": P12,
 "S": S,
 "X=4Csel=sx+0": sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 0]]),
 "Pe=Proj(s,e3)": sp.simplify(Pi_e),
 "1-2Pe": sp.simplify(sp.eye(3) - 2*Pi_e),
 "Rs=2|s><s|-1": sp.simplify(2*s*s.T - sp.eye(3)),
 "Re3=2|e3><e3|-1": sp.simplify(2*e3*e3.T - sp.eye(3)),
}
print("Erzeuger (Liste):", list(gens.keys()))
Bsd = sp.Matrix.hstack(s, d, e3)
for k_, M in gens.items():
    D = sp.simplify(Bsd.T*M*Bsd)
    print(f"  {k_}: in Basis (s,d,e3) =", D.tolist(), " diagonal:", D.is_diagonal())
res = {}
nwords = 0
for L in (1, 2, 3):
    for w in itertools.product(gens.keys(), repeat=L):
        nwords += 1
        M = sp.eye(3)
        for k_ in w: M = M*gens[k_]
        M = sp.simplify(M)
        if sp.simplify(M*M - sp.eye(3)) != sp.zeros(3): continue
        if M == sp.eye(3) or M == -sp.eye(3): continue
        if sp.simplify(M*P12 - P12*M) != sp.zeros(3): continue
        E = even(M)
        # feste Achse in der geraden Ebene: +1-Eigenraum von E (1-dim)
        ns = (E - sp.eye(2)).nullspace()
        nm = (E + sp.eye(2)).nullspace()
        if len(ns) == 1:
            a_p = ang(ns[0]); a_m = ang(nm[0]) if len(nm) == 1 else None
            key = ("Achse+1", a_p, "Achse-1", a_m, "d:", sp.simplify((d.T*M*d)[0]))
        else:
            key = ("keine 1-dim. Achse in der geraden Ebene (E = " + ("+1" if len(ns) == 2 else "-1") + ")", "d:", sp.simplify((d.T*M*d)[0]))
        res.setdefault(key, []).append(".".join(w))
print("Woerter insgesamt:", nwords, "; reelle Involutionen != +-1, kommutieren mit P12, Klassen:", len(res), ", Woerter:", sum(len(x) for x in res.values()))
for key, ws in res.items():
    print("  ", key, ": n =", len(ws), "; kuerzeste:", sorted(ws, key=lambda x: (x.count('.'), x))[:4])
angs = sorted({k_[1] for k_ in res if k_[0] == "Achse+1"})
print("Verschiedene Winkel der festen (+1)-Achse (Grad gegen s):", angs)
angm = sorted({k_[3] for k_ in res if k_[0] == "Achse+1" and k_[3] is not None})
print("Winkel der (-1)-Achse:", angm)
print("45 oder 135 dabei (+1-Achse oder -1-Achse):", any(x in (45, 135) for x in angs + angm))
print("Alle Erzeuger diagonal in (s,d,e3) -> alle Woerter diagonal -> reelle Achsen nur 0 oder 90 Grad (strukturell).")

print("\n=== Teil B2: Spiegelungsfamilie T(alpha) ===")
al = sp.symbols('alpha', real=True)
T2 = sp.Matrix([[sp.cos(2*al), sp.sin(2*al)], [sp.sin(2*al), -sp.cos(2*al)]])  # Spiegelung der geraden Ebene an Achse alpha
u_al = sp.Matrix([sp.cos(al), sp.sin(al)])
print("T(alpha) = ", T2.tolist(), " (⊕ ±1 auf d)")
conds = []
# 1 Spinbilanz-Eigenzustand: v=(1,1)/sqrt2 in (s,e3) Eigenvektor von T
vv = sp.Matrix([1, 1])/r2
c1 = sp.simplify((T2*vv - vv).norm()**2*(T2*vv + vv).norm()**2)
print("1) v Eigenvektor von T(alpha) (Spinbilanz-Zustand H382, eps=g):", sp.solve(sp.Eq(sp.simplify(sp.trigsimp((T2*vv)[0]*vv[1] - (T2*vv)[1]*vv[0])), 0), al), " -> mod pi: 45, 135 Grad (pi/4, 3pi/4)")
c1b = sp.simplify(sp.trigsimp(vv[0]*(T2*vv)[1] - vv[1]*(T2*vv)[0]))
print("   Parallelitaetsrest (v x Tv) =", c1b)
# eps = g fuer Rang-eins-Block mit Achse alpha: eps=lam(b^2-a^2), g=lam a^2, a=cos(al)/sqrt2, b=sin(al)
epsg = sp.simplify(sp.sin(al)**2 - sp.cos(al)**2/2 - sp.cos(al)**2/2)
print("2) eps = g fuer w = Achse alpha:  b^2 - 2a^2 =", sp.trigsimp(epsg), " (= -cos 2alpha)")
print("   W-Kanalbedingung chi^2 = g(3g - eps):  Rest/(lam^2) =", sp.factor(sp.trigsimp(rest.subs(kap, al)/lam**2)), " -> cos 2alpha = 0")
print("3) <S> auf der Achse = cos 2alpha")
com = sp.simplify(T2*Se - Se*T2); acm = sp.simplify(T2*Se + Se*T2)
print("4) [T,S] =", com.tolist(), " -> 0 fuer sin 2alpha = 0 (alpha = 0, 90 Grad)")
print("   {T,S} =", acm.tolist(), " -> 0 fuer cos 2alpha = 0 (alpha = 45, 135 Grad)")
print("   d-Zeichen: S d = +d, T d = +-d: [T,S] = 0 und {T,S} auf d: 2*(+-1) != 0 (Antikommutator auf d nur auf der geraden Ebene verlangt)")
rows = [("Spinbilanz-Zustand v Eigenvektor (H382, eps=g)", "cos 2a = 0", "45, 135"),
        ("eps = g (stationaere Spinbilanz)", "cos 2a = 0", "45, 135"),
        ("W-Kanalbedingung (3g,-g) bei z=3g", "cos 2a = 0", "45, 135"),
        ("<S> = 0 auf der Achse", "cos 2a = 0", "45, 135"),
        ("[T,S] = 0 (gerade Ebene)", "sin 2a = 0", "0, 90"),
        ("{T,S} = 0 (gerade Ebene)", "cos 2a = 0", "45, 135")]
print("Tabelle: Bedingung | Gleichung | alpha (Grad mod 180)")
for r in rows: print("  ", " | ".join(r))
print("Gemeinsame Loesung aller Bedingungen ausser [T,S]=0: alpha in {45,135}; [T,S]=0 waehlt die Gegenmenge {0,90}.")
# Symbolischer Beleg der Gleichung je Bedingung
for nm, ex in (("eps-g (Rang-eins, Achse alpha)", epsg), ("Kanalrest", sp.trigsimp(rest.subs(kap, al)/lam**2/(sp.cos(al)**2))), ("<S>", sp.cos(2*al))):
    print("   ", nm, "-> Loesungen alpha in [0,pi):", sorted([sp.nsimplify(x_) for x_ in sp.solve(sp.Eq(sp.expand_trig(ex), 0), al) if 0 <= x_ < sp.pi]))

print("\n=== Teil B3: Zuordnung Kern <-> Triade ===")
print("B3a Fundstellen im Repo: keine (grep nach Triade/triadic mit e8/L(e8)/Kern-Achse/Zeitumkehr/G; nur Vorab_H384 selbst, Companion prop:triadic-two-probe: Triade = zwei Sonden + orthogonale Komponente, ohne Kern-Achsen 1, e8).")
# Sedenionen (Produkt wie k608: Cayley-Dickson)
import numpy as np
def cj(x): return [x[0]] + [-t for t in x[1:]]
def mul(x, y):
    n = len(x)
    if n == 1: return [x[0]*y[0]]
    h = n//2; a, b, c, dd = x[:h], x[h:], y[:h], y[h:]
    t1 = [p - q for p, q in zip(mul(a, c), mul(cj(dd), b))]
    t2 = [p + q for p, q in zip(mul(dd, a), mul(b, cj(c)))]
    return t1 + t2
n = 16
def unit(i): return [1 if k == i else 0 for k in range(n)]
def lop(x): return sp.Matrix(n, n, lambda i, j: mul(x, unit(j))[i])
def rop(x): return sp.Matrix(n, n, lambda i, j: mul(unit(j), x)[i])
L8 = lop(unit(8)); R8 = rop(unit(8))
G = -L8/2 - R8
J = L8.inv()*R8
CC = sp.diag(*([1]*8 + [-1]*8))
kb = [0, 8]
def core(M): return M.extract(kb, kb)
Gc = core(G); Cc = core(CC); Lc = core(L8*CC)
print("Kern: G =", Gc.tolist(), "; C =", Cc.tolist(), "; L8 =", core(L8).tolist(), "; J =", core(J).tolist())
# S3 = exp(pi/3 G): XT = S3.C ; auf dem Kern exp(t G) = Drehung um 3t/2
t = sp.symbols('t', real=True)
Gc2 = Gc
S3c = sp.simplify((sp.pi/3*Gc2).exp())
XTc = sp.simplify(S3c*Cc)
print("Kern: L8.C =", Lc.tolist(), "; X_T = exp(pi/3 G).C =", XTc.tolist())
# Zuordnung s<->1 (Index 0), e3<->e8 (Index 1), S<->C
Jv_e = even(Jv); vprime = sp.Matrix([1, -1])/r2; Jvp = 2*vprime*vprime.T - sp.eye(2)
print("Bedingte Zuordnung s<->1, e3<->e8, S<->C = diag(1,-1):  S|gerade Ebene =", even(S).tolist(), " == C|Kern:", even(S) == Cc)
print("  J_v|gerade Ebene =", Jv_e.tolist(), "  == L8.C|Kern:", Jv_e == Lc, "  (Achse 45 Grad)")
print("  J_v' (v' = (s-e3)/sqrt2, Achse 135) =", Jvp.tolist(), "  == X_T|Kern:", Jvp == XTc, "; X_T = -(L8.C):", XTc == -Lc)
print("  Antikommutator: {C,L8.C}|Kern =", (Cc*Lc + Lc*Cc).tolist(), " (wie {S,J_v}|gerade Ebene = 0)")
# 1/2 + J (H288): J auf dem Kern
Jvals = J.eigenvals()
print("H288: J = L8^-1 R8 Eigenwerte (16-dim):", Jvals, "; J|Kern =", core(J).tolist(), "; 1/2 + J|Kern =", (R(1, 2)*sp.eye(2) + core(J)).tolist())
Jd = J.extract([1, 9], [1, 9])
print("   J|Richtungsebene (e1,e9) =", Jd.tolist(), "; Spektrum 1/2+J (16-dim):", (R(1, 2)*sp.eye(16) + J).eigenvals())
print("   G = -L8(1/2+J):", sp.simplify(G + L8*(R(1, 2)*sp.eye(16) + J)) == sp.zeros(16))
print("   Unter der Zuordnung ist J|Kern = 1 (Identitaet), nicht J_v|gerade Ebene = [[0,1],[1,0]]: 1/2 + J -> 3/2 * 1, NICHT 1/2 + J_v.")
print("   Dagegen: 1/2 + L8.C|Kern =", (R(1, 2)*sp.eye(2) + Lc).tolist(), ", Spektrum", (R(1, 2)*sp.eye(2) + Lc).eigenvals(), " == Spektrum von 1/2 + J_v|gerade Ebene", (R(1, 2)*sp.eye(2) + Jv_e).eigenvals(), ": ", (R(1, 2)*sp.eye(2) + Lc) == (R(1, 2)*sp.eye(2) + Jv_e))
print("   Triade hat dritte Eigenrichtung d: J_v d = -d (1/2 + J_v = -1/2), Kern ist 2-dim: die zwei Portwerte 3/2, -1/2 der H288-Form J=+-1 (Kern/Richtungen) liegen im Kern dagegen nur als Eigenwerte der Spiegelung L8.C.")

print("\n=== Teil C: Datenkern (H380) ===")
c2 = sp.nsimplify(sp.Float('0.50000331', 20)); dc = sp.Float('7.62e-6', 10)
K0 = sp.Float('0.66666446', 20); dK = sp.Float('0.00000508', 10)
c2K = 1/(2*(3*K0 - 1)); sg = abs(-3/(2*(3*K0 - 1)**2))*dK
kdeg = sp.acos(sp.sqrt(c2K))*180/sp.pi
print("cos^2 k = 1/(2(3K-1)) =", sp.N(c2K, 10), "+-", sp.N(sg, 3), "; kappa =", sp.N(kdeg, 10), "Grad")
cos2k = 2*c2K - 1
Qd = 1 - 2/c2K
print("cos 2k =", sp.N(cos2k, 6), "; Kanalquotient Q = 1 - 2/cos^2k =", sp.N(Qd, 10), " (W: -3); Q+3 =", sp.N(Qd + 3, 4), " +-", sp.N(2/c2K**2*sg, 3), " (", sp.N((Qd + 3)/(2/c2K**2*sg), 3), "sigma)")
print("Rest/g^2 = -4 cos2k/cos^2k =", sp.N(-4*cos2k/c2K, 6), "; Rest/lambda^2 = -cos^2k cos2k =", sp.N(-c2K*cos2k, 6))
kk = sp.Float('44.99981', 12)*sp.pi/180
print("Gegenprobe mit kappa = 44,99981 Grad: cos^2 =", sp.N(sp.cos(kk)**2, 10), "; Q =", sp.N(1 - 2/sp.cos(kk)**2, 10), "; Rest/g^2 =", sp.N(-4*sp.cos(2*kk)/sp.cos(kk)**2, 6))
