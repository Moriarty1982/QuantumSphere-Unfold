# k649 (H419): Sind Lage (S4) und Vorzeichen von delta ein Bit? T1-T3 gemaess Vorab_H419.md
# Aufruf aus diesem Ordner: python3 k649_lage_delta_h419.py > k649_out.txt
# T1: Definitionen aus k648 (vierte_richtung_seed_h418) kopiert (nur die noetigen Teile).
# T2/T3: k525_modell.py unveraendert importiert; lokale Kopie von mixing/full_model mit uebergebenem delta_nu (wie k647).
# Festlegungen: delta_e (Brannen-Phase des geladenen Sektors) geht in k525 nur ueber den Startwert des Massenfits ein
#   (Startwert d = +-START_D); Welten mit negiertem delta starten bei -START_D. delta_nu geht in Nhat und die Neutrinomassen ein.
#   Variante V1: a unveraendert; V2: a -> -a im Stoerterm. Welt-Bit s multipliziert den Stoerterm.
import os, sys, math, itertools, warnings
import numpy as np
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "abhaengigkeiten_modellgroessen_k525"))
import k525_modell as km  # noqa: E402

# ================================================================== T1 (aus k648)
def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
def basis(i): v = np.zeros(16); v[i] = 1.0; return v
TT = np.array([[mul_rek(basis(i), basis(j)) for j in range(16)] for i in range(16)])
def mul(x, y): return np.tensordot(x, TT, 1).T @ y
E8 = basis(8); e = [basis(i) for i in range(16)]
def u(th, q): return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])
Lm = np.array([mul(E8, basis(i)) for i in range(16)]).T; Rm = np.array([mul(basis(i), E8) for i in range(16)]).T
Gm = -0.5 * Lm - Rm
def com(a, b): return mul(a, b) - mul(b, a)
def idx(v): k = int(np.argmax(np.abs(v))); return k, int(np.sign(v[k]))
def algebra(n):
    edges = [(a, b) for a in range(n) for b in range(a + 1, n)]
    J = []
    for a, b in edges: M = np.zeros((n, n), complex); M[a, b] = 1j; M[b, a] = -1j; J.append(M)
    CF = {}
    for x in range(len(J)):
        for y in range(len(J)):
            if x == y: continue
            Cm = J[x] @ J[y] - J[y] @ J[x]
            CF[(x, y)] = [np.real(np.trace((1j * J[g]).conj().T @ Cm)) / 2.0 for g in range(len(J))]
    return edges, CF
ALG = {3: algebra(3)}
def resid(U, sigma, I2=2 * Gm):
    edges, CF = ALG[len(U)]
    Y = [0.5 * com(U[a], U[b]) for (a, b) in edges]
    Ls, Rs = [], []
    for (x, y), coef in CF.items():
        Ls.append(com(Y[x], Y[y])); Rs.append(sigma * sum(c * (I2 @ Y[g]) for g, c in enumerate(coef)))
    Ls, Rs = np.array(Ls), np.array(Rs)
    lam = np.sum(Ls * Rs) / np.sum(Rs * Rs)
    return float(np.sqrt(np.sum((Ls - lam * Rs) ** 2) / np.sum(Ls ** 2))), float(lam)
def loes(U):
    out = []
    for sg in (1, -1):
        r, lam = resid(U, sg)
        if r < 1e-9 and lam > 0: out.append(sg)
    return out
LINES = sorted({tuple(sorted((a, b, idx(mul(e[a], e[b]))[0]))) for a in range(1, 8) for b in range(1, 8) if a != b})
LINESET = set(LINES)
NONCOL = [t for t in itertools.combinations(range(1, 8), 3) if t not in LINESET]
def cases(trips):
    for t in trips:
        for perm in itertools.permutations(t):
            for sg in itertools.product((1, -1), repeat=3):
                yield tuple(s * e[i] for s, i in zip(sg, perm))
