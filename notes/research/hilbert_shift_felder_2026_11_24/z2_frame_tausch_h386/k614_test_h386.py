"""H386 k614: Folgt Z2 (Kern bei 45 Grad) aus der Frame-Gleichberechtigung S1, also 'Kern fest unter J_B'? Vorab: Vorab_H386.md.
Aufruf aus diesem Ordner: python3 k614_test_h386.py > k614_out.txt   (Laufzeit einige Minuten, B3-Fluss)
Konstruktion (Sedenionen, L8, R8, G = -L8/2 - R8, J = L8^-1 R8, C, K, S(t)) wie k608b/k613/k550:
(a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)); e8 = Einheit Nr. 8 (0-basiert).
r63-Konvention (k332/k333): V = mu_A A + mu_B B + a A^2 + b A B + c B^2, A = phi^2, B = chi^2 (phi = cos th, chi = sin th),
a = lambda_A, b = kappa, c = lambda_B; J-symmetrisch: c = a; Kruemmung bei pi/4: 2(2a - b).
"""
import itertools, subprocess, sys
import numpy as np
import sympy as sp
from scipy.linalg import expm
from scipy.integrate import solve_ivp

N = 16; KER = [0, 8]; DIR = [i for i in range(N) if i not in KER]
DEG = 180 / np.pi
def conj(x):
    y = -x.copy(); y[0] = x[0]; return y
def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])
E = np.eye(N); I = np.eye(N)
LB = [np.array([mul(E[i], E[k]) for k in range(N)]).T for i in range(N)]
RB = [np.array([mul(E[k], E[i]) for k in range(N)]).T for i in range(N)]
L8, R8 = LB[8], RB[8]
G = -0.5 * L8 - R8
Jm = np.linalg.inv(L8) @ R8
C = np.diag([1.0] * 8 + [-1.0] * 8)
KK = np.diag([1.0] + [-1.0] * 15)
S = lambda t: expm(t * G)
nrm = np.linalg.norm
def blk(M, idx): return M[np.ix_(idx, idx)]
def leak(M, idx):
    o = [i for i in range(N) if i not in idx]
    return max(nrm(M[np.ix_(o, idx)]), nrm(M[np.ix_(idx, o)]))
def axis_plus(B2):
    """Achse (Grad mod 180) des +1-Eigenvektors einer 2x2-Spiegelung; None sonst"""
    if nrm(B2 @ B2 - np.eye(2)) > 1e-9 or abs(np.linalg.det(B2) + 1) > 1e-9: return None
    w, v = np.linalg.eig(B2); k = int(np.argmin(abs(w - 1)))
    return float(np.degrees(np.arctan2(v[1, k].real, v[0, k].real)) % 180)

print("Konstruktion: L8^2 + 1 auf S: Rest %.1e; [L8,R8] = 0: Rest %.1e; G L8 = L8 G: Rest %.1e; Kern invariant unter L8,R8,G,C,K: Leck max %.1e" %
      (nrm(L8 @ L8 + I), nrm(L8 @ R8 - R8 @ L8), nrm(G @ L8 - L8 @ G), max(leak(M, KER) for M in (L8, R8, G, C, KK))))
print("G|Kern =", np.round(blk(G, KER), 12).tolist(), " = -3/2 L8|Kern:", nrm(blk(G, KER) + 1.5 * blk(L8, KER)) < 1e-12, "; J|Kern =", np.round(blk(Jm, KER), 12).tolist())

# ---------------- Kandidaten fuer 'J' ----------------
cands = {
    "JB  = L8.C  (H385, r02.3)": L8 @ C,
    "J63a = L8.K (r63: psi -> U conj(psi), U = e8, volle Konjugation K, links)": L8 @ KK,
    "J63b = R8.K (r63, rechts: psi -> conj(psi) U)": R8 @ KK,
    "R8.C (k608 B1b)": R8 @ C,
}
print("\n=== Teil A1: r63-J (psi -> U conj(psi)) gegen J_B = L8.C ===")
for nm, M in cands.items():
    b = blk(M, KER)
    print(f"[{nm}] Kernblock {np.round(b, 12).tolist()}; Kern-Spiegelung, feste Achse (+1) {axis_plus(b)} Grad; J^2 = 1 auf S: Rest {nrm(M @ M - I):.2e}; J^2 = 1 auf Kern: {nrm(b @ b - np.eye(2)):.1e}; Kern invariant: Leck {leak(M, KER):.1e}")
