"""k555 (Test H328): Sind Leptonen und Quarks Spiegelbilder voneinander?
Vorab: Vorab_H328_Lepton_Quark_Spiegel.md (Commit 73931f31). Sedenionen wie k552/k553; J3 wie k544.
Aufruf aus diesem Ordner: python k555_test_h328.py > k555_out.txt
"""
import math
from collections import Counter, defaultdict

import numpy as np
from scipy.linalg import expm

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
Lm = [np.array([mul(E[i], E[k]) for k in range(N)]).T for i in range(N)]
Rm = [np.array([mul(E[k], E[i]) for k in range(N)]).T for i in range(N)]
G = -0.5 * Lm[8] - Rm[8]
Iop = Rm[8]
C = np.diag([1.0] * 8 + [-1.0] * 8)
K0 = np.diag([1.0] + [-1.0] * 15)
J3 = np.zeros((N, N)); J3[8, 0] = 1; J3[0, 8] = 1
P_dir = np.diag([0.0] + [1.0] * 7 + [0.0] + [1.0] * 7)
J3 = J3 + P_dir @ Lm[8] @ C @ P_dir
HN = [0, 7, 8, 15]; COL = [i for i in range(N) if i not in HN]
KERN = [0, 8]
FAM = (7, 8, 15)
TOL = 1e-12


def nrm(M):
    return float(np.linalg.norm(M))


def sgn_rel(A, B):
    """A = s B mit s = +1 oder -1? sonst 0."""
    if nrm(B) < TOL:
        return 0
    if nrm(A - B) < TOL:
        return 1
    if nrm(A + B) < TOL:
        return -1
    return 0


def pm(s):
    return {1: "+", -1: "-", 0: "0"}[s]


# ------------------------------------------------------------------------------------------- Teil B (zuerst: die Spiegel des Bestands allein)
print("=== Teil B: C, K0, J3 allein ===")
ZS = (("1", I16), ("C", C), ("K0", K0), ("J3", J3))
print(f"J3 orthogonal: {nrm(J3 @ J3.T - I16):.1e}; J3^2 = 1: {nrm(J3 @ J3 - I16):.1e}")
for zl, Z in ZS[1:]:
    Zi = np.linalg.inv(Z)
    fest = nrm(Z[np.ix_(COL, HN)]) + nrm(Z[np.ix_(HN, COL)])
    sR = [sgn_rel(Z @ Rm[a] @ Zi, Rm[a]) for a in FAM]
    sRL = [sgn_rel(Z @ Rm[a] @ Zi, Lm[a]) for a in FAM]
    sG = sgn_rel(Z @ G @ Zi, G)
    txt = "(" + ", ".join(pm(s) for s in sR) + ")" if all(sR) else ("wird zu L: (" + ", ".join(pm(s) for s in sRL) + ")" if all(sRL) else "keine Vorzeichenregel")
    det = int(np.prod(sR)) if all(sR) else (int(np.prod(sRL)) if all(sRL) else 0)
    print(f"  {zl}: laesst die Bloecke fest (Kopplung {fest:.1e}); Z R_a Z^-1 fuer a = 7, 8, 15: {txt}, Produkt {det:+d}; Z G Z^-1 = {pm(sG)}G")
print("  -> keiner der drei bildet den Leptonblock in den farbigen Block ab")

# ------------------------------------------------------------------------------------------- Teil A
print("\n=== Teil A: Kandidaten psi = M Z, M = L(e_c) oder R(e_c), c farbig ===")
cands = []
for zl, Z in ZS:
    for side, Ms in (("L", Lm), ("R", Rm)):
        for c in COL:
            cands.append((f"{side}(e{c})" + ("" if zl == "1" else f" {zl}"), side, c, zl, Ms[c] @ Z))


def analyse(psi):
    Psi = psi[:, HN]
    in_col = nrm(Psi[HN, :]) < TOL
    rank = np.linalg.matrix_rank(Psi, tol=1e-9)
    sR = [sgn_rel(Rm[a] @ Psi, psi @ Rm[a][:, HN]) for a in FAM]
    sL = [sgn_rel(Lm[a] @ Psi, psi @ Lm[a][:, HN]) for a in FAM]
    sRL = [sgn_rel(Rm[a] @ Psi, psi @ Lm[a][:, HN]) for a in FAM]     # R auf dem Bild gegen L auf dem Urbild
    Q = Psi @ np.linalg.pinv(Psi)
    return in_col, rank, tuple(sR), tuple(sL), tuple(sRL), Q


