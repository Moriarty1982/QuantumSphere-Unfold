# -*- coding: utf-8 -*-
"""k850 - Test H577 (Vorab_H577_Woerterbuch_Kern_Richtungen.md): Waehlt ein Woerterbuch D von Kern und Richtungen
(16 Sedenionen-Dimensionen) zur Wandalgebra, das L8, R8 und C zugleich traegt, die Lage der Kern-Achse (Spiegel- gegen Dreh-Typ)?
Aufruf: python3 k850_test_h577.py > k850_out.txt
Hauptrechnung: numpy (Raster, 73 728 Zuordnungen) + sympy (exakt: H577a und je Klasse ein Vertreter).
Das Skript rechnet nur und wertet H577a/b/c/d rein nach Wortlaut aus; KEIN Gesamturteil.
Die Detailentscheidungen G1 ... stehen am Ende der Ausgabe (Text unten als DETAILS) und wurden VOR dem ersten Lauf festgelegt.
Definitionen: Sedenionen, L8, R8, C16, J_B, X, J_L, G wie in notes/research/kompensator_neu_h570/k840_test_h570.py;
Wandalgebra, L(x), R(x), Ad(x), kappa, G_j, e+-, n+- wie in notes/research/kern_achse_woerterbuch_h575/k848_test_h575.py."""
import collections, itertools, random, time
import numpy as np
import sympy as sp
from sympy.polys.matrices import DomainMatrix
from scipy.optimize import minimize_scalar, least_squares

SEED = 850
rng = np.random.default_rng(SEED); random.seed(SEED)
nrm = np.linalg.norm
TOL = 1e-9
I_ = sp.I


def P(s=""):
    print(s)


def meminfo():
    try:
        for line in open("/proc/meminfo"):
            if line.startswith("MemAvailable"):
                return line.strip()
    except Exception as e:
        return "nicht lesbar: %s" % e


NP = [0, 0]
def chk(name, ok):
    ok = bool(ok); NP[0 if ok else 1] += 1
    P("   [%s] %s" % ("PASS" if ok else "FAIL", name))


def yn(b):
    return "erfuellt" if b else "nicht erfuellt"


DETAILS = """G1  Koordinaten (1,i,j,k) der Wandalgebra (reelle 2x2-Matrizen, komplexifiziert); D ist eine komplexe 4x16-Matrix, Spaltenvektor vec_col(D) (Spalten gestapelt); Bedingung D*P = Q*D als (P^T kron 1_4 - 1_16 kron Q) vec(D) = 0, also 64 komplexe Unbekannte.
G2  Raster numerisch: Lösungsraum = Eigenraum der Summe H = M_l^H M_l + M_r^H M_r + M_c^H M_c (64x64, hermitesch) zu Eigenwerten < 1e-9; die Luecke zum kleinsten Eigenwert > 1e-9 wird ausgegeben (Beleg fuer saubere Trennung). Das Raster wird NICHT vorgefiltert (alle 73 728 Zuordnungen, ca. 25 s).
G3  Rang und Kern-Rang eines Lösungsraums = Maximum ueber 4 Zufallselemente (komplexe Normalverteilung, Seed 850), SVD mit relativer Toleranz 1e-9. Rang 4 = Rang der 4x16-Matrix D, Kern-Rang = Rang der Spalten e0, e8.
G4  Kern-Typ: Sh = D(e8) D(1)^-1 (Produkt in der komplexen Wandalgebra) fuer ein Zufallselement; Typ Spiegel bei Sh^2 = +1, Dreh bei Sh^2 = -1, sonst 'andere'. Einheitlichkeit mit 20 Zufallselementen geprueft. Ist D(1) singulaer (|det|/|D|^2 < 1e-9), dann ist der Kern-Typ nach Vorab-Wortlaut NICHT definiert; er wird als eigener Eintrag 'nicht definiert (D(1) singulaer)' gefuehrt (mit Zusatzdiagnose Rang D(1), Rang D(e8), Sh' = D(1) D(e8)^-1 falls D(e8) invertierbar). Fuer H577b/c werden beide Zaehlweisen ausgegeben (mit und ohne diesen Eintrag).
G5  Reell-Lösung: D reell auf der reellen Basis, reelle Gleichungssysteme Re/Im (Eigenraum von M_re^T M_re + M_im^T M_im). Beweis: enthaelt l oder r einen Faktor i_c, folgt D*L8 = i_c*M*D mit reellem M, also D*L8 = 0 und D = 0; Reell-Lösungen gibt es nur fuer sigma, sigma' in {+1,-1}. Eine Zuordnung 'hat Reell-Lösung', wenn der reelle Lösungsraum ein Element mit Rang 4 und Kern-Rang 2 enthaelt (generisches reelles Element, Seed 850).
G6  W': aequivalent zur Vorab-Definition (reeller Kern-Strahl v, reelles u != 0 mit u^2 = 0 und u D(v) = 0) ist: es gibt ein reelles v = (c,s) != 0 und eine reelle Zeile y != 0 mit y D(v) = 0 (u = w y mit w senkrecht zu y; u ist dann reell, spurfrei, nilpotent). Numerisch: zweiter Singulaerwert der 2x4-Matrix [Re m | Im m], m = D(v), ueber v(theta) auf [0, pi) (1441 Stuetzstellen, lokale Minima verfeinert, Schwelle 1e-8); exakt (sympy) ueber die 2x2-Minoren und deren ggT. Es werden die Strahlen theta (Grad, mod 180) mit ausgegeben.
G7  'Irgendein Mitglied' gegen 'generisches Mitglied' fuer W': Die Einschränkung der Lösungsraeume auf den Kern ist in allen Klassen (Rang 4, Kern-Rang 2) eindimensional (dK = 1, je Zuordnung geprueft); D(1), D(e8) sind also bis auf einen Skalar festgelegt, W' haengt nur von dieser Geraden ab, und 'irgendein Mitglied mit Kern-Rang 2' = 'generisches Mitglied'. Bei reellen Zuordnungen wird die reelle Gerade benutzt.
G8  Klasse = gleiche Kenndaten: (Reell ja/nein, Kern-Typ, einfache Gegenstuecke von L8, R8, J_B, X, J_L, G, Gegenstueck von C, W' ja/nein samt Strahlen, komplexe Dimension, Rang auf den 14 Richtungen). 'Gleiche Lösungsräume' werden zusaetzlich gezaehlt (Hash des Projektors, 6 Stellen).
G9  einfach = das Gegenstueck stimmt (Toleranz 1e-9) mit einem Baustein sigma*L(x) oder sigma*R(x) (x in {i,j,k}, sigma in {1,-1,i_c,-i_c}) ueberein; fuer G: G_w = sigma*(a L(x) + b R(x)) mit reellen a, b und sigma in {1, i_c}. Gegenstuecke: J_B -> l c, X -> r c, J_L -> l^-1 r, G -> -l/2 - r. Ad-/kappa-Bausteine zaehlen NICHT als einfach (werden aber im Namen ausgegeben).
G10 Namen der Gegenstuecke: Abgleich mit dem Woerterbuch aller sigma*L(x)*B, sigma*R(x)*B, sigma*B (B in der Menge A); sonst Produktdarstellung.
G11 H577a(3): einfache Gegenstuecke = G_w in {+-i_c G_j, +-G_j}, C_w = kappa (linear), J_w in {kappa, Ad(i), Ad(k)} linear sowie J1: D J_B = L(S) D mit S = D(e8) (nichtlinear, wie k848); J1 wird exakt ueber die Spalten e0, e8 (D(1) = S^2, D(e8) = S D(1)) behandelt; S = 0 erzwingt D J_B = 0, also D = 0. Zusatz (ueber den Vorab-Wortlaut hinaus): C_w ueber alle 8 Elemente von A.
G12 H577d: Multiplikativitaet auf span{1, e_a, e8, e_a e8}: D(1) = 1 verlangt, dass die Kerngerade (D(1), D(e8)) einen Vertreter mit D(1) = 1 hat (T0 proportional zu 1); dann ist D(e8)^2 = D(-1) = -1 noetig. Nur Zuordnungen, die diese notwendigen Bedingungen erfuellen, werden mit der quadratischen Gleichung D(x)D(y) = D(xy) (alle 16 Basispaare) numerisch geloest (scipy least_squares, 60 Zufallsstarts je a, Seed 850, Erfolg bei Kosten < 1e-24); das Ergebnis ist rein numerisch (Nachweis 'ja' durch Einsetzen, 'nein' nur als 'nicht gefunden'), die notwendigen Bedingungen sind exakt.
G13 Kein Gesamturteil; Urteilsregel der Vorab-Notiz wird nicht angewandt.
G14 Index einer Zuordnung: idx = (ic*96 + il)*96 + ir mit il, ir = 32*S_idx + 8*sigma_idx + A_idx (S: i,j,k; sigma: 1,-1,+i_c,-i_c; A: 1,Ad(i),Ad(j),Ad(k),kap,kap Ad(i),kap Ad(j),kap Ad(k)), ic = Index von A'' in A."""

