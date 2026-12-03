"""H402 k630: Ist W auf "Kern + drei Generationen" (H400, M = L(e8) G auf S) dasselbe wie W auf "Sondenpaar + Kerndublett" (H394-H396, Omega = g(J4-1))?
Vorab: Vorab_H402.md.  Teil B (M auf S, invariante 4-dim Teilraeume, Gleichvektor), Teil C (Bruecken M + kappa K, Operatorsuche), Teil D (Tabelle).  OHNE Urteil.
Aufruf: python3 k630_test_h402.py > k630_out.txt   (Pfade relativ; nur numpy).
Definitionen wie k629 (H401): Sedenionen (Cayley-Dickson), L8 = L(e8), R8 = R(e8), G = -L8/2 - R8; S = Kern (e0,e8) + 3 Richtungsebenen (e_n, e_{n+8}), n = 1,2,4 (Lage N),
reell 8-dim; C = diag(1^8,-1^8), J_B = L8 C, X_T = exp(pi/3 G) C (H322), J_L = L8^-1 R8 (H389: auf dem Kern 1, auf den Richtungen -1).
M = L8 G (H400). Reihenfolge in S: (e0, e8, e1, e9, e2, e10, e4, e12)."""
import itertools
import numpy as np
np.set_printoptions(linewidth=200, suppress=True, precision=6)
def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
def basis(i): v = np.zeros(16); v[i] = 1.0; return v
TT = np.array([[mul_rek(basis(i), basis(j)) for j in range(16)] for i in range(16)])
def mul(x, y): return np.tensordot(x, TT, 1).T @ y
e = [basis(i) for i in range(16)]; E8 = e[8]
L8 = np.array([mul(E8, e[i]) for i in range(16)]).T; R8 = np.array([mul(e[i], E8) for i in range(16)]).T
G = -0.5 * L8 - R8
C = np.diag([1.0] * 8 + [-1.0] * 8); JB = L8 @ C
def expm_antisym(A):
    w, V = np.linalg.eigh(1j * A); return (V @ np.diag(np.exp(-1j * w)) @ V.conj().T).real
XT = expm_antisym(np.pi / 3 * G) @ C
JL = np.linalg.inv(L8) @ R8
IDX = [0, 8, 1, 9, 2, 10, 4, 12]
Bm = np.zeros((8, 16))
for r, i in enumerate(IDX): Bm[r, i] = 1.0
P16 = Bm.T @ Bm
def S(T): return Bm @ T @ Bm.T
def leak(T): return np.linalg.norm((np.eye(16) - P16) @ T @ P16)
KI, DI = [0, 1], [2, 3, 4, 5, 6, 7]       # Kern- bzw. Richtungsindizes in S
def kd(T8): return np.linalg.norm(T8[np.ix_(KI, DI)]) + np.linalg.norm(T8[np.ix_(DI, KI)])
def com(A, B): return A @ B - B @ A
Ms = S(L8 @ G); Gs = S(G); L8s = S(L8)
rng = np.random.default_rng(630)
def sp(M): return np.round(np.sort(np.linalg.eigvalsh(0.5 * (M + M.T)))[::-1], 6)
def unit(v): return v / np.linalg.norm(v)
def f(x): return "[" + ", ".join(f"{t:+.4f}" for t in x) + "]"

