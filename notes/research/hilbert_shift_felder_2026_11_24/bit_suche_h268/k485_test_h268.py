"""k485 (Test H268): Vorzeichenbit noch einmal suchen. S1 Eingaben einzeln umklappen, S2 alle 24 Kombinationen (s, s_b, pi, K).
Vorab: Vorab_H268_Bit_Suche.md (Commit 17d94ee). Maschinerie k475/k482 (ganzes Skript k475, Ausgabe unterdrueckt).
Aufruf aus diesem Ordner: python3 k485_test_h268.py > k485_out.txt
"""
import os, io, contextlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
K475 = os.path.join(HERE, "..", "kopien_freiheitsgrad_h258", "k475_test_h258.py")
ns = {"__name__": "k475_import", "__file__": K475}
cwd = os.getcwd(); os.chdir(os.path.dirname(K475))
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(K475).read(), ns)
os.chdir(cwd)
X, ganti, do_exact, D, JB, C, m = (ns[k] for k in ("X", "ganti", "do_exact", "D", "JB", "C", "m"))
g = ns["g"]; Nhat, eig_sorted, angles, zf = g["Nhat"], g["eig_sorted"], ns["angles"], ns["z"]
OPP = {0: 1, 1: 2, 2: 0}
def Wmat(pi):
    W = np.zeros((3, 3))
    for k in range(3): W[OPP[k], pi[k]] = 1.0
    return W
def toP(W, o): c = W @ o; return sum(ci * Jb for ci, Jb in zip(c, JB))
def scaled(W, s): nrm = np.linalg.norm(toP(W, D[:, 0])); return s * (2 / 3) * (2 / nrm) * toP(W, do_exact)
def Un_of(sb): return eig_sorted(Nhat(np.pi / 6 - X, sb))[1]
PIS = {"id": (0, 1, 2), "(0 2)": (2, 1, 0), "(0 1)": (1, 0, 2)}

def case(s, sb, pin, K):
    P = scaled(Wmat(PIS[pin]), s); a = np.degrees(ganti(P)[0])
    sol = m.solve(P, X)
    if sol is None: return None
    rho, d, Ue = sol
    if K:   # komplexe Konjugation des Ladungssektors samt Stoerung: C(rho,d)+P -> C(rho,-d)+conj(P)
        Ue = eig_sorted(C(rho, -d) + P.conj())[1]; d = -d
    V = Ue.conj().T @ Un_of(sb)
    S12, S23, S13, J, dl, a21, a31 = angles(V); zz = zf(S12, S23, S13)   # zz = (z13, z12, z23)
    return dict(a=a, d=np.degrees(d), S=np.array([S12, S23, S13]), z=zz, dcp=np.degrees(dl), J=J,
                ok=abs(zz[0]) < 2 and abs(zz[1]) < 1 and abs(zz[2]) < 2)

def line(lab, r):
    if r is None: return f"  {lab:34s} kein Massenfit"
    return (f"  {lab:34s} Lage {r['a']:+9.3f}  delta_e {r['d']:+8.3f}  s12 {r['S'][0]:.5f} ({r['z'][1]:+6.2f}s)  s23 {r['S'][1]:.5f} ({r['z'][2]:+6.2f}s)  "
            f"s13 {r['S'][2]:.5f} ({r['z'][0]:+7.2f}s)  dCP {r['dcp']:+8.2f}  J {r['J']:+.5f}  passt {r['ok']}")

print("=" * 110); print("H268 (k485)  Vorzeichenbit: Eingaben einzeln (S1), alle 24 Kombinationen (S2), Konjugation K (A2)"); print("=" * 110)
P0 = scaled(Wmat(PIS["id"]), 1)
print(f"\nA2-Vorpruefung: P rein imaginaer: max|Re P| = {np.abs(P0.real).max():.1e}  => conj(P) = -P: {np.allclose(P0.conj(), -P0)}")
rho0, d0, _ = m.solve(P0, X)
print(f"  conj(C(rho,d)) = C(rho,-d): {np.allclose(C(rho0, d0).conj(), C(rho0, -d0))}")

print("\nS1 (blind): Grundeinstellung und jede Eingabe einzeln umgeklappt")
base = dict(s=1, sb=1, pin="id", K=False)
flips = [("Grund (s+, s_b+, id, ohne K)", base), ("s -> -1", {**base, "s": -1}), ("s_b -> -1", {**base, "sb": -1}),
         ("pi -> (0 2)", {**base, "pin": "(0 2)"}), ("pi -> (0 1)", {**base, "pin": "(0 1)"}), ("K an", {**base, "K": True})]
for lab, c in flips: print(line(lab, case(**c)))

print("\nS2 (blind): alle 24 Kombinationen")
res = {}
for s, sb, pin, K in itertools.product((1, -1), (1, -1), PIS, (False, True)):
    r = case(s, sb, pin, K); res[(s, sb, pin, K)] = r
    print(line(f"s{s:+d} s_b{sb:+d} {pin:5s} K={'an ' if K else 'aus'}", r))
okc = {k: r for k, r in res.items() if r is not None and r["ok"]}
print(f"\nPassende Kombinationen: {len(okc)}")
for k, r in okc.items(): print(f"  {k}: dCP {r['dcp']:+.3f}, Winkel {np.round(r['S'], 6)}")
if okc:
    Ss = np.array([r["S"] for r in okc.values()]); dc = np.array([r["dcp"] for r in okc.values()])
    same_angles = np.abs(Ss - Ss[0]).max() < 1e-8
    dset = sorted({round(v, 4) for v in dc})
    pairs = all(any(abs(v + w) < 1e-6 for w in dc) for v in dc)
    print(f"  gleiche Winkel: {same_angles} (max Abweichung {np.abs(Ss - Ss[0]).max():.1e}); dCP-Werte {dset}; in +-Paaren: {pairs}")
    # Aequivalenzklassen ueber (Winkel, dCP)
    cls = {}
    for k, r in okc.items(): cls.setdefault(round(r["dcp"], 4), []).append(k)
    for v, ks in cls.items(): print(f"  dCP {v:+.4f}: {ks}")
    if not same_angles: verdict = "widerlegt"
    elif len(dset) == 1: verdict = "trägt"
    elif pairs and len(dset) == 2: verdict = "trägt teilweise"
    else: verdict = "widerlegt"
else:
    verdict = "widerlegt"
print(f"\nUrteil nach Vorab: {verdict}")
print("Ende k485.")
