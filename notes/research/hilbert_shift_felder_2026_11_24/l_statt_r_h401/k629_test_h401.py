"""H401 k629: L statt R?  Vorab: Vorab_H401.md.  Teile A (J auf S), B (Kantenstroeme, Woerterbuch), C (C, T1=X_T, J_B), D (Tabelle).  OHNE Urteil.
Aufruf: python3 k629_test_h401.py > k629_out.txt   (Pfade relativ; numpy).
Definitionen: Sedenionen wie k512/k628 (Cayley-Dickson, Wandprodukt); G = -1/2 L(e8) - R(e8); S = Kern(e0,e8) + 3 Richtungsebenen (e_n,e_{n+8}) (8-dim reell),
Lage N = (e1,e2,e4), Lage G = (e1,e2,e3?) mit e3 := Richtung von e1 e2 (k12).  C = diag(1^8,-1^8) (H395/H322; ein Automorphismus), K = volle Konjugation x -> xbar,
J_B = L8 C, X_T = exp(pi/3 G) C (H322), Jc = H290-Struktur (a,b) -> (-b,a), also e_k -> e_{k+8} (k<8), e_{k+8} -> -e_k."""
import itertools, collections
import numpy as np
np.set_printoptions(linewidth=200, suppress=True)
def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
def basis(i): v = np.zeros(16); v[i] = 1.0; return v
TT = np.array([[mul_rek(basis(i), basis(j)) for j in range(16)] for i in range(16)])
def mul(x, y): return np.tensordot(x, TT, 1).T @ y
rng = np.random.default_rng(629)
for _ in range(10):
    x, y = rng.normal(size=16), rng.normal(size=16); assert np.allclose(mul(x, y), mul_rek(x, y))
e = [basis(i) for i in range(16)]; E8 = e[8]
Lm = np.array([mul(E8, e[i]) for i in range(16)]).T; Rm = np.array([mul(e[i], E8) for i in range(16)]).T
Gm = -0.5 * Lm - Rm
Cm = np.diag([1.0] * 8 + [-1.0] * 8); Km = np.diag([1.0] + [-1.0] * 15)
JBm = Lm @ Cm
def Lop(x): return np.array([mul(x, e[i]) for i in range(16)]).T
def Rop(x): return np.array([mul(e[i], x) for i in range(16)]).T
def expm_antisym(A):
    w, V = np.linalg.eigh(1j * A); return (V @ np.diag(np.exp(-1j * w)) @ V.conj().T).real
def Sm(t): return expm_antisym(t * Gm)
Jc = np.zeros((16, 16))
for k in range(8): Jc[k + 8, k] = 1.0; Jc[k, k + 8] = -1.0
def com(a, b): return mul(a, b) - mul(b, a)
def idx(v): k = int(np.argmax(np.abs(v))); return k, int(np.sign(v[k]))
k12, s12 = idx(mul(e[1], e[2]))
LAGE = {"N keine Gerade (e1,e2,e4)": (1, 2, 4), f"G Gerade (e1,e2,e{k12})": (1, 2, k12)}
def space(ns):
    ii = [0, 8] + [k for n in ns for k in (n, n + 8)]
    Bm = np.zeros((len(ii), 16))
    for r, i in enumerate(ii): Bm[r, i] = 1
    return Bm
def inS(M, Bm): P = Bm.T @ Bm; return np.linalg.norm((np.eye(16) - P) @ M @ P)
def line_proj(Bm, k): return Bm[2 * k:2 * k + 2].T @ Bm[2 * k:2 * k + 2]
def classify(H):
    """H auf S (8x8 symmetrisch): komplexe Eigenwerte (je reell doppelt), Muster."""
    w = np.linalg.eigvalsh(H)[::2]; vals = sorted(set(np.round(w, 8)), reverse=True)
    mult = [int(np.sum(np.abs(w - x) < 1e-7)) for x in vals]
    single = [x for x, m in zip(vals, mult) if m == 1]; triple = [x for x, m in zip(vals, mult) if m == 3]
    tag = "anders"
    if len(single) == 1 and len(triple) == 1 and abs(triple[0]) > 1e-9:
        q = single[0] / triple[0]
        tag = "(3,-1^3)" if abs(q + 3) < 1e-7 else ("(3,1^3)" if abs(q - 3) < 1e-7 else f"Verh.{q:+.4f}")
    return [round(float(x), 6) for x in w], tag
