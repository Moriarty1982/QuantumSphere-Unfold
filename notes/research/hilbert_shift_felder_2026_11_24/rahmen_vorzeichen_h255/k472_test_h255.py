"""k472 (Test H255): Faktor 2/3 aus der Rahmenbasis der Kopien und Vorzeichenbit aus der Orientierung von H251.
Vorab: Vorab_H255_Rahmen_Vorzeichen.md (Commit 6883c6c). Maschinerie k471 (Definitionsteil) eingebunden.
Aufruf aus diesem Ordner: python3 k472_test_h255.py > k472_out.txt
"""
import os, io, contextlib
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
K471 = os.path.join(HERE, "..", "k2_spinorfeld_h254", "k471_test_h254.py")
src = open(K471).read()   # ganzes Skript (Ausgabe unterdrueckt), damit auch cand() verfuegbar ist
ns = {"__name__": "k471_import", "__file__": K471}
cwd = os.getcwd(); os.chdir(os.path.dirname(K471))
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, ns)
os.chdir(cwd)
g = ns
X, e1, e2, ip, ganti, kstar, run, report, Nhat, eig_sorted = (g[k] for k in ("X", "e1", "e2", "ip", "ganti", "kstar", "run", "report", "Nhat", "eig_sorted"))
cand, field, copies, E, K2form = g["cand"], g["field"], g["copies"], g["E"], g["K2form"]
dirn = g["dirn"]; r2, r3 = np.sqrt(2), np.sqrt(3)
rng = np.random.default_rng(472)
p = rng.normal(size=7); p /= np.linalg.norm(p)
dnu, dtree = np.pi / 6 - X, np.pi / 6
DM21, DM21E, DM31 = 7.42e-5, 0.21e-5, 2.511e-3

EDGES = {0: (1, 2), 1: (0, 2), 2: (0, 1)}            # Gegenueber-Regel (d3)
ORIENT = {"d4 (i<j, H254)": {0: (1, 2), 1: (0, 2), 2: (0, 1)},
          "O+ zyklisch 0->1->2 (L, H251)": {0: (1, 2), 1: (2, 0), 2: (0, 1)},
          "O- antizyklisch 0->2->1 (R)": {0: (2, 1), 1: (0, 2), 2: (1, 0)}}


def place(zs, orient):
    P = np.zeros((3, 3), complex)
    for k, zk in enumerate(zs):
        i, j = ORIENT[orient][k]; P[i, j] += zk; P[j, i] += np.conj(zk)
    return P


o = lambda d: np.cos(d + 2 * np.pi * np.arange(3) / 3)
print("=" * 110)
print("H255 (k472)  Faktor 2/3 (Rahmenbasis) und Vorzeichenbit (Orientierung H251)")
print("=" * 110)
print(f"x = {X:.7f}; o_Baum = {np.round(o(dtree), 9)}; o_Vakuum = {np.round(o(dnu), 7)}; Delta o = {np.round(o(dnu) - o(dtree), 7)}")
print(f"  erste Ordnung: (x/2, x/2, -x) = ({X/2:.7f}, {X/2:.7f}, {-X:.7f}); Summe Delta o = {np.sum(o(dnu) - o(dtree)):.1e}")

# ------------------------------------------------------------------ Rahmenmetrik
print("\nRahmenmetrik der Kopien (nicht blind)")
W = copies(p)
G = np.array([[W[k] @ W[l] for l in range(3)] for k in range(3)])
ev = np.linalg.eigvalsh(G)
print(f"  g = {np.round(G, 6).tolist()}; Eigenwerte {np.round(ev, 9)}")
u = field(dnu, p) - g["KAP45"]
ov = np.array([u @ w for w in W]); c = np.linalg.pinv(G) @ ov
print(f"  Feld-Richtung: Ueberlappe o = {np.round(ov, 7)} (= o_k: {np.abs(ov - o(dnu)).max():.1e}); Koeffizienten c = g+ o = {np.round(c, 7)}; c/o = {np.round(c/ov, 9)}")
print(f"  Rekonstruktion sum c_k w_k - u: {np.abs(sum(ck * w for ck, w in zip(c, W)) - u).max():.1e}; g g+ o - o: {np.abs(G @ c - ov).max():.1e}  (F2: Faktor 1 in Ueberlapp-Einheiten)")

