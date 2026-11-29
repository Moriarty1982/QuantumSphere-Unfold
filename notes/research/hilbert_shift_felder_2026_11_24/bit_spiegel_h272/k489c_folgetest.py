"""k489c (Folgetest H272): C1 alle 128 Vorzeichenmuster der Spiegel (blind), C2-C4 Kopienprodukt und Kern (nicht blind).
Vorab: Nachtrag in Vorab_H272_Bit_Spiegel.md (Commit 7f72a64). Sedenionen wie k486; Pruefgleichung aus k486; Gesamtmodell ueber k485.
Aufruf aus diesem Ordner: python3 k489c_folgetest.py > k489c_out.txt
"""
import os, io, contextlib, itertools
import numpy as np
from scipy.linalg import expm
HERE = os.path.dirname(os.path.abspath(__file__))
def load(rel):
    path = os.path.join(HERE, "..", *rel); ns = {"__name__": "imp", "__file__": path}
    cwd = os.getcwd(); os.chdir(os.path.dirname(path))
    with contextlib.redirect_stdout(io.StringIO()): exec(open(path).read(), ns)
    os.chdir(cwd); return ns
k486 = load(("eine_drehung_h269", "k486_test_h269.py"))
mul, basis, u, Gm, resid = (k486[k] for k in ("mul", "basis", "u", "Gm", "resid"))
case, line = k486["ns"]["case"], k486["ns"]["line"]
E = np.eye(16)
def Lm(x): return np.array([mul(x, E[k]) for k in range(16)]).T
LE = [Lm(E[i]) for i in range(16)]
print("=" * 110); print("H272 (k489c)  Folgetest: alle Spiegel der Feldgleichung; Kopienprodukt und Kern"); print("=" * 110)

print("\nC1 (blind): Vorzeichenmuster eps in {+-1}^7 mit Theta L(e_i) = eps_i L(e_i) Theta, Theta L(e_{8+i}) = eps_i L(e_{8+i}) Theta, [Theta, L(e8)] = 0")
I16 = np.eye(16)
KL = {(i, e): np.kron(LE[i].T, I16) - e * np.kron(I16, LE[i]) for i in range(1, 16) for e in (1, -1)}
found = []
for epsv in itertools.product((1, -1), repeat=7):
    A = np.vstack([KL[(8, 1)]] + [KL[(i, epsv[i - 1])] for i in range(1, 8)] + [KL[(8 + i, epsv[i - 1])] for i in range(1, 8)])
    AtA = A.T @ A; w, V = np.linalg.eigh(AtA)
    nul = V[:, w < 1e-9]
    if nul.shape[1] == 0: continue
    Th = nul[:, 0].reshape(16, 16, order="F"); Th = Th / np.sqrt(np.trace(Th @ Th.T) / 16)
    if Th[0, 0] < 0: Th = -Th
    orth = np.abs(Th @ Th.T - I16).max(); cG = np.abs(Th @ Gm - Gm @ Th).max()
    diag = np.abs(Th - np.diag(np.diag(Th))).max() < 1e-9
    dsg = np.sign(np.diag(Th)).astype(int) if diag else None
    aut = max(np.abs(Th @ mul(E[a], E[b]) - mul(Th @ E[a], Th @ E[b])).max() for a in range(16) for b in range(16))
    found.append(dict(eps=epsv, dim=nul.shape[1], orth=orth, cG=cG, dsg=dsg, aut=aut, Th=Th))
print(f"  Muster mit Loesung: {len(found)} von 128")
for f in found:
    e = f["eps"]; d = f["dsg"]
    kern = f"Kern ({d[0]:+d},{d[8]:+d})" if d is not None else "nicht diagonal"
    dirs = "".join("+" if x > 0 else "-" for x in d[1:8]) + " | " + "".join("+" if x > 0 else "-" for x in d[9:16]) if d is not None else ""
    print(f"   eps = {''.join('+' if x > 0 else '-' for x in e)}  Dim {f['dim']}  eps1 eps2 eps3 = {e[0]*e[1]*e[2]:+d}  det(eps) = {int(np.prod(e)):+d}  orthogonal {f['orth']:.0e}  [Theta,G] {f['cG']:.0e}  "
          f"{kern}  Richtungen e1..e7 | e9..e15: {dirs}  Automorphismus-Rest {f['aut']:.0e}")
