"""k572 (Test H345): Erzeugt der HC die Zeit, ist er sie, oder ist Zeit ein Feld, das er erzeugt? Und die Hand von G.
Vorab: Vorab_H345_Zeit_Feld_HC.md (Commit 54ff519, Nachtrag e70b6fe; beide vor dem ersten Lauf).
Konventionen wie k554 (D_theta, T8) und k570 (G, S, C, I = R(e8), H). Aufruf: python k572_test_h345.py > k572_out.txt
"""
import math

import mpmath as mp
import numpy as np
from scipy.linalg import expm, sqrtm

rng = np.random.default_rng(572)
N = 16


def conj(x):
    y = -x.copy(); y[0] = x[0]; return y


def mul(x, y):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])


E = np.eye(N); I16 = np.eye(N)
LB = [np.array([mul(E[i], E[k]) for k in range(N)]).T for i in range(N)]
RB = [np.array([mul(E[k], E[i]) for k in range(N)]).T for i in range(N)]
L8, R8 = LB[8], RB[8]
G = -0.5 * L8 - R8
T8 = -L8 @ R8
A8 = L8 @ G                       # = 1/2 + T8
Iop = R8
H = np.real(sqrtm(G.T @ G))       # 3/2 Kern, 1/2 Richtungen
C = np.diag([1.0] * 8 + [-1.0] * 8)
K0 = np.diag([1.0] + [-1.0] * 15)
KERN = [0, 8]; DIRS = [i for i in range(N) if i not in KERN]
PK = np.zeros((N, N)); PK[KERN, KERN] = 1; PD = I16 - PK
BETA = 0.5494056
S = lambda t: expm(t * G)
nrm = lambda M: float(np.linalg.norm(M))
Ginv = np.linalg.inv(G)

print("== Grundkontrollen ==")
print("G = -I H:", nrm(G + Iop @ H) < 1e-12, "| L8 = T8 I:", nrm(L8 - T8 @ Iop) < 1e-12, "| L8 G = 1/2 + T8:", nrm(A8 - 0.5 * I16 - T8) < 1e-12,
      "| T8 = +1 Kern, -1 Richtungen:", nrm(T8 - PK + PD) < 1e-12)


def realfield(kind):
    f = np.zeros(N)
    if kind == "Kern":
        f[0] = 1.0
    elif kind == "Richtung":
        f[1:8] = rng.normal(size=7)
    else:
        f[:8] = rng.normal(size=8)
    return f / np.linalg.norm(f)


def senses(f, d0f, c):
    """Drehsinne aus der Bahn: A = (f + G^-1 f'/c)/2, B = (f - G^-1 f'/c)/2."""
    w = Ginv @ d0f / c
    return 0.5 * (f + w), 0.5 * (f - w)


def zof(A, B):
    return float((A @ A - B @ B) / (A @ A + B @ B))


# ---------------------------------------------------------------- Teil A
print("\n== Teil A: Verschiebung in der Tiefe von D_theta gegen HC-Ausgang ==")
worstD = 0.0; worstK = 0.0; worstz = 0.0
for kind, lam in (("Kern", 1.5), ("Richtung", -0.5)):
    F0 = realfield(kind)
    for c in (1.0, -1.0, 0.37):
        for a, b in ((1.0, 1.0), (1.0, 0.3), (0.2, 1.0)):
            for _ in range(10):
                x0, x8, sg = rng.normal(), rng.normal(), rng.normal()

                def sol(x0_, x8_):
                    Ap = S(c * x0_) @ expm(c * x8_ * A8) @ (a * F0); Bm = S(-c * x0_) @ expm(-c * x8_ * A8) @ (b * F0)
                    f = Ap + Bm; d0 = c * G @ Ap - c * G @ Bm; d8 = c * A8 @ Ap - c * A8 @ Bm
                    return f, d0, d8
                f, d0, d8 = sol(x0, x8)
                worstD = max(worstD, nrm(d0 + L8 @ d8) / max(1.0, nrm(f)))
                A1, B1 = senses(f, d0, c)
                f2, d02, _ = sol(x0, x8 + sg)
                A2, B2 = senses(f2, d02, c)
                kap = c * sg * lam
                worstK = max(worstK, nrm(A2 - math.exp(kap) * A1) + nrm(B2 - math.exp(-kap) * B1))
                # Vergleich mit Kraus K+ der Staerke m = tanh(2|kap|) (Vorzeichen von kap = welcher Ausgang)
                m = math.tanh(2 * abs(kap)); s = 1 if kap >= 0 else -1
                kA, kB = math.sqrt((1 + s * m) / 2), math.sqrt((1 - s * m) / 2)
                z_tr = zof(A2, B2); z_hc = zof(kA * A1, kB * B1)
                z1 = zof(A1, B1); z_add = (z1 + s * m) / (1 + s * m * z1)
                worstz = max(worstz, abs(z_tr - z_hc), abs(z_tr - z_add))
