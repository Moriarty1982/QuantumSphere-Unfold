"""k910 (Test H635): invariante Groesse durch die Kanaele fuehren.  Vorab_H635_Invariante_Kanaele.md.

Aufruf (beliebiger Ort): python3 -B k910_test_h635.py
Schreibt k910_out.txt und k910_spuren.png neben dieses Skript.  Liegt k910b_out.txt (Wolfram) daneben, wird sie fuer
Kriterium a und die 20 Stichproben-Spuren gelesen.

Zustand: Bloch-Vektor b = (b_C, b_S, b_y) = Koeffizienten von (sigma_x, sigma_z, sigma_y), rho = (1 + b.sigma)/2.
Bausteine aus k855_test_h582.py (dic, SX, SZ, rot, boost_bild) nachgebaut, nicht importiert.
"""
import itertools
import math
import os
import re
import sys
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.optimize import least_squares

HERE = Path(__file__).resolve().parent
RES = HERE.parent
sys.dont_write_bytecode = True

OUT = []


def p(s=""):
    OUT.append(s)
    print(s)


def head(s):
    p("")
    p("=" * 100)
    p(s)
    p("=" * 100)


try:
    mem = {l.split(":")[0]: int(l.split()[1]) for l in open("/proc/meminfo")}
    MEMTXT = f"MemAvailable {mem['MemAvailable'] / 1e6:.2f} GB"
except OSError:
    MEMTXT = "nicht ermittelbar (kein /proc/meminfo)"

head("k910 / H635: invariante Groesse durch die Kanaele")
p(f"freier Arbeitsspeicher vor dem Lauf: {MEMTXT} (free -m vor dem ersten Lauf: total 16087, available 15746 MB)")

# ------------------------------------------------------------------ Konstanten
BS = 0.5494056                       # beta_sym wie k855
ALPHA = math.atan(BS)
EPS = math.atanh(BS)
F = math.cosh(2 * EPS)
XA, XS = 0.0395773407, 0.0413848167  # woertlich aus der Vorab-Notiz
TOL0 = 1e-12                         # unterhalb gilt ein Wert als 0

ANG = [("alpha", ALPHA), ("pi/12", math.pi / 12), ("pi/6", math.pi / 6), ("pi/4", math.pi / 4),
       ("pi/3", math.pi / 3), ("pi/2", math.pi / 2), ("2pi/3", 2 * math.pi / 3), ("x_A", XA), ("x_S", XS)]
ANGD = dict(ANG)
LETTERS = ["J", "C"] + [f"G({n})" for n, _ in ANG] + ["Psi", "H", "B"]


# ------------------------------------------------------------------ Kanaele
def rot(t):
    return np.array([[math.cos(t), math.sin(t)], [-math.sin(t), math.cos(t)]])


def bloch(rho):
    return np.array([2 * rho[0, 1].real, (rho[0, 0] - rho[1, 1]).real, 2 * (rho[1, 0]).imag])


SX = np.array([[0, 1], [1, 0]], complex)
SY = np.array([[0, -1j], [1j, 0]], complex)
SZ = np.diag([1, -1]).astype(complex)

# unitaere Kanaele als 3x3-Matrizen auf (b_C, b_S, b_y), aus den 2x2-Matrizen gewonnen
PAULI = [SX, SZ, SY]


def super3(U):
    return np.array([[0.5 * np.trace(PAULI[i] @ U @ PAULI[j] @ U.conj().T).real for j in range(3)] for i in range(3)])


PSI_U = -rot(3 * (2 * math.pi / 3) / 2)
MATS = {"J": super3(SX), "C": super3(SZ), "Psi": super3(PSI_U.astype(complex))}
for n, t in ANG:
    MATS[f"G({n})"] = super3(rot(3 * t / 2).astype(complex))
for k, m in MATS.items():
    m[np.abs(m - np.round(m)) < 1e-15] = np.round(m[np.abs(m - np.round(m)) < 1e-15])


def apply(letter, b):
    if letter == "H":
        return np.array([b[0], 0.0, 0.0])
    if letter == "B":
        bc, bs = b[0] / F, b[1] / F
        by = math.sqrt(max(0.0, b[2] ** 2 + (b[0] ** 2 + b[1] ** 2) * (1 - 1 / F ** 2)))
        return np.array([bc, bs, -by if b[2] < -TOL0 else by])
    return MATS[letter] @ b


def inv(b):
    i1 = float(b @ b)
    i2 = abs(float(b[2]))
    d = 1 + float(b[1])
    i3 = math.inf if abs(d) < TOL0 else 2 / (3 * d)
    return i1, i2, i3


def psi_b(chi):
    a, c = 1 / math.sqrt(2), np.exp(1j * chi) / math.sqrt(2)
    ab = np.conj(a) * c
    return np.array([2 * ab.real, abs(a) ** 2 - abs(c) ** 2, 2 * ab.imag])


FR = {"R": psi_b(0.0), "M": psi_b(2 * ALPHA), "P": psi_b(math.pi / 2), "T": psi_b(math.pi - 2 * ALPHA)}
for v in FR.values():
    v[np.abs(v) < 1e-15] = 0.0
STARTS = dict(FR)
STARTS["Ktr"] = np.array([0.36, 0.48, 0.80])
FN = list(FR)

