"""H393 k621: Abbildung Kern span{e0,e8} -> gerade Triaden-Ebene (s,e3)? Vorab: Vorab_H393.md.
Konstruktionen: Triade/s/d/e3/S/v/J_v/P12/T_perp wie ../w_vektor_quelle_h384/k612_test_h384.py,
Kern/C16/L8 wie ../kernblock_z2_h392/k620_kern.py, Koide-Amplituden wie ../bilder_zusammen_h300/k517_test_h300.py (T2).
Aufruf aus diesem Ordner: python3 k621_test_h393.py > k621_out.txt"""
import itertools
import numpy as np, sympy as sp
r2 = sp.sqrt(2); R = sp.Rational
# ---------------- Sedenionen (Cayley-Dickson wie k612/k620)
def cj(x): return [x[0]] + [-t for t in x[1:]]
def mul(x, y):
    n = len(x)
    if n == 1: return [x[0]*y[0]]
    h = n//2; a, b, c, dd = x[:h], x[h:], y[:h], y[h:]
    t1 = [p - q for p, q in zip(mul(a, c), mul(cj(dd), b))]
    t2 = [p + q for p, q in zip(mul(dd, a), mul(b, cj(c)))]
    return t1 + t2
def unit(i): return [1 if k == i else 0 for k in range(16)]
L8 = sp.Matrix(16, 16, lambda i, j: mul(unit(8), unit(j))[i])
C16 = sp.diag(*([1]*8 + [-1]*8))
kb = [0, 8]
core = lambda M: M.extract(kb, kb)
L8c, Cc, LCc = core(L8), core(C16), core(L8*C16)
# ---------------- Triade (A,B,C)
S = sp.diag(1, 1, -1); P12 = sp.Matrix([[0,1,0],[1,0,0],[0,0,1]])
e1, e2, e3 = [sp.eye(3)[:, i] for i in range(3)]
s = (e1+e2)/r2; d = (e1-e2)/r2
v = sp.Matrix([1, 1, r2])/2
Jv = 2*v*v.T - sp.eye(3)
Bm = sp.Matrix.hstack(s, e3)
even = lambda M: sp.simplify(Bm.T*M*Bm)
Tperp = sp.Matrix([[0,0,1],[0,0,1],[1,1,0]])      # chi * T_{i perp} (spin-umklappend, H382), Koeffizient 1
Se, Jve, Te = even(S), even(Jv), even(Tperp)
print("="*100); print("H393 (k621)"); print("="*100)
print("Kern: C|Kern =", Cc.tolist(), "; L8|Kern =", L8c.tolist(), "; L8.C|Kern =", LCc.tolist(), "; {C,L8}|Kern =", (Cc*L8c+L8c*Cc).tolist())
print("Triade gerade Ebene (s,e3): S =", Se.tolist(), "; J_v =", Jve.tolist(), "; T_perp(Koeff. 1) =", Te.tolist(), "; T_perp d =", sp.simplify(Tperp*d).T.tolist())
print("  -> T_perp|gerade = sqrt2 * sigma_x ; J_v|gerade = sigma_x ; sigma_x = L8.C|Kern:", Jve == LCc, " ; S|gerade == C|Kern:", Se == Cc)

# ================= Teil A
print("\n=== Teil A: lineare Isometrien Phi: span{e0,e8} -> span{s,e3} ===")
th = sp.symbols('theta', real=True)
sols = []
for eps in (1, -1):
    O = sp.Matrix([[sp.cos(th), -sp.sin(th)], [sp.sin(th), sp.cos(th)]])*sp.diag(1, eps)
    eqs = []
    for M in (O*Cc*O.T - Se,):
        eqs += [sp.simplify(x) for x in M]
    cs = sp.solve([e_ for e_ in eqs if e_ != 0], th, dict=True) if any(e_ != 0 for e_ in eqs) else []
    print(f"  det {eps:+d}: Bedingung Phi C Phi^-1 = S|gerade: Loesungen theta =", [c[th] for c in cs])
    for c in cs:
        O1 = sp.simplify(O.subs(c))
        ok2 = sp.simplify(O1*LCc*O1.T - Jve) == sp.zeros(2)
        k45 = sp.Matrix([1, 1])/r2
        okv = [sp.simplify(O1*k45 - sg*sp.Matrix([1, 1])/r2) == sp.zeros(2, 1) for sg in (1, -1)]
        print(f"     Phi = {O1.tolist()} ; Phi(L8.C)Phi^-1 = J_v: {ok2} ; Phi((e0+e8)/sqrt2) = +v: {okv[0]}, = -v: {okv[1]}")
        sols.append((O1, ok2, okv))