print("Kern: L8.K == L8.C:", nrm(blk(cands['J63a = L8.K (r63: psi -> U conj(psi), U = e8, volle Konjugation K, links)'] - cands['JB  = L8.C  (H385, r02.3)'], KER)) < 1e-14,
      "; R8.K == L8.C auf Kern:", nrm(blk(cands['J63b = R8.K (r63, rechts: psi -> conj(psi) U)'] - cands['JB  = L8.C  (H385, r02.3)'], KER)) < 1e-14)
D = cands['J63a = L8.K (r63: psi -> U conj(psi), U = e8, volle Konjugation K, links)'] - cands['JB  = L8.C  (H385, r02.3)']
cols = [i for i in range(N) if nrm(D[:, i]) > 1e-12]
print("J63a - J_B auf S: Frobenius %.3f, verschieden auf den Basisvektoren e_i, i =" % nrm(D), cols, "(= e1..e7: K kehrt dort das Vorzeichen um, C nicht; gleich auf Kern und e9..e15)")
Dr = cands['J63b = R8.K (r63, rechts: psi -> conj(psi) U)'] - cands['JB  = L8.C  (H385, r02.3)']
print("J63b - J_B auf S: Frobenius %.3f; verschieden auf e_i, i =" % nrm(Dr), [i for i in range(N) if nrm(Dr[:, i]) > 1e-12])
# ursprueglich oktonionisch: U = e_i (i=1..7), Ebene {1,U}
print("Oktonionische Lesart: U = e_i in Im O: J_i = L_i.K auf span{1,e_i}:")
for i in range(1, 8):
    Ji = LB[i] @ KK; b = blk(Ji, [0, i])
    print(f"   i={i}: Block {np.round(b, 12).tolist()}, Achse {axis_plus(b)} Grad, Leck aus Ebene {leak(Ji, [0, i]):.1e}") if i in (1, 7) else None
print("   (alle i gleich: Block [[0,1],[1,0]]; Fixachse 45 Grad = theta = pi/4 der Runde r63; U = e8 in der Kernlesart der Gegenwart)")
# A2: Phase
rng = np.random.default_rng(614)
JBk = blk(L8 @ C, KER)
worst = 0.0; ang = []
for _ in range(2000):
    z = rng.normal(size=2); zc = z[0] + 1j * z[1]          # Identifikation 1 -> 1, e8 -> i (i := L8|Kern)
    Jz = (JBk @ z); Jzc = Jz[0] + 1j * Jz[1]
    # Antilinearitaet J(e^{ib} z) = e^{-ib} J(z):
    b = rng.uniform(0, 2 * np.pi); zb = np.exp(1j * b) * zc; Jb = JBk @ np.array([zb.real, zb.imag]); Jbc = Jb[0] + 1j * Jb[1]
    worst = max(worst, abs(Jbc - np.exp(-1j * b) * Jzc))
    # fester Vertreter: beta = pi/4 - arg z
    beta = np.pi / 4 - np.angle(zc); zf = np.exp(1j * beta) * zc; Jf = JBk @ np.array([zf.real, zf.imag]); Jfc = Jf[0] + 1j * Jf[1]
    ang.append(abs(Jfc - zf))
    # C-Erwartungswert des festen Vertreters
    ang[-1] = max(ang[-1], abs(np.array([zf.real, zf.imag]) @ blk(C, KER) @ np.array([zf.real, zf.imag])))
print("\n=== Teil A2: Antilinearitaet und feste Vertreter ===")
print("J_B(e^{ib} z) = e^{-ib} J_B(z) auf dem Kern (i := L8): max Abweichung %.1e (2000 Zufallsfaelle)" % worst)
print("Fester Vertreter pro Strahl (Phase beta = pi/4 - arg z): max |J z_f - z_f| und |<z_f, C z_f>|: %.1e  -> jeder Strahl hat einen J_B-festen Vertreter, und dieser hat <C> = 0 (Kern fair unter C)" % max(ang))
print("Inhalt: der J_B-feste Vertreter ist (1 + e8)/sqrt2 mal reelle Zahl, d.h. 'fest unter J_B' = 'Kern bei 45 Grad gegen die C-Achse (1)'. Die Phase des Strahls relativ zur Ablesung C ist genau die Z2-Aussage.")
print("Fixraum von J_B auf ganz S: Dimension", int(round(np.sum(np.linalg.eigvalsh((L8 @ C + (L8 @ C).T) / 2) > 0.5))), "(+1-Eigenraum, symmetrisch:", nrm(L8 @ C - (L8 @ C).T) < 1e-12, ")")

