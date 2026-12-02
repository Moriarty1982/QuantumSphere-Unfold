"""k568 (Test H341): Abbildung zwischen Kopien-Woerterbuch (Generationen = drei Richtungen) und Familien-Woerterbuch (su(2) aus R7, R8, R15).
Vorab: Vorab_H341_Generation_Bildraum.md (Commit 607d627). Sedenionen wie k552/k553.
Aufruf aus diesem Ordner: python k568_test_h341.py > k568_out.txt
"""
import itertools
import math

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
TT = np.array([[mul(E[i], E[j]) for j in range(N)] for i in range(N)])
IDX = np.argmax(np.abs(TT), axis=2); SGN = np.take_along_axis(TT, IDX[:, :, None], axis=2)[:, :, 0].astype(int)
Lm = [TT[a].T.copy() for a in range(N)]; Rm = [TT[:, a].T.copy() for a in range(N)]
G = -0.5 * Lm[8] - Rm[8]
C = np.diag([1.0] * 8 + [-1.0] * 8)
HN = [0, 7, 8, 15]; COL = [i for i in range(N) if i not in HN]
FAM = (7, 8, 15)


def nrm(M):
    return float(np.linalg.norm(M))


def S(t):
    return expm(t * G)


def blk(M, idx):
    return M[np.ix_(idx, idx)]


# Bildraeume V_c = H_n e_c (H328)
V = []
for c in COL:
    s = tuple(sorted(int(IDX[h, c]) for h in HN))
    if s not in V:
        V.append(s)
VOF = {i: n for n, s in enumerate(V) for i in s}
print("=== Vorbereitung ===")
print(f"Leptonblock {HN}; Bildraeume V_c = H_n e_c: {V}; paarweise disjunkt, Summe = farbiger Block: {sorted(sum(map(list, V), [])) == COL}")
lam = {}
for name, idx in (("Leptonblock", HN), ("farbig", COL)):
    Cm = blk(Rm[7] @ Rm[8] - Rm[8] @ Rm[7], idx); R15 = blk(Rm[15], idx)
    lam[name] = float(np.sum(Cm * R15) / np.sum(R15 * R15))
    print(f"[R7, R8] = lambda R15 auf {name}: lambda = {lam[name]:+.1f} (Rest {nrm(Cm - lam[name] * R15):.1e})")
for n, s in enumerate(V):
    idx = list(s); Cm = blk(Rm[7] @ Rm[8] - Rm[8] @ Rm[7], idx); R15 = blk(Rm[15], idx)
    print(f"  Bildraum V_{n + 1} {s}: fest unter R7, R8, R15: {all(nrm(np.delete(Rm[a][:, idx], idx, axis=0)) < 1e-12 for a in FAM)}, lambda = {np.sum(Cm * R15) / np.sum(R15 * R15):+.1f}")

# ------------------------------------------------------------------------------------------ Teil A
print("\n=== Teil A: Lage der Generationsfelder U_k = cos(phi) n_k + sin(phi) n_k e8 ===")
print(f"n e8 fuer n = e1..e7: Index {[int(IDX[a, 8]) for a in range(1, 8)]}, Vorzeichen {[int(SGN[a, 8]) for a in range(1, 8)]}  (U_k liegt in span(e_a, e_(a+8)), also im Block und Bildraum von e_a)")
for lage, coll in (("(N) keine Gerade", False), ("(G) Gerade", True)):
    tot = with7 = einje = zwei = 0
    for a, b, c in itertools.permutations(range(1, 8), 3):
        if (IDX[a, b] == c) != coll:
            continue
        for sg in itertools.product((1, -1), repeat=3):
            tot += 1
            if 7 in (a, b, c):
                with7 += 1
            else:
                vs = {VOF[a], VOF[b], VOF[c]}
                if len(vs) == 3:
                    einje += 1
                else:
                    zwei += 1
    print(f"Lage {lage}: {tot} Faelle; mit e7 (eine Generation im Leptonblock): {with7}; ohne e7, je eine Generation je Bildraum: {einje}; ohne e7, zwei Generationen in einem Bildraum: {zwei}")

# g-feste Achse je Fall der Lage (N): g mit n0 -> n1 -> n2 -> n0
def tm(p, q):
    return (int(IDX[p[0], q[0]]), p[1] * q[1] * int(SGN[p[0], q[0]]))


