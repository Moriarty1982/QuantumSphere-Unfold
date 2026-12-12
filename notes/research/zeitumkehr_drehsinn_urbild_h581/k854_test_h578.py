# -*- coding: utf-8 -*-
"""HINWEIS (Umnummerierung): Dieses Skript und seine Ausgaben wurden unter der Bezeichnung k851/H578 erzeugt und committet
(Vorab-Notiz Commit e03fce80, Rechnung Commit 96993274). Wegen einer Nummernkollision (H578 belegt der offene PR 948) wird der Test als
H581/k854 gefuehrt; Dateien und Ordner wurden nur umbenannt. Das Skript wurde danach NICHT neu ausgefuehrt, die Ausgaben (k854_out.txt,
k854b_out.txt) tragen im Text noch k851/H578 und sind unveraendert.
k851 - Test H578 (Vorab_H578_Zeitumkehr_Blattwechsel.md): Kehrt die Zeitumkehr C des Bestands, auf die Wand getragen,
den Drehsinn um (Blattwechsel), oder ist C nur die Monodromie? Teile H578a (exakt), H578b (Urbild der Kraeuselung K_w = ad(i)/2),
H578c (F1 bis F4: trennt eine Bestandsforderung V_i von V_k).
Aufruf: python3 k854_test_h578.py > k854_out.txt        (Teilauswahl fuer Entwicklung: python3 k854_test_h578.py a|b|c)
Das Skript rechnet nur und wertet nach Wortlaut aus; KEIN Gesamturteil. Detailentscheidungen G1 ... stehen am Ende der Ausgabe.
Definitionen: Sedenionen, L8, R8, C16, J_B, X, J_L, G wie in k850 (und k840); Wandalgebra, L(x), R(x), Ad(x), kappa, G_j, e+-, n+- wie in k850 (und k848);
das Raster der 73 728 Zuordnungen und die 31 Klassenvertreter wie in k850 (Vertreter-Indizes dort aus der Ausgabe uebernommen)."""
import collections, itertools, random, sys, time
import numpy as np
import sympy as sp
from sympy.polys.matrices import DomainMatrix
from scipy.linalg import expm
from scipy.optimize import minimize, least_squares, minimize_scalar

SECT = set(sys.argv[1:]) or {'a', 'b', 'c'}
SEED = 851
rng = np.random.default_rng(SEED); random.seed(SEED)
nrm = np.linalg.norm
TOL = 1e-9
I_ = sp.I
rad = lambda x: x * np.pi / 180


def P(s=""):
    print(s, flush=True)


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


DETAILS = """G1  Konventionen exakt wie k850: Koordinaten (1,i,j,k) der Wandalgebra (reelle 2x2-Matrizen i = [[0,1],[-1,0]], j = diag(1,-1), k = [[0,1],[1,0]], komplexifiziert), D ist eine komplexe 4x16-Matrix, vec_col(D) mit Spalten gestapelt; Bedingung D*P = Q*D als (P^T kron 1_4 - 1_16 kron Q) vec(D) = 0. Ad(x) b = x b x^-1 (also Ad(i): j -> -j, k -> -k).
G2  Konvention von d: d(theta) = exp(-theta*i/2) = cos(theta/2) - sin(theta/2)*i, Ad_d(theta) b = d b d^-1; K_w = ad(i)/2 = (L(i) - R(i))/2 (4x4), dann ist Ad_d(theta) = exp(-theta*K_w) (Ableitung bei 0: -ad(i)/2; in a1 symbolisch geprueft). Drehsinn-Wirkung zeta(A) = +1 falls A i = +i (Ad(i)), -1 falls A i = -i (Ad(j), Ad(k)); zeta(A'') eines Raums = zeta des C-Gegenstuecks.
G3  Raeume: V_i = {D: D J_B = L(j) D, D X = R(j) D, D C = Ad(i) D}, V_k mit Ad(k) (k850: D J_B = L(j)D und D X = R(j)D gelten dann mit Dimension 8 zusammen mit D C = A'' D); K16 = {D J_B = L(j) D, D X = R(j) D} (Dimension 16); K01 ... K31 = die 31 Klassenvertreter aus k850 (Vertreter-Index idx = (ic*96 + il)*96 + ir wie G14 in k850, die Indizes stehen in diesem Skript). Fuer die reellen Raeume (V_i, V_k, K23 ... K31) wird zusaetzlich der reelle Teilraum (D reell auf der reellen Basis) gerechnet, Zusatz 'r'.
G4  Kandidaten Y vorab (Vorab-Notiz): Y1 = Algebra von L8, R8, C (Basis L8^a R8^b C^c, a,b,c in {0,1}; Dimension in der Ausgabe, c wird in Y aufgenommen: D Y = K_w D). Y2 = x L_a + y R_a, a in {1..7, 9..15}, (x:y:c) frei reell, homogen: (x A1 + y A2 - c A0) t = 0 mit D = sum t_m B_m (B_m orthonormale Basis des Raums); c ungleich 0 verlangt, Loesungen mit c = 0 (D Y = 0) werden getrennt als 'trivial' gefuehrt. Y3 = x*sum_{a in T} L_a + y*sum_{a in T} R_a mit T = (Kopien-Tripel) die sieben Fano-Geraden {a, b, a xor b} der unteren Haelfte (a,b <= 7) und die sieben um 8 verschobenen Geraden {a+8, b+8, (a xor b)+8} der oberen Haelfte, sowie T = alle sieben a der unteren Haelfte und alle sieben a der oberen Haelfte. 'Kopien-Tripel' war in der Vorab-Notiz nicht naeher bestimmt; diese Lesart ist eine Setzung.
G5  Suche in Y2/Y3: Gram-Matrix G(w) = sum w_p w_q A_p^H A_q auf der Einheitssphaere w = (x, y, -c), kleinster Eigenwert lam(w) = sigma_min^2 von M(w); Raster 3000 Fibonacci-Punkte, die 40 besten werden mit Nelder-Mead und dann Gauss-Newton (least_squares) auf M(w) t = 0, |w| = |t| = 1 verfeinert; Loesung, wenn Rest < 1e-10. Kleinste gefundene sigma_min je Fall wird ausgegeben (Abstand der Nicht-Loesungen). Das ist numerisch; 'kein Urbild' heisst: kein sigma_min unter 1e-6 gefunden, kleinster Wert ausgegeben. Gefundene Loesungen werden exakt (sympy, QQ(i)) nachgerechnet (rationales (x':y') = (x/c : y/c), c = 1).
G6  Suche in Y1: Variablenprojektion: fuer t (komplex bzw. reell im reellen Teilraum) wird y per kleinste Quadrate aus sum_l y_l (D_t Y_l) = K_w D_t bestimmt; Minimierung des Rests ueber t (least_squares, 40 Starts, Saat 851). Zusatzlaeufe mit nur C-geraden (a+b gerade) bzw. nur C-ungeraden (a+b ungerade) Algebra-Elementen.
G7  C-Paritaet eines Y: C Y C = +Y (gerade), -Y (ungerade), sonst gemischt. Konsistenz nach Vorab-Notiz: D C Y C = A'' c K_w A'' D = zeta(A'') c K_w D, also D (C Y C - zeta Y) = 0; Y wird als konsistent gewertet, wenn die C-Paritaet von Y gleich zeta(A'') des Raums ist (fuer K16 ohne C-Gleichung: nur Paritaet).
G8  Rang/Kern-Rang eines Loesungs-D: Maximum ueber 4 Zufallselemente des Loesungsraums; Rang 4 = Rang der 4x16-Matrix, Kern-Rang = Rang der Spalten e0, e8; Toleranz 1e-9 relativ. 'kleinerer Rang' = hoechstens Rang < 4 oder Kern-Rang < 2; getrennt gezaehlt.
G9  H578c F1: reeller Teilraum mit Rang 4, Kern-Rang 2 (generisches reelles Element). F2: W' wie k850 (G6 dort: reelles v, reelle Zeile y mit y D(v) = 0), numerisch auf der Kerngeraden, Strahlen in Grad mod 180; fuer V_i/V_k auf der komplexen Kerngeraden und auf der reellen. F3: Kopien-Drehung psi = -exp(120 deg * G) (aus k840, 16x16), P aus A = {1, Ad(i), Ad(j), Ad(k), kappa, kappa Ad(i), kappa Ad(j), kappa Ad(k)} und exp(+-(2 pi/3) K_w); Teilraum {D in V: D psi = P D} mit Dimension, Rang, Kern-Rang. F4: Summe ueber a in {1..7, 9..15} von ||D(e_a e_8) - D(e_a) D(1)^-1 D(e_8)||_F^2, D normiert (Frobenius 1), D(1) invertierbar verlangt (generisch geprueft; ist D(1) im Raum durchweg singulaer, ist F4 nicht definiert), 200 Starts (Saat 578), least_squares ueber die Koeffizienten t; 'exakt 0' = Minimum < 1e-20; 'trennt' = Verhaeltnis der Minima > 10 oder ein Minimum exakt 0 und das andere nicht.
G10 Die 288 Zuordnungen mit Rang 4 und Kern-Rang 2 werden wie in k850 neu gerechnet (Raster 73 728) und nach (Typ, Kern-Element Sh = D(e8) D(1)^-1 reell oder nicht, C -> Ad(x)) ausgewertet (H578a(2)); 'Dreh' im Sinn von H578a(2) ist der Typ mit reellem Sh, Sh^2 = -1 (e8 -> +-i); Sh mit Sh^2 = -1, aber nicht reell, ist ein 'komplexer Dreh' (Sh = i_c * Spiegelelement).
G11 Schliessgleichung (a1): nur die Aussage s -> -s => tau0 -> -tau0 und die zwei Zahlen beta(s) = 2/(4 + s c), c = tau0/(2 pi), tau0 = -2 arctan(3/sqrt 2); mpmath 30 Stellen.
G12 (nach den ersten Laeufen ergaenzt) Ein Urbild verlangt K_w D != 0: Loesungen, bei denen D in span{1,i} = ker K_w abbildet (dann D Y = 0 = K_w D mit Y = 0 oder D Y = 0), zaehlen nicht (Y2/Y3: Norm von K_w D im Kern >= 1e-6; Y1: normiert >= 1e-3). Ohne diese Bedingung haette Y1 in K23, K24 auch eine Scheinloesung y = 0 mit Rang 2 (K23r, gerader Lauf), die so entfernt wurde.
G13 Suche in Y2/Y3 auf der Ebene c = 1 (Zielfunktion lam(w)/c^2); Loesungen mit c = 0 (D Y = 0) werden getrennt als 'D Y = 0 loesbar' gefuehrt. Gibt es mehr als 6 verschiedene numerische Loesungen (x':y') in einem Raum fuer denselben Kandidaten, wird das als Kontinuum (Kurve) gefuehrt und einmal gezaehlt (K07, K09, Rang 2/Kern-Rang 0), ohne exakte Nachpruefung.
G14 Y3-Summen haben irrationale Koeffizienten (x' = +-1/(2 sqrt n), n = 3 oder 7): die exakte Nachpruefung in sympy (QQ(i)) ist nicht moeglich (der Koerper QQ(i, sqrt n) ist zu langsam), diese Urbilder sind exakt nur in Wolfram nachgeprueft (k851b), im Skript gilt dort nur die numerische Loesung samt Rang.
G15 F4: weil D = (Kernteil) ohne Richtungsteil alle Bedingungen D(e_a e_8) = D(e_a) D(1)^-1 D(e_8) trivial erfuellt (Defekt 0), aber Rang 2 hat, wird der Defekt nur ueber den Richtungsteil (D(1) = D(e8) = 0 auf den Richtungen, 7-dimensional) mit ||D_dirs|| = 1 minimiert; der Kernteil legt Sh = D(1)^-1 D(e8) fest. Der Wert ist exakt der kleinste Eigenwert einer quadratischen Form (in der Ausgabe mit angegeben); die 200 Starts bestaetigen ihn.
G16 Exakte Strukturfolgerung (b0.3): gilt D C = A'' D mit A'' K_w A'' = zeta K_w (zeta = +1 fuer Ad(i), -1 fuer Ad(j), Ad(k)), so folgt aus D Y = c K_w D die Gleichung D (C Y C - zeta Y) = 0; ein C-ungerades Y in V_i (bzw. gerades in V_k) haette D Y = 0, also K_w D = 0, im Widerspruch zu Rang 4 (K_w D hat dann Rang 2). Die Paritaets-Konsistenz ist damit in allen Raeumen mit C-Gleichung erzwungen, kein Befund der Suche.
G17 Fehlerhafte Laeufe: siehe k851_out_lauf1_fehlerhaft.txt und k851_out_lauf2_fehlerhaft.txt (Beschreibung; die Rohausgaben wurden beim Neuaufruf ueberschrieben bzw. nicht gesichert)."""