def fields_from(delta, trip): return [u(2 * np.pi * k / 3 - delta, trip[k]) for k in range(3)]
def L8(n): return np.array([mul(n, basis(i)) for i in range(16)]).T
def triple_w(t): return mul(mul(t[0], t[1]), t[2])
def lage_trip(t): return "G" if tuple(sorted(idx(q)[0] for q in t)) in LINESET else "N"
def asfield(v):
    a, b = v[:8], v[8:]
    big = a if np.linalg.norm(a) >= np.linalg.norm(b) else b
    q = big / np.linalg.norm(big); k = int(np.argmax(np.abs(q)))
    if q[k] < 0: q = -q
    c, s = a @ q, b @ q
    return float(np.arctan2(s, c)), q

NC, GC = list(cases(NONCOL)), list(cases(LINES))
print("=" * 100); print("H419 (k649): Lage und Vorzeichen von delta ein Bit?  (Vorab_H419.md)"); print("=" * 100)
PHI = km.P0["phi"]
print("\nT1 (Kontrolle): sigma*lambda = 2 l sin 6 delta, l = +1 (N), -1 (G); sigma*lambda = lambda der sigma=+1-Anpassung")
for dn, d in (("+pi/12", np.pi / 12), ("-pi/12", -np.pi / 12), ("+pi/4", np.pi / 4), ("-pi/4", -np.pi / 4)):
    res = []
    for lab, cs, l in (("(N)", NC, +1), ("(G)", GC, -1)):
        dev = 0.0; devr = 0.0; sig = set(); n = 0
        for t in cs:
            U = fields_from(d, t)
            r1, lam1 = resid(U, 1)
            dev = max(dev, abs(lam1 - l * 2 * np.sin(6 * d)))
            devr = max(devr, abs(r1 ** 2 - np.cos(6 * d) ** 2))
            sig.add(tuple(loes(U))); n += 1
        res.append(f"{lab} {n} Faelle: max|sigma*lambda - 2 l sin6d| = {dev:.2e}, max|Rest^2 - cos^2 6d| = {devr:.2e}, loes-Mengen {sorted(sig)}")
    print(f"  delta = {dn}: 2 sin 6 delta = {2*np.sin(6*d):+.6f}; " + " | ".join(res))
print("  Bild von L(n3), n3 = (n0 n1) n2, auf (N)-Faellen bei delta = +pi/12 (L voll = x -> n3 x): Lage des Bildes, sigma des Bildes, delta' des Bildes")
cnt = {}
for t in NC:
    n3 = triple_w(t); U0 = fields_from(np.pi / 12, t); Ui = [L8(n3) @ x for x in U0]
    fl = [asfield(v) for v in Ui]; qs = [f[1] for f in fl]
    ks = [idx(q)[0] for q in qs]
    lg = "G" if tuple(sorted(ks)) in LINESET else "N"
    th = [f[0] for f in fl]
    # delta' ueber alle Zuordnungen (mod pi), wie k648
    def red(x): y = (x + np.pi / 2) % np.pi - np.pi / 2; return np.pi / 2 if abs(y + np.pi / 2) < 1e-9 else y
    dps = set()
    for p in itertools.permutations(range(3)):
        ds = [red(2 * np.pi * p[k] / 3 - th[k]) for k in range(3)]
        if all(abs(red(ds[0] - x)) < 1e-8 for x in ds): dps.add(round(float(np.degrees(ds[0])), 4))
    key = (lage_trip(t), tuple(loes(U0)), lg, tuple(loes(Ui)), tuple(sorted(dps)))
    cnt[key] = cnt.get(key, 0) + 1
for k, v in cnt.items():
    print(f"   {v} Faelle: Original Lage {k[0]} sigma {list(k[1])} -> Bild Lage {k[2]} sigma {list(k[3])} delta' (Grad, mod 180) {list(k[4])}  [Original delta = 15]")

# ================================================================== T2
P0 = dict(km.P0)
MS = (P0["me"], P0["mmu"], P0["mtau"])