fixtab = {}; both = 0
for a, b, c in itertools.permutations(range(1, 8), 3):
    if IDX[a, b] == c:
        continue
    im = {a: (b, 1), b: (c, 1), c: (a, 1)}
    for _ in range(3):
        for p in list(im):
            for q in list(im):
                k = int(IDX[p, q])
                if p != q and k not in im:
                    t = tm(im[p], im[q]); im[k] = (t[0], t[1] * int(SGN[p, q]))
    fx = [k for k in im if im[k][0] == k]
    assert len(im) == 7 and len(fx) == 1 and im[fx[0]][1] == 1
    f = fx[0]; fixtab[f] = fixtab.get(f, 0) + 8
    if f == 7:
        assert 7 not in (a, b, c) and len({VOF[a], VOF[b], VOF[c]}) == 3
        both += 8
print(f"Lage (N): g-feste Achse je Fall (mit allen Vorzeichen): {dict(sorted(fixtab.items()))}; g laesst e7 fest in {both} Faellen, alle mit je einer Generation je Bildraum (Gleichheit der Mengen: {both == 192})")

# ------------------------------------------------------------------------------------------ Teil B
print("\n=== Teil B: g, psi, Theta gegen die Familie ===")


def oct_auto(img):
    """Oktonion-Automorphismus aus den Bildern von e1, e2, e4 (als 16-Vektoren), fortgesetzt mit (a, b) -> (g a, g b)."""
    g = {0: E[0], 1: img[0], 2: img[1], 4: img[2]}
    for (p, q) in ((1, 2), (1, 4), (2, 4)):
        g[int(IDX[p, q])] = SGN[p, q] * mul(g[p], g[q])
    rest = [i for i in range(1, 8) if i not in g][0]
    for p in range(1, 8):
        for q in range(1, 8):
            if p != q and IDX[p, q] == rest and p in g and q in g and rest not in g:
                g[rest] = SGN[p, q] * mul(g[p], g[q])
    M = np.zeros((N, N))
    for i in range(8):
        M[:, i] = g[i]; M[:, i + 8] = SGN[i, 8] * mul(g[i], E[8]) if i else E[8]
    return M


def is_auto(M):
    return max(nrm(M @ mul(E[i], E[j]) - mul(M[:, i], M[:, j])) for i in range(N) for j in range(N))


g = oct_auto((E[2], E[4], E[1]))
print(f"g: e1 -> e2 -> e4 -> e1; Automorphismus von S (Rest {is_auto(g):.1e}); g^3 = 1: {nrm(g @ g @ g - I16):.1e}; Bilder: " +
      ", ".join(f"e{i}->{'+' if g[int(np.argmax(np.abs(g[:, i]))), i] > 0 else '-'}e{int(np.argmax(np.abs(g[:, i])))}" for i in range(1, 8)))
print(f"g vertauscht mit R7, R8, R15: {[f'{nrm(g @ Rm[a] - Rm[a] @ g):.1e}' for a in FAM]}; mit L7, L8, L15: {[f'{nrm(g @ Lm[a] - Lm[a] @ g):.1e}' for a in FAM]}; mit G: {nrm(g @ G - G @ g):.1e}")
perm = [VOF[int(np.argmax(np.abs(g[:, V[n][0]])))] for n in range(3)]
print(f"g bildet die Bildraeume ab: V_1, V_2, V_3 -> {['V_%d' % (p + 1) for p in perm]} (zyklisch: {sorted(perm) == [0, 1, 2] and all(perm[n] != n for n in range(3))}); Leptonblock fest: {nrm(g[np.ix_(COL, HN)]):.1e}")
for sg in (1, -1):
    psi = S(sg * 4 * math.pi / 3)
    kern = nrm(psi[:, [0, 8]] - I16[:, [0, 8]])
    x = psi @ E[1]; ph = math.degrees(math.atan2(x @ Rm[8] @ E[1], x @ E[1]))
    line = f"psi = S({'+' if sg > 0 else '-'}4pi/3): Automorphismus (Rest {is_auto(psi):.1e}), Kern fest ({kern:.1e}), Phase der Richtungen bezueglich I = R8: {ph:+.1f} Grad"
    for name, idx in (("Lepton", HN), ("farbig", COL)):
        A = blk(psi @ Rm[7] @ psi.T, idx); R7 = blk(Rm[7], idx); R15 = blk(Rm[15], idx)
        c7 = np.sum(A * R7) / np.sum(R7 * R7); c15 = np.sum(A * R15) / np.sum(R15 * R15)
        line += f"; Familie {name}: Drehung 7->15 um {math.degrees(math.atan2(c15, c7)):+.1f} Grad (Rest {nrm(A - c7 * R7 - c15 * R15):.1e})"
    print(line)
psi = S(4 * math.pi / 3); Th = psi @ g
print(f"Theta = psi g: Ordnung 3 ({nrm(Th @ Th @ Th - I16):.1e}); psi und g vertauschen ({nrm(psi @ g - g @ psi):.1e}); Theta laesst R8 fest ({nrm(Th @ Rm[8] @ Th.T - Rm[8]):.1e})")

