"""k552 (Test H325): Vorzeichen von delta_CP relativ zur Zeitrichtung des eigenen Zweigs (Anker Z).
Vorab: Vorab_H325_Delta_CP_Vorzeichen.md (Commit 97a0c5f). Sedenionen wie k550/k551, Pruefgleichung wie k510/k512 (eigene Fassung),
Registermodell k525. Aufruf aus diesem Ordner: python3 k552_test_h325.py > k552_out.txt
"""
import itertools
import math
import os
import sys

import numpy as np
from scipy.linalg import expm, polar

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "abhaengigkeiten_modellgroessen_k525"))
import k525_modell as km  # noqa: E402

rng = np.random.default_rng(552)
N = 16


def conj(x):
    y = -x.copy(); y[0] = x[0]; return y


def mul_rek(x, y):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])


E = np.eye(N); I16 = np.eye(N)
TT = np.array([[mul_rek(E[i], E[j]) for j in range(N)] for i in range(N)])


def mul(x, y):
    return np.tensordot(x, TT, 1).T @ y


L8 = np.array([mul(E[8], E[k]) for k in range(N)]).T
R8 = np.array([mul(E[k], E[8]) for k in range(N)]).T
G = -0.5 * L8 - R8
C = np.diag([1.0] * 8 + [-1.0] * 8)
KERN = [0, 8]; DIRS = [i for i in range(N) if i not in KERN]


def u(th, q):
    return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])


def S(t):
    return expm(t * G)


# ------------------------------------------------------------------------------------------- Teil A
print("=== Teil A: der Stoss in S als Fluss S(theta) = exp(theta G) aus dem reellen Feld ===")
worstK, worstD = 0.0, 0.0
for th in np.linspace(-1.2, 1.2, 25):
    z = S(th) @ E[0]
    worstK = max(worstK, np.linalg.norm(z - (np.cos(1.5 * th) * E[0] - np.sin(1.5 * th) * E[8])))
    for i in (1, 3, 6):
        for ph in (0.0, 2 * np.pi / 3, 4 * np.pi / 3):
            worstD = max(worstD, np.linalg.norm(S(th) @ u(ph, E[i]) - u(ph - th / 2, E[i])))
print(f"Kern: S(theta) 1 = cos(3 theta/2) - sin(3 theta/2) e8 (Rest {worstK:.1e}); Richtungen: S(theta) u(phi, n) = u(phi - theta/2, n) (Rest {worstD:.1e})")
print("  mit Feldern U_k = u(2 pi k/3 - delta, n_k) (H293) ist delta = +theta/2; Kernwinkel = -3 theta/2 = -3 delta")
worst = 0.0
for th in (0.2, np.pi / 6, np.pi / 3):
    for i in (1, 2, 4):
        for k in range(3):
            worst = max(worst, np.linalg.norm(C @ S(th) @ u(2 * np.pi * k / 3, E[i]) - S(-th) @ u(-2 * np.pi * k / 3, E[i])))
    worst = max(worst, np.linalg.norm(C @ S(th) @ E[0] - S(-th) @ E[0]))
print(f"C-Bild: C S(theta) [1; u(2 pi k/3, n)] = S(-theta) [1; u(-2 pi k/3, n)] (Rest {worst:.1e}): Zustand nach -theta = Spiegel des Zustands nach +theta, Kopien 1 und 2 umbenannt")
for lab, th in (("Im-Baum", np.pi / 6), ("Re-Baum", np.pi / 3)):
    for sg in (1, -1):
        z = S(sg * th) @ E[0]
        kw = math.degrees(math.atan2(z[8], z[0]))
        a = np.array([z[0] + math.cos(sg * th / 2 + 2 * np.pi * k / 3) for k in range(3)])
        Kk = np.sum(a * a) / np.sum(a) ** 2 if abs(np.sum(a)) > 1e-9 else float("nan")
        print(f"  {lab}: theta = {sg * math.degrees(th):+.0f} Grad: Kernwinkel {kw:+.1f} Grad, delta = {sg * math.degrees(th) / 2:+.1f} Grad; Wurzeln a_k = Re z + cos(delta + 2 pi k/3): {np.round(np.sort(a), 6)}, K = {Kk:.6f}")
print("  beide Baeume liegen auf demselben Fluss, bei demselben Vorzeichen von theta (pi/6 und pi/3)")

# ------------------------------------------------------------------------------------------- Teil B
print("\n=== Teil B: Polarzerlegung G = -I H ===")
Uo, H = polar(G)                 # G = Uo H, Uo orthogonal, H symmetrisch positiv semidefinit
Iop = -Uo
print(f"Reste: G + I H: {np.linalg.norm(G + Iop @ H):.1e}; I orthogonal: {np.linalg.norm(Iop @ Iop.T - I16):.1e}; I^2 + 1: {np.linalg.norm(Iop @ Iop + I16):.1e}; [I, H]: {np.linalg.norm(Iop @ H - H @ Iop):.1e}")
for lab, M in (("+L(e8)", L8), ("-L(e8)", -L8), ("+R(e8)", R8), ("-R(e8)", -R8)):
    print(f"  |I - ({lab})| = {np.linalg.norm(Iop - M):.1e}")