def polar(M):
    """J = M (-M^2)^(-1/2) fuer antisymmetrisches M"""
    A = -M @ M; w, V = np.linalg.eigh(A); return M @ V @ np.diag(1 / np.sqrt(w)) @ V.T

print("=" * 110); print("H401 (k629): L statt R?  Python (numpy), Sedenionen 16-dim, S = Kern + 3 Richtungsebenen"); print("=" * 110)
dirs = [i for i in range(16) if i not in (0, 8)]
print(f"Vorpruefung: auf Richtungen max|L8-2G| = {np.abs((Lm-2*Gm)[np.ix_(dirs,dirs)]).max():.1e}, max|R8+2G| = {np.abs((Rm+2*Gm)[np.ix_(dirs,dirs)]).max():.1e}; Kern: L8 = R8 (max Diff {np.abs((Lm-Rm)[np.ix_([0,8],[0,8])]).max():.1e})")
print(f"G|Kern = -3/2 L8|Kern: {np.allclose(Gm[np.ix_([0,8],[0,8])], -1.5*Lm[np.ix_([0,8],[0,8])])}; G|Richtungen = +1/2 L8: {np.allclose(Gm[np.ix_(dirs,dirs)], 0.5*Lm[np.ix_(dirs,dirs)])}")
print(f"Jc (H290: (a,b)->(-b,a)) gegen L8: Kern Jc=L8: {np.allclose(Jc[np.ix_([0,8],[0,8])], Lm[np.ix_([0,8],[0,8])])}; Richtungen Jc=-L8: {np.allclose(Jc[np.ix_(dirs,dirs)], -Lm[np.ix_(dirs,dirs)])}, Jc=+L8: {np.allclose(Jc[np.ix_(dirs,dirs)], Lm[np.ix_(dirs,dirs)])}; G = -i/2 auf C^7 (=-Jc/2 ?): {np.allclose(Gm[np.ix_(dirs,dirs)], -0.5*Jc[np.ix_(dirs,dirs)])}, Kern -3i/2: {np.allclose(Gm[np.ix_([0,8],[0,8])], -1.5*Jc[np.ix_([0,8],[0,8])])}")
print(f"[L8,R8] auf ganz S16: max|L8R8-R8L8| = {np.abs(Lm@Rm-Rm@Lm).max():.2e}; Test S(t) L(e_i) S(-t) = L(u_t(e_i)) (H327a) fuer i=1, t=0.4: {np.allclose(Sm(0.4)@Lop(e[1])@Sm(-0.4), Lop(np.cos(0.4)*e[1]+np.sin(0.4)*e[9]))}; S R(e_1) S^-1 = R(u_t(e_1)): {np.allclose(Sm(0.4)@Rop(e[1])@Sm(-0.4), Rop(np.cos(0.4)*e[1]+np.sin(0.4)*e[9]))}  (D_theta ist mit L gebaut)")

print("\n##### TEIL A (blind): komplexe Strukturen J auf S, J^2=-1, [J,G]=0; Ablesung H = J G und -J G #####")
rowsA = []
def cand_ops(Bm):
    K = [0, 1]; ops = collections.OrderedDict()
    ops["L(e8)"] = Lm; ops["R(e8)"] = Rm; ops["Jc (H290-Struktur)"] = Jc
    ops["i_H295 := L(e8) (dasselbe i, C-linear, Phase = Algebra)"] = Lm
    ops["i_H295' := R(e8) (dasselbe i, C-linear, R/R)"] = Rm
    ops["i_H293 := -2G (antilinear)"] = -2 * Gm
    ops["i_H293' := +2G"] = 2 * Gm
    # Polarteil G/|G| auf S: |G|=sqrt(-G^2) auf S
    ops["Polarteil G/|G|"] = polar(Gm)
    return ops