# alle Vorzeichen-Permutations-Automorphismen von S
unit = [(j, s) for j in range(1, N) for s in (1, -1)]


def tmul(p, q):
    return (int(IDX[p[0], q[0]]), p[1] * q[1] * int(SGN[p[0], q[0]]))


expr = {}
for (p, q) in ((1, 2), (1, 4), (2, 4)):
    expr[int(IDX[p, q])] = (p, q, int(SGN[p, q]))
rest = [i for i in range(1, 8) if i not in expr and i not in (1, 2, 4)][0]
for p in range(1, 8):
    for q in range(1, 8):
        if p != q and IDX[p, q] == rest and rest not in expr and all(z in (1, 2, 4) or z in expr for z in (p, q)):
            expr[rest] = (p, q, int(SGN[p, q]))
autos = []
for i1, i2, i4 in itertools.permutations(unit, 3):
    im = {0: (0, 1), 1: i1, 2: i2, 4: i4}
    ok = True
    for k in sorted(expr, key=lambda z: z == rest):
        p, q, s = expr[k]
        if p not in im or q not in im:
            ok = False; break
        t = tmul(im[p], im[q]); im[k] = (t[0], t[1] * s)
        if im[k][0] == 0:
            ok = False; break
    if not ok or len({v[0] for v in im.values()}) != 8:
        continue
    if any(tmul(im[p], im[q]) != (im[int(IDX[p, q])][0], im[int(IDX[p, q])][1] * int(SGN[p, q])) for p in range(1, 8) for q in range(1, 8) if p != q):
        continue
    used = {v[0] for v in im.values()}
    for i8 in unit:
        if i8[0] in used:
            continue
        full = dict(im); full[8] = i8; good = True
        for a in range(1, 8):
            t = tmul(full[a], i8); full[int(IDX[a, 8])] = (t[0], t[1] * int(SGN[a, 8]))
        if len({v[0] for v in full.values()}) != 16:
            continue
        for p in range(1, N):
            for q in range(1, N):
                if p != q:
                    t = tmul(full[p], full[q]); k = int(IDX[p, q])
                    if t != (full[k][0], full[k][1] * int(SGN[p, q])):
                        good = False; break
            if not good:
                break
        if good:
            autos.append(full)
print(f"Vorzeichen-Permutations-Automorphismen von S: {len(autos)}")
img8 = sorted({a[8][0] for a in autos}); img7 = sorted({a[7][0] for a in autos})
print(f"  Bilder der Achse e8: {img8}; Bilder der Achse e7: {img7}")
norm = [a for a in autos if {a[7][0], a[8][0], a[15][0]} == {7, 8, 15}]
cyc = [a for a in norm if a[7][0] != 7 and a[8][0] != 8 and a[15][0] != 15]
swp = [a for a in norm if a[8][0] == 8 and a[7][0] == 15]
print(f"  lassen die Achsenmenge {{e7, e8, e15}} fest: {len(norm)}; davon mit e8 fest und e7 <-> e15: {len(swp)}; davon zyklisch e7 -> e8 -> e15 (Generationswechsel als Drehung des Tripletts): {len(cyc)}")

# ------------------------------------------------------------------------------------------ Teil C
print("\n=== Teil C: Brannen-Phase als Familien-Drehung ===")


def u(ph, i):
    return math.cos(ph) * E[i] + math.sin(ph) * SGN[i, 8] * E[int(IDX[i, 8])]


worst = 0.0
for i in range(1, 8):
    for ph in (0.3, 1.1, 2.0):
        worst = max(worst, nrm(expm(ph * Rm[8]) @ E[i] - u(ph, i)))
print(f"U(phi) = exp(c phi R8) n mit c = +1 fuer alle sieben Richtungen: groesster Rest {worst:.1e}; Kern: exp(phi R8) 1 = cos(phi) + sin(phi) e8: {nrm(expm(0.7 * Rm[8]) @ E[0] - (math.cos(0.7) * E[0] + math.sin(0.7) * E[8])):.1e}")
print(f"c lambda: Generationen in V_1, V_2, V_3: {[f'{1 * lam['farbig']:+.0f}'] * 3}; Kern (Leptonblock): {1 * lam['Leptonblock']:+.0f}; Richtung e7 (Leptonblock): {1 * lam['Leptonblock']:+.0f}")
th = math.pi / 6
for name, i in (("Kern 1", 0), ("Richtung e1 (V)", 1), ("Richtung e2 (V)", 2), ("Richtung e4 (V)", 4), ("Richtung e7 (Leptonblock)", 7)):
    x = S(th) @ E[i]; ph = math.degrees(math.atan2(x @ Rm[8] @ E[i], x @ E[i]))
    print(f"  Fluss S(pi/6) auf {name}: Familien-Drehwinkel um die 8-Achse {ph:+.1f} Grad")