# ------------------------------------------------------------------ Kandidaten
zW2D = [a - b for a, b in zip(cand("W2", dnu, p), cand("W2", dtree, p))]
zW1 = cand("W1", dnu, p)
otree = o(dtree); knot = int(np.argmin(abs(otree)))
zF3 = [0j, 0j, 0j]; zF3[knot] = zW2D[knot]
print(f"\nKnotenkopie (argmin |o_k^Baum|): k = {knot} (|o| = {abs(otree[knot]):.1e}); z_W2D = {np.round(zW2D, 6)}; z_F3 = {np.round(zF3, 6)}")
print(f"  z_F3 = i*sqrt2*sin x? {zF3[knot]:.7f} vs {1j*r2*np.sin(X):.7f}")
CANDS = {"W1": zW1, "W2D (F2, Faktor 1)": zW2D, "F1 = 2/3 W2D": [2 / 3 * z for z in zW2D], "F3 Knotenkopie": zF3}

print("\nTeile A und B: Lage, f_anti, Staerke je Orientierung")
res = {}
for nm, zs in CANDS.items():
    for orn in ORIENT:
        P = place(zs, orn)
        a, kap, f, uml = ganti(P)
        ad = np.degrees(a); inwin = -40 <= ad <= -18
        line = f"  {nm:20s} | {orn:30s}: a = {ad:+9.3f}, kappa = {kap:.6f}, f_anti (nach Umlauf) = {f:.6f}, Umlauf {uml:+.5f}"
        if inwin:
            ks = kstar(a); line += f"  IM FENSTER; kappa*(a) = {ks:.6f}, kappa/kappa* = {kap/ks:.4f} ({100*(kap/ks-1):+.2f} %)"
            res[(nm, orn)] = (a, kap, ks, f)
        print(line)

# ------------------------------------------------------------------ F1-Konsistenz: N^ in Koeffizienten-Lesart
print("\nA, F1-Konsistenz: dieselbe Koeffizienten-Lesart auf N^ (Nebendiagonale x 2/3)")
for lab, s in (("N^ (Ueberlapp, H249)", 1.0), ("N^ x 2/3 (Koeffizient)", 2 / 3)):
    N = Nhat(dnu, 1).astype(float); Ns = np.eye(3) + s * (N - np.eye(3))
    rv, _ = eig_sorted(Ns)
    m2 = rv ** 4
    ratio = (m2[1] - m2[0]) / (m2[2] - m2[0])
    dat = DM21 / DM31; sig = dat * DM21E / DM21
    print(f"  {lab:24s}: Wurzeln {np.round(rv, 6)}, Dm21/Dm31 = {ratio:.5f} (Daten {dat:.5f} +- {sig:.5f}, Abstand {(ratio-dat)/sig:+.1f} s), Zweig: Vorzeichen der Wurzeln {np.sign(rv).astype(int).tolist()}")

# ------------------------------------------------------------------ B2: volles Modell
print("\nB2: volles Modell bei den Lagen im Fenster (Regel (iv) und eigene Staerke)")
report("Referenz a = -30 (H252), Regel (iv)", kstar(np.radians(-30)) * dirn(np.radians(-30)))
for (nm, orn), (a, kap, ks, f) in res.items():
    print(f"  {nm} | {orn}:")
    report(f"   a = {np.degrees(a):+.2f}, Regel (iv)       ", ks * dirn(a))
    report(f"   a = {np.degrees(a):+.2f}, eigene Staerke   ", kap * dirn(a))

# ------------------------------------------------------------------ Urteil
print("\nUrteil nach Vorab:")
Aok = {}
for (nm, orn), (a, kap, ks, f) in res.items():
    Aok[(nm, orn)] = abs(kap / ks - 1) < 0.05
Bplus = {nm: ((nm, "O+ zyklisch 0->1->2 (L, H251)") in res and res[(nm, "O+ zyklisch 0->1->2 (L, H251)")][3] >= 0.9) for nm in CANDS}
Bminus = {nm: ((nm, "O- antizyklisch 0->2->1 (R)") in res and res[(nm, "O- antizyklisch 0->2->1 (R)")][3] >= 0.9) for nm in CANDS}
for nm in CANDS:
    st = [Aok[k] for k in Aok if k[0] == nm]
    print(f"  {nm:20s}: Staerke im Fenster < 5 %: {st if st else '-'};  B mit O+ (L): {Bplus[nm]};  mit O- (R): {Bminus[nm]}")
print("\nEnde k472.")
