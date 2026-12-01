"""k542 (Test H318): Tiefen-Erzeuger der Feldgleichung D_theta auf den Sedenionen.
Vorab: Vorab_H318_Tiefen_Erzeuger.md (Commit 45ade67). Produkt wie k253/k464: (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)).
Aufruf aus diesem Ordner: python3 k542_test_h318.py > k542_out.txt
"""
import numpy as np
from scipy.linalg import null_space

rng = np.random.default_rng(542)
N = 16
PHI = 0.0395773
TOL = 1e-12


def conj(x):
    y = -x.copy(); y[0] = x[0]; return y


def mul(x, y):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])


E = np.eye(N); I = np.eye(N)
LB = [np.array([mul(E[i], E[k]) for k in range(N)]).T for i in range(N)]
L8 = LB[8]


def uvec(t, p7):
    v = np.zeros(N); v[1:8] = np.cos(t) * p7; v[9:16] = np.sin(t) * p7; return v


def Lvec(v):
    return sum(v[i] * LB[i] for i in range(N))


THETAS = [0.0, np.pi / 12, np.pi / 6, np.pi / 4, np.pi / 3, 0.7]
dirs = [("e%d" % (i + 1), np.eye(7)[i]) for i in range(7)]
for r in range(20):
    p = rng.normal(size=7); dirs.append(("zuf%d" % r, p / np.linalg.norm(p)))

print("=== Teil A: Struktur in S ===")
print("L(e8)^2 = -1:", np.linalg.norm(L8 @ L8 + I) <= TOL, "; L(e8)^-1 = -L(e8)")
mx = {"Lu2": 0.0, "anti": 0.0, "M2": 0.0}; mxb = {"Lu2": 0.0, "anti": 0.0, "M2": 0.0}
for t in THETAS:
    for nm, p in dirs:
        Lu = Lvec(uvec(t, p))
        r1 = np.linalg.norm(Lu @ Lu + I)
        r2 = np.linalg.norm(L8 @ Lu + Lu @ L8)
        r3 = 0.0
        for _ in range(5):
            a, b = rng.normal(size=2)
            M = L8 @ (a * I + b * Lu)          # -L8^-1 = +L8
            r3 = max(r3, np.linalg.norm(M @ M + (a * a + b * b) * I))
        d = mxb if nm.startswith("e") else mx
        d["Lu2"] = max(d["Lu2"], r1); d["anti"] = max(d["anti"], r2); d["M2"] = max(d["M2"], r3)
print(f"Basisrichtungen (7 x {len(THETAS)} Winkel): |L(u)^2+1| <= {mxb['Lu2']:.1e}, |{{L(e8),L(u)}}| <= {mxb['anti']:.1e}, |M^2+(a^2+b^2)| <= {mxb['M2']:.1e}")
print(f"Zufallsrichtungen (20 x {len(THETAS)} Winkel): |L(u)^2+1| <= {mx['Lu2']:.1e}, |{{L(e8),L(u)}}| <= {mx['anti']:.1e}, |M^2+(a^2+b^2)| <= {mx['M2']:.1e}")
# Zusatz: zwei verschiedene innere Richtungen untereinander (Clifford-Bedingung der acht Einheiten von D_theta)
mc = 0.0
for t in THETAS:
    Ls = [Lvec(uvec(t, np.eye(7)[i])) for i in range(7)] + [L8]
    for i in range(8):
        for j in range(8):
            mc = max(mc, np.linalg.norm(Ls[i] @ Ls[j] + Ls[j] @ Ls[i] + 2 * (i == j) * I))
print(f"Clifford-Bedingung der acht Einheiten von D_theta (alle Paare, alle Winkel): Abweichung <= {mc:.1e}")

print("\n=== Teil B: x0 = i t ===")
mB = 0.0; mLin = 0.0; mOff = 0.0
for t in THETAS:
    for nm, p in dirs[:7] + dirs[7:12]:
        Lu = Lvec(uvec(t, p)).astype(complex)
        for _ in range(3):
            om, k = rng.normal(size=2)
            M = L8 @ (1j * om * I + k * Lu)
            mB = max(mB, np.linalg.norm(M @ M - (om * om - k * k) * I))
        # Lichtkegel: om = k
        k = rng.normal(); om = k
        M = L8 @ (1j * om * I + k * Lu)
        f0 = rng.normal(size=N) + 1j * rng.normal(size=N)
        # f = exp(i om t + k x) (1 + x8 M) f0 ; D f = d0 f + Lu dn f + L8 d8 f mit d0 = i om (x0 = it: d/dx0 -> Rate i om)
        for _ in range(50):
            tt, xn, x8 = rng.normal(size=3)
            ph = np.exp(1j * om * tt + k * xn)
            f = ph * (f0 + x8 * (M @ f0))
            Df = 1j * om * f + k * (Lu @ f) + L8 @ (ph * (M @ f0))
            mLin = max(mLin, np.linalg.norm(Df) / max(1.0, np.linalg.norm(f)))