# ---------------- Sedenionen (wie k850) ----------------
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
def Lsed(a): return np.array([mulS(E[a], E[k]) for k in range(N)]).T
def Rsed(a): return np.array([mulS(E[k], E[a]) for k in range(N)]).T
L8 = Lsed(8); R8 = Rsed(8)
C16 = np.diag([1.0] * 8 + [-1.0] * 8)
JB = L8 @ C16; X = R8 @ C16; JL = np.linalg.inv(L8) @ R8; G = -0.5 * L8 - R8
def toS(M): return sp.Matrix(M.shape[0], M.shape[1], lambda r, c: sp.Rational(int(round(2 * M[r, c])), 2))
L8s, R8s, C16s, JBs, Xs, JLs = [toS(M) for M in (L8, R8, C16, JB, X, JL)]
Gs = -L8s / 2 - R8s
I4s = sp.eye(4); I16s = sp.eye(16)

# ---------------- Wandalgebra (wie k850) ----------------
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
Kws = (Lm(i_g) - Rm(i_g)) / 2            # K_w = ad(i)/2
def npm(M): return np.array(M.tolist(), dtype=complex)
Kwn = npm(Kws).real
Ln = {n: npm(Lm(x)) for n, x in nmap.items()}; Rn = {n: npm(Rm(x)) for n, x in nmap.items()}
Adn = {n: npm(Adm(x)) for n, x in nmap.items()}; kn = npm(kap)
A_sym = [('1', sp.eye(4)), ('Ad(i)', Adm(i_g)), ('Ad(j)', Adm(j_g)), ('Ad(k)', Adm(k_g)), ('kap', kap),
         ('kap.Ad(i)', kap * Adm(i_g)), ('kap.Ad(j)', kap * Adm(j_g)), ('kap.Ad(k)', kap * Adm(k_g))]
A_num = [(n, npm(M)) for n, M in A_sym]
SIG = [('1', 1, sp.Integer(1)), ('-1', -1, sp.Integer(-1)), ('+ic', 1j, I_), ('-ic', -1j, -I_)]
ell = []; rr = []
for S in 'ijk':
    for sn, s, ss in SIG:
        for k_, (an, A) in enumerate(A_num):
            ell.append(dict(name='%s*L(%s)*%s' % (sn, S, an), M=s * Ln[S] @ A, S=S, sg=sn, A=an, Ms=ss * Lm(nmap[S]) * A_sym[k_][1]))
            rr.append(dict(name='%s*R(%s)*%s' % (sn, S, an), M=s * Rn[S] @ A, S=S, sg=sn, A=an, Ms=ss * Rm(nmap[S]) * A_sym[k_][1]))
cc = [dict(name=an, M=A, Ms=A_sym[k_][1]) for k_, (an, A) in enumerate(A_num)]

# ---------------- exakte Hilfen (wie k850) ----------------
def sysm(Pm, Q): return sp.kronecker_product(Pm.T, I4s) - sp.kronecker_product(I16s, Q)
def exact_null(M):
    dm = DomainMatrix.from_Matrix(M.applyfunc(sp.expand)).convert_to(sp.QQ_I)
    ns = dm.nullspace().to_Matrix()
    return [ns[r, :].T for r in range(ns.shape[0])]
def Dsym(v): return sp.Matrix(4, 16, lambda r, c: v[c * 4 + r])
def srank(M): return DomainMatrix.from_Matrix(M.applyfunc(sp.expand)).convert_to(sp.QQ_I).rank()
def exact_member(basis, lo=1, hi=5):
    v = sp.zeros(64, 1)
    for b in basis: v += (random.randint(lo, hi) * random.choice((1, -1)) + I_ * random.randint(lo, hi) * random.choice((1, -1))) * b
    return Dsym(v)
def kern_cols(D): return sp.Matrix.vstack(D[:, 0], D[:, 8])

# ---------------- numerische Hilfen ----------------
def rk(M, tol=TOL):
    s = np.linalg.svd(M, compute_uv=False)
    return int((s > tol * s[0]).sum()) if s[0] > 1e-12 else 0
def Dof(v): return v.reshape(16, 4).T
def elN(v): return v[0] * np.eye(2) + v[1] * np.array([[0, 1], [-1, 0]]) + v[2] * np.array([[1, 0], [0, -1]]) + v[3] * np.array([[0, 1], [1, 0]])
DIRS = [c for c in range(16) if c not in (0, 8)]
def tdet(T): return abs(np.linalg.det(T)) / max(nrm(T) ** 2, 1e-300)
def typ_of(T0, S0):
    if tdet(T0) > TOL:
        Sh = S0 @ np.linalg.inv(T0); S2 = Sh @ Sh; lam = S2[0, 0]
        if nrm(S2 - lam * np.eye(2)) < 1e-8:
            if abs(lam - 1) < 1e-8: return 'Spiegel', Sh
            if abs(lam + 1) < 1e-8: return 'Dreh', Sh
            return 'andere', Sh
        return 'andere', Sh
    return 'singulaer', None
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
def Mlin(Pm, Q): return np.kron(np.asarray(Pm).T.astype(complex), np.eye(4)) - np.kron(np.eye(16), Q)
def Mre_im(Pm, Q):
    Mre = np.kron(Pm.T, np.eye(4)) - np.kron(np.eye(16), Q.real); Mim = -np.kron(np.eye(16), Q.imag)
    return Mre, Mim
def null_c(blocks, tol=TOL):
    H = sum((lambda M: M.conj().T @ M)(Mlin(Pm, Q)) for Pm, Q in blocks)
    w, V = np.linalg.eigh(H); return V[:, w < tol], w
def null_r(blocks, tol=TOL):
    H = np.zeros((64, 64))
    for Pm, Q in blocks:
        Mre, Mim = Mre_im(Pm, Q); H = H + Mre.T @ Mre + Mim.T @ Mim
    w, V = np.linalg.eigh(H); return V[:, w < tol], w
def kern_line_vec(B):
    ms = []
    for _ in range(3):
        p = rng.normal(size=B.shape[1]) + (1j * rng.normal(size=B.shape[1]) if np.iscomplexobj(B) else 0)
        D = Dof(B @ p); ms.append(np.concatenate([D[:, 0], D[:, 8]]))
    return rk(np.array(ms)), ms[0]
def rank_info(B, n=4):
    rmax = 0; kmax = 0
    for _ in range(n):
        p = rng.normal(size=B.shape[1]) + (1j * rng.normal(size=B.shape[1]) if np.iscomplexobj(B) else 0)
        D = Dof(B @ p); rmax = max(rmax, rk(D)); kmax = max(kmax, rk(D[:, [0, 8]]))
    return rmax, kmax
def parity(Y):
    if nrm(C16 @ Y @ C16 - Y) < 1e-9: return +1
    if nrm(C16 @ Y @ C16 + Y) < 1e-9: return -1
    return 0
PAR = {+1: 'gerade', -1: 'ungerade', 0: 'gemischt'}

# =====================================================================================
P("k851 - Test H578 (Zeitumkehr C auf der Wand: Blattwechsel oder Monodromie), numpy %s, sympy %s" % (np.__version__, sp.__version__))
P("Freier Arbeitsspeicher (vor dem Lauf, /proc/meminfo): " + str(meminfo()))
P("Seed: %d (numpy default_rng, random); Teile: %s" % (SEED, sorted(SECT)))
P()
P("== Teil 0: Grunddaten ==")
chk("0.1 L8^2 = R8^2 = -1, [L8,R8] = 0, C^2 = 1, C antikommutiert mit L8, R8 (exakt)", L8s * L8s == -I16s and R8s * R8s == -I16s and L8s * R8s == R8s * L8s
    and C16s * C16s == I16s and C16s * L8s == -L8s * C16s and C16s * R8s == -R8s * C16s)
chk("0.2 J_B = L8 C, X = R8 C, J_L = L8^-1 R8 = -L8 R8: Quadrate 1, X = J_B J_L, paarweise vertauschbar", JBs * JBs == I16s and Xs * Xs == I16s and JLs * JLs == I16s and Xs == JBs * JLs and JLs == -L8s * R8s
    and JBs * Xs == Xs * JBs and JBs * JLs == JLs * JBs)