flip = [f for f in found if f["eps"][0] * f["eps"][1] * f["eps"][2] == -1]
print(f"  Muster mit eps1 eps2 eps3 = -1: {len(flip)};  davon mit det(eps) = -1: {sum(int(np.prod(f['eps'])) == -1 for f in flip)}")
odd = [f for f in found if int(np.prod(f["eps"])) == -1]
print(f"  Muster mit det(eps) = -1 (uneigentlich): {len(odd)};  alle Automorphismus-frei: {all(f['aut'] > 1e-6 for f in odd)};  "
      f"gerade Muster alle Automorphismen: {all(f['aut'] < 1e-9 for f in found if int(np.prod(f['eps'])) == 1)}")
J = np.diag([1.0] + [-1.0] * 7 + [1.0] + [-1.0] * 7)
allm = [f for f in found if all(x == -1 for x in f["eps"])]
print(f"  Gesamtspiegelung = J = diag(Kern +, 14 Richtungen -): {bool(allm) and allm[0]['dsg'] is not None and np.array_equal(allm[0]['dsg'], np.diag(J).astype(int))}")
print("  Jedes uneigentliche Muster = Gesamtspiegelung mal Vorzeichen-Automorphismus (eps -> -eps):",
      all(any(np.array_equal(np.array(f["eps"]), -np.array(g["eps"])) for g in found) for f in odd))
if allm:
    ThA = allm[0]["Th"]; Rm8 = np.array([mul(E[k], E[8]) for k in range(16)]).T
    print(f"  Gesamtspiegelung Theta_alle = +-L(e8): Rest {min(np.abs(ThA - sg * LE[8]).max() for sg in (1, -1)):.1e};  = +-J R(e8): Rest {min(np.abs(ThA - sg * J @ Rm8).max() for sg in (1, -1)):.1e}")
    print("    (Vierteldrehung jeder Ebene (e_i, e_{8+i}) und des Kerns; keine Spiegelung der Richtungen gegen den Kern. Erwartung im Nachtrag 'Theta_alle = J' trifft nicht zu.)")
print(f"  J = diag(Kern +, Richtungen -) ist selbst kein Spiegel der Feldgleichung: J L(e_1) J = +-L(e_1)? Rest {min(np.abs(J @ LE[1] @ J - sg * LE[1]).max() for sg in (1, -1)):.1e}")

print("\nC2 (nicht blind): (X0 X1) X2 gegen den mitgedrehten Kern kappa(psi) = exp(theta G) 1, psi = -theta/2")
e1, e2 = basis(1), basis(2); e12 = mul(e1, e2)
TR = {+1: (e1, e2, e12), -1: (e1, e2, -e12)}
mx = {k: 0.0 for k in ("links", "rechts", "zyklisch", "transp")}
for psi in np.linspace(-np.pi, np.pi, 49):
    kap = expm(-2 * psi * Gm) @ E[0]
    kap_an = np.cos(3 * psi) * E[0] + np.sin(3 * psi) * E[8]
    assert np.abs(kap - kap_an).max() < 1e-12
    for tau, n in TR.items():
        Xs = [u(2 * np.pi * k / 3 + psi, n[k]) for k in range(3)]
        mx["links"] = max(mx["links"], np.abs(mul(mul(Xs[0], Xs[1]), Xs[2]) + tau * kap).max())
        mx["rechts"] = max(mx["rechts"], np.abs(mul(Xs[0], mul(Xs[1], Xs[2])) + tau * (np.cos(3 * psi) * E[0] - np.sin(3 * psi) * E[8])).max())
        mx["zyklisch"] = max(mx["zyklisch"], np.abs(mul(mul(Xs[1], Xs[2]), Xs[0]) + tau * kap).max(), np.abs(mul(mul(Xs[2], Xs[0]), Xs[1]) + tau * kap).max())
        mx["transp"] = max(mx["transp"], np.abs(mul(mul(Xs[1], Xs[0]), Xs[2]) - tau * kap).max())
print(f"  (X0X1)X2 + tau kappa(psi): {mx['links']:.1e};  X0(X1X2) + tau conj-kappa: {mx['rechts']:.1e};  zyklisch gleich: {mx['zyklisch']:.1e};  Transposition dreht um: {mx['transp']:.1e}")
print(f"  kappa(psi) = cos 3psi + sin 3psi e8 (gegen exp(theta G) 1 geprueft)")

print("\nC3 (nicht blind): A = sign <kappa, (F0 F1) F2>, F_k = (2/3) o_k X_k; Vorzeichen einzelner n_k und J")
rng = np.random.default_rng(489); KAP = (E[0] + E[8]) / np.sqrt(2)
def Aval(delta, n, kap=KAP):
    X = [u(2 * np.pi * k / 3, n[k]) for k in range(3)]; fdir = u(-delta, np.ones(16))  # nur fuer o_k
    o = [np.cos(delta + 2 * np.pi * k / 3) for k in range(3)]
    F = [(2 / 3) * o[k] * X[k] for k in range(3)]
    return float(kap @ mul(mul(F[0], F[1]), F[2])), F