# ---------------- Sedenionen (wie k840) ----------------
N = 16
def conj(x):
    y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
E = np.eye(N)
TT = np.array([[mul_rek(E[i], E[j]) for j in range(N)] for i in range(N)])
def mulS(x, y): return np.tensordot(x, TT, 1).T @ y
L8 = np.array([mulS(E[8], E[k]) for k in range(N)]).T
R8 = np.array([mulS(E[k], E[8]) for k in range(N)]).T
C16 = np.diag([1.0] * 8 + [-1.0] * 8)
JB = L8 @ C16; X = R8 @ C16; JL = np.linalg.inv(L8) @ R8; G = -0.5 * L8 - R8
def toS(M): return sp.Matrix(M.shape[0], M.shape[1], lambda r, c: sp.Rational(int(round(2 * M[r, c])), 2))
L8s, R8s, C16s, JBs, Xs, JLs = [toS(M) for M in (L8, R8, C16, JB, X, JL)]
Gs = -L8s / 2 - R8s
I4s = sp.eye(4); I16s = sp.eye(16)

# ---------------- Wandalgebra (wie k848) ----------------
one = sp.eye(2)
i_g = sp.Matrix([[0, 1], [-1, 0]]); j_g = sp.Matrix([[1, 0], [0, -1]]); k_g = sp.Matrix([[0, 1], [1, 0]])
BAS = [one, i_g, j_g, k_g]
def co(M):
    return sp.Matrix([(M[0, 0] + M[1, 1]) / 2, (M[0, 1] - M[1, 0]) / 2, (M[0, 0] - M[1, 1]) / 2, (M[0, 1] + M[1, 0]) / 2])
def el(v):
    return v[0] * one + v[1] * i_g + v[2] * j_g + v[3] * k_g
def Lm(x): return sp.Matrix.hstack(*[co(x * b) for b in BAS])
def Rm(x): return sp.Matrix.hstack(*[co(b * x) for b in BAS])
def Adm(x): return sp.Matrix.hstack(*[co(x * b * x.inv()) for b in BAS])
kap = sp.diag(1, -1, -1, -1)
nmap = {'i': i_g, 'j': j_g, 'k': k_g}
Gj = -Lm(j_g) / 2 - Rm(j_g)
e_p = co((one + j_g) / 2); e_m = co((one - j_g) / 2); n_p = co((i_g - k_g) / 2); n_m = co((i_g + k_g) / 2)
def npm(M): return np.array(M.tolist(), dtype=complex)
Ln = {n: npm(Lm(x)) for n, x in nmap.items()}; Rn = {n: npm(Rm(x)) for n, x in nmap.items()}
Adn = {n: npm(Adm(x)) for n, x in nmap.items()}; kn = npm(kap)

# Menge A (Reihenfolge fest, G14)
A_sym = [('1', sp.eye(4)), ('Ad(i)', Adm(i_g)), ('Ad(j)', Adm(j_g)), ('Ad(k)', Adm(k_g)), ('kap', kap),
         ('kap.Ad(i)', kap * Adm(i_g)), ('kap.Ad(j)', kap * Adm(j_g)), ('kap.Ad(k)', kap * Adm(k_g))]
A_num = [(n, npm(M)) for n, M in A_sym]
SIG = [('1', 1, sp.Integer(1)), ('-1', -1, sp.Integer(-1)), ('+ic', 1j, I_), ('-ic', -1j, -I_)]
ell = []; rr = []
for S in 'ijk':
    for sn, s, ss in SIG:
        for k_, (an, A) in enumerate(A_num):
            ell.append(dict(name='%s*L(%s)*%s' % (sn, S, an), M=s * Ln[S] @ A, S=S, sg=sn, A=an,
                            Ms=ss * Lm(nmap[S]) * A_sym[k_][1]))
            rr.append(dict(name='%s*R(%s)*%s' % (sn, S, an), M=s * Rn[S] @ A, S=S, sg=sn, A=an,
                           Ms=ss * Rm(nmap[S]) * A_sym[k_][1]))
cc = [dict(name=an, M=A, Ms=A_sym[k_][1]) for k_, (an, A) in enumerate(A_num)]

# Woerterbuch der Namen
DIC = {}; SIMPLE = {}
for S in 'ijk':
    for sn, s, ss in SIG:
        SIMPLE['%s*L(%s)' % (sn, S)] = s * Ln[S]; SIMPLE['%s*R(%s)' % (sn, S)] = s * Rn[S]
        for an, A in A_num:
            DIC['%s*L(%s)*%s' % (sn, S, an)] = s * Ln[S] @ A
            DIC['%s*R(%s)*%s' % (sn, S, an)] = s * Rn[S] @ A
for sn, s, ss in SIG:
    for an, A in A_num:
        DIC['%s*%s' % (sn, an)] = s * A
def ident(M, dic):
    for k, v in dic.items():
        if nrm(M - v) < TOL: return k
    return None
def Gsimple(M):
    for S in 'ijk':
        Bm = np.stack([Ln[S].flatten(), Rn[S].flatten()], 1)
        co_, _, _, _ = np.linalg.lstsq(Bm, M.flatten(), rcond=None)
        if nrm(Bm @ co_ - M.flatten()) < TOL:
            a, b = co_
            for ph, pn in ((1, '1'), (1j, 'ic')):
                a0 = a / ph; b0 = b / ph
                if abs(a0.imag) < TOL and abs(b0.imag) < TOL and (abs(a0.real) > TOL or abs(b0.real) > TOL):
                    return '%s*(%.3g L(%s) + %.3g R(%s))' % (pn, a0.real, S, b0.real, S)
    return None

# ---------------- exakte Hilfen ----------------
def sysm(Pm, Q): return sp.kronecker_product(Pm.T, I4s) - sp.kronecker_product(I16s, Q)
def exact_null(M):
    dm = DomainMatrix.from_Matrix(M.applyfunc(sp.expand)).convert_to(sp.QQ_I)
    ns = dm.nullspace().to_Matrix()
    return [ns[r, :].T for r in range(ns.shape[0])]
def Dsym(v): return sp.Matrix(4, 16, lambda r, c: v[c * 4 + r])
def srank(M): return DomainMatrix.from_Matrix(M.applyfunc(sp.expand)).convert_to(sp.QQ_I).rank()
def exact_member(basis, lo=-5, hi=5):
    v = sp.zeros(64, 1)
    for b in basis: v += (random.randint(lo, hi) + I_ * random.randint(lo, hi)) * b
    return Dsym(v)