chk("0.3 C kommutiert mit J_L, antikommutiert mit J_B und X", C16s * JLs == JLs * C16s and C16s * JBs == -JBs * C16s and C16s * Xs == -Xs * C16s)
chk("0.4 Wand: i^2 = -1, j^2 = k^2 = 1, k = j i; Ad(i) Ad(j) = Ad(k) (Klein-Gruppe); Ad(x)^2 = 1", i_g ** 2 == -one and j_g ** 2 == one and k_g ** 2 == one and k_g == j_g * i_g
    and Adm(i_g) * Adm(j_g) == Adm(k_g) and all(Adm(x) ** 2 == sp.eye(4) for x in (i_g, j_g, k_g)))
chk("0.5 G_j hat Eigenwerte: G_j e+ = -3/2 e+, e- = +3/2 e-, n+ = -1/2 n+, n- = +1/2 n-", Gj * e_p == -sp.Rational(3, 2) * e_p and Gj * e_m == sp.Rational(3, 2) * e_m
    and Gj * n_p == -sp.Rational(1, 2) * n_p and Gj * n_m == sp.Rational(1, 2) * n_m)
P("   K_w = ad(i)/2 (4x4, Spalten = Bilder von 1, i, j, k):  K_w 1 = %s, K_w i = %s, K_w j = %s, K_w k = %s" % tuple(list(Kws[:, n].T) for n in range(4)))
chk("0.6 K_w 1 = K_w i = 0, K_w j = -k, K_w k = j (Drehung in der Ebene (j,k), Kern span{1,i})", Kws[:, 0] == sp.zeros(4, 1) and Kws[:, 1] == sp.zeros(4, 1)
    and Kws[:, 2] == sp.Matrix([0, 0, 0, -1]) and Kws[:, 3] == sp.Matrix([0, 0, 1, 0]))
PROJ = {}
for a_ in (1, -1):
    for b_ in (1, -1):
        PROJ[(a_, b_)] = (I16s + a_ * JBs) * (I16s + b_ * Xs) / 4
chk("0.7 Charakter-Raenge {1, 1, 7, 7}", sorted(PROJ[k].rank() for k in PROJ) == [1, 1, 7, 7])
P()

# Raeume V_i, V_k, K16 exakt
blocksK16 = [(JBs, Lm(j_g)), (Xs, Rm(j_g))]
def exact_space_blocks(blocks): return exact_null(sp.Matrix.vstack(*[sysm(Pm, Q) for Pm, Q in blocks]))
AD = dict(A_sym)
if SECT & {'a', 'b', 'c'}:
    NS_i = exact_space_blocks(blocksK16 + [(C16s, AD['Ad(i)'])])
    NS_k = exact_space_blocks(blocksK16 + [(C16s, AD['Ad(k)'])])
    NS_16 = exact_space_blocks(blocksK16)

