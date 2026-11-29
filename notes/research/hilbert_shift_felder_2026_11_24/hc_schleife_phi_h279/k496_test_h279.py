"""k496 (Test H279): phi durch die HC-Schleife schicken.
Vorab: Vorab_H279_phi_durch_HC_Schleife.md (vor der Rechnung committet). Modelle: HC-Runde k395, Sektorpotentiale H225/H273.
Aufruf aus diesem Ordner: python3 k496_test_h279.py > k496_out.txt
"""
import math
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from qiskit import QuantumCircuit
from qiskit.quantum_info import DensityMatrix, Operator, Pauli, Kraus

X = math.pi / 12 - 0.2222220470731
SIG = 7.8e-7
W2 = 2 * SIG
XNU, SXNU = 0.04336, 0.00213
BSYM, GL = 0.5494056410, 1.8646997646
BLO, BHI = 0.549074, 0.549784
PI = math.pi

print("=" * 96)
print(f"Ziel x = {X:.10f}, W2 = +-{W2:.2e}; beta_sym = {BSYM}, m_W-Korridor [{BLO}; {BHI}], weit +-1 %")
print("=" * 96)

# ---------------------------------------------------------------- Teil A1/A2
print("\nTeil A1/A2 (nicht blind): Winkel-Schleife alpha = a0 + s phi -> L2-Fixpunkt b*(alpha) -> alpha' -> phi' = s(alpha' - a0)")


def L2_fix_iter(alpha, b0=0.3, n=4000):
    c = math.cos(2 * alpha)
    b = b0
    for _ in range(n):
        x = (1 - b) / (1 + b)
        b = (1 - x) * c * b + x
    return b


md, ok = 0, []
for al in np.linspace(0.05, 1.5, 30):
    with np.errstate(all="ignore"):
        try:
            bi = L2_fix_iter(al)
            if abs(bi - L2_fix_iter(al, b0=0.9, n=4001)) > 1e-9:
                bi = float("nan")
        except (OverflowError, ZeroDivisionError):
            bi = float("nan")
    if np.isfinite(bi) and 0 <= bi <= 1:
        md = max(md, abs(bi - 1 / (1 + 2 * math.sin(al))))
        ok.append(al)
print(f"  Kontrolle b*(alpha) = 1/(1 + 2 sin alpha) gegen Iteration: {len(ok)} von 30 Winkeln in [0,05; 1,5] konvergieren"
      f" (alpha bis {max(ok):.3f}, also cos 2alpha > 0), dort max Abweichung {md:.1e}; fuer groessere alpha zieht der Fixpunkt nicht an."
      f" Alle Fixpunkte unten haben alpha = a0 + s phi* = pi/6 (anziehend) oder liegen am Rand alpha = 0")


def bstar(al):
    return 1 / (1 + 2 * math.sin(al)) if 0 < al < PI / 2 else float("nan")


READ = {"R1": lambda b: math.atan(math.sqrt((1 - b) / (1 + b))), "R2": lambda b: math.acos(b) / 2}
A0 = {"0": 0.0, "pi/24": PI / 24, "pi/12": PI / 12, "pi/8": PI / 8, "pi/6": PI / 6, "pi/4": PI / 4}
fixA = []
for rn, rd in READ.items():
    for an, a0 in A0.items():
        for s in (+1, -1):
            F = lambda p: s * (rd(bstar(a0 + s * p)) - a0)
            g = lambda p: F(p) - p
            grid = np.linspace(1e-6, PI / 4 - 1e-6, 20001)
            vals = np.array([g(p) for p in grid])
            fps = []
            for i in range(len(grid) - 1):
                if np.isfinite(vals[i]) and np.isfinite(vals[i + 1]) and vals[i] * vals[i + 1] < 0:
                    r = brentq(g, grid[i], grid[i + 1], xtol=1e-15)
                    h = 1e-7
                    fps.append((r, (F(r + h) - F(r - h)) / (2 * h)))
            for r, d in fps:
                fixA.append((rn, an, s, r, d))
            txt = ", ".join(f"{r:.10f} ({r/PI:.6f} pi, F'={d:+.3f})" for r, d in fps) or "keiner in (0, pi/4)"
            print(f"  {rn} a0={an:6s} s={s:+d}: {txt}")