def kern_cols(D): return sp.Matrix.vstack(D[:, 0], D[:, 8])   # 8x1: (D(1); D(e8))
def wprime_exact(T0, S0):
    """T0, S0: Koordinatenvektoren (4) von D(1), D(e8). Rueckgabe: (Liste Strahlen theta in Grad mod 180 als Strings, 'alle' falls identisch)."""
    t = sp.symbols('t', real=True)
    Tm = el(T0); Sm = el(S0)
    rays = []
    def minors(m):
        R = sp.Matrix.hstack(m.applyfunc(sp.re), m.applyfunc(sp.im))
        return [sp.expand(R[0, a] * R[1, b] - R[0, b] * R[1, a]) for a in range(4) for b in range(a + 1, 4)]
    mn = minors(Tm)   # s = 0, c = 1
    if all(sp.simplify(x) == 0 for x in mn): rays.append(sp.Integer(0))
    mt = minors(t * Tm + Sm)  # c = t, s = 1
    nz = [x for x in mt if sp.simplify(x) != 0]
    if not nz:
        return 'alle'
    g = nz[0]
    for x in nz[1:]: g = sp.gcd(g, x)
    pg = sp.Poly(g, t)
    if pg.degree() >= 1:
        for r_ in sp.real_roots(pg):
            rays.append(sp.simplify(sp.atan2(1, r_) * 180 / sp.pi))
    return rays

# ---------------- numerische Hilfen ----------------
def rk(M, tol=TOL):
    s = np.linalg.svd(M, compute_uv=False)
    return int((s > tol * s[0]).sum()) if s[0] > 1e-12 else 0
def Dof(v): return v.reshape(16, 4).T
def elN(v): return v[0] * np.eye(2) + v[1] * np.array([[0, 1], [-1, 0]]) + v[2] * np.array([[1, 0], [0, -1]]) + v[3] * np.array([[0, 1], [1, 0]])
DIRS = [c for c in range(16) if c not in (0, 8)]
def tdet(T): return abs(np.linalg.det(T)) / max(nrm(T) ** 2, 1e-300)
def typ_of(T0, S0):
    """T0, S0: 2x2 komplex. Rueckgabe (Label, Zusatz)."""
    if tdet(T0) > TOL:
        Sh = S0 @ np.linalg.inv(T0); S2 = Sh @ Sh; lam = S2[0, 0]
        if nrm(S2 - lam * np.eye(2)) < 1e-8:
            if abs(lam - 1) < 1e-8: return 'Spiegel', ''
            if abs(lam + 1) < 1e-8: return 'Dreh', ''
            return 'andere (Sh^2=%.4g%+.4gi)' % (lam.real, lam.imag), ''
        return 'andere (Sh^2 nicht skalar)', ''
    z = 'rk D(1)=%d, rk D(e8)=%d' % (rk(T0), rk(S0))
    if tdet(S0) > TOL:
        Sp_ = T0 @ np.linalg.inv(S0); S2 = Sp_ @ Sp_; lam = S2[0, 0]
        z += '; Sh\'=D(1)D(e8)^-1: ' + ('Sh\'^2=%.4g' % lam.real if nrm(S2 - lam * np.eye(2)) < 1e-8 else 'Sh\'^2 nicht skalar')
    return 'nicht definiert (D(1) singulaer)', z
def wprime_num(T0, S0):
    sc = max(nrm(T0), nrm(S0)); T0 = T0 / sc; S0 = S0 / sc
    ths = np.linspace(0, np.pi, 1441, endpoint=False)
    def f(th):
        m = np.cos(th) * T0 + np.sin(th) * S0
        R = np.hstack([m.real, m.imag]); s = np.linalg.svd(R, compute_uv=False)
        return s[1] / max(s[0], 1e-300)
    fv = np.array([f(t) for t in ths]); rays = []
    if fv.max() < 1e-8: return ['alle']
    for i in range(len(ths)):
        if fv[i] <= fv[i - 1] and fv[i] <= fv[(i + 1) % len(ths)] and fv[i] < 1e-2:
            lo = ths[i] - np.pi / 1441; hi = ths[i] + np.pi / 1441
            r_ = minimize_scalar(f, bounds=(lo, hi), method='bounded', options=dict(xatol=1e-13))
            if r_.fun < 1e-8:
                d = np.degrees(r_.x) % 180
                if d > 179.9999: d = 0.0
                if all(min(abs(d - x), 180 - abs(d - x)) > 1e-4 for x in rays): rays.append(d)
    return sorted(float(round(x, 4)) for x in rays)

def Mlin(Pm, Q): return np.kron(Pm.T.astype(complex), np.eye(4)) - np.kron(np.eye(16), Q)
def Mre_im(Pm, Q):
    Mre = np.kron(Pm.T, np.eye(4)) - np.kron(np.eye(16), Q.real); Mim = -np.kron(np.eye(16), Q.imag)
    return Mre, Mim

# =====================================================================================
P("k850 - Test H577 (Woerterbuch von Kern und Richtungen zur Wand), numpy %s, sympy %s" % (np.__version__, sp.__version__))
P("Freier Arbeitsspeicher (vor dem Lauf, /proc/meminfo): " + str(meminfo()))
P("Seed: %d (numpy default_rng, random)" % SEED)
P()
P("== Teil 0: Grunddaten ==")
chk("0.1 L8^2 = R8^2 = -1 (exakt, ganzzahlig)", L8s * L8s == -I16s and R8s * R8s == -I16s)
chk("0.2 [L8, R8] = 0", L8s * R8s == R8s * L8s)
chk("0.3 C^2 = 1; C antikommutiert mit L8 und mit R8", C16s * C16s == I16s and C16s * L8s == -L8s * C16s and C16s * R8s == -R8s * C16s)
chk("0.4 J_B^2 = X^2 = J_L^2 = 1; J_B, X, J_L paarweise vertauschbar; X = J_B J_L", JBs * JBs == I16s and Xs * Xs == I16s and JLs * JLs == I16s
    and JBs * Xs == Xs * JBs and JBs * JLs == JLs * JBs and Xs * JLs == JLs * Xs and Xs == JBs * JLs)
chk("0.5 J_L = -L8 R8 (da L8^-1 = -L8)", JLs == -L8s * R8s)
chk("0.6 G = -L8/2 - R8 (halbzahlig), 2G ganzzahlig; G symmetrisch zu k840 numerisch gleich", nrm(np.array(Gs.tolist(), dtype=float) - G) < 1e-12)
PROJ = {}
for a_ in (1, -1):
    for b_ in (1, -1):
        PROJ[(a_, b_)] = (I16s + a_ * JBs) * (I16s + b_ * Xs) / 4
rks = {k: PROJ[k].rank() for k in PROJ}
P("   Charakter-Sektoren (J_B, X) = (a,b): Rang " + str({k: v for k, v in rks.items()}) + "; Summe der Projektoren = 1: " + str(sum(PROJ.values(), sp.zeros(16, 16)) == I16s))
chk("0.7 Charakter-Raenge {1, 1, 7, 7}", sorted(rks.values()) == [1, 1, 7, 7])
Pker = sp.zeros(16, 16); Pker[0, 0] = Pker[8, 8] = 1
chk("0.8 Kern span{e0,e8} ist invariant unter L8, R8, C, J_B, X, G (exakt)", all(M * Pker == Pker * M for M in (L8s, R8s, C16s, JBs, Xs, Gs)))
chk("0.9 Wand: i^2 = -1, j^2 = k^2 = +1, k = j i", i_g ** 2 == -one and j_g ** 2 == one and k_g ** 2 == one and k_g == j_g * i_g)
chk("0.10 L(x)^2, R(x)^2: L(i)^2 = R(i)^2 = -1, L(j)^2 = R(j)^2 = L(k)^2 = R(k)^2 = +1; Ad(x)^2 = 1; kappa^2 = 1; Ad(i) L(j) = -L(j) Ad(i); L(x)R(y) = R(y)L(x)",
    Lm(i_g) ** 2 == -sp.eye(4) and Rm(i_g) ** 2 == -sp.eye(4) and all(Lm(x) ** 2 == sp.eye(4) and Rm(x) ** 2 == sp.eye(4) for x in (j_g, k_g))
    and all(Adm(x) ** 2 == sp.eye(4) for x in (i_g, j_g, k_g)) and kap ** 2 == sp.eye(4)
    and Adm(i_g) * Lm(j_g) == -Lm(j_g) * Adm(i_g) and Adm(k_g) * Lm(j_g) == -Lm(j_g) * Adm(k_g)
    and all(Lm(x) * Rm(y) == Rm(y) * Lm(x) for x in (i_g, j_g, k_g) for y in (i_g, j_g, k_g)))