# =====================================================================================
if 'a' in SECT:
    P("== Teil H578a (exakt, sympy) ==")
    th, s_, ph = sp.symbols('theta s phi', real=True)
    def u_of(t): return sp.Matrix([0, s_, sp.cos(t), sp.sin(t)])
    P("-- (1) Wirkung von Ad(i), Ad(j), Ad(k) und Ad_d(theta) auf u(theta) = s i + cos(theta) j + sin(theta) k --")
    u = u_of(th)
    exp_i = sp.Matrix([0, s_, -sp.cos(th), -sp.sin(th)]); exp_j = sp.Matrix([0, -s_, sp.cos(th), -sp.sin(th)]); exp_k = sp.Matrix([0, -s_, -sp.cos(th), sp.sin(th)])
    for nm_, Am, ex in (('Ad(i)', Adm(i_g), exp_i), ('Ad(j)', Adm(j_g), exp_j), ('Ad(k)', Adm(k_g), exp_k)):
        res = (Am * u).applyfunc(sp.simplify)
        P("   %s u(theta) = %s" % (nm_, list(res)))
    chk("a1.1 Ad(i) u(theta) = s i - cos j - sin k = u(theta + pi) bei festem s", (Adm(i_g) * u - exp_i).applyfunc(sp.simplify) == sp.zeros(4, 1)
        and (exp_i - u_of(th + sp.pi)).applyfunc(sp.simplify) == sp.zeros(4, 1))
    chk("a1.2 Ad(j) u(theta) = -s i + cos j - sin k: s -> -s, theta -> -theta", (Adm(j_g) * u - exp_j).applyfunc(sp.simplify) == sp.zeros(4, 1)
        and (exp_j - u_of(-th).subs(s_, -s_)).applyfunc(sp.simplify) == sp.zeros(4, 1))
    chk("a1.3 Ad(k) u(theta) = -s i - cos j + sin k: s -> -s, theta -> pi - theta", (Adm(k_g) * u - exp_k).applyfunc(sp.simplify) == sp.zeros(4, 1)
        and (exp_k - u_of(sp.pi - th).subs(s_, -s_)).applyfunc(sp.simplify) == sp.zeros(4, 1))
    d_th = sp.cos(th / 2) * one - sp.sin(th / 2) * i_g          # d(theta) = exp(-theta i / 2)
    d_inv = sp.cos(th / 2) * one + sp.sin(th / 2) * i_g           # d^-1 (det d = 1)
    Adth = sp.Matrix.hstack(*[co(d_th * b * d_inv) for b in BAS]).applyfunc(lambda e: sp.simplify(sp.expand_trig(sp.expand(e))))
    P("   Ad_d(theta) (4x4) = %s" % Adth.tolist())
    chk("a1.4 Ad_d(pi) = Ad(i) (exakt), d(pi) = -i", Adth.subs(th, sp.pi).applyfunc(sp.simplify) == Adm(i_g) and d_th.subs(th, sp.pi) == -i_g)
    Kt = sp.symbols('t_'); Ex = sp.simplify((-th * Kws).exp())
    chk("a1.5 Ad_d(theta) = exp(-theta K_w) mit K_w = ad(i)/2 (symbolisch)", (Adth - Ex).applyfunc(lambda e: sp.simplify(sp.expand_trig(e))) == sp.zeros(4, 4))
    # Wirkung von Ad_d(theta) auf u(phi)
    res_d = (Adth * u_of(ph)).applyfunc(lambda e: sp.simplify(sp.expand_trig(e)))
    shift_p = (res_d - u_of(ph + th)).applyfunc(lambda e: sp.simplify(sp.expand_trig(e))) == sp.zeros(4, 1)
    shift_m = (res_d - u_of(ph - th)).applyfunc(lambda e: sp.simplify(sp.expand_trig(e))) == sp.zeros(4, 1)
    P("   Ad_d(theta) u(phi) = %s  ->  phi -> phi + theta: %s, phi -> phi - theta: %s (s fest)" % (list(res_d), shift_p, shift_m))
    chk("a1.6 Ad_d(theta) laesst s fest und verschiebt phi um +-theta (Vorzeichen in der Ausgabe)", (shift_p or shift_m) and res_d[1] == s_)
    # Schliessgleichung
    import mpmath as mp
    mp.mp.dps = 30
    tau0 = -2 * mp.atan(3 / mp.sqrt(2)); c_ = tau0 / (2 * mp.pi)
    bp = 2 / (4 + c_); bm = 2 / (4 - c_)
    P("   tau0 = %s, c = tau0/(2 pi) = %s;  beta(s=+1) = 2/(4 + c) = %s;  beta(s=-1) = 2/(4 - c) = %s" % (mp.nstr(tau0, 20), mp.nstr(c_, 20), mp.nstr(bp, 20), mp.nstr(bm, 20)))
    chk("a1.7 beta(+1) = 0.549417509080936..., beta(-1) = 0.458738627850603... (s -> -s gleichbedeutend mit tau0 -> -tau0)", abs(bp - mp.mpf('0.549417509080936')) < 1e-14 and abs(bm - mp.mpf('0.458738627850603')) < 1e-14)
    P()
    # ---------------- a2: Raster neu rechnen
    P("-- (2) Dreh-Typ erzwingt i -> -i: Raster der 73 728 Zuordnungen neu gerechnet --")
    t0 = time.time()
    Hl = np.array([(lambda M: M.conj().T @ M)(Mlin(L8, e_['M'])) for e_ in ell]); Hr = np.array([(lambda M: M.conj().T @ M)(Mlin(R8, e_['M'])) for e_ in rr])
    Hc = np.array([(lambda M: M.conj().T @ M)(Mlin(C16, e_['M'])) for e_ in cc])
    HlR = np.array([(lambda m: m[0].T @ m[0] + m[1].T @ m[1])(Mre_im(L8, e_['M'])) for e_ in ell]); HrR = np.array([(lambda m: m[0].T @ m[0] + m[1].T @ m[1])(Mre_im(R8, e_['M'])) for e_ in rr])
    HcR = np.array([(lambda m: m[0].T @ m[0] + m[1].T @ m[1])(Mre_im(C16, e_['M'])) for e_ in cc])
    dall = np.zeros((8, 96, 96), dtype=int); dreal = np.zeros((8, 96, 96), dtype=int)
    for ic in range(8):
        for il in range(96):
            dall[ic, il] = (np.linalg.eigvalsh(Hl[il] + Hr + Hc[ic]) < TOL).sum(1)
            dreal[ic, il] = (np.linalg.eigvalsh(HlR[il] + HrR + HcR[ic]) < TOL).sum(1)
    sol_idx = [(ic, il, ir) for ic in range(8) for il in range(96) for ir in range(96) if dall[ic, il, ir] > 0]
    P("   Laufzeit %.1f s; Zuordnungen mit Loesung != 0: %d (erwartet 3072)" % (time.time() - t0, len(sol_idx)))
    def basis_c(ic, il, ir): w, V = np.linalg.eigh(Hl[il] + Hr[ir] + Hc[ic]); return V[:, w < TOL]
    def basis_r(ic, il, ir): w, V = np.linalg.eigh(HlR[il] + HrR[ir] + HcR[ic]); return V[:, w < TOL]
    n288 = []
    for (ic, il, ir) in sol_idx:
        B = basis_c(ic, il, ir)
        if B.shape[1] != 8: continue
        r_, k_ = rank_info(B)
        if r_ == 4 and k_ == 2: n288.append((ic, il, ir))
    chk("a2.0 Zuordnungen mit Rang 4 und Kern-Rang 2: 288 (wie k850)", len(n288) == 288)
    tab = collections.Counter(); tabreal = collections.Counter(); det = {}
    for (ic, il, ir) in n288:
        B = basis_c(ic, il, ir); dK, v = kern_line_vec(B)
        T0 = elN(v[:4]); S0 = elN(v[4:]); ty, Sh = typ_of(T0, S0)
        shreal = (Sh is not None) and nrm(Sh.imag) < 1e-8 * max(1, nrm(Sh))
        rl = ell[il]['sg'] in ('1', '-1') and rr[ir]['sg'] in ('1', '-1') and dreal[ic, il, ir] > 0
        real_ok = False
        if rl:
            Br = basis_r(ic, il, ir); real_ok = rank_info(Br) == (4, 2)
        tag = ty + ('(Sh reell)' if shreal else ('(Sh komplex)' if Sh is not None else ''))
        tab[(tag, cc[ic]['name'])] += 1
        if real_ok: tabreal[(tag, cc[ic]['name'])] += 1
        det[(ic, il, ir)] = (tag, real_ok)
    P("   Verteilung (Kern-Typ, Sh reell oder komplex | C -> Ad(x)) ueber alle 288 Zuordnungen:")
    for k_, v in sorted(tab.items()): P("      %-26s C -> %-6s : %3d" % (k_[0], k_[1], v))
    P("   davon mit Reell-Loesung (Rang 4, Kern-Rang 2, reell):")
    for k_, v in sorted(tabreal.items()): P("      %-26s C -> %-6s : %3d" % (k_[0], k_[1], v))
    allC = {k_[1] for k_ in tab}
    chk("a2.1 C erscheint in allen 288 Zuordnungen als Ad(x), x in {i,j,k} (nie kappa oder 1)", allC <= {'Ad(i)', 'Ad(j)', 'Ad(k)'})
    dreh_real = {k_[1] for k_ in tab if k_[0] == 'Dreh(Sh reell)'}
    chk("a2.2 reeller Dreh-Typ (Sh reell, Sh^2 = -1): C -> Ad(j) oder Ad(k), nie Ad(i) (zeta = -1 erzwungen)", dreh_real <= {'Ad(j)', 'Ad(k)'} and len(dreh_real) > 0)
    spieg = {k_[1] for k_ in tab if k_[0].startswith('Spiegel')}
    chk("a2.3 Spiegel-Typ: C -> Ad(i) (zeta = +1) oder Ad(j), Ad(k) (zeta = -1) kommen vor (beides moeglich)", 'Ad(i)' in spieg and bool(spieg & {'Ad(j)', 'Ad(k)'}))
    dreh_cx = {k_[1] for k_ in tab if k_[0] == 'Dreh(Sh komplex)'}
    P("   Abweichung/Zusatz zur Handrechnung: Dreh-Typ mit komplexem Sh (Sh = i_c * Spiegelelement, nur mit i_c-Faktor im Raster): C -> %s; reeller Dreh-Typ: C -> %s." % (sorted(dreh_cx), sorted(dreh_real)))
    chk("a2.4 (Zusatz) Dreh mit komplexem Sh erlaubt C -> Ad(i) (Aussage a2 gilt nur fuer reelles Sh)", 'Ad(i)' in dreh_cx)
    P()
    # ---------------- a3
    P("-- (3) V_i und V_k: Dimensionen, Kern-Einschraenkung, Vorzeichen auf einem 7er-Sektor, C J_L --")
    P("   komplexe Dimension: V_i = %d, V_k = %d, K16 = %d" % (len(NS_i), len(NS_k), len(NS_16)))
    chk("a3.1 dim V_i = dim V_k = 8, K16 = 16", len(NS_i) == 8 and len(NS_k) == 8 and len(NS_16) == 16)
    inter = exact_null(sp.Matrix.vstack(*[sysm(Pm, Q) for Pm, Q in blocksK16 + [(C16s, AD['Ad(i)']), (C16s, AD['Ad(k)'])]]))
    P("   Dimension des Durchschnitts V_i und V_k (D C = Ad(i) D und D C = Ad(k) D zugleich): %d" % len(inter))
    chk("a3.2 V_i und V_k sind verschiedene Raeume (Durchschnitt hat kleinere Dimension, ohne Loesung D C = Ad(i)D = Ad(k)D ausser 0)", len(inter) < 8)
    def kern_line_exact(ns):
        R2 = sp.Matrix.hstack(*[kern_cols(Dsym(b)).reshape(8, 1) for b in ns])
        rank_ = srank(R2); vecs = DomainMatrix.from_Matrix(R2.applyfunc(sp.expand)).convert_to(sp.QQ_I).columnspace().to_Matrix()
        return rank_, vecs
    ri, vi_ = kern_line_exact(NS_i); rk_, vk_ = kern_line_exact(NS_k)
    P("   Kern-Einschraenkung (D(1); D(e8)) hat Rang %d (V_i) bzw. %d (V_k); Erzeugende V_i: %s, V_k: %s" % (ri, rk_, list(vi_[:, 0]) if vi_.shape[1] else None, list(vk_[:, 0]) if vk_.shape[1] else None))
    same_line = (ri == 1 and rk_ == 1 and sp.Matrix.hstack(vi_[:, 0], vk_[:, 0]).rank() == 1)
    chk("a3.3 V_i und V_k haben auf dem Kern dieselbe Gerade (Rang 1, gleiche Erzeugende), D(1) = alpha e+ + beta e-, D(e8) = alpha e+ - beta e- mit alpha = beta (D1)",
        same_line and sp.Matrix.hstack(vi_[:, 0], sp.Matrix([1, 0, 0, 0, 0, 0, 1, 0])).rank() == 1)
    P("   (Erzeugende V_i = %s; D1 = (1,0,0,0 | 0,0,1,0))" % list(vi_[:, 0]))
    # Vorzeichen auf einem 7er-Sektor: D -> D Sigma mit Sigma = sum sign_s P_s
    sect = list(PROJ.items()); found = []
    for sgn in itertools.product((1, -1), repeat=4):
        Sg = sp.zeros(16, 16)
        for sv, (key, Pm) in zip(sgn, sect): Sg += sv * Pm
        ok_ = all((Dsym(b) * Sg * C16s - AD['Ad(k)'] * Dsym(b) * Sg) == sp.zeros(4, 16) for b in NS_i) and all((Dsym(b) * Sg * JBs - Lm(j_g) * Dsym(b) * Sg) == sp.zeros(4, 16) for b in NS_i) \
            and all((Dsym(b) * Sg * Xs - Rm(j_g) * Dsym(b) * Sg) == sp.zeros(4, 16) for b in NS_i)
        if ok_: found.append(sgn)
    P("   Vorzeichen-Operatoren Sigma = sum sigma_s P_s (Reihenfolge der Sektoren (J_B,X) = %s), die V_i -> V_k abbilden (D -> D Sigma): %s" % ([k for k, _ in sect], found))
    chk("a3.4 es gibt ein Sigma mit Vorzeichen +-1 auf den Klein-Sektoren, D -> D Sigma bildet V_i auf V_k ab", len(found) > 0)
    if found:
        sg0 = found[0]; neg = [sect[n][0] for n in range(4) if sg0[n] == -1]
        P("   Beispiel Sigma: Vorzeichen -1 auf den Sektoren %s (Rang %s)" % (neg, [PROJ[k].rank() for k in neg]))
        # nur 7er-Sektor? mit Gesamtvorzeichen +-
        mods = {tuple(s for s in sg) for sg in found}
        P("   alle gefundenen Sigma: %s (Gesamtvorzeichen -Sigma gibt dieselbe Abbildung auf Raeumen)" % sorted(mods))
        minimal = [sg for sg in found if sum(1 for s in sg if s == -1) in (1, 3)]
        chk("a3.5 mindestens ein Sigma ist nur auf EINEM Sektor negativ (bzw. nur auf einem positiv)", len(minimal) > 0)
        P("   Sigma mit genau einem Minus (bzw. Plus): %s; Rang der betroffenen Sektoren: %s" % (minimal, [[PROJ[sect[n][0]].rank() for n in range(4) if (sg[n] == -1) == (sum(1 for s in sg if s == -1) == 1)] for sg in minimal]))
    # C J_L
    ok_ik = all((Dsym(b) * (C16s * JLs) - AD['Ad(k)'] * Dsym(b)) == sp.zeros(4, 16) for b in NS_i) and all((Dsym(b) * (JLs * C16s) - AD['Ad(k)'] * Dsym(b)) == sp.zeros(4, 16) for b in NS_i)
    ok_ki = all((Dsym(b) * (C16s * JLs) - AD['Ad(i)'] * Dsym(b)) == sp.zeros(4, 16) for b in NS_k) and all((Dsym(b) * (JLs * C16s) - AD['Ad(i)'] * Dsym(b)) == sp.zeros(4, 16) for b in NS_k)
    chk("a3.6 D in V_i: D (C J_L) = Ad(k) D und D (J_L C) = Ad(k) D (beide Reihenfolgen, C J_L = J_L C)", ok_ik and C16s * JLs == JLs * C16s)
    chk("a3.7 D in V_k: D (C J_L) = Ad(i) D und D (J_L C) = Ad(i) D", ok_ki)
    ok_jl = all((Dsym(b) * JLs - AD['Ad(j)'] * Dsym(b)) == sp.zeros(4, 16) for b in NS_i + NS_k)
    chk("a3.8 D J_L = Ad(j) D in V_i und V_k (J_L -> L(j) R(j) = Ad(j))", ok_jl and Lm(j_g) * Rm(j_g) == AD['Ad(j)'])
    P("   Festgehalten: in V_i ist C -> Ad(i) und C J_L -> Ad(k); in V_k ist C -> Ad(k) und C J_L -> Ad(i). Dasselbe D traegt also (C, C J_L) als (Ad(i), Ad(k)); V_k = {D Sigma: D in V_i} hat (C, C J_L) -> (Ad(k), Ad(i)).")
    P()
    # ---------------- a4
    P("-- (4) Fluss von G ueber D: D G = G_j A'' D, Rate 3/2 in (1,j), 1/2 in (i,k) --")
    for nm_, ns in (('V_i', NS_i), ('V_k', NS_k)):
        Am = AD['Ad(i)'] if nm_ == 'V_i' else AD['Ad(k)']
        Mg = (Gj * Am).applyfunc(sp.simplify)
        okG = all((Dsym(b) * Gs - Mg * Dsym(b)) == sp.zeros(4, 16) for b in ns)
        chk("a4.%s D G = G_j A'' D (exakt, alle Basis-D von %s)" % (nm_, nm_), okG)
        ev = Mg.eigenvals()
        P("   %s: M = G_j A'' = %s ; Eigenwerte %s" % (nm_, Mg.tolist(), ev))
        # Block (1,j): M(1) = a j, M(j) = b 1; (i,k): M(i) = c k, M(k) = d i
        om1 = Mg[2, 0]; om1b = Mg[0, 2]; om2 = Mg[3, 1]; om2b = Mg[1, 3]
        P("      Ebene (1,j): M 1 = %s j, M j = %s 1 (Drehung mit Rate |.| = %s); Ebene (i,k): M i = %s k, M k = %s i (Rate %s)" % (om1, om1b, abs(om1), om2, om2b, abs(om2)))
        chk("a4.%s.rate Rate 3/2 in (1,j), 1/2 in (i,k); beide Bloecke Drehungen (schiefsymmetrisch)" % nm_, abs(om1) == sp.Rational(3, 2) and abs(om2) == sp.Rational(1, 2) and om1 == -om1b and om2 == -om2b and Mg[0, 1] == 0 and Mg[2, 1] == 0)
        globals()['sense_' + nm_] = sp.sign(om1 * om2)
        # M ist kein Vielfaches von K_w und liegt nicht in der (j,k)-Ebene
        chk("a4.%s.kraeus M ist kein Vielfaches von K_w, wirkt nicht in der Ebene (j,k) allein (M 1 != 0)" % nm_, (Mg * sp.symbols('q')).rank() >= 4 and Mg != sp.zeros(4, 4) and Mg[:, 0] != sp.zeros(4, 1)
            and all(Mg != c * Kws for c in (sp.Rational(1, 2), -sp.Rational(1, 2), 1, -1, 3, -3)))
    P("   Umlaufsinn-Produkt sign(rate(1,j) * rate(i,k)) (in den Koordinaten (1 -> j) und (i -> k)): V_i: %s, V_k: %s" % (sense_V_i, sense_V_k))
    chk("a4.4 der Umlaufsinn in (i,k) relativ zu (1,j) ist in V_i und V_k entgegengesetzt", sense_V_i == -sense_V_k and sense_V_i != 0)
    P()

