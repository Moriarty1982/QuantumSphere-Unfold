"""k570 (Test H343): Wie kann die Zeit im Modell fliessen, und folgen Richtung und Vorzeichen?
Vorab: Vorab_H343_Zeit_Fliessen.md (Commit 31e2083). Konventionen wie k551/k552 (G, S, C, K, Ports, Kraus-Operatoren).
Aufruf aus diesem Ordner: python k570_test_h343.py > k570_out.txt
"""
import math

import numpy as np
from scipy.linalg import expm, sqrtm

rng = np.random.default_rng(570)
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


E = np.eye(N)
TT = np.array([[mul(E[i], E[j]) for j in range(N)] for i in range(N)])
Lm = [TT[a].T.copy() for a in range(N)]; Rm = [TT[:, a].T.copy() for a in range(N)]
G = -0.5 * Lm[8] - Rm[8]
S = lambda t: expm(t * G)
C = np.diag([1.0] * 8 + [-1.0] * 8)
K = np.diag([1.0] + [-1.0] * 15)
KERN = [0, 8]; DIR = [i for i in range(N) if i not in KERN]
BETA = 0.5494056; PHI = 0.0395773407
nrm = lambda M: float(np.linalg.norm(M))

print("== Grundkontrollen ==")
print("G antisymmetrisch:", nrm(G + G.T) < 1e-12, "| C G C = -G:", nrm(C @ G @ C + G) < 1e-12,
      "| K G K = L8 + R8/2:", nrm(K @ G @ K - Lm[8] - 0.5 * Rm[8]) < 1e-12)
w2 = np.linalg.eigvalsh(-G @ G)
print("Spektrum von -G^2:", sorted(set(np.round(w2, 10))), "(Kern 9/4, Richtungen 1/4)")

# ---------------------------------------------------------------- Teil A
print("\n== Teil A: Traeger des Fliessens ==")


def field0(kind):
    f = np.zeros(N)
    if kind == "Kern":
        f[0] = 1.0
    elif kind == "Richtung":
        f[1:8] = rng.normal(size=7)
    else:
        f[:8] = rng.normal(size=8)
    return f / np.linalg.norm(f)


def flow_stats(a, b, c, F0, T, n=20001):
    ts = np.linspace(0.0, T, n)
    num = np.empty(n); den = np.empty(n)
    for i, t in enumerate(ts):
        Fp = S(c * t) @ F0; Fm = S(-c * t) @ F0
        F = a * Fp + b * Fm; Fd = c * (a * G @ Fp - b * G @ Fm); GF = G @ F
        num[i] = Fd @ GF; den[i] = GF @ GF
    v = np.divide(num, den, out=np.zeros(n), where=den > 1e-14)
    tm = lambda y: float(np.trapezoid(y, ts) / T)
    return num, den, tm(v), tm(num), tm(den)


c = 1.0
print("Feld F(t) = a S(ct) F0 + b S(-ct) F0, F0 reell (C F0 = F0), c = 1. z = (a^2-b^2)/(a^2+b^2).")
print("Strom j = <F', G F>;  Norm n = <G F, G F>;  v = j/n.  Mittel ueber volle Perioden (T = 8 pi).")
print(f"{'F0':9s} {'a':>6s} {'b':>6s} {'z':>8s} | {'j max-min':>10s} {'j/(c n0)':>10s} | {'<j>/<n>':>9s} {'<j/n>':>9s}")
restA_strom = 0.0; restA_quot = 0.0; restA_ratio = 0.0
for kind in ["Kern", "Richtung", "gemischt"]:
    F0 = field0(kind); n0 = (G @ F0) @ (G @ F0)
    for a, b in [(1, 0), (1, 0.2), (1, 0.5), (1, 0.9), (1, 1), (0.5, 1), (0, 1)]:
        z = (a * a - b * b) / (a * a + b * b)
        num, den, vm, jm, dm = flow_stats(a, b, c, F0, 8 * math.pi)
        jn = num / (c * n0 * (a * a + b * b))
        restA_strom = max(restA_strom, float(np.max(np.abs(jn - z))))
        restA_quot = max(restA_quot, abs(jm / dm - c * z))
        restA_ratio = max(restA_ratio, abs(vm - c * z))
        print(f"{kind:9s} {a:6.2f} {b:6.2f} {z:8.4f} | {np.ptp(num):10.2e} {jn.mean():10.6f} | {jm / dm:9.6f} {vm:9.6f}")