res = {}
tab = Counter()
for name, side, c, zl, psi in cands:
    r = analyse(psi); res[name] = r
    in_col, rank, sR, sL, sRL, Q = r
    tab[(zl, side, in_col and rank == 4, sR, sL, sRL)] += 1
print("Zusammenfassung (Z, Seite von M | Bild 4-dim im farbigen Block | s fuer R_a psi = s psi R_a | s fuer L_a psi = s psi L_a | s fuer R_a psi = s psi L_a): Anzahl")
for key in sorted(tab, key=str):
    zl, side, ok, sR, sL, sRL = key
    f = lambda s: "(" + ",".join(pm(x) for x in s) + ")"
    print(f"  Z = {zl:2s}, M = {side}(e_c): Bild ok {ok}; R-R {f(sR)}; L-L {f(sL)}; R-L {f(sRL)}: {tab[key]}")

mirrors = [(name, side, c, zl, psi) for (name, side, c, zl, psi) in cands
           if res[name][0] and res[name][1] == 4 and all(res[name][2]) and int(np.prod(res[name][2])) == -1]
print(f"\nSpiegel im Sinn von K1 (psi R_a = s_a R_a psi, Produkt -1): {len(mirrors)} von {len(cands)} Kandidaten")
print("  Muster (s7, s8, s15): " + str(dict(Counter("(" + ",".join(pm(x) for x in res[m[0]][2]) + ")" for m in mirrors))))
rot = [(name) for (name, side, c, zl, psi) in cands if res[name][0] and res[name][1] == 4 and all(res[name][2]) and int(np.prod(res[name][2])) == +1]
print(f"  zum Vergleich: Kandidaten mit Produkt +1 (keine Spiegelung der Familie): {len(rot)}; Muster " +
      str(dict(Counter("(" + ",".join(pm(x) for x in res[n][2]) + ")" for n in rot))))

spaces = defaultdict(list)
for name, side, c, zl, psi in mirrors:
    Q = res[name][5]
    key = tuple(np.round(Q, 9).ravel())
    spaces[key].append(name)
print(f"Bildraeume der Spiegel: {len(spaces)}")
Qs = []
for key, names in spaces.items():
    Q = np.array(key).reshape(N, N); Qs.append(Q)
    supp = [i for i in range(N) if Q[i, i] > 0.5]
    coord = nrm(Q - np.diag(np.diag(Q))) < 1e-9
    inv = max(nrm(Rm[a] @ Q - Q @ Rm[a]) for a in FAM)
    print(f"  span(e_i, i in {supp}) (Koordinatenraum: {coord}; unter R7, R8, R15 fest: {inv:.1e}); Spiegel darauf: {len(names)}; ohne Z: {[n for n in names if ' ' not in n]}")
if Qs:
    ov = max(nrm(Qs[i] @ Qs[j]) for i in range(len(Qs)) for j in range(len(Qs)) if i != j) if len(Qs) > 1 else 0.0
    Pc = np.diag([0.0 if i in HN else 1.0 for i in range(N)])
    print(f"  paarweise senkrecht: groesste Ueberlappung {ov:.1e}; Summe = farbiger Block: Rest {nrm(sum(Qs) - Pc):.1e}")

# ------------------------------------------------------------------------------------------- Teil B, zweiter Teil
print("\nFrame-Tausch auf den Spiegeln ohne Z: J3 psi J3^-1 auf H_n gegen die Liste")
plain = [(n, s, c, z, p) for (n, s, c, z, p) in mirrors if z == "1"]
J3i = np.linalg.inv(J3)
cnt = Counter()
for name, side, c, zl, psi in plain:
    X = (J3 @ psi @ J3i)[:, HN]
    hit = "kein Spiegel der Liste"
    for n2, s2, c2, z2, p2 in plain:
        s = sgn_rel(X, p2[:, HN])
        if s:
            hit = f"{pm(s)}{'derselbe' if n2 == name else 'ein anderer'} Spiegel, {'gleicher' if nrm(res[n2][5] - res[name][5]) < 1e-9 else 'anderer'} Bildraum"
            break
    cnt[hit] += 1