p(f"beta_sym = {BS}, alpha = atan(beta_sym) = {ALPHA:.12f}, cosh 2eps = {F:.12f}")
for n, v in STARTS.items():
    p(f"  Start {n:3s}: b = ({v[0]:+.12f}, {v[1]:+.12f}, {v[2]:+.12f}), |b|^2 = {v @ v:.12f}")
p("Alphabet (14): " + ", ".join(LETTERS) + "   (Woerter werden von links nach rechts angewandt)")
p(f"Kanal Psi = -e^{{(2pi/3)G}} auf V: max |Psi - 1| = {np.abs(PSI_U - np.eye(2)).max():.1e}  -> Psi ist auf V die Identitaet")
p(f"Kanal G(2pi/3): max |Bloch-Matrix - 1| = {np.abs(MATS['G(2pi/3)'] - np.eye(3)).max():.1e}  -> auch die Identitaet auf Zustaenden")

# ------------------------------------------------------------------ Teil a (exakt)
head("Teil a: Erhaltungstabelle, exakt (sympy), allgemeiner Bloch-Vektor (bC, bS, bY)")
bC, bS, bY = sp.symbols("bC bS bY", real=True)
th, f = sp.symbols("theta f", real=True, positive=True)
sx, sy, sz = sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.diag(1, -1)
rho = (sp.eye(2) + bC * sx + bS * sz + bY * sy) / 2
srot = lambda t: sp.Matrix([[sp.cos(t), sp.sin(t)], [-sp.sin(t), sp.cos(t)]])


def sbl(r):
    return [sp.trigsimp(sp.expand((r * s).trace())) for s in (sx, sz, sy)]


U = srot(3 * th / 2)
Upsi = -srot(sp.Rational(3, 2) * 2 * sp.pi / 3)
img = {
    "J": sbl(sx * rho * sx),
    "C": sbl(sz * rho * sz),
    "G(theta)": sbl(U * rho * U.T),
    "Psi": sbl(Upsi * rho * Upsi.T),
    "H": sbl((rho + sx * rho * sx) / 2),
    "B": [bC / f, bS / f, sp.sign(bY) * sp.sqrt(bY ** 2 + (bC ** 2 + bS ** 2) * (1 - 1 / f ** 2))],
}
for k, v in img.items():
    p(f"  Bild {k:9s}: (bC', bS', bY') = {v}")
I1 = bC ** 2 + bS ** 2 + bY ** 2
K = sp.Rational(2, 3) / (1 + bS)
chkA = []


def zero(e):
    if sp.simplify(sp.trigsimp(sp.expand_trig(e))) == 0:
        return True
    return sp.simplify(sp.together(e).rewrite(sp.exp).expand()) == 0


s2 = bS * sp.cos(3 * th) + bC * sp.sin(3 * th)
chkA.append(("J: (bC, -bS, -bY), in (bC, bS, b3) wie H582", img["J"] == [bC, -bS, -bY]))
chkA.append(("C: (-bC, bS, -bY), in (bC, bS, b3) wie H582", img["C"] == [-bC, bS, -bY]))
chkA.append(("G(theta): Drehung in (bC, bS) um 3 theta, bY fest (H582: e^{t G_dial} dreht um 2t, t = 3 theta/2)",
             zero(img["G(theta)"][0] - (bC * sp.cos(3 * th) - bS * sp.sin(3 * th))) and zero(img["G(theta)"][1] - s2)
             and zero(img["G(theta)"][2] - bY)))
chkA.append(("Psi: Identitaet", img["Psi"] == [bC, bS, bY]))
chkA.append(("H: (bC, 0, 0), K = 2/3 (k852c)", img["H"] == [bC, 0, 0]))
w0 = (1 + bS) / 2
chkA.append(("k852c: K = 1/(3 w0) mit w0 = (1 + bS)/2", zero(K - 1 / (3 * w0))))

dI = {}
for k, v in img.items():
    d1 = sp.simplify(sp.trigsimp(sp.expand(v[0] ** 2 + v[1] ** 2 + v[2] ** 2 - I1)))
    if k == "B":
        d1 = sp.simplify((bC / f) ** 2 + (bS / f) ** 2 + bY ** 2 + (bC ** 2 + bS ** 2) * (1 - 1 / f ** 2) - I1)
    d2 = sp.simplify(sp.Abs(v[2]) - sp.Abs(bY))
    if k == "B":
        d2 = sp.sqrt(bY ** 2 + (bC ** 2 + bS ** 2) * (1 - 1 / f ** 2)) - sp.Abs(bY)
    Kn = sp.Rational(2, 3) / (1 + v[1])
    d3 = sp.factor(sp.together(Kn - K))
    dI[k] = (d1, d2, d3)