print(f"Rest Strom j/(c n0 (a^2+b^2)) - z (jeder Zeitpunkt): {restA_strom:.2e}")
print(f"Rest <j>/<n> - c z: {restA_quot:.2e}")
print(f"Rest <j/n> - c z (woertliche Fassung von K1): {restA_ratio:.2e}")
print("Reiner Sektor (Kern oder Richtung): <j/n> = c*sign(z) fuer z != 0 (Windung der Phase), 0 fuer z = 0.")
# Verhalten unter C
F0 = field0("gemischt"); a, b, t = 1.0, 0.4, 0.7
F = a * S(c * t) @ F0 + b * S(-c * t) @ F0
Fc = b * S(c * t) @ F0 + a * S(-c * t) @ F0
print("C F(t; a, b) = F(t; b, a):", nrm(C @ F - Fc) < 1e-12, " => z -> -z, Strom ungerade unter C.")
# pointwise formula single sector
F0 = field0("Richtung"); a, b = 1.0, 0.5; z = (a * a - b * b) / (a * a + b * b); q = 2 * a * b / (a * a + b * b)
ts = np.linspace(0, 3, 7)
dev = 0
for t in ts:
    Fp = S(t) @ F0; Fm = S(-t) @ F0; F_ = a * Fp + b * Fm; GF = G @ F_
    v = ((a * G @ Fp - b * G @ Fm) @ GF) / (GF @ GF)
    dev = max(dev, abs(v - z / (1 + q * math.cos(t))))
print(f"Reiner Richtungssektor: v(t) = c z / (1 + q cos(c t)), q = 2ab/(a^2+b^2): Rest {dev:.2e}")

# ---------------------------------------------------------------- Teil B
print("\n== Teil B: Pfeil (HC-Kette aus k551) ==")


def step(z, m):
    return (z + m) / (1 + m * z), (1 + m * z) / 2, (z - m) / (1 - m * z), (1 - m * z) / 2


# Kontrolle der Kraus-Operatoren
m = 0.6; a_, b_ = 0.8, 0.3
Kp = np.diag([math.sqrt((1 + m) / 2), math.sqrt((1 - m) / 2)]); Km = np.diag([math.sqrt((1 - m) / 2), math.sqrt((1 + m) / 2)])
v0 = np.array([a_, b_]) / math.hypot(a_, b_); z0 = v0[0] ** 2 - v0[1] ** 2
zp, wp, zm, wm = step(z0, m)
vp = Kp @ v0; vm_ = Km @ v0
print("Kraus-Kontrolle (z', Gewicht):", abs((vp[0] ** 2 - vp[1] ** 2) / (vp @ vp) - zp) < 1e-12, abs(vp @ vp - wp) < 1e-12,
      abs((vm_[0] ** 2 - vm_[1] ** 2) / (vm_ @ vm_) - zm) < 1e-12, abs(vm_ @ vm_ - wm) < 1e-12)
zz = np.linspace(-0.999, 0.999, 1999); mm = np.linspace(0.001, 0.999, 999)
Z, M = np.meshgrid(zz, mm)
ZP, WP, ZM, WM = step(Z, M)
dabs = WP * np.abs(ZP) + WM * np.abs(ZM) - np.abs(Z)
print("Martingal E[z'] - z: max |Rest|", f"{np.max(np.abs(WP * ZP + WM * ZM - Z)):.2e}")
print("E|z'| - |z| - max(m - |z|, 0): max |Rest|", f"{np.max(np.abs(dabs - np.maximum(M - np.abs(Z), 0))):.2e}")
print("Anteil des Gitters mit E|z'| > |z| (strikt, > 1e-12):", f"{np.mean(dabs > 1e-12):.4f}", "| mit E|z'| < |z|:", f"{np.mean(dabs < -1e-12):.4f}")
d2 = WP * ZP ** 2 + WM * ZM ** 2 - Z ** 2
form = M ** 2 * (1 - Z ** 2) ** 2 / (1 - M ** 2 * Z ** 2)
print("E[z'^2] - z^2 - m^2 (1-z^2)^2/(1-m^2 z^2): max |Rest|", f"{np.max(np.abs(d2 - form)):.2e}", "| min auf dem Gitter:", f"{d2.min():.3e} (> 0)")
h = lambda x: -(1 + x) / 2 * np.log((1 + x) / 2) - (1 - x) / 2 * np.log((1 - x) / 2)
dh = WP * h(ZP) + WM * h(ZM) - h(Z)
print("Entropie der Gewichte (1 +- z)/2: E[h(z')] - h(z): max auf dem Gitter", f"{dh.max():.3e} (< 0)")
print("Symmetrie z -> -z: max |d(z) - d(-z)| fuer |z|, z^2, h:",
      f"{np.max(np.abs(dabs - dabs[:, ::-1])):.1e} {np.max(np.abs(d2 - d2[:, ::-1])):.1e} {np.max(np.abs(dh - dh[:, ::-1])):.1e}")
