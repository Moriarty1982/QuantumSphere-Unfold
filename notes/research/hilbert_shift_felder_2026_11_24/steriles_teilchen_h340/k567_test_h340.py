# k567 (H340): steriles Teilchen ohne Ladungen -- Platz im Bestand, Kopplung an die Kopien-Neutrinos, Seesaw-Rang
# Aufruf: python3 k567_test_h340.py > k567_out.txt   (Vorab: Vorab_H340_Steriles_Teilchen.md). Konventionen wie k323/k324.
import numpy as np
np.set_printoptions(precision=4, suppress=True)
rng = np.random.default_rng(567)
def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])
N = 16; E = np.eye(N)
C = np.array([[mul(E[i], E[j]) for j in range(N)] for i in range(N)])
Lm = lambda x: np.einsum('i,ijk->kj', x, C)
Rm = lambda x: np.einsum('j,ijk->ki', x, C)
def derivations(Ct):
    n = Ct.shape[0]; M = []
    for idx in range(n * n):
        D = np.zeros(n * n); D[idx] = 1; D = D.reshape(n, n); cols = []
        for i in range(n):
            for j in range(n):
                cols.append(D @ Ct[i, j] - np.einsum('p,pk->k', D[:, i], Ct[:, j]) - np.einsum('p,pk->k', D[:, j], Ct[i, :]))
        M.append(np.concatenate(cols))
    u, s, vt = np.linalg.svd(np.array(M).T)
    return [v.reshape(n, n) for v in vt[np.sum(s > 1e-9):]]
C8 = np.array([[mul(np.eye(8)[i], np.eye(8)[j]) for j in range(8)] for i in range(8)])
G2 = [np.kron(np.eye(2), D) for D in derivations(C8)]
def emb(a, f): x = np.zeros(N); x[1:8] = f[0] * a; x[9:16] = f[1] * a; return x
F = [np.array([np.cos(t), np.sin(t)]) for t in (0, 2 * np.pi / 3, 4 * np.pi / 3)]
e7 = np.zeros(7); e7[6] = 1; U = [emb(e7, f) for f in F]
B = [np.array([E[0]] + [emb(np.eye(7)[i], f) for i in range(7)]) for f in F]     # Kopie C_k (8 x 16)
Q = [0.5 * np.eye(N) - 1j / 6 * Lm(u) - 1j / 3 * Rm(u) for u in U]
c, s = np.cos(2 * np.pi / 3), np.sin(2 * np.pi / 3); psi = np.eye(N)
for i in range(1, 8): psi[i, i] = c; psi[i + 8, i + 8] = c; psi[i, i + 8] = -s; psi[i + 8, i] = s
GV = np.array([g.ravel() for g in G2]); M = np.array([g @ U[0] for g in G2]).T
_, sv, vt = np.linalg.svd(M); Sg = [(v @ GV).reshape(N, N) for v in vt[np.sum(sv > 1e-9):]]
Gm = -0.5 * Lm(E[8]) - Rm(E[8])
def null(A, tol=1e-9):
    u_, s_, vh = np.linalg.svd(A); r = np.sum(s_ > tol); return vh[r:].conj().T
def lab(v):
    v = np.asarray(v); k = np.argsort(-np.abs(v))[:4]
    return " ".join(f"{v[i].real:+.3f}{v[i].imag:+.3f}i*e{i}" for i in k if abs(v[i]) > 1e-9)

print("=" * 100); print("H340 (k567)  Steriles Teilchen ohne Ladungen"); print("=" * 100)
print(f"Kontrolle: dim su(3) = {len(Sg)};  psi Automorphismus: {max(np.abs(psi @ mul(x, y) - mul(psi @ x, psi @ y)).max() for x, y in zip(rng.normal(size=(5,16)), rng.normal(size=(5,16)))):.1e}")
for k in range(3):
    ev = np.round(np.linalg.eigvals(B[k] @ Q[k] @ B[k].T).real, 6)
    print(f"  Spektrum Q_{k} auf C_{k}: {sorted(ev)}")