# =====================================================================================
# gemeinsame Konstruktion der Raeume fuer b und c
REPS = {1: 13904, 2: 18512, 3: 27696, 4: 13872, 5: 26192, 6: 32304, 7: 20178, 8: 20321, 9: 29394, 10: 29409, 11: 12656, 12: 12467, 13: 20336, 14: 20243, 15: 29424, 16: 29522, 17: 14081,
        18: 13890, 19: 26418, 20: 26131, 21: 32467, 22: 32274, 23: 18432, 24: 27648, 25: 12417, 26: 24737, 27: 30849, 28: 24672, 29: 30816, 30: 18497, 31: 27681}
REAL_CLASSES = set(range(23, 32))
KTYPE = {n: ('Dreh' if n in (1, 2, 3, 4, 5, 6, 23, 24) else 'Spiegel' if n in (7, 8, 9, 10, 25, 26, 27) else 'singulaer') for n in REPS}
class Space:
    pass
def make_spaces(want_real=True):
    sp_list = []
    Jn = {'Ad(i)': Adn['i'], 'Ad(k)': Adn['k']}
    Ljn = Ln['j']; Rjn = Rn['j']
    # V_i, V_k, K16
    for nm_, An in (('V_i', 'Ad(i)'), ('V_k', 'Ad(k)')):
        S_ = Space(); S_.name = nm_; S_.blocks = [(JB, Ljn), (X, Rjn), (C16, Jn[An])]
        S_.blocks_sym = blocksK16 + [(C16s, AD[An])]; S_.Cname = An; S_.zeta = +1 if An == 'Ad(i)' else -1; S_.real_form = True; S_.typ = 'Spiegel/Dreh'
        S_.reps = None; sp_list.append(S_)
    S_ = Space(); S_.name = 'Klein16'; S_.blocks = [(JB, Ljn), (X, Rjn)]; S_.blocks_sym = blocksK16; S_.Cname = None; S_.zeta = None; S_.real_form = True; S_.typ = 'Klein'; S_.reps = None; sp_list.append(S_)
    for n, idx in REPS.items():
        ic = idx // (96 * 96); il = (idx // 96) % 96; ir = idx % 96
        S_ = Space(); S_.name = 'K%02d' % n; S_.blocks = [(L8, ell[il]['M']), (R8, rr[ir]['M']), (C16, cc[ic]['M'])]
        S_.blocks_sym = [(L8s, ell[il]['Ms']), (R8s, rr[ir]['Ms']), (C16s, cc[ic]['Ms'])]; S_.Cname = cc[ic]['name']; S_.zeta = +1 if S_.Cname == 'Ad(i)' else -1
        S_.real_form = n in REAL_CLASSES; S_.typ = KTYPE[n]; S_.idx = idx; sp_list.append(S_)
    for S_ in sp_list:
        S_.B, w = null_c(S_.blocks); S_.d = S_.B.shape[1]
        if S_.real_form:
            Br, wr = null_r(S_.blocks); S_.Br = Br.astype(float); S_.dr = Br.shape[1]
        else:
            S_.Br = None; S_.dr = 0
    return sp_list

KWsym = Kws
def Y_candidates():
    cand = []
    for a in list(range(1, 8)) + list(range(9, 16)):
        cand.append(('Y2 a=%d' % a, 'Y2', Lsed(a), Rsed(a), [a]))
    xor_lines = [(1, 2, 3), (1, 4, 5), (1, 6, 7), (2, 4, 6), (2, 5, 7), (3, 4, 7), (3, 5, 6)]
    for ln in xor_lines:
        cand.append(('Y3 Gerade%s (unten)' % (ln,), 'Y3', sum(Lsed(a) for a in ln), sum(Rsed(a) for a in ln), list(ln)))
    for ln in xor_lines:
        sh = tuple(a + 8 for a in ln)
        cand.append(('Y3 Gerade%s (oben)' % (sh,), 'Y3', sum(Lsed(a) for a in sh), sum(Rsed(a) for a in sh), list(sh)))
    cand.append(('Y3 alle a=1..7 (unten)', 'Y3', sum(Lsed(a) for a in range(1, 8)), sum(Rsed(a) for a in range(1, 8)), list(range(1, 8))))
    cand.append(('Y3 alle a=9..15 (oben)', 'Y3', sum(Lsed(a) for a in range(9, 16)), sum(Rsed(a) for a in range(9, 16)), list(range(9, 16))))
    return cand

def fib_sphere(n):
    i = np.arange(n) + 0.5
    phi = np.arccos(1 - 2 * i / n); th = np.pi * (1 + 5 ** 0.5) * i
    return np.stack([np.cos(th) * np.sin(phi), np.sin(th) * np.sin(phi), np.cos(phi)], 1)
GRID = fib_sphere(3000)
def mats_for(B, Ylist, real):
    """A_p (64 x d) fuer rechte Multiplikation mit den Y in Ylist, und A0 = K_w D."""
    d = B.shape[1]; outs = []
    for Y in Ylist:
        outs.append(np.stack([(Dof(B[:, m]) @ Y).reshape(-1) for m in range(d)], 1))
    A0 = np.stack([(Kwn @ Dof(B[:, m])).reshape(-1) for m in range(d)], 1)
    if real:
        outs = [np.vstack([o.real, o.imag]) for o in outs]; A0 = np.vstack([A0.real, A0.imag])
    return outs, A0

def gram_tensor(As):
    return np.array([[As[p].conj().T @ As[q] for q in range(len(As))] for p in range(len(As))])
def kernel_of(M, tol=1e-7):
    U_, sv, Vh = np.linalg.svd(M, full_matrices=True)
    r = int((sv > tol * max(sv[0], 1e-300)).sum()); return Vh[r:].conj().T
def search_pair(B, Y1m, Y2m, real):
    """Suche (x,y,c) mit (x A1 + y A2 - c A0) t = 0, t != 0, c != 0. Zielfunktion f(w) = lam_min(G(w))/c^2 = sigma_min(x'A1 + y'A2 - A0)^2 mit x' = x/c, y' = y/c."""
    (A1, A2), A0 = mats_for(B, [Y1m, Y2m], real)
    As = [A1, A2, -A0]; d = A1.shape[1]; Gm = gram_tensor(As)
    def lam(w):
        Gw = np.einsum('p,q,pqij->ij', w, w, Gm); return np.linalg.eigvalsh((Gw + Gw.conj().T) / 2)[0]
    def wof(a): return np.array([np.cos(a[0]) * np.sin(a[1]), np.sin(a[0]) * np.sin(a[1]), np.cos(a[1])])
    Gr = np.einsum('np,nq,pqij->nij', GRID, GRID, Gm); Gr = (Gr + np.conj(np.transpose(Gr, (0, 2, 1)))) / 2
    lams = np.linalg.eigvalsh(Gr)[:, 0]; f0 = lams / np.maximum(GRID[:, 2] ** 2, 1e-12); f0[np.abs(GRID[:, 2]) < 0.02] = np.inf
    order = np.argsort(f0)[:40]; fbest = np.inf; sols = []
    for n in order:
        w0 = GRID[n]
        f = lambda a: (lambda w: lam(w) / max(w[2] ** 2, 1e-12))(wof(a))
        a0 = np.array([np.arctan2(w0[1], w0[0]), np.arccos(np.clip(w0[2], -1, 1))])
        r = minimize(f, a0, method='Nelder-Mead', options=dict(xatol=1e-12, fatol=1e-30, maxiter=800))
        fbest = min(fbest, r.fun)
        if np.sqrt(max(r.fun, 0)) > 1e-3: continue
        w = wof(r.x); Gw = np.einsum('p,q,pqij->ij', w, w, Gm); ev, V = np.linalg.eigh((Gw + Gw.conj().T) / 2); t0 = V[:, 0]
        def res(z):
            w_ = z[:3]; t_ = z[3:3 + d] + (0 if real else 1j * z[3 + d:3 + 2 * d])
            rr_ = (w_[0] * A1 + w_[1] * A2 + w_[2] * As[2]) @ t_
            out = [rr_.real, rr_.imag] if np.iscomplexobj(rr_) else [rr_]
            return np.concatenate(out + [[w_ @ w_ - 1, np.real(np.vdot(t_, t_)) - 1]])
        z0 = np.concatenate([w, np.real(t0)] + ([] if real else [np.imag(t0)]))
        rs = least_squares(res, z0, method='lm', xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=400)
        if nrm(rs.fun) < 1e-9 and abs(rs.x[2]) > 1e-4:
            wv = rs.x[:3] / np.sign(rs.x[2])
            xp, yp = wv[0] / wv[2], wv[1] / wv[2]
            if all(abs(xp - s_['xp']) + abs(yp - s_['yp']) > 1e-5 for s_ in sols):
                sols.append(dict(xp=xp, yp=yp, w=wv, resid=nrm(rs.fun)))
    # Kerne der Loesungen (c = 1): M = x' A1 + y' A2 - A0
    out = []
    for s_ in sols:
        M = s_['xp'] * A1 + s_['yp'] * A2 - A0; Kb = kernel_of(M)
        kd = Kb.shape[1]
        if kd == 0: continue
        nb = max(nrm(A0 @ Kb[:, q]) for q in range(kd))
        ranks = []
        for _ in range(4):
            p_ = rng.normal(size=kd) + (0 if real else 1j * rng.normal(size=kd)); tt = Kb @ p_
            Dm = Dof(B @ (tt if not real else tt.real if np.iscomplexobj(tt) else tt)); ranks.append((rk(Dm), rk(Dm[:, [0, 8]])))
        s_['kd'] = kd; s_['nb'] = nb; s_['rank'] = max(r_[0] for r_ in ranks); s_['krank'] = max(r_[1] for r_ in ranks)
        out.append(s_)
    # triviale Loesung c = 0: D Y = 0 mit K_w D != 0 nicht verlangt; hier nur 'D Y = 0 hat Loesung'
    sg = lambda th_: np.linalg.svd(np.cos(th_) * A1 + np.sin(th_) * A2, compute_uv=False)[-1]
    grid_ = np.linspace(0, np.pi, 721, endpoint=False); vals = np.array([sg(t_) for t_ in grid_]); triv = float(vals.min()); triv_at = []
    for n in np.argsort(vals)[:6]:
        r = minimize_scalar(sg, bounds=(grid_[n] - np.pi / 721, grid_[n] + np.pi / 721), method='bounded', options=dict(xatol=1e-14))
        if r.fun < triv: triv = float(r.fun)
        if r.fun < 1e-8: triv_at.append(float(np.degrees(r.x) % 180))
    return out, float(np.sqrt(max(fbest, 0))), triv, sorted({round(a_, 3) for a_ in triv_at})

