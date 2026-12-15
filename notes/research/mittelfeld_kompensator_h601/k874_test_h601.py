"""H601 (k874): Mittelfeld der Kompensator-Quartik (H387) um ein Kondensat in Z2. Vorab: Vorab_H601_Mittelfeld_Kompensator.md (Commit fb06ae24).
Aufruf: python3 k874_test_h601.py > k874_out.txt.  Dynamik wie k873 (H600)."""
import numpy as np
from scipy.linalg import null_space
from scipy.optimize import minimize
nrm = np.linalg.norm; N = 16; rng = np.random.default_rng(874); Id = np.eye(N)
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
L8 = LB[8]; C16 = np.diag([1.0] * 8 + [-1.0] * 8); JB = L8 @ C16
def units(t): return [np.cos(t) * LB[i] + np.sin(t) * LB[i + 8] for i in range(1, 8)] + [L8]
maxre = lambda A: np.max(np.linalg.eigvals(A).real)
def realS(H): return np.block([[H.real, -H.imag], [H.imag, H.real]])
Z = np.zeros((N, N))
Jc = np.block([[Z, -Id], [Id, Z]])                     # komplexe Struktur auf (a, b)
Om1 = np.block([[Z, Id], [-Id, Z]]); Om = np.kron(np.eye(2), Om1)
def S0(t, k):
    K = sum(k[j] * units(t)[j] for j in range(8)); Zz = np.zeros((2 * N, 2 * N))
    return np.block([[realS(1j * K), Zz], [Zz, realS(-1j * K)]])
def Vanti(M, g):
    V = np.zeros((4 * N, 4 * N)); a1, b1, a2, b2 = [slice(i * N, (i + 1) * N) for i in range(4)]
    V[a2, a1] = g * M; V[a1, a2] = g * M.T; V[b2, b1] = -g * M; V[b1, b2] = -g * M.T; return V

# Kanal-Formen q_X(x) = x^T M_X x auf x = (a, b) in R^32
M1 = np.eye(2 * N)
MJ_L1 = np.block([[JB, Z], [Z, JB]])     # L1: F^dag J_B F (C-linear)
MJ_L2 = np.block([[JB, Z], [Z, -JB]])    # L2: Re(F^T J_B F) = Re <F, J_B conj F> (J_B antilinear)
def V(x, p, MJ):
    mu2, a0, g = p; q1 = x @ M1 @ x; qJ = x @ MJ @ x
    return mu2 * q1 + a0 * q1 ** 2 - g * (q1 ** 2 + qJ ** 2)
def grad(x, p, MJ):
    mu2, a0, g = p; q1 = x @ x; qJ = x @ MJ @ x
    return 2 * mu2 * x + 4 * (a0 - g) * q1 * x - 4 * g * qJ * (MJ @ x)
def hess(x, p, MJ):
    mu2, a0, g = p; q1 = x @ x; qJ = x @ MJ @ x; y = MJ @ x
    return 2 * mu2 * M1 + (a0 - g) * (8 * np.outer(x, x) + 4 * q1 * M1) - g * (8 * np.outer(y, y) + 4 * qJ * MJ)
def pair_matrix(W2):
    """W2: reelle 32x32-Form, x^T W2 x = 2. Ordnung von V. Rueckgabe 64x64-Form auf (a1,b1,a2,b2) nach Mittelung ueber x."""
    Wl = 0.5 * (W2 - Jc @ W2 @ Jc); Wa = 0.5 * (W2 + Jc @ W2 @ Jc)
    Br = Wa[:N, :N]; Bi = -Wa[:N, N:]
    X = np.zeros((4 * N, 4 * N)); a1, b1, a2, b2 = [slice(i * N, (i + 1) * N) for i in range(4)]
    X[:2 * N, :2 * N] = Wl; X[2 * N:, 2 * N:] = Wl
    X[a1, a2] = Br; X[a2, a1] = Br; X[b1, b2] = -Br; X[b2, b1] = -Br
    X[a1, b2] = -Bi; X[b2, a1] = -Bi; X[b1, a2] = -Bi; X[a2, b1] = -Bi
    return X, Wl, Wa
def jordan_info(A):
    """Cluster der Eigenwerte (Abstand < 1e-3) auf der positiven imaginaeren Achse; geo = Zahl der Singulaerwerte von A - i w
    unter 1e-6 * |A| am Clustermittel (Lauf 1 nutzte null_space am gerundeten Wert: Fehlalarm bei nahe entarteten Clustern)."""
    ev = np.linalg.eigvals(A); ev = ev[ev.imag > 1e-9]; out = []; used = np.zeros(len(ev), bool)
    for i in range(len(ev)):
        if used[i]: continue
        cl = np.abs(ev - ev[i]) < 1e-3; used |= cl; w = ev[cl].mean()
        sv = np.linalg.svd(A - w * np.eye(A.shape[0]), compute_uv=False)
        out.append((round(w.imag, 4), int(cl.sum()), int(np.sum(sv < 1e-6 * nrm(A)))))
    return sorted(out)