mM = 2 * BETA / (1 + BETA ** 2)
print(f"Schritt des Materie-Frames: m = 2 beta/(1+beta^2) = {mM:.7f}")
print("Start z = 0: nach einem Schritt |z| = m sicher; zweiter Schritt: zurueck zu z = 0 mit Gewicht (1-m^2)/2 =", f"{(1 - mM ** 2) / 2:.6f}",
      "| weiter zu 2m/(1+m^2) =", f"{2 * mM / (1 + mM ** 2):.6f}", "mit Gewicht", f"{(1 + mM ** 2) / 2:.6f}")
# Simulation
for msim in [0.2, mM]:
    nw = 200000; z = np.zeros(nw); row = []
    for n in range(1, 41):
        up = rng.random(nw) < (1 + msim * z) / 2
        z = np.where(up, (z + msim) / (1 + msim * z), (z - msim) / (1 - msim * z))
        if n in (1, 2, 5, 10, 20, 40):
            row.append(f"n={n}: E|z|={np.mean(np.abs(z)):.4f} E z={np.mean(z):+.4f} P(z>0)={np.mean(z > 0):.4f} P(z=0)={np.mean(np.abs(z) < 1e-9):.4f}")
    print(f"Simulation m = {msim:.4f}, 200000 Laeufe aus z = 0:"); [print("   ", r) for r in row]

# ---------------------------------------------------------------- Teil C
print("\n== Teil C: Vorzeichen fuer alle Haende und beide Zweige ==")
gens = {"+G": G, "-G": -G, "+KGK": K @ G @ K, "-KGK": -K @ G @ K, "+L8": Lm[8], "-L8": -Lm[8], "+R8": Rm[8], "-R8": -Rm[8]}
ndir = np.zeros(N); ndir[1:8] = rng.normal(size=7); ndir /= np.linalg.norm(ndir)
kern = E[0]


def unit_name(I, idx):
    P = np.zeros((N, N)); P[idx, idx] = 1
    for nm, Mx in [("+R8", Rm[8]), ("-R8", -Rm[8])]:
        if nrm(P @ (I - Mx) @ P) < 1e-9:
            return nm
    return "?"


allneg = True; th = 0.3
print(f"{'Erzeuger':8s} {'I Kern':>7s} {'I Richt.':>8s} {'H Kern':>7s} {'H Richt.':>8s} | Phase/|theta| bzgl. eigener Einheit: Richt.(th>0) Richt.(th<0) Kern(th>0) Kern(th<0) | bzgl. festem R8: Richt.(th>0) Richt.(th<0)")
for nm, A in gens.items():
    H = np.real(sqrtm(A.T @ A)); I = -A @ np.linalg.inv(H)
    assert nrm(I @ I + np.eye(N)) < 1e-9 and nrm(A + I @ H) < 1e-9
    hk = H[0, 0]; hd = float(ndir @ H @ ndir)
    res = []
    for f in (ndir, kern):
        for sg in (+1, -1):
            F = expm(sg * th * A) @ f; Iown = sg * I
            res.append(math.atan2((Iown @ f) @ F, f @ F) / th)
    fix = [math.atan2((Rm[8] @ ndir) @ (expm(sg * th * A) @ ndir), ndir @ (expm(sg * th * A) @ ndir)) / th for sg in (1, -1)]
    allneg &= res[0] < 0 and res[1] < 0
    print(f"{nm:8s} {unit_name(I, KERN):>7s} {unit_name(I, DIR):>8s} {hk:7.3f} {hd:8.3f} | {res[0]:+.4f} {res[1]:+.4f} {res[2]:+.4f} {res[3]:+.4f} | {fix[0]:+.4f} {fix[1]:+.4f}")