def solve_charged_d(P, masses, start_d):
    sq = np.sqrt(np.array(masses)); tgt = sq / sq[2]
    f = lambda q: np.sort(abs(np.linalg.eigvalsh(km.Cmat(q[0], q[1]) + P)))
    res = lambda q: (f(q)[:2] / f(q)[2] - tgt[:2]) / tgt[:2]
    r = least_squares(res, [1.0, start_d], xtol=1e-15, ftol=1e-15, gtol=1e-15)
    if np.max(abs(r.fun)) > 1e-9: raise RuntimeError("Massenfit gescheitert")
    ev, U = km.eig_sorted(km.Cmat(r.x[0], r.x[1]) + P)
    return r.x[0], r.x[1], abs(ev), U

def world(delta_e, delta_nu, s, variant):
    p = P0; x = p["phi"]
    kap = p["lam"] * 6 * math.sqrt(2 / 3) * math.sin(x / 2)
    a = math.radians(-p["a0"]) + (-1) * x / 2
    if variant == "V2": a = -a
    P = s * kap * (math.cos(a) * km.E1 + math.sin(a) * km.E2)
    start = km.START_D if delta_e > 0 else -km.START_D
    rho, d, ev, Ue = solve_charged_d(P, MS, start)
    mch = (ev / ev.max()) ** 2 * p["mtau"]
    Un = km.eig_sorted(km.Nhat(delta_nu, 1, p["K"]))[1]
    V = Ue.conj().T @ Un
    o = km.angles(V)
    J = float(np.imag(V[0, 0] * V[1, 1] * np.conj(V[0, 1]) * np.conj(V[1, 0])))
    # Neutrinomassen wie h227 mit uebergebenem delta_nu
    r = sorted(km.brannen(delta_nu, p["K"]), key=lambda v: v * v)
    q = np.array([v * v for v in r]); M = math.sqrt(p["dm31"] / (q[2] ** 2 - q[0] ** 2)); mnu = M * q * 1e3
    names = ["me", "mmu", "mtau", "m1", "m2", "m3", "s12", "s13", "s23", "dCP", "J"]
    vals = np.array([*mch, *mnu, o["s12"], o["s13"], o["s23"], o["dcp"], J])
    return dict(vals=vals, names=names, rho=rho, d=d, start=start)

DE0, DN0 = math.pi / 12 - PHI, math.pi / 6 - PHI
WORLDS = {"W0": (DE0, DN0, +1), "W1": (-DE0, -DN0, +1), "W2": (DE0, DN0, -1), "W3": (-DE0, -DN0, -1)}
print("\nT2: Welten (delta_e, delta_nu, s) x Varianten; Eingaben wie k525-Registerpunkt (phi, K, lam, a0, gemessene geladene Massen, dm31)")
print(f"  delta_e0 = pi/12 - phi = {DE0:.10f}; delta_nu0 = pi/6 - phi = {DN0:.10f}; START_D = {km.START_D:.10f}")
R = {}
with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    for vr in ("V1", "V2"):
        for w, (de, dn, s) in WORLDS.items():
            R[(w, vr)] = world(de, dn, s, vr)
hdr = ["m_e[MeV]", "m_mu[MeV]", "m_tau[MeV]", "m1[meV]", "m2[meV]", "m3[meV]", "s12", "s13", "s23", "dCP[deg]", "J"]
print("\n  Welt Var  s  d_start        d_gefunden     rho      | " + " | ".join(hdr))
for vr in ("V1", "V2"):
    for w in WORLDS:
        r = R[(w, vr)]; v = r["vals"]
        print(f"  {w}  {vr}  {WORLDS[w][2]:+d} {r['start']:+.8f} {r['d']:+.8f} {r['rho']:.8f} | " + " | ".join(f"{x:.10g}" for x in v))