chkA.append(("I1 erhalten fuer J, C, G, Psi, B", all(zero(dI[k][0]) for k in ("J", "C", "G(theta)", "Psi", "B"))))
chkA.append(("I2 = |bY| erhalten fuer J, C, G, Psi", all(dI[k][1] == 0 for k in ("J", "C", "G(theta)", "Psi"))))
chkA.append(("I3 erhalten fuer C, Psi", dI["C"][2] == 0 and dI["Psi"][2] == 0))
chkA.append(("J: dK = 4 bS / (3 (1 - bS^2))", zero(dI["J"][2] - 4 * bS / (3 * (1 - bS ** 2)))))
fac = 2 * sp.sin(3 * th / 2) * (bC * sp.cos(3 * th / 2) - bS * sp.sin(3 * th / 2))
chkA.append(("G: bS' - bS = 2 sin(3th/2) (bC cos(3th/2) - bS sin(3th/2))", zero(s2 - bS - fac)))
chkA.append(("H: dI1 = -(bS^2 + bY^2)", zero(dI["H"][0] + bS ** 2 + bY ** 2)))
chkA.append(("H: dI3 = 2 bS / (3 (1 + bS))", zero(dI["H"][2] - 2 * bS / (3 * (1 + bS)))))
chkA.append(("B: dI3 = 2 bS (1 - 1/f) / (3 (1 + bS) (1 + bS/f))",
             zero(dI["B"][2] - 2 * bS * (1 - 1 / f) / (3 * (1 + bS) * (1 + bS / f)))))
chkA.append(("B aendert b3 am Frame R: 0 -> tanh 2eps (H582)",
             abs(apply("B", FR["R"])[2] - math.tanh(2 * EPS)) < 1e-12))

p("")
p("Erhaltungstabelle (Aenderung neu minus alt; f = cosh 2 eps; K = 2/(3 (1 + bS)), K unendlich bei bS = -1)")
table = {
    "J": ("erhalten", "erhalten", "gebrochen: dK = 4 bS/(3 (1 - bS^2)); erhalten nur bei bS = 0"),
    "C": ("erhalten", "erhalten", "erhalten"),
    "G(theta)": ("erhalten", "erhalten",
                 "gebrochen: dK = 2/(3 (1 + bS cos3th + bC sin3th)) - 2/(3 (1 + bS)); erhalten bei sin(3th/2) = 0 "
                 "(th = 0 mod 2pi/3) oder bC cos(3th/2) = bS sin(3th/2)"),
    "Psi": ("erhalten", "erhalten", "erhalten (Identitaet auf V)"),
    "H": ("gebrochen: dI1 = -(bS^2 + bY^2); erhalten nur bei bS = bY = 0", "gebrochen: dI2 = -|bY|; erhalten nur bei bY = 0",
          "gebrochen: dK = 2 bS/(3 (1 + bS)); erhalten nur bei bS = 0"),
    "B": ("erhalten (|b| wird gehalten)",
          "gebrochen: dI2 = sqrt(bY^2 + (bC^2 + bS^2)(1 - 1/f^2)) - |bY|; erhalten nur bei bC = bS = 0",
          "gebrochen: dK = 2 bS (1 - 1/f)/(3 (1 + bS)(1 + bS/f)); erhalten nur bei bS = 0"),
}
for k, (a1, a2, a3) in table.items():
    p(f"  {k:9s} | I1: {a1}\n  {'':9s} | I2: {a2}\n  {'':9s} | I3: {a3}")
p("")
for lab, ok in chkA:
    p(f"  [{'ok' if ok else 'NICHT ok'}] {lab}")
a_py = all(ok for _, ok in chkA)

# ------------------------------------------------------------------ Zielwerte
head("Teil b: Zielwerte mit Fundstelle")


def grab(rel, pattern):
    path = RES / rel
    for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        m = re.search(pattern, line)
        if m:
            return [float(g) for g in m.groups()], f"notes/research/{rel} Z. {i}"
    raise RuntimeError(f"nicht gefunden: {rel} {pattern}")


(kc,), s1 = grab("defizit_re_sektor_h630/k905_out.txt", r"C: K_C_pole = ([0-9.]+)")
(km,), s2_ = grab("defizit_re_sektor_h630/k905_out.txt", r"M: K_M_pole = ([0-9.]+)")
(xa,), s3a = grab("bauregel_p_nhat_h631/k906_out.txt", r"^x_A = ([0-9.]+)")
(xs,), s3b = grab("bauregel_p_nhat_h631/k906_out.txt", r"^Fixpunkt 1: x_S = ([0-9.]+)")
(br, bw), s4 = grab("hilbert_shift_felder_2026_11_24/trennung_zwei_zahlen_h491/k722_out.txt",
                    r"^beta_sym\s+\|\s+([0-9.]+)\s+\|\s+([0-9.]+)")
(ds,), s5 = grab("hilbert_shift_felder_2026_11_24/abstand_zwei_neuntel_h495/k726_out.txt",
                 r"\(i\)\s+rho = 1: delta\* = ([0-9.]+)")
(g1xw,), s6 = grab("versatz_gamma_wand_h634/k909_out.txt", r"^G1 - x_W = (-[0-9.e+-]+)")
T = [2 / 3 - kc, 2 / 3 - km, (xs - xa) / xs, (br - bw) / br, 2 / 9 - ds, -g1xw]
TSRC = [s1, s2_, f"{s3a}; {s3b}", s4, s5, s6]
TNAME = ["T1 = 2/3 - K(C)", "T2 = 2/3 - K(M)", "T3 = (x_S - x_A)/x_S", "T4 = (beta_sym - 1/2 ln3)/beta_sym",
         "T5 = 2/9 - delta*", "T6 = gamma_W/6 - Z3"]
for n, t, s in zip(TNAME, T, TSRC):
    p(f"  {n:36s} = {t:.10e}   ({s})")