print("Richtungsphase bezueglich der eigenen Zeit-Einheit in allen 16 Faellen negativ:", allneg)
print("Hinweis: Mit fester Einheit R8 wechselt das Vorzeichen mit Zweig und Erzeuger (letzte zwei Spalten).")

# ---------------------------------------------------------------- Teil D
print("\n== Teil D: Ist das i der Ladung die Zeit-Einheit I = R(e8)? ==")
for nmI, I in [("I = +R8", Rm[8]), ("I = -R8", -Rm[8]), ("I = +L8", Lm[8])]:
    print(nmI, "| [I, L7] = 0:", nrm(I @ Lm[7] - Lm[7] @ I) < 1e-12, "| [I, R7] = 0:", nrm(I @ Rm[7] - Rm[7] @ I) < 1e-12,
          "| {I, L7} = 0:", nrm(I @ Lm[7] + Lm[7] @ I) < 1e-12, "| {I, R7} = 0:", nrm(I @ Rm[7] + Rm[7] @ I) < 1e-12)
    for order, (X, Y) in [("I*L7, I*R7", (I @ Lm[7], I @ Rm[7])), ("L7*I, R7*I", (Lm[7] @ I, Rm[7] @ I))]:
        Q = 0.5 * np.eye(N) - X / 6 - Y / 3
        ev = np.linalg.eigvals(Q)
        vals = sorted(set((round(float(e.real), 6), round(abs(float(e.imag)), 6)) for e in ev))
        cnt = {v: int(sum(1 for e in ev if abs(e.real - v[0]) < 1e-5 and abs(abs(e.imag) - v[1]) < 1e-5)) for v in vals}
        print(f"   {order}: Q symmetrisch: {nrm(Q - Q.T) < 1e-12}; Eigenwerte (Re, |Im|): Anzahl ->", cnt)
# Kontrolle: abstraktes i (H140) auf C (x) S
Qc = 0.5 * np.eye(N) - (1j / 6) * Lm[7] - (1j / 3) * Rm[7]
evc = np.round(np.linalg.eigvals(Qc).real, 6)
print("Kontrolle abstraktes i (H140, Achse e7):", {float(v): int(np.sum(np.abs(evc - v) < 1e-5)) for v in sorted(set(evc))})

# ---------------------------------------------------------------- Teil E
print("\n== Teil E (Bericht): kohaerente Mischung von Mehrheit und Minderheit ==")
F0 = ndir; th2 = math.pi / 12
for lab, eps in [("eps = beta_sym (Amplituden b/a = (1-beta)/(1+beta))", BETA), ("eps = m = 2 beta/(1+beta^2) (nachtraeglich angesehen)", mM)]:
    a = 1.0; b = (1 - eps) / (1 + eps)
    F = a * S(2 * th2) @ F0 + b * S(-2 * th2) @ F0
    d_num = abs(math.atan2((Rm[8] @ F0) @ F, F0 @ F)); d_for = math.atan(eps * math.tan(th2))
    print(f"{lab}: delta_eff = {math.degrees(d_for):.4f} Grad (Formel), {math.degrees(d_num):.4f} Grad (Feld); phi_eff = pi/12 - delta_eff = {th2 - d_for:.7f}")
print(f"Register: pi/12 - phi = {math.degrees(th2 - PHI):.4f} Grad, phi = {PHI:.7f}")
eps_need = math.tan(th2 - PHI) / math.tan(th2)
b_need = (1 - math.sqrt(1 - eps_need ** 2)) / eps_need
print(f"Noetig waere eps = {eps_need:.6f}; als m gelesen: beta = {b_need:.6f} (beta_sym {BETA}, 1/2 ln 3 = {0.5 * math.log(3):.6f})")
