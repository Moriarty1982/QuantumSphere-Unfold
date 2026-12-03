"""H406 (k634): Gemeinsamer Ursprung der Gewichte L : R = 1 : 2 in Q und G?  Vorab: Vorab_H406.md.  Teile A, C, D (B = Katalog).  OHNE Urteil.
Aufruf aus diesem Ordner: python3 k634_test_h406.py > k634_out.txt   (numpy; Pfade relativ).
Bausteine (Sedenionen, L/R, G, K, Anomalie-Rechnung) als Kopie aus ../hand_konvention_h405/k633_test_h405.py (Import wuerde dessen Ausgabe drucken)."""
import itertools
import numpy as np
from fractions import Fraction
np.set_printoptions(linewidth=200, suppress=True)

def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
N = 16; E = np.eye(N); I16 = np.eye(N)
TT = np.array([[mul_rek(E[i], E[j]) for j in range(N)] for i in range(N)])
def mul(x, y): return np.tensordot(x, TT, 1).T @ y
def Lop(x): return np.array([mul(x, E[i]) for i in range(N)]).T
def Rop(x): return np.array([mul(E[i], x) for i in range(N)]).T
L8 = Lop(E[8]); R8 = Rop(E[8]); G = -0.5 * L8 - R8
K = np.diag([1.0] + [-1.0] * 15); KGK = K @ G @ K
def nrm(M): return float(np.linalg.norm(M))
def fr(x): return str(Fraction(float(x)).limit_denominator(200))
O = list(range(8)); I8 = np.eye(8)
def sub(M): return M[np.ix_(O, O)]
L7 = Lop(E[7]); R7 = Rop(E[7]); L7o = sub(L7); R7o = sub(R7)
KERN = [0, 8]; DIRS = [i for i in range(N) if i not in KERN]
print("=" * 110); print("H406 (k634): gemeinsamer Ursprung der Gewichte 1:2 in Q und G?  Python (numpy)"); print("=" * 110)

# ---------------------------------------------------------------- A
print("\n##### TEIL A (nicht blind): Familie alpha L(e) + beta R(e) #####")
def zerl(Lm, Rm, e_idx, dim):
    # span{1,e}-Ebene und Komplement
    P = np.zeros((dim, dim)); P[0, 0] = 1; P[e_idx, e_idx] = 1
    return P, np.eye(dim) - P
for nm, Lm, Rm, e, dim in (("O, e = e7", L7o, R7o, 7, 8), ("S, e = e8", L8, R8, 8, 16)):
    P, Pc = zerl(Lm, Rm, e, dim)
    print(f"{nm}: [L,R] = {nrm(Lm@Rm-Rm@Lm):.1e}; L^2 = -1: {np.allclose(Lm@Lm, -np.eye(dim))}; auf span{{1,e}}: L = R: {nrm((Lm-Rm)@P):.1e}; auf e^perp: L = -R: {nrm((Lm+Rm)@Pc):.1e}; Dimensionen {int(round(np.trace(P)))} und {int(round(np.trace(Pc)))}")
print("  => Spektrum von alpha L + beta R: +-i(alpha+beta) auf span{1,e}, +-i(alpha-beta) auf e^perp (beide Vorzeichen je halb).")
# Raster
vals = np.arange(-4, 4.0001, 0.25)
def spec_dims(Q):
    w = np.round(np.linalg.eigvalsh(Q), 6); out = {}
    for v in w: out[float(v)] = out.get(float(v), 0) + 1
    return out
target = {0.0: 1, 0.333333: 3, 0.666667: 3, 1.0: 1}
solsO = []; solsS = []; solsGK = []; solsGKs = []
for a in vals:
    for b in vals:
        QO = 0.5 * I8 - (1j / 6) * (a * L7o + b * R7o)
        d = spec_dims(QO)
        if d == target: solsO.append((float(a), float(b)))
        QS = 0.5 * I16 - (1j / 6) * (a * L8 + b * R8)
        dS = spec_dims(QS)
        if dS == {0.0: 1, 0.333333: 7, 0.666667: 7, 1.0: 1}: solsS.append((float(a), float(b)))
        M = -(a * L8 + b * R8)
        ck = M[0, 8] / L8[0, 8] if False else None
        # Kern: M|kern = c_k L8|kern ; Richtungen: M|dirs = c_d L8|dirs
        ck = -(a + b); cd = -(a - b)
        # numerische Kontrolle der Koeffizienten
        kk = M[np.ix_(KERN, KERN)]; kd = M[np.ix_(DIRS, DIRS)]
        assert np.allclose(kk, ck * L8[np.ix_(KERN, KERN)]) and np.allclose(kd, cd * L8[np.ix_(DIRS, DIRS)])
        if abs(abs(ck) - 3 * abs(cd)) < 1e-9 and abs(cd) > 1e-9:
            solsGK.append((float(a), float(b)))
            if abs(ck + 3 * cd) < 1e-9: solsGKs.append((float(a), float(b)))
