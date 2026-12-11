"""H576 (k849): Marken 0, 60, 120 Grad der Kernwoerter (Lage N) gegen die Kopien-Z3. Vorab: Vorab_H576.md (Commit aaccd413).
Aufruf: python3 k849_test_h576.py > k849_out.txt
Konstruktion wie k840-k844 (Sedenionen, L8, R8, C16, J_B = L8.C16, G = -L8/2 - R8, K = (L8+R8)/2)."""
import itertools
from collections import Counter
import numpy as np
from scipy.linalg import expm
N = 16; rng = np.random.default_rng(576); rad = np.radians; deg = np.degrees
def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mr(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mr(a, c) - mr(conj(d), b), mr(d, a) + mr(b, conj(c))])
E = np.eye(N); TT = np.array([[mr(E[i], E[j]) for j in range(N)] for i in range(N)])
def mul(x, y): return np.tensordot(x, TT, 1).T @ y
L8 = np.array([mul(E[8], E[k]) for k in range(N)]).T; R8 = np.array([mul(E[k], E[8]) for k in range(N)]).T
C16 = np.diag([1.0] * 8 + [-1.0] * 8); JB = L8 @ C16; G = -0.5 * L8 - R8; K = 0.5 * (L8 + R8); KI = [0, 8]
def u(th, q): return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])
TN = [E[1], E[2], E[4]]; PHI = 0.0395773
def fields_al(al): return [u(al[k], TN[k]) for k in range(3)]
def fields(d): return fields_al([2 * np.pi * k / 3 - d for k in range(3)])
def bracketings(n):
    if n == 1: return ["x"]
    return [(a, b) for i in range(1, n) for a in bracketings(i) for b in bracketings(n - i)]
def leftn(n):
    t = "x"
    for _ in range(n - 1): t = (t, "x")
    return t
def rightn(n):
    t = "x"
    for _ in range(n - 1): t = ("x", t)
    return t
def ev(tree, letters):
    it = iter(letters)
    def rec(t): return next(it) if t == "x" else mul(rec(t[0]), rec(t[1]))
    return rec(tree)
def wordlist(degs, alltrees=False):
    out = []
    for n in degs:
        trees = bracketings(n) if alltrees else [leftn(n), rightn(n)]
        for idx in itertools.product(range(3), repeat=n):
            for ti, tr in enumerate(trees): out.append((idx, ti, tr))
    return out
def angle(w):
    """Kernwinkel mod 180 in Grad, oder None, wenn das Wort nicht rein im Kern liegt."""
    k2 = w[0] ** 2 + w[8] ** 2; n2 = w @ w
    if n2 < 1e-20 or k2 / n2 < 1 - 1e-10: return None
    return float(deg(np.arctan2(w[8], w[0])) % 180)
def mark(a):
    if a is None: return "-"
    for m in (0, 60, 120):
        if min(abs(a - m), abs(a - m - 180), abs(a - m + 180)) < 1e-6: return m
    return "andere(%.3f)" % a
WL = wordlist((2, 4, 6))

print("=" * 100); print("Teil A (nicht blind): Klassen vor und nach Kopien-Operationen auf den Buchstaben"); print("=" * 100)
PSI = -expm(rad(120) * G)
def aut_defect(P): return float(np.abs(np.einsum('kc,ijc->ijk', P, TT) - np.einsum('ai,bj,abk->ijk', P, P, TT)).max())
gfound = None; perm = {1: 2, 2: 4, 4: 1, 3: 6, 6: 5, 5: 3, 7: 7}
for sg in itertools.product((1, -1), repeat=7):
    P8 = np.zeros((8, 8)); P8[0, 0] = 1
    for i in range(1, 8): P8[perm[i], i] = sg[i - 1]
    P = np.zeros((16, 16)); P[:8, :8] = P8; P[8:, 8:] = P8
    if aut_defect(P) < 1e-12 and sg[0] == 1 and sg[1] == 1 and sg[3] == 1: gfound = P; break
