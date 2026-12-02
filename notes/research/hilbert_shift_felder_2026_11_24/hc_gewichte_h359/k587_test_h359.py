"""k587 (Test H359): Folgen die Gewichte des HC aus der Feldgleichung? Vorab: Vorab_H359_HC_Gewichte.md (Commit 684eaa7).
Konventionen wie k572 (H345). Aufruf: python k587_test_h359.py > k587_out.txt"""
import math
import numpy as np
from scipy.linalg import expm, null_space

rng = np.random.default_rng(587)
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
A8 = L8 @ G
Iop = R8
PK = np.zeros((N, N)); PK[[0, 8], [0, 8]] = 1; PD = I16 - PK
Jh = -1j * Iop; Pp = 0.5 * (I16 + Jh); Pm = 0.5 * (I16 - Jh)
nrm = lambda M: float(np.linalg.norm(M))
print("== Kontrollen ==")
print("L8 G = 1/2 + T8:", nrm(A8 - 0.5 * I16 - T8) < 1e-12, "| [L8, G] = 0:", nrm(L8 @ G - G @ L8) < 1e-12,
      "| Pp, Pm vertauschen mit A8:", nrm(Pp @ A8 - A8 @ Pp) < 1e-12, "| G = -i H auf Pp-Typ (Pp G = G Pp):", nrm(Pp @ G - G @ Pp) < 1e-12)

# ------------------------------------------------------------ Teil A
print("\n== Teil A (nicht blind): Gewichte aus der Erhaltung des Stroms im Mittel, ein Sektor ==")
worst = 0.0; worstN = 0.0; worstc = 0.0; mindet = 1e9
for _ in range(1000):
    NA, NB = rng.uniform(0.01, 3, size=2); kap = rng.uniform(-1.5, 1.5)
    z = (NA - NB) / (NA + NB); eta = math.atanh(z); mu = 2 * kap; m = math.tanh(mu)
    # eine lineare Gleichung: w tanh(eta+mu) + (1-w) tanh(eta-mu) = tanh eta
    den = math.tanh(eta + mu) - math.tanh(eta - mu)
    w = (math.tanh(eta) - math.tanh(eta - mu)) / den
    worst = max(worst, abs(w - (1 + m * z) / 2))
    Np, Nm = NA * math.exp(2 * kap) + NB * math.exp(-2 * kap), NA * math.exp(-2 * kap) + NB * math.exp(2 * kap)
    worstN = max(worstN, abs(w - Np / (Np + Nm)))
    # Norm-Fassung: c+^2 (e^{2k}, e^{-2k}) + c-^2 (e^{-2k}, e^{2k}) = (1, 1) auf dem A- und dem B-Block
    Mx = np.array([[math.exp(2 * kap), math.exp(-2 * kap)], [math.exp(-2 * kap), math.exp(2 * kap)]])
    if abs(kap) > 1e-3:
        cc = np.linalg.solve(Mx, [1, 1]); worstc = max(worstc, abs(cc[0] - 1 / (2 * math.cosh(2 * kap))), abs(cc[1] - cc[0]))
        mindet = min(mindet, abs(den))
print(f"Loesung der Stromgleichung minus (1 + m z)/2: groesster Rest {worst:.1e} (1000 Zufallszustaende)")
print(f"dieselbe Loesung minus Norm-Anteil N(+sigma)/(N(+sigma) + N(-sigma)): {worstN:.1e}")
print(f"Norm-Fassung: c+^2 = c-^2 = 1/(2 cosh 2 kappa): Rest {worstc:.1e}; kleinster Nenner der Stromgleichung {mindet:.2e} (eindeutig, solange kappa != 0)")
print("Gegenbeispiele: andere Gewichte verletzen die Erhaltung des Stroms:")
for name, wf in (("immer 1/2", lambda z, m: 0.5), ("(1 + z)/2", lambda z, m: (1 + z) / 2), ("(1 + m z)/2", lambda z, m: (1 + m * z) / 2),
                 ("(1 + tanh(mu/2) z)/2", lambda z, m: (1 + math.tanh(math.atanh(m) / 2) * z) / 2)):
    z, m = 0.3, 0.6; eta, mu = math.atanh(z), math.atanh(m); w = wf(z, m)
    print(f"   Gewicht {name:22s}: E[z'] - z = {w * math.tanh(eta + mu) + (1 - w) * math.tanh(eta - mu) - z:+.6f}")

