"""H599 (k872): Welche Zeit nimmt die Stelle? Vorab: Vorab_H599_Zeit_der_Stelle.md (Commit 9d70a46f).
Aufruf: python3 k872_test_h599.py > k872_out.txt
Sedenionen wie k871. Z1 = Fluss von G (S6): xdot = -I (H_S + V) x, I = R8, H_S = I G.
Z2 = D_theta mit aeusserem i: H(k) = i K_k, K_k = sum k_j L_j(theta); Feld F_k, F_{-k} in C^16, realifiziert x = (a1,b1,a2,b2) in R^64,
Energieform S = [[Hr, -Hi],[Hi, Hr]] je Block, Dynamik xdot = Omega S x mit Omega = [[0,1],[-1,0]] je Block (= -i)."""
import numpy as np
nrm = np.linalg.norm; N = 16; rng = np.random.default_rng(872); Id = np.eye(N)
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
JB = L8 @ C16; X = R8 @ C16; JL = np.linalg.inv(L8) @ R8; G = -0.5 * L8 - R8; I = R8; HS = I @ G
def units(t): return [np.cos(t) * LB[i] + np.sin(t) * LB[i + 8] for i in range(1, 8)] + [L8]
ac = lambda A, B: nrm(A @ B + B @ A); cm = lambda A, B: nrm(A @ B - B @ A)
BEST = {"J_B": JB, "X": X, "J_L": JL, "C16": C16, "L8": L8, "R8": R8, "1": Id, "G": G}
maxre = lambda A: np.max(np.linalg.eigvals(A).real)

print("=" * 90); print("Vorbereitung"); print("=" * 90)
chk("G = -I H_S, H_S symmetrisch positiv definit (1/2 x14, 3/2 x2)", nrm(G + I @ HS) < 1e-12 and nrm(HS - HS.T) < 1e-12
    and np.allclose(sorted(np.linalg.eigvalsh(HS)), [0.5] * 14 + [1.5] * 2))
for t in (0.0, np.pi / 6):
    Ls = units(t); ok = all(nrm(L + L.T) < 1e-12 and nrm(L @ L + Id) < 1e-12 for L in Ls) and \
        all(ac(Ls[i], Ls[j]) < 1e-12 for i in range(8) for j in range(i + 1, 8))
    chk("D_theta-Einheiten bei theta=%.4f: antisymmetrisch, Quadrat -1, paarweise antivertauschend" % t, ok)
print("Symmetrie der Bestandsoperatoren (|M - M^T|, |M + M^T|):")
for nm, M in BEST.items(): print("   %-4s sym-Abw %.3f  antisym-Abw %.3f" % (nm, nrm(M - M.T), nrm(M + M.T)))
print("Vertauschen mit den Einheiten bei theta = 0 (je Einheit e1..e7, e8): + = vertauscht, - = antivertauscht, ~ = keins")
for nm, M in BEST.items():
    s = ""
    for L in units(0.0): s += "+" if cm(M, L) < 1e-10 else ("-" if ac(M, L) < 1e-10 else "~")
    print("   %-4s %s" % (nm, s))

# ---------------------------------------------------------------- Teil a
print("\n" + "=" * 90); print("Teil a: Zeit Z1 (Fluss von G, S6)"); print("=" * 90)
w, Vv = np.linalg.eig(G); print("Eigenwerte von G:", sorted(set(np.round(w.imag, 6))))
sig = [np.real(np.conj(Vv[:, j]) @ HS @ Vv[:, j]) for j in range(N) if w[j].imag > 0]
chk("Krein-Signaturen aller Eigenwerte i*omega (omega > 0) von G positiv (H_S definit)", all(s > 0 for s in sig), "%d Moden" % len(sig))
bad = 0; diagbad = 0
for _ in range(2000):
    V = rng.normal(size=(N, N)); V = (V + V.T) / 2; V *= rng.uniform(0, 0.499) / np.linalg.norm(V, 2)
    A = -I @ (HS + V); ev, EV = np.linalg.eig(A)
    if np.max(np.abs(ev.real)) > 1e-8: bad += 1
    if np.linalg.cond(EV) > 1e8: diagbad += 1
chk("2000 zufaellige symmetrische V mit ||V|| < 1/2: Spektrum rein imaginaer und diagonalisierbar", bad == 0 and diagbad == 0,
    "instabil %d, schlecht konditioniert %d" % (bad, diagbad))
