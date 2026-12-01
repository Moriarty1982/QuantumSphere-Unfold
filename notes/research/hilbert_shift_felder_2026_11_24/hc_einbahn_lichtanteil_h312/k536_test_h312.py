"""k536 (Test H312): Laeuft es beim HC nur in eine Richtung, und laeuft es ueber den Lichtanteil (s = 0)?
Vorab: Vorab_H312_HC_Einbahn_Lichtanteil.md (Commit 18f1b63). Wandprodukt wie k452/k535 (Vorzeichenfolge innen zuerst).
Aufruf aus diesem Ordner: python3 k536_test_h312.py > k536_out.txt   (Qiskit optional; ohne Qiskit wird die Kontrolle in C1 uebersprungen)
"""
import itertools
import numpy as np
from scipy.linalg import expm, null_space
from scipy.optimize import brentq

np.set_printoptions(linewidth=200, suppress=True, precision=6)
rng = np.random.default_rng(312)
P0 = 0.5 * np.log(3.0)
WIN = (0.549074, 0.549784)
BETA = 0.5494056
GAMMA = 1.8646998


def conj(x):
    y = -x.copy(); y[0] = x[0]
    return y


def mul(x, y, gs):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    g = gs[-1]; inner = gs[:-1]
    return np.concatenate([mul(a, c, inner) + g * mul(conj(d), b, inner), mul(d, a, inner) + mul(b, conj(c), inner)])


def LR(gs):
    dim = 2 ** len(gs)
    E = np.eye(dim)
    T = np.zeros((dim, dim, dim))
    for i in range(dim):
        for j in range(dim):
            T[i, j] = mul(E[i], E[j], gs)
    L = [np.einsum("i,ijk->kj", E[a], T) for a in range(dim)]
    R = [np.einsum("i,jik->kj", E[a], T) for a in range(dim)]
    return L, R, T


print("=" * 118)
print("H312 (k536)  Einseitigkeit am HC: Reihenfolge, Lichtanteile, Leiter, HC des Bestands als Operation, schwacher HC")
print("=" * 118)

# ------------------------------------------------------------------ Teil A
print("\nTeil A (nicht blind): Algebra")
GS = [-1, 1]
E4 = np.eye(4)
one, ei, ej = E4[0], E4[1], E4[2]
m2 = lambda a, b: mul(a, b, GS)
ek = m2(ej, ei)
ep = 0.5 * (one + ej); em = 0.5 * (one - ej)
npl = m2(m2(em, ei), ep); nmi = m2(m2(ep, ei), em)
print("  A1 Ordnungssatz (X antikommutiert mit j):")
for nm, X in (("i", ei), ("k", ek)):
    hin = m2(X, ep); rueck = m2(ep, X)
    print(f"    X = {nm}: X e+ = e- X e+: {np.allclose(hin, m2(m2(em, X), ep))};  e+ X = e+ X e-: {np.allclose(rueck, m2(m2(ep, X), em))};"
          f"  e+ X e+ = 0: {np.allclose(m2(m2(ep, X), ep), 0)};  X e+ + e+ X = X: {np.allclose(hin + rueck, X)};"
          f"  (X e+)^2 = 0: {np.allclose(m2(hin, hin), 0)}, (e+ X)^2 = 0: {np.allclose(m2(rueck, rueck), 0)}")
print(f"    X e+ fuer X = i: {m2(ei, ep)} = n+ = {npl};  e+ i = {m2(ep, ei)} = n- = {nmi}")
rev = lambda x: np.array([x[0], x[1], x[2], -x[3]])
worst = 0.0
for _ in range(200):
    a, b = rng.normal(size=4), rng.normal(size=4)
    worst = max(worst, np.abs(rev(m2(a, b)) - m2(rev(b), rev(a))).max())
print(f"  A2 Reversion (i, j fest, k -> -k) ist Antiautomorphismus (Rest {worst:.1e}); rev(n+) = n-: {np.allclose(rev(npl), nmi)}")

