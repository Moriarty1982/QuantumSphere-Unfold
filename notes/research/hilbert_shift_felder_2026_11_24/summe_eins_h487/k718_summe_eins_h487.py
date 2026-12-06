"""k718 (Test H487): Warum ist die Summe der Zaehlung gleich 1?  Vorab: Vorab_H487.md.
Aufruf aus diesem Ordner:  python3 k718_summe_eins_h487.py > k718_out.txt
Kein Urteil, nur Zahlen/Reste. Wiederverwendet (relativ zum Skript): Hilfsfunktionen aus k712, sk_space aus k713 (wie k716/k717).

KONVENTION (durchgehend): Substitution mit A:  (f o A)(x) = f(A x)  [comp_c(A)].  Die Variante 'f o A^-1' wird zusaetzlich angegeben.
  Kern-Ebene (x0, xe), u = x0 + xe, v = x0 - xe, S = [[0,1],[1,0]] = J_B auf dem Kern.  Eine Linearform l (Zeilenvektor) wird zu l o A = l A:
  Eigenvektor der Substitution = LINKS-Eigenvektor von A.  Lie-Ableitung lie_matrix(M): f -> sum_a d_a f (M x)_a  (Fluss f(e^{sM}x))."""
import os, time
import numpy as np
import mpmath as mp
import sympy as sp

HIER = os.path.dirname(os.path.abspath(__file__))
_k712 = open(os.path.join(HIER, "..", "seitentausch_frametausch_h481", "k712_seitentausch_frametausch_h481.py")).read()
exec(_k712.split("def run(")[0], globals())
_k713 = open(os.path.join(HIER, "..", "multiplett_enden_h482", "k713_multiplett_enden_h482.py")).read()
exec("def sk_space" + _k713.split("def sk_space", 1)[1].split("K3 = {}", 1)[0], globals())
T0 = time.time()
np.set_printoptions(precision=6, suppress=True, linewidth=170)
mp.mp.dps = 30
x0, xe = sp.symbols('x0 xe')
Sh = sp.Matrix([[0, 1], [1, 0]])
R2 = sp.Rational


def MS(M):
    return M.applyfunc(lambda z: sp.simplify(sp.expand(z.rewrite(sp.exp)))).tolist()

print("=" * 100); print("H487 (k718)  Warum ist die Summe der Zaehlung gleich 1?"); print("=" * 100)
print("KONVENTION: (f o A)(x) = f(A x); Linearform u = x0+xe = Zeile (1,1), v = x0-xe = Zeile (1,-1); u o A = (1,1) A (Links-Eigenvektor). Variante f o A^-1 jeweils mit angegeben.")

# ============================================================ K1
print("\n" + "=" * 100 + "\nK1(a): Sum_{k>=1} N q^k = 1, q = e^{-2 eta}  (sympy exakt)\n" + "=" * 100)
N_, q_, eta_, t_ = sp.symbols('N q eta t', positive=True)
f_q = sp.summation(N_ * q_ ** sp.Symbol('k', integer=True, positive=True), (sp.Symbol('k', integer=True, positive=True), 1, sp.oo))
f_q = sp.simplify(f_q)
print(f"  Summe (sympy, |q|<1): Sum_k N q^k = {f_q}")
print(f"  gesammelt: N q/(1-q) = {sp.simplify(N_ * q_ / (1 - q_))}; Differenz {sp.simplify(f_q - N_*q_/(1-q_))}")
qsol = sp.solve(sp.Eq(N_ * q_ / (1 - q_), 1), q_)
print(f"  Loesung N q/(1-q) = 1  ->  q = {qsol}")
eta_of_N = sp.simplify(-sp.log(qsol[0]) / 2)
tanh_of_N = sp.simplify(sp.tanh(eta_of_N).rewrite(sp.exp))
print(f"  eta = -(1/2) ln q = {eta_of_N};  tanh eta = {tanh_of_N}")
tq = sp.simplify((1 - qsol[0]) / (1 + qsol[0]))
print(f"  tanh eta aus q: (1-q)/(1+q) = {tq}   (soll N/(N+2): Differenz {sp.simplify(tq - N_/(N_+2))})")
print("  Tabelle N: q, eta, tanh eta (exakt / numerisch)")
for Nn in (1, 2, 3, 4):
    qn = R2(1, Nn + 1); en = sp.log(Nn + 1) / 2; tn = sp.simplify((1 - qn) / (1 + qn))
    print(f"    N={Nn}: q = {qn}, eta = (1/2) ln {Nn+1} = {float(en):.12f}, tanh eta = {tn} = {float(tn):.12f}; Kontrolle Sum N q^k = {sp.summation(Nn*qn**sp.Symbol('k', integer=True, positive=True), (sp.Symbol('k', integer=True, positive=True), 1, sp.oo))}; tanh(eta) numerisch {float(sp.tanh(en)):.12f}")