# ------------------------------------------------------------------ Teil b
def trace(start, word):
    bs = [STARTS[start]]
    for l in word:
        bs.append(apply(l, bs[-1]))
    return bs


WORDS = [w for n in (1, 2, 3) for w in itertools.product(LETTERS, repeat=n)]
p("")
p(f"Woerter: {len(WORDS)} (14 + 196 + 2744); jeder Schritt = letzter Buchstabe eines Praefixes, jedes Praefix einmal gezaehlt.")
p("Mangel der Vorab-Notiz: 'Delta I' ist nicht definiert (gegen Vorschritt oder gegen Start); gewaehlt: Aenderung im Schritt.")
p(f"Mangel der Vorab-Notiz: 'v > 0' ohne Rundungsschwelle; gewaehlt: v > {TOL0:g}.")
p("Mangel der Vorab-Notiz: Vorzeichen von b_y in B bei b_y = 0 nicht festgelegt; gewaehlt: + (wie k855, b3 >= 0).")


def quantities(start, word):
    bs = trace(start, word)
    o, n = inv(bs[-2]), inv(bs[-1])
    d1, d2 = abs(n[0] - o[0]), abs(n[1] - o[1])
    d3 = abs(n[2] - o[2]) if math.isfinite(n[2]) and math.isfinite(o[2]) else None
    changed = d1 > TOL0 or d2 > TOL0 or (d3 is not None and d3 > TOL0) or (math.isinf(n[2]) != math.isinf(o[2]))
    if not changed:
        return [], math.isinf(n[2])
    q = [("|dI1|", d1), ("|dI2|", d2)]
    if d3 is not None:
        q.append(("|dI3|", d3))
    if math.isfinite(n[2]):
        q.append(("|I3-2/3|", abs(n[2] - 2 / 3)))
    return [(a, v) for a, v in q if v > TOL0], math.isinf(n[2])


def collect(starts):
    recs, ninf, nchg = [], 0, 0
    for s in starts:
        for w in WORDS:
            q, isinf = quantities(s, w)
            ninf += isinf
            nchg += bool(q)
            for name, v in q:
                recs.append((v, s, w, name))
    recs.sort(key=lambda r: (r[0], len(r[2])))
    return recs, ninf, nchg


recs, ninf, nchg = collect(FN)


def cluster(recs):
    cl = []
    for r in recs:
        if cl and (r[0] - cl[-1][0][0]) <= max(1e-12 * cl[-1][0][0], 1e-14):
            cl[-1].append(r)
        else:
            cl.append([r])
    return cl


CL = cluster(recs)
p(f"Schritte mit Aenderung (4 Frames): {nchg}; Werte v: {len(recs)}; verschiedene Werte: {len(CL)}; "
  f"Schrittenden mit K = unendlich (b_S = -1): {ninf}")
infw = [(s, w) for s in FN for w in WORDS if quantities(s, w)[1]]
p("  K unendlich, kuerzeste Faelle: " + "; ".join(f"{s}: {'.'.join(w)}" for s, w in sorted(infw, key=lambda t: len(t[1]))[:8]))
minrel = min(((CL[i + 1][0][0] - CL[i][0][0]) / CL[i][0][0] for i in range(len(CL) - 1)), default=None)
p(f"  kleinster relativer Abstand zweier als verschieden gezaehlter Werte: {minrel:.2e}")


def builtin(word):
    return any(l in ("G(x_A)", "G(x_S)") for l in word)


def short(rs):
    r = min(rs, key=lambda r: (len(r[2]), FN.index(r[1]) if r[1] in FN else 9))
    return f"v = {r[0]:.12e}  Start {r[1]}, Wort {'.'.join(r[2])}, Groesse {r[3]}"


hits, hits_builtin = [], []
for c in CL:
    v = c[0][0]
    for i, t in enumerate(T):
        if abs(v / t - 1) <= 0.01:
            cnt = [r for r in c if not (i == 2 and builtin(r[2]))]
            if cnt:
                hits.append((i, cnt, c))
            else:
                hits_builtin.append((i, c))
N_real = len(hits)
head("Teil b: Treffer (|v/T - 1| <= 0,01)")
p(f"N_real = {N_real}")
for i, cnt, c in hits:
    v = cnt[0][0]
    p(f"  Treffer {TNAME[i].split(' =')[0]}: {short(cnt)}; v/T - 1 = {v / T[i] - 1:+.6f}; Vorkommen {len(cnt)}; Wort mit x_A/x_S in allen: "
      f"{all(builtin(r[2]) for r in cnt)}")
    for r in cnt[:12]:
        p(f"       {r[1]}: {'.'.join(r[2])}  {r[3]}")
p(f"Eingebaute Treffer (T3, alle Woerter mit x_A/x_S; zaehlen nicht): {len(hits_builtin)}")
for i, c in hits_builtin:
    p(f"  {short(c)}; v/T3 - 1 = {c[0][0] / T[2] - 1:+.6f}; Vorkommen {len(c)}")