# ---------------- A3 ----------------
print("\n=== Teil A3: Kruemmung 2(2a - b) bei pi/4 (SymPy exakt) ===")
th = sp.symbols('theta', real=True); a, b, c, m0, m1, c31, c13 = sp.symbols('a b c m0 m1 c31 c13', real=True)
ph, ch = sp.cos(th), sp.sin(th)
V = sp.Rational(1, 2) * m0 * ph**2 + sp.Rational(1, 2) * m1 * ch**2 + a * ph**4 + b * ph**2 * ch**2 + c * ch**4 + c31 * ph**3 * ch + c13 * ph * ch**3
d1 = sp.simplify(sp.diff(V, th).subs(th, sp.pi / 4)); d2 = sp.simplify(sp.diff(V, th, 2).subs(th, sp.pi / 4))
print("V'(pi/4) =", sp.factor(d1)); print("V''(pi/4) =", sp.factor(d2))
VJ = V.subs({m1: m0, c: a, c13: c31})
print("J-symmetrisch (mu1 = mu0, c = a, c13 = c31): V'(pi/4) =", sp.simplify(sp.diff(VJ, th).subs(th, sp.pi / 4)), "; V''(pi/4) =", sp.factor(sp.simplify(sp.diff(VJ, th, 2).subs(th, sp.pi / 4))),
      "; mit c31 = 0: ", sp.factor(sp.simplify(sp.diff(VJ.subs(c31, 0), th, 2).subs(th, sp.pi / 4))), "= 2(2a - b):", sp.simplify(sp.diff(VJ.subs(c31, 0), th, 2).subs(th, sp.pi / 4) - 2 * (2 * a - b)) == 0)
print("V''(0) (J-sym, c31 = 0) =", sp.factor(sp.simplify(sp.diff(VJ.subs(c31, 0), th, 2).subs(th, 0))), "(= -2(2a - b): Gegenstueck K = 1/3)")
print("Hinweis: der J-gerade Term c31 (phi^3 chi + phi chi^3 = N phi chi) ist antisymmetrisch unter C (chi -> -chi); sein Beitrag zur Kruemmung -2 c31.")

# ---------------- B1 ----------------
print("\n=== Teil B1: J G J^-1 = +-G ? (Feldregel psi' = G psi; reelle Matrizen auf S, Kern, Richtungen) ===")
def eps_test(M, sub):
    Mi = np.linalg.inv(M)
    P = np.eye(N)[:, sub]
    Gs, Ms, Mis = P.T @ G @ P, P.T @ M @ P, P.T @ Mi @ P
    lk = max(leak(M, sub), leak(Mi, sub))
    rp = nrm(Ms @ Gs @ Mis - Gs); rm = nrm(Ms @ Gs @ Mis + Gs)
    return rp, rm, lk
for nm, M in cands.items():
    print(f"[{nm}]")
    for lab, sub in (("Kern", KER), ("Richtungen (14)", DIR), ("ganz S (16)", list(range(N)))):
        rp, rm, lk = eps_test(M, sub)
        verdict = "J G J^-1 = +G" if rp < 1e-10 else ("J G J^-1 = -G (t -> -t)" if rm < 1e-10 else "weder +G noch -G")
        print(f"   {lab:16s}: Rest(+G) {rp:.3e}, Rest(-G) {rm:.3e}, Block-Leck {lk:.1e} -> {verdict}")
    print(f"   Antilinearitaet bzgl. i := L8: {{J,L8}} Rest {nrm(M @ L8 + L8 @ M):.2e} (antilinear: ja wenn 0), [J,L8] Rest {nrm(M @ L8 - L8 @ M):.2e}; auf Kern bzgl. i := -2G/3 = L8: gleich")
    print(f"   J R8 J^-1 + R8: {nrm(M @ R8 @ np.linalg.inv(M) + R8):.2e}; J L8 J^-1 + L8: {nrm(M @ L8 @ np.linalg.inv(M) + L8):.2e}; J S(t) J^-1 = S(-t) (t = 0.7, 2.1): Rest {max(nrm(M @ S(t) @ np.linalg.inv(M) - S(-t)) for t in (0.7, 2.1)):.2e}")
    print(f"   J J_fest: J (J=L8^-1R8) J^-1 - Jm: {nrm(M @ Jm @ np.linalg.inv(M) - Jm):.2e}  (S1-Tausch J bleibt fest)")