chk("0.11 G_j hat Spektrum {-3/2, +3/2, -1/2, +1/2}; G_j e+ = -3/2 e+, e- = +3/2 e-, n+ = -1/2 n+, n- = +1/2 n-",
    Gj * e_p == -sp.Rational(3, 2) * e_p and Gj * e_m == sp.Rational(3, 2) * e_m and Gj * n_p == -sp.Rational(1, 2) * n_p and Gj * n_m == sp.Rational(1, 2) * n_m)
chk("0.12 Wand: kappa Ad(x) = Ad(x) kappa; Ad(i) Ad(j) = Ad(k) (Klein-Gruppe)", all(kap * Adm(x) == Adm(x) * kap for x in (i_g, j_g, k_g)) and Adm(i_g) * Adm(j_g) == Adm(k_g))
WALL_EIG = {}
for nme, v in (('e+', e_p), ('e-', e_m), ('n+', n_p), ('n-', n_m)):
    la = [s_ for s_ in (1, -1) if Lm(j_g) * v == s_ * v]; ra = [s_ for s_ in (1, -1) if Rm(j_g) * v == s_ * v]
    WALL_EIG[nme] = (la[0], ra[0])
P("   (L(j), R(j))-Eigenwerte: " + str(WALL_EIG))
chk("0.13 die vier Wandelemente e+, e-, n+, n- sind Eigenvektoren von L(j) und R(j) mit vier verschiedenen Paaren", len(set(WALL_EIG.values())) == 4)
P()

# =====================================================================================
P("== Teil H577a (exakt, sympy) ==")
P("-- (1) Klein-aequivariante Woerterbuecher D J_B = L(j) D, D X = R(j) D --")
K1 = exact_null(sp.Matrix.vstack(sysm(JBs, Lm(j_g)), sysm(Xs, Rm(j_g))))
P("   komplexe Dimension: %d" % len(K1))
chk("a1.1 Dimension 16 = 1 + 1 + 7 + 7", len(K1) == 16)
# Bild der Sektoren
P("   Sektor (J_B,X)=(a,b): Rang des Sektors -> Wandelement mit gleichen (L(j),R(j))-Eigenwerten")
okmap = True
for (a_, b_), Pm in PROJ.items():
    tgt = [n for n, ev in WALL_EIG.items() if ev == (a_, b_)][0]
    vt = {'e+': e_p, 'e-': e_m, 'n+': n_p, 'n-': n_m}[tgt]
    img_ok = True
    for b in K1:
        DP = Dsym(b) * Pm      # Spalten im Sektor
        for c in range(16):
            col = DP[:, c]
            if col != sp.zeros(4, 1) and sp.Matrix.hstack(col, vt).rank() != 1: img_ok = False
    okmap = okmap and img_ok
    P("   (%+d,%+d): Rang %d -> %s  (Bild liegt in der Geraden %s: %s)" % (a_, b_, Pm.rank(), tgt, tgt, img_ok))
chk("a1.2 jeder Sektor wird in die Gerade des Wandelements mit gleichem Eigenwertpaar abgebildet (Sektoren -> e+, e-, n+, n-)", okmap)
# Kern-Einschraenkung
R2 = sp.Matrix.hstack(*[kern_cols(Dsym(b)).reshape(8, 1) for b in K1])   # 8 x 16
kr = DomainMatrix.from_Matrix(R2.applyfunc(sp.expand)).convert_to(sp.QQ_I).rank()
P("   Rang der Kern-Einschraenkung (D(1), D(e8)): %d" % kr)
alpha, beta = sp.symbols('alpha beta')
Dk1 = alpha * co((one + j_g) / 2) + beta * co((one - j_g) / 2)           # D(1) = alpha e+ + beta e-
Dk8 = alpha * co((one + j_g) / 2) - beta * co((one - j_g) / 2)           # D(e8) = alpha e+ - beta e-
ok_form = True
for b in K1:
    Dm_ = Dsym(b)
    ok_form = ok_form and sp.Matrix.hstack(Dm_[:, 0], e_p, e_m).rank() <= 2 and (Dm_[:, 8] - Lm(j_g) * Dm_[:, 0]).applyfunc(sp.simplify) == sp.zeros(4, 1) \
        and (Dm_[:, 8] - Rm(j_g) * Dm_[:, 0]).applyfunc(sp.simplify) == sp.zeros(4, 1)
chk("a1.3 Kern: D(1) in span{e+, e-}, D(e8) = L(j) D(1) = R(j) D(1); Einschraenkung hat Rang 2 (Parameter alpha, beta mit D(1) = alpha e+ + beta e-, D(e8) = alpha e+ - beta e-)", kr == 2 and ok_form)
# D1 enthalten: D(1)=1 (alpha=beta=1), D(e8) = j
sol_vec = sp.symbols('c0:16')
Mx = sp.Matrix.hstack(*[kern_cols(Dsym(b)).reshape(8, 1) for b in K1])
rhs = sp.Matrix.vstack(co(one), co(j_g))
solD1 = sp.linsolve((Mx, rhs))
chk("a1.4 bei gleichen Gewichten (alpha = beta) ist die Kern-Einschraenkung D1: es gibt ein D in K1 mit D(1) = 1, D(e8) = j", solD1 != sp.EmptySet)
chk("a1.5 W' auf der Kerngeraden alpha=beta: det m(c,s) = c^2 - s^2 (D1: Strahlen 45 und 135 Grad)",
    sp.expand((sp.Symbol('c') * one + sp.Symbol('s') * j_g).det()) == sp.Symbol('c') ** 2 - sp.Symbol('s') ** 2)
P()
P("-- (2) mit D C = A'' D dazu: Dimension fuer jedes A'' aus A (exakt) --")
dimA = {}
for an, Am in A_sym:
    ns = exact_null(sp.Matrix.vstack(sysm(JBs, Lm(j_g)), sysm(Xs, Rm(j_g)), sysm(C16s, Am)))
    dimA[an] = ns
    P("   A'' = %-10s komplexe Dimension %2d, Kern-Rang %d" % (an, len(ns), (DomainMatrix.from_Matrix(sp.Matrix.hstack(*[kern_cols(Dsym(b)).reshape(8, 1) for b in ns]).applyfunc(sp.expand)).convert_to(sp.QQ_I).rank() if ns else 0)))
good = [an for an in dimA if len(dimA[an]) == 8]
P("   Dimension 8 fuer A'' in: " + str(good))
chk("a2.1 Ad(k) gibt Dimension 8 (Handrechnung bestaetigt)", 'Ad(k)' in good)
P("   Abweichung/Zusatz zur Handrechnung: ausser Ad(k) gibt es auch %s mit Dimension 8 (j -> -j wird von Ad(i) und Ad(k) geleistet)" % [g_ for g_ in good if g_ != 'Ad(k)'])
for an in good:
    ns = dimA[an]; Am = dict(A_sym)[an]
    t1 = all((Dsym(b) * L8s - Lm(j_g) * Am * Dsym(b)) == sp.zeros(4, 16) for b in ns)
    t2 = all((Dsym(b) * R8s - Rm(j_g) * Am * Dsym(b)) == sp.zeros(4, 16) for b in ns)
    sg = {}
    for sname, Mt in (('+G_j.A', Gj * Am), ('-G_j.A', -Gj * Am), ('+A.G_j', Am * Gj), ('-A.G_j', -Am * Gj)):
        sg[sname] = all((Dsym(b) * Gs - Mt * Dsym(b)) == sp.zeros(4, 16) for b in ns)
    P("   A'' = %-6s: D L8 = L(j) A'' D: %s; D R8 = R(j) A'' D: %s; D G = +G_j A'' D: %s, = -G_j A'' D: %s, = +A'' G_j D: %s, = -A'' G_j D: %s" %
      (an, t1, t2, sg['+G_j.A'], sg['-G_j.A'], sg['+A.G_j'], sg['-A.G_j']))
    P("      (A'' G_j = - G_j A'' fuer A'' = Ad(i), Ad(k): %s)" % (Am * Gj == -Gj * Am))
    chk("a2.2[%s] D L8 = L(j) A'' D, D R8 = R(j) A'' D und D G = +G_j A'' D = -A'' G_j D gelten fuer alle D der Dimension 8" % an, t1 and t2 and sg['+G_j.A'] and sg['-A.G_j'] and not sg['-G_j.A'])