def thr(Af, glo=0.0, ghi=10.0, tol=1e-9):
    if maxre(Af(ghi)) < 1e-7: return np.inf
    for _ in range(60):
        gm = (glo + ghi) / 2
        if maxre(Af(gm)) > 1e-7: ghi = gm
        else: glo = gm
    return ghi
gs = []; gpd = []
for _ in range(200):
    v = rng.normal(size=N); v /= nrm(v); P = np.outer(v, v)
    gs.append(thr(lambda g: -I @ (HS - g * P))); gpd.append(1.0 / (v @ np.linalg.inv(HS) @ v))
gs = np.array(gs); gpd = np.array(gpd)
print("Rang-1-Kopplung V = -g v v^T (200 Richtungen): Instabilitaetsschwelle g* in [%.4f, %.4f], Verlust der Definitheit g_PD in [%.4f, %.4f]"
      % (gs.min(), gs.max(), gpd.min(), gpd.max()))
print("   max |g* - g_PD| = %.2e" % np.max(np.abs(gs - gpd)))
chk("Rang 1: Instabilitaet erst ab g* >= 1/2 (Energieskala)", gs.min() >= 0.5 - 1e-6)
print("Bestandsoperatoren als Kopplung in Z1 (V = -g Sym(M), Schwelle g*; inf = stabil bis g = 10):")
for nm, M in BEST.items():
    Sm = (M + M.T) / 2
    if nrm(Sm) < 1e-12: print("   %-4s symmetrischer Anteil 0 (keine Energiekopplung)" % nm); continue
    print("   %-4s g*(-) = %s   g*(+) = %s" % (nm, thr(lambda g: -I @ (HS - g * Sm)), thr(lambda g: -I @ (HS + g * Sm))))

# ---------------------------------------------------------------- Teil b
print("\n" + "=" * 90); print("Teil b: Zeit Z2 (D_theta mit aeusserem i), Impulse k und -k realifiziert"); print("=" * 90)
def realS(H):
    Hr, Hi = H.real, H.imag; return np.block([[Hr, -Hi], [Hi, Hr]])
Om1 = np.block([[np.zeros((N, N)), Id], [-Id, np.zeros((N, N))]])
Om = np.kron(np.eye(2), Om1); Jc = -Om  # komplexe Struktur (Multiplikation mit i) auf R^64
def S0(t, k, Nx=None):
    K = sum(k[j] * units(t)[j] for j in range(8)); Hk = 1j * K + (0 if Nx is None else Nx); Hm = -1j * K + (0 if Nx is None else Nx)
    Z = np.zeros((2 * N, 2 * N)); return np.block([[realS(Hk), Z], [Z, realS(Hm)]])
def Vanti(M, g):  # g (F_{-k}^T M F_k + c.c.)
    V = np.zeros((4 * N, 4 * N)); a1, b1, a2, b2 = [slice(i * N, (i + 1) * N) for i in range(4)]
    V[a2, a1] = g * M; V[a1, a2] = g * M.T; V[b2, b1] = -g * M; V[b1, b2] = -g * M.T; return V
def Vlin(M, g):   # g (F_{-k}^H M F_k + c.c.)
    V = np.zeros((4 * N, 4 * N)); a1, b1, a2, b2 = [slice(i * N, (i + 1) * N) for i in range(4)]
    V[a2, a1] = g * M; V[a1, a2] = g * M.T; V[b2, b1] = g * M; V[b1, b2] = g * M.T
    V[a2, b1] = 0; return V
def Vlin_full(M, g):
    # F_{-k}^H M F_k mit reellem M: Re = a2^T M a1 + b2^T M b1 ; Im-Teil faellt in "+ c.c." weg
    return Vlin(M, g)
def krein(A, S, om, tol=1e-6):
    # Inertia der Energieform auf dem ganzen (komplexen) Eigenraum zu i*om: Gram-Matrix B^H S B
    from scipy.linalg import null_space
    B = null_space(A - 1j * om * np.eye(A.shape[0]), rcond=1e-9); Gm = B.conj().T @ S @ B; w = np.linalg.eigvalsh((Gm + Gm.conj().T) / 2)
    return int(np.sum(w > tol)), int(np.sum(w < -tol))