# Nullmodell
rng = np.random.default_rng(635)
vals = np.array([c[0][0] for c in CL])
free = np.array([any(not builtin(r[2]) for r in c) for c in CL])
NS = 2000
cnts, cnts_ex = [], []
for _ in range(NS):
    tg = 10 ** rng.uniform(-7, -1, 6)
    m = np.abs(vals[:, None] / tg[None, :] - 1) <= 0.01
    cnts.append(int(m.any(axis=1).sum()))
    mx = m.copy()
    mx[~free, 2] = False
    cnts_ex.append(int(mx.any(axis=1).sum()))
cnts, cnts_ex = np.array(cnts), np.array(cnts_ex)
pval = float((cnts >= N_real).mean())
pval_ex = float((cnts_ex >= N_real).mean())
p("")
p(f"Nullmodell (Saat 635, {NS} Saetze, 6 Ziele log-gleich in [1e-7; 1e-1]): Trefferzahl Mittel {cnts.mean():.3f}, "
  f"Median {np.median(cnts):.1f}, max {cnts.max()}")
p(f"p = Anteil mit >= N_real = {N_real} Treffern: {pval:.4f}")
p(f"Mangel der Vorab-Notiz: ob die x_A/x_S-Ausnahme auch im Nullmodell (dritte Stelle) gilt, ist offen; Hauptwert ohne "
  f"Ausnahme; mit Ausnahme p = {pval_ex:.4f} (Mittel {cnts_ex.mean():.3f})")
p(f"N_real = {N_real}")
p(f"p_null = {pval:.4f}")

head("Teil b, Zusatz ohne Kriterium: 15 kleinste positive Werte v (4 Frames)")
for k, c in enumerate(CL[:15], 1):
    p(f"  {k:2d}. {short(c)}; Vorkommen {len(c)}")

head("Teil b, Zusatz ohne Kriterium: naechstliegender Wert je Ziel")
for i, t in enumerate(T):
    c = min(CL, key=lambda c: abs(c[0][0] / t - 1))
    p(f"  {TNAME[i]:36s}: {short(c)}; rel. Abstand v/T - 1 = {c[0][0] / t - 1:+.6f}")
    p(f"nearest_{i + 1} = {c[0][0]:.14e}")
    if i == 2:
        c2 = min((c for c, fr in zip(CL, free) if fr), key=lambda c: abs(c[0][0] / t - 1))
        p(f"  {'   ohne x_A/x_S-Woerter':36s}: {short([r for r in c2 if not builtin(r[2])])}; v/T - 1 = {c2[0][0] / t - 1:+.6f}")

recK, ninfK, _ = collect(["Ktr"])
p("")
p(f"Kontrollzustand (kein Kriterium): verschiedene Werte {len(cluster(recK))}, K unendlich {ninfK}; "
  f"Werte innerhalb 1 % eines Ziels: {sum(any(abs(c[0][0] / t - 1) <= 0.01 for t in T) for c in cluster(recK))}")
for c in cluster(recK):
    for i, t in enumerate(T):
        if abs(c[0][0] / t - 1) <= 0.01:
            p(f"  Kontrolle {TNAME[i].split(' =')[0]}: {short(c)}; v/T - 1 = {c[0][0] / t - 1:+.6f}")

# ------------------------------------------------------------------ Teil c
head("Teil c: Lage der vier Frame-Spuren (kein Kriterium)")
p("Mangel der Vorab-Notiz: 'Lage der Spuren' kann Endpunkt oder ganze Spur meinen; Hauptzaehlung Endpunkt nach dem Wort,")
p("zusaetzlich die ganze Spur (alle Schritte 1..n, dieselbe Operation).  'gespiegelt' = genau EIN Vorzeichenwechsel.")
same = lambda x, y: np.abs(x - y).max() <= TOL0
FLIPS = [("b_C", np.array([-1, 1, 1])), ("b_S", np.array([1, -1, 1])), ("b_y", np.array([1, 1, -1]))]


def classify(A, B):
    if all(same(a, b) for a, b in zip(A, B)):
        return "gleich", ()
    fl = tuple(n for n, s in FLIPS if all(same(a, s * b) for a, b in zip(A, B)))
    if fl:
        return "gespiegelt", fl
    return "anders", ()


TR = {(s, w): trace(s, w) for s in FN for w in WORDS}
for pair in (("M", "T"), ("R", "P")):
    for mode in ("Endpunkt", "ganze Spur"):
        cnt = {"gleich": 0, "gespiegelt": 0, "anders": 0}
        fls = {}
        for w in WORDS:
            a, b = TR[(pair[0], w)], TR[(pair[1], w)]
            if mode == "Endpunkt":
                k, fl = classify([a[-1]], [b[-1]])
            else:
                k, fl = classify(a[1:], b[1:])
            cnt[k] += 1
            if fl:
                key = "+".join(fl)
                fls[key] = fls.get(key, 0) + 1
        p(f"  Paar ({pair[0]},{pair[1]}), {mode:10s}: gleich {cnt['gleich']}, gespiegelt {cnt['gespiegelt']} "
          f"(Koordinate: {dict(sorted(fls.items()))}), anders {cnt['anders']}")


def b3(v):
    return np.array([v[0], v[1], abs(v[2])])


def pattern(lst):
    """Zusammenfassung: Zahl je Laenge, letzter Buchstabe, enthaelt H"""
    n = {k: sum(len(w) == k for w in lst) for k in (1, 2, 3)}
    return f"Laenge 1/2/3 = {n[1]}/{n[2]}/{n[3]}, davon mit H {sum('H' in w for w in lst)}, mit B {sum('B' in w for w in lst)}"