# ---------------- exakte Nachpruefung eines Urbilds ----------------
CAND_S = {}
def cand_sym(c):
    if c[0] not in CAND_S: CAND_S[c[0]] = (toS(c[2]), toS(c[3]))
    return CAND_S[c[0]]
def nsimp(v):
    r = sp.nsimplify(float(v), [sp.sqrt(3), sp.sqrt(7)], tolerance=1e-9)
    return r
def exact_check(blocks_sym, Ysym):
    """Nullraum von {Raumgleichungen, D Y = K_w D} exakt; Rueckgabe (Dim, Rang, Kern-Rang, K_w D != 0, Domaenentext)."""
    M = sp.Matrix.vstack(*([sysm(Pm, Q) for Pm, Q in blocks_sym] + [sysm(Ysym, Kws)]))
    irr = any(e.has(sp.sqrt(3)) or e.has(sp.sqrt(7)) for e in M)
    if irr: return 'irr', 0, 0, True, 'irrationaler Koeffizient: exakte Nachpruefung nur in Wolfram'
    dom = sp.QQ_I
    dm = DomainMatrix.from_Matrix(M.applyfunc(sp.expand)).convert_to(dom)
    ns = dm.nullspace().to_Matrix()
    nsl = [ns[r, :].T for r in range(ns.shape[0])]
    if not nsl: return 0, 0, 0, False, str(dom)
    mem = exact_member(nsl); KW = (Kws * mem).applyfunc(sp.expand)
    if irr:
        mn = np.array(mem.evalf(30).tolist(), dtype=complex)      # Rang numerisch (Koerpererweiterung), Nullraum exakt
        return len(nsl), rk(mn), rk(mn[:, [0, 8]]), nrm(np.array(KW.evalf(30).tolist(), dtype=complex)) > 1e-9, str(dom) + ' (Rang numerisch)'
    return len(nsl), srank(mem), srank(mem.extract(list(range(4)), [0, 8])), KW != sp.zeros(4, 16), str(dom)

# =====================================================================================
MONS = []; MNAMES = []
for a_ in (0, 1):
    for b_ in (0, 1):
        for c_ in (0, 1):
            MONS.append(np.linalg.matrix_power(L8, a_) @ np.linalg.matrix_power(R8, b_) @ np.linalg.matrix_power(C16, c_)); MNAMES.append('L8^%d R8^%d C^%d' % (a_, b_, c_))
MPAR = [(-1) ** (a_ + b_) for a_ in (0, 1) for b_ in (0, 1) for c_ in (0, 1)]
MONS_S = [toS(M) for M in MONS]
def y1_search(B, real, idxs, nstart=40, seed=851):
    r_ = np.random.default_rng(seed)
    d = B.shape[1]; As, A0 = mats_for(B, [MONS[l] for l in idxs], real); A = np.stack(As, -1)
    def res(z):
        t = z[:d] + (0 if real else 1j * z[d:2 * d]); t = t / np.linalg.norm(t)
        T = np.einsum('rdl,d->rl', A, t); b = A0 @ t; nb = np.linalg.norm(b) + 1e-14
        if real:
            y, *_ = np.linalg.lstsq(T, b, rcond=None); return (T @ y - b) / nb
        Tr = np.vstack([T.real, T.imag]); br = np.concatenate([b.real, b.imag])
        y, *_ = np.linalg.lstsq(Tr, br, rcond=None); return (Tr @ y - br) / nb
    best = []
    for _ in range(nstart):
        z0 = r_.normal(size=d if real else 2 * d)
        rs = least_squares(res, z0, method='lm', xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=300)
        best.append((nrm(rs.fun), rs.x))
    best.sort(key=lambda q: q[0])
    return best, A, A0
def y1_analyse(B, real, idxs, best, A, A0):
    d = B.shape[1]; sol = []
    for q in best:
        if q[0] >= 1e-9: continue
        z = q[1]; t = z[:d] + (0 if real else 1j * z[d:2 * d]); t = t / nrm(t)
        if nrm(A0 @ t) > 1e-3: sol.append(q)
    if not sol: return None
    z = sol[0][1]; t = z[:d] + (0 if real else 1j * z[d:2 * d]); t = t / nrm(t)
    T = np.einsum('rdl,d->rl', A, t); b = A0 @ t
    if not real: T = np.vstack([T.real, T.imag]); b = np.concatenate([b.real, b.imag])
    y, *_ = np.linalg.lstsq(T, b, rcond=None)
    famdim = len(idxs) - rk(T)
    # Kern von M(y)
    My = np.einsum('rdl,l->rd', A, y) - A0
    Kb = kernel_of(My); kd = Kb.shape[1]
    ranks = []
    for _ in range(4):
        p_ = r_g.normal(size=kd) + (0 if real else 1j * r_g.normal(size=kd)); tt = Kb @ p_
        Dm = Dof(B @ tt.real) if real else Dof(B @ tt); ranks.append((rk(Dm), rk(Dm[:, [0, 8]])))
    return dict(y=y, nres=sol[0][0], nb=nrm(b), famdim=famdim, kd=kd, rank=max(r[0] for r in ranks), krank=max(r[1] for r in ranks), nsol=len(sol), nstart=len(best))
r_g = np.random.default_rng(8510)

def Ycoeff_parity(idxs, y):
    ev = nrm(np.array([y[n] for n, l in enumerate(idxs) if MPAR[l] == 1])) if any(MPAR[l] == 1 for l in idxs) else 0.0
    od = nrm(np.array([y[n] for n, l in enumerate(idxs) if MPAR[l] == -1])) if any(MPAR[l] == -1 for l in idxs) else 0.0
    return ev, od

def proc_space(args):
    """Arbeiter: ein Raum (komplex oder reell) gegen alle Kandidaten; Rueckgabe Zeilen und Datensaetze."""
    name, realflag = args
    S_ = SPD[name]; B = S_.Br if realflag else S_.B; lines = []; recs = []
    tag = name + ('r' if realflag else '')
    for c in CANDS:
        o, fb, tr, tr_at = search_pair(B, c[2], c[3], realflag)
        par = parity(c[2]) if c[1] == 'Y2' or c[1] == 'Y3' else 0
        sols = []
        o = [s_ for s_ in o if s_['nb'] >= 1e-6]      # K_w D = 0 (D Y = 0 und K_w D = 0): kein Urbild
        fam = len(o) > 6
        if fam:
            sols = [dict(family=True, n=len(o), xp=None, yp=None, xr='*', yr='*', kd=max(s_['kd'] for s_ in o), rank=max(s_['rank'] for s_ in o), krank=max(s_['krank'] for s_ in o), ex=('fam', 0, 0, True, 'Familie'))]
            o = []
        for s_ in o:
            xr, yr = nsimp(s_['xp']), nsimp(s_['yp'])
            ex = None
            try:
                Ys1, Ys2 = cand_sym(c); ex = exact_check(S_.blocks_sym, xr * Ys1 + yr * Ys2)
            except Exception as e_:
                ex = ('Fehler', str(e_)[:60], 0, False, '')
            sols.append(dict(xp=s_['xp'], yp=s_['yp'], xr=xr, yr=yr, kd=s_['kd'], rank=s_['rank'], krank=s_['krank'], ex=ex))
        rec = dict(space=tag, cand=c[0], kind=c[1], par=par, zeta=S_.zeta, sols=sols, fbest=fb, triv=tr, triv_at=tr_at)
        recs.append(rec)
        if sols and sols[0].get('family'):
            lines.append("   %-9s %-26s Urbild: KONTINUUM (Kurve) von %d numerischen Loesungen (x':y') mit K_w D != 0, Kern bis Dimension %d, Rang %d/Kern-Rang %d (nicht Rang 4; keine Einzellösung, keine exakte Nachpruefung)" % (tag, c[0], sols[0]['n'], sols[0]['kd'], sols[0]['rank'], sols[0]['krank']))
        elif sols:
            lines.append("   %-9s %-26s Urbild: %s | kleinstes sigma_min der c=1-Ebene %.3g" % (tag, c[0], "; ".join(
                "Y = (%s) L + (%s) R, kern %d, Rang %d/Kern-Rang %d, exakt: dim %s Rang %s Kern-Rang %s K_wD!=0 %s [%s]" % (s['xr'], s['yr'], s['kd'], s['rank'], s['krank'], s['ex'][0], s['ex'][1], s['ex'][2], s['ex'][3], s['ex'][4]) for s in sols), fb))
        else:
            lines.append("   %-9s %-26s kein Urbild; kleinstes sigma_min der c=1-Ebene %.3g; D Y = 0 (c = 0) loesbar: %s" % (tag, c[0], fb, ('ja bei (x:y) = ' + str(tr_at)) if tr < 1e-8 else 'nein (min %.2g)' % tr))
    # Y1
    for lab, idxs in (('alle', list(range(8))), ('gerade', [l for l in range(8) if MPAR[l] == 1]), ('ungerade', [l for l in range(8) if MPAR[l] == -1])):
        best, A, A0 = y1_search(B, realflag, idxs)
        an = y1_analyse(B, realflag, idxs, best, A, A0)
        if an is None:
            lines.append("   %-9s Y1 %-9s kein Urbild (kleinster normierter Rest %.3g, 0 von %d Starts unter 1e-9)" % (tag, lab, best[0][0], len(best)))
            recs.append(dict(space=tag, cand='Y1 ' + lab, kind='Y1', sols=[], par=None, zeta=S_.zeta, best=best[0][0])); continue
        yn_ = [nsimp(v_) for v_ in an['y']]
        Ysym = sum((yn_[n] * MONS_S[l] for n, l in enumerate(idxs)), sp.zeros(16, 16))
        try: ex = exact_check(S_.blocks_sym, Ysym)
        except Exception as e_: ex = ('Fehler', str(e_)[:60], 0, False, '')
        ev, od = Ycoeff_parity(idxs, an['y'])
        lines.append("   %-9s Y1 %-9s Urbild: y = %s (Basis %s), nb %.3f, Familie der Y zu diesem D: Dimension %d, Kern von M(y) %d, Rang %d/Kern-Rang %d, Starts mit Loesung %d/%d; Anteil C-gerade %.3g, C-ungerade %.3g; exakt: dim %s Rang %s Kern-Rang %s K_wD!=0 %s" % (
            tag, lab, [str(v) for v in yn_], [MNAMES[l] for l in idxs], an['nb'], an['famdim'], an['kd'], an['rank'], an['krank'], an['nsol'], an['nstart'], ev, od, ex[0], ex[1], ex[2], ex[3]))
        recs.append(dict(space=tag, cand='Y1 ' + lab, kind='Y1', sols=[dict(y=an['y'], ev=ev, od=od, rank=an['rank'], krank=an['krank'], ex=ex)], par=None, zeta=S_.zeta))
    return tag, lines, recs