hitsA = [f for f in fixA if abs(f[3] - X) < W2]
nearA = min(fixA, key=lambda f: abs(f[3] - X)) if fixA else None
print(f"  Treffer in W2: {len(hitsA)}; naechster Fixpunkt {nearA[3]:.10f} ({nearA[0]} a0={nearA[1]} s={nearA[2]:+d}), Abstand {abs(nearA[3]-X)/SIG:.0f} sigma")
print("  Bahn von phi0 = x (R1, a0 = pi/6, s = +1):", end="")
p = X
for k in range(6):
    p = +1 * (READ["R1"](bstar(PI / 6 + p)) - PI / 6)
    print(f" {p:.3e}", end="")
print("  -> 0 (Hopf-Punkt alpha = pi/6, Startwert vergessen)")

# ---------------------------------------------------------------- Teil A3
print("\nTeil A3 (blind): phi als Stoerung der Schleife L3, stabiler Fixpunkt b*, beta(b*) = sqrt((1-b*)/(1+b*))")


def xr(b):
    return (1 - b) / (1 + b)


def step(v, var, phi):
    vx, vz = v
    b = min(max(vx, 1e-12), 1 - 1e-12)
    x = xr(b)
    al = math.atan(math.sqrt(x))
    th = math.asin(math.sqrt(x))
    if var == "V1":
        return ((1 - x) * math.cos(2 * al) * b + x * math.cos(2 * phi), 0.0)
    if var in ("V2+", "V2-"):
        a = al + (phi if var == "V2+" else -phi)
        return ((1 - x) * math.cos(2 * a) * b + x, 0.0)
    if var in ("V4+", "V4-"):
        t = th + (phi if var == "V4+" else -phi)
        xx = math.sin(t) ** 2
        return ((1 - xx) * math.cos(2 * al) * b + xx, 0.0)
    if var == "V3":
        c2, s2 = math.cos(2 * al), math.sin(2 * al)
        wx, wz = c2 * vx + s2 * vz, -s2 * vx + c2 * vz
        nx, nz = math.cos(2 * phi), math.sin(2 * phi)
        pr = wx * nx + wz * nz
        wx, wz = pr * nx, pr * nz
        return ((1 - x) * wx + x, (1 - x) * wz)
    raise ValueError


VARS = ["V1", "V2+", "V2-", "V3", "V4+", "V4-"]


def fixpoint(var, phi, n=3000):
    res = []
    for b0 in (0.1, 0.3, 0.5, 0.7, 0.9):
        v = (b0, 0.0)
        for _ in range(n):
            v = step(v, var, phi)
        res.append(v[0])
    if max(res) - min(res) > 1e-9:
        return float("nan")
    return float(np.mean(res))


def beta_of(b):
    return math.sqrt((1 - b) / (1 + b))


resA3 = {}
for var in VARS:
    b = fixpoint(var, X)
    be = beta_of(b)
    b0 = fixpoint(var, 0.0)
    resA3[var] = be
    tag = "KORRIDOR" if BLO <= be <= BHI else ("weit" if abs(be / BSYM - 1) < 0.01 else "-")
    print(f"  {var:4s}: b*(phi=0) = {b0:.10f}; b*(phi=x) = {b:.10f}, beta = {be:.7f}, beta/beta_sym - 1 = {be/BSYM-1:+.4%}  [{tag}]")