print("  Aequivalenzen (q = e^{-2 eta}, th = tanh eta):")
ee = sp.symbols('ee', positive=True)
th = sp.symbols('th', positive=True)
fq_th = sp.simplify((N_ * q_ / (1 - q_)).subs(q_, (1 - th) / (1 + th)))
print(f"    Sum_{{k>=1}} N q^k  mit q = (1-th)/(1+th):  {fq_th}   (Behauptung der Vorab-Notiz/Aufgabe N(1-th)/(2 th): Differenz {sp.simplify(fq_th - N_*(1-th)/(2*th))})")
print(f"    q/(1-q) bei q = e^(-2 eta) (symbolisch): {sp.simplify((sp.exp(-2*eta_)/(1-sp.exp(-2*eta_))).rewrite(sp.coth))};  Kontrolle (1-th)/(2 th) bei th=tanh eta: Rest {sp.simplify(((sp.exp(-2*eta_)/(1-sp.exp(-2*eta_))) - (1-sp.tanh(eta_))/(2*sp.tanh(eta_))).rewrite(sp.exp))}")
print(f"    Gesamtgewicht 1 + Sum N q^k = 2  <=>  Sum N q^k = 1  (triviale Umformung); Anteil k=0: 1/(1+Sum) = 1/2 <=> Sum = 1.")
print(f"    Sum = 1 <=> N (1-th)/(2 th) = 1 <=> th = N/(N+2)  [Loesung: {sp.solve(sp.Eq(N_*(1-th)/(2*th), 1), th)}]")
print(f"    Verhaeltnis angeregt:Grundzustand (1-th)/th = 2/N bei Sum=1: ={sp.simplify(((1-th)/th).subs(th, N_/(N_+2)))}; fuer N=2: {sp.simplify(((1-th)/th).subs(th, R2(1,2)))} (nur N=2 gleich 1).")
print(f"    Gesamtgewicht allgemein 1 + N(1-th)/(2th); Anteil k=0 = {sp.simplify(1/(1 + N_*(1-th)/(2*th)))}; bei th=N/(N+2): {sp.simplify((1/(1 + N_*(1-th)/(2*th))).subs(th, N_/(N_+2)))}")
f1 = N_ * q_ / (1 - q_)
print(f"    Pol von 1/(1-f), f = N q/(1-q): 1/(1-f) = {sp.simplify(1/(1-f1))}; Nenner-Nullstellen in q: {sp.solve(sp.denom(sp.together(1/(1-f1))), q_)}  (N+1 q = 1: q = 1/(N+1)); weitere Singularitaet q = 1 (Rand von f)")

print("\n" + "=" * 100 + "\nK1(b): g = 1/2 + S = (sqrt3/2) S exp(eta S), eta = (1/2) ln 3\n" + "=" * 100)
g = R2(1, 2) * sp.eye(2) + Sh
etaS = sp.log(3) / 2
cand = sp.sqrt(3) / 2 * Sh * (sp.cosh(etaS) * sp.eye(2) + sp.sinh(etaS) * Sh)
cand_exp = sp.sqrt(3) / 2 * Sh * (Sh * etaS).exp()
print(f"  g = {g.tolist()}; (sqrt3/2) S (cosh eta 1 + sinh eta S) - g = {MS(cand - g)}")
print(f"  (sqrt3/2) S exp(eta S) (sympy-exp der Matrix) - g = {MS(cand_exp - g)}")
print(f"  cosh eta = {sp.simplify(sp.cosh(etaS).rewrite(sp.exp))}, sinh eta = {sp.simplify(sp.sinh(etaS).rewrite(sp.exp))}, tanh eta = {sp.simplify(sp.tanh(etaS).rewrite(sp.exp))}; artanh(1/2) - (1/2) ln 3 = {sp.simplify(sp.atanh(R2(1,2)).rewrite(sp.log) - etaS)}")
print(f"  Eigensystem von g (Spaltenvektoren, g v = lam v): {g.eigenvects()}")
print(f"  Eigensystem von g^T (= Links-Eigenvektoren: l g = lam l): {g.T.eigenvects()}")
print("  Links-Eigenvektoren: (1,1) g = (3/2)(1,1) -> u o g = (3/2) u;  (1,-1) g = (-1/2)(1,-1) -> v o g = (-1/2) v.  (g symmetrisch: Rechts- = Links-Eigenvektor.)")
gi = g.inv()
print(f"  g^-1 = {gi.tolist()}; Eigenwerte {gi.eigenvals()} (u: 2/3, v: -2)")
print("  Substitution f o g auf u^k, v^k (sympy exakt): Faktor und |Faktor_v / Faktor_u|; Variante f o g^-1")
uu, vv = x0 + xe, x0 - xe
for k in range(1, 9):
    out = []
    for lab, A in (("f o g", g), ("f o g^-1", gi)):
        xs_ = A * sp.Matrix([x0, xe])
        sub = {x0: xs_[0], xe: xs_[1]}
        fu = sp.expand(uu ** k); fv = sp.expand(vv ** k)
        iu = sp.expand(fu.subs(sub, simultaneous=True)); iv = sp.expand(fv.subs(sub, simultaneous=True))
        cu = sp.simplify(iu / fu); cv = sp.simplify(iv / fv)
        out.append(f"{lab}: u^{k} -> {cu} u^{k}, v^{k} -> {cv} v^{k}, |v/u| = {sp.simplify(abs(cv) / abs(cu))}")
    print(f"  k={k}: " + "; ".join(out))