# Probe der Abbildung: statische Strafe lam ||F - J_B conj F||^2 muss k873 (H600) reproduzieren
Rs = np.block([[Id - JB, Z], [Z, Id + JB]])   # F - J_B conj F realifiziert: (a - J a, b + J b)
Xp, _, _ = pair_matrix(Rs.T @ Rs)
chk("Probe: Mittelung der statischen Strafe gibt 2|F|^2 + Vanti(J_B, -2) wie H600", nrm(Xp - (2 * np.eye(4 * N) + Vanti(JB, -2.0))) < 1e-12)

PARS = [(-1.0, 1.0, 0.3), (-1.0, 2.0, 0.5), (-1.0, 1.0, 0.45)]
def find_min(p, MJ, x0):
    r = minimize(V, x0, args=(p, MJ), jac=grad, method="BFGS", options={"gtol": 1e-12, "maxiter": 5000}); return r.x

# ---------------------------------------------------------------- Teil a (L1)
print("=" * 90); print("Teil a: L1 (C-linear, F^dag J_B F)"); print("=" * 90)
ranks = []; prop = []; jor = []
for i in range(20):
    p = PARS[i % 3]; x0 = find_min(p, MJ_L1, rng.normal(size=2 * N))
    W2 = 0.5 * hess(x0, p, MJ_L1); X, Wl, Wa = pair_matrix(W2)
    ranks.append(np.linalg.matrix_rank(Wa, tol=1e-8))
    Bfull = 0.5 * (MJ_L2 + Jc @ MJ_L2 @ Jc)  # antilinearer Teil von Re F^T J F (volles J_B)
    c = np.sum(Wa * Bfull) / np.sum(Bfull * Bfull); prop.append(nrm(Wa - c * Bfull) / max(nrm(Wa), 1e-30))
    k = rng.normal(size=8); k /= nrm(k); A = Om @ (S0(0.0, k) + X)
    jor.append(any(a > g for (_, a, g) in jordan_info(A)))
print("   Rang des antilinearen Teils (reell):", sorted(set(ranks)), " Abstand zu c*Vanti-Form (rel.) min %.3f" % min(prop))
chk("a: L1, 20 Kondensate: antilinearer Teil Rang <= 4, nie proportional zur vollen J_B-Paarform", max(ranks) <= 4 and min(prop) > 0.5)
chk("a: L1, theta = 0: kein Jordan-Block in 20 Faellen", not any(jor), "Jordan in %d/20" % sum(jor))

# ---------------------------------------------------------------- Teil b (L2)
print("\n" + "=" * 90); print("Teil b: L2 (J_B antilinear, Re(F^T J_B F))"); print("=" * 90)
dev = []; signs = []; cond = []
for i in range(50):
    p = PARS[i % 3]; x0 = find_min(p, MJ_L2, rng.normal(size=2 * N))
    a, b = x0[:N], x0[N:]; dp = nrm(np.r_[JB @ a - a, -JB @ b - b]); dm = nrm(np.r_[JB @ a + a, -JB @ b + b])
    dev.append(min(dp, dm) / nrm(x0)); signs.append(+1 if dp < dm else -1); cond.append((p, x0, signs[-1]))
chk("b1: 50 Minimierungen landen bei J_B conj F0 = +-F0 (rel. Abw. <= 1e-6)", max(dev) <= 1e-6, "max %.1e, Vorzeichen + %d / - %d" % (max(dev), signs.count(1), signs.count(-1)))
r2s = [(p, x @ x, -p[0] / (2 * (p[1] - 2 * p[2]))) for (p, x, s) in cond[:3]]
for p, r2, r2h in r2s: print("   p = %s: r^2 = %.10f, Hand -mu^2/(2(a0-2g)) = %.10f" % (p, r2, r2h))
okb2 = True; info = []
for (p, x0, s) in cond:
    mu2, a0, g = p; r2 = x0 @ x0; m = mu2 + 2 * (a0 - g) * r2
    W2 = 0.5 * hess(x0, p, MJ_L2)
    proj = m * (M1 - s * MJ_L2)                    # m (|dF|^2 -+ Re dF^T J dF)
    rest = W2 - proj; rk = np.linalg.matrix_rank(rest, tol=1e-8)
    radial = 4 * (a0 - 2 * g) * np.outer(x0, x0)   # (a0-2g)(2 Re F0^dag dF)^2
    okb2 &= rk == 1 and nrm(rest - radial) < 1e-8 and abs(m - 2 * g * r2) < 1e-9
    info.append((rk, nrm(rest - radial), m - 2 * g * r2))
chk("b2: Hesse = m(1 -+ J_B K) + Rang-1-Radialteil, m = 2 g r^2 (Verstimmung = Paarstaerke)", okb2,
    "Rang max %d, Rest %.1e, |m - 2gr^2| max %.1e" % (max(t[0] for t in info), max(t[1] for t in info), max(abs(t[2]) for t in info)))