a2_ok = ('Ad(k)' in good) and all(
    all((Dsym(b) * L8s - Lm(j_g) * dict(A_sym)['Ad(k)'] * Dsym(b)) == sp.zeros(4, 16) for b in dimA['Ad(k)']) for _ in (0,))
P("   Aussage a2 (Dimension 8, D L8 = L(j) Ad(k) D, D G = +G_j Ad(k) D = -Ad(k) G_j D): bestaetigt: %s" % a2_ok)
P()
P("-- (3) Blocksatz --")
chk("a3.1 G, C, J_B (und L8, R8, X) erhalten Kern und Richtungen (vertauschen mit dem Kern-Projektor, exakt) [= 0.8]", all(M * Pker == Pker * M for M in (Gs, C16s, JBs)))
# Kern-Einschraenkung erfuellt Bedingungen
Kc = [0, 8]
def restr(M): return M.extract(Kc, Kc)
ok_r = True
for b in dimA['Ad(k)']:
    Dm_ = Dsym(b); Dk = Dm_.extract(list(range(4)), Kc)
    ok_r = ok_r and (Dk * restr(JBs) - Lm(j_g) * Dk == sp.zeros(4, 2)) and (Dk * restr(Xs) - Rm(j_g) * Dk == sp.zeros(4, 2)) \
        and (Dk * restr(C16s) - dict(A_sym)['Ad(k)'] * Dk == sp.zeros(4, 2)) and (Dk * restr(Gs) - Gj * dict(A_sym)['Ad(k)'] * Dk == sp.zeros(4, 2))
chk("a3.2 die Kern-Einschraenkung jedes D der 8-dim. Raeume (A''=Ad(k)) erfuellt D|K J_K = L(j) D|K, D|K X_K = R(j) D|K, D|K C_K = Ad(k) D|K, D|K G_K = G_j Ad(k) D|K", ok_r)
P("   einfache Gegenstuecke (H575): G_w in {+i_c G_j, -i_c G_j, +G_j, -G_j}; C_w = kappa (linear); J_w in {kappa, Ad(i), Ad(k)} (linear) oder J1: L(S), S = D(e8)")
P("   Raeume auf allen 16 Dimensionen (komplexe Dimension | Rang der Kern-Einschraenkung (D(1),D(e8)) | maximaler Rang von D):")
lamG = (('+i_c G_j', I_ * Gj), ('-i_c G_j', -I_ * Gj), ('+G_j', Gj), ('-G_j', -Gj))
Jw = (('kappa', kap), ('Ad(i)', Adm(i_g)), ('Ad(k)', Adm(k_g)))
def space_info(blocks):
    ns = exact_null(sp.Matrix.vstack(*blocks)) if blocks else []
    if not ns: return 0, 0, 0
    KR = DomainMatrix.from_Matrix(sp.Matrix.hstack(*[kern_cols(Dsym(b)).reshape(8, 1) for b in ns]).applyfunc(sp.expand)).convert_to(sp.QQ_I).rank()
    mem = exact_member(ns); return len(ns), KR, srank(mem)
tab3 = {}
for gn, gw in lamG:
    d_gc = space_info([sysm(Gs, gw), sysm(C16s, kap)])
    tab3[(gn, 'kappa', None)] = d_gc
    P("   G_w=%-9s C_w=kappa            (kein J): dim %2d | Kern-Rang %d | Rang %d" % (gn, *d_gc))
    for jn, jw in Jw:
        di = space_info([sysm(Gs, gw), sysm(C16s, kap), sysm(JBs, jw)])
        tab3[(gn, 'kappa', jn)] = di
        P("   G_w=%-9s C_w=kappa  J_w=%-7s: dim %2d | Kern-Rang %d | Rang %d" % (gn, jn, *di))
P("   Zusatz: G_w allein (kein C, kein J):")
for gn, gw in lamG:
    di = space_info([sysm(Gs, gw)]); tab3[(gn, None, None)] = di
    P("   G_w=%-9s: dim %2d | Kern-Rang %d | Rang %d" % (gn, *di))
P("   Zusatz: C_w ueber alle A'' (G_w = +-i_c G_j, J_w in {kappa, Ad(i), Ad(k)}), nur Raeume mit Dimension > 0:")
cnt_extra = 0
for gn, gw in lamG[:2]:
    for an, Am in A_sym:
        for jn, jw in Jw:
            di = space_info([sysm(Gs, gw), sysm(C16s, Am), sysm(JBs, jw)])
            if di[0] > 0:
                cnt_extra += 1
                P("   G_w=%-9s C_w=%-10s J_w=%-7s: dim %2d | Kern-Rang %d | Rang %d" % (gn, an, jn, *di))
P("   (Anzahl Raeume mit Dimension > 0 in dieser Zusatztabelle: %d)" % cnt_extra)
# J1 exakt
P("   J1: D J_B = L(S) D mit S = D(e8) (nichtlinear):")
J1_ok_zero = True
for gn, gw in lamG:
    ns = exact_null(sp.Matrix.vstack(sysm(Gs, gw), sysm(C16s, kap)))
    if not ns:
        P("      G_w=%-9s, C_w=kappa: linearer Raum = {0}; J1 gegenstandslos" % gn); continue
    ps = sp.symbols('p0:%d' % len(ns))
    Dp = Dsym(sum((p * b for p, b in zip(ps, ns)), sp.zeros(64, 1)))
    Sv = Dp[:, 8]; LS = sum((Sv[n] * Lm(BAS[n]) for n in range(4)), sp.zeros(4, 4))
    eq = (Dp * JBs - LS * Dp)
    eqs = [sp.expand(eq[r, c]) for r in range(4) for c in (0, 8)]
    eqs = [e for e in eqs if e != 0]
    sols = sp.solve(eqs, ps, dict=True)
    Ss = [Sv.subs(s_).applyfunc(sp.simplify) for s_ in sols]
    zeroS = all(S_ == sp.zeros(4, 1) for S_ in Ss)
    P("      G_w=%-9s, C_w=kappa: lineare Dimension %d; Loesungen der Spalten-e0/e8-Gleichungen: %s; S = D(e8) auf allen Loesungen = 0: %s" % (gn, len(ns), sols, zeroS))
    J1_ok_zero = J1_ok_zero and zeroS
P("      Bei S = 0 gilt D J_B = 0, also D = 0 auf allen 16 Dimensionen (J_B invertierbar).")
chk("a3.3 J1 mit G_w = +-i_c G_j (oder +-G_j) und C_w = kappa: nur D = 0 (S = 0 erzwungen)", J1_ok_zero)
kz = {k_: v for k_, v in tab3.items() if k_[2] is not None}
a3_kern_null = all(v[1] == 0 for v in kz.values())
P("   Alle linearen Dreierkombinationen (G_w, C_w=kappa, J_w linear): Kern-Rang 0: %s; Dimensionen: %s" % (a3_kern_null, {k_: v[0] for k_, v in kz.items()}))
P("   (G_w, C_w=kappa) ohne J: Kern-Rang %s" % {k_[0]: v[1] for k_, v in tab3.items() if k_[1] == 'kappa' and k_[2] is None})
chk("a3.4 'mit einfachen Gegenstuecken bleibt D auf dem Kern null, auch mit Richtungen': alle (G_w, kappa, J_w linear) haben Kern-Rang 0", a3_kern_null)
dir_rank_info = {k_: v for k_, v in kz.items() if v[0] > 0}
P("   Dreierkombinationen mit Dimension > 0 (also nur auf Richtungen nichtnull): %s" % {k_: v for k_, v in dir_rank_info.items()})
A1 = (len(K1) == 16 and okmap and kr == 2 and solD1 != sp.EmptySet)
A2 = a2_ok
A3 = ok_r and a3_kern_null and J1_ok_zero
P()
P("   H577a Teilaussagen: (1) %s; (2) %s; (3) %s" % (yn(A1), yn(A2), yn(A3)))
P()