print("=" * 118); print("H402 (k630): Kern-Zuordnung von W: Vier-Moden-Lesart (I) gegen G-Lesart (II).  Python (numpy), Sedenionen 16-dim, S = Kern + 3 Richtungsebenen (Lage N)"); print("=" * 118)
print(f"Vorpruefung: S invariant unter L8, R8, G, C, J_B, X_T, J_L (Leck): " + ", ".join(f"{n} {leak(T):.1e}" for n, T in (("L8", L8), ("R8", R8), ("G", G), ("C", C), ("J_B", JB), ("X_T", XT), ("J_L", JL), ("M=L8G", L8 @ G))))
print(f"Kern <-> Richtungen Mischblock auf S (||P_K T P_D|| + ||P_D T P_K||): " + ", ".join(f"{n} {kd(S(T)):.1e}" for n, T in (("L8", L8), ("R8", R8), ("G", G), ("C", C), ("J_B", JB), ("X_T", XT), ("J_L", JL), ("M", L8 @ G))))
print(f"J_B^2=1: {np.allclose(JB@JB, np.eye(16))}; X_T^2=1: {np.allclose(XT@XT, np.eye(16))}; J_L = diag(Kern +1, Richtungen -1) auf S: {np.allclose(S(JL), np.diag([1,1,-1,-1,-1,-1,-1,-1]))}; J_B|Kern = sigma_x: {np.allclose(JB[np.ix_([0,8],[0,8])], [[0,1],[1,0]])}; C|Kern = diag(1,-1): {np.allclose(C[np.ix_([0,8],[0,8])], np.diag([1,-1]))}; X_T|Kern = {np.round(XT[np.ix_([0,8],[0,8])],6).tolist()}; L8|Kern = {L8[np.ix_([0,8],[0,8])].tolist()}")

# =============================================================================== B
print("\n\n##### TEIL B (nicht blind): M = L8 G auf S, invariante reelle 4-dim Teilraeume #####")
print(f"M|S symmetrisch: {np.allclose(Ms, Ms.T)}; [M,G]=0 auf S: {np.linalg.norm(com(Ms, Gs)):.1e}; Spektrum M|S: {f(sp(Ms))}  (W = 2g M: {f(2*sp(Ms))} g; komplex gelesen (3,-1,-1,-1) g)")
print(f"M|Kern = {np.round(Ms[np.ix_(KI,KI)],6).tolist()}  (3/2 auf dem ganzen Kern, zweifach); M|Richtungen = {np.unique(np.round(np.diag(Ms)[2:],6)).tolist()} * 1 (-1/2, sechsfach): {np.allclose(Ms[np.ix_(DI,DI)], -0.5*np.eye(6))}")
pk = {s: unit(np.array([1.0, s])) for s in (+1, -1)}
for s, nm in ((+1, "(e0+e8)/sqrt2 (45 Grad)"), (-1, "(e0-e8)/sqrt2 (135 Grad)")):
    v = np.zeros(8); v[0], v[1] = pk[s][0], pk[s][1]; lam = v @ Ms @ v
    print(f"  {nm}: M v = {lam:+.4f} v (Rest {np.linalg.norm(Ms@v-lam*v):.1e}); W = 2g M: {2*lam:+.4f} g  -> beide liegen im 3-Eigenraum (komplex 3g), nicht ein Zustand im 3g- und einer im -g-Raum (Lesart (I): 45 Grad = 3g-Vektor, 135 Grad = -g)")
print("Analytisch: Eigenraeume von M|S sind E(3/2) = Kern (dim 2) und E(-1/2) = Richtungen (dim 6). Jeder M-invariante reelle Teilraum V ist V = (V cap Kern) + (V cap Richtungen).")
print("  Dimension a = dim(V cap Kern): V (4-dim) hat Spektrum (3/2)^a (-1/2)^(4-a); a=1: (3,-1,-1,-1)/2 ; a=2: (3,3,-1,-1)/2 ; a=0: (-1)^4.  Also: e0 UND e8 in V  <=>  Kern in V  <=>  a=2  =>  Spektrum (3,3,-1,-1), nie (3,-1,-1,-1).")
print("  a=1 heisst: genau EINE Kernrichtung u = (cos phi, sin phi) (Kreis, 1-parametrig) plus ein beliebiger 3-dim Teilraum der 6 Richtungen (Grassmann Gr(3,6)); 3-Vektor = u selbst.")
# Stichprobe
cnt = {"a": {0: 0, 1: 0, 2: 0}, "inv": 0, "typ": 0, "e0": 0, "e8": 0, "beide": 0}
NS = 4000; leak_max = 0.0; spec_dev = 0.0
for _ in range(NS):
    phi = rng.uniform(0, 2 * np.pi); u = np.zeros(8); u[0], u[1] = np.cos(phi), np.sin(phi)
    Q, _ = np.linalg.qr(rng.normal(size=(6, 3))); W = np.zeros((8, 3)); W[DI, :] = Q
    V = np.column_stack([u, W])           # 8x4, orthonormal
    Pv = V @ V.T; lk = np.linalg.norm((np.eye(8) - Pv) @ Ms @ Pv); leak_max = max(leak_max, lk)
    ev = np.sort(np.linalg.eigvalsh(V.T @ Ms @ V))[::-1]; spec_dev = max(spec_dev, np.abs(ev - np.array([1.5, -.5, -.5, -.5])).max())
    cnt["inv"] += lk < 1e-10; cnt["typ"] += np.abs(ev - np.array([1.5, -.5, -.5, -.5])).max() < 1e-10
    e0v, e8v = np.eye(8)[0], np.eye(8)[1]
    i0 = np.linalg.norm(Pv @ e0v - e0v) < 1e-9; i8 = np.linalg.norm(Pv @ e8v - e8v) < 1e-9
    cnt["e0"] += i0; cnt["e8"] += i8; cnt["beide"] += (i0 and i8)
