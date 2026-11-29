"""k487 (Test H270): OP2 ohne Riemann. Dirac-Hamiltonian der Kopien-Feldgleichung (H237) und Involution J = -L(e8)R(e8);
Kompression D_- = A H A auf den J-antisymmetrischen Sektor.
Vorab: Vorab_H270_OP2_Dirac_nativ.md (Commit f1763ae). Sedenionen per Cayley-Dickson (eigenstaendig, wie k484).
Aufruf aus diesem Ordner: python3 k487_test_h270.py > k487_out.txt
"""
import numpy as np
from scipy.linalg import expm

def conj(x):
    y = -x.copy(); y[0] = x[0]; return y
def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])

E = np.eye(16)
def Lm(a): return np.array([mul(a, E[j]) for j in range(16)]).T
def Rm(a): return np.array([mul(E[j], a) for j in range(16)]).T
def u(th, q): return np.concatenate([np.cos(th) * q, np.sin(th) * q])
oct_e = [np.eye(8)[i] for i in range(1, 8)]
L8, R8 = Lm(E[8]), Rm(E[8])
G = -0.5 * L8 - R8
S = lambda th: expm(th * G)
def Gammas(th): return [Lm(u(th, q)) for q in oct_e] + [L8]
rng = np.random.default_rng(487)

print("=" * 100); print("H270 (k487)  OP2 ohne Riemann: Dirac-Hamiltonian der Kopien-Feldgleichung, J = -L(e8)R(e8), D_- = A H A"); print("=" * 100)

# P0
print("\nP0 (nicht blind): Clifford und Antisymmetrie der Gamma_mu")
for th in (0.0, 0.37, 2 * np.pi / 3):
    Gs = Gammas(th)
    cl = max(np.abs(Gs[m] @ Gs[n] + Gs[n] @ Gs[m] + 2 * (m == n) * np.eye(16)).max() for m in range(8) for n in range(8))
    an = max(np.abs(g + g.T).max() for g in Gs)
    print(f"  theta = {th:.4f}: max |{{G_m,G_n}} + 2 delta| = {cl:.1e};  max |G + G^T| = {an:.1e}")
k = rng.normal(size=8); H = sum(k[m] * 1j * Gammas(0.37)[m] for m in range(8))
print(f"  H hermitesch: {np.abs(H - H.conj().T).max():.1e};  H^2 - |k|^2: {np.abs(H @ H - (k @ k) * np.eye(16)).max():.1e}")

# P1, P2
J = -L8 @ R8
print("\nP1/P2 (nicht blind): J = -L(e8)R(e8)")
print(f"  J^2 - 1: {np.abs(J @ J - np.eye(16)).max():.1e};  [L8,R8]: {np.abs(L8 @ R8 - R8 @ L8).max():.1e}")
print(f"  J diagonal? Abweichung {np.abs(J - np.diag(np.diag(J))).max():.1e};  diag(J) = {np.round(np.diag(J)).astype(int).tolist()}")
print(f"  [J,G] = {np.abs(J @ G - G @ J).max():.1e};  [J,S(0.9)] = {np.abs(J @ S(0.9) - S(0.9) @ J).max():.1e};  [J,L8] = {np.abs(J @ L8 - L8 @ J).max():.1e}")
C = 0.5 * (np.eye(16) + J); A = 0.5 * (np.eye(16) - J)
print(f"  Rang C = {np.linalg.matrix_rank(C)}, Rang A = {np.linalg.matrix_rank(A)}")

# P3
print("\nP3: J-gerader und J-ungerader Teil der Gamma_mu")
for th in (0.0, 0.37):
    odd_tot = tot = 0.0; parts = []
    for g in Gammas(th):
        go = C @ g @ A + A @ g @ C
        odd_tot += np.sum(go ** 2); tot += np.sum(g ** 2); parts.append(np.sum(go ** 2) / np.sum(g ** 2))
    print(f"  theta = {th:.2f}: Anteil ungerade je Gamma = {np.round(parts, 6).tolist()};  gesamt = {odd_tot / tot:.6f} (Vorhersage 7/32 = {7 / 32:.6f})")
Hk = sum(k[m] * 1j * Gammas(0.37)[m] for m in range(8))
print(f"  [J, H(k)] fuer Zufalls-k: {np.abs(J @ Hk - Hk @ J).max():.3f}  (ungleich 0 -> Einschraenkung von L0 nicht moeglich)")