print(f"Spektrum von H: Kern {np.round(np.linalg.eigvalsh(H[np.ix_(KERN, KERN)]), 12)}, Richtungen {sorted(set(np.round(np.linalg.eigvalsh(H[np.ix_(DIRS, DIRS)]), 12)))}; "
      f"Kopplung Kern-Richtungen {np.linalg.norm(H[np.ix_(KERN, DIRS)]):.1e}")
worst = max(np.linalg.norm(S(t) - expm(-t * Iop @ H)) for t in (0.3, 1.0, 2.2))
print(f"S(theta) = exp(-theta I H) (Rest {worst:.1e}): fuer wachsendes theta laufen Kern und Richtungen bezueglich I mit positiver Frequenz (3/2 und 1/2)")
print("Vergleich der vier Einheiten: G = -I' H' mit H' = I' G")
for lab, M in (("+L(e8)", L8), ("-L(e8)", -L8), ("+R(e8)", R8), ("-R(e8)", -R8)):
    Hp = M @ G
    ek = np.linalg.eigvalsh((Hp[np.ix_(KERN, KERN)] + Hp[np.ix_(KERN, KERN)].T) / 2); ed = np.linalg.eigvalsh((Hp[np.ix_(DIRS, DIRS)] + Hp[np.ix_(DIRS, DIRS)].T) / 2)
    print(f"  I' = {lab}: Frequenz im Kern {ek[0]:+.2f}, auf den Richtungen {ed[0]:+.2f}  -> {'beide positiv' if ek[0] > 0 and ed[0] > 0 else ('beide negativ' if ek[0] < 0 and ed[0] < 0 else 'gegensinnig')}")
Uc, Hc = polar(C @ G @ C)
print(f"Spiegel: C G C = -G; Polarfaktor von -G: I_Spiegel = -I (Rest {np.linalg.norm(-Uc + Iop):.1e}). Im Spiegelzweig laeuft der Fluss mit -theta; seine positive Einheit ist -I.")

# ------------------------------------------------------------------------------------------- Teil C
print("\n=== Teil C: Phase der Richtungen im Zustand nach +theta, in Einheiten von I und von -I ===")
th = np.pi / 6
x0 = u(2 * np.pi / 3, E[2]); x1 = S(th) @ x0
for lab, M in (("I = R(e8)", Iop), ("-I = L(e8) auf den Richtungen", -Iop)):
    # x1 = cos(d) x0 + sin(d) M x0
    d = math.atan2(x1 @ (M @ x0), x1 @ x0)
    print(f"  bezueglich {lab}: U = exp(delta M) U(0) mit delta = {math.degrees(d):+.4f} Grad (theta/2 = {math.degrees(th)/2:.1f} Grad)")
z1 = S(th) @ E[0]
print(f"  Kern bezueglich I: Winkel {math.degrees(math.atan2(z1 @ (Iop @ E[0]), z1 @ E[0])):+.1f} Grad (= -3 theta/2); Kern und Richtungen laufen bezueglich I gleichsinnig")

# ------------------------------------------------------------------------------------------- Teil D
print("\n=== Teil D: Woerterbuch zur Matrix (Pruefgleichung H269/H293, eigene Fassung) ===")


def com(a, b):
    return mul(a, b) - mul(b, a)


def algebra3():
    edges = [(0, 1), (1, 2), (0, 2)]
    Jm = []
    for a, b in edges:
        M = np.zeros((3, 3), complex); M[a, b] = 1j; M[b, a] = -1j; Jm.append(M)
    CF = {}
    for x in range(3):
        for y in range(3):
            if x == y:
                continue
            Cm = Jm[x] @ Jm[y] - Jm[y] @ Jm[x]
            coef = [np.real(np.trace((1j * Jm[g]).conj().T @ Cm)) / 2.0 for g in range(3)]
            assert np.allclose(sum(c * 1j * Jm[g] for g, c in enumerate(coef)), Cm)
            CF[(x, y)] = coef
    return edges, CF


EDGES, CF = algebra3()


def loes(U, Ialg):
    Y = [0.5 * com(U[a], U[b]) for (a, b) in EDGES]
    out = []
    for sg in (1, -1):
        Ls, Rs = [], []
        for (x, y), coef in CF.items():
            Ls.append(com(Y[x], Y[y])); Rs.append(sg * sum(c * (Ialg @ Y[g]) for g, c in enumerate(coef)))
        Ls, Rs = np.array(Ls), np.array(Rs)
        lam = np.sum(Ls * Rs) / np.sum(Rs * Rs)
        r = float(np.sqrt(np.sum((Ls - lam * Rs) ** 2) / np.sum(Ls ** 2)))
        if r < 1e-9 and lam > 0:
            out.append(sg)
    return out


def idx(v):
    k = int(np.argmax(np.abs(v))); return k


