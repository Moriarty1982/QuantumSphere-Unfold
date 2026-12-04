# k653 (H423): Legt der Bestand die vierte Richtung auf die Leptonachse e7? T1-T4 gemaess Vorab_H423.md (OHNE Urteil).
# Aufruf aus diesem Ordner: python3 k653_e7_h423.py > k653_out.txt
# Definitionen (Sedenion-Produkt, u, Gm, cases, tau/g, Ladungen) aus k650/k651/k517 kopiert.
import os, itertools, io, contextlib, importlib.util, subprocess, time
from collections import Counter
import numpy as np
from scipy.optimize import minimize
np.set_printoptions(linewidth=200, suppress=True)
HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.abspath(os.path.join(HERE, "..", "..")); ROOT = os.path.abspath(os.path.join(RES, "..", ".."))
deg = np.degrees

def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
def basis(i): v = np.zeros(16); v[i] = 1.0; return v
e = [basis(i) for i in range(16)]
TT = np.array([[mul_rek(e[i], e[j]) for j in range(16)] for i in range(16)])
def mul(x, y): return np.tensordot(x, TT, 1).T @ y
E8 = basis(8)
def u(th, q): return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])
Lm = np.array([mul(E8, basis(i)) for i in range(16)]).T; Rm = np.array([mul(basis(i), E8) for i in range(16)]).T
Gm = -0.5 * Lm - Rm
def cross(a, b): return 0.5 * (mul(a, b) - mul(b, a))
def idx(v): k = int(np.argmax(np.abs(v))); return k, int(np.sign(v[k]))
LINES = sorted({tuple(sorted((a, b, idx(mul(e[a], e[b]))[0]))) for a in range(1, 8) for b in range(1, 8) if a != b})
LINESET = set(LINES)
NONCOL = [t for t in itertools.combinations(range(1, 8), 3) if t not in LINESET]
def cases(trips):
    for t in trips:
        for perm in itertools.permutations(t):
            for sg in itertools.product((1, -1), repeat=3):
                yield tuple(s * e[i] for s, i in zip(sg, perm))
D = np.pi / 12; PHI = 0.0395773407; DS = D - PHI
def fields_from(delta, trip): return [u(2 * np.pi * k / 3 - delta, trip[k]) for k in range(3)]
EDGES = [(1, 2), (0, 2), (0, 1)]            # K1 = Y12, K2 = Y02, K3 = Y01 (H295)
def currents(U): return [cross(U[a], U[b]) for (a, b) in EDGES]
NCASES = list(cases(NONCOL)); GCASES = list(cases(LINES))
def n3_of(t): return mul(mul(t[0], t[1]), t[2])
def R4basis(n3): return np.concatenate([n3[:8], np.zeros(8)]), np.concatenate([np.zeros(8), n3[:8]])
def o8(a, b): return mul(np.concatenate([a, np.zeros(8)]), np.concatenate([b, np.zeros(8)]))[:8]
def frame(n0, n1, m):
    q = o8(n0, n1); return np.array([e[0][:8], n0, n1, q, m, o8(n0, m), o8(n1, m), o8(q, m)])
def autom(src, dst): return frame(*dst).T @ frame(*src)
def both(P8): P = np.zeros((16, 16)); P[:8, :8] = P8; P[8:, 8:] = P8; return P
def rot(d):
    M = np.eye(16)
    for i in range(1, 8):
        M[i, i] = np.cos(d); M[i + 8, i + 8] = np.cos(d); M[i + 8, i] = np.sin(d); M[i, i + 8] = -np.sin(d)
    return M
PSIM = rot(2 * np.pi / 3)
def aut_defect(P16): return float(np.abs(np.einsum('kc,ijc->ijk', P16, TT) - np.einsum('ai,bj,abk->ijk', P16, P16, TT)).max())
def tau_of_N(t):
    n = [q[:8] for q in t]; g = both(autom((n[0], n[1], n[2]), (n[1], n[2], n[0]))); return PSIM @ g, g
def unit(v): return v / np.linalg.norm(v)

