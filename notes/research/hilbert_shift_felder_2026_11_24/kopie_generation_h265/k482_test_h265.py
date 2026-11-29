"""k482 (Test H265): Kopie = Generation als Bijektion pi (Ort -> Kopie); N-hat-Vertraeglichkeit; sigma-Aequivalenz mit s_b; Kernphase des Ladungssektors.
Vorab: Vorab_H265_Kopie_Generation.md (Commit 99989ea). Maschinerie k475 (ganzes Skript, Ausgabe unterdrueckt).
Aufruf aus diesem Ordner: python3 k482_test_h265.py > k482_out.txt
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
rows, X, ganti, kstar, model, do_exact, D, UML, ip, JB, C, m = (ns[k] for k in ("rows", "X", "ganti", "kstar", "model", "do_exact", "D", "UML", "ip", "JB", "C", "m"))
g = ns["g"]; Nhat, eig_sorted = g["Nhat"], g["eig_sorted"]
OPP = {0: 1, 1: 2, 2: 0}          # Ort k -> Index der Gegenkante in JB = (j01, j12, j02): opp(0)=(1,2), opp(1)=(0,2), opp(2)=(0,1)
def Wmat(pi):
    W = np.zeros((3, 3))
    for k in range(3): W[OPP[k], pi[k]] = 1.0
    return W
def toP(W, o): c = W @ o; return sum(ci * Jb for ci, Jb in zip(c, JB))
def scaled(W, s):                 # H258-Normierung ||L u|| = 2 auf dem Dublett, mal 2/3 (H261), Vorzeichen s
    nrm = np.linalg.norm(toP(W, D[:, 0])); return s * (2 / 3) * (2 / nrm) * toP(W, do_exact)
def unit(L): return L / np.linalg.norm(L)
ok_rows = [r for r in rows if r]
print("=" * 100); print("H265 (k482)  Kopie = Generation: Bijektionen pi (Ort k -> Kopie pi(k)) im Woerterbuch; N-hat; sigma; Kernphase"); print("=" * 100)
print("\nT1 (blind): alle 6 Bijektionen, s = +-1")
win = []
for pi in itertools.permutations(range(3)):
    W = Wmat(pi); LW = W @ D
    match = [f"{'+' if sg > 0 else '-'}Z{r['n']:02d}" for r in ok_rows for sg in (1, -1) if np.abs(unit(LW) - sg * unit(r["L"])).max() < 1e-10]
    U = max(abs(ip(UML, toP(W, D[:, i]))) for i in range(2))
    for s in (1, -1):
        P = scaled(W, s); a, kap = ganti(P)[:2]; a = np.degrees(a); iw = -40 <= a <= -18
        if iw: win.append((pi, s, P, a))
        print(f"  pi = {pi} (pi(1) = 1: {pi[1] == 1}), s {s:+d}: Umlauf {U:.1e}, Zuordnung {match if match else 'keine'}, Lage {a:+9.4f} Grad, kappa {kap:.6f}, Fenster {iw}")
print("\nT2 (blind): Fenster-Bijektionen:", [(p, s, round(a, 4)) for p, s, _, a in win])
T2 = len(win) > 0 and {p for p, _, _, _ in win} == {p for p in itertools.permutations(range(3)) if p[1] == 1}
print(f"  genau die mit pi(1) = 1 (N-hat-vertraeglich): {T2}")
print("\nT3 (blind): volles Modell, sigma-Aequivalenz")
Un_plus = g["Un"]
def set_sb(sb): g["Un"] = eig_sorted(Nhat(np.pi / 6 - X, sb))[1]
def winP(pi):
    for s in (1, -1):
        P = scaled(Wmat(pi), s)
        if -40 <= np.degrees(ganti(P)[0]) <= -18: return P
    return scaled(Wmat(pi), 1)
def angles_of(P):
    rr = ns["run"](P)
    if rr is None: return None
    S12, S23, S13, J, dl, a21, a31 = ns["angles"](rr[1]); return np.array([S12, S23, S13]), np.degrees(dl)
cases = [("s_b=+1, pi=id", 1, (0, 1, 2)), ("s_b=+1, pi=(0 2)", 1, (2, 1, 0)), ("s_b=-1, pi=id", -1, (0, 1, 2)), ("s_b=-1, pi=(0 2)", -1, (2, 1, 0))]
out = {}
for lab, sb, pi in cases:
    set_sb(sb); P = winP(pi); a = np.degrees(ganti(P)[0])
    for s in (1, -1):              # fuer s_b=-1 beide Vorzeichen zeigen (Fenster von a ist sb-unabhaengig)
        Ps = s * P; r = angles_of(Ps)
        if r is None: print(f"  {lab}, Vorzeichen {s:+d}: kein Massenfit"); continue
        out[(lab, s)] = r
        zz = ns["z"](*[r[0][0], r[0][1], r[0][2]])
        print(f"  {lab}, Vorzeichen {s:+d} (Lage {np.degrees(ganti(Ps)[0]):+.3f}): s12 {r[0][0]:.5f} ({zz[1]:+.2f}s), s23 {r[0][1]:.5f} ({zz[2]:+.2f}s), s13 {r[0][2]:.5f} ({zz[0]:+.2f}s), dCP {r[1]:+.2f}")
g["Un"] = Un_plus
def comp(A, B):
    if A not in out or B not in out: return None
    return np.abs(out[A][0] - out[B][0]).max(), out[A][1] + out[B][1]
c1 = comp(("s_b=-1, pi=id", 1), ("s_b=+1, pi=(0 2)", 1)); c1m = comp(("s_b=-1, pi=id", -1), ("s_b=+1, pi=(0 2)", 1))
c2 = comp(("s_b=-1, pi=(0 2)", 1), ("s_b=+1, pi=id", 1)); c2m = comp(("s_b=-1, pi=(0 2)", -1), ("s_b=+1, pi=id", 1))
print(f"  [s_b=-1, id] gegen [s_b=+1, (0 2)]: Vorzeichen +: max|Delta Winkel| {c1[0]:.1e}, dCP-Summe {c1[1]:+.4f};  Vorzeichen -: {c1m[0]:.1e}, {c1m[1]:+.4f}")
print(f"  [s_b=-1, (0 2)] gegen [s_b=+1, id]: Vorzeichen +: max|Delta Winkel| {c2[0]:.1e}, dCP-Summe {c2[1]:+.4f};  Vorzeichen -: {c2m[0]:.1e}, {c2m[1]:+.4f}")
T3 = min(c1[0], c1m[0]) < 1e-6 and min(c2[0], c2m[0]) < 1e-6
print(f"  T3 (sigma-Aequivalenz, gleiche Winkel): {T3}")
print("\nT4 (nicht blind): Kernphase des Ladungssektors")
rho0, d0, _ = m.solve(0 * UML, X); C0 = C(rho0, d0)
kp = np.degrees(np.angle(C0[0, 1] * C0[1, 2] * C0[2, 0])); r3 = (-3 * np.degrees(d0) + 180) % 360 - 180
print(f"  arg(C01 C12 C20) = {kp:+.6f} Grad, -3 delta_e (mod 360) = {r3:+.6f} Grad, Differenz {kp - r3:+.1e}")
verdict = "trägt" if (T2 and T3) else ("trägt teilweise" if (T2 or T3) else "widerlegt")
print(f"\nUrteil nach Vorab: {verdict}  (T2 {T2}, T3 {T3})")
print("Ende k482.")
