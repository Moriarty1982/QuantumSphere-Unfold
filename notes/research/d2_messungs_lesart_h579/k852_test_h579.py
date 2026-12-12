"""H579 (k852): D2 aus der Messungs-Lesart des Heisenberg-Kompensators. Vorab: Vorab_H579.md (Commit 9594402e).
Aufruf: python3 k852_test_h579.py > k852_out.txt   Konstruktion der Sedenionen wie k840."""
import numpy as np
nrm = np.linalg.norm; N = 16; TOL = 1e-10; rng = np.random.default_rng(852); deg = np.degrees
def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
E = np.eye(N); I = np.eye(N)
TT = np.array([[mul_rek(E[i], E[j]) for j in range(N)] for i in range(N)])
def mul(x, y): return np.tensordot(x, TT, 1).T @ y
L8 = np.array([mul(E[8], E[k]) for k in range(N)]).T; R8 = np.array([mul(E[k], E[8]) for k in range(N)]).T
C16 = np.diag([1.0] * 8 + [-1.0] * 8); JB = L8 @ C16; JL = np.linalg.inv(L8) @ R8; X = R8 @ C16
def ker(th): v = np.zeros(N); v[0] = np.cos(th); v[8] = np.sin(th); return v
def P(v): v = v / nrm(v); return np.outer(v, v)
def Phi(g, rho): C = (I + g) / 2; A = (I - g) / 2; return C @ rho @ C + A @ rho @ A
def dfc(psi, g): return float((psi @ psi) ** 2 - (psi @ g @ psi) ** 2)
CH = (("J_B", JB), ("X", X), ("J_L", JL))

print("=" * 100); print("H579a (exakt erwartet, nicht blind)"); print("=" * 100)
m1 = m2 = m3 = 0
for _ in range(200):
    v = rng.normal(size=N); v /= nrm(v); rho = P(v)
    for nm, g in CH:
        F = Phi(g, rho)
        m1 = max(m1, nrm(F - 0.5 * (rho + g @ rho @ g)))
        m2 = max(m2, abs(nrm(rho - F) ** 2 - 0.5 * dfc(v, g)))
        m3 = max(m3, abs(nrm(rho - F) ** 2 - 0.25 * nrm(g @ rho - rho @ g) ** 2))
print("a1 200 Zufallszustaende x 3 Kanaele: max||Phi - (rho + g rho g)/2|| = %.1e; max|Stoerung^2 - Defekt/2| = %.1e; max|Stoerung^2 - ||[g,P]||^2/4| = %.1e" % (m1, m2, m3))
m4 = m5 = m6 = 0
for _ in range(200):
    v = rng.normal(size=N); rho = P(v)
    tw = sum(g @ rho @ g for g in (I, JB, X, JL)) / 4
    m4 = max(m4, nrm(Phi(JB, Phi(X, rho)) - tw)); m5 = max(m5, nrm(Phi(X, Phi(JB, rho)) - tw))
    m6 = max(m6, nrm(Phi(JB, Phi(JB, rho)) - Phi(JB, rho)))
print("a2 Mittelung ueber Klein-Gruppe = Phi_B o Phi_X = Phi_X o Phi_B: %.1e, %.1e; Phi_B idempotent: %.1e" % (m4, m5, m6))
ths = np.linspace(0, np.pi, 3601); P45 = P(ker(np.pi / 4)); Pm45 = P(ker(-np.pi / 4)); r1 = r2 = r3 = r4 = 0; fix = []
for t in ths:
    rho = P(ker(t)); F = Phi(JB, rho); pp = (1 + np.sin(2 * t)) / 2
    r1 = max(r1, nrm(F - pp * P45 - (1 - pp) * Pm45)); r2 = max(r2, abs(F[0, 0] - 0.5) + abs(F[8, 8] - 0.5))
    r3 = max(r3, abs(ker(t) @ JB @ ker(t) - np.sin(2 * t))); r4 = max(r4, nrm(Phi(JL, rho) - rho))
    tw = sum(g @ rho @ g for g in (I, JB, X, JL)) / 4
    if nrm(tw - rho) < 1e-9: fix.append(round(float(deg(t)), 3))
print("a3 Kern: max||Phi_B(P_th) - p+ P45 - p- P-45|| = %.1e (p+- = (1 +- sin 2th)/2); Diagonale (1/2, 1/2): %.1e; Hoehe <J_B> = sin 2th: %.1e; Phi_L(P_th) = P_th: %.1e" % (r1, r2, r3, r4))
print("   reine Fixpunkte der Mittelung auf dem Kern (Grad, Raster 0,05): %s" % fix)
sel = max(nrm(P((I + JB) / 2 @ ker(t)) - P45) for t in ths if abs(np.sin(2 * t) + 1) > 1e-6)
print("a4 selektiv: behaltenes Stueck C_B|th> liegt fuer jedes th != -45 auf dem 45-Strahl: %.1e; Kern-Anteil des behaltenen Stuecks beliebiger psi auf 45: %.1e" % (
    sel, max(nrm(np.cross(np.r_[((I + JB) / 2 @ v)[[0, 8]], 0], [1, 1, 0])) for v in rng.normal(size=(50, N)))))
e = {(a, b): 0.25 * (I + a * JB) @ (I + b * JL) for a in (1, -1) for b in (1, -1)}
cnt = {k: 0 for k in e}
for k, Pr in e.items():
    for _ in range(20):
        v = Pr @ rng.normal(size=N); rho = P(v); tw = sum(g @ rho @ g for g in (I, JB, X, JL)) / 4; cnt[k] += nrm(tw - rho) < 1e-9