print("psi = -exp(120 G): Automorphismus-Defekt %.1e; g gefunden: %s" % (aut_defect(PSI), gfound is not None))
for lab, d in (("Baum pi/12", np.pi / 12), ("gemessen pi/12 - phi", np.pi / 12 - PHI)):
    F = fields(d); base = [mark(angle(ev(tr, [F[i] for i in idx]))) for idx, ti, tr in WL]
    cnt = Counter(base); print("%s: %d Woerter (Grad 2, 4, 6; links-/rechtsgenormt); Klassen: %s" % (lab, len(WL), dict((k, cnt[k]) for k in (0, 60, 120, "-"))))
    ops = {"k -> k+1 (Umbenennung)": [F[1], F[2], F[0]], "k -> -k (Spiegelung der Kopien)": [F[0], F[2], F[1]],
           "psi auf die Buchstaben": [PSI @ f for f in F], "exp(120 G) auf die Buchstaben": [expm(rad(120) * G) @ f for f in F]}
    if gfound is not None:
        TAU = PSI @ gfound; ops["tau = psi g auf die Buchstaben"] = [TAU @ f for f in F]
        print("   tau U_k = +-U_(k+1): %s" % [bool(min(np.abs(TAU @ F[k] - F[(k + 1) % 3]).max(), np.abs(TAU @ F[k] + F[(k + 1) % 3]).max()) < 1e-12) for k in range(3)])
    for nm, F2 in ops.items():
        new = [mark(angle(ev(tr, [F2[i] for i in idx]))) for idx, ti, tr in WL]
        tab = Counter((a, b) for a, b in zip(base, new) if a != "-" or b != "-")
        moved0 = sum(v for (a, b), v in tab.items() if a == 0 and b in (60, 120))
        print("   %-34s Uebergaenge alt->neu: %s | von 0 nach 60/120: %d" % (nm, dict(sorted(tab.items(), key=str)), moved0))

print(); print("=" * 100); print("Teil B (blind): freie Phasen alpha_k, ganzzahlige Form je Wort"); print("=" * 100)
ALS = [rng.uniform(0, 2 * np.pi, 3) for _ in range(5)]
CAND = [np.array(n) for n in itertools.product(range(-6, 7), repeat=3)]
CM = np.array(CAND)
def forms(WLx):
    """Fuer jedes Wort: Form (n0, n1, n2, c) mit Winkel = n.alpha + c*90 Grad mod 180, oder Status."""
    angs = []
    for al in ALS:
        F = fields_al(al); angs.append([angle(ev(tr, [F[i] for i in idx])) for idx, ti, tr in WLx])
    res = []
    pred = [np.degrees(CM @ al) for al in ALS]
    for j in range(len(WLx)):
        a = [angs[s][j] for s in range(5)]
        if all(x is None for x in a): res.append("-"); continue
        if any(x is None for x in a): res.append("teils rein"); continue
        best = None
        for c in (0, 1):
            ok = np.ones(len(CAND), bool)
            for s in range(5):
                dlt = (pred[s] + 90 * c - a[s] + 90) % 180 - 90; ok &= np.abs(dlt) < deg(1e-8)
            hits = np.nonzero(ok)[0]
            if len(hits):
                h = min(hits, key=lambda i: np.abs(CM[i]).sum()); best = (tuple(int(x) for x in CM[h]), c, len(hits)); break
        res.append(best if best else "keine Form")
    return res
def report(WLx, title):
    fr = forms(WLx); cnt = Counter(f if isinstance(f, str) else (f[0], f[1]) for f in fr)
    amb = sum(1 for f in fr if not isinstance(f, str) and f[2] > 1)
    print(title); print("   Formen (n0, n1, n2), Zusatz c*90 Grad: Anzahl  [mehrdeutig: %d]" % amb)
    for k, v in sorted(cnt.items(), key=lambda kv: (isinstance(kv[0], str), str(kv[0]))):
        if k == "-": continue
        if isinstance(k, str): print("      %-22s %5d" % (k, v)); continue
        n, c = k; sym = np.degrees(np.dot(n, [0, 2 * np.pi / 3, 4 * np.pi / 3])) + 90 * c - sum(n) * 15
        print("      %-14s c=%d  %5d   Ladung Summe n = %+d ; Marke am symmetrischen Punkt (Baum): %7.3f Grad" % (n, c, v, sum(n), sym % 180))
    return fr