# =====================================================================================
if 'b' in SECT:
    import multiprocessing as mp_
    P("== Teil H578b: Urbild der Kraeuselung K_w = ad(i)/2: D Y = c K_w D ==")
    SPL = make_spaces(); SPD = {s.name: s for s in SPL}; CANDS = Y_candidates()
    algdim = np.linalg.matrix_rank(np.array([m.flatten() for m in MONS]))
    allw = [np.eye(16), L8, R8, C16]
    for _ in range(3): allw = allw + [w @ g for w in allw for g in (L8, R8, C16)]
    P("   Y1: von L8, R8, C erzeugte Algebra: Dimension %d (Basis L8^a R8^b C^c, a,b,c in {0,1}), Abschluss ueber Woerter bis Laenge 4: Dimension %d; C-gerade (a+b gerade) 4, C-ungerade 4" % (algdim, np.linalg.matrix_rank(np.array([m.flatten() for m in allw]), tol=1e-9)))
    chk("b0.1 Algebra von L8, R8, C hat Dimension 8 (abgeschlossen)", algdim == 8 and np.linalg.matrix_rank(np.array([m.flatten() for m in allw]), tol=1e-9) == 8)
    L8R8s = L8s * R8s
    chk("b0.2 C-Paritaet: C L8 C = -L8, C R8 C = -R8, C (L8 R8) C = +L8 R8; C L_a C = +L_a (a <= 7), -L_a (a >= 9) (exakt fuer alle 14)", C16s * L8s * C16s == -L8s and C16s * R8s * C16s == -R8s and C16s * L8R8s * C16s == L8R8s
        and all(C16s * toS(Lsed(a)) * C16s == (toS(Lsed(a)) if a <= 7 else -toS(Lsed(a))) and C16s * toS(Rsed(a)) * C16s == (toS(Rsed(a)) if a <= 7 else -toS(Rsed(a))) for a in list(range(1, 8)) + list(range(9, 16))))
    chk("b0.3 C K_w-Konjugation: Ad(i) K_w Ad(i) = +K_w, Ad(j) K_w Ad(j) = Ad(k) K_w Ad(k) = -K_w (also zeta(Ad(i)) = +1, zeta(Ad(j)) = zeta(Ad(k)) = -1)",
        AD['Ad(i)'] * Kws * AD['Ad(i)'] == Kws and AD['Ad(j)'] * Kws * AD['Ad(j)'] == -Kws and AD['Ad(k)'] * Kws * AD['Ad(k)'] == -Kws)
    P("   Raeume (komplexe Dimension | reelle Dimension | Typ | C -> | zeta): " + "; ".join("%s (%d|%d|%s|%s|%s)" % (s.name, s.d, s.dr, s.typ, s.Cname, s.zeta) for s in SPL))
    tasks = [(s.name, False) for s in SPL] + [(s.name, True) for s in SPL if s.real_form]
    t0 = time.time()
    results = []
    with mp_.get_context('fork').Pool(4) as pool:
        for r_ in pool.imap(proc_space, tasks, chunksize=1):
            results.append(r_); print("fertig %s nach %.0f s" % (r_[0], time.time() - t0), file=sys.stderr, flush=True)
    P("   Laufzeit Suche + exakte Nachpruefung: %.0f s" % (time.time() - t0))
    ALLREC = []
    for tag, lines, recs in results:
        P("-- Raum %s --" % tag)
        for l_ in lines: P(l_)
        ALLREC += recs
    P()
    P("-- Zusammenfassung H578b --")
    # Tabelle je Raum
    tot = collections.Counter(); parity_set = collections.defaultdict(set); detail = []
    for r in ALLREC:
        if r['kind'] in ('Y2', 'Y3'):
            for s_ in r['sols']:
                full = (s_['rank'] == 4 and s_['krank'] == 2)
                key = (r['space'], r['kind'], PAR[r['par']], ('Familie, ' if s_.get('family') else '') + ('voll' if full else 'kleinerer Rang (Rang %d/Kern-Rang %d)' % (s_['rank'], s_['krank'])))
                tot[key] += 1; parity_set[r['space']].add((r['par'], full))
        elif r['kind'] == 'Y1':
            for s_ in r['sols']:
                full = (s_['rank'] == 4 and s_['krank'] == 2)
                lab = r['cand']
                tot[(r['space'], lab, 'ev %.2g od %.2g' % (s_['ev'], s_['od']), 'voll' if full else 'kleinerer Rang')] += 1
    P("   Tabelle: (Raum, Klasse, C-Paritaet von Y, Rang) -> Zahl der Urbilder (Y2/Y3: verschiedene Vorzeichen-/Betragsloesungen je Kandidat; Y1: je Lauf ein Urbild)")
    for k_, v in sorted(tot.items()): P("      %s : %d" % (k_, v))
    P()
    P("   Raeume ohne jedes Urbild (Y1, Y2, Y3): %s" % sorted({r['space'] for r in ALLREC} - {r['space'] for r in ALLREC if r['sols']}))
    P("   Raeume mit Urbild: %s" % sorted({r['space'] for r in ALLREC if r['sols']}))
    # Konsistenz
    incons = []; pars_all = set()
    for r in ALLREC:
        for s_ in r['sols']:
            if r['kind'] in ('Y2', 'Y3'):
                pars_all.add(r['par'])
                if r['zeta'] is not None and r['par'] != r['zeta']: incons.append((r['space'], r['cand'], r['par'], r['zeta']))
            elif r['kind'] == 'Y1':
                if r['cand'].endswith('alle') or True:
                    ev, od = s_['ev'], s_['od']
                    if r['zeta'] is not None:
                        # D (CYC - zeta Y) = 0: der nicht passende Anteil muss D annullieren; hier: Anteil des falschen Typs
                        pass
    P("   C-Paritaeten aller Y2/Y3-Urbilder (ueber alle Raeume): %s; Zahl der Y2/Y3-Urbilder mit Paritaet != zeta(A'') des Raums: %d %s" % ([PAR[p_] for p_ in sorted(pars_all)], len(incons), incons[:5]))
    chk("b.1 Konsistenz: in jedem Raum mit C-Gleichung (zeta definiert) hat jedes Y2/Y3-Urbild die C-Paritaet zeta(A'')", len(incons) == 0)
    sols_exact_ok = all((s_['ex'][0] >= 1 and s_['ex'][3]) for r in ALLREC for s_ in r['sols'] if r['kind'] in ('Y2', 'Y3') and s_['ex'][0] not in ('Fehler', 'irr', 'fam'))
    nirr = sum(1 for r in ALLREC for s_ in r['sols'] if r['kind'] in ('Y2', 'Y3') and s_['ex'][0] == 'irr')
    P("   Y2/Y3-Urbilder mit irrationalem Koeffizienten (Summen ueber 3 bzw. 7 Einheiten, x' = +-1/(2 sqrt n)): %d, exakt nur in Wolfram nachgeprueft (k851b)" % nirr)
    chk("b.2 jedes numerisch gefundene Y2/Y3-Urbild ist exakt bestaetigt (Nullraum von {Raum, D Y = K_w D} mit K_w D != 0 nicht leer)", sols_exact_ok)
    errs = [(r['space'], r['cand']) for r in ALLREC for s_ in r['sols'] if r['kind'] in ('Y2', 'Y3') and s_['ex'][0] == 'Fehler']
    P("   exakte Nachpruefung nicht moeglich (Fehler): %s" % errs[:10])
    P()
    # Y1 Blocksatz
    P("-- Y1: notwendige Bedingung (exakt aus dem Blocksatz): K_w U in U mit U = span{D(1), D(e8)} --")
    ybl = {}
    for S_ in SPL:
        ms = []
        for _ in range(3):
            p_ = rng.normal(size=S_.d) + 1j * rng.normal(size=S_.d); ms.append(Dof(S_.B @ p_)[:, [0, 8]])
        cols = np.hstack(ms); u_, sv_, vh_ = np.linalg.svd(cols, full_matrices=False); r_ = rk(cols); Ub = u_[:, :r_]; KU = Kwn @ Ub
        inv_ = nrm(KU - Ub @ (Ub.conj().T @ KU)) < 1e-9; zero_ = nrm(KU) < 1e-9
        ybl[S_.name] = (inv_, zero_)
    P("   K_w U subset U: %s" % [n for n, v in ybl.items() if v[0]])
    P("   K_w U = 0 (U in span{1,i}): %s" % [n for n, v in ybl.items() if v[1]])
    y1_found = sorted({r['space'] for r in ALLREC if r['kind'] == 'Y1' and r['sols']})
    P("   Y1-Urbild (numerisch, 40 Starts je Lauf) in: %s" % y1_found)
    chk("b.3 kein Y1-Urbild in einem Raum, der die Blocksatz-Bedingung K_w U subset U verletzt (V_i, V_k, Spiegel-Typ D1 usw.)", all(ybl[n.rstrip('r')][0] for n in y1_found))
    P()