print(f"Raster alpha, beta in [-4,4] Schritt 1/4 ({len(vals)**2} Punkte):")
print(f"  Q = 1/2 - (i/6)(aL+bR) auf C(x)O (e7): Spektrum 0,1/3,2/3,1 mit Dimensionen 1,3,3,1 bei (alpha,beta) = {solsO}")
print(f"  dasselbe auf C(x)S (e8): Spektrum 0,1/3,2/3,1 mit Dimensionen 1,7,7,1 bei {solsS}")
ratios = sorted({fr(a / b) for a, b in solsO})
print(f"  Verhaeltnisse alpha:beta der Loesungen (O): {ratios}  (1/2 = 1:2, 2 = 2:1)")
print(f"  Kern:Richtungen von -(aL8+bR8) auf S, Betrag 3:1: {len(solsGK)} Rasterpunkte, alle auf den Geraden beta = 2 alpha oder alpha = 2 beta: {all(abs(b-2*a)<1e-9 or abs(a-2*b)<1e-9 for a,b in solsGK)}; Verhaeltnisse {sorted({fr(a/b) for a,b in solsGK if b!=0})}")
print(f"  mit Vorzeichen (c_Kern : c_Richtungen = -3 : +1 wie H267, bezueglich L): alle auf beta = 2 alpha: {all(abs(b-2*a)<1e-9 for a,b in solsGKs)}; Beispiel G: (a,b) = (1/2, 1) in der Raster-Loesungsmenge: {(0.5,1.0) in solsGKs}")
print(f"  Schnitt: Q-Loesungen (O) liegen alle in der Kern:Richtungen-Menge: {all((a,b) in solsGK for a,b in solsO)}; die Q-Loesungen sind die Punkte der Geraden mit |alpha+beta| = 3, |alpha-beta| = 1")
print("  analytisch: {1/2 +- (alpha+beta)/6} = {0,1} -> |alpha+beta| = 3;  {1/2 +- (alpha-beta)/6} = {1/3,2/3} -> |alpha-beta| = 1;  Kern:Richtungen 3:1 -> |alpha+beta| = 3|alpha-beta|.  Q fixiert zusaetzlich die Skala.")
# Identitaet
for nm, Lm, Rm, dim in (("O, e7", L7o, R7o, 8), ("S, e8", L8, R8, 16)):
    Je = np.linalg.solve(Lm, Rm)         # J_e = L^-1 R
    Q1 = 0.5 * np.eye(dim) - (1j / 6) * Lm - (1j / 3) * Rm
    Q2 = 0.5 * np.eye(dim) - (1j / 3) * 0.5 * Lm @ (np.eye(dim) + 2 * Je)
    print(f"Identitaet Q(e) = 1/2 - (i/3)*(1/2)L(e)(1 + 2 J_e), J_e = L^-1 R ({nm}): Rest {nrm(Q1-Q2):.1e}; J_e^2 = 1: {np.allclose(Je@Je, np.eye(dim))}; J_e = +1 auf span{{1,e}}, -1 auf Komplement: {np.allclose(np.diag(Je)[[0, 7 if dim==8 else 8]], 1)}")
Je8 = np.linalg.solve(L8, R8)
print(f"G = -L(e8)(1/2 + J_8): Rest {nrm(G + L8 @ (0.5*I16 + Je8)):.1e}; Q(e8) - 1/2 = (i/3) G: Rest {nrm(0.5*I16-(1j/6)*L8-(1j/3)*R8-0.5*I16-(1j/3)*G):.1e}")
print("  Gewicht-Form: (1/2 + J_e) hat die Eigenwerte 3/2 (J = +1) und -1/2 (J = -1): das Betragsverhaeltnis 3:1 steckt in 1/2 + J mit Gewicht 1/2.")

# ---------------------------------------------------------------- A2 Furey-Leiter und Verflechtung auf O
print("\n##### TEIL A2 (nachtraeglich gefunden, Hilfsrechnung zu B/C): Furey-Leiter N = sum alpha_a^dag alpha_a und Verflechtung [X, L(e_a)] = L(e7 e_a) auf O #####")
def vec(i): return E[i]
def Lo(i): return sub(Lop(E[i]))
def Ro(i): return sub(Rop(E[i]))
def prod_idx(i, j):
    v = mul(E[i], E[j]); k = int(np.argmax(np.abs(v))); return k, int(round(v[k]))