print(f"Stichprobe 1 ({NS} Teilraeume V = u(phi) + 3 zufaellige Richtungen): M-invariant {cnt['inv']}/{NS} (max Leck {leak_max:.1e}); Spektrum (3,-1,-1,-1)/2: {cnt['typ']}/{NS} (max Abw. {spec_dev:.1e}); e0 in V: {cnt['e0']}; e8 in V: {cnt['e8']}; e0 und e8 zugleich: {cnt['beide']}")
# Stichprobe 2: V = span{e0,e8,x,y}, x,y zufaellig in S (generisch) bzw. in den Richtungen
inv_gen = 0; inv_dir = 0; typ_dir = 0; NS2 = 2000
for _ in range(NS2):
    X = rng.normal(size=(8, 2)); V = np.linalg.qr(np.column_stack([np.eye(8)[:, 0], np.eye(8)[:, 1], X]))[0]
    Pv = V @ V.T; inv_gen += np.linalg.norm((np.eye(8) - Pv) @ Ms @ Pv) < 1e-9
    Xd = np.zeros((8, 2)); Xd[DI, :] = rng.normal(size=(6, 2)); V = np.linalg.qr(np.column_stack([np.eye(8)[:, 0], np.eye(8)[:, 1], Xd]))[0]
    Pv = V @ V.T; ok = np.linalg.norm((np.eye(8) - Pv) @ Ms @ Pv) < 1e-9; inv_dir += ok
    ev = np.sort(np.linalg.eigvalsh(V.T @ Ms @ V))[::-1]; typ_dir += ok and np.abs(ev - np.array([1.5, 1.5, -.5, -.5])).max() < 1e-9