nstrict = sum(BLO <= v <= BHI for v in resA3.values())
nwide = sum(abs(v / BSYM - 1) < 0.01 for v in resA3.values())
print(f"  Treffer: Korridor {nstrict}, weit {nwide}")
rng = np.random.default_rng(279)
ctrl = rng.uniform(0.02, 0.06, 2000)
cs, cw = [], []
for ph in ctrl:
    bs = [beta_of(fixpoint(v, ph, n=600)) for v in VARS]
    cs.append(sum(BLO <= v <= BHI for v in bs))
    cw.append(sum(abs(v / BSYM - 1) < 0.01 for v in bs))
cs, cw = np.array(cs), np.array(cw)
print(f"  Kontrolle (2000 phi in [0,02; 0,06]): Anteil mit >= {nstrict} Korridor-Treffern {np.mean(cs >= max(nstrict,1)):.4f} (fuer >=1),"
      f" mit >= {max(nwide,1)} weiten Treffern {np.mean(cw >= max(nwide,1)):.4f}")
# welches phi braeuchte jede Variante fuer beta_sym (nur Bericht, angepasst)
print("  Bericht (angepasst, kein Test): phi, bei dem die Variante beta_sym traefe:")
for var in VARS:
    f = lambda ph: beta_of(fixpoint(var, ph, n=1500)) - BSYM
    gr = np.linspace(0.0, 0.6, 121)
    fv = [f(g) for g in gr]
    roots = [brentq(f, gr[i], gr[i + 1], xtol=1e-12) for i in range(len(gr) - 1)
             if np.isfinite(fv[i]) and np.isfinite(fv[i + 1]) and fv[i] * fv[i + 1] < 0]
    print(f"    {var:4s}: " + (", ".join(f"{r:.6f} ({r/X:.3f} x)" for r in roots) or "keins in [0; 0,6]"))

# Qiskit-Kontrolle der Runde (V2+, V3)
print("\n  Qiskit-Kontrolle: Runde als Schaltung/Kanal (Dichtematrix) gegen Bloch-Abbildung")
SW = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]], dtype=complex)
sx = np.array([[0, 1], [1, 0]], dtype=complex)
sz = np.array([[1, 0], [0, -1]], dtype=complex)


def qround(vx, vz, var, phi):
    b = vx
    x = xr(b)
    al = math.atan(math.sqrt(x)) + (phi if var == "V2+" else 0.0)
    nphi = phi if var == "V3" else 0.0
    rho = DensityMatrix(0.5 * (np.eye(2) + vx * sx + vz * sz))
    qc = QuantumCircuit(1)
    qc.ry(2 * al, 0)
    rho = rho.evolve(qc)
    n = math.cos(2 * nphi) * sx + math.sin(2 * nphi) * sz
    P = [(np.eye(2) + n) / 2, (np.eye(2) - n) / 2]
    rho = rho.evolve(Kraus(P))
    th = math.asin(math.sqrt(x))
    U = math.cos(th) * np.eye(4) + 1j * math.sin(th) * SW
    res = DensityMatrix(0.5 * (np.eye(2) + sx))
    full = res.tensor(rho).evolve(Operator(U))
    from qiskit.quantum_info import partial_trace
    r1 = partial_trace(full, [1])
    return float(np.real(r1.expectation_value(Pauli("X")))), float(np.real(r1.expectation_value(Pauli("Z"))))


mdq = 0
for var, cases in (("V2+", ((0.4, 0.0), (0.6, 0.0), (0.55, 0.0))), ("V3", ((0.4, 0.0), (0.6, 0.1), (0.5, -0.2)))):
    for vx, vz in cases:
        a = qround(vx, vz, var, X)
        bb = step((vx, vz), var, X)
        mdq = max(mdq, abs(a[0] - bb[0]))
print(f"  max |b_x(Qiskit) - b_x(Formel)| = {mdq:.1e} (V2+ auf der HC-Achse v_z = 0, V3 mit v_z != 0)")