alphas = []
for a in (4, 5, 6):
    k, s = prod_idx(7, a)                 # e7 e_a = s e_k
    alphas.append(0.5 * (Lo(a) + 1j * s * Lo(k)))
Nop = sum(al.conj().T @ al for al in alphas)
print(f"e7 e4, e7 e5, e7 e6 = {[prod_idx(7,a) for a in (4,5,6)]} (Index, Vorzeichen)")
print(f"alpha_a^2 = 0: {all(nrm(al@al)<1e-12 for al in alphas)}; {{alpha_a, alpha_b^dag}} = delta_ab: {all(nrm(alphas[a]@alphas[b].conj().T+alphas[b].conj().T@alphas[a]-(a==b)*I8)<1e-12 for a in range(3) for b in range(3))}; {{alpha_a,alpha_b}} = 0: {all(nrm(alphas[a]@alphas[b]+alphas[b]@alphas[a])<1e-12 for a in range(3) for b in range(3))}")
print(f"N = 3/2 - (i/2)L(e7) - i R(e7)  (3 Q mit Q aus r35.1(d)): Rest {nrm(Nop - (1.5*I8 - 0.5j*L7o - 1j*R7o)):.1e};  Spektrum N: {np.round(np.linalg.eigvalsh(Nop),6).tolist()}")
Qf = Nop / 3; Q35 = 0.5 * I8 - (1j / 6) * L7o - (1j / 3) * R7o
print(f"Q = N/3 (Leiter aus L allein) gleich Q(e7) = 1/2 - (i/6)L - (i/3)R: Rest {nrm(Qf-Q35):.1e}")
# Verflechtung: Loesung X mit [X, L(e_a)] = L(e7 e_a) fuer a=1..6, [X, L(e7)] = 0, in span{1, L7, R7}, und allgemein (Kommutant)
def solve_intertwine(Lfun, e, pairs_idx, dim, which="L"):
    rows = []; rhs = []
    eqs = []
    for a in pairs_idx:
        k, s = prod_idx(e, a) if which == "L" else prod_idx(a, e)
        eqs.append((Lfun(a), s * Lfun(k)))
    eqs.append((Lfun(e), np.zeros((dim, dim))))
    for A, B in eqs:
        rows.append(np.kron(np.eye(dim), A.T) - np.kron(A, np.eye(dim))); rhs.append(B.reshape(-1))
    M = np.vstack(rows); b = np.concatenate(rhs)
    X, *_ = np.linalg.lstsq(M, b, rcond=None)
    sv = np.linalg.svd(M, compute_uv=False)
    return X.reshape(dim, dim), nrm(M @ X - b), int(np.sum(sv < 1e-9)) + max(0, dim*dim - len(sv))
XO, resO, nulO = solve_intertwine(Lo, 7, range(1, 7), 8)
Xanti = (XO - XO.T) / 2
print(f"O, e = e7: [X, L(e_a)] = L(e7 e_a) (a = 1..6), [X, L(e7)] = 0: Rest {resO:.1e}; Kommutant-Dimension {nulO}; antisymmetrischer Anteil der Loesung = -(1/2)L(e7) - R(e7)?  Rest {nrm(Xanti-(-0.5*L7o-R7o)):.1e};  = +(1/2)L(e7)+R(e7)?  Rest {nrm(Xanti-(0.5*L7o+R7o)):.1e}")
sgn = 1 if nrm(Xanti-(0.5*L7o+R7o)) < 1e-9 else -1
print(f"  Vorzeichen der antisymmetrischen Loesung: X_O = {sgn}*(1/2 L(e7) + R(e7)); Q(e7) - 1/2 = -(i/3)(1/2 L + R) = {-sgn}*(i/3) X_O: Rest {nrm(Q35-0.5*I8+sgn*(1j/3)*Xanti):.1e}")
print(f"  [X_O, alpha_a] = c alpha_a : Eigenoperator-Test [X_O, alpha_a] = c alpha_a: " + str([np.round((np.trace(alphas[a].conj().T@(Xanti@alphas[a]-alphas[a]@Xanti))/np.trace(alphas[a].conj().T@alphas[a])),6) for a in range(3)]))
print(f"  Zusammenhang: X_O = c i (N - 3/2) mit c: {np.round(np.trace(Xanti.conj().T@(1j*(Nop-1.5*I8)))/np.trace((1j*(Nop-1.5*I8)).conj().T@(1j*(Nop-1.5*I8))),6)}; Rest {nrm(Xanti-np.trace(Xanti.conj().T@(1j*(Nop-1.5*I8)))/np.trace((1j*(Nop-1.5*I8)).conj().T@(1j*(Nop-1.5*I8)))*(1j*(Nop-1.5*I8))):.1e}")
print(f"  Spektrum i*X_O: {np.round(np.sort(np.linalg.eigvals(1j*Xanti).real),6).tolist()}  (H288: +-3/2 einfach, +-1/2 dreifach)")
# Partner in der Reihenfolge e_a e7 (wie e_(i+8) = e_i e8 auf S)
rows_ = []; rhs_ = []
for a in range(1, 7):
    k, sg = prod_idx(a, 7); A = Lo(a); B = sg * Lo(k); rows_.append(np.kron(np.eye(8), A.T) - np.kron(A, np.eye(8))); rhs_.append(B.reshape(-1))