print(f"Rest D_theta f (beide Drehsinne, Kern und Richtung, c = 1, -1, 0.37): {worstD:.1e}")
print(f"Verschiebung x8 -> x8 + sigma: A -> exp(kappa) A, B -> exp(-kappa) B, kappa = c sigma lambda (lambda = +3/2 Kern, -1/2 Richtungen): Rest {worstK:.1e}")
print(f"z nach Verschiebung = z nach HC-Ausgang der Staerke m = tanh(2|kappa|) = (z +- m)/(1 +- m z): Rest {worstz:.1e}")
F0 = realfield("gemischt")
print("z und eta als Feld ueber der Tiefe, aus dem reellen stehenden Feld bei x8 = 0 (a = b, c = 1):")
print(f"{'x8':>6s} | {'z Kern':>9s} {'tanh(3 x8)':>10s} | {'z Richt.':>9s} {'tanh(-x8)':>10s} | eta Kern, eta Richt.")
for x8 in (-1.0, -0.3, 0.0, 0.1, 0.3, 1.0):
    out = []
    for P in (PK, PD):
        Ap = expm(x8 * A8) @ F0; Bm = expm(-x8 * A8) @ F0
        f = Ap + Bm; d0 = G @ Ap - G @ Bm
        A1, B1 = senses(f, d0, 1.0)
        out.append(zof(P @ A1, P @ B1))
    print(f"{x8:6.2f} | {out[0]:+9.6f} {math.tanh(3 * x8):+10.6f} | {out[1]:+9.6f} {math.tanh(-x8):+10.6f} | {math.atanh(out[0]):+.4f} {math.atanh(out[1]):+.4f}")
print("eta = 2 c x8 (1/2 + T8): Kern +3 c x8, Richtungen -c x8 (Verhaeltnis -3 : 1); eta = 0 genau an der Stelle des reellen Feldes.")

# ---------------------------------------------------------------- Teil B
print("\n== Teil B: Zeit-Feld (HC auf einem reellen Feld, komplexe Schreibweise Psi = F + i Pi) ==")
Jh = -1j * Iop                                  # Drehsinn-Operator: +1 auf A-Typ, -1 auf B-Typ
Pp = 0.5 * (I16 + Jh); Pm = 0.5 * (I16 - Jh)
print("Projektoren: P+ P- = 0:", nrm(Pp @ Pm) < 1e-12, "| reelles F0: |P+ F0| = |P- F0|:",
      all(abs(nrm(Pp @ f) - nrm(Pm @ f)) < 1e-12 for f in (realfield("gemischt") for _ in range(5))))


def kraus_field(mK, mD):
    """HC auf dem ganzen Feld, Staerke mK auf dem Kern, mD auf den Richtungen (Vorzeichen = Ausgang je Sektor)."""
    def one(sgn):
        return sum(P @ (math.sqrt((1 + sgn * m_) / 2) * Pp + math.sqrt((1 - sgn * m_) / 2) * Pm) for P, m_ in ((PK, mK), (PD, mD)))
    return one(+1), one(-1)


def zpsi(psi):
    return float(np.real(np.vdot(psi, Jh @ psi) / np.vdot(psi, psi)))