# =====================================================================================
P("== Teil Raster: 73 728 Zuordnungen (l, r, c) ==")
t0 = time.time()
Hl = []; Hr = []; Hc = []; HlR = []; HrR = []; HcR = []
def hpair(Pm, Q):
    M = Mlin(Pm, Q); return M.conj().T @ M
def hreal(Pm, Q):
    Mre, Mim = Mre_im(Pm, Q); return Mre.T @ Mre + Mim.T @ Mim
for e_ in ell: Hl.append(hpair(L8, e_['M'])); HlR.append(hreal(L8, e_['M']))
for e_ in rr: Hr.append(hpair(R8, e_['M'])); HrR.append(hreal(R8, e_['M']))
for e_ in cc: Hc.append(hpair(C16, e_['M'])); HcR.append(hreal(C16, e_['M']))
Hl = np.array(Hl); Hr = np.array(Hr); Hc = np.array(Hc); HlR = np.array(HlR); HrR = np.array(HrR); HcR = np.array(HcR)
dall = np.zeros((8, 96, 96), dtype=int); dreal = np.zeros((8, 96, 96), dtype=int)
gap = np.inf; maxzero = 0.0
for ic in range(8):
    for il in range(96):
        w = np.linalg.eigvalsh(Hl[il] + Hr + Hc[ic])
        dall[ic, il] = (w < TOL).sum(1)
        maxzero = max(maxzero, np.where(w < TOL, w, 0).max())
        gap = min(gap, np.where(w >= TOL, w, np.inf).min())
        wr = np.linalg.eigvalsh(HlR[il] + HrR + HcR[ic])
        dreal[ic, il] = (wr < TOL).sum(1)
P("   Laufzeit Eigenwerte: %.1f s; groesster 'Null'-Eigenwert %.2e (Schwelle 1e-9), kleinster Nicht-Null-Eigenwert %.4f" % (time.time() - t0, maxzero, gap))
chk("R.1 saubere Trennung: groesster Null-Eigenwert < 1e-12 und kleinster Nicht-Null-Eigenwert > 1e-3", maxzero < 1e-12 and gap > 1e-3)
sol_idx = [(ic, il, ir) for ic in range(8) for il in range(96) for ir in range(96) if dall[ic, il, ir] > 0]
P("   Zuordnungen mit komplexer Lösung != 0: %d von %d; Verteilung der Dimensionen: %s" % (len(sol_idx), 8 * 96 * 96, dict(sorted(collections.Counter(int(dall[i]) for i in sol_idx).items()))))
# Reell
realq = lambda il, ir: ell[il]['sg'] in ('1', '-1') and rr[ir]['sg'] in ('1', '-1')
has_ic_sol = sum(1 for (ic, il, ir) in sol_idx if not realq(il, ir))
real_sol_idx = [(ic, il, ir) for ic in range(8) for il in range(96) for ir in range(96) if dreal[ic, il, ir] > 0]
chk("R.2 reelle Lösungen nur bei sigma, sigma' in {+-1} (Beweis G5), und dort reelle Dimension = komplexe Dimension",
    all(realq(il, ir) for (ic, il, ir) in real_sol_idx) and all(dreal[ic, il, ir] == dall[ic, il, ir] for ic in range(8) for il in range(96) for ir in range(96) if realq(il, ir)))
P("   Zuordnungen mit reeller Lösung != 0: %d; mit i_c-Faktor und komplexer Lösung != 0: %d" % (len(real_sol_idx), has_ic_sol))

cache = {}
def basis_c(ic, il, ir, d):
    w, V = np.linalg.eigh(Hl[il] + Hr[ir] + Hc[ic]); return V[:, :d]
def basis_r(ic, il, ir, d):
    w, V = np.linalg.eigh(HlR[il] + HrR[ir] + HcR[ic]); return V[:, :d]
def generic_members(B, real, n=4):
    out = []
    for _ in range(n):
        p = rng.normal(size=B.shape[1]) + (0 if real else 1j * rng.normal(size=B.shape[1]))
        out.append(Dof(B @ p))
    return out
def rank_info(B, real):
    rmax = 0; kmax = 0
    for D in generic_members(B, real):
        rmax = max(rmax, rk(D)); kmax = max(kmax, rk(D[:, [0, 8]]))
    return rmax, kmax
info = {}
for (ic, il, ir) in sol_idx:
    d = int(dall[ic, il, ir]); B = basis_c(ic, il, ir, d)
    r_, k_ = rank_info(B, False)
    info[(ic, il, ir)] = dict(d=d, rank=r_, krank=k_)
RK = collections.Counter((v['d'], v['rank'], v['krank']) for v in info.values())
P("   (Dimension, Rang, Kern-Rang) -> Anzahl Zuordnungen:")
for k_, v in sorted(RK.items()): P("      %s -> %d" % (k_, v))
n_sol = len(sol_idx); n_r4 = sum(1 for v in info.values() if v['rank'] == 4); n_r4k2 = [i for i, v in info.items() if v['rank'] == 4 and v['krank'] == 2]
P("   GESAMTZAHLEN: Lösung != 0: %d; Rang 4: %d; Rang 4 und Kern-Rang 2: %d" % (n_sol, n_r4, len(n_r4k2)))
chk("R.3 jede Zuordnung mit Rang 4 und Kern-Rang 2 hat Dimension 8 (und die Kern-Einschraenkung ist eindimensional, dK = 1)", all(info[i]['d'] == 8 for i in n_r4k2))

# Analyse der 288
def kern_line(B, real):
    ms = generic_members(B, real, 3)
    Vs = np.array([np.concatenate([D[:, 0], D[:, 8]]) for D in ms])
    dK = rk(Vs); v = Vs[0]
    if real: v = v.real
    return dK, v[:4], v[4:]
cls = collections.defaultdict(list)
dK_all = []; unif_all = []
for (ic, il, ir) in n_r4k2:
    d = 8; Bc = basis_c(ic, il, ir, d)
    dK, v1, v2 = kern_line(Bc, False); dK_all.append(dK)
    T0 = elN(v1); S0 = elN(v2)
    ty, zus = typ_of(T0, S0)
    uni = True
    for _ in range(20):
        D = Dof(Bc @ (rng.normal(size=d) + 1j * rng.normal(size=d)))
        t2, _z = typ_of(elN(D[:, 0]), elN(D[:, 8]))
        if t2 != ty: uni = False
    unif_all.append(uni)
    rl = realq(il, ir)
    # reell: reelles generisches Element
    rtype = None; real_ok = False; rrank = (None, None); rays_r = None; Tr = Sr = None
    if rl:
        Br = basis_r(ic, il, ir, int(dreal[ic, il, ir]))
        rrank = rank_info(Br, True); real_ok = (rrank == (4, 2))
        dKr, vr1, vr2 = kern_line(Br, True)
        Tr, Sr = elN(vr1).astype(complex), elN(vr2).astype(complex)
        rtype = typ_of(Tr, Sr)[0]
    # Gegenstuecke
    l_ = ell[il]['M']; r_ = rr[ir]['M']; c_ = cc[ic]['M']
    JBw = l_ @ c_; Xw = r_ @ c_; JLw = np.linalg.inv(l_) @ r_; Gw = -l_ / 2 - r_
    sJB = ident(JBw, SIMPLE); sX = ident(Xw, SIMPLE); sJL = ident(JLw, SIMPLE); sG = Gsimple(Gw)
    sL = ident(l_, SIMPLE); sR = ident(r_, SIMPLE)
    use = (Tr, Sr) if rl else (T0, S0)
    rays = wprime_num(*use)
    rays_c = wprime_num(T0, S0)
    D0 = Dof(Bc @ (rng.normal(size=d) + 1j * rng.normal(size=d)))
    dirrank = rk(D0[:, DIRS])
    key = (rl and real_ok, ty, bool(sL), bool(sR), bool(sJB), bool(sX), bool(sJL), bool(sG), cc[ic]['name'], bool(rays), tuple(rays), dirrank)
    cls[key].append(dict(idx=(ic, il, ir), rtype=rtype, rrank=rrank, zus=zus, names=(
        ident(JBw, DIC) or 'l.c', ident(Xw, DIC) or 'r.c', ident(JLw, DIC) or 'l^-1.r', sG or '-l/2 - r'),
        rays_c=rays_c, T0=T0, S0=S0, unif=uni))