rows_.append(np.kron(np.eye(8), L7o.T) - np.kron(L7o, np.eye(8))); rhs_.append(np.zeros(64))
Mx = np.vstack(rows_); bx = np.concatenate(rhs_); Xp, *_ = np.linalg.lstsq(Mx, bx, rcond=None); Xp = Xp.reshape(8, 8); Xpa = (Xp - Xp.T) / 2
print(f"O, e7, Partner e_a e7 (Reihenfolge wie e_(i+8) = e_i e8 auf S): Rest {nrm(Mx@Xp.reshape(-1)-bx):.1e}; antisymmetrischer Anteil = -(1/2)L(e7) - R(e7) (= G-Form): Rest {nrm(Xpa-(-0.5*L7o-R7o)):.1e}; Q(e7) - 1/2 = +(i/3) X: Rest {nrm(Q35-0.5*I8-(1j/3)*Xpa):.1e}")
# Spiegel: R statt L
XOR, resOR, nulOR = solve_intertwine(Ro, 7, range(1, 7), 8, which="R")
XaR = (XOR - XOR.T) / 2
print(f"O, e7, gespiegelt: [X, R(e_a)] = R(e_a e7) (a = 1..6), [X, R(e7)] = 0: Rest {resOR:.1e}; antisymmetrischer Anteil = c(L(e7) + R(e7)/2): c = {np.round(np.trace(XaR.T@(L7o+0.5*R7o))/np.trace((L7o+0.5*R7o).T@(L7o+0.5*R7o)),6)}, Rest {nrm(XaR - np.trace(XaR.T@(L7o+0.5*R7o))/np.trace((L7o+0.5*R7o).T@(L7o+0.5*R7o))*(L7o+0.5*R7o)):.1e}")
alphaR = []
for a in (4, 5, 6):
    k, s = prod_idx(a, 7)
    alphaR.append(0.5 * (Ro(a) + 1j * s * Ro(k)))
NR = sum(al.conj().T @ al for al in alphaR)
print(f"Leiter aus R allein: N_R: Rest gegen 3/2 + (i/2)R + i L: {nrm(NR-(1.5*I8+0.5j*R7o+1j*L7o)):.1e}; gegen 3/2 - (i/2)R - iL: {nrm(NR-(1.5*I8-0.5j*R7o-1j*L7o)):.1e}; N_R/3 = Q'_Kc = (3 - iR - 2iL)/6: Rest {nrm(NR/3-(3*I8-1j*R7o-2j*L7o)/6):.1e}")
# Verflechtung auf S (H345) mit L und mit R
XS, resS, nulS = solve_intertwine(lambda i: Lop(E[i]), 8, [i for i in range(1, 8)], 16)
def solve_inter_S(which):
    eqs = []
    for i in range(1, 8):
        k, s = prod_idx(i, 8) if which == "R" else prod_idx(8, i)
    return None
print(f"S, e = e8 (Partner (e_i, e8 e_i) = (e_i, +-e_(i+8)) mit Vorzeichen s aus dem Produkt): ")
# H345-Form: [X, L(e_i)] = L(e_{i+8}), [X, L(e8)] = 0, i = 1..7
rows = []; rhs = []
for i in range(1, 8):
    A = Lop(E[i]); B = Lop(E[i + 8]); rows.append(np.kron(np.eye(N), A.T) - np.kron(A, np.eye(N))); rhs.append(B.reshape(-1))
