"""H595 (k868): Phasenformel der Kernwoerter in Grad 8, direkt aus Sedenionen-Produkten.
Vorab: Vorab_H595_Phasenformel_Grad8.md (Commit 3cb85517).
Unabhaengige Implementierung: eigene Stapel-Cayley-Dickson-Multiplikation, keine Vorzeichentabelle,
kein Import aus H576 oder der Pleccative-Erkundung. Aufruf: python3 k868_test_h595.py > k868_out.txt"""
import itertools, sys, time
from collections import Counter
from functools import lru_cache
import numpy as np

PHI = 0.0395773
NPASS = 0; NFAIL = 0
def check(name, ok, info=""):
    global NPASS, NFAIL
    if ok: NPASS += 1
    else: NFAIL += 1
    print(("PASS " if ok else "FAIL ") + name + ((" | " + info) if info else ""), flush=True)

def conj(x):
    y = -x.copy(); y[..., 0] = x[..., 0]; return y
def cd(x, y):
    """Cayley-Dickson im Stapel, letzte Achse = Komponenten. (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c))."""
    n = x.shape[-1]
    if n == 1: return x * y
    h = n // 2
    a, b, c, d = x[..., :h], x[..., h:], y[..., :h], y[..., h:]
    return np.concatenate([cd(a, c) - cd(conj(d), b), cd(d, a) + cd(b, conj(c))], axis=-1)

@lru_cache(None)
def trees(n):
    if n == 1: return ("x",)
    return tuple((a, b) for i in range(1, n) for a in trees(i) for b in trees(n - i))

# Phasenpunkte: Basis + Stoerung je Phase (zur Ablesung der ganzzahligen n_j)
rng = np.random.default_rng(595)
BASE = rng.uniform(0, 2 * np.pi, 3)
EPS = 1e-3
PTS = np.array([BASE] + [BASE + EPS * np.eye(3)[j] for j in range(3)])  # (4,3)

def leaves(units):
    """units: Indizes der drei Felder. Gibt (3, 4, 16) Blattwerte an den vier Phasenpunkten."""
    L = np.zeros((3, len(PTS), 16))
    for j, e in enumerate(units):
        L[j, :, e] = np.cos(PTS[:, j]); L[j, :, e + 8] = np.sin(PTS[:, j])
    return L

def eval_degree(n, L):
    """Alle Klammerungen und Buchstabenfolgen des Grads n. Liefert Liste von (tree_id, letters(Nw,n), vals(Nw,4,16))."""
    seqs = np.array(list(itertools.product(range(3), repeat=n)), dtype=np.int8)
    for ti, tr in enumerate(trees(n)):
        pos = [0]
        def rec(t):
            if t == "x":
                k = pos[0]; pos[0] += 1
                return L[seqs[:, k]]  # (Nw,4,16)
            return cd(rec(t[0]), rec(t[1]))
        yield ti, seqs, rec(tr)

def classify(vals):
    """vals (Nw,4,16). Kernwort-Maske, n-Vektor (Nw,3) ganzzahlig, Rundungsfehler."""
    nrm = np.sqrt((vals[:, 0] ** 2).sum(-1))
    core = (vals[:, 0, 0] ** 2 + vals[:, 0, 8] ** 2) / nrm ** 2 > 1 - 1e-10
    th = np.arctan2(vals[:, :, 8], vals[:, :, 0])  # (Nw,4)
    dth = (th[:, 1:] - th[:, :1] + np.pi) % (2 * np.pi) - np.pi
    nr = dth / EPS
    n = np.rint(nr).astype(int)
    err = np.abs(nr - n).max(axis=1) if len(nr) else np.zeros(0)
    return core, n, err

def angle_at(vals_fn, d):
    pass