def report(name, J16, Bm, lab):
    Js = Bm @ J16 @ Bm.T; Gs = Bm @ Gm @ Bm.T
    sq = np.abs(Js @ Js + np.eye(8)).max(); cm = np.abs(Js @ Gs - Gs @ Js).max(); leak = max(inS(J16, Bm), 0.0)
    parts = []
    for sg in (+1, -1):
        Hs = sg * Js @ Gs; w, tag = classify(0.5 * (Hs + Hs.T)); asym = np.abs(Hs - Hs.T).max()
        parts.append(f"{'+' if sg>0 else '-'}JG: EW {w}, Spur {np.trace(Hs)/2:+.4f} (komplex), Typ {tag}" + ("" if asym < 1e-9 else f" [Hs nicht symm. {asym:.1e}]"))
        rowsA.append((lab, name, sg, w, tag, sq < 1e-9, cm < 1e-9))
    print(f"  {name}: |J^2+1|max = {sq:.1e}, |[J,G]|max = {cm:.1e}, Leck aus S = {leak:.1e} -> J^2=-1: {sq<1e-9}, [J,G]=0: {cm<1e-9}\n      " + "\n      ".join(parts))
for lname, ns in LAGE.items():
    Bm = space(ns); print(f"\n--- Lage {lname} ---")
    for nm, J in cand_ops(Bm).items(): report(nm, J, Bm, lname)
    # Familie aM = aL+bR, normiert (polar) und kombiniert: J(a,b)
    print("  Familie J(a,b) = polar(aL + bR) (stichprobenhaft; |a|=|b| ist singulaer: aL+bR verschwindet dann auf Kern oder Richtungen, ausgelassen):")
    rr = np.random.default_rng(7); pairs = [(1, 0), (0, 1), (1, 0.5), (1, -0.5), (-1, 0.5), (-1, -0.5)] + [tuple(rr.normal(size=2)) for _ in range(6)]
    seen = collections.Counter()
    for a, b in pairs:
        Jf = polar(Bm @ (a * Lm + b * Rm) @ Bm.T); Gs = Bm @ Gm @ Bm.T
        sq = np.abs(Jf @ Jf + np.eye(8)).max(); cm = np.abs(Jf @ Gs - Gs @ Jf).max()
        Hs = Jf @ Gs; w, tag = classify(0.5 * (Hs + Hs.T))
        # Vorzeichen auf Kern (L=R) und Richtungen (L=-R) relativ zu L
        sk = np.sign(a + b); sd = np.sign(a - b)
        seen[(int(sk), int(sd), tag)] += 1
        print(f"    (a,b) = ({a:+.3f},{b:+.3f}): J^2=-1 {sq<1e-9}, [J,G]=0 {cm<1e-9}; Kern-Vorz. {int(sk):+d}*L, Richt.-Vorz. {int(sd):+d}*L; JG EW {w} Typ {tag}")
    print("    Zusammenfassung (Kernvorzeichen*L, Richtungsvorzeichen*L, Typ): " + str(dict(seen)) + "  (die Familie kollabiert auf vier Vorzeichenwahlen, da L=R auf Kern, L=-R auf Richtungen)")
    # k628-Ebenenmischungen: Ebene k mit L oder R
    print("  Ebenen-gemischte J (Kern=L=R; Ebene k: L oder R), J G Typ:")
    for s in itertools.product((-1, 1), repeat=3):
        J = np.zeros((16, 16))
        for k in range(4):
            Pk = line_proj(Bm, k); Op = Lm if (k == 0 or s[k-1] == -1) else Rm; J += Pk @ Op @ Pk
        Js = Bm @ J @ Bm.T; Gs = Bm @ Gm @ Bm.T; w, tag = classify(0.5 * (Js @ Gs + (Js @ Gs).T))
        print(f"    Ebenen {''.join('L' if x==-1 else 'R' for x in s)}: J^2=-1 {np.abs(Js@Js+np.eye(8)).max()<1e-9}, [J,G]=0 {np.abs(Js@Gs-Gs@Js).max()<1e-9}, JG Typ {tag}")