rows.append(np.kron(np.eye(N), L8.T) - np.kron(L8, np.eye(N))); rhs.append(np.zeros(N * N))
M = np.vstack(rows); b = np.concatenate(rhs); X, *_ = np.linalg.lstsq(M, b, rcond=None); X = X.reshape(N, N)
print(f"  H345-Gleichung [X, L(e_i)] = L(e_(i+8)) (i=1..7), [X, L(e8)] = 0: Rest {nrm(M@X.reshape(-1)-b):.1e}; antisymmetrischer Anteil = G: Rest {nrm((X-X.T)/2-G):.1e}")
print(f"  e8 e_i = {[prod_idx(8,i) for i in range(1,8)]}; e_i e8 = {[prod_idx(i,8) for i in range(1,8)]} (Index, Vorzeichen)")

# ---------------------------------------------------------------- B-Hilfsrechnungen
print("\n##### TEIL B-Hilfsrechnung: Abbildungen O -> S mit e7 -> e8 #####")
def der_S():
    # Derivationen von S: D mit D(xy) = D(x) y + x D(y) auf Basisprodukten; D 16x16 reell
    rows = []
    for a in range(N):
        for bq in range(N):
            for k in range(N):
                row = np.zeros(N * N)
                for j in range(N): row[k * N + j] += TT[a, bq, j]
                for j in range(N): row[j * N + a] -= TT[j, bq, k]
                for j in range(N): row[j * N + bq] -= TT[a, j, k]
                rows.append(row)
    return np.array(rows)
Mder = der_S(); u_, s_, vt_ = np.linalg.svd(Mder, full_matrices=True)
nulv = vt_[np.sum(s_ > 1e-9):]
print(f"Derivationen von S (Aut(S)-Liealgebra): Dimension {nulv.shape[0]}  (g2: 14)")
Ds = [v.reshape(N, N) for v in nulv]
def stab_dim(vec):
    A = np.array([D @ vec for D in Ds]).T
    return len(Ds) - np.linalg.matrix_rank(A, tol=1e-9)
print(f"Stabilisator-Dimension in Der(S): e7: {stab_dim(E[7])}, e8: {stab_dim(E[8])}, e15: {stab_dim(E[15])}, e1: {stab_dim(E[1])}, e9: {stab_dim(E[9])}  (Aut(S) = G2 x S3: ein Automorphismus e7 -> e8 verlangte gleiche Stabilisatordimension)")
# Oktonionen-Unteralgebren durch e8 mit Basis-Einheiten
def gen_dim(gens):
    span = [g for g in gens]
    B = np.array(span)
    def rk(Bm): return np.linalg.matrix_rank(Bm, tol=1e-9)
    cur = np.vstack([E[0]] + [g for g in gens])
    while True:
        new = [mul(x, y) for x in cur for y in cur]
        nxt = np.vstack([cur] + new)
        if rk(nxt) == rk(cur): return rk(cur), cur
        # reduziere auf Basis
        u, s, vt = np.linalg.svd(nxt); cur = vt[:rk(nxt)]
cnt = {}
found_O = []
for i, j in itertools.combinations([k for k in range(1, 16) if k != 8], 2):
    d, cur = gen_dim([E[8], E[i], E[j]])
    cnt[d] = cnt.get(d, 0) + 1
    if d == 8: found_O.append((i, j))
print(f"von e8 und zwei weiteren Basiseinheiten (e_i, e_j) erzeugte Unteralgebra, Dimensionen (Anzahl Paare): {dict(sorted(cnt.items()))}; Paare mit Dimension 8: {found_O[:10]}{'...' if len(found_O)>10 else ''}")
# Alternativitaet dieser 8-dim Unteralgebren
def is_alt(cur):
    ok = True
    for _ in range(30):
        c = rng.normal(size=cur.shape[0]); d = rng.normal(size=cur.shape[0]); x = c @ cur; y = d @ cur
        if nrm(mul(mul(x, x), y) - mul(x, mul(x, y))) > 1e-9: ok = False
    return ok
rng = np.random.default_rng(634)
for (i, j) in found_O[:5]:
    d, cur = gen_dim([E[8], E[i], E[j]])
    print(f"  Unteralgebra <e8, e{i}, e{j}>: Dimension {d}, alternativ (30 Zufallsproben): {is_alt(cur)}")