for label, proj in (("Bloch-Vektor b (mit Vorzeichen von b_y)", lambda v: v), ("Woerterbuch (b_C, b_S, b3 = |b_y|)", b3)):
    p("")
    p(f"--- {label}")
    allsame = [w for w in WORDS if all(same(proj(TR[("R", w)][-1]), proj(TR[(s, w)][-1])) for s in FN[1:])]
    p(f"Woerter mit gemeinsamem Endpunkt aller vier Frames: {len(allsame)}  ({pattern(allsame)})")
    pts = {}
    for w in allsame:
        v = proj(TR[("R", w)][-1])
        key = tuple(np.round(v, 9) + 0.0)
        pts.setdefault(key, []).append(w)
    for key, lst in sorted(pts.items(), key=lambda kv: -len(kv[1])):
        ex = sorted(lst, key=len)[:4]
        p(f"   Punkt {tuple(float(x) for x in key)}: {len(lst)} Woerter, z. B. " + "; ".join(".".join(w) for w in ex))
    p(f"   kuerzeste (Laenge <= 2): " + ("; ".join(".".join(w) for w in allsame if len(w) <= 2) or "keine"))
    maps = {}
    for w in WORDS:
        for s in FN:
            e = proj(TR[(s, w)][-1])
            for t in FN:
                if t != s and same(e, proj(FR[t])):
                    maps.setdefault((s, t), []).append(w)
    p(f"Frame -> anderer Frame: {sum(len(v) for v in maps.values())} (Wort, Start)-Faelle, Paare: {len(maps)}")
    for (s, t), lst in maps.items():
        minimal = [w for w in lst if len(w) == min(len(x) for x in lst)]
        letters = sorted({l for w in lst for l in w}, key=LETTERS.index)
        p(f"   {s} -> {t}: {len(lst)} Woerter ({pattern(lst)}); kuerzeste: " + "; ".join(".".join(w) for w in minimal[:8])
          + (f" (+{len(minimal) - 8})" if len(minimal) > 8 else "") + f"; vorkommende Buchstaben: {', '.join(letters)}")

# ------------------------------------------------------------------ Teil d
head("Teil d: Lepton-Spur (Zusatz ohne Kriterium)")
sys.path.insert(0, str(RES / "abhaengigkeiten_modellgroessen_k525"))
import k525_modell as M  # noqa: E402

POLE = (0.51099895, 105.6583755, 1776.93)
K0 = 2 / 3


def pert(x):
    kap = M.P0["lam"] * 6 * math.sqrt(2 / 3) * math.sin(x / 2)
    a = math.radians(-M.P0["a0"]) - x / 2
    return kap * (math.cos(a) * M.E1 + math.sin(a) * M.E2)


def full_fit(x):
    P = pert(x)
    sq = np.sqrt(np.array(POLE))
    tgt = sq / sq[2]
    fn = lambda q: np.sort(abs(np.linalg.eigvalsh(M.Cmat(q[0], q[1]) + P)))
    res = lambda q: (fn(q)[:2] / fn(q)[2] - tgt[:2]) / tgt[:2]
    r = least_squares(res, [1.0, M.START_D], xtol=1e-15, ftol=1e-15, gtol=1e-15)
    assert np.max(abs(r.fun)) < 1e-9
    return r.x[0], r.x[1]


def phase_K(ev):
    r = np.array(ev, float)
    Kk = (r ** 2).sum() / r.sum() ** 2
    best = None
    for pe in itertools.permutations(range(3)):
        s = r[list(pe)]
        c = sum(s[k] * np.exp(-2j * np.pi * k / 3) for k in range(3)) * 2 / 3 / s.mean()
        d = np.angle(c) % (2 * np.pi)
        if best is None or abs(d - 0.2222) < abs(best - 0.2222):
            best = d
    return best, Kk


def phase_K_near(ev, ref):
    r = np.array(ev, float)
    Kk = (r ** 2).sum() / r.sum() ** 2
    ds = []
    for pe in itertools.permutations(range(3)):
        s = r[list(pe)]
        c = sum(s[k] * np.exp(-2j * np.pi * k / 3) for k in range(3)) * 2 / 3 / s.mean()
        ds.append(np.angle(c))
    return float(min(ds, key=lambda d: abs(d - ref))), Kk


xA_m = M.phi_from_masses(POLE[0], POLE[1], K0)
xC_m = math.pi / 12 - (full_fit(xA_m)[1] - 2 * math.pi / 3)
x = xA_m
for _ in range(60):
    xn = math.pi / 12 - (full_fit(x)[1] - 2 * math.pi / 3)
    if abs(xn - x) < 1e-13:
        break
    x = xn
xS_m = xn
rho_, de_ = full_fit(xA_m)
C_ = M.Cmat(rho_, de_)
st_im = [("Baum", math.pi / 12, K0),
         ("Kern C", *phase_K(np.linalg.eigvalsh(C_))),
         ("volle Matrix M", *phase_K(np.linalg.eigvalsh(C_ + pert(xA_m))))]