print("Aussage 'Loesungen auf Loesungen': (J psi)(t) mit psi' = G psi: (J psi)' = J G psi = (J G J^-1)(J psi) = -G (J psi) -> t -> -t, wo J G J^-1 = -G.")

print("\n--- B1b: D_theta (Symbol L(u_theta(e_i)), u_theta(p) = cos th e_i + sin th e_(8+i), Auswahl wie k550) ---")
def Lu(th_, i): return np.cos(th_) * LB[i] + np.sin(th_) * LB[8 + i]
def best_partner(M, th_):
    Mi = np.linalg.inv(M); best = (9e9, None, None)
    for tp in np.linspace(0, 2 * np.pi, 7201)[:-1]:
        for eps in (1, -1):
            r = max(nrm(M @ Lu(th_, i) @ Mi - eps * Lu(tp, i)) for i in range(1, 8))
            if r < best[0]: best = (r, tp, eps)
    return best
for nm in ("JB  = L8.C  (H385, r02.3)", "J63a = L8.K (r63: psi -> U conj(psi), U = e8, volle Konjugation K, links)"):
    M = cands[nm]; print(f"[{nm}]")
    for th_ in (0.0, 0.3, 0.9):
        r, tp, eps = best_partner(M, th_)
        print(f"   theta = {th_:.2f}: beste Abbildung J L(u_theta) J^-1 = {eps:+d} L(u_theta'), theta' = {np.degrees(tp):8.3f} Grad (theta + theta' = {np.degrees(th_ + tp) % 360:8.3f} Grad mod 360), Rest {r:.2e}")
print("(Rest ~ 1e-3 bedeutet Rastergrenze 0.05 Grad; Rest >> 0.01 bedeutet: keine Abbildung D_theta -> D_theta' in der Familie.)")

# ---------------- B2 ----------------
print("\n=== Teil B2: natuerliche quartische Invarianten auf dem Kern, Koeffizienten (a,b) in der r63-Konvention ===")
ph_, ch_ = sp.symbols('phi chi', real=True); z = sp.Matrix([ph_, ch_])
Ck = sp.Matrix([[1, 0], [0, -1]]); L8k = sp.Matrix([[0, -1], [1, 0]]); Gk = -sp.Rational(3, 2) * L8k; JBk_ = L8k * Ck; Jk = sp.eye(2)
q = lambda M: sp.expand((z.T * M * z)[0])
N2 = ph_**2 + ch_**2
RKDfac = sp.Rational(3, 2)   # <x,R_KD x> = (3/2) cos 2kappa = (3/2)(phi^2 - chi^2) bei |z| = 1 (H380 A)
inv = [
    ("|z|^4  (volle Norm)", N2**2),
    ("<z,G^2 z>^2", q(Gk * Gk)**2),
    ("<z,C z>^2  (Zeitumkehr-HC, w+ - w-)^2", q(Ck)**2),
    ("<z,J_B z>^2  (J_B = L8.C; HC 1/2(1+J_B) Gewichtsdifferenz)^2", q(JBk_)**2),
    ("<sqrt m,R_KD sqrt m>^2 (H380, = (3/2 (phi^2-chi^2))^2)", (RKDfac * (ph_**2 - ch_**2))**2),
    ("<z,J z>^2, J = L8^-1 R8 (H288; Kern: J = 1)", q(Jk)**2),
    ("<z,L8 z>^2 (Hopf s3; L8 antisymmetrisch)", q(L8k)**2),
    ("Hopf s1^2 + s2^2 (= |z|^4)", (ph_**2 - ch_**2)**2 + (2 * ph_ * ch_)**2),
    ("|z|^2 <z,J_B z>  (J_B-gerade, C-ungerade)", sp.expand(N2 * q(JBk_))),
    ("<z,C z><z,J_B z>  (J_B-ungerade)", sp.expand(q(Ck) * q(JBk_))),
]
thv = sp.symbols('t', real=True)
print(f"{'Invariante':62s} | c40 (a) | c31 | c22 (b) | c13 | c04 (c) | J-sym | V'(pi/4) | V''(pi/4) | 2a-b | Vorz.")
rows = []
for nm, Q in inv:
    P = sp.Poly(Q, ph_, ch_)
    c40, c31_, c22, c13_, c04 = [P.coeff_monomial(m) for m in (ph_**4, ph_**3 * ch_, ph_**2 * ch_**2, ph_ * ch_**3, ch_**4)]
    Qt = Q.subs({ph_: sp.cos(thv), ch_: sp.sin(thv)})
    v1 = sp.simplify(sp.diff(Qt, thv).subs(thv, sp.pi / 4)); v2 = sp.simplify(sp.diff(Qt, thv, 2).subs(thv, sp.pi / 4))
    jsym = (c40 == c04 and c31_ == c13_)
    s = sp.simplify(2 * c40 - c22)
    sg = "0 (flach)" if s == 0 else ("+" if s > 0 else "-")
    print(f"{nm:62s} | {c40} | {c31_} | {c22} | {c13_} | {c04} | {'ja' if jsym else 'nein'} | {v1} | {v2} | {s} | {sg}")
    rows.append((nm, c40, c22, c04, s, v2))