print("  (Zusatz: O_0 = span(e0..e7) enthaelt e8 nicht; e8 liegt in keiner der Basis-Unteralgebren O_0; eine Einbettung O -> S mit e7 -> e8 haette e8 in einer 8-dimensionalen alternativen Unteralgebra.)")
# CD-Verdopplungs-Einbettung a -> (a,0): e7 -> e7
emb = np.zeros((16, 8)); emb[:8, :] = np.eye(8)
print(f"Verdopplungs-Einbettung iota: a -> (a,0): Algebra-Homomorphismus: {all(np.allclose(mul(emb@E[i][:8], emb@E[j][:8]), emb@(mul(E[i],E[j])[:8])) for i in range(8) for j in range(8))}; iota(e7) = e7, nicht e8; L_S(iota e7) iota = iota L_O(e7): {nrm(L7@emb-emb@L7o):.1e}; R: {nrm(R7@emb-emb@R7o):.1e}  (Hand erhalten, aber Achse e7)")
# a -> (0,a)?  nicht homomorph
emb2 = np.zeros((16, 8)); emb2[8:, :] = np.eye(8)
print(f"a -> (0,a) Homomorphismus: {all(np.allclose(mul(emb2@E[i][:8], emb2@E[j][:8]), emb2@(mul(E[i],E[j])[:8])) for i in range(8) for j in range(8))}")
# Q(e7) auf S eingebettet
Q7S = 0.5 * I16 - (1j / 6) * L7 - (1j / 3) * R7
Q8S = 0.5 * I16 - (1j / 6) * L8 - (1j / 3) * R8
print(f"Q(e7) auf C(x)S (volle S-Multiplikation): Spektrum {sorted(set(np.round(np.linalg.eigvalsh(Q7S),6).tolist()))} Dimensionen {spec_dims(Q7S)}; [Q(e7)_S, G] = {nrm(Q7S@G-G@Q7S):.3f}; [Q(e8), G] = {nrm(Q8S@G-G@Q8S):.1e}; |Q(e7)_S - Q(e8)| = {nrm(Q7S-Q8S):.3f}")

# ---------------------------------------------------------------- C(1)
print("\n\n##### TEIL C(1): Ergebnisse mit Q(e7), die sich aendern, wenn nur Q gespiegelt wird (Q -> Q'_K) und D_theta bleibt, oder umgekehrt #####")
Ko = np.diag([1.0] + [-1.0] * 7).astype(complex)
Q6 = {"Q": 3 * np.eye(8) - 1j * L7o - 2j * R7o}
Q6["Q'_K"] = Ko @ Q6["Q"] @ Ko; Q6["Q'_Kc"] = np.conj(Q6["Q'_K"]); Q6["Q_c"] = np.conj(Q6["Q"])
Js = {"+iL": 1j * L7o, "-iL": -1j * L7o, "+iR": 1j * R7o, "-iR": -1j * R7o}
def projQ(M6):
    w, V = np.linalg.eigh((M6 + M6.conj().T) / 2); out = {}
    for v in sorted(set(np.round(w, 6))):
        m = np.abs(w - v) < 1e-6; out[int(round(v))] = V[:, m] @ V[:, m].conj().T
    return out
def anomaly(M6, J, s0=-0.5):
    P = projQ(M6); C = (np.eye(8) + J) / 2; rows = []
    for v, Pq in sorted(P.items()):
        d = int(round(np.trace(Pq).real)); cq = np.trace(C @ Pq).real / d; rows.append((v / 6.0, d, round(float(cq))))
    uq = lambda q: q + s0
    t3 = 2 * sum(d * uq(q) ** 3 for q, d, c in rows) + 1.5 * sum(d * (1 - c) * uq(q) for q, d, c in rows)
    a2 = 0.5 * sum(d * c * uq(q) for q, d, c in rows); a3 = sum(uq(q) for q, d, c in rows if abs(q - 1/3) < 1e-9 or abs(q - 2/3) < 1e-9)
    return sorted(q for q, d, c in rows if c == 1), t3, a2, a3
for nm, M in Q6.items():
    free = []; trip = {}
    for jn, J in Js.items():
        sel, t3, a2, a3 = anomaly(M, J); trip[jn] = (fr(t3), fr(a2), fr(a3))
        if abs(t3) < 1e-9 and abs(a2) < 1e-9 and abs(a3) < 1e-9: free.append((jn, [fr(x) for x in sel]))
    print(f"  {nm}: anomaliefreie J mit ausgewaehlten Ladungen {free}; Tripel je J {trip}")
print("  Befund C(1a) Anomalie-Auswahl (v5-r01.1): haengt nur an Q und J; D_theta/G kommt in der Rechnung nicht vor. Nur-Q-Spiegelung vertauscht L <-> R in der anomaliefreien J-Wahl (Ladungspaare {0,2/3},{1/3,1} und Koeffizienten bleiben); D_theta-Spiegelung allein aendert nichts.")
# Q-Fixierung der Generationenladungen: Spektrum/Dimensionen
for nm, M in Q6.items():
    print(f"  {nm}: Ladungen/Dimensionen {spec_dims((M+M.conj().T)/12)} (Ladungen der Generation 0,1/3,2/3,1 mit 1,3,3,1 bleiben)")