# ---------------------------------------------------------------- Teil B
print("\nTeil B: Bricht der HC den Sektortausch?")
for nn, n in (("x", sx), ("z", sz), ("(x+z)/sqrt2", (sx + sz) / math.sqrt(2))):
    Pp = (np.eye(2) + n) / 2
    c = np.linalg.norm(sx @ Pp @ sx - Pp)
    print(f"  B0 Achse {nn:12s}: |S P+ S - P+| = {c:.3f}  ->  {'Tausch erhalten (auch selektiv)' if c < 1e-12 else 'selektiver Kollaps bricht den Tausch'}")
wneed = math.sqrt(2) / (math.tan(3 * X) - 1)
print(f"  B1 fuehrende Ordnung: tan 3phi* = 1 + sqrt2/w; phi* = x verlangt w = {wneed:.6f} (negativ: keine Wahrscheinlichkeit)")
for w in (1e-6, 1 / 3, 1.0, 3.0, 1e6):
    print(f"     w = {w:9.3g}: phi* = {math.atan(1+math.sqrt(2)/w)/3:.6f}  (pi/12 = {PI/12:.6f}, pi/6 = {PI/6:.6f})")

DG = np.linspace(0, 2 * PI, 8001)
SECT = {"Im": (+1.0, PI / 4), "Re": (-1.0, 0.0)}


def vmin(ap, chi, q):
    f = lambda d: -ap * np.cos(2 * (d - chi)) + q * np.cos(3 * d)
    v = f(DG)
    best = np.inf
    for k in np.argsort(v)[:10]:
        r = minimize_scalar(f, bounds=(DG[max(k - 1, 0)], DG[min(k + 1, len(DG) - 1)]), method="bounded", options={"xatol": 1e-12})
        best = min(best, r.fun)
    return best


def EB(phi, q, w):
    (a1, c1), (a2, c2) = SECT["Im"], SECT["Re"]
    return (w * vmin(a1, c1 + phi, q) + vmin(a2, c2 + phi, q)) / (1 + w)


WL = [("1 (nicht selektiv)", 1.0), ("(gL+1)/(gL-1)", (GL + 1) / (GL - 1)), ("(gL-1)/(gL+1)", (GL - 1) / (GL + 1)),
      ("3", 3.0), ("1/3", 1 / 3), ("1e-6", 1e-6), ("1e6", 1e6)]
hitB = False
for q in (-0.01, -0.0852):
    for wn, w in WL:
        ph = np.linspace(0, PI / 3, 481, endpoint=False)
        e = np.array([EB(p, q, w) for p in ph])
        i = int(np.argmin(e))
        r = minimize_scalar(lambda p: EB(p, q, w), bounds=(ph[i] - PI / 3 / 481, ph[i] + PI / 3 / 481), method="bounded",
                            options={"xatol": 1e-10})
        rel = abs(r.x - X) / X
        hitB |= rel < 0.01
        print(f"  B2 q={q:+.4f} w={wn:20s}: globales phi* = {r.x:.6f} ({r.x/PI:.5f} pi), Abstand zu x {rel:+.0%}")
print(f"  B2 Treffer innerhalb 1 %: {hitB}")

# ---------------------------------------------------------------- Teil C
print("\nTeil C: Bindet der HC die Sektoren? (fuehrende Ordnung, Einheit |q|)")
rng2 = np.random.default_rng(2791)
mo = 0
for _ in range(50):
    d1, d2 = rng2.uniform(0, 2 * PI, 2)
    v1 = np.array([1 + math.sqrt(2) * math.cos(d1 + 2 * PI * k / 3) for k in range(3)])
    v2 = np.array([1 + math.sqrt(2) * math.cos(d2 + 2 * PI * k / 3) for k in range(3)])
    o = v1 @ v2 / (np.linalg.norm(v1) * np.linalg.norm(v2))
    mo = max(mo, abs(o - math.cos((d1 - d2) / 2) ** 2))