print("  (d_gefunden: Phase d der Cmat(rho, d); mod 2pi gelesen. d_W0 =", f"{R[('W0','V1')]['d']:+.10f}", ")")
print("  d_gefunden(W1) + d_gefunden(W0) mod 2pi (V1):", f"{(R[('W1','V1')]['d'] + R[('W0','V1')]['d']) % (2*math.pi):.3e}",
      "| W3 + W2 (V1):", f"{(R[('W3','V1')]['d'] + R[('W2','V1')]['d']) % (2*math.pi):.3e}",
      "| W1 + W0 (V2):", f"{(R[('W1','V2')]['d'] + R[('W0','V2')]['d']) % (2*math.pi):.3e}",
      "| W3 + W2 (V2):", f"{(R[('W3','V2')]['d'] + R[('W2','V2')]['d']) % (2*math.pi):.3e}")

def conjvals(v):
    w = v.copy(); w[9] = (360.0 - v[9]) % 360.0; w[10] = -v[10]; return w
ENT = {}
for k, r in R.items(): ENT[f"{k[0]}{k[1]}"] = r["vals"]
for k, r in R.items(): ENT[f"conj({k[0]}{k[1]})"] = conjvals(r["vals"])
def same(a, b, tol=1e-9):
    for i, (x, y) in enumerate(zip(a, b)):
        dd = abs(x - y)
        if i == 9: dd = min(dd % 360.0, 360.0 - dd % 360.0)
        if dd > tol * max(abs(x), abs(y), 1e-12): return False
    return True
def maxdev(a, b):
    m = 0.0
    for i, (x, y) in enumerate(zip(a, b)):
        dd = abs(x - y)
        if i == 9: dd = min(dd % 360.0, 360.0 - dd % 360.0)
        m = max(m, dd / max(abs(x), abs(y), 1e-12))
    return m
names = list(ENT)
plain = [n for n in names if not n.startswith("conj")]
print("\n  Gleichheitsmatrix (1 = alle 11 Groessen relativ gleich auf 1e-9; dCP kreisfoermig mod 360):  Zeilen/Spalten:")
print("            " + " ".join(f"{n[:9]:>9}" for n in names))
for a in plain:
    print(f"  {a:>9} " + " ".join(f"{(1 if same(ENT[a], ENT[b]) else 0):>9d}" for b in names))
print("\n  W1 gegen W0, W2, W3 und konj(W0), konj(W2) (max. relative Abweichung):")
for vr in ("V1", "V2"):
    line = []
    for b in (f"W0{vr}", f"W2{vr}", f"W3{vr}", f"conj(W0{vr})", f"conj(W2{vr})"):
        line.append(f"{b}: {'GLEICH' if same(ENT['W1'+vr], ENT[b]) else 'verschieden'} (dev {maxdev(ENT['W1'+vr], ENT[b]):.2e})")
    print(f"   W1 {vr} | " + " | ".join(line))
print("\n  Klassen (Gleichheit auf 1e-9) ueber alle 16 Eintraege (8 Welten/Varianten, 8 konjugiert):")
cls = []
for n in names:
    for c in cls:
        if same(ENT[c[0]], ENT[n]): c.append(n); break
    else: cls.append([n])
for c in cls: print("   {" + ", ".join(c) + "}")
print("\nT3: Ist W1 (bzw. W3) die Konjugation von W0 (bzw. W2)?")
for vr in ("V1", "V2"):
    print(f"   {vr}: W1 = conj(W2)? {same(ENT['W1'+vr], ENT['conj(W2'+vr+')'])} (dev {maxdev(ENT['W1'+vr], ENT['conj(W2'+vr+')']):.2e}); "
          f"W1 = conj(W0)? {same(ENT['W1'+vr], ENT['conj(W0'+vr+')'])}; W3 = conj(W0)? {same(ENT['W3'+vr], ENT['conj(W0'+vr+')'])} (dev {maxdev(ENT['W3'+vr], ENT['conj(W0'+vr+')']):.2e}); "
          f"W1 = W0? {same(ENT['W1'+vr], ENT['W0'+vr])}")
print("Ende k649.")