# ------------------------------------------------------------ Teil B
print("\n== Teil B (blind): Erhaltungssaetze der Feldgleichung in der Ebene (x0, x8) ==")
# homogene Loesungen: d8 f = L8 d0 f. Bilinear: d0 <g, M f> + d8 <g, M' f> = 0 fuer alle Loesungen f, g
# <=> L8^T M' + M = 0 und M' L8 + M = 0  (aus d8<g,M'f> = <L8 d0 g, M' f> + <g, M' L8 d0 f>)
def cons_space():
    rows = []
    basis = []
    for i in range(N):
        for j in range(N):
            B = np.zeros((N, N)); B[i, j] = 1; basis.append(B)
    # Unbekannte: (M, M') als 512 Zahlen
    cols = []
    for k in range(2 * N * N):
        M = basis[k] if k < N * N else np.zeros((N, N)); Mp = basis[k - N * N] if k >= N * N else np.zeros((N, N))
        cols.append(np.concatenate([(L8.T @ Mp + M).ravel(), (Mp @ L8 + M).ravel()]))
    Amat = np.array(cols).T
    ns = null_space(Amat, rcond=1e-10)
    return [(v[:N * N].reshape(N, N), v[N * N:].reshape(N, N)) for v in ns.T]


sp = cons_space()
print(f"Dimension des Raums der Paare (M, M') mit d0 <g, M f> + d8 <g, M' f> = 0: {len(sp)}")
anti = max(nrm(L8 @ M + M @ L8) for M, _ in sp); rel = max(nrm(Mp + L8 @ M) for M, Mp in sp)
print(f"alle M antikommutieren mit L8: Rest {anti:.1e}; M' = -L8 M: Rest {rel:.1e}")
sym = sum(1 for _ in [0]); Ms = np.array([M.ravel() for M, _ in sp])
# Zerlegung nach Symmetrie
Psym = lambda M: 0.5 * (M + M.T); Pant = lambda M: 0.5 * (M - M.T)
rs = np.linalg.matrix_rank(np.array([Psym(M).ravel() for M, _ in sp]), tol=1e-9); ra = np.linalg.matrix_rank(np.array([Pant(M).ravel() for M, _ in sp]), tol=1e-9)
print(f"davon symmetrische M: {rs}, antisymmetrische M: {ra} (zusammen {rs + ra})")
comG = [nrm(M @ G - G @ M) for M, _ in sp]
print(f"vertauscht ein M != 0 des Raums mit G? kleinste Norm von [M, G] ueber die Basis: {min(comG):.3f}")
# Raum der M, die zusaetzlich mit G vertauschen
cols = [np.concatenate([(M @ G - G @ M).ravel()]) for M, _ in sp]
nsG = null_space(np.array(cols).T, rcond=1e-10)
print(f"Dimension der M im Raum, die mit G vertauschen (zeitlich konstante Dichte auf jedem Drehsinn): {nsG.shape[1]}")
cols = [np.concatenate([(M @ G + G @ M).ravel()]) for M, _ in sp]
nsGa = null_space(np.array(cols).T, rcond=1e-10)
print(f"Dimension der M im Raum, die mit G antivertauschen: {nsGa.shape[1]}")


def sol(F0, a, b, c, x0, x8):
    """reelle Loesung aus zwei Drehsinnen; liefert f, d0 f, die Anteile Ap, Bm"""
    Ap = expm(c * x0 * G) @ expm(c * x8 * A8) @ (a * F0); Bm = expm(-c * x0 * G) @ expm(-c * x8 * A8) @ (b * F0)
    return Ap + Bm, c * G @ Ap - c * G @ Bm, Ap, Bm


# Stroeme quer zur Wand auf Loesungen: zeitgemittelt, bei Tiefe +sigma und -sigma
print("Pruefung der Kontinuitaet auf einer Zufallsloesung (finite Differenzen):")
F0 = np.zeros(N); F0[1:8] = rng.normal(size=7); F0 /= np.linalg.norm(F0)
a, b, c = 1.0, 0.6, 1.0; h = 1e-5; worstC = 0.0
for M, Mp in sp[:6]:
    for g_is_d0 in (False, True):
        def dens(x0, x8, Q):
            f, d0, _, _ = sol(F0, a, b, c, x0, x8)
            g = d0 if g_is_d0 else f
            return g @ Q @ f
        x0, x8 = 0.3, 0.2
        r = (dens(x0 + h, x8, M) - dens(x0 - h, x8, M)) / (2 * h) + (dens(x0, x8 + h, Mp) - dens(x0, x8 - h, Mp)) / (2 * h)
        worstC = max(worstC, abs(r))
print(f"   d0 rho + d8 j auf der Loesung (auch mit g = d0 f): groesster Rest {worstC:.1e}")

print("Koennen die Stroeme j die Gewichte liefern? j bei +sigma und -sigma, zeitgemittelt, fuer mehrere Zustaende (a, b):")
ts = np.linspace(0, 4 * math.pi, 801)[:-1]      # Perioden: Richtungen 4 pi (Rate 1/2), Kern 4 pi/3