print(f"|M^2 - (om^2 - k^2)| <= {mB:.1e}")
print(f"Lichtkegel om = k: Rest von D f fuer f = e^(i om t + k x_n)(1 + x8 M) f0, beliebiges f0, 50 Punkte je Fall: <= {mLin:.1e}")
print("Abseits: M^2 = q2 * 1 mit q2 = om^2 - k^2; Tiefenfluss cosh/sinh (q2 > 0) bzw. cos/sin (q2 < 0), Verhaeltnis tanh(q x8)/q bzw. tan(q x8)/q wie H276")

print("\n=== Teil C: Bindung an den Kern ===")
print("(i) reelle Null-Loesung: M^2 = -(a^2+b^2) < 0 fuer reelle (a,b) != 0  => keine (aus Teil A)")
f0 = (I - 1j * L8) @ E[0]
print("(ii) f0 = (1 - i L(e8)) 1 =", {i: complex(np.round(f0[i], 12)) for i in range(N) if abs(f0[i]) > 1e-12}, " |1-Anteil| : |e8-Anteil| =", abs(f0[0]) / abs(f0[8]), ", Phase", np.angle(f0[8] / f0[0]) / np.pi, "pi")
f0p = (I + 1j * L8) @ E[0]
print("     f0 = (1 + i L(e8)) 1 =", {i: complex(np.round(f0p[i], 12)) for i in range(N) if abs(f0p[i]) > 1e-12})
print("(iii) Symbol a + b L(u) + c L(e8) mit F im Kern, F = z + u_delta(p), z = (1 + e8)/sqrt2:")
p = np.zeros(7); p[0] = 1.0
senk = [np.eye(7)[1], np.eye(7)[3], (np.eye(7)[2] + np.eye(7)[5]) / np.sqrt(2)]
for lab, delta in (("Im-Sektor delta = pi/12 - phi", np.pi / 12 - PHI), ("Re-Sektor delta = pi/6 - phi", np.pi / 6 - PHI)):
    for kz, zsign in (("+45", 1.0), ("-45", -1.0)):
        F = (E[0] + zsign * E[8]) / np.sqrt(2) + uvec(delta, p)
        for tlab, t in (("theta = 0", 0.0), ("theta = 2 delta", 2 * delta)):
            for nlab, nn in [("n = p", p)] + [("n senkrecht %d" % i, s_) for i, s_ in enumerate(senk)]:
                Lu = Lvec(uvec(t, nn))
                A = np.stack([F, Lu @ F, L8 @ F], axis=1)          # 16 x 3, reell
                nsr = null_space(A, rcond=1e-10)
                sv = np.linalg.svd(A, compute_uv=False)
                nsc = null_space(A.astype(complex), rcond=1e-10)
                print(f"  {lab}, Kern {kz}, {tlab}, {nlab}: Singulaerwerte {np.round(sv, 4)}, Dimension der Loesungsmenge reell {nsr.shape[1]}, komplex {nsc.shape[1]}")

print("\n=== Teil D: Feldregel als Profil ===")
mD = 0.0; mD2 = 0.0
for t in THETAS:
    for nm, pp in dirs:
        Lu = Lvec(uvec(t, pp))
        w0, wn = rng.normal(size=2)
        # d0 f = w0 f, dn f = wn Lu f  =>  L8 d8 f = -(w0 + wn Lu Lu) f  =>  d8 f = L8 (w0 + wn Lu^2) f
        Md = L8 @ (w0 * I + wn * Lu @ Lu)
        mD = max(mD, np.linalg.norm(Md - (w0 - wn) * L8))
        mD2 = max(mD2, np.linalg.norm(Md @ Md + (w0 - wn) ** 2 * I))
print(f"Tiefen-Erzeuger = (w0 - wn) L(e8): Rest <= {mD:.1e}; Quadrat = -(w0 - wn)^2: Rest <= {mD2:.1e}; null nur als Null-Operator bei w0 = wn (keine Tiefenabhaengigkeit, kein linearer Fluss)")