print("=" * 110); print("H423 (k653)  Legt der Bestand die vierte Richtung auf e7? T1-T4 gemaess Vorab_H423.md (ohne Urteil)"); print("=" * 110)
print(f"Kontrolle: Faelle (N) {len(NCASES)}, (G) {len(GCASES)}, Geraden {len(LINES)}, phi = {PHI}, e8*e8 = {mul(E8,E8)[0]:+.0f}")

# ---------------- Ladungen (wie k650 / H407)
with contextlib.redirect_stdout(io.StringIO()):
    _spec = importlib.util.spec_from_file_location("fs", os.path.join(RES, "op3_family_su2_right_action_2026_11_14.py"))
    fs = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(fs)
    PSI_FS, SU3, P0, Pc, P3, P3b, Qstar_fs = fs.setup()
I16 = np.eye(16)
def Lop(x): return np.array([mul(x, basis(i)) for i in range(16)]).T
def Rop(x): return np.array([mul(basis(i), x) for i in range(16)]).T
def QLf(uu): return P0 @ (0.5 * I16 - 0.5j * Lop(uu)) @ P0 + (2 / 3) * P3 + (1 / 3) * P3b
def QRf(uu): return P0 @ (0.5 * I16 - 0.5j * Rop(uu)) @ P0 + (2 / 3) * P3 + (1 / 3) * P3b
QL = QLf(e[8]); QR = QRf(e[8])
def cn(A, B): return float(np.linalg.norm(A @ B - B @ A))
print(f"Kontrolle: Q^L_e8 = Q_* aus fs.setup(): {np.linalg.norm(QL - Qstar_fs):.1e}; |[Q^L,G]| = {cn(QL,Gm):.1e}, |[Q^R,G]| = {cn(QR,Gm):.1e}; |[Q^L,psi]| = {cn(QL,PSIM):.1e}, |[Q^R,psi]| = {cn(QR,PSIM):.1e}; |[Q^L, psi(fs)]| = {cn(QL,PSI_FS):.1e}")
print(f"  (psi(fs) gegen rot(2pi/3): |diff| = {np.linalg.norm(PSI_FS - PSIM):.1e})")
def sectors(Q):
    w, V = np.linalg.eigh((Q + Q.conj().T) / 2); out = {}
    for q in sorted({round(x, 6) for x in w}):
        Vq = V[:, np.abs(w - q) < 1e-6]; out[q] = Vq @ Vq.conj().T
    return out
SEC = {"L": sectors(QL), "R": sectors(QR)}
print("Spektrum Q^L:", {q: int(round(np.real(np.trace(P)))) for q, P in SEC["L"].items()}, "; Q^R:", {q: int(round(np.real(np.trace(P)))) for q, P in SEC["R"].items()})
def sw(v, S):
    v = np.asarray(v, complex); n = np.real(v.conj() @ v)
    return {q: float(np.real(v.conj() @ P @ v) / n) for q, P in S.items() if np.real(v.conj() @ P @ v) / n > 1e-9}
def fmt(d): return "; ".join(f"q={q:.4f}: {x:.4f}" for q, x in d.items())
def in_third(v, S):  # Gewicht auf q in {1/3, 2/3}
    d = sw(v, S); return sum(x for q, x in d.items() if abs(q - 1/3) < 1e-4 or abs(q - 2/3) < 1e-4)

# ---------------- g in (G) (aus k517): Familie der Ordnung-3-Automorphismen mit n_k -> n_k+1
rng = np.random.default_rng(653)
def gG_family(t, nstart):
    n0, n1, n2 = (q[:8] for q in t)
    Hperp = [e[i][:8] for i in range(1, 8) if abs(np.dot(e[i][:8], n0)) + abs(np.dot(e[i][:8], n1)) + abs(np.dot(e[i][:8], n2)) < 1e-12]
    m0 = Hperp[0]
    def gg(c): mp = unit(sum(ci * h for ci, h in zip(c, Hperp))); return both(autom((n0, n1, m0), (n1, n2, mp)))
    sols = []
    for _ in range(nstart):
        r = minimize(lambda c: np.sum((np.linalg.matrix_power(gg(c), 3) - np.eye(16)) ** 2), rng.normal(size=4), method="BFGS", options={"gtol": 1e-12})
        if r.fun < 1e-16: sols.append(gg(unit(r.x)))
    # Sonderfall: g e7 = e7 (nur wenn e7 nicht auf der Geraden): m0 = e7 -> m' = e7
    gspec = None
    if not any(abs(q[7]) > 0.5 for q in t):
        gspec = both(autom((n0, n1, e[7][:8]), (n1, n2, e[7][:8])))
    return sols, gspec