al_, be_ = sp.symbols('alpha beta', real=True)
Vg = al_ * N2**2 + be_ * q(Ck)**2
Pg = sp.Poly(sp.expand(Vg), ph_, ch_)
print("Allgemeines J_B- und C-symmetrisches Quartik V = alpha |z|^4 + beta <z,Cz>^2:  a = c =", Pg.coeff_monomial(ph_**4), ", b = kappa =", Pg.coeff_monomial(ph_**2 * ch_**2),
      ", 2a - b =", sp.simplify(2 * Pg.coeff_monomial(ph_**4) - Pg.coeff_monomial(ph_**2 * ch_**2)), "; <z,J_B z>^2 = |z|^4 - <z,Cz>^2:", sp.expand(q(JBk_)**2 - (N2**2 - q(Ck)**2)) == 0)
print("   -> Vorzeichen von 2a - b = Vorzeichen von beta (Koeffizient von <z,Cz>^2), unabhaengig von alpha; Koide-Kondensat (r63.3 iv: kappa < 0, lambda > 0) <=> alpha < beta, alpha + beta > 0.")
print("   Kein Invariantentyp des Bestands fixiert das Vorzeichen von beta: es ist die Wahl 'Minimum bei phi^2 = chi^2' (beta > 0, Form (B - A)^2, H150f mit mu = 1) gegen 'Maximum' (beta < 0).")

# ---------------- B3 ----------------
print("\n=== Teil B3: Komponentenzahlen im Kernbild ===")
ev = np.linalg.eigvalsh((L8 @ C + (L8 @ C).T) / 2)
print("J_B = L8.C auf S: Eigenwerte +1: %d, -1: %d (Spur %.1f); Kern: +1 %d, -1 %d; Richtungen: +1 %d, -1 %d" % (
    np.sum(ev > 0), np.sum(ev < 0), np.trace(L8 @ C),
    *[int(np.sum(np.linalg.eigvalsh((blk(L8 @ C, s) + blk(L8 @ C, s).T) / 2) > 0)) if k == 0 else int(np.sum(np.linalg.eigvalsh((blk(L8 @ C, s) + blk(L8 @ C, s).T) / 2) < 0)) for s in (KER, DIR) for k in (0, 1)]))