worst = 0; jall = True; nJ = []
for (p, x0, s) in cond[:3]:
    X, _, _ = pair_matrix(0.5 * hess(x0, p, MJ_L2))
    for _ in range(20):
        k = rng.normal(size=8); k /= nrm(k); A = Om @ (S0(0.0, k) + X); worst = max(worst, maxre(A))
        ji = jordan_info(A); jall &= any(a > g for (_, a, g) in ji); nJ.append(sum(a - g for (_, a, g) in ji))
chk("b3: theta = 0, 3 Parametersaetze x 20 Richtungen: stabil (max Re <= 1e-6)", worst <= 1e-6, "max Re %.1e" % worst)
chk("b3: in allen 60 Faellen Jordan-Bloecke (alg > geo)", jall, "fehlende Eigenvektoren je Fall: %s" % sorted(set(nJ)))
p, x0, s = cond[0]; X, _, _ = pair_matrix(0.5 * hess(x0, p, MJ_L2)); k = rng.normal(size=8); k /= nrm(k)
print("   Beispiel p = %s: (Frequenz, alg, geo) =" % (p,), jordan_info(Om @ (S0(0.0, k) + X)))
# Kontrolle: |g| = mu gestoert (Paarteil * (1 + d))
for d in (-0.05, 0.05):
    W2 = 0.5 * hess(x0, p, MJ_L2); Wl = 0.5 * (W2 - Jc @ W2 @ Jc); Wa = 0.5 * (W2 + Jc @ W2 @ Jc)
    Xd, _, _ = pair_matrix(Wl + (1 + d) * Wa); print("   Kontrolle Paarteil x (1%+.2f): max Re = %.2e" % (d, maxre(Om @ (S0(0.0, k) + Xd))))
for t in (np.pi / 6, np.pi / 4, np.pi / 2):
    rates = np.array([maxre(Om @ (S0(t, kk / nrm(kk)) + X)) for kk in rng.normal(size=(20, 8))])
    print("   theta = %.4f (J_B fest): max Re max %.3e, Anteil instabil %.2f" % (t, rates.max(), np.mean(rates > 1e-6)))
print("\nZusammenfassung (Vorab-Kriterien): %d PASS, %d FAIL" % tuple(PASS))

print("\n" + "=" * 90); print("Nachtrag (nach der Rechnung, nicht vorab festgelegt)"); print("=" * 90)
# N1: b2 mit exakt projiziertem Kondensat (x0 -> Projektion auf J_B conj F = s F, Radius aus Stationaritaet)
for (p, x0, s) in cond[:3]:
    mu2, a0, g = p; P = 0.5 * (M1 + s * MJ_L2); y = P @ x0; y *= np.sqrt(-mu2 / (2 * (a0 - 2 * g))) / nrm(y)
    r2 = y @ y; m = mu2 + 2 * (a0 - g) * r2; rest = 0.5 * hess(y, p, MJ_L2) - m * (M1 - s * MJ_L2) - 4 * (a0 - 2 * g) * np.outer(y, y)
    print("   N1 p = %s: |grad| = %.1e, Rest nach Projektor + Radial = %.1e, m - 2 g r^2 = %.1e, Radialgewicht 2(a0-2g) r^2 = %.6f = -mu^2"
          % (p, nrm(grad(y, p, MJ_L2)), nrm(rest), m - 2 * g * r2, 2 * (a0 - 2 * g) * r2))
# N2: Zerlegung der Instabilitaet
p, x0, s = cond[0]; mu2, a0, g = p; P = 0.5 * (M1 + s * MJ_L2); y = P @ x0; y *= np.sqrt(-mu2 / (2 * (a0 - 2 * g))) / nrm(y)
m = mu2 + 2 * (a0 - g) * (y @ y)
for lab, W2 in [("Projektor allein", m * (M1 - s * MJ_L2)), ("Radialteil allein", 4 * (a0 - 2 * g) * np.outer(y, y)),
                ("Projektor + Radialteil", 0.5 * hess(y, p, MJ_L2))]:
    rates = [maxre(Om @ (S0(0.0, kk / nrm(kk)) + pair_matrix(W2)[0])) for kk in rng.normal(size=(20, 8))]
    print("   N2 %-24s theta = 0, 20 Richtungen: max Re %.3e" % (lab, max(rates)))
# N3: Radialgewicht skaliert (eps * Radialteil): ab welcher Staerke instabil?
kk = rng.normal(size=8); kk /= nrm(kk)
for eps in (1e-4, 1e-3, 1e-2, 1e-1, 1.0):
    W2 = m * (M1 - s * MJ_L2) + eps * 4 * (a0 - 2 * g) * np.outer(y, y)
    print("   N3 eps = %.0e: max Re %.3e" % (eps, maxre(Om @ (S0(0.0, kk) + pair_matrix(W2)[0]))))