def fixdim(g16):
    w = np.linalg.eigvals(g16[:8, :8][1:, 1:]); return int(np.sum(np.abs(w - 1) < 1e-6))

# =========================================================== T1
print("\n" + "=" * 110 + "\nT1  Normen [Q_*, g], [Q_*, tau], [Q^R_e8, tau] je Fall (tau = psi g)\n" + "=" * 110)
TOL = 1e-9
rowsN = []
for t in NCASES:
    tau, g = tau_of_N(t); n3 = n3_of(t)
    rowsN.append(dict(t=t, k3=idx(n3)[0], s3=idx(n3)[1], QLg=cn(QL, g), QLt=cn(QL, tau), QRg=cn(QR, g), QRt=cn(QR, tau), ge7=float(np.linalg.norm(g @ e[7] - e[7]))))
def tabN(key): return Counter((r["k3"] == 7, r[key] < TOL) for r in rowsN)
print("(N): 1344 Faelle; n3 = (n0 n1) n2. n3 = +-e7 in", sum(r["k3"] == 7 for r in rowsN), "Faellen (n3 = +e7:", sum(r["k3"] == 7 and r["s3"] > 0 for r in rowsN), ", -e7:", sum(r["k3"] == 7 and r["s3"] < 0 for r in rowsN), ")")
print("   Kreuztabelle (n3 = +-e7?, Norm < 1e-9?) -> Anzahl:")
for key, nm in (("QLg", "[Q^L_e8, g]"), ("QLt", "[Q^L_e8, tau]"), ("QRg", "[Q^R_e8, g]"), ("QRt", "[Q^R_e8, tau]")):
    c = tabN(key); print(f"   {nm:14s}: n3=+-e7 & Norm0: {c[(True,True)]:4d} | n3=+-e7 & Norm>0: {c[(True,False)]:4d} | n3!=e7 & Norm0: {c[(False,True)]:4d} | n3!=e7 & Norm>0: {c[(False,False)]:4d}")
    print(f"      Normwerte (gerundet 1e-6, Anzahl): {dict(sorted(Counter(round(r[key],6) for r in rowsN).items()))}")
both_ok = [r for r in rowsN if r["QLg"] < TOL and r["QLt"] < TOL]
print(f"   (c1) [Q_*,g]=0 und [Q_*,tau]=0: {len(both_ok)} Faelle; davon n3 = +-e7: {sum(r['k3']==7 for r in both_ok)}; genau die Menge n3 = +-e7: {len(both_ok)==sum(r['k3']==7 for r in rowsN) and all(r['k3']==7 for r in both_ok)}")
both_okR = [r for r in rowsN if r["QRg"] < TOL and r["QRt"] < TOL]
print(f"   (c1) mit Q^R_e8: {len(both_okR)} Faelle; davon n3 = +-e7: {sum(r['k3']==7 for r in both_okR)}; Menge gleich der von Q^L: {({id(r['t']) for r in both_ok}=={id(r['t']) for r in both_okR})}")
print(f"   |g e7 - e7| = 0 in {sum(r['ge7']<TOL for r in rowsN)} Faellen; deckungsgleich mit [Q_*,g]=0: {all((r['ge7']<TOL)==(r['QLg']<TOL) for r in rowsN)}")
print(f"   [Q_*, psi] = 0 (alle Faelle, unabhaengig von g): {cn(QL,PSIM):.1e};  also [Q_*,tau] = [Q_*, psi g] = psi [Q_*, g]: |[Q_*,tau]| - |[Q_*,g]| max {max(abs(r['QLt']-r['QLg']) for r in rowsN):.1e}")
print("   n3 pro Basisrichtung (Anzahl Faelle) und Faelle mit [Q_*,g]=0 darin: " + ", ".join(f"e{k}: {sum(r['k3']==k for r in rowsN)}/{sum(r['k3']==k and r['QLg']<TOL for r in rowsN)}" for k in range(1, 8)))
print("   Beispiele n3 = e3 (Fall, Norm [Q_*,g]):", [ (tuple(f"{idx(q)[1]:+d}e{idx(q)[0]}" for q in r['t']), round(r['QLg'],4)) for r in rowsN if r['k3']==3][:3])