def run(units, maxdeg, label, recursion=None, do45=True):
    L = leaves(units)
    hist_all = {}
    forms = Counter()
    worst_err = 0.0; bad_form = 0; bad_angle = 0; near45 = []
    # zweite Auswertung am Baumwert und gemessenen delta: direkte Felder
    for n in range(1, maxdeg + 1):
        t0 = time.time()
        hist = Counter(); ncore = 0; nwords = 0
        for ti, seqs, vals in eval_degree(n, L):
            nwords += len(seqs)
            core, nv, err = classify(vals)
            if not core.any(): continue
            nv = nv[core]; err = err[core]; ncore += int(core.sum())
            worst_err = max(worst_err, float(err.max()))
            for row in map(tuple, nv): forms[row] += 1
            if label == "N":
                ev_ = (nv % 2 == 0).all(1) & (nv.sum(1) % 6 == 0) & (np.abs(nv.sum(1) // 6) <= 1)
                bad_form += int((~ev_).sum())
                m = nv.sum(1) // 6; r = (nv[:, 1] // 2 + nv[:, 2]) % 3
                for key, c in Counter(zip(m.tolist(), r.tolist())).items(): hist[key] += c
            # Strahl am Baumwert und gemessenen delta: theta = n . alpha(delta) (Linearitaet aus freien Phasen),
            # direkt nachgerechnet durch eine zweite Auswertung der Kernwoerter (unten, Stichprobe)
            for dname, d in (("Baum", np.pi / 12), ("gemessen", np.pi / 12 - PHI)):
                al = np.array([2 * np.pi * j / 3 - d for j in range(3)])
                th = (nv @ al) % np.pi
                dist45 = np.abs((th - np.pi / 4 + np.pi / 2) % np.pi - np.pi / 2)
                if dist45.size:
                    k = int(dist45.argmin()); near45.append((float(dist45[k]), n, dname, tuple(nv[k])))
                if label == "N":
                    pred = (r * np.pi / 3 - 6 * m * d) % np.pi
                    dev = np.abs((th - pred + np.pi / 2) % np.pi - np.pi / 2)
                    bad_angle += int((dev > 1e-8).sum())
        hist_all[n] = hist
        print(f"  [{label}] Grad {n}: Woerter {nwords}, Kernwoerter {ncore}, {time.time()-t0:.1f}s, "
              f"Klassen {sorted(hist.items()) if label=='N' else ''}", flush=True)
    return hist_all, forms, worst_err, bad_form, bad_angle, near45

def direct_angle_check(units, maxdeg, d, nsample, rng2):
    """Zweite Auswertung: Felder direkt bei alpha(delta) ausgewertet (ohne freie Phasen), Stichprobe von Kernwoertern
    gegen theta = n . alpha(delta). Gibt groesste Abweichung (rad) zurueck."""
    al = np.array([2 * np.pi * j / 3 - d for j in range(3)])
    Lf = np.zeros((3, 1, 16))
    for j, e in enumerate(units):
        Lf[j, 0, e] = np.cos(al[j]); Lf[j, 0, e + 8] = np.sin(al[j])
    Lfree = leaves(units)
    worst = 0.0; cnt = 0
    for n in range(2, maxdeg + 1, 2):
        tr_all = trees(n)
        pick = rng2.choice(len(tr_all), size=min(nsample, len(tr_all)), replace=False)
        for ti in pick:
            tr = tr_all[ti]
            seqs = np.array(list(itertools.product(range(3), repeat=n)), dtype=np.int8)
            def ev(Lx):
                pos = [0]
                def rec(t):
                    if t == "x":
                        k = pos[0]; pos[0] += 1; return Lx[seqs[:, k]]
                    return cd(rec(t[0]), rec(t[1]))
                return rec(tr)
            vf = ev(Lfree); core, nv, _ = classify(vf)
            vd = ev(Lf)[:, 0][core]; nv = nv[core]
            thd = np.arctan2(vd[:, 8], vd[:, 0]) % np.pi
            thp = (nv @ al) % np.pi
            dev = np.abs((thd - thp + np.pi / 2) % np.pi - np.pi / 2)
            if dev.size: worst = max(worst, float(dev.max())); cnt += dev.size
    return worst, cnt

print("H595 (k868) Phasenformel Grad 8, direkte Produkte. Saat 595, EPS =", EPS)
# Konvention: Kontrolle e1 e2 = e3, Alternativitaet der Oktonionen-Unteralgebra, Nullteiler (e3+e10)(e6-e15) = 0
E = np.eye(16)
check("K1 e1*e2 = e3", np.allclose(cd(E[1], E[2]), E[3]))
x, y = rng.normal(size=8), rng.normal(size=8)
check("K2 Oktonionen alternativ (x x) y = x (x y)", np.allclose(cd(cd(x, x), y), cd(x, cd(x, y))))
s, t = rng.normal(size=16), rng.normal(size=16)
check("K3 Sedenionen nicht alternativ", not np.allclose(cd(cd(s, s), t), cd(s, cd(s, t))))
check("K4 Nullteiler (e3+e10)(e6-e15) = 0", np.allclose(cd(E[3] + E[10], E[6] - E[15]), 0))
check("K5 Zahl der Klammerungen Grad 8 = Catalan(7) = 429", len(trees(8)) == 429)

REC = {2: {(0, 0): 3}, 4: {(0, 0): 105},
       6: {(-1, 0): 144, (0, 0): 6534, (0, 1): 432, (0, 2): 432, (1, 0): 144},
       8: {(-1, 0): 23712, (-1, 1): 2496, (-1, 2): 2496, (0, 0): 504309, (0, 1): 71136, (0, 2): 71136,
           (1, 0): 23712, (1, 1): 2496, (1, 2): 2496}}

print("\nLage N (Felder auf e1, e2, e4)")
hN, fN, errN, badF, badA, n45N = run([1, 2, 4], 8, "N")
check("A0 Ablesung ganzzahlig (max |n - rint| < 1e-3)", errN < 1e-3, f"{errN:.2e}")
check("A1 Form: alle n_j gerade, Summe = 0 mod 6, |m| <= 1", badF == 0, f"Abweichungen {badF}")
check("A2 Strahl = r pi/3 - 6 m delta (Baum und gemessen, < 1e-8)", badA == 0, f"Abweichungen {badA}")
for n in range(1, 9):
    want = REC.get(n, {})
    got = dict(hN[n])
    check(f"B{n} Zaehlung Grad {n} = Rekursion", got == want, f"direkt {sorted(got.items())}")
check("B9 Summe Grad 8 = 703989", sum(hN[8].values()) == 703989, str(sum(hN[8].values())))
print("  Formen n in Lage N (Grad <= 8):", len(fN), "verschiedene; Beispiele", sorted(fN.items(), key=lambda z: -z[1])[:12])
best = min(n45N)
check("C1 Lage N: kein Kernwort bei 45 Grad (Abstand > 1e-6 rad), Baum und gemessen", best[0] > 1e-6,
      f"naechster {np.degrees(best[0]):.6f} Grad, Grad {best[1]}, {best[2]}, n = {best[3]}")
bt = min(z for z in n45N if z[2] == "Baum"); bm = min(z for z in n45N if z[2] == "gemessen")
print(f"  naechster Abstand zu 45 Grad: Baum {np.degrees(bt[0]):.6f} Grad (n={bt[3]}), gemessen {np.degrees(bm[0]):.6f} Grad (n={bm[3]})")
check("C2 gemessen: naechster Strahl 43,606 Grad (Abstand 1,394 Grad, wie von Hand)", abs(np.degrees(bm[0]) - 1.39432647) < 1e-6,
      f"{np.degrees(bm[0]):.8f}")
rng2 = np.random.default_rng(5951)
for dname, d in (("Baum", np.pi / 12), ("gemessen", np.pi / 12 - PHI)):
    w, c = direct_angle_check([1, 2, 4], 8, d, 25, rng2)
    check(f"A3 direkte Auswertung bei delta {dname} = n.alpha (Stichprobe 25 Klammerungen je Grad)", w < 1e-9, f"{c} Kernwoerter, max {w:.2e}")

print("\nLage G (Felder auf e1, e2, e3, Fano-Gerade) - Kontrolle")
hG, fG, errG, _, _, n45G = run([1, 2, 3], 8, "G")
check("D0 Ablesung ganzzahlig", errG < 1e-3, f"{errG:.2e}")
bG = min(z for z in n45G if z[2] == "Baum")
check("D1 Lage G: Kernwort bei 45 Grad am Baumwert", bG[0] < 1e-9, f"Abstand {bG[0]:.2e}, Grad {bG[1]}, n = {bG[3]}")
sums = Counter(sum(k) for k in fG.elements()) if False else Counter()
for k, c in fG.items(): sums[sum(k)] += c
print("  Lage G: Formen", len(fG), "; Verteilung von Sigma n:", sorted(sums.items()))
print("  Lage G: haeufigste Formen", sorted(fG.items(), key=lambda z: -z[1])[:12])
g45 = Counter()
for k, c in fG.items():
    al = np.array([2 * np.pi * j / 3 - np.pi / 12 for j in range(3)])
    th = (np.array(k) @ al) % np.pi
    if abs((th - np.pi / 4 + np.pi / 2) % np.pi - np.pi / 2) < 1e-9: g45[sum(k)] += c
print("  Lage G: Kernwoerter bei 45 Grad am Baumwert nach Sigma n:", sorted(g45.items()))

print(f"\nERGEBNIS: {NPASS} PASS, {NFAIL} FAIL")