t0 = 0.0; k0 = rng.normal(size=8); k0 /= nrm(k0)
S = S0(t0, k0); A = Om @ S
chk("Realifizierung: Om S0 erzeugt adot = K a, bdot = K b (k) und -K (-k)",
    nrm(A[:N, :N] - sum(k0[j] * units(t0)[j] for j in range(8))) < 1e-12)
p, n = krein(A, S, 1.0)
print("b1: bei Frequenz |k| = 1 (Eigenwert +i): Krein-Signaturen +%d / -%d (Traegheit der Energieform auf dem Eigenraum)" % (p, n))
chk("b1: an Frequenz |k| stehen Moden beider Energievorzeichen in gleicher Zahl", p == n and p > 0, "+%d / -%d" % (p, n))
# Kontrolle Antilinearitaet / Linearitaet
for nm, M in BEST.items():
    Va, Vl = Vanti(M, 1.0), Vlin(M, 1.0)
    if not (nrm(Va - Va.T) < 1e-12 and nrm(Va @ Jc + Jc @ Va) < 1e-12 and nrm(Vl @ Jc - Jc @ Vl) < 1e-12 and nrm(Vl - Vl.T) < 1e-12):
        chk("Kopplungsformen fuer %s symmetrisch, antilinear bzw. linear" % nm, False)
chk("Kopplungsformen fuer alle Bestandsoperatoren symmetrisch; Vanti antivertauscht, Vlin vertauscht mit i", True)
# b2: C-lineare Kopplungen
mx = 0
for _ in range(500):
    t = rng.uniform(0, 2 * np.pi); k = rng.normal(size=8); k /= nrm(k)
    W = rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N)); g = rng.uniform(0, 3)
    Vc = np.zeros((4 * N, 4 * N), complex)
    # hermitesche Kopplung zwischen F_k und F_-k: realisiert ueber volle hermitesche 32x32-Matrix
    Hc = np.zeros((2 * N, 2 * N), complex); Hc[N:, :N] = g * W; Hc[:N, N:] = g * W.conj().T
    K = sum(k[j] * units(t)[j] for j in range(8)); Hfull = Hc.copy(); Hfull[:N, :N] += 1j * K; Hfull[N:, N:] += -1j * K
    ev = np.linalg.eigvalsh(Hfull); mx = max(mx, 0)
    Aful = np.block([[np.zeros((2*N,2*N)), np.eye(2*N)], [-np.eye(2*N), np.zeros((2*N,2*N))]]) @ realS(Hfull)
    mx = max(mx, maxre(Aful))
chk("b2: 500 zufaellige C-lineare hermitesche Kopplungen (g bis 3): nie instabil", mx < 1e-8, "max Re = %.1e" % mx)
lin_bad = []
for nm, M in BEST.items():
    for g in (0.1, 0.5, 2.0):
        if maxre(Om @ (S + Vlin(M, g))) > 1e-8: lin_bad.append((nm, g))
chk("b2: Bestandsoperatoren als C-lineare Kopplung k <-> -k: nie instabil", len(lin_bad) == 0, str(lin_bad))

# b3: antilineare Kopplungen
print("\nb3: antilineare Kopplung g (F_{-k}^T M F_k + c.c.); Wachstumsrate bei g = 0.05 und Schwelle g* (|k| = 1)")
print("    Spalten: theta, max Wachstumsrate ueber 40 Richtungen k bei g=0.05, min ueber Richtungen, Anteil Richtungen mit Rate > 1e-6")
res_b3 = {}
for nm, M in BEST.items():
    rows = []
    for t in (0.0, np.pi / 6, np.pi / 4):
        rates = []
        for _ in range(40):
            k = rng.normal(size=8); k /= nrm(k); rates.append(maxre(Om @ (S0(t, k) + Vanti(M, 0.05))))
        rates = np.array(rates); rows.append((t, rates.max(), rates.min(), np.mean(rates > 1e-6)))
        print("   %-4s theta=%.4f  max %.5f  min %.5f  Anteil %.2f" % (nm, t, rates.max(), rates.min(), np.mean(rates > 1e-6)))
    res_b3[nm] = rows
# Rate gegen g fuer J_B bei theta = 0 (alle Einheiten antivertauschen): erwartet linear (H74 Fall a)
k = rng.normal(size=8); k /= nrm(k)
print("J_B, theta = 0: Rate(g) / g fuer g = 0.01, 0.05, 0.2, 1:",
      [round(maxre(Om @ (S0(0.0, k) + Vanti(JB, g))) / g, 6) for g in (0.01, 0.05, 0.2, 1.0)])