print("  A3 Spinorform des Feldes f = (E + iB).sigma/2: Nullfelder und Laufrichtung")
sx = np.array([[0, 1], [1, 0]], dtype=complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.array([[1, 0], [0, -1]], dtype=complex)
sig = [sx, sy, sz]
dot = lambda v: sum(v[a] * sig[a] for a in range(3))
worst_null = 0.0; worst_one = 0.0
for _ in range(200):
    Q, _ = np.linalg.qr(rng.normal(size=(3, 3)))
    if np.linalg.det(Q) < 0:
        Q[:, 2] *= -1
    n, e1, e2 = Q[:, 0], Q[:, 1], Q[:, 2]  # e1 x e2 = n
    f = 0.5 * dot(e1 + 1j * e2)  # E = e1, B = e2, E x B = n
    Pp = 0.5 * (np.eye(2) + dot(n)); Pm = 0.5 * (np.eye(2) - dot(n))
    worst_null = max(worst_null, np.abs(f @ f).max())
    worst_one = max(worst_one, np.abs(f - Pp @ f @ Pm).max())
print(f"    Nullfeld mit Laufrichtung n (E x B = n): f^2 = 0 (Rest {worst_null:.1e}); f = P+(n) f P-(n) (Rest {worst_one:.1e}), also einseitig ueber den Projektor laengs n")
J2 = sx; I2 = 1j * sz; K2 = J2 @ I2
print(f"    Woerterbuch: j = sigma_x (HC-Achse x), i = i sigma_z (B laengs z), k = j i = sigma_y: {np.allclose(K2, sy)}")
fplus = 0.5 * (sy + 1j * sz); fminus = 0.5 * (sy - 1j * sz)
np2 = 0.5 * (I2 - K2); nm2 = 0.5 * (I2 + K2)
print(f"    n+ = (i - k)/2 = -f(E = y, B = -z): {np.allclose(np2, -fminus)} (laeuft laengs -x);  n- = (i + k)/2 = f(E = y, B = +z): {np.allclose(nm2, fplus)} (laeuft laengs +x)")
print("    Feld mit E = y, B = t z (E senkrecht B): f = (1+t)/2 f(+x) + (1-t)/2 f(-x); Gegenwelle/Welle = (1-t)/(1+t)")
print("    Frame | t = |B|/|E| | Amplitude Gegenwelle/Welle | Energieanteil Gegenwelle | fliessender Anteil 2t/(1+t^2)")
for nm, t in (("R", 0.0), ("M", BETA), ("P", 1.0), ("T", 1 / BETA)):
    r = (1 - t) / (1 + t)
    print(f"      {nm} | {t:.6f} | {r:+.6f} | {r*r/(1+r*r):.6f} | {2*t/(1+t*t):.6f}")
print(f"    Kontrolle: (1-beta)/(1+beta) = exp(-2 artanh beta) = {np.exp(-2*np.arctanh(BETA)):.6f}; bei tanh p0 = 1/2: {(1-0.5)/(1+0.5):.6f} = 1/3")

# ------------------------------------------------------------------ Teil B
print("\nTeil B: Leiter (Fluss der HC-Einheit) und Einbahn-Erzeuger")
Lw, Rw, _ = LR(GS)
D = Lw[2] - Rw[2]
for eta in (0.3, -0.7):
    Fl = expm(eta * D / 2)  # Ad(exp(eta j / 2)): x -> exp(eta j/2) x exp(-eta j/2)
    a, b = Fl @ npl, Fl @ nmi
    print(f"  B1 Ad(exp(eta j/2)), eta = {eta:+.1f}: n+ -> {a @ npl / (npl @ npl):.6f} n+ (e^-eta = {np.exp(-eta):.6f}), n- -> {b @ nmi / (nmi @ nmi):.6f} n- (e^+eta = {np.exp(eta):.6f})")
print("     u = A n+ + B n-: B/A -> e^(2 eta) B/A; u^2 = -AB bleibt. Ausgezeichnete Sprosse |A| = |B| bei eta* = ln|A/B| / 2; fuer AB = 0 gibt es keine.")
print("  B2 diskrete Abbildungen auf der Hoehenlinie (t' = A + B t^2): t -> 1/t: (A, B) -> (-B, -A);  t -> -1/t: (A, B) -> (B, A);  t -> -t: (A, B) -> (-A, -B)")
A_, B_ = 1.0, 0.3
for nm, fwd, AB in (("1/t", lambda t: 1 / t, (-B_, -A_)), ("-1/t", lambda t: -1 / t, (B_, A_)), ("-t", lambda t: -t, (-A_, -B_))):
    t0 = 0.7; h = 1e-6
    tdot = A_ + B_ * t0 * t0
    tau0 = fwd(t0); taudot = (fwd(t0 + h * tdot) - fwd(t0 - h * tdot)) / (2 * h)
    bed = "aendert nur das Vorzeichen der Tiefe, keine Bedingung" if nm == "-t" else "invariant bis auf den Massstab nur fuer (B/A)^2 = 1"
    print(f"     t -> {nm:5s}: Rest der Regel an einer Stichprobe {abs(taudot - (AB[0] + AB[1] * tau0 * tau0)):.1e};  {bed}")
print("     Die Dehnung t -> lam t gibt (A, B) -> (lam A, B/lam): B/A -> B/(lam^2 A); invariant bis auf den Massstab nur fuer AB = 0")

print("  B3 alle Muster mit 2 bis 4 Waenden und aeusserer Spiegelwand: Eigenzerlegung von ad_e = L_e - R_e")
print("     Spalten: Muster | Eigenwerte (Vielfachheit) | dim{e x = -x, x e = +x} | dim{e x = +x, x e = -x} | max|x^2| in den Raeumen zu +-2 |"
      " Ableitungsdefekt von ad_e | max Aenderung von u^2 unter dem Fluss | max|L_x (1-C)|, max|C L_x| fuer x im Hin-Raum")
allK1 = True; nB = 0
for n in (2, 3, 4):
    for gs in itertools.product([-1, 1], repeat=n):
        if gs[-1] != 1:
            continue
        gs = list(gs); L, R, T = LR(gs); dim = 2 ** n; h = dim // 2; I = np.eye(dim)
        Le, Re = L[h], R[h]; Dd = Le - Re
        ev = np.linalg.eigvals(Dd)
        vals = sorted(set(np.round(ev.real, 6)))
        mult = {v: int(np.sum(np.abs(ev - v) < 1e-6)) for v in vals}
        imag = np.abs(ev.imag).max()
        Hin = null_space(np.vstack([Le + I, Re - I])); Rue = null_space(np.vstack([Le - I, Re + I]))
        Em2 = null_space(Dd + 2 * I); Ep2 = null_space(Dd - 2 * I)
        same = (Hin.shape[1] == Em2.shape[1]) and (Rue.shape[1] == Ep2.shape[1])
        wsq = 0.0
        for V in (Em2, Ep2):
            for _ in range(100):
                if V.shape[1] == 0:
                    continue
                x = V @ rng.normal(size=V.shape[1])
                wsq = max(wsq, np.abs(mul(x, x, gs)).max())
        # Ableitungsdefekt
        dd = 0.0
        for a in range(dim):
            for b in range(dim):
                dd = max(dd, np.abs(Dd @ T[a, b] - mul(Dd[:, a], I[b], gs) - mul(I[a], Dd[:, b], gs)).max())
        # u^2 unter dem Fluss (u = x+ + x-)
        du = 0.0
        if Em2.shape[1] and Ep2.shape[1]:
            for _ in range(50):
                u = Em2 @ rng.normal(size=Em2.shape[1]) + Ep2 @ rng.normal(size=Ep2.shape[1])
                u2 = mul(u, u, gs)
                for eta in (0.4, -0.9):
                    v = expm(eta * Dd / 2) @ u
                    du = max(du, np.abs(mul(v, v, gs) - u2).max())
        C = 0.5 * (I + Le)
        wop1 = wop2 = 0.0
        for _ in range(50):
            if Hin.shape[1] == 0:
                continue
            x = Hin @ rng.normal(size=Hin.shape[1])
            Lx = sum(x[a] * L[a] for a in range(dim))
            wop1 = max(wop1, np.abs(Lx @ (I - C)).max()); wop2 = max(wop2, np.abs(C @ Lx).max())
        ok = same and wsq < 1e-12 and imag < 1e-9
        allK1 &= ok; nB += 1
        mus = "(" + ",".join("+" if s > 0 else "-" for s in gs) + ")"
        print(f"     {mus:10s} | " + ", ".join(f"{v:+.0f} ({m})" for v, m in mult.items()) + f" | {Hin.shape[1]} | {Rue.shape[1]} | {wsq:.1e} | {dd:.1e} | {du:.1e} | {wop1:.1e}, {wop2:.1e}")
print(f"     Muster: {nB}; in allen gilt: Raum zu -2 = Hin-Raum, Raum zu +2 = Rueck-Raum, alle Elemente darin Null-Elemente: {allK1}")

print("  B4 (blind): Null-Elemente mit beiden Anteilen. Paarung <x+, x-> = Skalarteil von x+ x- + x- x+ zwischen Hin-Raum und Rueck-Raum")
print("     Spalten: Muster | Rang der Paarung | nicht skalarer Rest von x+x- + x-x+ | Beispiel u = x+ + x- mit Paarung 0: |u^2| | |L_u^2| | Rest von exp(s L_u) 1 - (1 + s u) bei s = p0 |"
      " Verhaeltnis |x-|/|x+| unter dem Fluss bei eta = -1, 0, +1")
allnull = True
for n in (2, 3, 4):
    for gs in itertools.product([-1, 1], repeat=n):
        if gs[-1] != 1:
            continue
        gs = list(gs); L, R, T = LR(gs); dim = 2 ** n; h = dim // 2; I = np.eye(dim)
        Dd = L[h] - R[h]
        Vm = null_space(Dd + 2 * I); Vp = null_space(Dd - 2 * I)
        Pm = np.zeros((Vm.shape[1], Vp.shape[1])); rest = 0.0
        for a in range(Vm.shape[1]):
            for b in range(Vp.shape[1]):
                w = mul(Vm[:, a], Vp[:, b], gs) + mul(Vp[:, b], Vm[:, a], gs)
                Pm[a, b] = w[0]; rest = max(rest, np.abs(w[1:]).max())
        rk = np.linalg.matrix_rank(Pm, tol=1e-10)
        mus = "(" + ",".join("+" if s_ > 0 else "-" for s_ in gs) + ")"
        if Vm.shape[1] < 2:
            print(f"     {mus:10s} | {rk} | {rest:.1e} | kein Beispiel: Hin- und Rueck-Raum sind je eine Gerade, Null-Kegel = die zwei Strahlen")
            continue
        xp = Vm @ rng.normal(size=Vm.shape[1])
        row = np.array([[(mul(xp, Vp[:, b], gs) + mul(Vp[:, b], xp, gs))[0] for b in range(Vp.shape[1])]])
        ker = null_space(row)
        xm = Vp @ (ker @ rng.normal(size=ker.shape[1]))
        u = xp + xm
        Lu = sum(u[a] * L[a] for a in range(dim))
        e1 = np.zeros(dim); e1[0] = 1
        r_exp = np.abs(expm(P0 * Lu) @ e1 - (e1 + P0 * u)).max()
        u2 = np.abs(mul(u, u, gs)).max(); Lu2 = np.abs(Lu @ Lu).max()
        rat = []
        for eta in (-1.0, 0.0, 1.0):
            v = expm(eta * Dd / 2) @ u
            cm = np.linalg.lstsq(Vm, v, rcond=None)[0]; cp = np.linalg.lstsq(Vp, v, rcond=None)[0]
            rat.append(np.linalg.norm(cp) / np.linalg.norm(cm))
        allnull &= (u2 < 1e-12)
        print(f"     {mus:10s} | {rk} | {rest:.1e} | {u2:.1e} | {Lu2:.1e} | {r_exp:.1e} | " + ", ".join(f"{q:.4f}" for q in rat))
print(f"     Ab drei Waenden gibt es Null-Elemente mit Hin- und Rueckanteil (u^2 = 0 in allen Beispielen: {allnull}); sie zeichnen eine Sprosse aus.")

# ------------------------------------------------------------------ Teil C
print("\nTeil C: der HC des Bestands als Operation")
i2 = np.array([[0.0, -1.0], [1.0, 0.0]]); j2 = np.diag([1.0, -1.0]); k2 = j2 @ i2
ep2 = np.diag([1.0, 0.0]); em2 = np.diag([0.0, 1.0])
np_ = em2 @ i2 @ ep2; nm_ = ep2 @ i2 @ em2


def comps(N):
    """Zerlegung einer spurfreien reellen 2x2-Matrix nach i, j, k"""
    return np.array([np.trace(N @ i2.T) / 2, np.trace(N @ j2.T) / 2, np.trace(N @ k2.T) / 2])


print("  C1 scharfer, nicht selektiver HC (Runde aus k395: Drehung um alpha, HC, Austausch der Staerke x)")
print("     In der HC-Basis ist die Drehung U = cos(alpha) + sin(alpha) i: Hinweg-Block e- U e+ = sin(alpha), Rueckweg-Block e+ U e- = -sin(alpha)")
print("     Kohaerent laeuft die Runde also in beide Richtungen gleich stark (reine Verdrehung, |B/A| = 1).")
print("     Gewichte je Runde bei Eingang (p+, p-) = ((1+b)/2, (1-b)/2): Hinweg p+ sin^2(alpha), Rueckweg p- sin^2(alpha), Rueckweg/Hinweg = (1-b)/(1+b)")
faelle = [("L0 (x = 1/3, alpha = pi/6)", 0.5, 1 / 3, np.pi / 6), ("L2 Fixpunkt", 0.5, 1 / 3, np.pi / 6), ("L3 Fixpunkt", 0.5, 1 / 3, np.pi / 6),
          ("Zustand von M (b = 1/gamma_L)", 1 / GAMMA, (1 - 1 / GAMMA) / (1 + 1 / GAMMA), np.arctan(np.sqrt((1 - 1 / GAMMA) / (1 + 1 / GAMMA))))]
for nm, b, x, al in faelle:
    pp, pm = (1 + b) / 2, (1 - b) / 2
    hin, rue = pp * np.sin(al) ** 2, pm * np.sin(al) ** 2
    bnach = np.cos(2 * al) * b  # nach Drehung und HC
    aust = x * (1 - bnach) / 2  # der Austausch hebt p- um diesen Betrag nach p+
    print(f"     {nm:30s}: b = {b:.6f}, Hinweg {hin:.6f}, Rueckweg {rue:.6f}, Rueckweg/Hinweg = {rue/hin:.6f}; Netto ueber den HC {hin-rue:.6f}, Rueckfuehrung durch den Austausch {aust:.6f}")
print(f"     Zum Vergleich: x von M = beta^2 = {BETA**2:.6f}; (1 - 1/gamma_L)/(1 + 1/gamma_L) = {(1-1/GAMMA)/(1+1/GAMMA):.6f}")
try:
    from qiskit import QuantumCircuit
    from qiskit.quantum_info import DensityMatrix, Operator
    import qiskit
    wq = 0.0
    Hd = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
    Pp = Hd @ np.diag([1, 0]) @ Hd; Pm = Hd @ np.diag([0, 1]) @ Hd
    for _ in range(100):
        b = rng.uniform(0, 1); al = rng.uniform(0, np.pi / 2)
        rho = 0.5 * (np.eye(2) + b * np.array([[0, 1], [1, 0]]))
        qc = QuantumCircuit(1); qc.ry(2 * al, 0)
        U = Operator(qc).data
        hin_q = np.trace(Pm @ U @ Pp @ rho @ Pp @ U.conj().T).real
        rue_q = np.trace(Pp @ U @ Pm @ rho @ Pm @ U.conj().T).real
        wq = max(wq, abs(hin_q - (1 + b) / 2 * np.sin(al) ** 2), abs(rue_q - (1 - b) / 2 * np.sin(al) ** 2))
        dm = DensityMatrix(rho).evolve(qc).data
        wq = max(wq, abs(np.trace(dm @ np.array([[0, 1], [1, 0]])).real - b * np.cos(2 * al)))
    print(f"     Qiskit {qiskit.__version__}: 100 zufaellige (b, alpha), groesste Abweichung der Gewichte und von b cos 2alpha: {wq:.1e}")
except Exception as exc:  # pragma: no cover
    print(f"     Qiskit-Kontrolle uebersprungen: {exc}")

print("  C2a schwacher HC, selektiv (kein Klick auf der Seite e-): Erzeuger  Gen = omega i - (kappa/2) e-")
for kap in (0.0, 1.0, 2.0, 4.0, 6.0):
    Gen = i2 - kap / 2 * em2
    N = Gen - np.trace(Gen) / 2 * np.eye(2)
    c = comps(N)
    psi = expm(P0 * Gen) @ np.array([1.0, 0.0])
    print(f"     kappa/omega = {kap:3.1f}: spurfreier Teil = {c[0]:+.3f} i {c[1]:+.3f} j {c[2]:+.3f} k, Quadrat {(N@N)[0,0]:+.4f}; Hinweg A = {N[1,0]:+.3f}, Rueckweg B = {-N[0,1]:+.3f};"
          f" Verhaeltnis von R aus bei Tiefe p0: {psi[1]/psi[0]:.6f}")
print(f"     am Null-Punkt kappa = 4 omega: N = omega (i + j), nicht n+ = (i - k)/2. Verhaeltnis von R aus = omega s/(1 + omega s) = {P0/(1+P0):.6f} bei s = p0 (nicht linear)")
rd = lambda kap: (lambda p: p[1] / p[0])(expm(P0 * (i2 - kap / 2 * em2)) @ np.array([1.0, 0.0]))
kl = brentq(lambda q: rd(q) - WIN[0], 0, 4); kh = brentq(lambda q: rd(q) - WIN[1], 0, 4); k0 = brentq(lambda q: rd(q) - P0, 0, 4)
print(f"     eingestellter Punkt (zaehlt nicht): Ablesung im Fenster fuer kappa/omega in [{min(kl,kh):.5f}; {max(kl,kh):.5f}], gleich p0 bei {k0:.5f}; dort Quadrat des spurfreien Teils {k0*k0/16-1:+.4f} (keine Null)")
print("     Suche ueber einseitige Daempfungen (kappa+, kappa-) auf beiden Seiten: kleinster Winkel des spurfreien Teils zum Strahl n+ (in Koordinaten i, j, k)")
best = 1e9; arg = None
for kp in np.linspace(0, 8, 81):
    for km in np.linspace(0, 8, 81):
        Gen = i2 - kp / 2 * ep2 - km / 2 * em2
        c = comps(Gen - np.trace(Gen) / 2 * np.eye(2))
        ang = np.degrees(np.arccos(np.clip(c @ comps(np_) / np.linalg.norm(c) / np.linalg.norm(comps(np_)), -1, 1)))
        if ang < best - 1e-12:
            best, arg = ang, (kp, km)
print(f"     kleinster Winkel {best:.4f} Grad (bei kappa+ = kappa-, erstes Auftreten {arg}); n+ wird nie erreicht, weil eine Daempfung nur j beitraegt und k fehlt")

print("  C2b schwacher HC, nicht selektiv (Dephasierung mit Rate Gamma): Scheibe (z, x): z' = -2 omega x, x' = 2 omega z - Gamma x")


def les_ns(Gam, s=P0):
    Ab = np.array([[0.0, -2.0], [2.0, -Gam]])
    z, x = expm(s * Ab) @ np.array([1.0, 0.0])
    return np.sqrt((1 - z) / (1 + z)), z, x


for Gam in (0.0, 1.0, 2.0, 4.0, 8.0, 40.0):
    r, z, x = les_ns(Gam)
    Ab = np.array([[0.0, -2.0], [2.0, -Gam]]); disc = Gam * Gam - 16
    print(f"     Gamma/omega = {Gam:5.1f}: {'schwingend' if disc < 0 else ('Grenzfall' if disc == 0 else 'kriechend')}; bei Tiefe p0: p-/p+ = {(1-z)/(1+z):.6f}, Wurzel = {r:.6f}; Raten Hin = Rueck (Dephasierung ist seitensymmetrisch)")
g0 = brentq(lambda q: les_ns(q)[0] - P0, 0, 40); gl = brentq(lambda q: les_ns(q)[0] - WIN[0], 0, 40); gh = brentq(lambda q: les_ns(q)[0] - WIN[1], 0, 40)
print(f"     eingestellter Punkt (zaehlt nicht): Wurzel-Ablesung im Fenster fuer Gamma/omega in [{min(gl,gh):.5f}; {max(gl,gh):.5f}], gleich p0 bei {g0:.5f}; Grenzfall waere 4")
N4 = np.array([[0.0, -2.0], [2.0, -4.0]]) + 2 * np.eye(2)
print(f"     Grenzfall Gamma = 4 omega: nilpotenter Teil {N4.tolist()}, Kern laengs (1, 1)/sqrt2 der Scheibe (45 Grad zwischen HC-Achse und Kohaerenz), nicht laengs einer HC-Seite")

print("  C3 der einseitige Kanal: Sprungoperator sqrt(gamma) n+ = sqrt(gamma) i e+ (HC, dann Schritt, nur auf dem Ausgang e+)")
Lj = np_
def lind(rho, gam=1.0):
    return gam * (Lj @ rho @ Lj.T - 0.5 * (Lj.T @ Lj @ rho + rho @ Lj.T @ Lj))
S = np.zeros((4, 4))
for a in range(4):
    Eb = np.zeros(4); Eb[a] = 1
    S[:, a] = lind(Eb.reshape(2, 2)).reshape(4)
for s in (0.1, P0, 1.0):
    rho = (expm(s * S) @ ep2.reshape(4)).reshape(2, 2)
    x = rho[1, 1] / rho[0, 0]
    print(f"     Tiefe s = {s:.6f}: p+ = {rho[0,0]:.6f} (e^-s = {np.exp(-s):.6f}), Gewichtsverhaeltnis p-/p+ = {x:.6f} (e^s - 1 = {np.exp(s)-1:.6f}), Wurzel {np.sqrt(x):.6f};"
          f"  Feldregel psi' = n+ psi zum Vergleich: Amplitude {s:.6f}, Gewicht {s*s:.6f}")
print(f"     bei s = p0: e^p0 - 1 = sqrt3 - 1 = {np.sqrt(3)-1:.6f}; Wurzel {np.sqrt(np.sqrt(3)-1):.6f}; beides ausserhalb des Fensters [{WIN[0]}; {WIN[1]}] und von beta^2 = {BETA**2:.6f}")
print(f"     noetige Tiefe fuer p-/p+ = beta^2: ln(1 + beta^2) = {np.log(1+BETA**2):.6f}; fuer Wurzel = p0: ln(1 + p0^2) = {np.log(1+P0**2):.6f}")
print("     Der Kanal ist einseitig, aber sein Gesetz ist exponentiell: Das Gewicht waechst linear nur in erster Ordnung, die Amplitude wie die Wurzel der Tiefe.")
print("     Linear in der Amplitude ist nur die nicht normierte Feldregel mit n+ selbst.")

# ------------------------------------------------------------------ Teil D
print("\nTeil D: Zahlen zum Fenster")
print("  B/A | eigener Gleichgewichtspunkt t* = 1/sqrt|B/A| | ln t* | in Leiterschritten (ln(1/beta) = 0,5989) jenseits von P | Abstand zu T in Schritten | Energieanteil der Gegenwelle (B/A)^2")
step = -np.log(BETA)
for nm, r in (("Fensterrand unten", -0.0042), ("Zaehlpostulat", 0.0018), ("Fensterrand oben", 0.0086), ("Spiegel-Lesart", -1.0), ("Verdrehung", 1.0)):
    ts = 1 / np.sqrt(abs(r))
    print(f"  {nm:18s} {r:+.4f} | {ts:9.4f} | {np.log(ts):.4f} | {np.log(ts)/step:.3f} | {np.log(ts)/step - 1:.3f} | {r*r:.2e}")
print(f"  Sprossen: M ln t = {np.log(BETA):+.4f}, P 0, T {np.log(1/BETA):+.4f}")

# ------------------------------------------------------------------ Teil E
print("\nTeil E: zweite Folge des Prinzips 'der Erzeuger zeichnet keine Sprosse aus' fuer G = -L(e)/2 - R(e) und S(theta) = exp(theta G)")
print("  Spalten: Muster | e^2 | max|[L_e, R_e]| | max|[L_e, G]| | max|[L_e, S(pi/6)]|")
wE = 0.0; nE = 0
for n in (2, 3, 4):
    for gs in itertools.product([-1, 1], repeat=n):
        gs = list(gs); L, R, T = LR(gs); h = 2 ** n // 2
        Le, Re = L[h], R[h]; G = -0.5 * Le - Re; Sth = expm(np.pi / 6 * G)
        c1 = np.abs(Le @ Re - Re @ Le).max(); c2 = np.abs(Le @ G - G @ Le).max(); c3 = np.abs(Le @ Sth - Sth @ Le).max()
        wE = max(wE, c1, c2, c3); nE += 1
        mus = "(" + ",".join("+" if s > 0 else "-" for s in gs) + ")"
        print(f"  {mus:10s} | {Le[0, h]:+.0f} | {c1:.1e} | {c2:.1e} | {c3:.1e}")
print(f"  Muster: {nE}; groesster Kommutator {wE:.1e}. G und S(theta) sind aus der aeusseren Einheit allein gebaut; sie zeichnen keine Sprosse aus, pruefen das Prinzip aber nicht unabhaengig.")

print("\nPruefgroessen")
print(f"  p0 = {P0:.6f}; Fenster {WIN}; beta_sym = {BETA}; 1/gamma_L = {1/GAMMA:.6f}")
