"""H600 (k873): Steht die antilineare Paarkopplung der Stelle im Bestand? Vorab: Vorab_H600_Paarkopplung_im_Bestand.md (Commit 39b0ce04).
Aufruf: python3 k873_test_h600.py > k873_out.txt.  Aufbau wie k872 (H599): Z2 = D_theta mit aeusserem i, Paar F_k, F_{-k} realifiziert."""
import numpy as np
from scipy.linalg import null_space
nrm = np.linalg.norm; N = 16; rng = np.random.default_rng(873); Id = np.eye(N)
PASS = [0, 0]
def chk(lab, ok, info=""):
    PASS[0 if ok else 1] += 1; print(("PASS " if ok else "FAIL ") + lab + (" | " + info if info else ""))
def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])
E = np.eye(N)
LB = [np.array([mul(E[i], E[k]) for k in range(N)]).T for i in range(N)]
RB = [np.array([mul(E[k], E[i]) for k in range(N)]).T for i in range(N)]
L8, R8 = LB[8], RB[8]; C16 = np.diag([1.0] * 8 + [-1.0] * 8)
JB = L8 @ C16; I = R8; G = -0.5 * L8 - R8
def units(t): return [np.cos(t) * LB[i] + np.sin(t) * LB[i + 8] for i in range(1, 8)] + [L8]
maxre = lambda A: np.max(np.linalg.eigvals(A).real)
def realS(H): return np.block([[H.real, -H.imag], [H.imag, H.real]])
Om1 = np.block([[np.zeros((N, N)), Id], [-Id, np.zeros((N, N))]]); Om = np.kron(np.eye(2), Om1); Jc = -Om
def S0(t, k):
    K = sum(k[j] * units(t)[j] for j in range(8)); Z = np.zeros((2 * N, 2 * N))
    return np.block([[realS(1j * K), Z], [Z, realS(-1j * K)]])
def Vanti(M, g):
    V = np.zeros((4 * N, 4 * N)); a1, b1, a2, b2 = [slice(i * N, (i + 1) * N) for i in range(4)]
    V[a2, a1] = g * M; V[a1, a2] = g * M.T; V[b2, b1] = -g * M; V[b1, b2] = -g * M.T; return V
def cplx(x): return x[:N] + 1j * x[N:2 * N], x[2 * N:3 * N] + 1j * x[3 * N:]
def thr(Af, glo=0.0, ghi=10.0):
    if maxre(Af(ghi)) < 1e-7: return np.inf
    for _ in range(60):
        gm = (glo + ghi) / 2
        if maxre(Af(gm)) > 1e-7: ghi = gm
        else: glo = gm
    return ghi

# ---------------------------------------------------------------- Teil a
print("=" * 90); print("Teil a: Strafe auf den Kompensator-Kanal P = lam ||F - J_B conj(F)||^2 in Z2"); print("=" * 90)
chk("J_B reell, symmetrisch, orthogonal, J_B^2 = 1 (antilineare Involution J_B K)",
    nrm(JB - JB.T) < 1e-12 and nrm(JB @ JB - Id) < 1e-12)
# Strafe als Quadratform auf x = (a1,b1,a2,b2): (J_B K F)_k = J_B conj(F_{-k}), (J_B K F)_{-k} = J_B conj(F_k)
def penalty_matrix(lam):
    # lineare (reelle) Abbildung x -> Residuum r = (F_k - J_B conj F_{-k}, F_{-k} - J_B conj F_k), realifiziert
    Z = np.zeros((N, N)); Rm = np.block([[Id, Z, -JB, Z], [Z, Id, Z, JB], [-JB, Z, Id, Z], [Z, JB, Z, Id]])
    return lam * Rm.T @ Rm
P1 = penalty_matrix(1.0)
Dec = 2.0 * np.eye(4 * N) + Vanti(JB, -2.0)
chk("a: P_lam = 2 lam |F|^2 + Vanti(J_B, g = -2 lam) exakt (mu = 2 lam, |g| = 2 lam = mu)", nrm(P1 - Dec) < 1e-12, "Abw %.1e" % nrm(P1 - Dec))
chk("a: Paarteil der Strafe antivertauscht mit i (antilinear), Verstimmungsteil vertauscht (linear)",
    nrm(Vanti(JB, 1) @ Jc + Jc @ Vanti(JB, 1)) < 1e-12 and nrm(2 * np.eye(4 * N) @ Jc - Jc @ (2 * np.eye(4 * N))) < 1e-12)
ev = np.linalg.eigvalsh(P1); print("   Eigenwerte der Strafe (lam = 1):", sorted(set(np.round(ev, 8))), "Vielfachheiten", [int(np.sum(np.isclose(ev, v))) for v in sorted(set(np.round(ev, 8)))])
chk("a: Strafe positiv semidefinit mit Kern Dimension 32 (Felder mit F = J_B conj F)", np.min(ev) > -1e-12 and int(np.sum(ev < 1e-9)) == 32)

# ---------------------------------------------------------------- Teil b
print("\n" + "=" * 90); print("Teil b: Z2-Paar + Strafe, Stabilitaet und Jordan-Struktur"); print("=" * 90)
def jordan_info(A, tol=1e-6):
    ev = np.linalg.eigvals(A); out = []
    for w in sorted(set(np.round(ev.imag, 5))):
        if w <= 0: continue
        alg = int(np.sum(np.abs(ev - 1j * w) < 1e-4))
        geo = null_space(A - 1j * w * np.eye(A.shape[0]), rcond=1e-7).shape[1]
        out.append((w, alg, geo))
    return out