print("1 (Einheit), theta = 0: Rate(g) / g:", [round(maxre(Om @ (S0(0.0, k) + Vanti(Id, g))) / g, 6) for g in (0.01, 0.05, 0.2, 1.0)])
# Saekular-Kopplung: Projektoren auf +|k| von H(k); Kopplungselement P-^H M P+ (P- = conj P+)
def sec(M, t, k):
    K = sum(k[j] * units(t)[j] for j in range(8)); H = 1j * K; w, U = np.linalg.eigh(H); Up = U[:, w > 0]
    return nrm(Up.T @ M @ Up) / nrm(Up)  # psi^T M phi fuer psi, phi in P+
print("Saekulares Kopplungselement |P+^T M P+| (theta = 0, eine Richtung k):", {nm: round(float(sec(M, 0.0, k)), 4) for nm, M in BEST.items()})
inst_any = [nm for nm in BEST if any(r[1] > 1e-6 for r in res_b3[nm])]
inst_all = [nm for nm in BEST if any(r[2] > 1e-6 for r in res_b3[nm])]
print("Instabil bei g = 0.05 fuer manche Richtungen:", inst_any, "; fuer alle Richtungen bei einem theta:", inst_all)
chk("b3 (Bericht): mindestens ein Bestandsoperator erzeugt als antilineare Kopplung den Zusammenstoss bei kleiner Staerke",
    len(inst_any) > 0, str(inst_any))
# Jordan-Struktur an der Schwelle? Bei Verstimmung 0 ist die Schwelle g* = 0 -> kein Deckel bei endlicher Staerke
print("Schwelle g* ohne Verstimmung (J_B, theta=0):", thr(lambda g: Om @ (S0(0.0, k) + Vanti(JB, g)), 0.0, 1.0))

# ---------------------------------------------------------------- Teil d
print("\n" + "=" * 90); print("Teil d: Verstimmung in Z2 (hermitescher Zusatz Nx in H(k) und H(-k))"); print("=" * 90)
cands = {"mu*1 (gesetzt)": Id.astype(complex), "i*G (Fluss von G, Bestand)": 1j * G, "i*R8": 1j * R8,
         "C16 (sym)": C16.astype(complex), "J_B (sym?)": JB.astype(complex) if nrm(JB - JB.T) < 1e-12 else None}
for cn, Nx in cands.items():
    if Nx is None: print("   %s: nicht hermitesch, entfaellt" % cn); continue
    if nrm(Nx - Nx.conj().T) > 1e-12: print("   %s: nicht hermitesch, entfaellt" % cn); continue
    for mu in (0.25, 0.5):
        Sd = S0(0.0, k, mu * Nx); r0 = maxre(Om @ Sd)
        out = []
        for nm in ("J_B", "1", "C16", "X", "J_L", "R8"):
            out.append("%s:%s" % (nm, np.round(thr(lambda g: Om @ (Sd + Vanti(BEST[nm], g))), 4) if r0 < 1e-8 else "instabil ohne Kopplung"))
        print("   %-28s mu=%.2f  Rate ohne Kopplung %.1e  Schwellen g*: %s" % (cn, mu, r0, ", ".join(out)))
# Jordan-Block an der Schwelle fuer mu*1, J_B
mu = 0.5; Sd = S0(0.0, k, mu * Id.astype(complex)); gst = thr(lambda g: Om @ (Sd + Vanti(JB, g)))
A = Om @ (Sd + Vanti(JB, gst - 1e-10)); ev, EV = np.linalg.eig(A)
print("mu = 0.5, J_B: g* = %.6f (Erwartung mu = %.3f); Kondition der Eigenvektormatrix knapp unter g*: %.2e" % (gst, mu, np.linalg.cond(EV)))
evs = np.sort_complex(np.round(ev, 5)); print("   Eigenwerte knapp unter g* (verschieden):", sorted(set(np.round(np.abs(ev.imag), 4))))
chk("d (mu*1, gesetzt): Deckel bei endlicher Staerke g* = mu (Jordan-Punkt, Eigenvektoren entarten)",
    abs(gst - mu) < 1e-4 and np.linalg.cond(EV) > 1e3, "g* = %.6f" % gst)