# ------------------------------------------------------------------ B
print("\n\n##### TEIL B (blind): Kantenstroeme H293/H295, Pruefgleichung, sigma, Woerterbuch ##### ")
def algebra3():
    edges = [(0, 1), (1, 2), (0, 2)]; Jg = []
    for a, b in edges: M = np.zeros((3, 3), complex); M[a, b] = 1j; M[b, a] = -1j; Jg.append(M)
    CF = {}
    for x in range(3):
        for y in range(3):
            if x == y: continue
            Cc = Jg[x] @ Jg[y] - Jg[y] @ Jg[x]
            CF[(x, y)] = [np.real(np.trace((1j * Jg[g]).conj().T @ Cc)) / 2.0 for g in range(3)]
    return edges, CF
EDG, CF = algebra3()
def u(th, q): return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])
def resid(U, sigma, I2):
    Y = [0.5 * com(U[a], U[b]) for (a, b) in EDG]; Ls, Rs = [], []
    for (x, y), coef in CF.items():
        Ls.append(com(Y[x], Y[y])); Rs.append(sigma * sum(c * (I2 @ Y[g]) for g, c in enumerate(coef)))
    Ls, Rs = np.array(Ls), np.array(Rs); lam = np.sum(Ls * Rs) / np.sum(Rs * Rs)
    return float(np.sum((Ls - lam * Rs) ** 2) / np.sum(Ls ** 2)), float(lam)      # Rest^2 relativ, lambda
def fieldU(D, trip, Iph):
    U0 = [u(2 * np.pi * k / 3, trip[k]) for k in range(3)]
    return [np.cos(D) * x + np.sin(D) * (Iph @ x) for x in U0]
def loes(U, I2):
    return [sg for sg in (1, -1) if resid(U, sg, I2)[0] < 1e-9 and resid(U, sg, I2)[1] > 0]
def cases_of(trip):
    for perm in itertools.permutations(trip):
        for sg in itertools.product((1, -1), repeat=3): yield tuple(s * e[i] for s, i in zip(sg, perm))
D0 = np.pi / 12
TRIP = {"N (e1,e2,e4)": (1, 2, 4), f"G (e1,e2,e{k12})": (1, 2, k12)}
IPH = {"L(e8)": Lm, "R(e8)": Rm}; IAL = {"L(e8)": Lm, "R(e8)": Rm, "+2G": 2 * Gm, "-2G": -2 * Gm}
print("B1: loesende sigma (Rest=0, lambda>0) bei delta = pi/12, ueber alle 48 Faelle je Lage (6 Reihenfolgen x 8 Vorzeichen). Phase = exp(delta*Iph), Algebra-i = I2.")
BR = {}
for lab, trip in TRIP.items():
    for pn, Iph in IPH.items():
        for an, Ial in IAL.items():
            cnt = collections.Counter(str(loes(fieldU(D0, cs, Iph), Ial)) for cs in cases_of(trip))
            BR[(lab, pn, an)] = dict(cnt)
            art = ("C-linear (gleiches i fuer Phase und Algebra)" if pn == an else "antilinear/gemischt" if an in ("L(e8)", "R(e8)") else "i = +-2G (H293, nur auf Richtungen i^2=-1)")
            print(f"  Lage {lab}: Phase {pn}, Algebra {an} [{art}]: {dict(cnt)}")