print("Zaehlung: A-Seite (J_B-gerade / 'Re') und B-Seite (J_B-ungerade): Kern 1 gegen 1 (1 gegen e8); Richtungen 7 gegen 7 (je Ebene (e_i,e_(8+i)) 1 gegen 1); ganz S 8 gegen 8.")
print("r63: A = Re Psi (1 Komponente) gegen Kopienebene (n_B = 2) oder Im O (n_B = 7). Heute (J_B als Tausch): Paare gleicher Zahl. Ungleich nur, wenn Kern (2) gegen Richtungen (14) gegenuebergestellt wird (kein J_B-Tausch: J_B laesst den Kern invariant).")
lA, lB, ka, lam, nA_, nB_ = sp.symbols('lambda_A lambda_B kappa lambda nA nB', real=True)
def beta_general(nAv, nBv):
    A, B = sp.symbols('A B', positive=True)
    VA = 2 * lA * A + ka * B; VAA = 2 * lA; VB = 2 * lB * B + ka * A; VBB = 2 * lB
    tr = 4 * nAv * VA**2 + 16 * VA * VAA * A + 16 * VAA**2 * A**2 + 4 * nBv * VB**2 + 16 * VB * VBB * B + 16 * VBB**2 * B**2 + 32 * ka**2 * A * B
    rhs = sp.expand(tr / 2); P = sp.Poly(rhs, A, B)
    return [sp.factor(P.coeff_monomial(m)) for m in (A**2, A * B, B**2)]
def beta_sympy(nAv, nBv):   # wie k333
    x = sp.symbols(f"x0:{nAv}", real=True); y = sp.symbols(f"y0:{nBv}", real=True)
    A = sum(v**2 for v in x); B = sum(v**2 for v in y)
    V = lA * A**2 + ka * A * B + lB * B**2
    H = sp.hessian(V, list(x) + list(y)); rhs = sp.expand(sp.Rational(1, 2) * (H * H).trace())
    bA, bK, bB = sp.symbols("bA bK bB")
    sol = sp.solve(sp.Poly(sp.expand(rhs - (bA * A**2 + bK * A * B + bB * B**2)), *(list(x) + list(y))).coeffs(), (bA, bK, bB), dict=True)[0]
    return [sp.factor(sol[b_]) for b_ in (bA, bK, bB)]
print("Beta-Funktionen: allgemeine Formel gegen k333-Methode (Hessesche explizit):")
for (p, r_) in [(1, 1), (1, 2), (2, 2)]:
    g_, s_ = beta_general(p, r_), beta_sympy(p, r_)
    print(f"   ({p},{r_}): allgemein {g_}; Differenz zur Hesse-Methode: {[sp.simplify(u - v) for u, v in zip(g_, s_)]}")
dmA = 4 * nA_ * lA + 8 * lA + 2 * nB_ * ka; dmB = 2 * nA_ * ka + 4 * nB_ * lB + 8 * lB
print("quadratisch divergente Massenkorrekturen: d mu_A^2 ~", dmA, "; d mu_B^2 ~", dmB, "; Differenz auf der Tausch-Linie (lA = lB = lam):", sp.factor((dmA - dmB).subs({lA: lam, lB: lam})), " = 2 (nA - nB)(2a - b)")
print("   -> der tauschungerade Massenterm (Ursache der Verschiebung in r63.3) ist proportional zu (nA - nB) und verschwindet fuer nA = nB.")

def make_flow(nAv, nBv):
    bet = beta_general(nAv, nBv); f = sp.lambdify((lA, ka, lB), [-b_ for b_ in bet], "numpy")
    return lambda tau, y: f(*y)
def run(rhs, y0, T=1e4):
    evA = lambda tau, y: y[0]; evB = lambda tau, y: y[2]; evS = lambda tau, y: y[1] + 2 * np.sqrt(max(y[0] * y[2], 0.0))
    for e in (evA, evB, evS): e.terminal = True; e.direction = -1
    s = solve_ivp(rhs, (0, T), y0, events=(evA, evB, evS), method="LSODA", rtol=1e-10, atol=1e-14)
    hit = [len(t) > 0 for t in s.t_events]; ya, yk, yb = s.y[:, -1]
    if not any(hit): return "i", ya, yk, yb
    return ("iv" if hit[2] else "ii/iii"), ya, yk, yb