def jmean(M_, Mp_, F0_, a_, b_, x8_, g_is_d0):
    vals = []
    for t in ts:
        f, d0, _, _ = sol(F0_, a_, b_, 1.0, t, x8_)
        g = d0 if g_is_d0 else f
        vals.append(g @ Mp_ @ f)
    return float(np.mean(vals)), float(np.max(np.abs(np.array(vals) - np.mean(vals))))


sig = 0.35
best = (1e9, None)
for sector, F0s in (("Richtungen", F0), ("Kern", E[0])):
    lam = -0.5 if sector == "Richtungen" else 1.5
    mxdep = 0.0; mxz = 0.0; cnt = 0
    for idx, (M, Mp) in enumerate(sp):
        for g_is_d0 in (False, True):
            vals = {}
            for (a_, b_) in ((1.0, 1.0), (1.0, 0.5), (0.4, 1.0)):
                jp, _ = jmean(M, Mp, F0s, a_, b_, +sig, g_is_d0); jm, _ = jmean(M, Mp, F0s, a_, b_, -sig, g_is_d0)
                vals[(a_, b_)] = (jp, jm)
                mxdep = max(mxdep, abs(jp - jm))
            # haengt der gemittelte Strom vom Verhaeltnis a/b anders ab als a*b?
            j11 = vals[(1.0, 1.0)][0]
            if abs(j11) > 1e-9:
                cnt += 1
                mxz = max(mxz, abs(vals[(1.0, 0.5)][0] / j11 - 0.5), abs(vals[(0.4, 1.0)][0] / j11 - 0.4))
                # Abstand zur Zielaufteilung (1 + m z)/2 fuer (a, b) = (1, 0.5)
                jp, jm = vals[(1.0, 0.5)]
                z = (1 - 0.25) / (1 + 0.25); m = math.tanh(2 * sig * abs(lam))
                if abs(jp + jm) > 1e-12:
                    best = min(best, (abs(jp / (jp + jm) - (1 + m * z) / 2), (sector, idx, g_is_d0)), key=lambda t_: t_[0])
    print(f"   {sector}: zeitgemittelte Stroeme ungleich null in {cnt} von {2 * len(sp)} Faellen; groesster Unterschied j(+sigma) - j(-sigma): {mxdep:.1e}; "
          f"Abweichung von der Form j ~ a b: {mxz:.1e}")
print(f"   kleinster Abstand einer Aufteilung j(+)/(j(+) + j(-)) zur Zielzahl (1 + m z)/2: {best[0]:.4f} bei {best[1]} (Ziel verlangt < 1e-10)")
print("   Bedeutung: die zeitgemittelten Stroeme sind tiefenunabhaengig und proportional zu a b (gemischter Term), also auf beiden Seiten gleich: Aufteilung 1/2 : 1/2.")

# ------------------------------------------------------------ Teil C
print("\n== Teil C (blind): ganzes Feld, Normierung der zwei Schritte ==")
sigc = 0.2                                   # c sigma
U = lambda s: expm(s * sigc * A8) @ Pp + expm(-s * sigc * A8) @ Pm       # Schritt um +-sigma auf Psi (A-Typ, B-Typ)
Up, Um = U(+1), U(-1)
print("Kontrolle: U(+) U(-) = 1:", nrm(Up @ Um - I16) < 1e-12)
Sm = Up.conj().T @ Up + Um.conj().T @ Um
ev = np.linalg.eigvalsh(Sm)
print(f"U+^T U+ + U-^T U- hat die Eigenwerte {sorted(set(np.round(ev, 8)))}; 2 cosh(3 c sigma) = {2 * math.cosh(3 * sigc):.8f}, 2 cosh(c sigma) = {2 * math.cosh(sigc):.8f}")
print("   also keine Zahl c+^2 = c-^2 mit erhaltener Norm fuer alle gemischten Zustaende (zwei verschiedene Eigenwerte): Normierung ist ein Operator.")
# beste Zahlen c+^2, c-^2: Restnorm
Xm = np.array([(Up.conj().T @ Up).ravel(), (Um.conj().T @ Um).ravel()]).T
cs, res, *_ = np.linalg.lstsq(np.concatenate([Xm.real, Xm.imag]), np.concatenate([I16.ravel(), np.zeros(N * N)]), rcond=None)
print(f"   beste Zahlen: c+^2 = {cs[0]:.6f}, c-^2 = {cs[1]:.6f}; Rest ||c+^2 U+^T U+ + c-^2 U-^T U- - 1|| = {nrm(cs[0] * Up.conj().T @ Up + cs[1] * Um.conj().T @ Um - I16):.4f}")
w_, V_ = np.linalg.eigh(Sm); Nop = V_ @ np.diag(w_ ** -0.5) @ V_.conj().T
Kp, Km = Up @ Nop, Um @ Nop
print("Operator N = (U+^T U+ + U-^T U-)^(-1/2): K+^T K+ + K-^T K- = 1:", nrm(Kp.conj().T @ Kp + Km.conj().T @ Km - I16) < 1e-12,
      "| N ist Funktion von 1/2 + T8 (vertauscht mit PK, Pp):", nrm(Nop @ PK - PK @ Nop) + nrm(Nop @ Pp - Pp @ Nop) < 1e-12)