print("\nB2: Pruefgleichung ueber delta (Lage N, Fall e1,e2,e4 positiv): relativer Rest^2, lambda, Vergleich cos^2(6 delta), 2 sin(6 delta); fuer sigma=+1 und -1")
for lab, trip in (("N", (e[1], e[2], e[4])), ("G", (e[1], e[2], s12 * e[k12]))):
    print(f"  Lage {lab}:")
    for pn, an in (("L(e8)", "L(e8)"), ("R(e8)", "R(e8)"), ("L(e8)", "R(e8)"), ("R(e8)", "L(e8)"), ("L(e8)", "+2G"), ("R(e8)", "+2G")):
        for d in (np.pi / 12, 0.2, 0.37):
            U = fieldU(d, trip, IPH[pn]); out = []
            for sg in (1, -1):
                r2, lm = resid(U, sg, IAL[an]); out.append(f"sigma={sg:+d}: Rest^2 = {r2:.6f}, lambda = {lm:+.6f}, sigma*lambda = {sg*lm:+.6f}")
            print(f"    Phase {pn}/Alg {an}, delta = {d:.4f}: " + " | ".join(out) + f"   [cos^2 6d = {np.cos(6*d)**2:.6f}, 2 sin 6d = {2*np.sin(6*d):+.6f}]")
print("\nB3: Verhaeltnis Kern : Richtung der Ablesung J G (aus Teil A) und Phasen unter exp(delta J): Kern/Richtungsdrehung")
Kk = [0, 8]; Dd = [1, 9]
for nm, J in (("L(e8)", Lm), ("R(e8)", Rm)):
    gk = (J @ Gm)[np.ix_(Kk, Kk)]; gd = (J @ Gm)[np.ix_(Dd, Dd)]
    ek = np.real(np.trace(gk)) / 2; ed = np.real(np.trace(gd)) / 2
    dk = Gm[np.ix_(Kk, Kk)]; dd = Gm[np.ix_(Dd, Dd)]
    # Drehsinn unter G: Kern e0->? Richtungsebene e1->?
    print(f"  J = {nm}: JG auf Kern {ek:+.4f}, auf Richtung {ed:+.4f}, Verhaeltnis Kern:Richtung = {ek/ed:+.4f}; exp(d J) dreht e0->e8 um {'+' if (J[8,0]>0) else '-'}d, e1->e9 um {'+' if J[9,1]>0 else '-'}d  (exp(delta L): u(phi)->u(phi-delta) (k512), R: +delta)")

# ------------------------------------------------------------------ C
print("\n\n##### TEIL C (blind): C, K, T1 = X_T, J_B auf der L- und R-Ablesung #####")
XT = Sm(np.pi / 3) @ Cm
def conjop(T, M): return T @ M @ np.linalg.inv(T)
print(f"C16 = diag(1^8,-1^8): Automorphismus der Sedenionen: {all(np.allclose(Cm@mul(x,y), mul(Cm@x,Cm@y)) for x,y in [(rng.normal(size=16),rng.normal(size=16)) for _ in range(5)])}; K (volle Konjugation) Antiautomorphismus K(xy)=K(y)K(x): {all(np.allclose(Km@mul(x,y), mul(Km@y,Km@x)) for x,y in [(rng.normal(size=16),rng.normal(size=16)) for _ in range(5)])}")
print(f"C L8 C = -L8: {np.allclose(Cm@Lm@Cm, -Lm)}; C R8 C = -R8: {np.allclose(Cm@Rm@Cm, -Rm)}; C G C = -G: {np.allclose(Cm@Gm@Cm, -Gm)}")
print(f"K L8 K = R(xbar=-e8) = -R8: {np.allclose(Km@Lm@Km, -Rm)}; K R8 K = -L8: {np.allclose(Km@Rm@Km, -Lm)}; K G K = L8 + R8/2 (= -G'?): {np.allclose(Km@Gm@Km, Lm+0.5*Rm)};  K G K = -G: {np.allclose(Km@Gm@Km, -Gm)}  (K tauscht L und R, aber G nicht -> -G)")
print(f"X_T = S(pi/3) C: X_T^2 = 1: {np.allclose(XT@XT, np.eye(16))}; X_T G X_T^-1 = -G: {np.allclose(conjop(XT,Gm), -Gm)}; X_T L8 X_T^-1 = -L8: {np.allclose(conjop(XT,Lm), -Lm)}; X_T R8 X_T^-1 = -R8: {np.allclose(conjop(XT,Rm), -Rm)}")
print(f"J_B = L8 C: J_B^2 = +1: {np.allclose(JBm@JBm, np.eye(16))}; J_B L8 J_B^-1 = -L8: {np.allclose(conjop(JBm,Lm), -Lm)}, = +L8: {np.allclose(conjop(JBm,Lm), Lm)}, = -R8: {np.allclose(conjop(JBm,Lm), -Rm)}, = +R8: {np.allclose(conjop(JBm,Lm), Rm)}; J_B G J_B^-1 = -G: {np.allclose(conjop(JBm,Gm), -Gm)}")
print(f"  Kern: J_B|K = sigma_x (45 Grad-Spiegelung): {np.allclose(JBm[np.ix_(Kk,Kk)], [[0,1],[1,0]])}, C|K = diag(1,-1) (0 Grad): {np.allclose(Cm[np.ix_(Kk,Kk)], np.diag([1,-1]))}, X_T|K = ? {np.round(XT[np.ix_(Kk,Kk)],6).tolist()}")
print("\nC-Wirkung auf die Ablesungen M_L = L8 G und M_R = R8 G (16x16) und deren Einschraenkung auf S (Lage N):")
Bm = space((1, 2, 4)); ML = Lm @ Gm; MR = Rm @ Gm
ops = {"C": Cm, "K": Km, "X_T": XT, "J_B": JBm, "J_B C = L8": Lm}
def eqs(A, B): 
    return [t for t, ok in (("=", np.allclose(A, B)), ("= -", np.allclose(A, -B))) if ok]