print("a5 Vektoren in den vier Charakter-Sektoren sind Fixpunkte der Mittelung (je 20 Stichproben):", {("%+d%+d" % k): int(c) for k, c in cnt.items()})
v = e[1, -1] @ rng.normal(size=N) + e[-1, -1] @ rng.normal(size=N); rho = P(v)
print("   Mischung zweier 7er-Sektoren ist kein Fixpunkt: Stoerung %.3f" % nrm(sum(g @ rho @ g for g in (I, JB, X, JL)) / 4 - rho))

print(); print("=" * 100); print("H579b Zahlen (nicht blind): Kern-Winkel auf den Hoehen der Frames (r70.1), K = 1/(3 cos^2 th)"); print("=" * 100)
bs = 0.5494056; eps = np.arctanh(bs); gL = np.cosh(2 * eps)  # gamma_L = cosh 2eps = (1 + beta^2)/(1 - beta^2), r70.1
print("beta_sym = %.7f, gamma_L = %.7f, tanh 2eps = %.6f" % (bs, gL, np.tanh(2 * eps)))
print("%-3s %10s %8s %22s %24s %14s" % ("Fr.", "b_C", "p+", "th (zwei Loesungen)", "K = 1/(3cos^2 th)", "Stoerung^2"))
for nm, b in (("R", 1.0), ("M", 1 / gL), ("P", 0.0), ("T", -1 / gL)):
    t1 = 0.5 * np.arcsin(b); t2 = np.pi / 2 - t1; ks = [1 / (3 * np.cos(t) ** 2) if abs(np.cos(t)) > 1e-12 else np.inf for t in (t1, t2)]
    print("%-3s %10.6f %8.4f %10.4f° %10.4f° %12.6f %12.6f %12.6f" % (nm, b, (1 + b) / 2, deg(t1), deg(t2), ks[0], ks[1], 0.5 * (1 - b ** 2)))
print("Dublett der Frame-Kugel: rho = (1 + b.sigma)/2, C = (1 + sigma_C)/2: Phi kippt (b_S, b_C, b_3) -> (0, b_C, 0); Stoerung^2 = (b_S^2 + b_3^2)/2")
sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.diag([1, -1]).astype(complex); m = 0
for _ in range(100):
    b = rng.normal(size=3); b /= nrm(b) * (1 + rng.random()); rho = (np.eye(2) + b[0] * sz + b[1] * sx + b[2] * sy) / 2
    C = (np.eye(2) + sx) / 2; A = (np.eye(2) - sx) / 2; F = C @ rho @ C + A @ rho @ A
    m = max(m, nrm(F - (np.eye(2) + b[1] * sx) / 2), abs(nrm(F - rho) ** 2 - (b[0] ** 2 + b[2] ** 2) / 2))
print("   100 Zufallszustaende: max Rest %.1e. M als reiner Zustand (b_C, b_3) = (1/gamma_L, tanh 2eps): Stoerung^2 = %.6f; R: 0" % (m, np.tanh(2 * eps) ** 2 / 2))

print(); print("=" * 100); print("H579c Generationsfelder (Erwartung notiert)"); print("=" * 100)
def u(th, q): return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])
TN = [E[1], E[2], E[4]]; TG = [E[1], E[2], mul(E[1], E[2])]; phi = 0.0395773
def Kof(sq): sq = np.abs(np.array(sq)); return float(np.sum(sq ** 2) / np.sum(sq) ** 2)
for lg, trip in (("N", TN), ("G", TG)):
    for dn, d in (("pi/12", np.pi / 12), ("pi/12-phi", np.pi / 12 - phi), ("pi/6", np.pi / 6)):
        U = [u(2 * np.pi * k / 3 - d, trip[k]) for k in range(3)]; h = np.array([x @ JB @ x for x in U]); pp = (1 + h) / 2; pm = (1 - h) / 2
        hx = np.array([x @ X @ x for x in U]); hl = np.array([x @ JL @ x for x in U])
        print("(%s) delta = %-9s <J_B> = %s  p+ = %s  Summe p+ = %.6f | <X> = %s <J_L> = %s" % (lg, dn, np.round(h, 6), np.round(pp, 6), pp.sum(), np.round(hx, 4), np.round(hl, 4)))
        print("      max|<J_B>_k - sin(2 delta - 4 pi k/3)| = %.1e;  ungestoerte Felder (Defekt < 1e-12): %s;  Defekte %s" % (
            max(abs(h[k] - np.sin(2 * d - 4 * np.pi * k / 3)) for k in range(3)), [k for k in range(3) if 1 - h[k] ** 2 < 1e-12], np.round(1 - h ** 2, 6)))
        print("      K: A1 (m ~ p+) %.9f  A2 (sqrt m ~ p+) %.9f  A3 (m ~ p-) %.9f  A4 (sqrt m ~ p-) %.9f" % (Kof(np.sqrt(pp)), Kof(pp), Kof(np.sqrt(pm)), Kof(pm)))
ds = np.linspace(0, np.pi, 20001); kk = np.array([[Kof(np.sqrt((1 + np.sin(2 * d - 4 * np.pi * np.arange(3) / 3)) / 2)), Kof((1 + np.sin(2 * d - 4 * np.pi * np.arange(3) / 3)) / 2)] for d in ds])
print("Abtastung delta in [0, pi]: A1/A3 K in [%.6f, %.6f]; A2/A4 K in [%.9f, %.9f]; kleinster Abstand zu 2/3: %.6f" % (kk[:, 0].min(), kk[:, 0].max(), kk[:, 1].min(), kk[:, 1].max(), np.abs(kk - 2 / 3).min()))