def kraus_field(mK, mD):
    def one(sgn):
        return sum(P @ (math.sqrt((1 + sgn * m_) / 2) * Pp + math.sqrt((1 - sgn * m_) / 2) * Pm) for P, m_ in ((PK, mK), (PD, mD)))
    return one(+1), one(-1)


# Lauf 1 verglich mit doppelter Staerke (mu = 4 kappa statt mu = 2 kappa; Fehler nur in dieser Vergleichszeile, siehe k587_out_lauf1.txt).
# Richtig: Kraus-Amplitude sqrt((1 + tanh mu)/2) ~ exp(mu/2), Schritt exp(kappa), also mu = 2 kappa = c sigma (1 + 2 T8): Kern 3 c sigma, Richtungen -c sigma.
for nm, (muK, muD) in {"laengs I (Kern mu, Richt. mu)": (sigc, sigc), "laengs G (Kern 3 mu, Richt. mu)": (3 * sigc, sigc),
                       "wie die Tiefe (Kern 3 mu, Richt. -mu)": (3 * sigc, -sigc)}.items():
    Kp2, Km2 = kraus_field(math.tanh(muK), math.tanh(muD))
    print(f"   Fassung {nm:40s}: ||K+ - K+(Fassung)|| = {nrm(Kp - Kp2):.2e}, ||K- - K-(Fassung)|| = {nrm(Km - Km2):.2e}")
print("Eindeutigkeit: jedes andere positive N' mit N' S N' = 1 und [N', S] = 0 ist N (S positiv, Wurzel eindeutig).")
wK = wD = wT = 0.0
for _ in range(200):
    psi = rng.normal(size=N) + 1j * rng.normal(size=N); psi /= np.linalg.norm(psi)
    def cur(v, P):
        return float(np.real(np.vdot(v, P @ Jh @ v)))
    def curH(v):
        Hop = 1.5 * PK + 0.5 * PD
        return float(np.real(np.vdot(v, Hop @ Jh @ v)))
    o = [Kp @ psi, Km @ psi]
    wK = max(wK, abs(sum(cur(v, PK) for v in o) - cur(psi, PK))); wD = max(wD, abs(sum(cur(v, PD) for v in o) - cur(psi, PD)))
    wT = max(wT, abs(sum(curH(v) for v in o) - curH(psi)))
print(f"Stroeme im Mittel erhalten (200 Zufallszustaende): Kern {wK:.1e}, Richtungen {wD:.1e}, Gesamtstrom mit Rate H (3/2, 1/2) {wT:.1e}")
psi = np.zeros(N, complex); psi[0] = 1 / math.sqrt(2); psi[1] = 1 / math.sqrt(2)      # reelles Feld, Kern und eine Richtung zu gleichen Teilen
pp = float(np.real(np.vdot(Kp @ psi, Kp @ psi)))
print(f"reelles gemischtes Feld (Kern und Richtung je zur Haelfte): p(+) = {pp:.12f} (1/2 erwartet); Kern-Anteil nach Ausgang +: "
      f"{float(np.real(np.vdot(Kp @ psi, PK @ Kp @ psi))) / pp:.6f} (vorher 0.5)")

# ------------------------------------------------------------ Teil D
print("\n== Teil D (Bericht): Kette aus dem reellen Feld mit den hergeleiteten Gewichten ==")
m = 0.5494056; mu = math.atanh(m)
print(f"erster Stoss aus z = 0: w+ = {(1 + m * 0) / 2} fuer jede Staerke m (H324, H356: fairer erster Stoss)")
p_same = [0.5 * (((1 + m) / 2) ** k + ((1 - m) / 2) ** k) * 2 for k in range(2, 7)]
# direkte Kette mit zustandsabhaengigem Gewicht
def run_prob(k):
    p = 1.0; eta = 0.0
    for _ in range(k):
        w = (1 + m * math.tanh(eta)) / 2; p *= w; eta += mu
    return 2 * p
print("Wahrscheinlichkeit, dass k Ausgaenge in Folge gleich sind (m = beta_sym): Kette", [round(run_prob(k), 8) for k in range(2, 7)],
      "; Gemisch aus H345", [round(v, 8) for v in p_same])