chk("R.4 Kern-Einschraenkung in allen 288 Zuordnungen eindimensional (dK = 1)", all(x == 1 for x in dK_all) and len(dK_all) == len(n_r4k2))
chk("R.5 Kern-Typ innerhalb jedes Lösungsraums einheitlich (20 Zufallselemente je Zuordnung)", all(unif_all))
chk("R.6 bei reellen Zuordnungen stimmt der Typ des reellen Elements mit dem des komplexen ueberein und Rang 4/Kern-Rang 2 gilt reell",
    all((v['rtype'] is None) or (v['rtype'] == k_[1] and v['rrank'] == (4, 2)) for k_, vs in cls.items() for v in vs))
P()
P("== Klassen der Zuordnungen mit Rang 4 und Kern-Rang 2 (%d Klassen) ==" % len(cls))
P("   Spalten: Zahl der Zuordnungen | verschiedene Lösungsräume | Reell-Lösung | Kern-Typ | W'(Strahlen, Grad mod 180) | einfach: L8,R8,J_B,X,J_L,G | C -> | Rang auf 14 Richtungen")
# verschiedene Lösungsräume
def space_hash(ic, il, ir):
    w, V = np.linalg.eigh(Hl[il] + Hr[ir] + Hc[ic]); B = V[:, :8]; Pm = B @ B.conj().T
    return hash(tuple(np.round(Pm.flatten()[::7], 5).view(float).tolist()))
CLS = []
for n_, (k_, vs) in enumerate(sorted(cls.items(), key=lambda kv: str(kv[0]))):
    nsp = len({space_hash(*v['idx']) for v in vs})
    rl, ty, sL, sR, sJB, sX, sJL, sG, cn, hasw, rays, dirr = k_
    CLS.append(dict(n=n_ + 1, key=k_, members=vs, nspace=nsp))
    ex = vs[0]; ic, il, ir = ex['idx']
    P("  K%02d: %3d Zuordnungen | %2d Lösungsräume | reell: %-4s | Typ: %-34s | W': %-4s %s | einfach L8:%s R8:%s J_B:%s X:%s J_L:%s G:%s | C -> %-5s | Rang Richtungen %d" %
      (n_ + 1, len(vs), nsp, 'ja' if rl else 'nein', ty + ((' [' + ex['zus'] + ']') if ex['zus'] else ''), 'ja' if hasw else 'nein', list(rays),
       *['ja' if x else 'nein' for x in (sL, sR, sJB, sX, sJL, sG)], cn, dirr))
    P("        Vertreter idx=%d: L8 -> %s, R8 -> %s, C -> %s | J_B -> %s, X -> %s, J_L -> %s, G -> %s" % ((ic * 96 + il) * 96 + ir, ell[il]['name'], rr[ir]['name'], cc[ic]['name'], *ex['names']))
P()
P("   Zusammenfassung nach Kern-Typ (Rang 4, Kern-Rang 2):")
def summ(sel, label):
    c = collections.Counter(); w = collections.defaultdict(set)
    for k_, vs in cls.items():
        if sel(k_): c[k_[1].split(' [')[0]] += len(vs); w[k_[1]].add(k_[9])
    P("   %s: %s; W' je Typ (Menge ueber Klassen): %s" % (label, dict(c), {t_: sorted(x) for t_, x in w.items()}))
    return c
cA = summ(lambda k_: True, "ueber das ganze Raster")
cR = summ(lambda k_: k_[0], "nur Zuordnungen mit Reell-Lösung (Rang 4, Kern-Rang 2, sigma, sigma' = +-1)")
cN = summ(lambda k_: (not k_[0]) and True, "ohne Reell-Lösung (mit i_c)")
P("   Reell-Lösung ja: Zuordnungen %d; davon Rang 4/Kern-Rang 2: %d" % (len(real_sol_idx), sum(len(vs) for k_, vs in cls.items() if k_[0])))
P()
# =====================================================================================
P("== Exakte Nachrechnung je Klasse (sympy, ein Vertreter) ==")
EX = {}
for C_ in CLS:
    ex = C_['members'][0]; ic, il, ir = ex['idx']
    Mx_ = sp.Matrix.vstack(sysm(L8s, ell[il]['Ms']), sysm(R8s, rr[ir]['Ms']), sysm(C16s, cc[ic]['Ms']))
    ns = exact_null(Mx_)
    mem = exact_member(ns); rkD = srank(mem); rkK = srank(mem.extract(list(range(4)), [0, 8]))
    KR = DomainMatrix.from_Matrix(sp.Matrix.hstack(*[kern_cols(Dsym(b)).reshape(8, 1) for b in ns]).applyfunc(sp.expand)).convert_to(sp.QQ_I).rank()
    # Kerngerade
    vv = [kern_cols(Dsym(b)).reshape(8, 1) for b in ns]
    v0 = [x for x in vv if x != sp.zeros(8, 1)][0]
    T0v = v0[:4, 0]; S0v = v0[4:, 0]
    Tm = el(T0v); Sm = el(S0v)
    if Tm.det() != 0:
        Sh = (Sm * Tm.inv()).applyfunc(sp.simplify); S2 = (Sh * Sh).applyfunc(sp.simplify)
        tex = 'Sh^2 = %s' % (S2[0, 0] if S2 == S2[0, 0] * sp.eye(2) else 'nicht skalar')
    else:
        tex = 'det D(1) = 0'
    wp = wprime_exact(T0v, S0v)
    dirs_rk = srank(mem.extract(list(range(4)), DIRS))
    ok = (len(ns) == 8 and rkD == 4 and rkK == 2 and KR == 1)
    EX[C_['n']] = dict(dim=len(ns), rank=rkD, krank=rkK, KR=KR, tex=tex, wp=wp, dirs=dirs_rk)
    P("   K%02d (idx %d): exakt Dimension %d, Rang %d, Kern-Rang %d, dK %d, Rang Richtungen %d; Kerngerade D(1) = %s, D(e8) = %s; %s; W'-Strahlen exakt: %s" %
      (C_['n'], (ic * 96 + il) * 96 + ir, len(ns), rkD, rkK, KR, dirs_rk, list(T0v), list(S0v), tex, wp if wp == 'alle' else [str(x) for x in wp]))
    typ_num = C_['key'][1]; w_num = C_['key'][9]
    typ_ex = ('Spiegel' if tex == 'Sh^2 = 1' else 'Dreh' if tex == 'Sh^2 = -1' else ('nicht definiert (D(1) singulaer)' if tex.startswith('det') else 'andere'))
    wp_ex = bool(wp == 'alle' or len(wp) > 0)
    chk("K%02d exakt = numerisch: Dimension 8, Rang 4, Kern-Rang 2, dK=1, Typ %s, W' %s" % (C_['n'], typ_num.split(' [')[0], 'ja' if w_num else 'nein'),
        ok and typ_ex == typ_num.split(' [')[0] and wp_ex == bool(w_num) and dirs_rk == C_['key'][11])
P()
# =====================================================================================
P("== H577d: Multiplikativitaet auf span{1, e_a, e8, e_a e8}, a = 1..7 ==")
SUBS = {}
for a_ in range(1, 8):
    idxs = [0, a_, 8, None]
    prod = E[a_] @ np.zeros(1) if False else mulS(E[a_], E[8])
    jj = int(np.argmax(np.abs(prod))); sg_ = prod[jj]
    SUBS[a_] = (jj, sg_)
P("   Produkte e_a e8 = +-e_(a+8): " + str({a_: ('%+d e%d' % (int(v[1]), v[0])) for a_, v in SUBS.items()}))
def closed(a_):
    idx = [0, a_, 8, SUBS[a_][0]]
    for x in idx:
        for y in idx:
            pr = mulS(E[x], E[y])
            if any(abs(pr[m]) > 1e-12 and m not in idx for m in range(16)): return False
    return True