mu0 = 0.4
vers = {"laengs I (Kern mu, Richt. mu)": (mu0, mu0), "laengs G (Kern 3 mu, Richt. mu)": (3 * mu0, mu0), "wie die Tiefe (Kern 3 mu, Richt. -mu)": (3 * mu0, -mu0)}
print(f"{'Fassung':40s} {'Kp^2+Km^2=1':>11s} {'p(+)':>8s} {'<F0,Pi>':>9s} {'C-gerade':>9s} {'|Pi|/|F|':>9s} {'eps':>8s} {'Pi || G F0':>10s} {'Pi || I F0':>10s} {'eta additiv':>11s}")
for nm, (muK, muD) in vers.items():
    Kp, Km = kraus_field(math.tanh(muK), math.tanh(muD))
    F0 = realfield("gemischt").astype(complex)
    psi = Kp @ F0; pp = float(np.real(np.vdot(psi, psi)))
    Fr, Pi = psi.real, psi.imag
    par = lambda x, y: abs(x @ y) / (np.linalg.norm(x) * np.linalg.norm(y))
    # Additivitaet: zwei Schritte + gegen eta(1 Schritt) * 2
    psi2 = Kp @ psi
    add = abs(math.atanh(zpsi(psi2)) - 2 * math.atanh(zpsi(psi)))
    print(f"{nm:40s} {str(nrm(Kp.conj().T @ Kp + Km.conj().T @ Km - I16) < 1e-12):>11s} {pp:8.5f} {abs(Fr @ Pi):9.1e} {nrm(Pi[:8]):9.1e} {np.linalg.norm(Pi) / np.linalg.norm(Fr):9.6f} "
          f"{math.tanh(muD / 2):8.6f} {par(Pi, G @ F0.real):10.6f} {par(Pi, Iop @ F0.real):10.6f} {add:11.1e}")
# reine Sektoren, Fassung laengs I
for kind in ("Kern", "Richtung"):
    F0 = realfield(kind).astype(complex); Kp, Km = kraus_field(math.tanh(mu0), math.tanh(mu0))
    psi = Kp @ F0; psim = Km @ F0
    eps = math.tanh(mu0 / 2)
    r1 = nrm(psi / np.linalg.norm(psi.real) - (F0 - 1j * eps * Iop @ F0))
    r2 = nrm(psim / np.linalg.norm(psim.real) - (F0 + 1j * eps * Iop @ F0))
    Hs = 1.5 if kind == "Kern" else 0.5
    r3 = nrm(psi.imag / np.linalg.norm(psi.real) - (eps / Hs) * (G @ F0.real))
    print(f"{kind}: K+ F0 ~ F0 - i eps I F0 (Rest {r1:.1e}); K- F0 ~ F0 + i eps I F0 (Rest {r2:.1e}); Pi = (eps/H) G F0 (Rest {r3:.1e}); "
          f"z = {zpsi(psi):+.6f} = tanh(mu) = {math.tanh(mu0):.6f}")
mM = 2 * BETA / (1 + BETA ** 2)
print(f"Schritt von M: m = {mM:.7f}, mu = artanh m = {math.atanh(mM):.7f} = 2 artanh(beta_sym) = {2 * math.atanh(BETA):.7f}; eps = tanh(mu/2) = {math.tanh(math.atanh(mM) / 2):.7f} (beta_sym)")
# Bahn-Kontrolle: Psi = F + i H^-1 F'/c
F0 = realfield("gemischt"); a, b, c = 1.0, 0.4, 0.8
Ft = (a + b) * F0; Fd = c * (a - b) * G @ F0
psi_bahn = Ft + 1j * np.linalg.inv(H) @ Fd / c
print("Bahn-Kontrolle: Psi = F + i H^-1 F'/c = 2 (a P+ + b P-) F0:", nrm(psi_bahn - 2 * (a * Pp + b * Pm) @ F0) < 1e-12,
      "| z(Psi) = (a^2-b^2)/(a^2+b^2):", abs(zpsi(psi_bahn) - (a * a - b * b) / (a * a + b * b)) < 1e-12)