print("\n(G): g nicht eindeutig (H300: Familie, feste Raeume dim 1 und 3). Je Fall Stichprobe der Loesungen g^3 = 1, g n_k = n_k+1 (BFGS, 12 Starts) plus Sonderfall g e7 = e7 (nur wenn e7 nicht auf der Geraden).")
t0 = time.time(); rowsG = []
for ci, t in enumerate(GCASES):
    sols, gspec = gG_family(t, 12)
    online = any(abs(q[7]) > 0.5 for q in t)
    nr = []
    for g in sols:
        tau = PSIM @ g; nr.append(dict(fd=fixdim(g), QLg=cn(QL, g), QLt=cn(QL, tau), QRt=cn(QR, tau), ge7=float(np.linalg.norm(g @ e[7] - e[7]))))
    sp = None
    if gspec is not None:
        tau = PSIM @ gspec; sp = dict(fd=fixdim(gspec), QLg=cn(QL, gspec), QLt=cn(QL, tau), QRt=cn(QR, tau), ge7=float(np.linalg.norm(gspec @ e[7] - e[7])), cyc=bool(np.allclose(np.linalg.matrix_power(gspec,3), np.eye(16))),
                  cyc2=all(np.allclose(gspec @ q, t[(k+1)%3]) for k, q in enumerate(t)), defect=aut_defect(gspec))
    rowsG.append(dict(t=t, online=online, sols=nr, spec=sp))
print(f"   {len(GCASES)} (G)-Faelle bearbeitet in {time.time()-t0:.0f} s; Loesungen je Fall (min/max): {min(len(r['sols']) for r in rowsG)}/{max(len(r['sols']) for r in rowsG)}; Faelle mit e7 auf der Geraden: {sum(r['online'] for r in rowsG)}")
allsols = [s for r in rowsG for s in r["sols"]]
print(f"   Stichprobe insgesamt {len(allsols)} g; feste Raeume (Dimension -> Anzahl): {dict(Counter(s['fd'] for s in allsols))}")
print(f"   Stichprobe: [Q_*,g] = 0 in {sum(s['QLg']<TOL for s in allsols)} von {len(allsols)}; [Q_*,tau] = 0 in {sum(s['QLt']<TOL for s in allsols)}; [Q^R,tau] = 0 in {sum(s['QRt']<TOL for s in allsols)}; min [Q_*,g] = {min(s['QLg'] for s in allsols):.4f}")
off = [r for r in rowsG if not r["online"]]; on = [r for r in rowsG if r["online"]]
print(f"   Geraden ohne e7: {len(off)} Faelle (je {len(off[0]['sols'])}.. Loesungen), Geraden mit e7: {len(on)} Faelle")
spl = [r["spec"] for r in off]
print(f"   Sonderfall g e7 = e7 (nur Geraden ohne e7, {len(spl)} Faelle): Automorphismus-Defekt max {max(s['defect'] for s in spl):.1e}, g^3 = 1 in {sum(s['cyc'] for s in spl)}, g n_k = n_k+1 in {sum(s['cyc2'] for s in spl)}; feste Raeume {dict(Counter(s['fd'] for s in spl))}; |g e7 - e7| max {max(s['ge7'] for s in spl):.1e}")
print(f"      [Q_*,g] = 0 in {sum(s['QLg']<TOL for s in spl)}/{len(spl)}; [Q_*,tau] = 0 in {sum(s['QLt']<TOL for s in spl)}/{len(spl)}; [Q^R,tau] = 0 in {sum(s['QRt']<TOL for s in spl)}/{len(spl)}; Normwerte [Q_*,g]: {dict(sorted(Counter(round(s['QLg'],6) for s in spl).items()))}")
print(f"   Geraden mit e7: kein g kann e7 festlassen (g n_k = n_k+1 verschiebt e7 auf eine andere Richtung): [Q_*,g] in Stichprobe min " + (f"{min(s['QLg'] for r in on for s in r['sols']):.4f}" if on and all(r['sols'] for r in on) else "n.a."))
print(f"   (c1) in (G): mindestens ein g mit [Q_*,g]=[Q_*,tau]=0 gibt es in {sum(1 for r in off if r['spec']['QLg']<TOL)} der {len(rowsG)} (G)-Faelle (alle ohne e7 auf der Geraden); in {len(on)} Faellen (e7 auf der Geraden) keines in der Stichprobe: {all(all(s['QLg']>TOL for s in r['sols']) for r in on)}")
print("   Abgedeckte (G)-Faelle und g: alle 336 (7 Geraden x 6 Permutationen x 8 Vorzeichen); g = Stichprobe aus der in k517 gefundenen Familie (feste Raeume dim 1 und 3) je Fall, nicht die ganze kontinuierliche Familie, plus der Sonderfall g e7 = e7.")