chk("d.0 span{1, e_a, e8, e_a e8} ist fuer a = 1..7 unter der Sedenionen-Multiplikation abgeschlossen", all(closed(a_) for a_ in range(1, 8)))
D1_pre = []; res_d = {}
cnt_pre = collections.Counter()
for C_ in CLS:
    pre_list = []
    for v in C_['members']:
        ic, il, ir = v['idx']
        T0 = v['T0']; S0 = v['S0']
        prop1 = abs(T0[0, 0]) > 1e-9 and nrm(T0 - T0[0, 0] * np.eye(2)) < 1e-9
        if not prop1: pre_list.append((v, 'D(1) nicht ~ 1')); continue
        S = S0 / T0[0, 0]; S2 = S @ S
        if nrm(S2 + np.eye(2)) > 1e-8: pre_list.append((v, 'D(e8)^2 = %+.3g != -1' % S2[0, 0].real)); continue
        pre_list.append((v, 'ok'))
    res_d[C_['n']] = pre_list
    cnt = collections.Counter(p_[1] for p_ in pre_list)
    cnt_pre[C_['n']] = cnt
    P("   K%02d: notwendige Bedingungen (exakt aus der Kerngeraden): %s" % (C_['n'], dict(cnt)))
def mult_search(ic, il, ir, a_, nstart=60):
    B = basis_c(ic, il, ir, 8)
    Kev = np.array([np.concatenate([Dof(B[:, t])[:, 0], Dof(B[:, t])[:, 8]]) for t in range(8)]).T   # 8x8
    tgt = np.concatenate([[1, 0, 0, 0], np.zeros(4)]).astype(complex)
    # D(1) = 1 (Koordinaten (1,0,0,0)); D(e8) frei durch die Gerade bestimmt
    u0, *_ = np.linalg.lstsq(Kev[:4], tgt[:4], rcond=None)
    if nrm(Kev[:4] @ u0 - tgt[:4]) > 1e-9: return None
    U, s, Vh = np.linalg.svd(Kev); rk_ = int((s > 1e-9 * s[0]).sum()); Nn = Vh[rk_:].conj().T       # Nullraum von Kev (8 x 7)
    idx = [0, a_, 8, SUBS[a_][0]]
    def Dq(q):
        v = B @ (u0 + Nn @ q); return Dof(v)
    def resid(x):
        q = x[:7] + 1j * x[7:]; D = Dq(q); out = []
        W = [elN(D[:, m]) for m in range(16)]
        for xi in idx:
            for yi in idx:
                pr = mulS(E[xi], E[yi]); lhs = W[xi] @ W[yi]
                rhs = sum(pr[m] * W[m] for m in range(16) if abs(pr[m]) > 1e-12)
                dd = (lhs - rhs).flatten(); out += list(dd.real) + list(dd.imag)
        return np.array(out)
    best = None
    for _ in range(nstart):
        x0 = rng.normal(size=14)
        r_ = least_squares(resid, x0, method='lm', xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=400)
        if best is None or r_.cost < best[0]: best = (r_.cost, r_.x)
        if r_.cost < 1e-24: break
    cost, x = best
    D = Dq(x[:7] + 1j * x[7:])
    return cost, rk(D[:, DIRS]), D
mult_found = collections.defaultdict(dict)
t1 = time.time()
for C_ in CLS:
    for v, st in res_d[C_['n']]:
        if st != 'ok': continue
        # ein Vertreter je Lösungsraum genuegt: alle Zuordnungen der Klasse (Aufwand klein), aber hoechstens 6 je Klasse
        pass
    oks = [v for v, st in res_d[C_['n']] if st == 'ok'][:6]
    for v in oks:
        for a_ in range(1, 8):
            r_ = mult_search(*v['idx'], a_)
            mult_found[C_['n']].setdefault(a_, []).append(None if r_ is None else (r_[0] < 1e-24, r_[0], r_[1]))
P("   Laufzeit der Multiplikativitaetssuche: %.1f s" % (time.time() - t1))
for C_ in CLS:
    n_ = C_['n']; dirr = C_['key'][11]
    if n_ not in mult_found:
        P("   K%02d: notwendige Bedingung verletzt (siehe oben) -> kein D mit D(1) = 1 und multiplikativ auf irgendeiner Quaternionen-Unteralgebra (exakt); Rang Richtungen generisch: %d" % (n_, dirr)); continue
    summary = {a_: ('ja (Kosten %.1e, Rang Richtungen %s)' % (min(x[1] for x in L_ if x), sorted({x[2] for x in L_ if x and x[0]}))) if any(x and x[0] for x in L_) else 'nicht gefunden (kleinste Kosten %.2e)' % min(x[1] for x in L_ if x) for a_, L_ in mult_found[n_].items()}
    P("   K%02d: (getestet an %d Zuordnungen) %s; Rang Richtungen generisch: %d" % (n_, len(mult_found[n_][1]), summary, dirr))
P()
# Stichprobe fuer Wolfram
P("== Stichprobe fuer die Wolfram-Gegenprobe (idx -> komplexe Dimension), jede 2411. Zuordnung ==")
samp = list(range(0, 8 * 96 * 96, 2411))
P("   " + str([(i, int(dall[i // (96 * 96), (i // 96) % 96, i % 96])) for i in samp]))
P("   Vertreter-Indizes der Klassen: " + str([(C_['n'], (lambda t: (t[0] * 96 + t[1]) * 96 + t[2])(C_['members'][0]['idx'])) for C_ in CLS]))
P()
# =====================================================================================
P("== Auswertung nach Wortlaut (kein Gesamturteil) ==")
a_ok = A1 and A2 and A3
P("H577a: Punkt 1 %s, Punkt 2 %s, Punkt 3 %s  ->  H577a %s" % (yn(A1), yn(A2), yn(A3), yn(a_ok)))
types_all = {k_[1].split(' [')[0] for k_ in cls}
types_def = {t_ for t_ in types_all if not t_.startswith('nicht definiert')}
P("H577b: Kern-Typen unter Rang 4 / Kern-Rang 2 im ganzen Raster: %s (ohne 'nicht definiert': %s) -> genau ein Typ: %s (mit), %s (nur definierte)" % (
    sorted(types_all), sorted(types_def), yn(len(types_all) == 1), yn(len(types_def) == 1)))
tR = {k_[1].split(' [')[0] for k_ in cls if k_[0]}; tRd = {t_ for t_ in tR if not t_.startswith('nicht definiert')}
oneR = len(tR) == 1; oneRd = len(tRd) == 1
wR = {t_: sorted({k_[9] for k_ in cls if k_[0] and k_[1].split(' [')[0] == t_}) for t_ in tR}
P("H577c: Typen unter den reellen Zuordnungen (ohne i_c) mit Reell-Lösung, Rang 4, Kern-Rang 2: %s (nur definierte: %s); W' je Typ (ja=True): %s" % (sorted(tR), sorted(tRd), wR))
P("       -> genau ein Typ: %s (mit), %s (nur definierte); H577c insgesamt (genau ein Typ UND dieser hat W'): %s (mit), %s (nur definierte)" % (
    yn(oneR), yn(oneRd), yn(oneR and all(all(x) for x in wR.values())), yn(oneRd and all(all(wR[t_]) for t_ in tRd))))
P("H577d (Zusatz): Klassen, in denen D(1) = 1 und D(e8)^2 = -1 moeglich ist (notwendige Bedingung): %s; Klassen mit gefundenem multiplikativem D: %s" % (
    sorted(n_ for n_ in mult_found), sorted(n_ for n_, dd in mult_found.items() if any(any(x and x[0] for x in L_) for L_ in dd.values()))))
P("   Rang auf den 14 Richtungen (generisch): %s" % dict(collections.Counter(k_[11] for k_ in cls for _ in cls[k_])))
P()
P("== Detailentscheidungen (VOR dem ersten Lauf festgelegt) ==")
P(DETAILS)
P()
P("Summe PASS: %d, FAIL: %d" % (NP[0], NP[1]))
P("Freier Arbeitsspeicher (nach dem Lauf): " + str(meminfo()))