# Gemeinsame Rechnung, in der Q(e7) und G zusammen vorkommen: Kommutatoren auf S
print("Rechnungen, in denen Q(e7) (auf S) und D_theta/G beide vorkommen:")
for nm, Q in (("Q(e7)_S", Q7S), ("Q'_K(e7)_S = K Q K", K @ Q7S @ K)):
    for gn, Gd in (("G", G), ("KGK", KGK)):
        print(f"  [{nm}, {gn}] = {nrm(Q@Gd-Gd@Q):.3f}; Q - 1/2 = (i/3)*{gn} ? Rest {nrm(Q-0.5*I16-(1j/3)*Gd):.2f}")
print("  => mit Q(e7) auf S gibt es keine Identitaet mit G; die einzige Q-G-Identitaet ist die H334-Identitaet mit Q(e8) (nicht der Ladungsoperator des Bestands: Q_* = Q^L_{e8}, Q_* != Q(e8), H334 Nachtrag k561c).")
# Q^L_u , Q^R_u: Bestandsladung auf S
HN = [0, 7, 8, 15]
print("Bestandsladung auf S (r13.1, r65): Q^L_u = P0(1/2 - (i/2)L_u)P0 + (2/3)P3 + (1/3)P3bar; auf H_n nur EINE Hand mit Gewicht 1/2 (nicht 1:2).")
H8 = L8[np.ix_(HN, HN)]; R8h = R8[np.ix_(HN, HN)]
print(f"  auf H_n: L(e8) - R(e8), Norm {nrm(H8-R8h):.1e}  (H_n assoziativ, aber L8 und R8 unterscheiden sich auf e7,e15: L = -R auf span(e7,e15)): auf span(1,e8): {nrm((L8-R8)[np.ix_(KERN,KERN)]):.1e}, auf span(e7,e15): {nrm((L8+R8)[np.ix_([7,15],[7,15])]):.1e}")
print(f"  Q(e8)|_{{H_n}} vs Q^L_{{e8}}|_{{H_n}}: Q(e8) = 1/2 -(i/6)L-(i/3)R auf H_n: {nrm((Q8S)[np.ix_(HN,HN)]-(0.5*np.eye(4)-0.5j*L8[np.ix_(HN,HN)])):.3f} Abstand zu 1/2 -(i/2)L8 (Kern: 0, (e7,e15): ungleich)")

# ---------------------------------------------------------------- C(2)
print("\n\n##### TEIL C(2): Ist Q(e7) (O in S) in der von G, L(e8), R(e8) und Bestandsoperatoren erzeugten Algebra? #####")
C = np.diag([1.0] * 8 + [-1.0] * 8)
def alg_dim(gens, tol=1e-9, maxd=12, probes=None):
    """Algebra (assoziativ, mit 1) erzeugt von gens; liefert Dimension, und je Grad die Teilraum-Dimension; Mitgliedschaft der probes je Grad."""
    I = np.eye(N); basis = [I.reshape(-1)]; cur = [I]
    def indep(vecs):
        A = np.array(vecs); return np.linalg.matrix_rank(A, tol=tol)
    span = np.array([I.reshape(-1)]); deg_dims = [1]; member = {}
    layer = [I]
    for d in range(1, maxd + 1):
        newl = []
        for m in layer:
            for g in gens:
                newl.append(g @ m)
        cand = np.vstack([span] + [x.reshape(-1)[None, :] for x in newl]) if newl else span
        # Orthonormalisiere
        u, s, vt = np.linalg.svd(cand, full_matrices=False); r = int(np.sum(s > tol)); newspan = vt[:r]
        # neue Schicht: nur wirklich neue Matrizen
        layer = []
        for x in newl:
            v = x.reshape(-1)
            res = v - newspan.T @ (newspan @ v) if False else v - span.T @ (span @ v) if span.shape[0] else v
            if np.linalg.norm(res) > 1e-8: layer.append(x)
        # Reduziere die Schicht auf unabhaengige
        if layer:
            A = np.array([x.reshape(-1) for x in layer]); uu, ss, vv = np.linalg.svd(A, full_matrices=False)
            layer = [row.reshape(N, N) for row in vv[:int(np.sum(ss > 1e-8))]]
        span = newspan; deg_dims.append(r)
        if probes:
            for pn, P in probes.items():
                if pn not in member:
                    v = P.reshape(-1); res = v - span.T @ (span @ v)
                    if np.linalg.norm(res) < 1e-8: member[pn] = d
        if r == deg_dims[-2] and not layer: break
    return r, deg_dims, member