for nm, dlt in (("Im-Baum pi/12 - x", np.pi / 12 - 0.0395773407), ("Re-Baum pi/6 - x", np.pi / 6 - 0.0395773407), ("Gegenzweig pi/6 + x", np.pi / 6 + 0.0395773407)):
    for tau, n in TR.items():
        a0, F = Aval(dlt, n)
        worst = 0
        for sg in itertools.product((1, -1), repeat=3):
            n2 = tuple(sg[k] * n[k] for k in range(3))
            X = [u(2 * np.pi * k / 3, n2[k]) for k in range(3)]
            o = [sg[k] * np.cos(dlt + 2 * np.pi * k / 3) for k in range(3)]     # Amplituden so, dass das Feld dasselbe bleibt
            F2 = [(2 / 3) * o[k] * X[k] for k in range(3)]
            worst = max(worst, abs(float(KAP @ mul(mul(F2[0], F2[1]), F2[2])) - a0))
        aJ = float((J @ KAP) @ mul(mul(J @ F[0], J @ F[1]), J @ F[2]))
        pred = -tau * (2 / 3) ** 3 * np.cos(3 * dlt) / 4 / np.sqrt(2)
        print(f"  {nm:20s} tau = {tau:+d}: <kappa,(F0F1)F2> = {a0:+.6f} (Formel -tau (2/3)^3 cos3d/(4 sqrt2) = {pred:+.6f});  Umbenennen der n_k: Rest {worst:.1e};  nach J: {aJ:+.6f}")

print("  Invarianz von <kappa,(F0F1)F2> unter allen 16 Spiegeln/Automorphismen aus C1 (Feld und Kern mit Theta abgebildet):")
a0, F = Aval(np.pi / 12 - 0.0395773407, TR[+1])
dev = max(abs(float((f["Th"] @ KAP) @ mul(mul(f["Th"] @ F[0], f["Th"] @ F[1]), f["Th"] @ F[2])) - a0) for f in found)
print(f"    max Abweichung {dev:.1e}  => A ist unter keiner dieser Abbildungen umkehrbar")
Pi3 = np.eye(16); Pi3[3, 3] = Pi3[11, 11] = -1
print(f"    Ebenen-Spiegelung Pi_3 (kein Spiegel der Feldgleichung, vertauscht aber mit G): A -> {float((Pi3 @ KAP) @ mul(mul(Pi3 @ F[0], Pi3 @ F[1]), Pi3 @ F[2])) / a0:+.1f} A")

print("\nC5 (nicht blind): K-invariante Form  A^ = sign <kappa, (F_a F_b) F_c>, (a, b, c) nach wachsendem Ueberlapp o geordnet")
for dlt in (np.pi / 6 - 0.0395773407, -(np.pi / 6 - 0.0395773407), np.pi / 12 - 0.0395773407, -(np.pi / 12 - 0.0395773407)):
    for tau, n in TR.items():
        o = np.array([np.cos(dlt + 2 * np.pi * k / 3) for k in range(3)]); a, b, c = np.argsort(o)
        _, F = Aval(dlt, n)
        Ah = np.sign(float(KAP @ mul(mul(F[a], F[b]), F[c])))
        sg_tree = np.sign(dlt) * np.pi / 6
        ok = [sg for sg in (1, -1) if (lambda r: r[0] < 1e-9 and r[1] > 0)(resid(sg_tree, n, sg))]
        print(f"  delta = {np.degrees(dlt):+8.3f} Grad, tau = {tau:+d}: Reihenfolge {(a, b, c)}, A^ = {Ah:+.0f};  sigma aus H269 bei delta_Baum = {np.degrees(sg_tree):+.0f} Grad: {ok};  -tau sign(delta) = {-tau * np.sign(dlt):+.0f}")

print("\nC4 (nicht blind): Kette A = +1 => tau = -1 => sigma (H269 bei delta = +pi/6) => Gesamtmodell")
for tau, n in TR.items():
    ok = [sg for sg in (1, -1) if (lambda r: r[0] < 1e-9 and r[1] > 0)(resid(np.pi / 6, n, sg))]
    A = np.sign(Aval(np.pi / 6 - 0.0395773407, n)[0])
    r = case(ok[0], 1, "id", False)
    print(f"  tau = {tau:+d}: A = {A:+.0f}, sigma = {ok};" + line(f" s = {ok[0]:+d}", r))
print("Ende k489c.")