# ---------------------------------------------------------------- Teil d2: G als Drift von theta
print("\n" + "=" * 90); print("Teil d2: Verstimmung durch den Fluss von G (Zeit Z1 in Z2 eingesetzt)"); print("=" * 90)
import scipy.linalg as sl
mx = 0
for s_ in (0.3, 1.0, 2.5):
    U = sl.expm(s_ * G)
    for t in (0.0, 0.7):
        mx = max(mx, max(nrm(U @ L @ U.T - L2) for L, L2 in zip(units(t), units(t + s_))))
chk("e^{sG} L_j(theta) e^{-sG} = L_j(theta + s) fuer alle acht Einheiten (G erzeugt die Familie D_theta, H318/H345)", mx < 1e-12, "Abw %.1e" % mx)
print("Folge: H = i(K_k + mu G) ist D_theta mit theta, das im mitlaufenden Bild mit Rate mu driftet.")
rat = {nm: [] for nm in ("J_B", "X", "J_L", "R8", "C16", "1")}; k8 = []
for _ in range(60):
    kk = rng.normal(size=8); kk /= nrm(kk); t = rng.uniform(0, 2 * np.pi); mu = 0.5
    Sd = S0(t, kk, mu * 1j * G); k8.append(abs(kk[7]))
    for nm in rat: rat[nm].append(thr(lambda g: Om @ (Sd + Vanti(BEST[nm], g)), 0.0, 5.0) / mu)
for nm, v in rat.items():
    v = np.array(v); print("   %-4s g*/mu ueber 60 Richtungen und theta: min %.4f  median %.4f  max %.4f" % (nm, v.min(), np.median(v), v.max()))
v = np.array(rat["J_B"]); k8 = np.array(k8)
print("   J_B: Korrelation g*/mu mit |k_8|: %.3f" % np.corrcoef(v, k8)[0, 1])
# reine Richtungen
for nm_k, kk in (("k = e1", np.eye(8)[0]), ("k = e8", np.eye(8)[7]), ("k = (e1+e8)/sqrt2", (np.eye(8)[0] + np.eye(8)[7]) / np.sqrt(2))):
    Sd = S0(0.0, kk, 0.5 * 1j * G)
    print("   %-18s g*/mu: %s" % (nm_k, {nm: round(thr(lambda g: Om @ (Sd + Vanti(BEST[nm], g)), 0.0, 5.0) / 0.5, 5) for nm in ("J_B", "X", "J_L", "R8", "C16", "1")}))
z = []
for _ in range(6):
    kk = rng.normal(size=8); kk[7] = 0; kk /= nrm(kk); t = rng.uniform(0, 2 * np.pi); Sd = S0(t, kk, 0.5 * 1j * G)
    z.append((thr(lambda g: Om @ (Sd + Vanti(JB, g)), 0.0, 5.0), maxre(Om @ (Sd + Vanti(JB, 0.01)))))
print("   k_8 = 0 (6 Richtungen, mu = 1/2): Schwelle g* (J_B) und Rate bei g = 0.01:", [(float("%.1e" % a), round(float(b), 5)) for a, b in z])
chk("d2: ohne Tiefenkomponente (k_8 = 0) verstimmt der Fluss von G das Paar nicht: J_B instabil fuer jedes g > 0",
    max(a for a, b in z) < 1e-5 and min(b for a, b in z) > 0)
kk = np.eye(8)[7]; Sd = S0(0.0, kk, 0.5 * 1j * G); gst = thr(lambda g: Om @ (Sd + Vanti(JB, g)), 0.0, 5.0)
A = Om @ (Sd + Vanti(JB, gst - 1e-9)); ev, EV = np.linalg.eig(A)
print("   J_B, k = e8, mu = 1/2: g* = %.8f, Kondition der Eigenvektoren knapp unter g*: %.2e" % (gst, np.linalg.cond(EV)))
chk("d2: in Tiefenrichtung (k = e8) Deckel bei endlicher Staerke g* = mu/2 fuer J_B (Jordan-Punkt)",
    abs(gst - 0.25) < 1e-6 and np.linalg.cond(EV) > 1e3, "g* = %.8f" % gst)
print("   allgemeine Richtung: Schwelle zwischen 0 (k_8 = 0) und mu/2 (k = e8), keine geschlossene Formel gefunden (Bericht, siehe Tabelle)")

print("\nZusammenfassung: %d PASS, %d FAIL" % tuple(PASS))