# ---------------------------------------------------------------- Teil C
print("\n== Teil C: die Kette als Uhr ==")
mp.mp.dps = 40
for m_f in (mp.mpf("0.2"), mp.mpf(str(mM))):
    mu = mp.atanh(m_f); p = (1 + m_f) / 2; q = 1 - p
    P = {0: mp.mpf(1)}; worst = mp.mpf(0); worstpost = mp.mpf(0); worstmean = mp.mpf(0); rows = []
    for n in range(1, 961):
        Pn = {}
        for k, w in P.items():
            z = mp.tanh(k * mu)
            Pn[k + 1] = Pn.get(k + 1, 0) + w * (1 + m_f * z) / 2
            Pn[k - 1] = Pn.get(k - 1, 0) + w * (1 - m_f * z) / 2
        P = Pn
        if n <= 60 or n in (240, 960):
            mean_plus = mp.mpf(0)
            for k, w in P.items():
                u = (n + k) // 2; d = n - u
                bp = mp.binomial(n, u) * p ** u * q ** d; bm = mp.binomial(n, u) * q ** u * p ** d
                if n <= 60:
                    worst = max(worst, abs(w - (bp + bm) / 2))
                    worstpost = max(worstpost, abs(bp / (bp + bm) - (1 + mp.tanh(k * mu)) / 2))
                mean_plus += k * mu * bp
            if n <= 60:
                worstmean = max(worstmean, abs(mean_plus - n * m_f * mu))
        if n in (1, 2, 5, 20, 60, 240, 960):
            Eabs = sum(w * abs(k) for k, w in P.items()) * mu
            p0 = P.get(0, mp.mpf(0))
            # Streuung der Schaetzung n_hat = |eta|/(m mu)
            nh = [(abs(k) / m_f, w) for k, w in P.items()]
            mean_nh = sum(x * w for x, w in nh); sd = mp.sqrt(sum((x - mean_nh) ** 2 * w for x, w in nh))
            rows.append(f"n={n:4d}: E|eta|/(n m mu) = {float(Eabs / (n * m_f * mu)):.6f}; P(eta=0) = {float(p0):.3e}; Schaetzung n^ = |eta|/(m mu): Mittel {float(mean_nh):9.3f}, Streuung {float(sd):7.3f}")
    print(f"m = {float(m_f):.7f}, mu = {float(mu):.7f}, m mu = {float(m_f * mu):.7f}")
    print(f"   Kette = 1/2 Bin(n,(1+m)/2) + 1/2 Bin(n,(1-m)/2), n <= 60: groesster Rest {float(worst):.1e}")
    print(f"   (1+z)/2 = bedingte Wahrscheinlichkeit des Zweigs +, n <= 60: groesster Rest {float(worstpost):.1e}")
    print(f"   E[eta_n | Zweig +] = n m mu, n <= 60: groesster Rest {float(worstmean):.1e}")
    [print("   " + r) for r in rows]
nw = 100000; z = np.zeros(nw); k = np.zeros(nw)
for n in range(60):
    up = rng.random(nw) < (1 + mM * z) / 2
    k += np.where(up, 1, -1); z = np.tanh(k * math.atanh(mM))
print(f"Simulation (m von M, 100000 Laeufe, n = 60): E|eta|/(n m mu) = {np.mean(np.abs(k)) / (60 * mM):.5f}; Anteil Zweig + = {np.mean(k > 0):.4f}")

# ---------------------------------------------------------------- Teil D
print("\n== Teil D: erzeugt der HC die Rate? ==")
Kp, Km = kraus_field(0.6, 0.6)
print("[K+, S(theta)] = 0:", nrm(Kp @ S(0.7) - S(0.7) @ Kp) < 1e-12, "| [K-, S(theta)] = 0:", nrm(Km @ S(0.7) - S(0.7) @ Km) < 1e-12)
Kp3, Km3 = kraus_field(math.tanh(1.2), -math.tanh(0.4))
print("ebenso fuer die Fassung 'wie die Tiefe':", nrm(Kp3 @ S(0.7) - S(0.7) @ Kp3) < 1e-12)
print("Wirkung der Tiefe: kappa = c sigma lambda; bei c = 0 ist kappa = 0 fuer jede Tiefe (kein HC-Ausgang ohne Rate).")
F0 = realfield("gemischt"); psi = Kp @ F0.astype(complex)
print("Phasenrate nach dem HC: Psi(t) = S(c t) Psi; d/dt der Phase auf P+ = -c H, auf P- = +c H, fuer jedes c, auch c = 0 (dann steht Psi).")

# ---------------------------------------------------------------- Teil E
print("\n== Teil E: Hand von G (Option 3 aus H343) ==")


def solve_generator(MB):
    """Alle reellen X mit [X, M_i] = M_(i+8) (i = 1..7), [X, M_8] = 0."""
    rows = []; rhs = []
    for i in range(1, 9):
        M = MB[i]
        # vec(X M - M X) mit vec zeilenweise: (I kron M^T) - (M kron I)
        rows.append(np.kron(I16, M.T) - np.kron(M, I16))
        rhs.append((MB[i + 8] if i < 8 else np.zeros((N, N))).ravel())
    Amat = np.vstack(rows); bvec = np.concatenate(rhs)
    x, *_ = np.linalg.lstsq(Amat, bvec, rcond=None)
    res = nrm(Amat @ x - bvec)
    _, s, vt = np.linalg.svd(Amat)
    null = [v.reshape(N, N) for v in vt[np.sum(s > 1e-9):]]
    return x.reshape(N, N), null, res