print("  Erwartung 3^{-k} (f o g) bzw. 3^{k} (f o g^-1):  " + ", ".join(f"3^-{k}={R2(1,3**k)}" for k in (1, 2, 8)))

print("\n" + "=" * 100 + "\nK1(c): Sum_{k>=1} N 3^{-k}\n" + "=" * 100)
kk = sp.Symbol('kk', integer=True, positive=True)
for Nn in (1, 2, 3):
    print(f"  N={Nn}: {sp.summation(Nn * R2(1, 3) ** kk, (kk, 1, sp.oo))}  (= N/2)")

print("\n" + "=" * 100 + "\nK1(d): g_a = a 1 + S, 0<a<1\n" + "=" * 100)
a_ = sp.symbols('a', positive=True)
ga = a_ * sp.eye(2) + Sh
print(f"  Eigenwerte von g_a: {ga.eigenvals()}; Eigenvektoren (1,1): a+1, (1,-1): a-1")
ch = sp.symbols('ch', positive=True)
# g_a = c S exp(eta S) = c (sinh eta + S cosh eta): c sinh = a, c cosh = 1 -> tanh eta = a
print(f"  g_a = c S exp(eta S) = c (sinh eta 1 + cosh eta S): c cosh = 1, c sinh = a  ->  tanh eta = a, c = 1/cosh eta = sqrt(1-a^2).  Rapiditaet eta_a = artanh a = {sp.atanh(a_).rewrite(sp.log)}")
chk = sp.sqrt(1 - a_**2) * (sp.sinh(sp.atanh(a_)) * sp.eye(2) + sp.cosh(sp.atanh(a_)) * Sh)
print(f"  Kontrolle: sqrt(1-a^2)(sinh(artanh a) 1 + cosh(artanh a) S) - g_a = {MS(chk - ga)}")
qa = sp.simplify((1 - a_) / (1 + a_))
print(f"  q_a = |(a-1)/(a+1)| = (1-a)/(1+a) = {qa};  e^{{-2 artanh a}} = {sp.simplify(sp.exp(-2*sp.atanh(a_)).rewrite(sp.log))};  q_a^2 = {sp.simplify(qa**2)}")
Na = sp.simplify(sp.solve(sp.Eq(f1.subs(q_, qa), 1), N_)[0])
print(f"  Sum_k N q_a^k = 1  ->  N(a) = {Na}   (Erwartung 2a/(1-a): Differenz {sp.simplify(Na - 2*a_/(1-a_))})")
print(f"  N(1/2) = {Na.subs(a_, R2(1,2))}; N(1/3) = {Na.subs(a_, R2(1,3))}; N(a=2/3) = {Na.subs(a_, R2(2,3))}")
eq = sp.Eq(Na, 2 * a_ + 1)
sols = sp.solve(eq, a_)
print(f"  N = 2a+1:  {sp.simplify(Na)} = 2a+1  ->  Loesungen a = {sols}  (Polynom: {sp.factor(sp.together(Na - (2*a_+1)))})")
print(f"  Davon in (0,1): {[s_ for s_ in sols if 0 < s_ < 1]}; negativ/ausserhalb: {[s_ for s_ in sols if not (0 < s_ < 1)]}")
q2 = ((1 - a_) / (1 + a_)) ** 2
Na2 = sp.simplify(sp.solve(sp.Eq(f1.subs(q_, q2), 1), N_)[0])
print(f"  Variante q = ((1-a)/(1+a))^2: N(a) = {Na2}; N(1/2) = {Na2.subs(a_, R2(1,2))} ; mit N=2a+1: Loesungen a = {sp.solve(sp.Eq(Na2, 2*a_+1), a_)}")
print(f"  Variante q = ((1-a)/(1+a))^2 bei a=1/2: q = {q2.subs(a_, R2(1,2))}; Sum N q^k = N/8 = 1 -> N = 8; mit N=2: Summe {sp.summation(2*R2(1,9)**kk, (kk,1,sp.oo))}")