p(f"x_A = {xA_m:.14f}, x_C = {xC_m:.14f}, x_S = {xS_m:.14f}  (Polmassen, Funktionen nach k525/k906)")
p("Im-Sektor (Phase = Brannen-Phase der Eigenwerte, K = Summe r^2/(Summe r)^2; P mit x_A):")
for n, ph, k in st_im:
    p(f"  {n:16s}: Phase = {ph:.12f}, K = {k:.14f}, K - 2/3 = {k - K0:+.6e}")
p("Re-Sektor (delta_nu = pi/6 - x, Eigenwerte von N-hat(pi/6 - x), Bit sb = +1, K = 2/3):")
st_re = []
for n, xx in (("Baum", 0.0), ("x_A", xA_m), ("x_C", xC_m), ("x_S", xS_m)):
    N = M.Nhat(math.pi / 6 - xx, 1, K0)
    ph, k = phase_K_near(np.linalg.eigvalsh(N), math.pi / 6 - xx)
    st_re.append((n, ph, k))
    p(f"  {n:16s}: Phase = {ph:.12f} (pi/6 - x = {math.pi / 6 - xx:.12f}), K = {k:.14f}, K - 2/3 = {k - K0:+.2e}")


def step(a, b):
    dp, dk = b[1] - a[1], b[2] - a[2]
    if abs(dk) < 1e-13:
        dk = 0.0
    p(f"  {a[0]} -> {b[0]}: dPhase = {dp:+.12f}, dK = {dk:+.6e}, dK/dPhase = {dk / dp if dp else float('nan'):+.8e}")
    return dp, dk


p("Schrittvektoren:")
s1_ = step(st_im[0], st_im[1])
s2x = step(st_im[1], st_im[2])
s3x = step(st_im[0], st_im[2])
p(f"  Im: Verhaeltnis dPhase(Baum->C)/dPhase(C->M) = {s1_[0] / s2x[0]:.8f}, dK(Baum->C)/dK(C->M) = {s1_[1] / s2x[1]:.8f}")
for a, b in ((0, 1), (1, 2), (2, 3), (0, 2), (0, 3)):
    step(st_re[a], st_re[b])
p(f"d_phase_C = {st_im[1][1]:.14f}")
p(f"d_K_C = {st_im[1][2]:.14f}")
p(f"d_phase_M = {st_im[2][1]:.14f}")
p(f"d_K_M = {st_im[2][2]:.14f}")
p(f"d_x_C = {xC_m:.14f}")
p(f"d_x_S = {xS_m:.14f}")

# ------------------------------------------------------------------ 20 Stichproben
head("Stichprobe fuer die Wolfram-Gegenprobe: 20 feste Spuren (Endpunkt und K)")
SAMPLES = [
    ("R", "B"), ("M", "B"), ("T", "H"), ("M", "G(alpha)"), ("R", "G(pi/12)"),
    ("M", "B.H"), ("T", "B.G(alpha).B"), ("R", "G(pi/6).J"), ("M", "G(pi/3)"), ("P", "G(x_A).B"),
    ("P", "G(x_S).H"), ("T", "J.G(pi/4).B"), ("M", "C.G(2pi/3).Psi"), ("R", "B.G(x_S).B"), ("T", "G(alpha).G(x_A).H"),
    ("P", "B.J.B"), ("M", "G(pi/2).B.C"), ("T", "H.G(pi/12).B"), ("R", "G(x_A).G(x_S).G(alpha)"), ("Ktr", "B.G(pi/4).H"),
]
py_s = {}
for i, (s, w) in enumerate(SAMPLES, 1):
    e = trace(s, w.split("."))[-1]
    k = inv(e)[2]
    p(f"  S{i:02d}: Start {s}, Wort {w}")
    for nm, val in (("bC", e[0]), ("bS", e[1]), ("bY", e[2]), ("K", k)):
        py_s[f"S{i:02d}_{nm}"] = val
        p(f"S{i:02d}_{nm} = {val:.15f}")

# ------------------------------------------------------------------ Grafik
import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

GW = [("B", "B (Schub)"), ("G(alpha)", "G(α)"), ("H", "H (HC-Schritt)"), ("B.H", "B, dann H"),
      ("G(pi/6).J", "G(π/6), dann J"), ("B.G(alpha).B", "B, G(α), B")]