good = [x for x in sols if x[1] and (x[2][0] or x[2][1])]
print("  Loesungsmenge von A (alle drei Bedingungen):", [x[0].tolist() for x in good], " Anzahl:", len(good))
print("  Nur C -> S:", [x[0].tolist() for x in sols], " (4 Vorzeichenmuster diag(+-1,+-1) falls theta in {0,pi} mit beiden det)")
# numerische Gegenprobe: Raster ueber theta und det
nsol = 0; found = []
for eps in (1, -1):
    for t in np.linspace(0, 2*np.pi, 7201)[:-1]:
        c_, s_ = np.cos(t), np.sin(t); O = np.array([[c_, -s_], [s_, c_]]) @ np.diag([1, eps])
        Cn = np.array(Cc.tolist(), float); LCn = np.array(LCc.tolist(), float); Sn = np.array(Se.tolist(), float); Jn = np.array(Jve.tolist(), float)
        if np.abs(O@Cn@O.T - Sn).max() < 1e-9 and np.abs(O@LCn@O.T - Jn).max() < 1e-9:
            w = O @ np.array([1, 1])/np.sqrt(2)
            if min(np.abs(w - np.array([1, 1])/np.sqrt(2)).max(), np.abs(w + np.array([1, 1])/np.sqrt(2)).max()) < 1e-9:
                found.append((eps, round(t, 4)))
print("  Raster (7200 Winkel x 2 Orientierungen): Loesungen (det, theta):", found)
print("  Vorzeichenfreiheit: Phi und -Phi (globales Vorzeichen, zwei Loesungen: theta = 0 und pi, beide det +1). Nach Wegnahme der Bedingung L8.C -> J_v bleiben 4 Loesungen diag(+-1,+-1).")
print("  Bedingte Alternative Phi(L8.C)Phi^-1 = J_v' (Achse 135 Grad, v'=(s-e3)/sqrt2): Phi = +-diag(1,-1); dann Phi((e0+e8)/sqrt2) = +-v', nicht +-v.")
print("  Phi ist eindeutig bis auf das globale Vorzeichen (+-1), Phi = +-(e0->s, e8->e3), Drehung/Spiegelung frei: nein. d hat kein Urbild (Kern 2-dim, Triade 3-dim).")

# ================= B2 M1
print("\n=== B2 / M1: Psi_perp ~ L8.Psi_s auf dem Kern ===")
print("  T_perp|gerade/sqrt2 = sigma_x = Spiegelung (det =", sp.det(Te/r2), ", Eigenwerte", (Te/r2).eigenvals(), ")")
print("  L8|Kern = Drehung um 90 Grad (det =", sp.det(L8c), ", Eigenwerte", L8c.eigenvals(), ") -> nicht konjugiert zu T_perp (reell: Det verschieden; komplex-unitaer: Eigenwerte +-i gegen +-1)")
print("  L8.C|Kern = sigma_x, Eigenwerte", LCc.eigenvals(), ": konjugiert zu T_perp/sqrt2 (gleich unter Phi = +-1) -- aber nur mit C <-> S, also die Setzung aus H384")
print("  Zerlegung: T_perp/sqrt2 = (L8.C)-Bild; L8-Bild = T_perp/sqrt2 . S =", sp.simplify(Te/r2*Se).tolist(), " = Rotation (L8|Kern):", sp.simplify(Te/r2*Se) == L8c)
# Hermitesche Hebung: [[0, L8^T],[L8,0]] auf (Kopie_s, Kopie_perp) je Kern 2-dim
HL = sp.Matrix(sp.BlockMatrix([[sp.zeros(2), L8c.T], [L8c, sp.zeros(2)]]))
print("  Hermitesche Hebung H_L = [[0,L8^T],[L8,0]] (4-dim, je Sonde ein Kerntripel): Eigenwerte", HL.eigenvals(), "; H_L^2 = 1:", sp.simplify(HL*HL) == sp.eye(4))
print("  -> 4-dim, nicht die 2-dim gerade Ebene; wirkt als sigma_x (x) 1 (Eigenwerte +-1, je 2). Ist H385-C-Kopplung V, keine Abbildung.")
print("  Bestand/H382: T_perp ist nur als 'T_i perp ~ sigma_x' gesetzt (H382 Gesetzt); keine Stelle gibt Psi_perp = L8 Psi_s. M1 im Bestand definiert: nein.")