def unit_of(X, ref):
    Hx = np.real(sqrtm(X.T @ X))
    if np.linalg.matrix_rank(Hx, tol=1e-9) < N:
        return "entartet", "entartet"
    Ix = -X @ np.linalg.inv(Hx)
    out = []
    for P in (PK, PD):
        if nrm(P @ (Ix - ref) @ P) < 1e-8: out.append("+")
        elif nrm(P @ (Ix + ref) @ P) < 1e-8: out.append("-")
        else: out.append("?")
    return out[0], out[1]


for lab, MB, ref, refname, mirror in (("Linksmultiplikation (D_theta des Bestands)", LB, R8, "R8", G), ("Spiegelbild: Rechtsmultiplikation", RB, L8, "L8", K0 @ G @ K0)):
    X0, null, res = solve_generator(MB)
    # antisymmetrischer Teil des Nullraums: Koeffizienten cf mit sum_j cf_j (M_j + M_j^T) = 0
    anti = []
    if len(null):
        sym_part = np.array([(M + M.T).ravel() for M in null])          # (Dimension Nullraum) x 256
        _, s2, vt2 = np.linalg.svd(sym_part.T, full_matrices=True)       # Nullraum der Koeffizienten
        r2 = int(np.sum(s2 > 1e-9))
        anti = [sum(cf[j] * null[j] for j in range(len(null))) for cf in vt2[r2:]]
    print(f"{lab}: Rest der besten Loesung {res:.1e}; Nullraum (Kommutant von M_1..M_8) Dimension {len(null)}, davon antisymmetrisch {len(anti)}")
    print(f"   erwarteter Erzeuger loest: {nrm(mirror - X0 - sum(np.sum((mirror - X0) * M) / np.sum(M * M) * M for M in null)) < 1e-8 if len(null) else nrm(mirror - X0) < 1e-8}"
          f"; null enthaelt nur Vielfache der Eins: {all(nrm(M - M[0, 0] * I16) < 1e-9 for M in null)}")
    Xg = mirror
    uk, ud = unit_of(Xg, ref)
    print(f"   Polar-Einheit des antisymmetrischen Erzeugers bezueglich {refname}: Kern {uk}, Richtungen {ud}")
    for t in anti:
        for lamb in (0.3, -0.3, 5.0):
            uk, ud = unit_of(Xg + lamb * t / nrm(t) * 4, ref)
            print(f"   + {lamb:+.1f} * antisymmetrische Nullraum-Richtung: Kern {uk}, Richtungen {ud}")
uk, ud = unit_of(G, L8); print(f"G bezueglich L8: Kern {uk}, Richtungen {ud};", end=" ")
uk, ud = unit_of(K0 @ G @ K0, R8); print(f"KGK bezueglich R8: Kern {uk}, Richtungen {ud}")
print("K0 I_G K0 = -L8 (Zeit-Einheit des Spiegelbilds ist eine Linksmultiplikation):", nrm(K0 @ R8 @ K0 + L8) < 1e-12)
print("Familie A = alpha L8 + beta R8: Einheit auf dem Kern sign(-(alpha+beta)) R8, auf den Richtungen sign(-(beta-alpha)) R8")
cnt = 0; ok = 0
for _ in range(2000):
    al, be = rng.normal(size=2)
    uk, ud = unit_of(al * L8 + be * R8, R8)
    cnt += 1; ok += ((uk == ud) == (abs(be) > abs(al)))
print(f"   gemeinsame Einheit (bezueglich R8) <=> |beta| > |alpha|: {ok} von {cnt} Stichproben; G: alpha = -1/2, beta = -1")

# ---------------------------------------------------------------- Teil F
print("\n== Teil F (Bericht): Tiefe, die dem Schritt von M entspricht ==")
muM = math.atanh(mM)
print(f"mu = 2|kappa| = 2 c sigma |lambda|: Richtungen (|lambda| = 1/2): c sigma = {muM:.6f}; Kern (|lambda| = 3/2): c sigma = {muM / 3:.6f}")
print(f"Vergleichsliste (vorab): 1/2 ln 3 = {0.5 * math.log(3):.6f}; -ln beta_sym = {-math.log(BETA):.6f}; artanh beta_sym = {math.atanh(BETA):.6f}; beta_sym = {BETA}")
print(f"   c sigma (Richtungen) = 2 artanh beta_sym (Identitaet, kein Treffer); c sigma (Kern) = (2/3) artanh beta_sym")