print(f"Stichprobe 2 ({NS2} Teilraeume V = span{{e0,e8,x,y}}): x,y generisch in S: M-invariant {inv_gen}/{NS2}; x,y in den Richtungen: invariant {inv_dir}/{NS2}, alle mit Spektrum (3,3,-1,-1)/2: {typ_dir}/{NS2}.  Kein Fall mit (3,-1,-1,-1).")
# G-Invarianz der Teilraeume
V = np.column_stack([np.eye(8)[:, 0]] + [np.eye(8)[:, k] for k in (2, 4, 6)]); Pv = V @ V.T
print(f"G-Invarianz: V = span{{e0, e1, e2, e4}} (a=1): Leck unter G = {np.linalg.norm((np.eye(8)-Pv)@Gs@Pv):.4f} (G dreht die Kernrichtung e0 nach e8 heraus); alle G-invarianten V enthalten den ganzen Kern oder keine Kernrichtung (G|Kern = 3/2 mal 90-Grad-Drehung): a in {{0, 2}}, also nie (3,-1,-1,-1).")
# Gleichvektor
print("\nGleichvektor c = (u + g1 + g2 + g3)/2 in der Basis (Kernrichtung u, drei Generationsrichtungen g1,g2,g3) = (e1,e2,e4):")
u = np.zeros(8); u[0], u[1] = 1 / np.sqrt(2), 1 / np.sqrt(2)
gens = [np.eye(8)[k] for k in (2, 4, 6)]; Vb = np.column_stack([u] + gens); Mv = Vb.T @ Ms @ Vb
cvec = Vb @ np.array([.5, .5, .5, .5]); Mc = Ms @ cvec
w3 = (u @ cvec) ** 2
print(f"  M|V in dieser Basis = {np.round(Mv,6).tolist()}  (diagonal, Kernrichtung entkoppelt von den Generationen)")
print(f"  Anteil von c im 3-Eigenraum (E(3/2)): {w3:.4f}; im -1-Eigenraum: {1-w3:.4f}; <c|W|c>/g = 2 <c|M|c> = {2*cvec@Ms@cvec:+.4f} (Omega-Lesart: Eigenwert +3);  ||M c - lambda c|| minimal = {np.linalg.norm(Mc - (cvec@Mc)*cvec):.4f}: c ist KEIN Eigenvektor von M.")
print(f"  Der 3-Eigenvektor von M|V ist u = (1,0,0,0) in der Basis (u,g1,g2,g3), nicht (1,1,1,1)/2.")
# Hadamard
Hh = 0.5 * np.array([[1, 1, 1, 1], [1, 1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1]])
Dg = np.diag([3.0, -1, -1, -1]); Wb = Hh.T @ Dg @ Hh
print(f"  Basiswechsel Hadamard H (Spalte k = Mode k aus (u,g1,g2,g3) gemischt): H^T diag(3,-1,-1,-1) H = {Wb.tolist()}  = J4 - 1: {np.allclose(Wb, np.ones((4,4))-np.eye(4))}")
modes = [Vb @ Hh[:, k] for k in range(4)]
print("  Die vier Moden (A,B,e0',e8') von Lesart (I), als Vektoren in S: Kernanteil ||P_Kern b||^2 je Mode =", [round(float(np.sum(b[KI]**2)), 6) for b in modes], "(statt 1 fuer e0, e8 in S); Betrag der Kernrichtung-Komponente |<u,b>| =", [round(float(abs(u @ b)), 4) for b in modes])
print("  => Jede Basis aus vier Moden, in der M|V gleich c(J4-1)+d*1 ist, hat in der Kernrichtung u die Komponente +-1/2 je Mode (aus 3-Vektor gleichverteilt); e0', e8' der Lesart (I) haben dann Kerngewicht 1/4 und sind nicht die Kernvektoren e0, e8 von S.")

# =============================================================================== C
print("\n\n##### TEIL C (blind): Bruecken M + kappa K, K in {J_B, C, L8|Kern, X_T, J_L}; Operatorsuche #####")
Klib = {"J_B": JB, "C": C, "L8": L8, "X_T": XT, "J_L": JL}
def kern_only(T): K8 = np.zeros((8, 8)); K8[np.ix_(KI, KI)] = S(T)[np.ix_(KI, KI)]; return K8
variants = {}
for nm, T in Klib.items():
    variants[f"{nm} (nur Kern, 0 auf Richtungen)"] = (nm, kern_only(T))
    variants[f"{nm} (natuerlich auf S)"] = (nm, S(T))
def tag(vals, tol=1e-7):
    """vals: 4 reelle Zahlen. Rueckgabe (res_typ, res_dreier, x_einzel, y_triple, lambda_shift): Abstand zu (x,y,y,y) mit x=-3y bzw. nur y,y,y gleich."""
    best = (9e9, 9e9, None, None)
    for i in range(4):
        rest = [vals[j] for j in range(4) if j != i]; y = float(np.mean(rest)); sp_ = max(abs(r - y) for r in rest)
        if sp_ < best[1]: best = (abs(vals[i] + 3 * y) + sp_, sp_, float(vals[i]), y)
    return best
def selections(T8):
    """Alle V = Kern + W (W 2-dim aus Eigenwerten der Richtungsmatrix; T blockdiagonal). Liefert Liste (Eigenwerte komplex)."""
    ek = np.linalg.eigvals(T8[np.ix_(KI, KI)]); ed = np.linalg.eigvals(T8[np.ix_(DI, DI)])
    out = []
    for a, b in itertools.combinations(range(6), 2):
        out.append(np.concatenate([ek, [ed[a], ed[b]]]))
    return out