def s_spec(M): 
    Ms = Bm @ M @ Bm.T; return classify(0.5 * (Ms + Ms.T))
for nm, T in ops.items():
    Ti = np.linalg.inv(T); a = T @ ML @ Ti; b = T @ MR @ Ti
    print(f"  {nm}: T M_L T^-1: auf S Spektrum/Typ {s_spec(a)}, gleich +-M_L: {eqs(a, ML)}, gleich +-M_R: {eqs(a, MR)}; T M_R T^-1: {s_spec(b)}, gleich +-M_R: {eqs(b, MR)}, +-M_L: {eqs(b, ML)}")
print("  Spektren M_L, M_R auf S:", s_spec(ML), s_spec(MR), "; -M_L, -M_R:", s_spec(-ML), s_spec(-MR))
print("  Gibt es eine orthogonale Aehnlichkeit M_L ~ M_R auf S? (Spektren verschieden, also nein; gleiche Typen nur fuer -M_R ~ ... :", s_spec(ML)[1], "vs", s_spec(MR)[1], ")")
# Welche Operation macht L8 -> R8 ?  Auf Richtungen Vorzeichen, auf Kern nichts: Test T = diag(+1 Kern, -1 Richtungen-e_{n+8}) ...
Cd = np.diag([1.0, 1.0] + [1.0] * 14); Td = np.eye(16)
for i in dirs:
    if i >= 8 and i != 8: Td[i, i] = -1.0
print(f"Hilfsoperator T_d = C auf Richtungen, 1 auf Kern ({{e0,e8}} fest): T_d L8 T_d = ? -R8 auf Richtungen und -L8 auf Kern?: nicht Automorphismus; Test T_d L8 T_d = R8 auf S(N): {np.allclose(Bm@(Td@Lm@Td)@Bm.T, Bm@Rm@Bm.T)}")
print("Kern-Winkel: L=R auf dem Kern; J_B|K = sigma_x (45 Grad), C|K = diag(1,-1) (0 Grad); der Tausch L<->R aendert den Kern nicht (nur die Richtungen: L8=-R8 dort).")
print("T1 aus H322: im Repo als X_T = S(pi/3) C (v5-r04.10 (a), k550) auffindbar; hier so verwendet.  Hand von D_theta (H345): D_theta = d0 + sum L(u_theta e_i) d_i + L(e8) d_8, also mit L gebaut (Konstruktion), S(t)L(e_i)S(-t) = L(u_t e_i) (siehe oben).")