# ============================================================ K2
print("\n" + "=" * 100 + "\nK2: Turm n=4 (k<=5), n=8 (k<=3), numerisch\n" + "=" * 100)


def comp_c(A, n, Ms, idx):
    N = len(Ms); P = np.zeros((N, N), dtype=complex)
    lin = []
    for i in range(n):
        lin.append({tuple(1 if q == j else 0 for q in range(n)): A[i, j] for j in range(n) if A[i, j] != 0})
    one = {tuple([0] * n): 1.0 + 0j}
    for j, m in enumerate(Ms):
        p = one
        for i in range(n):
            for _ in range(m[i]):
                p = pmul(p, lin[i])
        for mon_, cc in p.items():
            if cc != 0:
                P[idx[mon_], j] += cc
    return P


def lin_coeffs(t0, k):
    p = sp.Poly(sp.expand((xe - t0 * x0) ** k), x0, xe)
    return np.array([complex(p.coeff_monomial(x0 ** (k - i) * xe ** i)) for i in range(k + 1)])


def restr_rows(n, Ms):
    rows = {}
    for j, m in enumerate(Ms):
        if all(m[a_] == 0 for a_ in range(n) if a_ not in (0, n // 2)):
            rows[j] = m[n // 2]
    return rows


def prop(img, ref):
    cfac = np.vdot(ref, img) / np.vdot(ref, ref)
    rest = np.linalg.norm(img - cfac * ref) / max(np.linalg.norm(img), 1e-300)
    return cfac, rest


def evs(M):
    ev = np.linalg.eigvals(M)
    ev = sorted(ev, key=lambda z: (round(z.real, 6), round(z.imag, 6)))
    out = []
    for z in ev:
        s = f"{z.real:+.6f}" + (f"{z.imag:+.6f}i" if abs(z.imag) > 1e-9 else "")
        out.append(s)
    # gruppieren
    from collections import Counter
    c = Counter(out)
    return ", ".join(f"{s} (x{m})" if m > 1 else s for s, m in c.items())


def restrict(Cop, B, tol=1e-8):
    """Operator Cop auf Unterraum mit Spalten B: Invarianzrest und Matrix."""
    Bp = np.linalg.pinv(B)
    M = Bp @ Cop @ B
    rest = np.abs(Cop @ B - B @ M).max()
    return M, rest


for n_, ks in ((4, range(1, 6)), (8, range(1, 4))):
    L_, R_ = LRe(n_); Ge = -0.5 * L_ - R_
    C_ = np.diag([1.0] * (n_ // 2) + [-1.0] * (n_ // 2)); JB = L_ @ C_
    h = n_ // 2; ki = [0, h]; di = [q for q in range(n_) if q not in ki]
    I_ = np.eye(n_)
    JR = np.linalg.solve(L_, R_)
    gB = 0.5 * I_ + JB; gR = 0.5 * I_ + JR
    print("\n" + "-" * 100 + f"\n n={n_}\n" + "-" * 100)
    print(f"  K2(a) J_R = L(e)^-1 R(e):  Rest ||G + L(e)(1/2 + J_R)||_max = {np.abs(Ge + L_ @ gR).max():.2e};  ||J_R^2 - 1|| = {np.abs(JR @ JR - I_).max():.2e}; ||J_B^2 - 1|| = {np.abs(JB @ JB - I_).max():.2e}")
    print(f"     J_R: Kernblock (Indizes 0,{h}) = {JR[np.ix_(ki, ki)].tolist()}; Kopplung Kern->Richtungen max|.| = {np.abs(JR[np.ix_(di, ki)]).max():.2e}, Richtungen->Kern = {np.abs(JR[np.ix_(ki, di)]).max():.2e}")
    print(f"     J_R: Richtungsblock {len(di)}x{len(di)}: Eigenwerte {evs(JR[np.ix_(di, di)])}; Block = -1? max|Block + 1| = {np.abs(JR[np.ix_(di, di)] + np.eye(len(di))).max():.2e}; Eigenwerte Kernblock {evs(JR[np.ix_(ki, ki)])}; Gesamtspektrum J_R: {evs(JR)}")
    print(f"     J_B: Kernblock = {JB[np.ix_(ki, ki)].tolist()}; Kopplung Kern<->Richtungen max|.| = {np.abs(JB[np.ix_(di, ki)]).max():.2e}, {np.abs(JB[np.ix_(ki, di)]).max():.2e}; Richtungsblock Eigenwerte {evs(JB[np.ix_(di, di)])}; Gesamtspektrum J_B: {evs(JB)}")
    print(f"     ||[J_R, J_B]||_max = {np.abs(JR @ JB - JB @ JR).max():.3e}")
    D = (JR - JB)[:, ki]
    u_, s_, vh_ = np.linalg.svd(D)
    nul = vh_[(s_ > 1e-9).sum():].conj().T
    print(f"     Vektoren x in Kern (Koordinaten x0, xe) mit J_R x = J_B x: Loesungsraum Dim {nul.shape[1]}; Basis (Spalten, Koordinaten (x0,xe)): {np.round(nul.real, 6).T.tolist()}  Singulaerwerte {np.round(s_, 6).tolist()}")
    # allgemein: J_R x = x = J_B x (+1), und J_R x = J_B x im ganzen Raum
    Dfull = JR - JB
    uf, sf, vf = np.linalg.svd(Dfull); nf = vf[(sf > 1e-9).sum():].conj().T
    print(f"     J_R x = J_B x im ganzen Raum: Dim {nf.shape[1]}")
    for lam in (+1.0, -1.0):
        Mst = np.vstack([JR - lam * I_, JB - lam * I_])
        us, ss, vs = np.linalg.svd(Mst); ns = vs[(ss > 1e-9).sum():].conj().T
        print(f"     gemeinsame Eigenvektoren zum Eigenwert {lam:+.0f} (J_R x = J_B x = {lam:+.0f} x): Dim {ns.shape[1]}; Basis (Spalten transponiert): {np.round(ns.real, 5).T.tolist()}")
    for nm, Jm in (("J_R", JR), ("J_B", JB)):
        for lam in (+1.0, -1.0):
            us, ss, vs = np.linalg.svd(Jm - lam * I_); ns = vs[(ss > 1e-9).sum():].conj().T
            print(f"     Eigenraum {nm} zum Eigenwert {lam:+.0f}: Dim {ns.shape[1]}")
    # linke Eigenvektoren (Linearformen) von g_R und g_B
    for nm, gm in (("g_B = 1/2 + J_B", gB), ("g_R = 1/2 + J_R", gR)):
        w_, Vl = np.linalg.eig(gm.T)
        print(f"     {nm}: Eigenwerte {evs(gm)}")
    # linear forms of g_R: left eigenvectors with support
    w_, Vl = np.linalg.eig(gR.T)
    print("     g_R Links-Eigenvektoren (Linearformen, Eigenwert: Traeger Kern/Richtung):")
    for i in range(n_):
        vec = Vl[:, i]
        sk_ = np.abs(vec[ki]).max(); sd_ = np.abs(vec[di]).max()
        print(f"        lam = {w_[i].real:+.6f}{w_[i].imag:+.6f}i : Gewicht Kern {sk_:.3f}, Richtungen {sd_:.3f}")

    # Lie-Ableitung G, G_B
    GB = -L_ @ gB
    print(f"  K2(d) G_B := -L(e)(1/2 + J_B): ||G_B - G||_max = {np.abs(GB - Ge).max():.4f}; G_B = -1/2 L(e) + C: Rest {np.abs(GB - (-0.5*L_ + C_)).max():.2e} (L(e)^2 = -1: Rest {np.abs(L_@L_ + I_).max():.1e})")
    print(f"     Spektrum G: {evs(Ge)}")
    print(f"     Spektrum G_B: {evs(GB)}")
    print(f"     Kernblock G = {np.round(Ge[np.ix_(ki, ki)], 6).tolist()}, Eigenwerte {evs(Ge[np.ix_(ki, ki)])}; Kernblock G_B = {np.round(GB[np.ix_(ki, ki)], 6).tolist()}, Eigenwerte {evs(GB[np.ix_(ki, ki)])}")
    print(f"     G_B Kern-Spur {np.trace(GB[np.ix_(ki, ki)]):.3e}, det {np.linalg.det(GB[np.ix_(ki, ki)]):.6f} (det<0 reelle Eigenwerte: Schub)")
    print(f"     Richtungsblock G: Eigenwerte {evs(Ge[np.ix_(di, di)])}; Kern<->Richtungen Kopplung G: {np.abs(Ge[np.ix_(di, ki)]).max():.2e}, {np.abs(Ge[np.ix_(ki, di)]).max():.2e}")

    for k in ks:
        d = sk_space(n_, k); Ms = d["Ms"]; idx = d["idx"]; Ck = d["Ck"].astype(complex)
        d_ = np.ones(n_, dtype=complex); d_[h:] = 1j
        Vin = np.linalg.inv(np.diag(d_))
        Wk = comp_c(Vin, n_, Ms, idx) @ Ck
        rows = restr_rows(n_, Ms)
        Pm = np.zeros((k + 1, len(Ms)), dtype=complex)
        for j, i in rows.items():
            Pm[i, j] = 1.0
        Pw = Pm @ Wk
        rk = int((np.linalg.svd(Pw, compute_uv=False) > 1e-9).sum())
        print(f"\n  --- n={n_}, k={k}: dim S_k = {Ck.shape[1]}, dim W_k = {Wk.shape[1]}, Rang Kern-Einschraenkung W_k -> Sym^k(x0,xe): {rk}")

        def frame(t0):
            tgt = lin_coeffs(t0, k)
            cvec, *_ = np.linalg.lstsq(Pw, tgt, rcond=None)
            ex = np.abs(Pw @ cvec - tgt).max()
            return Wk @ cvec, ex
        # P-Zustaende: F_{+1} = (xe - x0)^k = (-v)^k, F_{-1} = (xe + x0)^k = u^k
        Fm, exm = frame(-1.0); Fp, exp_ = frame(+1.0)
        print(f"      P-Zustaende in W_k (Fortsetzung): u^k = (xe+x0)^k [t0=-1] Existenzrest {exm:.1e}; (-v)^k = (xe-x0)^k [t0=+1] Existenzrest {exp_:.1e}")
        for nm, gm in (("g_B", gB), ("g_R", gR)):
            for lab, Aop in ((f"f o {nm}", gm), (f"f o {nm}^-1", np.linalg.inv(gm))):
                Cg = comp_c(Aop, n_, Ms, idx)
                # (b)/(c) auf W_k
                Mw, rw = restrict(Cg, Wk)
                line = f"      {lab}: W_k invariant? Rest {rw:.1e}"
                if rw < 1e-7:
                    line += f"; Eigenwerte auf W_k: {evs(Mw)}"
                if nm == "g_B":
                    outp = []
                    for pn, Fs, sgn in (("u^k", Fm, -1), ("(-v)^k", Fp, +1)):
                        img = Cg @ Fs
                        cf, rs = prop(img, Fs)
                        outp.append(f"{pn}: Faktor {cf.real:+.8f}{cf.imag:+.1e}i, Rest {rs:.2e}")
                    cu = prop(Cg @ Fm, Fm)[0]; cv = prop(Cg @ Fp, Fp)[0]
                    line += "; P-Zustaende: " + "; ".join(outp) + f"; |v-Faktor/u-Faktor| = {abs(cv)/abs(cu):.8f} (3^-k = {3.0**-k:.8f}, 3^k = {3.0**k:.4f})"
                print(line)
                if nm == "g_R":
                    outp = []
                    for pn, Fs in (("u^k", Fm), ("(-v)^k", Fp)):
                        cf, rs = prop(Cg @ Fs, Fs)
                        outp.append(f"{pn}: Faktor {cf.real:+.8f}{cf.imag:+.1e}i, Rest {rs:.2e}")
                    print("        P-Zustaende (W_k, Kern-Fortsetzung) unter " + lab + ": " + "; ".join(outp))
                    Ms_, rs_ = restrict(Cg, Ck)
                    line = f"        auf S_k (Koeffizienten-Raum Ck): invariant? Rest {rs_:.1e}"
                    if rs_ < 1e-7:
                        line += f"; Eigenwerte auf S_k: {evs(Ms_)}"
                    print(line)
        # (c) reine Richtungs-Potenzen x_a^k : f o g_R
        Cgr = comp_c(gR, n_, Ms, idx)
        print(f"      (c) reine Richtungs-Potenzen x_a^k unter f o g_R (a in Richtungskoordinaten): Zeile a von g_R:")
        for a in di:
            j = Ms.index(tuple(k if q == a else 0 for q in range(n_)))
            col = Cgr[:, j]
            tgt = np.zeros(len(Ms), dtype=complex); tgt[j] = 1
            cf, rs = prop(col, tgt)
            print(f"        x_{a}^{k}: g_R-Zeile = {np.round(gR[a].real, 4).tolist()}; Bild proportional zu x_{a}^{k}? Faktor {cf.real:+.6f}, relativer Rest {rs:.2e}")
        # Eigenwerte g_R mit Linearform-Potenzen: l^k fuer Links-Eigenvektoren l mit Traeger nur in Richtungen
        w_, Vl = np.linalg.eig(gR.T)
        info = []
        for i in range(n_):
            vec = Vl[:, i]
            sk_ = np.abs(vec[ki]).max(); sd_ = np.abs(vec[di]).max()
            tr = "Kern" if sd_ < 1e-8 else ("Richtungen" if sk_ < 1e-8 else "gemischt")
            info.append((tr, w_[i]))
        kern_ev = sorted({round(w.real, 6) for tr, w in info if tr == "Kern"}); dir_ev = sorted({round(w.real, 6) for tr, w in info if tr == "Richtungen"})
        print(f"        g_R-Linearformen: Eigenwerte Kern-getragen {kern_ev}, Richtungs-getragen {dir_ev}, gemischt {[round(w.real,6) for tr,w in info if tr=='gemischt']}")
        if kern_ev and dir_ev:
            lk = max(kern_ev, key=abs); ld = dir_ev[0] if len(dir_ev) == 1 else max(dir_ev, key=abs)
            print(f"        Verhaeltnis Richtung : Kern je Grad k={k}: ({ld})^k : ({lk})^k = {ld**k:+.6f} : {lk**k:+.6f}; Betrag {abs(ld/lk)**k:.8f} (3^-k = {3.0**-k:.8f})")
        # Lie-Ableitung G auf S_k
        LGc = lie_matrix(Ge, n_, Ms, idx).astype(complex)
        MG, rG = restrict(LGc, Ck)
        evG = np.linalg.eigvals(MG) if rG < 1e-7 else np.array([np.nan])
        print(f"      Lie-Ableitung rho(G) (f -> sum d_a f (G x)_a) auf S_k: invariant? Rest {rG:.1e}; Eigenwerte {evs(MG) if rG < 1e-7 else 'n/a'}; max|Im| = {np.max(np.abs(evG.imag)):.6f}, max|Re| = {np.max(np.abs(evG.real)):.6f}; (3k/2 = {1.5*k})")
        # Ladung der Richtungs-Linearform: Eigenwerte von G auf Richtungen
        eg_dir = np.linalg.eigvals(Ge[np.ix_(di, di)]); eg_k = np.linalg.eigvals(Ge[np.ix_(ki, ki)])
        mdir = np.max(np.abs(eg_dir.imag)); mk = np.max(np.abs(eg_k.imag)); rdir = np.max(np.abs(eg_dir.real)); rk_ = np.max(np.abs(eg_k.real))
        print(f"        G-Eigenwerte Richtungen: max|Im| {mdir:.6f}, max|Re| {rdir:.6f} -> Ladung der Richtungs-Potenz (Einzelkoordinate) k*max|Im| = {k*mdir:.6f} (k/2 = {k/2}); Kern: max|Im| {mk:.6f}, max|Re| {rk_:.6f}")
        if k * mdir > 0:
            print(f"        Verhaeltnis (groesste |Ladung| auf S_k) : (Richtungs-Potenz) = {np.max(np.abs(evG.imag))/(k*mdir):.6f} (erwartet 3)")

# ============================================================ K3
print("\n" + "=" * 100 + "\nK3: Zaehlsummen bei q = 1/3 (mpmath, 30 Stellen / exakt)\n" + "=" * 100)
mp.mp.dps = 30
third = mp.mpf(1) / 3
KMAX = 400


def ssum(fn):
    return mp.nsum(fn, [1, mp.inf]) if False else mp.fsum(fn(k) for k in range(1, KMAX))


items = {}
items["N=1"] = lambda k: third ** k
items["N=2"] = lambda k: 2 * third ** k
items["N=3"] = lambda k: 3 * third ** k
items["N=k+1"] = lambda k: (k + 1) * third ** k
items["N=2*ceil(k/2)"] = lambda k: 2 * ((k + 1) // 2) * third ** k
items["N=ceil(k/2)"] = lambda k: ((k + 1) // 2) * third ** k
items["2*3^-sqrt(k(k+2))"] = lambda k: 2 * mp.mpf(3) ** (-mp.sqrt(k * (k + 2)))
items["2*3^-(k+1)"] = lambda k: 2 * mp.mpf(3) ** (-(k + 1))
items["2*3^-(sqrt(k(k+2))/sqrt3)"] = lambda k: 2 * mp.mpf(3) ** (-mp.sqrt(k * (k + 2)) / mp.sqrt(3))
exact = {"N=1": R2(1, 2), "N=2": R2(1), "N=3": R2(3, 2), "N=k+1": sp.summation((kk + 1) * R2(1, 3) ** kk, (kk, 1, sp.oo)),
         "N=2*ceil(k/2)": sp.summation(2 * sp.ceiling(kk / 2) * R2(1, 3) ** kk, (kk, 1, sp.oo)) if False else R2(9, 8),
         "N=ceil(k/2)": R2(9, 16), "2*3^-(k+1)": sp.summation(2 * R2(1, 3) ** (kk + 1), (kk, 1, sp.oo))}
# exakte Kontrolle der ceil-Summen via Gruppierung k=2m-1, 2m
mm_ = sp.Symbol('mm', integer=True, positive=True)
ex_c2 = sp.summation(2 * mm_ * (R2(1, 3) ** (2 * mm_ - 1) + R2(1, 3) ** (2 * mm_)), (mm_, 1, sp.oo))
ex_c1 = sp.summation(mm_ * (R2(1, 3) ** (2 * mm_ - 1) + R2(1, 3) ** (2 * mm_)), (mm_, 1, sp.oo))
print(f"  exakte ceil-Summen (Paare k=2m-1,2m): 2*ceil(k/2): {sp.simplify(ex_c2)}; ceil(k/2): {sp.simplify(ex_c1)}")
exact["N=2*ceil(k/2)"] = sp.simplify(ex_c2); exact["N=ceil(k/2)"] = sp.simplify(ex_c1)
sums = {}
for nm, fn in items.items():
    sm = ssum(fn); sums[nm] = sm
    print(f"  Sum_{{k>=1}} {nm:28s} = {mp.nstr(sm, 25):>30s}   |Sum - 1| = {mp.nstr(abs(sm - 1), 5):>10s}   exakt: {exact.get(nm, '(keine geschlossene Form)')}")
print("  Zaehlungen mit |Sum - 1| < 1e-12 (q = 1/3):")
print("    " + (", ".join(nm for nm, sm in sums.items() if abs(sm - 1) < mp.mpf('1e-12')) or "keine"))
# Register: x aus der Casimir-Zaehlung
def zaehl_mp(Nlist, dps=30):
    mp.mp.dps = dps
    fk = [mp.sqrt(mp.mpf(k) * (k + 2) / 3) for k in range(1, len(Nlist) + 1)]
    def Sx(x):
        lx = mp.log(x)
        return mp.fsum(Nlist[k] * mp.e ** (fk[k] * lx) for k in range(len(Nlist)) if Nlist[k] != 0) - 1
    lo, hi = mp.mpf('1e-6'), mp.mpf('0.999999')
    for _ in range(120):
        mid = (lo + hi) / 2
        if Sx(mid) > 0:
            hi = mid
        else:
            lo = mid
    x = (lo + hi) / 2
    gam = -mp.log(x, 2)
    q = (gam - 1) / (gam + 1)
    return x, gam, mp.sqrt(q)


xs, gam_s, BETA_mp = zaehl_mp([2] * 400)
print(f"\n  Register-Zaehlregel (x = 2^-gamma_L, a_k = sqrt(k(k+2)/3), N=2, Summe=1): x = {mp.nstr(xs, 20)}, gamma_L = {mp.nstr(gam_s, 20)}")
chk_sum = mp.fsum(2 * xs ** mp.sqrt(mp.mpf(k) * (k + 2) / 3) for k in range(1, 401))
print(f"    Kontrollsumme = {mp.nstr(chk_sum, 25)}; 1/3 = {mp.nstr(third, 15)}")
print("    Effektiver Faktor zwischen aufeinanderfolgenden Graden: x^(a_{k+1}-a_k):")
ak = lambda k: mp.sqrt(mp.mpf(k) * (k + 2) / 3)
for k in range(1, 7):
    print(f"      k={k}->{k+1}: a_k = {mp.nstr(ak(k), 12)}, a_(k+1) = {mp.nstr(ak(k+1), 12)}, Delta a = {mp.nstr(ak(k+1)-ak(k), 12)}, Faktor = {mp.nstr(xs ** (ak(k+1)-ak(k)), 12)};  Faktor - 1/3 = {mp.nstr(xs ** (ak(k+1)-ak(k)) - third, 6)}")
print(f"      k->oo: Delta a -> 1/sqrt3 = {mp.nstr(1/mp.sqrt(3), 12)}; Faktor x^(1/sqrt3) = {mp.nstr(xs ** (1/mp.sqrt(3)), 15)}; Differenz zu 1/3: {mp.nstr(xs ** (1/mp.sqrt(3)) - third, 6)}")
print(f"      numerisch k=1000: x^(a_1001-a_1000) = {mp.nstr(xs ** (ak(1001)-ak(1000)), 15)}")
print("    Spin 0 (k=0, ein Zustand, Gewicht 1) gegen Summe ab k>=1 (=1): Anteil k=0 = 1/(1+1) = 0.5 bei N=2, q=1/3 (exakt).")

# ============================================================ K5
print("\n" + "=" * 100 + "\nK5: Kontrolle\n" + "=" * 100)
BETA = float(BETA_mp)
half_ln3 = mp.log(3) / 2
print(f"  N=2, Casimir-Flaeche^2 = k(k+2)/3: beta = {BETA:.7f} ({mp.nstr(BETA_mp, 15)}); |beta - 0.5494056| = {abs(BETA - 0.5494056):.2e}")
print(f"  1/2 ln 3 = {mp.nstr(half_ln3, 15)}; artanh(1/2) = {mp.nstr(mp.atanh(mp.mpf(1)/2), 15)}; Differenz {mp.nstr(half_ln3 - mp.atanh(mp.mpf(1)/2), 5)}; beta_sym - 1/2 ln 3 = {mp.nstr(BETA_mp - half_ln3, 8)}")
print(f"\nLaufzeit {time.time() - T0:.1f} s\nEnde k718.")