print("  " + str(dict(cnt)))

# ------------------------------------------------------------------------------------------- Teil C
print("\n=== Teil C: Spiegel und Fluss von G ===")
H = Iop @ G
print(f"H = I G: auf H_n Eigenwerte {sorted(np.round(np.linalg.eigvalsh(H[np.ix_(HN, HN)]), 12))}, auf dem farbigen Block {sorted(set(np.round(np.linalg.eigvalsh(H[np.ix_(COL, COL)]), 12)))}")
lamtab = Counter(); kerntab = Counter(); itab = Counter()
for name, side, c, zl, psi in mirrors:
    A = G @ psi[:, HN]; B = psi @ G[:, HN]
    lam = np.sum(A * B) / np.sum(B * B); rest = nrm(A - lam * B) / nrm(A)
    lamtab[(round(float(lam), 6), round(rest, 6))] += 1
    kerntab[round(nrm(psi[np.ix_(KERN, HN)]), 9)] += 1
    itab[pm(sgn_rel(Iop @ psi[:, HN], psi @ Iop[:, HN]))] += 1
print("  beste Zahl lambda in G psi = lambda psi G auf H_n und relativer Rest: " + str(dict(lamtab)))
print("  Kernanteil (1, e8) des Bildes von H_n: " + str(dict(kerntab)) + "  -> der Kern der Leptonen geht ganz auf Richtungen")
print("  Zeit-Einheit: I psi = s psi I auf H_n mit s: " + str(dict(itab)) + "  (s = -: der Spiegel ist bezueglich I antilinear)")
# getrennt nach Kern und Lepton-Richtungen
if plain:
    name, side, c, zl, psi = plain[0]
    for lab, idx in (("Kern (1, e8)", [0, 8]), ("Lepton-Richtungen (e7, e15)", [7, 15])):
        A = G @ psi[:, idx]; B = psi @ G[:, idx]
        lam = np.sum(A * B) / np.sum(B * B)
        print(f"  Beispiel {name}, {lab}: G psi = {lam:+.4f} psi G (Rest {nrm(A - lam * B):.1e})")
print("  Ablesung a_k = Re z + cos(delta + 2 pi k/3) (H247): im Bild ist Re z = 0, also Summe a_k = 0; die Koide-Ablesung ist dort nicht definiert")

# ------------------------------------------------------------------------------------------- Teil D
print("\n=== Teil D: Drehsinn der Familie laengs des Flusses, je Bildraum (Bericht) ===")


def S(t):
    return expm(t * G)


def drehsinn(idx_or_Q):
    Q = idx_or_Q
    w = []; worst = 0.0
    for th in (0.1, 0.3):
        A = Q @ S(th) @ Rm[7] @ S(-th) @ Q
        R7, R15 = Q @ Rm[7] @ Q, Q @ Rm[15] @ Q
        c7 = np.sum(A * R7) / np.sum(R7 * R7); c15 = np.sum(A * R15) / np.sum(R15 * R15)
        worst = max(worst, nrm(A - c7 * R7 - c15 * R15)); w.append(math.atan2(c15, c7) / th)
    return w, worst


PH = np.diag([1.0 if i in HN else 0.0 for i in range(N)])
w, r = drehsinn(PH)
print(f"  Leptonblock: w = {np.round(w, 9)} (Rest {r:.1e})")
for Q in Qs:
    supp = [i for i in range(N) if Q[i, i] > 0.5]
    w, r = drehsinn(Q)
    lam = [sgn_rel((Rm[7] @ Rm[8] - Rm[8] @ Rm[7]) @ Q, 2 * s * Rm[15] @ Q) * s for s in (1, -1)]
    print(f"  Bildraum {supp}: w = {np.round(w, 9)} (Rest {r:.1e}); [R7, R8] = {'+2' if lam[0] == 1 else ('-2' if lam[1] == -1 else '?')} R15")