print("\nT1 (a) gemeinsame Farbsinguletts in C x S (Kern aller su(3)-Erzeuger)")
S1 = null(np.vstack(Sg))
print(f"  Dimension: {S1.shape[1]};  Basisvektoren: e{[int(i) for i in np.where(np.abs(S1).sum(1) > 1e-9)[0]]}")
P_sing = S1 @ S1.conj().T
Csp = np.vstack(B)                       # 24 x 16, Zeilen = Kopienvektoren
r_cop = np.linalg.matrix_rank(Csp, 1e-9); print(f"  dim span(C0 + C120 + C240) = {r_cop}")
cop_sing = null(np.vstack([Sg[i] for i in range(len(Sg))] + [null(Csp).T]))   # Singuletts innerhalb des Kopienspanns
Pc = Csp.T @ np.linalg.pinv(Csp.T)        # Projektor auf den Kopienspann
rest = null(np.vstack(Sg + [Pc]))          # Singuletts senkrecht zum Kopienspann
print(f"  Singuletts im Kopienspann: Dimension {np.linalg.matrix_rank(P_sing @ Pc @ P_sing, 1e-9)};  Singuletts senkrecht dazu: Dimension {rest.shape[1]}: {[lab(rest[:, j]) for j in range(rest.shape[1])]}")
print(f"  psi auf e8: |psi e8 - e8| = {np.linalg.norm(psi @ E[8] - E[8]):.1e};  psi auf e0: {np.linalg.norm(psi @ E[0] - E[0]):.1e}")

print("\nT1 (b) gemeinsamer Kern ker Q0 ∩ ker Q1 ∩ ker Q2 in C x S")
K3 = null(np.vstack(Q)); print(f"  Dimension: {K3.shape[1]}")
for j in range(K3.shape[1]): print(f"    {lab(K3[:, j])}")
KS = null(np.vstack(Q + [np.eye(N) - P_sing])); print(f"  davon im Farbsingulett: Dimension {KS.shape[1]}")
for k in range(3):
    print(f"  Q_{k} e8 = {lab(Q[k] @ E[8])};  <e8|Q_{k}|e8> = {(E[8] @ Q[k] @ E[8]):.4f};  Q_{k} auf span(e0,e8) bleibt drin: {np.linalg.norm((np.eye(N) - np.outer(E[0],E[0]) - np.outer(E[8],E[8])) @ Q[k] @ np.column_stack([E[0], E[8]])):.3f} (Leck)")
# Q_k eingeschraenkt auf den Singulettraum: Eigenwerte
for k in range(3):
    Qs = S1.conj().T @ Q[k] @ S1; ev = np.linalg.eigvals(Qs)
    print(f"  Q_{k} auf den 4 Singuletts: Eigenwerte {np.round(sorted(ev, key=lambda z: z.real), 6)};  Leck aus dem Singulettraum {np.linalg.norm((np.eye(N) - P_sing) @ Q[k] @ S1):.1e}")

print("\nT1 (c) Kopien-Neutrinos nu_k (Q_k = 0 auf C_k x C)")
nus = []
for k in range(3):
    Qk = B[k] @ Q[k] @ B[k].T; w, V = np.linalg.eig(Qk); j = np.argmin(np.abs(w)); nu = B[k].T @ V[:, j]; nu /= np.linalg.norm(nu)
    nus.append(nu); print(f"  nu_{k} = {lab(nu)}  (Q_{k} nu_{k} = {np.linalg.norm(Q[k] @ nu):.1e})")
G3 = np.array([[abs(np.vdot(a, b)) for b in nus] for a in nus]); print(f"  |<nu_a|nu_b>| = {np.round(G3, 4).tolist()}")
print(f"  e8 senkrecht auf allen nu_k: {[round(abs(np.vdot(n, E[8])), 6) for n in nus]}")

print("\nT1 (d) Ladung des kopienfremden Singuletts e8 unter allen Q_k")
for k in range(3):
    print(f"  Q_{k}: Anteil von Q_k e8 an e8: {abs(np.vdot(E[8], Q[k] @ E[8])):.4f};  |Q_k e8| = {np.linalg.norm(Q[k] @ E[8]):.4f}")