res = {}
for t in (0.0,):
    allok = True; jall = True; worst = 0
    for lam in (0.05, 0.2, 0.5, 1.0, 3.0):
        for _ in range(40):
            k = rng.normal(size=8); k /= nrm(k)
            A = Om @ (S0(t, k) + penalty_matrix(lam)); r = maxre(A); worst = max(worst, r)
            ji = jordan_info(A); hasJ = any(a > g for (_, a, g) in ji)
            allok &= r <= 1e-7; jall &= hasJ
    chk("b: theta = 0, lam in {0.05,0.2,0.5,1,3}, 40 Richtungen: max Re <= 1e-7 (Stelle stabil)", allok, "max Re %.1e" % worst)
    chk("b: theta = 0: in allen 200 Faellen Jordan-Block (algebraische > geometrische Vielfachheit)", jall)
k = rng.normal(size=8); k /= nrm(k)
for lam in (0.2, 1.0):
    A = Om @ (S0(0.0, k) + penalty_matrix(lam)); print("   theta=0, lam=%.1f, eine Richtung: (Frequenz, alg, geo) =" % lam, jordan_info(A))
# Gegenprobe: Verhaeltnis gestoert (mu = 2 lam, g = -2 lam (1+delta))
for d in (-0.05, 0.05):
    A = Om @ (S0(0.0, k) + 2 * np.eye(4 * N) * 0.5 + Vanti(JB, -1.0 * (1 + d))); print("   Kontrolle lam = 0.5, |g| = mu (1%+.2f): max Re = %.2e" % (d, maxre(A)))
# theta != 0
for t in (np.pi / 6, np.pi / 4, np.pi / 2):
    rates = []
    for _ in range(40):
        kk = rng.normal(size=8); kk /= nrm(kk); rates.append(maxre(Om @ (S0(t, kk) + penalty_matrix(0.5))))
    rates = np.array(rates); res[t] = rates
    print("   theta = %.4f, lam = 0.5: max Re ueber 40 Richtungen  max %.4e  median %.4e  Anteil instabil %.2f" % (t, rates.max(), np.median(rates), np.mean(rates > 1e-7)))
# mitgedrehte Fassung J_B(theta) = S(theta) J_B S(theta)^T mit S(theta) = e^{theta G}?  (H597: mitgedrehte Fassung)
import scipy.linalg as sl
for t in (np.pi / 6, np.pi / 4):
    U = sl.expm(t * G); JBt = U @ JB @ U.T
    def pen_t(lam):
        Z = np.zeros((N, N)); Rm = np.block([[Id, Z, -JBt, Z], [Z, Id, Z, JBt], [-JBt, Z, Id, Z], [Z, JBt, Z, Id]]); return lam * Rm.T @ Rm
    rates = [maxre(Om @ (S0(t, kk / nrm(kk)) + pen_t(0.5))) for kk in rng.normal(size=(40, 8))]
    print("   theta = %.4f, mitgedrehtes J_B(theta) = e^{theta G} J_B e^{-theta G}: max Re ueber 40 Richtungen %.2e" % (t, max(rates)))

# ---------------------------------------------------------------- Teil d
print("\n" + "=" * 90); print("Teil d: HC-Schritt H345, Psi = (1 - eps i I) F, als Abbildung auf dem komplexen Z2-Feld"); print("=" * 90)
for eps in (0.3, 0.7):
    Hm = Id - eps * 1j * I; Rh = realS(Hm)
    J1 = -Om1; anti = 0.5 * (Rh + J1 @ Rh @ J1)   # antilinearer Anteil: (R + J R J)/2 (R J = -J R)
    lin = 0.5 * (Rh - J1 @ Rh @ J1)
    print("   eps = %.1f: |antilinearer Anteil| = %.2e, |linearer Anteil| = %.3f" % (eps, nrm(anti), nrm(lin)))
chk("d (Erwartung): HC-Schritt ist auf dem komplexen Feld C-linear (antilinearer Anteil 0) -> keine Paarkopplung in Z2",
    all(nrm(0.5 * (realS(Id - e * 1j * I) + (-Om1) @ realS(Id - e * 1j * I) @ (-Om1))) < 1e-12 for e in (0.3, 0.7)))
# auf reellem Eingang: Aufteilung nach Eigenraeumen von iI (+-1): Psi = (1-eps) P+ F + (1+eps) P- F, P+ F = conj(P- F)
eps = 0.4; F0 = rng.normal(size=N); w, U = np.linalg.eig(1j * I); Pp = U[:, w.real > 0] @ np.linalg.pinv(U[:, w.real > 0]); Pm = Id - Pp
Psi = (Id - eps * 1j * I) @ F0; psi = Pm @ F0
ok = nrm(Psi - ((1 + eps) * psi + (1 - eps) * np.conj(psi))) < 1e-10
r = np.arctanh((1 - eps) / (1 + eps))
chk("d: auf reellem Eingang Psi = (1+eps) psi + (1-eps) conj(psi), Bogoljubow relativ zur I-Aufteilung (Z1), tanh r = (1-eps)/(1+eps)",
    ok, "eps = 0.4: r = %.6f, tanh r = %.6f = e^{-mu} mit eps = tanh(mu/2): %.6f" % (r, np.tanh(r), np.exp(-2 * np.arctanh(eps))))

print("\nZusammenfassung: %d PASS, %d FAIL" % tuple(PASS))