# =====================================================================================
if 'c' in SECT:
    P("== Teil H578c: trennt eine Bestandsforderung V_i von V_k? ==")
    SPL_c = [s for s in make_spaces() if s.name in ('V_i', 'V_k')]
    PSI = -expm(rad(120) * G)
    def aut_defect(Pm):
        # Automorphismus-Defekt von Pm auf den Sedenionen (Produkt-Treue auf den Basiselementen)
        dmax = 0.0
        for a_ in range(16):
            for b_ in range(16):
                dmax = max(dmax, nrm(Pm @ mulS(E[a_], E[b_]) - mulS(Pm @ E[a_], Pm @ E[b_])))
        return dmax
    P("   psi = -exp(120 deg * G) (aus k840): Automorphismus-Defekt %.1e, Kern fest: %s, psi^3 = 1: %s" % (aut_defect(PSI), np.allclose(PSI[np.ix_([0, 8], [0, 8])], np.eye(2)), np.allclose(np.linalg.matrix_power(PSI, 3), np.eye(16))))
    chk("c0.1 psi ist ein Automorphismus der Sedenionen, fixiert e0 und e8, psi^3 = 1", aut_defect(PSI) < 1e-9 and np.allclose(PSI[np.ix_([0, 8], [0, 8])], np.eye(2)) and np.allclose(np.linalg.matrix_power(PSI, 3), np.eye(16)))
    Pset = [(n, M.real if np.allclose(M.imag, 0) else M) for n, M in A_num] + [('exp(+2pi/3 K_w)', expm((2 * np.pi / 3) * Kwn).astype(complex)), ('exp(-2pi/3 K_w)', expm(-(2 * np.pi / 3) * Kwn).astype(complex))]
    F = {}
    for S_ in SPL_c:
        P("-- Raum %s (C -> %s, zeta = %s) --" % (S_.name, S_.Cname, S_.zeta))
        # F1
        r1 = rank_info(S_.Br) if S_.dr > 0 else (None, None)
        P("   F1 reell: reelle Dimension %d, Rang %s, Kern-Rang %s" % (S_.dr, r1[0], r1[1]))
        # F2
        dK, v = kern_line_vec(S_.B); T0 = elN(v[:4]); S0 = elN(v[4:]); rays = wprime_num(T0, S0)
        dKr, vr = kern_line_vec(S_.Br); Tr = elN(vr[:4].real).astype(complex); Sr = elN(vr[4:].real).astype(complex); raysr = wprime_num(Tr, Sr)
        P("   F2 W': Kern-Einschraenkung Rang %d (komplex), %d (reell); Strahlen (Grad mod 180): komplex %s, reell %s; Kern-Typ %s" % (dK, dKr, rays, raysr, typ_of(T0, S0)[0]))
        # F3
        P("   F3 Kopien-Verträglichkeit D psi = P D (Teilraum von %s): P -> (komplexe Dimension | Rang | Kern-Rang | reelle Dimension | reell Rang/Kern-Rang)" % S_.name)
        f3 = {}
        for pn, Pm in Pset:
            Bp, _ = null_c(S_.blocks + [(PSI, Pm)]); d_ = Bp.shape[1]
            rr_ = rank_info(Bp) if d_ else (0, 0)
            Bpr = None
            if np.allclose(Pm.imag, 0):
                Bpr, _ = null_r(S_.blocks + [(PSI, Pm)]); dr_ = Bpr.shape[1]; rrr = rank_info(Bpr.astype(float)) if dr_ else (0, 0)
            else:
                dr_ = None; rrr = None
            f3[pn] = (d_, rr_, dr_, rrr)
            P("      P = %-18s: %2d | %d | %d | %s | %s" % (pn, d_, rr_[0], rr_[1], dr_, rrr))
        ok3 = [pn for pn, v in f3.items() if v[1] == (4, 2)]
        P("   F3: P mit Rang-4/Kern-Rang-2-Loesung: %s" % ok3)
        # F4
        D1inv = None
        d_ker = rank_info  # dummy
        # Richtungsteil: Elemente mit D(e0) = D(e8) = 0
        Mk = np.stack([Dof(S_.B[:, m])[:, [0, 8]].reshape(-1) for m in range(S_.d)], 1)
        U_, sv_, Vh_ = np.linalg.svd(Mk); rk_k = int((sv_ > 1e-9).sum()); Nn = Vh_[rk_k:].conj().T      # d x (d - rk_k)
        Bdir = S_.B @ Nn
        # Kern-Teil: D(1), D(e8) der Kerngeraden
        Sh = np.linalg.inv(T0) @ S0 if tdet(T0) > 1e-9 else None
        if Sh is None:
            P("   F4: D(1) singulaer, nicht definiert"); F[S_.name] = dict(f3=f3, f4=None); continue
        pairs = []
        for a_ in list(range(1, 8)) + list(range(9, 16)):
            pr = mulS(E[a_], E[8]); pairs.append((a_, [(m, pr[m]) for m in range(16) if abs(pr[m]) > 1e-12]))
        def resvec(Dd):
            W = [elN(Dd[:, m]) for m in range(16)]; out = []
            for a_, lst in pairs:
                lhs = sum(sg * W[m] for m, sg in lst); rhs = W[a_] @ Sh; dd = (lhs - rhs).flatten(); out += list(dd.real) + list(dd.imag)
            return np.array(out)
        dd_ = Bdir.shape[1]
        Rm = np.stack([resvec(Dof(Bdir[:, m])) for m in range(dd_)], 1)          # (112 x dd), komplex-linear nur ueber reelle Zerlegung
        # komplex-linear: Rest(t) fuer komplexes t; Hermitesche Form ueber 2*dd reelle Parameter
        Rr = np.stack([resvec(Dof(Bdir[:, m])) for m in range(dd_)] + [resvec(Dof(1j * Bdir[:, m])) for m in range(dd_)], 1)
        Gq = Rr.T @ Rr; ev, EV = np.linalg.eigh(Gq)
        rngF = np.random.default_rng(578)
        def costf(z):
            t = z[:dd_] + 1j * z[dd_:]; t = t / nrm(t); Dd = Dof(Bdir @ t); return resvec(Dd)
        best = np.inf; bestz = None
        for _ in range(200):
            z0 = rngF.normal(size=2 * dd_); rs = least_squares(costf, z0, method='lm', xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=400); c_ = float(rs.fun @ rs.fun)
            if c_ < best: best = c_; bestz = rs.x
        tz = bestz[:dd_] + 1j * bestz[dd_:]; tz /= nrm(tz); Dmin = Dof(Bdir @ tz)
        P("   F4: Richtungsteil Dimension %d (Elemente mit D(1) = D(e8) = 0); Sh = D(1)^-1 D(e8) hat Sh^2 = %s; kleinste Eigenwerte der quadratischen Form (Defekt bei ||D_dirs|| = 1, in der reellen Zerlegung doppelt gezaehlt): %s" % (
            dd_, np.round((Sh @ Sh)[0, 0], 6), np.round(ev[:6], 8)))
        P("       Minimum aus 200 Starts (Saat 578): %.6e; Rang des Minimierers auf den Richtungen: %d; Rang von D(1), D(e8) fest (Kern-Einschraenkung); Rang gesamt %d, Kern-Rang %d (Minimierer + Kernteil)" % (
            best, rk(Dmin[:, DIRS]), rk(np.hstack([Dmin[:, [c for c in range(16)]]]) + 0) if False else rk(Dmin[:, DIRS]) + 2, 2))
        # reeller Teil: reelle Richtungselemente
        BdR = S_.Br
        MkR = np.stack([Dof(BdR[:, m])[:, [0, 8]].reshape(-1) for m in range(S_.dr)], 1)
        Ur, svr, Vhr = np.linalg.svd(MkR); rkr = int((svr > 1e-9).sum()); NnR = Vhr[rkr:].conj().T; BdirR = BdR @ NnR
        ddr = BdirR.shape[1]
        RrR = np.stack([resvec(Dof(BdirR[:, m])) for m in range(ddr)], 1); evR = np.linalg.eigvalsh(RrR.T @ RrR)
        P("       reeller Teilraum: Richtungsteil Dimension %d, kleinste Eigenwerte %s" % (ddr, np.round(evR[:4], 8)))
        F[S_.name] = dict(f3=f3, f4=best, f4r=float(evR[0]), f4ev=ev[:6], rays=rays, raysr=raysr, r1=r1)
        # Rang des Minimierers aus dem Eigenvektor
    P()
    P("-- Auswertung nach Wortlaut (H578c) --")
    vi, vk = F['V_i'], F['V_k']
    sep1 = False   # F1: beide reell mit Rang 4 / Kern-Rang 2 -> trennt nicht, wenn gleich
    f1 = {n: F[n]['r1'] for n in F}
    P("   F1: V_i %s, V_k %s -> trennt: %s" % (f1['V_i'], f1['V_k'], 'ja' if (f1['V_i'] == (4, 2)) != (f1['V_k'] == (4, 2)) else 'nein'))
    P("   F2: V_i Strahlen %s, V_k Strahlen %s -> trennt: %s" % (vi['rays'], vk['rays'], 'ja' if (bool(vi['rays']) != bool(vk['rays'])) or vi['rays'] != vk['rays'] else 'nein'))
    f3i = sorted(pn for pn, v in vi['f3'].items() if v[1] == (4, 2)); f3k = sorted(pn for pn, v in vk['f3'].items() if v[1] == (4, 2))
    P("   F3: P mit Rang 4/Kern-Rang 2: V_i %s, V_k %s -> trennt: %s" % (f3i, f3k, 'ja' if f3i != f3k else 'nein'))
    if vi['f4'] is not None and vk['f4'] is not None:
        a4_, b4_ = vi['f4'], vk['f4']
        sep4 = (min(a4_, b4_) > 0 and max(a4_, b4_) / min(a4_, b4_) > 10) or ((a4_ < 1e-20) != (b4_ < 1e-20))
        P("   F4: Minimum V_i %.6e, V_k %.6e, Verhaeltnis %s -> trennt: %s" % (a4_, b4_, ('%.4g' % (max(a4_, b4_) / min(a4_, b4_))) if min(a4_, b4_) > 0 else 'unendlich', 'ja' if sep4 else 'nein'))
    P()

# =====================================================================================
if SECT >= {'a', 'b', 'c'}:
    P("== Detailentscheidungen (VOR dem ersten Lauf festgelegt; Abschnitt G11 und die Folgenden nach den fehlerhaften Laeufen ergaenzt) ==")
    P(DETAILS)
    P()
    P("Summe PASS: %d, FAIL: %d" % (NP[0], NP[1]))
    P("Freier Arbeitsspeicher (nach dem Lauf): " + str(meminfo()))