print(f"  C1 Kontrolle O = cos^2((d1-d2)/2) (50 Zufallspaare): max Abweichung {mo:.1e}")


def eIm(a):
    return -1 - abs(np.cos(PI / 4 - 3 * a))


def eRe(b):
    return -1 - abs(np.sin(3 * b))


def O1(a, b):
    return np.cos(((PI / 12 - a) - (PI / 6 - b)) / 2) ** 2


def O2(a, b):
    return np.cos(2 * (a - b))


dI, dR = PI / 12 - X, PI / 6 - XNU
print(f"  Datenpunkt: delta_Im = {dI:.4f}, delta_Re = {dR:.4f}, O1 = {O1(X, XNU):.5f}; O1 maximal bei phi_Re - phi_Im = pi/12 = {PI/12:.4f}")
h = 1e-6
dO1 = (O1(X, XNU + h) - O1(X, XNU - h)) / (2 * h)
print(f"  dO1/dphi_Re am Datenpunkt = {dO1:+.4f} (> 0: Term -lambda O1 zieht phi_Re weiter weg, also Drift verstaerkt)")

A = np.linspace(-PI / 6, PI / 2, 1153)
Bg = A.copy()
AA, BB = np.meshgrid(A, Bg, indexing="ij")


def local_minima(E):
    out = []
    for i in range(1, E.shape[0] - 1):
        for j in range(1, E.shape[1] - 1):
            c = E[i, j]
            if c < E[i - 1, j] and c < E[i + 1, j] and c < E[i, j - 1] and c < E[i, j + 1] and \
               c < E[i - 1, j - 1] and c < E[i + 1, j + 1] and c < E[i - 1, j + 1] and c < E[i + 1, j - 1]:
                out.append((c, A[i], Bg[j]))
    return out


for nm, Of in (("C1", O1), ("C2", O2)):
    base = eIm(AA) + eRe(BB)
    Ov = Of(AA, BB)
    lk = None
    rep = None
    for lam in np.geomspace(0.01, 10, 61):
        mins = local_minima(base - lam * Ov)
        bound = [m for m in mins if abs(m[2] - m[1]) < 0.01]
        if bound and lk is None:
            lk = lam
            rep = sorted(bound)[0]
        if lam in (0.01,) or abs(lam - 1) < 0.06 or abs(lam - 10) < 1e-9:
            g = sorted(mins)[0]
            print(f"  {nm} lambda={lam:7.3f}: globales Minimum phi_Im={g[1]:.4f}, phi_Re={g[2]:.4f}, Delta={g[2]-g[1]:+.4f}; "
                  f"gebundene lokale Minima (|Delta|<0,01): {len(bound)}")
    if lk is None and nm == "C2":
        for lam in np.geomspace(10, 1000, 41):
            mins = local_minima(base - lam * Ov)
            bound = [m for m in mins if abs(m[2] - m[1]) < 0.01]
            if bound:
                rb = sorted(bound)[0]
                print(f"  C2 Bericht ausserhalb des Kriteriums: gebunden (|Delta|<0,01) erst ab lambda ~ {lam:.1f} |q|; "
                      f"phi_Im = {rb[1]:.4f}, phi_Re = {rb[2]:.4f}, Mittel {(rb[1]+rb[2])/2:.4f} (pi/8 = {PI/8:.4f})")
                break
    if lk is None:
        print(f"  {nm}: kein stabiles Gleichgewicht mit |Delta| < 0,01 fuer lambda in (0; 10] -> bindet nicht")
    else:
        print(f"  {nm}: bindet ab lambda_krit ~ {lk:.3f} |q|; dort phi_Im = {rep[1]:.4f}, phi_Re = {rep[2]:.4f}, "
              f"Mittel {(rep[1]+rep[2])/2:.4f} (pi/8 = {PI/8:.4f}, x = {X:.4f})")