# =========================================================== T2
print("\n" + "=" * 110 + "\nT2  Ladungsverteilung von U_k und K_a (c2: alles auf q in {1/3, 2/3}), delta = pi/12 (Baum) und pi/12 - phi (Registerpunkt)\n" + "=" * 110)
def case_c2(t, S):
    worst = 0.0
    for dl in (D, DS):
        U = fields_from(dl, t); K = currents(U)
        for v in U + K:
            if np.linalg.norm(v) > 1e-12: worst = max(worst, 1 - in_third(v, S))
    return worst
resN = {nm: [case_c2(t, S) for t in NCASES] for nm, S in SEC.items()}
resG = {nm: [case_c2(t, S) for t in GCASES] for nm, S in SEC.items()}
for nm in ("L", "R"):
    wN = np.array(resN[nm]); wG = np.array(resG[nm]); k7 = np.array([r["k3"] == 7 for r in rowsN])
    print(f"  Q^{nm}_e8: (N) c2 erfuellt (Gewicht ausserhalb {{1/3,2/3}} < 1e-9) in {int((wN<TOL).sum())}/{len(wN)} Faellen; davon n3=+-e7: {int(((wN<TOL)&k7).sum())}, n3!=e7: {int(((wN<TOL)&~k7).sum())}; max Gewicht ausserhalb: {wN.max():.2e}")
    print(f"           (G) c2 erfuellt in {int((wG<TOL).sum())}/{len(wG)} Faellen; max Gewicht ausserhalb: {wG.max():.2e}")
print("  Kanonischer (N)-Fall e1,e2,e4 (n3 = e7), delta = pi/12: Sektorgewichte je Feld und Kantenstrom")
tN = (e[1], e[2], e[4])
for nm, S in SEC.items():
    U = fields_from(D, tN); K = currents(U)
    for k in range(3): print(f"     Q^{nm}  U_{k}: {fmt(sw(U[k], S))}")
    for a in range(3): print(f"     Q^{nm}  K_{a+1}: {fmt(sw(K[a], S))}")
k650_note = "H407: U_k und K_a liegen genau auf q = 1/3, 2/3, je 1/4 auf den vier Zellen (q, g=+-1/2)."
print("  " + k650_note)
print("  Sektormuster aller Felder/Stroeme ueber 1344 (N)-Faelle (Q^L): " + str(dict(Counter(tuple(sorted((round(q,3), round(x,3)) for q, x in sw(v, SEC['L']).items())) for t in NCASES for v in fields_from(D, t) + currents(fields_from(D, t))))))