# P4
print("\nP4: Kompression D_- = A H A auf H_- (Basis: 14 Richtungen)")
idx = [j for j in range(16) if j not in (0, 8)]
worst = dict(herm=0, sq=0, rank=set(), spec=0, zweier=0)
for trial in range(400):
    th = rng.uniform(0, 2 * np.pi); kk = rng.normal(size=8)
    if trial % 4 == 1: kk[7] = 0.0           # rein raeumlich ohne e8-Anteil
    if trial % 4 == 2: kk[:7] = 0.0           # nur e8
    Hk = sum(kk[m] * 1j * Gammas(th)[m] for m in range(8))
    Dm = (A @ Hk @ A)[np.ix_(idx, idx)]
    K = (A @ Hk @ C @ Hk @ A)[np.ix_(idx, idx)]
    worst['herm'] = max(worst['herm'], np.abs(Dm - Dm.conj().T).max())
    worst['sq'] = max(worst['sq'], np.abs(Dm @ Dm - (kk @ kk) * np.eye(14) + K).max())
    if np.linalg.norm(kk[:7]) > 1e-9: worst['rank'].add(np.linalg.matrix_rank(K, tol=1e-9))
    ev = np.sort(np.linalg.eigvalsh(Dm)); kn = np.sqrt(kk @ kk); k8 = abs(kk[7])
    pred = np.sort(np.concatenate([[kn] * 6, [-kn] * 6, [k8, -k8]]))
    worst['spec'] = max(worst['spec'], np.abs(ev - pred).max())
    if np.linalg.norm(kk[:7]) > 1e-9:
        khat = np.concatenate([[0], kk[:7]]) / np.linalg.norm(kk[:7])
        P2 = np.array([u(th, khat), u(th + np.pi / 2, khat)])[:, idx]
        w, V = np.linalg.eigh(Dm)
        sel = np.argsort(np.abs(np.abs(w) - k8))[:2] if abs(k8 - kn) > 1e-6 else []
        if len(sel):
            Vs = V[:, sel]; proj = P2.T @ P2
            worst['zweier'] = max(worst['zweier'], np.abs(proj @ Vs - Vs).max())
print(f"  max |D_- - D_-^dagger| = {worst['herm']:.1e}")
print(f"  max |D_-^2 - |k|^2 A + K| = {worst['sq']:.1e}")
print(f"  Rang K bei Richtungsanteil != 0: {sorted(worst['rank'])}  (Vorhersage {{2}})")
print(f"  max Abweichung Spektrum von (+-|k| je 6, +-|k8|) = {worst['spec']:.1e}")
print(f"  Zweier-Moden in span{{u_th(khat), u_th+pi/2(khat)}}: max Rest {worst['zweier']:.1e}")
th1, th2 = 0.3, 1.7; kk = rng.normal(size=8)
D1 = A @ sum(kk[m] * 1j * Gammas(th1)[m] for m in range(8)) @ A
D2 = A @ sum(kk[m] * 1j * Gammas(th2)[m] for m in range(8)) @ A
Sd = S(th2 - th1)
print(f"  theta-Unabhaengigkeit: |D_-(th2) - S D_-(th1) S^T| = {np.abs(D2 - Sd @ D1 @ Sd.T).max():.1e}")

# P5
print("\nP5 (nicht blind): Ladungen auf dem Kopien-Kreis und Kandidatenzahlen")
evG = np.linalg.eigvals(G)
GA = (A @ G @ A)[np.ix_(idx, idx)]; GC = (C @ G @ C)[np.ix_([0, 8], [0, 8])]
print(f"  |Ladung| auf H_-: {sorted(set(np.round(np.abs(np.linalg.eigvals(GA).imag), 6)))};  auf dem Kern: {sorted(set(np.round(np.abs(np.linalg.eigvals(GC).imag), 6)))}")
print(f"  S(2pi) auf H_-: {np.round(np.diag(S(2*np.pi))[idx[:3]], 6).tolist()}...  -> Moden e^{{i(n+1/2)theta}}, Versatz 1/2")
beta = 0.5494056410
cands = {"1/2": .5, "3/2": 1.5, "1/3": 1/3, "1/7": 1/7, "6/7": 6/7, "1/8": 1/8, "7/8": 7/8, "3/4": .75, "7/32": 7/32, "25/32": 25/32}
hits = []
for nm, v in cands.items():
    for lab, val in ((nm, v), (f"sqrt({nm})", np.sqrt(v))):
        rel = abs(val - beta) / beta
        if rel < 0.01: hits.append((lab, val, rel))
best = min(((lab, val, abs(val - beta) / beta) for nm, v in cands.items() for lab, val in ((nm, v), (f"sqrt({nm})", np.sqrt(v)))), key=lambda t: t[2])
print(f"  Treffer innerhalb 1 % von beta_sym = {beta}: {hits if hits else 'keine'};  naechster: {best[0]} = {best[1]:.6f} ({100*best[2]:.2f} %)")
print(f"  beta_sym - 1/2 = {beta - 0.5:.7f}")

print("\nUrteil nach Vorab: siehe Ergebnis-Notiz")
print("Ende k487.")