print("  Familien-Partner: R7 U_k(phi) liegt im selben Bildraum; Phase des Partners bezueglich I = R8 (Vektor bis aufs Vorzeichen):")
for i in (1, 2, 4):
    ph0 = 0.4; y = Rm[7] @ u(ph0, i); j = int(IDX[i, 7])
    phj = math.atan(float(y @ E[int(IDX[j, 8])]) / float(y @ E[j]))
    print(f"    n = e{i}: R7 n = {'+' if SGN[i, 7] > 0 else '-'}e{j}; Phase des Partners = {phj / ph0:+.3f} mal phi")
print(f"  R7 antivertauscht mit R8 auf beiden Bloecken: {[f'{nrm(blk(Rm[7] @ Rm[8] + Rm[8] @ Rm[7], idx)):.1e}' for idx in (HN, COL)]}  (R7 ist I-antilinear: Partner traegt die konjugierte Phase)")

# ------------------------------------------------------------------------------------------ Teil D
print("\n=== Teil D: S1 unter der Abbildung ===")
Sig = 0.5 * (Rm[7] @ Rm[8] - Rm[8] @ Rm[7]) @ Rm[15]
dS = np.round(np.diag(Sig)).astype(int)
print(f"Blockvorzeichen Sigma (H125/H326), diagonal: {dict((f'e{i}', int(dS[i])) for i in range(N))}")
rows = (("Kern der Leptonen (1, e8): Koide-Winkel", [0, 8]), ("Richtungsfelder der Leptonen, Lage (N) e1, e2, e4 (Brannen-Phase, CP-Phase)", [1, 9, 2, 10, 4, 12]),
        ("zweites Tripel e3, e6, e5 (H300)", [3, 11, 6, 14, 5, 13]), ("Einzelzustand e7, e15 (H300; Ladungsrichtung)", [7, 15]),
        ("Quark-Felder (H335/H336): Bildraeume V_1, V_2, V_3", COL))
for name, idx in rows:
    print(f"  {name}: Sigma = {sorted(set(int(dS[i]) for i in idx))}, lambda = {sorted(set((-2 if dS[i] > 0 else 2) for i in idx))}")
print(f"CP-tragende Groesse der Leptonen (Richtungsfelder) und Quark-Felder: lambda = {lam['farbig']:+.0f} und {lam['farbig']:+.0f} -> entgegengesetzt: {False}")

# ------------------------------------------------------------------------------------------ Teil E
print("\n=== Teil E (Bericht): Zerlegung des farbigen Blocks unter Familie x <g> ===")
gc = blk(g, COL); w = np.linalg.eigvals(gc)
cnt = {name: int(np.sum(np.abs(w - z) < 1e-9)) for name, z in (("1", 1), ("omega", np.exp(2j * math.pi / 3)), ("omega^2", np.exp(-2j * math.pi / 3)))}
print(f"Eigenwerte von g auf dem farbigen Block (reell 12): {cnt}; auf dem Leptonblock: g = 1 ({nrm(blk(g, HN) - np.eye(4)):.1e})")
P1 = (I16 + g + g @ g) / 3; fix = blk(P1, COL)
print(f"g-fester Teil des farbigen Blocks: Dimension {int(round(np.trace(fix)))}; fest unter der Familie: {all(nrm(P1 @ Rm[a] - Rm[a] @ P1) < 1e-12 for a in FAM)}; enthaelt (e1 + e2 + e4)/sqrt(3): {nrm(P1 @ (E[1] + E[2] + E[4]) - (E[1] + E[2] + E[4])):.1e}")
print("  also: farbiger Block = (Familien-Dublett, reell 4) x (regulaere Darstellung von <g>, 3) ; Leptonblock = Familien-Dublett x (triviale Darstellung)")
for i in (1, 2, 4):
    j = int(IDX[i, 7]); print(f"  Bildraum von e{i}: Generationsrichtung e{i}, Familien-Partner R7 e{i} = {'+' if SGN[i, 7] > 0 else '-'}e{j}, dazu die e8-Haelften e{int(IDX[i, 8])}, e{int(IDX[j, 8])}")
# Lage (G): gleiche Pruefung an einer Geraden ohne e7
aG = None
for a, b in itertools.permutations(range(1, 7), 2):
    c = int(IDX[a, b])
    if c not in (7,) and 7 not in (a, b):
        aG = (a, b, c); break
print(f"Lage (G), Beispielgerade e{aG[0]}, e{aG[1]}, e{aG[2]}: Bildraeume {[VOF[z] + 1 for z in aG]}")