probes = {"L(e7)": L7, "R(e7)": R7, "Q(e7)_S real: L+2R": L7 + 2 * R7}
Ls = [Lop(E[i]) for i in range(1, 16)]; Rs = [Rop(E[i]) for i in range(1, 16)]
sets = {
    "{G, L8, R8}": [G, L8, R8],
    "{G, L8, R8, C}": [G, L8, R8, C],
    "{G, L(e_i), i=1..15} (Linkswirkung von D_theta)": [G] + Ls,
    "{KGK, R(e_i), i=1..15} (Spiegel: Rechtswirkung)": [KGK] + Rs,
    "{G, R(e_i), i=1..15} (gemischt)": [G] + Rs,
    "{L(e_i), i=1..15} (nur links, ohne G)": Ls,
    "{R(e_i), i=1..15} (nur rechts)": Rs,
}
for nm, gens in sets.items():
    r, dd, mem = alg_dim(gens, probes=probes)
    print(f"  Algebra erzeugt von {nm}: Dimension {r} (max 256); Dimension je Grad {dd}; Mitgliedschaft (Grad, ab dem enthalten): {mem if mem else 'keiner der Operatoren L(e7), R(e7) enthalten'}")
# O-Fall
def alg_dim8(gens, probes):
    I = np.eye(8); span = np.array([I.reshape(-1)]); layer = [I]; member = {}; dd = [1]
    for d in range(1, 8):
        newl = [g @ m for m in layer for g in gens]
        cand = np.vstack([span] + [x.reshape(-1)[None, :] for x in newl])
        u, s, vt = np.linalg.svd(cand, full_matrices=False); r = int(np.sum(s > 1e-9)); new = vt[:r]
        layer = []
        for x in newl:
            v = x.reshape(-1); res = v - span.T @ (span @ v)
            if np.linalg.norm(res) > 1e-8: layer.append(x)
        if layer:
            A = np.array([x.reshape(-1) for x in layer]); uu, ss, vv = np.linalg.svd(A, full_matrices=False)
            layer = [row.reshape(8, 8) for row in vv[:int(np.sum(ss > 1e-8))]]
        span = new; dd.append(r)
        for pn, P in probes.items():
            if pn not in member and np.linalg.norm(P.reshape(-1) - span.T @ (span @ P.reshape(-1))) < 1e-8: member[pn] = d
        if not layer: break
    return r, dd, member
pO = {"L(e7)": L7o, "R(e7)": R7o}
for nm, gens in (("{L(e_i), i=1..7} auf O", [Lo(i) for i in range(1, 8)]), ("{L(e_i), i=1..6} (ohne e7)", [Lo(i) for i in range(1, 7)]), ("{R(e_i), i=1..7} auf O", [Ro(i) for i in range(1, 8)]), ("{X_O} allein (X_O = +-(L7/2 + R7))", [0.5 * L7o + R7o])):
    r, dd, mem = alg_dim8(gens, {**pO, "X_O": 0.5 * L7o + R7o})
    print(f"  O: Algebra erzeugt von {nm}: Dimension {r} (max 64), je Grad {dd}, Mitgliedschaft {mem}")
# R(e7) als Wort in L(e_i) auf O (kleinster Grad, lineare Kombination)
words = [("1", I8)] + [(f"L{i}", Lo(i)) for i in range(1, 8)] + [(f"L{i}L{j}", Lo(i) @ Lo(j)) for i in range(1, 8) for j in range(i + 1, 8)]
Aw = np.array([w[1].reshape(-1) for w in words]).T; coef, *_ = np.linalg.lstsq(Aw, R7o.reshape(-1), rcond=None)
print(f"R(e7) = Linearkombination der Worte vom Grad <= 2 in L(e_i) (i=1..7) auf O: Rest {nrm(Aw@coef-R7o.reshape(-1)):.1e}; (O: L(e_i) bilden Cl_(0,7), L1..L7 = +-1, jedes Wort Grad >=4 ist ein Wort Grad <= 3)")
print("  => Auf O ist R(e7) ein Polynom in den L(e_i): die Hand von Q(e7) ist ueber diese Polynome nicht festgelegt (Q = N/3 aus L allein, A2).")
# Test, ob Q(e7) in der Algebra aus G, L8, R8 liegt (S)
print("\n##### TEIL D: Tabelle siehe k634_katalog.md Teil D; die Rechnungen oben liefern die Eintraege (kein Urteil) #####")
print("Ende k634.")