def offcount(t, S):
    c = 0
    for dl in (D, DS):
        U = fields_from(dl, t)
        for v in U + currents(U):
            if np.linalg.norm(v) > 1e-12 and 1 - in_third(v, S) > TOL: c += 1
    return c
print("  Zahl der Objekte (6 je delta, 2 delta) ausserhalb {1/3,2/3} je Fall (Q^L) -> Anzahl Faelle: (N) n3=+-e7: " + str(dict(Counter(offcount(t, SEC['L']) for t, r in zip(NCASES, rowsN) if r['k3'] == 7))) + "; (N) n3!=e7: " + str(dict(Counter(offcount(t, SEC['L']) for t, r in zip(NCASES, rowsN) if r['k3'] != 7))))
print("  (G): c2 erfuellt  <=> e7 nicht auf der Geraden? " + str(all((w < TOL) == (not r['online']) for w, r in zip(resG['L'], rowsG))) + "; Objekte ausserhalb (G) mit e7 auf Gerade: " + str(dict(Counter(offcount(t, SEC['L']) for t, r in zip(GCASES, rowsG) if r['online']))))

# =========================================================== T4
print("\n" + "=" * 110 + "\nT4  Bericht fuer n3 = +-e7: R4 = span{n3, n3 e8} als Ladungs-/G-Raum\n" + "=" * 110)
cases7 = [r for r in rowsN if r["k3"] == 7]
pat = Counter()
for r in cases7:
    n3 = n3_of(r["t"]); b1, b2 = R4basis(n3)
    for nm, S in SEC.items():
        pat[(nm, tuple(sorted((round(q, 3), round(x, 3)) for q, x in sw(b1, S).items())), tuple(sorted((round(q, 3), round(x, 3)) for q, x in sw(b2, S).items())))] += 1
print(f"  {len(cases7)} Faelle mit n3 = +-e7. Sektorgewichte von b1 = (n3,0), b2 = (0,n3) ueber diese Faelle (Ladung, b1-Muster, b2-Muster -> Anzahl):")
for k, v in pat.items(): print("    ", k, "->", v)
n3 = e[7]; b1, b2 = R4basis(n3)
for nm, S in SEC.items():
    print(f"  Q^{nm}: b1 {fmt(sw(b1,S))} | b2 {fmt(sw(b2,S))} | b1+i b2 {fmt(sw(b1+1j*b2,S))} | b1-i b2 {fmt(sw(b1-1j*b2,S))}")
    print(f"        Kern: e0 {fmt(sw(e[0],S))} | e8 {fmt(sw(E8,S))} | e0+i e8 {fmt(sw(e[0]+1j*E8,S))} | e0-i e8 {fmt(sw(e[0]-1j*E8,S))}")
    # Eigenvektoren von Q auf span{b1,b2,e0,e8}: Q-Matrix
    Bq = np.array([b1, b2, e[0], E8]).T
    Qm = Bq.T @ (QL if nm == "L" else QR) @ Bq
    print(f"        Q auf span{{b1,b2,e0,e8}} (Basis b1,b2,e0,e8):\n{np.round(Qm,6)}")
    print(f"        Leck aus span{{b1,b2,e0,e8}}: {max(np.linalg.norm((QL if nm=='L' else QR)@b - Bq@(Bq.T@((QL if nm=='L' else QR)@b))) for b in Bq.T):.1e}")
Bm = np.vstack([b1, b2]).T
Gblk = Bm.T @ Gm @ Bm
print(f"  G auf R4 (b1,b2): {Gblk.tolist()}  Frequenz |G| = {abs(Gblk[1,0]):.4f}; Leck {max(np.linalg.norm(Gm@b - Bm@(Bm.T@(Gm@b))) for b in (b1,b2)):.1e}")
print(f"  G auf Kern (e0,e8): G e0 = {float((Gm@e[0])@E8):+.4f} e8, G e8 = {float((Gm@E8)@e[0]):+.4f} e0 (Frequenz {abs(float((Gm@e[0])@E8)):.4f})")
for nm, S in SEC.items():
    Q = QL if nm == "L" else QR
    print(f"  [Q^{nm}, G] auf R4: {cn(Q@Bm@Bm.T, Gm@Bm@Bm.T):.1e}; Q^{nm}-Eigenwerte der Zustaende b1+-i b2 und G-Eigenwert: " + "; ".join(f"{s}: q-Gewichte {fmt(sw(b1+s*1j*b2,S))}, G-Eigenwert {np.real((b1+s*1j*b2).conj()@Gm@(b1+s*1j*b2)/((b1+s*1j*b2).conj()@(b1+s*1j*b2))) if False else (( (b1+s*1j*b2).conj()@Gm@(b1+s*1j*b2))/((b1+s*1j*b2).conj()@(b1+s*1j*b2))):.4f}" for s in (1,-1)))