def best_residual(T8):
    """Rueckgabe: (res_typ, spread_min, x, y, vals, x2, y2, vals2): (x,y,y,y) mit x=-3y bzw. kleinste Dreier-Streuung mit x != y (zweite Auswahl)."""
    bt = (9e9, None, None, None); bd = (9e9, None, None, None)
    for vals in selections(T8):
        if np.abs(vals.imag).max() > 1e-9: continue
        r = tag(vals.real)
        if r[0] < bt[0]: bt = (r[0], r[2], r[3], vals.real)
        if r[1] < bd[0] and r[2] is not None and abs(r[2] - r[3]) > 1e-9 and abs(r[3]) > 1e-9: bd = (r[1], r[2], r[3], vals.real)
    return (bt[0], bd[0], bt[1], bt[2], bt[3], bd[1], bd[2], bd[3])
kap = np.round(np.arange(-8.0, 8.0 + 1e-9, 0.0025), 6)
CROWS = []
for vn, (nm, K8) in variants.items():
    Mk = Ms.copy()
    bd = kd(K8)
    comk = np.linalg.norm(com(K8, Gs)); symm = np.allclose(K8, K8.T); anti = np.allclose(K8, -K8.T)
    res_t = np.full(len(kap), 9e9); res_d = np.full(len(kap), 9e9)
    for n_, k_ in enumerate(kap):
        b = best_residual(Mk + k_ * K8); res_t[n_] = b[0]; res_d[n_] = b[1]
    it = int(np.argmin(res_t)); idr = np.where(res_d < 1e-6)[0]
    # Dreier-Entartung: Gruppen zusammenhaengender kappa
    groups = []
    for j in idr:
        if groups and j - groups[-1][-1] <= 1: groups[-1].append(j)
        else: groups.append([j])
    dreier = [(round(float(kap[g_[len(g_)//2]]), 4), len(g_)) for g_ in groups]
    # Dreier-Entartung bei kappa != 0 (kappa=0: M|V mit Kern doppelt)
    print(f"\n--- K = {vn}: Kern<->Richtungen-Mischblock {bd:.1e}; K symmetrisch {symm}, antisymmetrisch {anti}; ||[K,G]|| auf S = {comk:.4f}; ||[M+kappa K, G]|| = |kappa| * {comk:.4f}")
    print(f"  Raster kappa in [-8,8], Schritt 0.0025: kleinstes Residuum zu (x,y,y,y) mit x = -3y: {res_t[it]:.3e} bei kappa = {kap[it]:+.4f}; Treffer (<1e-6): {int(np.sum(res_t<1e-6))}")
    b0 = best_residual(Mk); print(f"  kappa = 0 (reines M): beste Auswahl V = Kern + W: Eigenwerte {f(np.sort(b0[4])[::-1])}, Residuum {b0[0]:.3f}")
    # exakte Auswahl in Kern: Dreier-Entartung (x,y,y,y mit beliebigem x) bei kappa
    print(f"  Dreier-Entartung (drei Eigenwerte gleich, x beliebig) auf V = Kern + W: kappa-Gruppen {dreier[:8]}{' ...' if len(dreier) > 8 else ''}")
    ex = []
    for k_ in sorted(set(k for k, _ in dreier if abs(k) > 1e-9)):
        b = best_residual(Mk + k_ * K8)
        if b[1] < 1e-6:
            x, y = b[5], b[6]; lam = -(x + 3 * y) / 4
            ex.append((k_, np.sort(b[7])[::-1], x / y, lam))
    for k_, vals, q, lam in ex[:4]:
        print(f"    kappa = {k_:+.4f}: Eigenwerte auf V {f(vals)}, Verhaeltnis Einzel:Dreier = {q if q is None else round(q, 4)}, Verschiebung lambda (M + kappa K + lambda 1) fuer (3,-1,-1,-1)-Typ = {lam:+.4f}")
    CROWS.append((vn, float(res_t[it]), float(kap[it]), comk, bd, ex))
# Weiterer Bruecken-Fall: M + kappa K + lambda 1 (Verschiebung) fuer J_B: exakte Daten (kappa = +-1, lambda = -+... )
print("\nSonderfall J_B (natuerlich auf S) mit zusaetzlicher Verschiebung lambda (zweite freie Wahl): T = M + kappa J_B + lambda 1")
Tn = Ms + 1.0 * S(JB)
evals, evec = np.linalg.eigh(Tn)
print(f"  kappa = +1: Spektrum auf S {f(np.sort(evals)[::-1])} (Kern: 3/2 +- 1 = 5/2 (45 Grad), 1/2 (135 Grad); Ebenen: -1/2 +- 1 = 1/2, -3/2 je Ebene)")
# V = Kern + zwei Eigenvektoren zu 1/2 aus den Ebenen
w_, U_ = np.linalg.eigh(Tn)
sel = [i for i in range(8) if abs(w_[i] - 0.5) < 1e-9]
print(f"  Eigenraum zu 1/2: dim {len(sel)} (135 Grad-Kernzustand plus drei Ebenen-Vektoren)")
# bester V
d_pair_J = S(JB)[np.ix_(DI, DI)]
wd, Ud = np.linalg.eigh(d_pair_J); pos = Ud[:, wd > 0]       # J_B = +1 Vektoren in den Richtungen (3 St.)
V = np.column_stack([np.eye(8)[:, 0], np.eye(8)[:, 1]] + [np.concatenate([[0, 0], pos[:, j]]) for j in range(2)])
Pv = V @ V.T; lk = np.linalg.norm((np.eye(8) - Pv) @ Tn @ Pv)
ev = np.sort(np.linalg.eigvalsh(V.T @ Tn @ V))[::-1]
x, y = ev[0], ev[1]; lam = -(x + 3 * y) / 4
print(f"  V = Kern + zwei J_B=+1-Richtungsvektoren (Sonden d1,d2): invariant (Leck {lk:.1e}); Spektrum {f(ev)}; Dreier gleich (y={y:+.3f}), Einzel x={x:+.3f}, x/y={x/y:+.3f} (nicht -3); mit lambda = {lam:+.4f}: {f(ev+lam)} ~ (3,-1,-1,-1)/2: {np.allclose((ev+lam)/(ev[0]+lam), [1,-1/3,-1/3,-1/3])}")
pkern = np.zeros(8); pkern[0] = pkern[1] = 1 / np.sqrt(2)
w3v = np.linalg.eigh(V.T @ Tn @ V)[1][:, -1]
Wt = V @ w3v
print(f"  3-Vektor in Basis (d1', d2', e0, e8) (d' = J_B-Eigenrichtungen): Gewichte {f(np.array([ (V[:,k]@Wt)**2 for k in (2,3,0,1)]))}  -> Kernanteil {np.sum(Wt[KI]**2):.4f}, Sondengewicht 0: nicht gleich verteilt; 3-Vektor = 45 Grad-Zustand (e0+e8)/sqrt2.")
print(f"  ||[T, G]|| auf S = {np.linalg.norm(com(Tn, Gs)):.4f} (J_B antikommutiert mit G: J_B G J_B = -G, G-Invarianz gebrochen).")

# --- Brueckenrasten: allgemeine gleich verteilt Bedingung (Kern <-> Richtungen) und Operatorsuche
print("\n\n##### Operatorsuche: Polynome in G und Produkte bis Ordnung 2 aus {G, L8, R8, J_B, C, X_T} auf S #####")
lib = {"G": G, "L8": L8, "R8": R8, "J_B": JB, "C": C, "X_T": XT}
ops = {"G": G, "G^2": G @ G, "G^3": G @ G @ G, "L8": L8, "R8": R8, "J_B": JB, "C": C, "X_T": XT, "J_L": JL}
for a, b in itertools.product(lib, repeat=2): ops[f"{a}.{b}"] = lib[a] @ lib[b]
# Kandidaten fuer V: Kern + zwei Richtungsbasisvektoren (d1,d2) (15 Paare), Basis (d1,d2,e0,e8)
dbas = [2, 3, 4, 5, 6, 7]
pairs = list(itertools.combinations(dbas, 2))
J4m1 = np.ones((4, 4)) - np.eye(4)
signs = [np.diag(s) for s in itertools.product((1, -1), repeat=4)]
def target_resid(N):
    """kleinster relativer Abstand von N (4x4, symmetrisierter Teil) zu c D (J4-1) D + d*1 ueber Vorzeichen D und c,d; None, wenn |c| < 1e-9 (kein Beitrag der Nebendiagonale)."""
    Ns = 0.5 * (N + N.T); nn = np.linalg.norm(Ns)
    if nn < 1e-12: return None
    best = None
    for D in signs:
        T_ = D @ J4m1 @ D
        A = np.column_stack([T_.ravel(), np.eye(4).ravel()]); sol, *_ = np.linalg.lstsq(A, Ns.ravel(), rcond=None)
        if abs(sol[0]) < 1e-9: continue
        r = np.linalg.norm(A @ sol - Ns.ravel()) / nn
        best = r if best is None else min(best, r)
    return best
mixmax = 0.0; rows = []
for nm, T in ops.items():
    T8 = S(T); lk = leak(T); mix = kd(T8); mixmax = max(mixmax, mix)
    sym = np.allclose(T8, T8.T)
    bestr = None
    for (d1, d2) in pairs:
        N = T8[np.ix_([d1, d2, 0, 1], [d1, d2, 0, 1])]
        t_ = target_resid(N)
        if t_ is not None: bestr = t_ if bestr is None else min(bestr, t_)
    # Spektrum auf V = Kern + W (alle Auswahlen): Typ (3,-1,-1,-1) ohne/mit Verschiebung
    hit_typ = False; hit_dreier = False; rr = None
    for vals in selections(T8):
        if np.abs(vals.imag).max() > 1e-9: continue
        r = tag(vals.real); rr = r[0] if rr is None else min(rr, r[0])
        if r[0] < 1e-6: hit_typ = True
        if r[1] < 1e-6 and abs(r[2] - r[3]) > 1e-9 and abs(r[3]) > 1e-9: hit_dreier = True
    rows.append((nm, lk, mix, sym, bestr, rr, hit_typ, hit_dreier))
print(f"{'Operator':9s} | Leck aus S | Kern<->Richtungen | symm. | min. rel. Abst. zu c(J4-1)+d1 auf (d1,d2,e0,e8) | Spektr. (x,y,y,y), x=-3y auf V=Kern+W: Resid. / Treffer | Dreier-Entartung (y!=0)")
for nm, lk, mix, sym, bestr, rr, ht, hd in rows:
    bs_ = "   (kein c!=0)" if bestr is None else f"{bestr:8.4f}"
    rs_ = "komplex (kein reelles Spektrum)" if rr is None else f"{rr:8.4f} / {str(ht):5s}"
    print(f"{nm:9s} | {lk:9.1e} | {mix:16.1e} | {str(sym):5s} | {bs_} | {rs_} | {hd}")
print(f"\nGroesster Kern<->Richtungen-Block aller {len(ops)} Operatoren: {mixmax:.1e}.  Alle erhalten den Kern (und die Richtungen): jeder erzeugte Operator, jede Linearkombination und jede Verschiebung ist blockdiagonal bezueglich Kern + Richtungen.")
print("Folge (analytisch): V = Kern + W (da e0, e8 in V), T|V = T|Kern + T|W blockdiagonal; die Kern-Richtungs-Eintraege der Vier-Moden-Matrix g(J4-1) in der Basis (d1,d2,e0,e8) (vier gleiche Eintraege g) sind 0.  Der einfache Eigenwert x des (3,-1,-1,-1)-Typs hat einen Eigenvektor ganz im Kern oder ganz in W; nie mit Gewicht 1/2 auf den Sonden.")
print(f"  kleinster relativer Abstand ueber alle Operatoren und (d1,d2)-Paare zu c(J4-1)+d1 (mit beliebigen Vorzeichen-Basiswahlen): {min(r[4] for r in rows if r[4] is not None):.4f}; Operatoren mit Abstand < 1e-6 (und c != 0): {[r[0] for r in rows if r[4] is not None and r[4] < 1e-6]}; Operatoren ohne Nebendiagonale c != 0 oder antisymmetrisch (kein Beitrag): {[r[0] for r in rows if r[4] is None]}")
print(f"  Operatoren mit exaktem (3,-1,-1,-1)-Typ auf einem V = Kern + W (ohne Verschiebung): {[r[0] for r in rows if r[6]]}")
print(f"  Operatoren mit Dreier-Entartung auf V = Kern + W (mit Verschiebung lambda auf den Typ bringbar): {[r[0] for r in rows if r[7]]}")

# =============================================================================== D
print("\n\n##### TEIL D: Tabelle Lesart/Bruecke x (e0,e8 beide drin? | Spektrum | 3-Vektor gleich verteilt? | G-invariant? | Zusatzwahl) #####")
def row(a, b, c, d, e, g): print(f"| {a} | {b} | {c} | {d} | {e} | {g} |")
print("| Lesart / Bruecke | e0, e8 beide im 4-dim Raum | Spektrum auf dem 4-dim Raum | 3-Vektor gleich verteilt auf (d1,d2,e0,e8) | G-invariant | Zusatzwahl |")
print("|---|---|---|---|---|---|")
row("(I) Omega = g(J4-1), Moden (A,B,e0,e8)", "ja (als Moden)", "(3,-1,-1,-1) g", "ja, (1,1,1,1)/2", "G kommt nicht vor (offen)", "Psi_perp = Kern, J_B als innerer Block, w ~ (1,1), |w| = g, Diagonalen A,B = 0 (H395; Betraege gesetzt)")
row("(II) M = L8 G auf S, V = Kern + 2 Gen.", "ja", "(3/2,3/2,-1/2,-1/2) ~ (3,3,-1,-1)", "nein (3-Raum = Kern, Sondengewicht 0)", "ja: [M,G]=0; V nicht G-invariant fuer a=1", "keine")
row("(II) M, V mit (3,-1,-1,-1): a=1", "nein (nur eine Kernrichtung u)", "(3/2,-1/2,-1/2,-1/2) ~ (3,-1,-1,-1)", "nein (3-Vektor = u, Gewichte (0,0,1/2,1/2) bei u=45 Grad)", "Operator ja, V nein", "Wahl der Kernrichtung u (Kreis) und von 3 Richtungen")
row("(II) mit Hadamard-Basiswechsel (u,g1,g2,g3) -> (A,B,e0',e8')", "nein (Kernanteil je Mode 1/4)", "(3,-1,-1,-1) g", "ja (per Konstruktion)", "Operator ja, V nein", "Hadamard-Basis (Moden aus Kernrichtung und 3 Generationen gemischt), u, Gen.-Richtungen")
for vn, rmin, kmin, comk, bd, ex in CROWS:
    nm = vn
    spec_txt = f"Residuum zu (x,y,y,y),x=-3y: {rmin:.2e} bei kappa={kmin:+.3f}" + ("; Dreier-Entartung bei kappa=" + ", ".join(f"{k:+.3f}" for k, *_ in ex[:2]) + " (x/y = " + ", ".join(str(round(q,3)) for _,_,q,_ in ex[:2]) + ")" if ex else "")
    gin = "ja" if comk < 1e-9 else f"nein (||[K,G]|| = {comk:.3f})"
    row(f"M + kappa {nm}", "ja (V = Kern + W)", spec_txt, "nein (Kern-Richtungs-Block 0, 3-Vektor in Kern oder in W)", gin, "kappa " + ("frei, nirgends fest im Bestand" if True else ""))
row("M + J_B - 1 (kappa = 1, lambda = -1)", "ja", "(3/2,-1/2,-1/2,-1/2) ~ (3,-1,-1,-1)", "nein (3-Vektor = Kern-45 Grad-Zustand, Sondengewicht 0)", "nein (J_B antikommutiert mit G)", "kappa = 1 UND Verschiebung lambda = -1 gesetzt; Sonden = J_B=+1-Richtungen")
row("Bibliothek G, G^2, G^3 und 36 Produkte aus {G,L8,R8,J_B,C,X_T}", "ja (V = Kern + W)", "siehe Operatorsuche", "nein, nie (Kern-Richtungs-Block 0)", "je nach Operator", "—")