# ================= B2 M2
print("\n=== B2 / M2: Generationen = Triade? Koide-Amplituden a_k = 1 + sqrt2 cos(delta + 2 pi k/3) ===")
dl = sp.symbols('delta', real=True)
a = [1 + r2*sp.cos(dl + 2*sp.pi*k/3) for k in range(3)]
sumA = sp.simplify(sum(a)); sumA2 = sp.simplify(sp.expand_trig(sum(x**2 for x in a)))
print("  Summe a_k =", sumA, "; Summe a_k^2 =", sumA2, " -> K = Sum m/(Sum sqrt m)^2 =", sp.simplify(sumA2/sumA**2), " fuer JEDES delta")
u = sp.Matrix([1, 1, 1])/sp.sqrt(3)
av = sp.Matrix(a)
gl = sp.simplify((u.T*av)[0]); fl = sp.simplify(sp.sqrt(sp.simplify(sp.expand_trig(av.dot(av) - gl**2))))
print("  Gleichanteil |<u|a>| =", gl, ", Schwankung |a - <u|a>u| =", fl, " -> Winkel zwischen a und u: 45 Grad fuer jedes delta (cos^2 = 1/2)")
fhat = sp.Matrix([sp.cos(dl + 2*sp.pi*k/3) for k in range(3)])*sp.sqrt(R(2, 3))
print("  Schwankungsrichtung f^(delta) = sqrt(2/3)(cos(delta+2 pi k/3))_k, <u|f>:", sp.simplify(sp.expand_trig((u.T*fhat)[0])), "; |f|^2:", sp.simplify(sp.expand_trig(fhat.dot(fhat))), " -> Ebene (u, f^(delta)) dreht mit delta")
print("  a/sqrt6 = (u + f^)/sqrt2 exakt:", sp.simplify(sp.expand_trig((av/sp.sqrt(6) - (u + fhat)/r2).norm())) == 0)
perms = list(itertools.permutations(range(3)))
names = "ABC"
def nums(dd):
    return [1 + np.sqrt(2)*np.cos(dd + 2*np.pi*k/3) for k in range(3)]
print("  Zuordnung pi: Generation k -> Sonde pi(k) (A,B,C); Amplitudenvektor in (A,B,C): x_{pi(k)} = a_k.")
print("  In (s,d,e3): s=(xA+xB)/sqrt2, d=(xA-xB)/sqrt2, e3=xC. Winkel in (s,e3) = atan2(e3, s) in Grad; d-Anteil = d^2/|x|^2")
cases = [("Elektron/Lepton delta=2/9", 2/9), ("delta=0", 0.0), ("delta=pi/12", np.pi/12)]
for nm, dd in cases:
    an = nums(dd)
    print(f"\n  --- {nm}: a_k = {np.round(an, 6).tolist()}, m_k/Sum m = {np.round(np.array(an)**2/6, 6).tolist()} (Summe {sum(x*x for x in an):.6f})")
    print("     Gewichte-Vektor v: (0.25, 0.25, 0.5), Abstand (L2) zu sortierten Koide-Gewichten:", round(float(np.linalg.norm(np.sort(np.array(an)**2/6) - np.array([.25, .25, .5]))), 6))
    print("     pi(k->Sonde)   x=(A,B,C)                         Winkel(s,e3)   d-Anteil   |<x|v>|^2/|x|^2")
    for p in perms:
        x = np.zeros(3)
        for k in range(3): x[p[k]] = an[k]
        sc = (x[0]+x[1])/np.sqrt(2); dc = (x[0]-x[1])/np.sqrt(2); ec = x[2]
        ang = np.degrees(np.arctan2(ec, sc)); dsh = dc**2/(x@x); ov = (x @ np.array([.5, .5, np.sqrt(2)/2]))**2/(x@x)
        print(f"     {str(p):13s} {np.round(x, 4).tolist()!s:34s} {ang:9.4f}     {dsh:8.5f}   {ov:8.5f}")
# symbolisch: Winkel als Funktion von delta und Zuordnung (C-Sonde = Generation c)
print("\n  Symbolisch: Zuordnung mit C = Generation c, {A,B} = die anderen zwei; tan(Winkel in (s,e3)) = a_c / ((a_i + a_j)/sqrt2) = a_c r2/(3 - a_c)")
for c in range(3):
    ac = a[c]; tn = sp.simplify(ac*r2/(3 - ac)); dsh = sp.simplify(sp.expand_trig(((a[(c+1)%3]-a[(c+2)%3])**2/2)/6))
    print(f"   c={c}: tan(Winkel) = {tn} ; d-Anteil = {dsh}")