LINES = sorted({tuple(sorted((a, b, idx(mul(E[a], E[b]))))) for a in range(1, 8) for b in range(1, 8) if a != b})
NONCOL = [t for t in itertools.combinations(range(1, 8), 3) if t not in LINES]


def cases(trips):
    for t in trips:
        for perm in itertools.permutations(t):
            for sg in itertools.product((1, -1), repeat=3):
                yield tuple(s * E[i] for s, i in zip(sg, perm))


print(f"Lagen: {len(LINES)} Geraden, {len(NONCOL)} Tripel ohne Gerade; Faelle (N): {len(NONCOL) * 48}, (G): {len(LINES) * 48}")
ST = S(np.pi / 6); STm = S(-np.pi / 6)
sig = {}
for zlab, SS in (("Zustand nach +pi/6", ST), ("Spiegelzustand nach -pi/6", STm)):
    for ilab, Ialg in (("Flavor-i = I = R(e8)", Iop), ("Flavor-i = -I", -Iop)):
        row = []
        for lab, trips in (("(N)", NONCOL), ("(G)", LINES)):
            cnt = {}
            for trip in cases(trips):
                U = [SS @ u(2 * np.pi * k / 3, trip[k]) for k in range(3)]
                key = str(loes(U, 2 * (Ialg @ np.diag([0.0 if i in KERN else 1.0 for i in range(N)])) / 2 * 1.0))
                cnt[key] = cnt.get(key, 0) + 1
            row.append(f"{lab} {cnt}")
            if lab == "(N)" and len(cnt) == 1:
                sig[(zlab, ilab)] = int(list(cnt)[0].strip("[]"))
        print(f"  {zlab}, {ilab}: " + ";  ".join(row))
print("  (Flavor-i wirkt in der Pruefgleichung auf Stroeme, die auf den Richtungen liegen; dort ist I = R(e8) = -L(e8) = -2G)")

print("\nRegistermodell k525 mit (sign(delta_e), s) aus dem Woerterbuch; delta_e und J in Einheiten des jeweiligen Flavor-i, dann umgerechnet auf I")
p = dict(km.P0)
orig = dict(Cmat=km.Cmat)


def modell(sign_delta, s):
    km.Cmat = (lambda rho, d: orig["Cmat"](rho, -d)) if sign_delta < 0 else orig["Cmat"]
    try:
        return km.full_model(p, s=s)
    finally:
        km.Cmat = orig["Cmat"]


res = []
for zlab, thsign in (("Zustand nach +pi/6", +1), ("Spiegelzustand nach -pi/6", -1)):
    for ilab, fac in (("Flavor-i = I = R(e8)", +1), ("Flavor-i = -I", -1)):
        s_ = sig.get((zlab, ilab))
        if s_ is None:
            print(f"  {zlab}, {ilab}: kein eindeutiges sigma"); continue
        sd_ = -thsign * fac                      # delta in Einheiten des Flavor-i: -theta/2 bezueglich I, +theta/2 bezueglich -I
        f = modell(sd_, s_)
        # physikalische Einheit des Zweigs: +I fuer den Zweig +theta, -I fuer den Spiegelzweig
        fphys = fac * thsign
        sin_phys = fphys * f["sd"]
        dcp_phys = f["dcp"] if fphys > 0 else (360 - f["dcp"]) % 360
        res.append(sin_phys)
        print(f"  {zlab}, {ilab}: sign(delta_e) = {sd_:+d}, s = sigma = {s_:+d}; sin2 th12 = {f['s12']:.5f}, sin2 th13 = {f['s13']:.5f}, |U_e1|^2 = {f['Ue1']:.4f}; "
              f"sin delta_CP (Flavor-i) = {f['sd']:+.6f}; bezueglich der Zeit-Einheit des Zweigs: sin delta_CP = {sin_phys:+.6f}, delta_CP = {dcp_phys:.2f} Grad")
print(f"Vorzeichen von sin delta_CP bezueglich der Zeit-Einheit: {sorted(set(int(np.sign(r)) for r in res))} (ein Wert = eindeutig)")
print("Kontrolle falsche Orientierung (s = -sigma): ", end="")
f = modell(+1, -1); print(f"sin2 th13 = {f['s13']:.5f}, |U_e1|^2 = {f['Ue1']:.4f} (verworfener Zweig, wie H268)")

# ------------------------------------------------------------------------------------------- Teil E
print("\n=== Teil E: Vergleich (kein Kriterium) ===")
print("H125 (Anker Quarks, Setzung S1, J_CKM > 0 gemessen): sin delta_PMNS < 0")
print(f"H325 (Anker Zeitrichtung des Zweigs): sin delta_PMNS {'< 0' if all(r < 0 for r in res) else ('> 0' if all(r > 0 for r in res) else 'uneinheitlich')}")
print("Umgekehrt gelesen: Anker Z + H125 Stufe A (J_PMNS = -J_CKM unter S1) => sign(J_CKM) = " + ("+ (Messung: +)" if all(r < 0 for r in res) else "- (Messung: +)"))
print("Zufallsquote fuer die Uebereinstimmung eines einzelnen Vorzeichens: 1/2")