# im Kokern-Bild: (gestauchte) Ladung P Q P mit P = Projektor auf e8
print(f"  e8 ist Eigenvektor eines Q_k: {[bool(np.linalg.norm(Q[k] @ E[8] - np.vdot(E[8], Q[k] @ E[8]) * E[8]) < 1e-9) for k in range(3)]}")

print("\nT2 Kopplung an die Kopien-Neutrinos")
OPS = {"G": Gm, "L(e8)": Lm(E[8]), "R(e8)": Rm(E[8]), "psi": psi}
cands = {"e8": E[8].astype(complex)}
for j in range(KS.shape[1]): cands[f"K{j}"] = KS[:, j]
for nm, sv_ in cands.items():
    for on, O in OPS.items():
        print(f"  s = {nm:3s}, O = {on:6s}: |<nu_k|O|s>| = {[round(abs(np.vdot(n, O @ sv_)), 6) for n in nus]}")
    Gs = Gm @ sv_; lam = np.vdot(sv_, Gs) / np.vdot(sv_, sv_)
    print(f"  s = {nm}: G s = {lab(Gs)};  Eigenvektor von G: {np.linalg.norm(Gs - lam * sv_) < 1e-9}")
print(f"  G auf span(e0, e8): G e0 = {lab(Gm @ E[0])};  G e8 = {lab(Gm @ E[8])};  G^2 auf e0: {lab(Gm @ Gm @ E[0])}")

print("\nT3 Seesaw-Rang: ein Singulett (m_D 3x1), leichte Matrix m = -m_D m_D^T / M")
ranks = []
for _ in range(1000):
    mD = rng.normal(size=(3, 1)) + 1j * rng.normal(size=(3, 1)); m = -mD @ mD.T
    sv_ = np.linalg.svd(m, compute_uv=False); ranks.append(int(np.sum(sv_ > 1e-12 * sv_[0])))
print(f"  Rang der leichten Matrix: {dict(zip(*np.unique(ranks, return_counts=True)))}  (1000 Zufallsfaelle)")
for n_s in (1, 2, 3):
    rr = []
    for _ in range(300):
        mD = rng.normal(size=(3, n_s)) + 1j * rng.normal(size=(3, n_s)); MR = np.diag(rng.uniform(1, 3, n_s))
        m = -mD @ np.linalg.inv(MR) @ mD.T; sv_ = np.linalg.svd(m, compute_uv=False); rr.append(int(np.sum(sv_ > 1e-12 * sv_[0])))
    print(f"  {n_s} Singulett(e): maximaler Rang {max(rr)}, nichtverschwindende leichte Massen hoechstens {max(rr)}")
m1, m2, m3 = 0.379, 8.808, 50.11
print(f"  H227: m1, m2, m3 = {m1}, {m2}, {m3} meV, alle ungleich null -> braucht Rang 3")
print(f"  Ein Singulett mit Seesaw: zwei leichte Massen exakt null; Sigma = m3 allein; normale Ordnung verlangt m2 >= sqrt(dm21^2) = 8,6 meV -> unvertraeglich")

print("\nT4 Fenster fuer ein steriles Neutrino (Bericht, Literaturwerte aus dem Gedaechtnis)")
rows = [("voll thermalisiert, leicht (< 1 eV)", "N_eff ~ 4,04 gegen 2,99 +- 0,17: 6,2 sigma"),
        ("Kurzbasis, m_s ~ 1 eV, |U_e4|^2 ~ 0,01", "Sigma m > 1000 meV gegen < 64,2 meV, falls thermalisiert; Verschwinden-Messungen in Spannung"),
        ("keV, Dodelson-Widrow als ganze DM", "durch Roentgen- und Lyman-alpha-Grenzen ausgeschlossen"),
        ("7,1 keV, sin^2 2theta ~ 1e-11..1e-10 (3,5-keV-Linie)", "umstritten; nur mit anderer Produktion als DM"),
        ("schwer (GeV bis 1e15 GeV), Seesaw", "unbeschraenkt durch Kosmologie bei kleiner Mischung; Rang-Argument T3 verlangt >= 3 Singuletts fuer H227")]
for a, b in rows: print(f"  {a:55s} -> {b}")
print("\nEnde k567")