frA = report(WL, "B1: 414er-Menge (Grad 2, 4, 6; links-/rechtsgenormt), 5 Phasensaetze (Saat 576)")
# Aufschluesselung der 60/120-Woerter nach Kante und Umlaufsinn am symmetrischen Punkt
F = fields(np.pi / 12); base = [mark(angle(ev(tr, [F[i] for i in idx]))) for idx, ti, tr in WL]
tab = Counter((b, f[0]) for b, f in zip(base, frA) if b in (60, 120) and not isinstance(f, str))
print("   Marke am Baum x Form:", dict(sorted(tab.items())))
ex = [(b, f[0], "".join(map(str, idx)), "L" if ti == 0 else "R") for (idx, ti, tr), b, f in zip(WL, base, frA) if b in (60, 120)][:6]
print("   Beispiele (Marke, Form, Buchstaben, Normung):", ex)
WL6 = wordlist((6,), alltrees=True)
report(WL6, "B2: Grad 6, alle 42 Klammerungen (%d Woerter)" % len(WL6))
WL8 = wordlist((8,))
report(WL8, "B3: Grad 8, links-/rechtsgenormt (%d Woerter)" % len(WL8))
WL35 = wordlist((3, 5, 7))
report(WL35, "B4: Grad 3, 5, 7, links-/rechtsgenormt (%d Woerter): Kontrolle, in (N) kein reines Kernwort erwartet" % len(WL35))

print(); print("=" * 100); print("Teil C (blind): Kanten-Regel fuer die Kernachsen der Beine"); print("=" * 100)
def leg(t, s): U = expm(rad(t) * G + rad(s) * K); return U @ JB @ U.T
def ray(Jm): B = Jm[np.ix_(KI, KI)]; ev_, V = np.linalg.eigh(B); v = V[:, 1]; return float(deg(np.arctan2(v[1], v[0])) % 180)
def dfix(p, g): return float(np.sum((g @ p - p) ** 2))
for lab, d in (("Baum pi/12", np.pi / 12), ("gemessen pi/12 - phi", np.pi / 12 - PHI)):
    F = fields(d); dd = deg(d); W = []
    for idx, ti, tr in WL:
        w = ev(tr, [F[i] for i in idx])
        if angle(w) is not None: W.append(w / np.linalg.norm(w))
    tk = [2 * dd + 270 - 240 * k for k in range(3)]
    print("%s: Feld-Beine t_k = %s; Felder schliessen (Defekt): %s; ungebogene Kernstrahlen: %s" % (lab, [round(t % 360, 4) for t in tk], ["%.1e" % dfix(F[k], leg(tk[k], 0)) for k in range(3)], [round(ray(leg(t, 0)), 4) for t in tk]))
    def count(marks):
        Js = [leg(t, ((m - ray(leg(t, 0)) + 90) % 180) - 90) for m, t in zip(marks, tk)]
        return sum(1 for w in W if min(dfix(w, g) for g in Js) < 1e-9), sum(1 for k in range(3) if dfix(F[k], Js[k]) < 1e-9)
    al = [2 * np.pi * k / 3 - d for k in range(3)]
    for sgn, nm in ((+1, "Kante gegenueber k, Umlaufsinn +"), (-1, "Kante gegenueber k, Umlaufsinn -")):
        em = [deg(sgn * 2 * (al[(k + 1) % 3] - al[(k + 2) % 3])) % 180 for k in range(3)]
        best = max((count([(m + c) % 180 for m in em]) + (c,) for c in np.arange(0, 180, 0.5)), key=lambda x: (x[0], x[1]))
        print("   Regel %-34s Marken der drei Beine %s ; beste gemeinsame Phase c = %.1f: Woerter %d/%d, Felder %d/3" % (nm, [round(x, 3) for x in em], best[2], best[0], len(W), best[1]))
    for marks in ((0, 60, 120), (0, 120, 60), (0, 0, 0), (60, 60, 60)):
        cW, cF = count(marks); print("   Vergleich freie Zuordnung %-14s Woerter %d/%d, Felder %d/3" % (marks, cW, len(W), cF))
    # Differenz-Regel: Marke = 2(alpha_a - alpha_b) als Funktion von a - b mod 3
    print("   Marken als Funktion von a - b (mod 3): ", {dab: round(deg(2 * (al[dab] - al[0])) % 180, 3) for dab in range(3)})