Kof = lambda ya, yb: (1 + np.sqrt(ya / yb)) / 3
lams = [round(0.05 * i, 2) for i in range(1, 11)]
print("\nFluss (k333/H150d-Methode: Start auf der Tausch-Linie lA = lB = l0, kappa = r0 l0, l0 in 0.05..0.5, r0 in -1.9..-0.1; K = (1 + sqrt(lA/lB))/3 am Gildener-Weinberg-Punkt, Klasse iv):")
res = {}
for (p, r_), tag in [((1, 2), "Kontrolle r63 (1 gegen 2)"), ((1, 7), "Kontrolle r63 (1 gegen 7)"), ((1, 1), "Kern 1 gegen 1"), ((7, 7), "Richtungen 7 gegen 7"), ((8, 8), "ganz S 8 gegen 8"), ((2, 2), "2 gegen 2 (Kontrolle)"), ((2, 14), "Kern gegen Richtungen (2 gegen 14)"), ((1, 14), "1 gegen 14")]:
    rhs = make_flow(p, r_); Ks = []; cls_t = {}
    for l0 in lams:
        for rk in np.round(np.arange(-1.9, 0.0, 0.1), 2):
            cls, ya, yk, yb = run(rhs, [l0, rk * l0, l0]); cls_t[cls] = cls_t.get(cls, 0) + 1
            if cls == "iv": Ks.append(Kof(ya, yb))
    Ks = np.array(Ks); res[(p, r_)] = Ks
    print(f"   ({p},{r_}) {tag}: Klassen {cls_t}; K: Median {np.median(Ks):.6f}, Min {Ks.min():.6f}, Max {Ks.max():.6f}; max |K - 2/3| = {np.abs(Ks - 2/3).max():.2e}")
print("Stichprobe wie in der Wolfram-Gegenprobe (l0 in {0.1,0.3,0.5} x r0 in {-0.5,-1,-1.5}):")
for (p, r_) in [(1, 1), (1, 2), (1, 7)]:
    rhs = make_flow(p, r_); Ks = []
    for l0 in (0.1, 0.3, 0.5):
        for r0 in (-0.5, -1.0, -1.5):
            cls, ya, yk, yb = run(rhs, [l0, r0 * l0, l0]); Ks.append(Kof(ya, yb) if cls == "iv" else float("nan"))
    print(f"   ({p},{r_}): K =", np.round(Ks, 6).tolist(), "; Median", round(float(np.nanmedian(Ks)), 6))
print("Kontrolle gegen r63.3: (1,2) Median 0.6719, Bereich 0.6667-0.6778; (1,7) Median 0.6966 (0.697): siehe Zeilen oben.")

# ---------------- B4 ----------------
print("\n=== Teil B4: Fundstellen im Repo (grep, siehe Skript-Aufruf; Ausgabe unten) ===")
import os
root = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *([".."] * 4)))
import re
KERN = r"(Kern|Koide|core|Koide-Kern|Koide core|kernel)"
LP = r"(Lichtpunkt|Photon-Eigenframe|light point|light-point|P-Frame|Frame P)"
CHC = r"(C_HC|1\\?\)?\s*\+\s*J_B|\\tfrac12\(1 ?\+ ?J_B|\u00bd ?\(1 ?\+ ?J_B|Kompensator|compensator)"
COMMON = r"(gemeinsame[rn]? Teil|gemeinsamer Anteil|Schnitt von M und T|common part|intersection of M and T|Bild von)"
conds = [("Kern/Koide und Lichtpunkt/P in einer Zeile", [KERN, LP]),
         ("Kern/Koide und Kompensator/C_HC/(1+J_B)", [KERN, CHC]),
         ("Kern/Koide und gemeinsamer Teil von M und T", [KERN, COMMON]),
         ("gemeinsamer Teil von M und T (Zeile mit M und T/Dual/Tachyon)", [COMMON, r"(M und T|Materie.{0,30}(Dual|Tachyon)|matter.{0,30}(dual|tachyon)|M and T)"])]
files = []
for sub in ("sources/research", "notes/research", "wiki"):
    for dp, dn, fn in os.walk(os.path.join(root, sub)):
        for f in fn:
            if f.endswith((".tex", ".md")) and f not in ("Vorab_H386.md",): files.append(os.path.join(dp, f))
texts = {}
for f in files:
    try: texts[f] = open(f, encoding="utf-8", errors="ignore").read().splitlines()
    except Exception: pass
print("durchsuchte Dateien:", len(texts))
for lab, pl in conds:
    hits = [(f, n + 1, l) for f, L in texts.items() for n, l in enumerate(L) if all(re.search(p, l) for p in pl)]
    print(f"Bedingung [{lab}]: {len(hits)} Zeilen")
    for f, n, l in hits[:14]: print(f"   {f.replace(root + '/', '')}:{n}: {l.strip()[:230]}")
print("\nFERTIG")