print("  -> Winkel hat die Form atan(r2 a_c/(3-a_c)), Mass- und Zuordnungs-abhaengig; 45 Grad in (s,e3) <=> a_c = 3/(1+sqrt2) = ", sp.nsimplify(3/(1+r2)), "=", float(3/(1+r2)), " (cos(delta+2 pi c/3) =", sp.simplify((3/(1+r2) - 1)/r2), "=", float((3/(1+r2)-1)/r2), ")")
print("  Bedingung 'Amplitudenvektor ∝ v' = (1,1,sqrt2)t: a_A = a_B = t, a_C = sqrt2 t. Mit Sum a = 3 : t = 3/(2+sqrt2) =", float(3/(2+np.sqrt(2))), "; dann Sum a^2 = 4t^2 =", float(4*(3/(2+np.sqrt(2)))**2), "!= 6 (Koide-Bedingung Sum a^2 = 6)")
for sg in (1, -1):
    t = 3/(2 + sg*np.sqrt(2)); print(f"     a_C = {sg:+d}*sqrt2 t: t = {t:.6f}, Sum a^2 = {4*t*t:.6f} (soll 6): K = {4*t*t/9:.6f} (soll 2/3 = 0.666667)")
print("  K(v) fuer Massen m ∝ Amplitudenquadrate (1,1,2)/4: K = Sum m/(Sum sqrt m)^2 = 4/(2+sqrt2)^2 =", float(4/(2+np.sqrt(2))**2), " (oder 4/(2-sqrt2)^2 =", float(4/(2-np.sqrt(2))**2), ") != 2/3")
print("  Gewichte (1/4,1/4,1/2) = m_k/Sum m verlangt m ∝ (1,1,2); Koide-Familie hat Gewichte a_k^2/6 mit Sum a_k = 3: Suche numerisch alle delta, Zuordnung:")
best = []
for p in perms:
    for dd in np.linspace(0, 2*np.pi, 20001):
        an = np.array(nums(dd)); x = np.zeros(3)
        for k in range(3): x[p[k]] = an[k]
        w = x**2/6; best.append((np.abs(w - np.array([.25, .25, .5])).max(), p, dd))
best.sort(key=lambda t: t[0]); print("     kleinste max-Abweichung der Gewichte von (1/4,1/4,1/2):", round(best[0][0], 5), "bei Zuordnung", best[0][1], "delta =", round(best[0][2], 4), " (keine Nullstelle; Mindestabstand > 0)")
# delta, bei denen zwei Gewichte gleich sind
print("  Zwei gleiche Amplituden a_A = a_B (Voraussetzung fuer v): delta = -pi(i+j)/3 mod pi ; dann dritte Amplitude a_C und C/A-Verhaeltnis:")
for dd, lab in ((0.0, "delta=0"), (np.pi/3, "pi/3"), (np.pi/2, "pi/2")):
    an = np.array(nums(dd)); print(f"     {lab}: a = {np.round(an, 4).tolist()}, Verhaeltnisse a_k/a_max = {np.round(an/abs(an).max(), 4).tolist()} (v: 1,1,sqrt2 = 0.7071,0.7071,1)")
# Winkel zwischen v und u, f
print("  Winkel in 3D zwischen v und u:", float(sp.N(sp.acos((v.T*u)[0])*180/sp.pi)), "Grad; u in (s,e3): Winkel atan(1/sqrt2) =", float(np.degrees(np.arctan(1/np.sqrt(2)))), "Grad (nicht 45)")
print("  Bedingung: Koide 45 Grad = Winkel zwischen a und u (3-dim, jedes delta); Triade 45 Grad = Winkel von v zu s in (s,e3). Verschiedene Winkel in verschiedenen Ebenen.")

# ================= M3
print("\n=== B2 / M3: C7-Projektor / Abschluss ===")
print("  Bestand: P_C7 nur als abstrakter Projektor definiert (v470/10_sphaera_and_physics.tex:1958-1966, Tr(M16 P_C7) = 0 mod HC); keine Matrix im Bestand;")
print("  v5-research-layers.tex:2885: 'no native embedding of the three-mode selector into P_C7'; v4100:4247 (H115): P_C7 'a different operator' als Kompensator-Rang.")
print("  H383 (iii): U_C7 mit P = Sondenebene (A,B) ist Testannahme, Rang 1, w = e3: nur eps, kein g, chi. M3: keine Matrix -> nicht rechenbar, ausgewiesen.")
P = sp.diag(1, 1, 0)
print("  (Testannahme P = Sondenebene) [S,P] =", sp.simplify(S*P - P*S).tolist(), "; P S P =", (P*S*P).tolist(), "; keine Abbildung Kern -> Triade, da P in der Triade wirkt und der Kern in M16 (16-dim) liegt.")
print("\nFERTIG")