print("  H409 (geladenes Lepton im Kern): hier nur die Zahlen oben; Vergleich: Kernzustaende e0, e8 tragen unter Q^L q = (siehe Zeile Kern), R4-Zustaende b1, b2 tragen (siehe Zeile b1, b2). Keine Deutung.")

# =========================================================== T3
print("\n" + "=" * 110 + "\nT3  Fundstellen (Datei:Zeile, nur Zitate, ohne Bewertung)\n" + "=" * 110)
def gg(pat, paths, n=14):
    r = subprocess.run(["grep", "-rn", "-I", "-i", "-E", "--include=*.tex", "--include=*.md", pat] + paths, capture_output=True, text=True, cwd=ROOT).stdout.splitlines()
    r = [l for l in r if "vierte_richtung_e7_h423" not in l and "masse_waehlt_generation_h422" not in l]
    out = [l[:260] for l in r[:n]]
    if len(r) > n: out.append(f"   ... ({len(r)} Treffer insgesamt, {n} gezeigt)")
    return out
PATHS = ["sources/research/parts", "notes/research"]
for nm, pat in (("'gleiche Ladung'", "gleiche[nr]? Ladung"), ("'kopientreu'", "kopientreu"), ("'Ladung vertauscht mit psi/tau'", "(Ladung|Q_?\\*?)[^.]{0,40}vertauscht[^.]{0,30}(psi|ψ|τ|tau)"),
                ("'r65.3'", "r65\\.3"), ("'Ladung ... gleich fuer alle Generationen/Kopien'", "Ladung[^.]{0,60}(alle (drei )?(Generationen|Kopien)|jede[rn]? Kopie)"), ("'Q ... ψ-fest / psi-fest'", "(ψ|psi)-fest"),
                ("'Ladungsachse' (Wahl)", "Ladungsachse[^.]{0,60}(Wahl|waehl|wähl|gesetzt|Setzung|Postulat)")):
    print(f"  {nm}:")
    for l in gg(pat, PATHS): print("     " + l)
print("\n  Woertliche Zitate (Datei:Zeile) zu den oben gefundenen Stellen:")
QUOTES = [("sources/research/parts/v4100-post-release-layers.tex", 8706, 8719), ("sources/research/parts/v5-research-layers.tex", 3898, 3898),
          ("notes/research/hilbert_shift_felder_2026_11_24/ladung_kopie_uhr_h408/Erkundung_H408.md", 8, 9), ("notes/research/hilbert_shift_felder_2026_11_24/ladung_kopie_uhr_h408/Erkundung_H408.md", 48, 48),
          ("notes/research/hilbert_shift_felder_2026_11_24/ladungserhaltung_ct003_h409/Ergebnis_H409.md", 37, 37),
          ("notes/research/hilbert_shift_felder_2026_11_24/standardphysik_h179/Vorab_Notiz_H179_Standarderwartung_Up_Down.md", 13, 13),
          ("notes/research/hilbert_shift_felder_2026_11_24/generationszahl_h138/Ergebnis_H140_Kopien_als_Generationen.md", 33, 33)]
for f, a, b in QUOTES:
    with open(os.path.join(ROOT, f), encoding="utf-8") as fh: L = fh.read().splitlines()
    for i in range(a, b + 1): print(f"     {f}:{i}: {L[i-1][:420]}")

print("\nEnde k653.")