STY = {"R": ("#0072B2", "o", 15, -1), "M": ("#D55E00", "s", 11, -1), "P": ("#009E73", "^", 9, -1), "T": ("#CC79A7", "D", 6, -1)}
fig, axs = plt.subplots(len(GW), 2, figsize=(11, 22), gridspec_kw={"width_ratios": [1.35, 1]})
th_ = np.linspace(0, 2 * np.pi, 400)
for row, (w, title) in enumerate(GW):
    ax, ak = axs[row]
    ax.plot(np.cos(th_), np.sin(th_), color="0.75", lw=1)
    ax.axhline(0, color="0.9", lw=0.8, zorder=0)
    ax.axvline(0, color="0.9", lw=0.8, zorder=0)
    word = w.split(".")
    ylab = []
    for s in FN:
        col, mk, ms, _ = STY[s]
        tr = TR[(s, tuple(word))]
        xy = np.array([[v[0], v[2]] for v in tr])
        ax.plot(*xy[0], marker=mk, ms=ms, mfc="none", mec=col, mew=1.8, ls="none")
        for k in range(1, len(xy)):
            if np.abs(xy[k] - xy[k - 1]).max() > 1e-9:
                ax.annotate("", xy=xy[k], xytext=xy[k - 1],
                            arrowprops=dict(arrowstyle="->", color=col, lw=1.6, shrinkA=4, shrinkB=4))
            ax.plot(*xy[k], marker=mk, ms=ms * 0.75, color=col, ls="none", alpha=0.85)
        ks = [inv(v)[2] for v in tr]
        yy = [k if math.isfinite(k) else np.nan for k in ks]
        ak.plot(range(len(ks)), yy, marker=mk, ms=ms * 0.8, color=col, lw=1.4, mfc="none", mew=1.5, label=s)
        for j, k in enumerate(ks):
            if not math.isfinite(k):
                ylab.append((j, col, mk, ms))
    off = {"R": (1.13, 0.04), "M": (0.64, 0.95), "P": (0.02, 1.13), "T": (-0.72, 0.95)}
    for s in FN:
        ax.text(*off[s], s, color=STY[s][0], fontsize=13, fontweight="bold", ha="center")
    ax.set_xlim(-1.3, 1.3)
    ax.set_ylim(-1.25, 1.3)
    ax.set_aspect("equal")
    ax.set_title(f"Spuren, Wort: {title}", fontsize=12)
    ax.set_xlabel("$b_C$")
    ax.set_ylabel("$b_y$  (nicht gezeigt: $b_S$)")
    ak.axhline(2 / 3, color="black", ls="--", lw=1, label="K = ⅔")
    ak.set_xticks(range(len(word) + 1))
    names = [x.replace("pi", "π").replace("alpha", "α") for x in word]
    ak.set_xticklabels(["Start"] + [f"nach {n}" for n in names])
    ak.set_xlim(-0.25, len(word) + 0.25)
    top = max([inv(v)[2] for s in FN for v in TR[(s, tuple(word))] if math.isfinite(inv(v)[2])] + [1.0])
    ak.set_ylim(0, top * 1.35)
    for j, col, mk, ms in ylab:
        ak.plot(j, top * 1.2, marker=mk, ms=ms, color=col, ls="none")
        ak.text(j - 0.08, top * 1.2, "K → ∞", color=col, ha="right", va="center", fontsize=10)
    ak.set_title(f"K je Schritt, Wort: {title}", fontsize=12)
    ak.set_ylabel("K = 2/(3(1+$b_S$))")
hs, ls_ = axs[0][1].get_legend_handles_labels()
fig.legend(hs, ls_, loc="upper center", ncol=5, fontsize=12, frameon=False, bbox_to_anchor=(0.5, 0.982))
fig.suptitle("H635 / k910: Spuren der vier Frames R, M, P, T\nleere Marke = Start, gefüllte Marke = nach einem Schritt; "
             "übereinanderliegende Punkte: verschieden große Marken", fontsize=13, y=0.997)
fig.tight_layout(rect=(0, 0, 1, 0.965))
fig.savefig(HERE / "k910_spuren.png", dpi=150)
p("")
p("Grafik: k910_spuren.png")

# ------------------------------------------------------------------ Abgleich Wolfram und Kriterien
head("Abgleich mit der Wolfram-Gegenprobe (k910b_out.txt)")
wp = HERE / "k910b_out.txt"
a_wl, maxd, nmatch = None, None, 0
if wp.exists():
    txt = wp.read_text(encoding="utf-8")
    wl = {m.group(1): m.group(2) for m in re.finditer(r"(?m)^(?:During evaluation of In\[1\]:= )?(S\d\d_[bCSYK]+) = (\S+)$", txt)}
    diffs = []
    for k, v in py_s.items():
        if k in wl:
            w = math.inf if wl[k] == "inf" else float(wl[k])
            diffs.append((0.0 if (math.isinf(v) and math.isinf(w)) else abs(v - w), k))
    nmatch = len(diffs)
    if diffs:
        maxd = max(diffs)
        p(f"Spuren: {nmatch} von {len(py_s)} Werten verglichen, groesste Abweichung |Python - Wolfram| = {maxd[0]:.2e} ({maxd[1]})")
    m = re.search(r"(?m)^(?:During evaluation of In\[1\]:= )?a_wolfram = (\S+)$", txt)
    a_wl = m.group(1) == "True" if m else None
    p(f"Wolfram-Tabelle Teil a (a_wolfram): {a_wl}")
else:
    p("k910b_out.txt liegt nicht vor.")

head("Kriterien")
if a_wl is None:
    p(f"OFFEN  a: Wolfram-Ergebnis fehlt (sympy-Pruefungen: {'alle ok' if a_py else 'nicht alle ok'})")
else:
    ok = a_py and a_wl and maxd is not None and maxd[0] < 1e-12 and nmatch == len(py_s)
    p(f"{'PASS' if ok else 'FAIL'}  a: Erhaltungstabelle in sympy und Wolfram gleich und H582/k852c reproduziert")
p(f"{'PASS' if (N_real >= 1 and pval <= 0.01) else 'FAIL'}  b: N_real = {N_real} >= 1 und p = {pval:.4f} <= 0,01")
p("----   c und d: ohne Kriterium (Bericht oben).  e: Bestandsfrage, nicht Teil dieser Rechnung.")
(HERE / "k910_out.txt").write_text("\n".join(OUT) + "\n", encoding="utf-8")