# ------------------------------------------------------------------ D
print("\n\n##### TEIL D: Tabelle J x (Bestand | C-linear | Lesart A/B | Typ | Bezug) #####")
def typ(name, lab="N keine Gerade (e1,e2,e4)", sg=+1):
    r = [x for x in rowsA if x[0] == lab and x[1] == name and x[2] == sg]
    return r[0][4] if r else "?"
def okk(name, lab="N keine Gerade (e1,e2,e4)"):
    r = [x for x in rowsA if x[0] == lab and x[1] == name and x[2] == 1]
    return f"J^2=-1:{r[0][5]}, [J,G]=0:{r[0][6]}" if r else "?"
print(f"Zusatz: Jc = R(e8) auf ganz S16? {np.allclose(Jc[np.ix_(Kk+dirs,Kk+dirs)], Rm[np.ix_(Kk+dirs,Kk+dirs)])} (H290-Struktur i=e8 mit (a,b)->(-b,a) ist als Operator R(e8), nicht L(e8)); T_d G T_d = -G auf S(N)? {np.allclose(Bm@(Td@Gm@Td)@Bm.T, -Bm@Gm@Bm.T)}; T_d (L G) T_d = R G auf S(N)? {np.allclose(Bm@(Td@ML@Td)@Bm.T, Bm@MR@Bm.T)}, = -R G? {np.allclose(Bm@(Td@ML@Td)@Bm.T, -Bm@MR@Bm.T)}")
print("| J | im Bestand? | C-linear (gleiches i fuer Phase+Algebra, sigma) | Lesart (Verh. Kern:Richtung) | Typ (+JG / -JG) | Bezug |")
print("|---|---|---|---|---|---|")
sg = lambda lab, pn, an: BR[(lab, pn, an)]
LN, LG = list(TRIP)[0], list(TRIP)[1]
tbl = [("L(e8)", "ja: H267 T1 (G=-3/2 L8 Kern, +1/2 L8 Richtungen), H288, D_theta mit L gebaut (H327a numerisch)", f"ja, Paar L/L: sigma N {sg(LN,'L(e8)','L(e8)')}, G {sg(LG,'L(e8)','L(e8)')}", "A, -3", "S5/H345: Hand von D_theta = L; Z2: C, X_T, J_B vertauschen mit L-Ablesung (C L C = -L)"),
       ("R(e8)", "G enthaelt R8; als Ablesung-J nicht als eigener Bau", f"ja, Paar R/R: sigma N {sg(LN,'R(e8)','R(e8)')}, G {sg(LG,'R(e8)','R(e8)')} (gleiche Loesung wie L/L)", "B, +3", "S(t)R(e_i)S(-t) != R(u_t e_i); K tauscht L8 <-> -R8"),
       ("Jc (H290: e8=i, (a,b)->(-b,a))", "ja (H290) als Operator = R(e8) auf S", "= R/R", "B, +3", "G = -i/2 auf C^7, -3i/2 Kern mit diesem i"),
       ("-2G (H293)", "ja, auf Kern J^2=-9 (nur Richtungen J^2=-1)", f"gemischt/antilinear: Phase L, Alg -2G: N {sg(LN,'L(e8)','-2G')}", "Verh. +9 (JG)", "i^2=-1 nur auf Richtungen"),
       ("Polarteil G/|G|", "abgeleitet, = -L8 Kern, +L8 Richtungen", "nicht eines der beiden Paare", "Kern/Richtung +3 mit Vorz. (-3/2:-1/2)", "J_polar G = -G^2/|G| negativ semidefinit")]
for nm, a, b, c, d in tbl:
    ro = [x for x in rowsA if x[0].startswith("N ") and x[1].startswith(nm.split(' ')[0].replace('Jc','Jc').replace('-2G','i_H293')) and x[2] in (1, -1)]
    ty = "/".join(sorted({x[4] for x in ro})) if ro else "?"
    print(f"| {nm} | {a} | {b} | {c} | {ty} | {d} |")
print("Ende k629.")
