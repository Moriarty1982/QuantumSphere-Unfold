#!/usr/bin/env python3
"""k507 (H290): Kopien als reelle Formen von C^7 = Im O (x) C.
Teil A: eine Produktformel (nicht blind). Teil B: messbare Phasen (B3 blind).
Teil C: Versatz phi (blind, Trefferregel aus der Vorab-Notiz).
Aufruf: python3 k507_test_h290.py > k507_out.txt
"""
import itertools, math
from collections import Counter
import numpy as np

rng = np.random.default_rng(507)
TOL = 1e-9

def conj(x):
    y = -x.copy(); y[0] = x[0]; return y

def mul(x, y, gs):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    g = gs[-1]; inner = gs[:-1]
    return np.concatenate([mul(a, c, inner) + g * mul(conj(d), b, inner),
                           mul(d, a, inner) + mul(b, conj(c), inner)])

def tensor(gs):
    n = 2 ** len(gs); T = np.zeros((n, n, n)); E = np.eye(n)
    for i in range(n):
        for j in range(n):
            T[i, j] = mul(E[i], E[j], gs)
    return T

GS = [-1, -1, -1, -1]
T = tensor(GS)          # T[i,j] = e_i e_j  (Sedenionen)
TO = tensor(GS[:3])     # Oktonionen
E = np.eye(16)

def P(x, y):
    """Produkt, auch gestapelt (..., 16)."""
    x = np.asarray(x); y = np.asarray(y)
    if x.ndim == 1 and y.ndim == 1:
        return np.einsum("i,j,ijk->k", x, y, T)
    xT = (np.atleast_2d(x) @ T.reshape(16, 256)).reshape(-1, 16, 16)      # (g, j, k)
    return np.einsum("gj,gjk->gk", np.broadcast_to(np.atleast_2d(y), (xT.shape[0], 16)) if y.ndim == 1 or len(y) != len(xT) else y, xT)

# ---------- komplexe Sprache ----------
def split(x):
    """x in S -> (z in C, w in C^7)."""
    return x[0] + 1j * x[8], x[1:8] + 1j * x[9:16]

def join(z, w):
    x = np.zeros(16)
    x[0], x[8] = z.real, z.imag
    x[1:8], x[9:16] = w.real, w.imag
    return x

def cross(w1, w2):
    """komplex-bilineares Kreuzprodukt von Im O."""
    a = np.zeros(8, complex); b = np.zeros(8, complex)
    a[1:], b[1:] = w1, w2
    return np.einsum("i,j,ijk->k", a, b, TO)[1:]

def h(w1, w2):
    return np.vdot(w1, w2)          # sum conj(w1) w2

def formel(x, y):
    z1, w1 = split(x); z2, w2 = split(y)
    return join(z1 * z2 - h(w1, w2), np.conj(z1) * w2 + z2 * w1 + np.conj(cross(w1, w2)))

def u(alpha, p):
    """u_alpha(p) = e^{i alpha} p, p reell in Im O (7 Komponenten)."""
    return join(0j, np.exp(1j * alpha) * np.asarray(p, float))

def unit7(k):
    v = np.zeros(7); v[k - 1] = 1.0; return v

print("k507 (H290): komplexe Sprache C^7 = Im O (x) C")
print("=" * 70)
print("TEIL A: eine Formel (nicht blind)")
# A1
err = 0.0
for _ in range(2000):
    x, y = rng.normal(size=16), rng.normal(size=16)
    err = max(err, np.abs(P(x, y) - formel(x, y)).max())
print(f"A1  Formel (z1+w1)(z2+w2) = [z1 z2 - h(w1,w2)] + [conj(z1) w2 + z2 w1 + conj(w1 x w2)]")
print(f"    groesste Abweichung ueber 2000 Zufallspaare: {err:.2e}  -> {'gilt' if err < 1e-10 else 'GILT NICHT'}")
A1 = err < 1e-10

# A2/A3: reelle Form e^{i theta} R^7
def leck(theta):
    """Summe ueber geordnete Paare verschiedener Einheiten: Quadrat des Anteils ausserhalb Kern + e^{i theta}R^7."""
    s = 0.0
    for i in range(1, 8):
        for j in range(1, 8):
            if i == j: continue
            z, w = split(P(u(theta, unit7(i)), u(theta, unit7(j))))
            aus = (w * np.exp(-1j * theta)).imag     # Anteil quer zur reellen Form
            s += float(aus @ aus)
    return s
thetas = np.linspace(0, math.pi, 721)
L = np.array([leck(t) for t in thetas])
errA3 = np.abs(L - 42 * np.sin(3 * thetas) ** 2).max()
nullen = [t for t, v in zip(thetas, L) if v < 1e-12]
print(f"A2  Leck = 0 genau bei theta/(pi/3) = {[float(round(t / (math.pi / 3), 6)) for t in nullen]} (Gitter 0..pi, Schritt 0,25 Grad)")
print(f"A3  max |Leck(theta) - 42 sin^2(3 theta)| = {errA3:.2e}")
A2 = all(abs(t / (math.pi / 3) - round(t / (math.pi / 3))) < 1e-9 for t in nullen) and len(nullen) == 4
A3 = errA3 < 1e-10

# A4: Automorphismen
def mat_phase(c):
    """w -> c w auf C^7, Kern fest (reelle 16x16-Matrix)."""
    M = np.zeros((16, 16))
    for k in range(16):
        z, w = split(E[k]); M[:, k] = join(z, c * w)
    return M
def mat_konj():
    M = np.zeros((16, 16))
    for k in range(16):
        z, w = split(E[k]); M[:, k] = join(np.conj(z), np.conj(w))
    return M
def ist_auto(M):
    lhs = np.einsum("ijk,lk->ijl", T, M)                 # M(e_i e_j)
    rhs = np.einsum("ai,bj,abk->ijk", M, M, T)           # M e_i * M e_j
    return np.abs(lhs - rhs).max()
W = mat_phase(np.exp(2j * math.pi / 3)); C = mat_konj()
print(f"A4  Phase e^(2 pi i/3) auf C^7 (Kern fest): Abweichung vom Automorphismus {ist_auto(W):.2e}")
print(f"    Konjugation (w->conj w, z->conj z):      Abweichung {ist_auto(C):.2e}")
grp = {tuple(np.round(M, 9).ravel()): M for M in [np.eye(16)]}
front = [np.eye(16)]
while front:
    neu = []
    for M in front:
        for g in (W, C):
            N = g @ M; key = tuple(np.round(N, 9).ravel() + 0.0)
            if key not in grp:
                grp[key] = N; neu.append(N)
    front = neu
print(f"    erzeugte Gruppe: Ordnung {len(grp)}; C W C = W^-1: {np.abs(C @ W @ C - W.T).max() < 1e-12}  (S3)")
gegen = {}
for n in range(1, 13):
    gegen[n] = ist_auto(mat_phase(np.exp(2j * math.pi / n)))
print("    Phasen e^(2 pi i/n), n=1..12, Automorphismus bei n = " + str([n for n, v in gegen.items() if v < 1e-10]))
A4 = ist_auto(W) < 1e-10 and ist_auto(C) < 1e-10 and len(grp) == 6

# A5: Spin-Lift
Le8 = np.einsum("i,ijk->kj", E[8], T); Re8 = np.einsum("i,jik->kj", E[8], T)
G = -0.5 * Le8 - Re8
I = mat_phase(1j)                       # i auf C^7, Kern fest
Ik = np.zeros((16, 16)); Ik[8, 0], Ik[0, 8] = 1, -1    # i auf dem Kern
Pi_r = np.diag([0.0] + [1.0] * 7 + [0.0] + [1.0] * 7)
Iw = I @ Pi_r
errA5 = np.abs(G - (-0.5 * Iw - 1.5 * Ik)).max()
print(f"A5  G = -1/2 L(e8) - R(e8) = (-i/2 auf C^7) + (-3i/2 auf dem Kern): Abweichung {errA5:.2e}")
A5 = errA5 < 1e-12

# A6: Nullteiler
zd = []
for a in range(1, 8):
    for b in range(9, 16):
        if b == a + 8: continue
        for s in (1, -1):
            zd.append((E[a] + s * E[b]) / math.sqrt(2))
paare = [(x, y) for x in zd for y in zd if np.abs(P(x, y)).max() < 1e-12]
mh = max(abs(h(split(x)[1], split(y)[1])) for x, y in paare)
mc = max(np.abs(cross(split(x)[1], split(y)[1])).max() for x, y in paare)
mq = max(abs(np.sum(split(x)[1] ** 2)) for x in zd)
print(f"A6  {len(zd)} Basis-Nullteiler, {len(paare)} geordnete Paare x.y = 0")
print(f"    max |h(x,y)| = {mh:.1e}, max |x x y| = {mc:.1e}, max |q(x)| = {mq:.1e}")
# Umkehrung: zufaellige Nullvektoren haben Annihilator
ann = Counter()
for _ in range(200):
    a = rng.normal(size=7); b = rng.normal(size=7); b -= (a @ b) / (a @ a) * a; b *= np.linalg.norm(a) / np.linalg.norm(b)
    x = join(0j, a + 1j * b)
    Lx = np.einsum("i,ijk->kj", x, T)
    ann[int(16 - np.linalg.matrix_rank(Lx, tol=1e-9))] += 1
ann2 = Counter()
for _ in range(200):
    x = join(0j, rng.normal(size=7) + 1j * rng.normal(size=7))
    Lx = np.einsum("i,ijk->kj", x, T)
    ann2[int(16 - np.linalg.matrix_rank(Lx, tol=1e-9))] += 1
print(f"    200 zufaellige Nullvektoren q(w)=0: dim Kern von L_w = {dict(ann)}; 200 allgemeine w: {dict(ann2)}")
A6 = len(paare) == 336 and mh < 1e-12 and mc < 1e-12 and mq < 1e-12 and set(ann) == {4} and set(ann2) == {0}

# A7
z45 = (E[0] + E[8]) / math.sqrt(2)
e7 = 0.0
for d in np.linspace(0, 2 * math.pi, 97):
    for _ in range(3):
        p = rng.normal(size=7); p /= np.linalg.norm(p)
        F = (z45 + u(d, p)) / math.sqrt(2)
        e7 = max(e7, np.abs(P(P(F, F), F) + E[0]).max(), np.abs(P(F, P(F, F)) + E[0]).max())
print(f"A7  F = z + u_delta(p), Kern bei 45 Grad: max |(F/sqrt2)^3 + 1| ueber delta und p: {e7:.2e}")
def kubik(z):
    F = (z + u(0.3, unit7(1))) / math.sqrt(2)
    return np.abs(P(P(F, F), F) + E[0]).max()
print(f"    ebenso Kern bei -45 Grad: {kubik((E[0] - E[8]) / math.sqrt(2)):.2e};"
      f" Kern bei 30 Grad (Gegenprobe, soll nicht null sein): {kubik(math.cos(math.pi / 6) * E[0] + 0.5 * E[8]):.3f}")
K1 = A1 and A2 and A3 and A4 and A5 and A6
print(f"K1 (A1 bis A6 exakt): {K1}")

# ---------- Woerter ----------
def woerter(buchst, grad):
    """alle Woerter (Reihenfolgen und Klammerungen) vom Grad 1..grad.
    buchst: dict name -> Feld (gestapelt). Liefert dict grad -> Liste (name, wert)."""
    out = {1: list(buchst.items())}
    for n in range(2, grad + 1):
        lst = []
        for k in range(1, n):
            for (na, va) in out[k]:
                for (nb, vb) in out[n - k]:
                    lst.append(("(" + na + nb + ")", P(va, vb)))
        out[n] = lst
    return out

print()
print("=" * 70)
print("TEIL B: welche Phasen sind messbar?")
# B1: ein Feld
maxdev = 0.0
for _ in range(20):
    z = rng.normal(size=2); p = rng.normal(size=7)
    d = np.linspace(0, 2 * math.pi, 25)[:-1]
    Fd = np.array([z[0] * E[0] + z[1] * E[8] + u(t, p) for t in d])
    ws = woerter({"F": Fd}, 6)
    for n in range(2, 7):
        for name, v in ws[n]:
            kern = v[:, [0, 8]]
            maxdev = max(maxdev, np.abs(kern - kern[0]).max())
            # Richtungsteil = b * u_delta(p) mit festem b
            b = np.einsum("gi,gi->g", v, np.array([u(t, p) for t in d])) / (p @ p)
            maxdev = max(maxdev, np.abs(b - b[0]).max())
print(f"B1  ein Feld F = z + u_delta(p), alle Woerter bis Grad 6, 20 Zufallsfelder:")
print(f"    Kernanteil und Koeffizient vor u_delta(p) haengen nicht von delta ab: max Abweichung {maxdev:.2e}")

def fourier_kern(pvecs, mit_e8, grad, N):
    """Felder w_a = u_{alpha_a}(p_a); Kernanteil aller Woerter, Fourier-Moden (m_1..m_k)."""
    k = len(pvecs)
    gitter = np.stack(np.meshgrid(*[np.arange(N) * 2 * math.pi / N] * k, indexing="ij"), -1).reshape(-1, k)
    B = {}
    for a, p in enumerate(pvecs):
        ph = np.exp(1j * gitter[:, a])
        x = np.zeros((len(gitter), 16)); x[:, 1:8] = np.outer(ph.real, p); x[:, 9:16] = np.outer(ph.imag, p)
        B[chr(ord("a") + a)] = x
    if mit_e8:
        B["8"] = np.tile(E[8], (len(gitter), 1))
    moden = Counter(); beispiel = {}; nw = 0; nphase = 0
    prev = {1: list(B.items())}
    for n in range(2, grad + 1):
        lst = []
        for kk in range(1, n):
            for (na, va) in prev[kk]:
                for (nb, vb) in prev[n - kk]:
                    v = P(va, vb); name = "(" + na + nb + ")"
                    nw += 1
                    kern = (v[:, 0] + 1j * v[:, 8]).reshape([N] * k)
                    c = np.fft.fftn(kern) / kern.size
                    idx = np.argwhere(np.abs(c) > 1e-9)
                    hat = False
                    for ix in idx:
                        m = tuple(int(i if i <= N // 2 else i - N) for i in ix)
                        if any(m):
                            # komplexe Kernzahl: Mode m und -m gehoeren zusammen; Vorzeichen normieren
                            mm = m if next(v for v in m if v) > 0 else tuple(-v for v in m)
                            moden[mm] += 1; beispiel.setdefault(mm, name); hat = True
                    nphase += hat
                    if n < grad: lst.append((name, v))
        prev[n] = lst
    return nw, nphase, moden, beispiel

mengen = [("S1", [1, 2], 4), ("S2", [1, 2, 3], 4), ("S3", [1, 2, 4], 4), ("S4", [1, 2, 3, 4], 3), ("S5", [1, 2, 4, 7], 3)]
print("B3  (blind) Fourier-Moden des Kernanteils; Felder a,b,c,d entlang der genannten Einheiten, '8' = Buchstabe e8")
erw = {"S1": set(), "S2": {(1, 1, 1)}, "S3": set(), "S4": {(1, 1, 1, 0)}, "S5": set()}
K2 = True
for name, idx, grad in mengen:
    for mit in (False, True):
        N = 2 * grad + 1
        nw, nph, moden, bsp = fourier_kern([unit7(i) for i in idx], mit, grad, N)
        ok = set(moden) == erw[name]
        K2 &= ok
        print(f"    {name} = e{idx}{' + e8' if mit else '     '} bis Grad {grad}: {nw} Woerter, {nph} mit phasenabhaengigem Kern;"
              f" Moden {dict(moden) if moden else '{}'}"
              f"{' Beispiel ' + str({m: bsp[m] for m in moden}) if moden else ''} -> {'wie erwartet' if ok else 'ABWEICHUNG'}")
print(f"K2 (im festgeschriebenen Umfang genau die erwarteten Kombinationen): {K2}")
print("B3+ (ueber die Vorab-Notiz hinaus, nicht Teil von K2): ein Grad hoeher")
for name, idx, grad in [("S1", [1, 2], 5), ("S2", [1, 2, 3], 5), ("S3", [1, 2, 4], 5), ("S4", [1, 2, 3, 4], 4), ("S5", [1, 2, 4, 7], 4)]:
    N = 2 * grad + 1
    nw, nph, moden, bsp = fourier_kern([unit7(i) for i in idx], False, grad, N)
    print(f"    {name} = e{idx} bis Grad {grad}: {nw} Woerter, {nph} mit phasenabhaengigem Kern; Moden {dict(moden)}"
          f"{' Beispiel ' + str({m: bsp[m] for m in moden}) if moden else ''}")

# ---------- Teil C ----------
print()
print("=" * 70)
print("TEIL C: der Versatz phi (blind festgeschrieben)")
X = 0.0395773; ENG = 1.56e-6; WEIT = 0.01 * X; OBEN = math.pi / 12
NS = 32
phis = np.arange(NS) * 2 * math.pi / NS

def nullstellen(c, n, lo=1e-9, hi=None):
    """reelles trig. Polynom mit Fourier-Koeffizienten c[m], m=-n..n (c[-m]=conj c[m]); Nullstellen in (0, OBEN)."""
    coef = np.array([c[m] for m in range(n, -n - 1, -1)])     # hoechster Grad zuerst: sum c_m t^(m+n)
    nz = np.flatnonzero(np.abs(coef) > 1e-11)
    if len(nz) == 0: return []
    coef = coef[nz[0]:nz[-1] + 1]
    if len(coef) < 2: return []
    out = []
    f = lambda p: sum((c[m] * np.exp(1j * m * p)).real for m in range(-n, n + 1))
    df = lambda p: sum((1j * m * c[m] * np.exp(1j * m * p)).real for m in range(-n, n + 1))
    skala = max(abs(c[m]) for m in range(-n, n + 1))
    for r in np.roots(coef):
        if abs(abs(r) - 1) > 1e-5: continue
        p = math.atan2(r.imag, r.real)
        for _ in range(4):                                   # Newton nachziehen
            d = df(p)
            if abs(d) < 1e-9 * skala: break
            p -= f(p) / d
        p %= 2 * math.pi
        if abs(f(p)) < 1e-9 * skala and lo < p < (OBEN - 1e-9 if hi is None else hi):
            out.append(p)
    return out

gesamt = {}
for sigma, vname in ((+1, "V+"), (-1, "V-")):
    z = (E[0] + sigma * E[8]) / math.sqrt(2)
    FI = np.array([z + u(math.pi / 12 - p, unit7(1)) for p in phis])
    FR = np.array([z + u(math.pi / 6 - p, unit7(2)) for p in phis])
    ws = woerter({"I": FI, "R": FR}, 5)
    nwort = 0; nkomp = 0; nkonst = 0; kernflach = 0.0; kand = []; info = []; harm = Counter()
    for n in range(2, 6):
        for name, v in ws[n]:
            nwort += 1
            kernflach = max(kernflach, np.abs(v[:, [0, 8]] - v[0, [0, 8]]).max())
            for k in range(16):
                y = v[:, k]
                if np.abs(y - y[0]).max() < 1e-9:
                    nkonst += 1; continue
                nkomp += 1
                ck = np.fft.fft(y) / NS
                c = {m: ck[m % NS] for m in range(-n, n + 1)}
                rest = np.abs(y - sum((c[m] * np.exp(1j * m * phis)).real for m in range(-n, n + 1))).max()
                assert rest < 1e-9, rest
                harm[tuple(m for m in range(0, n + 1) if abs(c[m]) > 1e-10)] += 1
                for p in nullstellen(c, n):
                    kand.append((p, "N", name, k))
                dc = {m: 1j * m * c[m] for m in range(-n, n + 1)}
                info += nullstellen(c, n, -1e-9, math.pi / 2 - 1e-9) + nullstellen(dc, n, -1e-9, math.pi / 2 - 1e-9)
                for p in nullstellen(dc, n):
                    kand.append((p, "E", name, k))
    kand.sort()
    versch = []
    for p, *_ in kand:
        if not versch or p - versch[-1] > 1e-9: versch.append(p)
    gesamt[vname] = (kand, versch)
    print(f"{vname}: {nwort} Woerter (Grad 2 bis 5); {nkomp} nicht konstante Komponenten, {nkonst} konstante;")
    print(f"    Flachheit: groesste phi-Abhaengigkeit des Kernanteils ueber alle Woerter = {kernflach:.2e}")
    print(f"    Kandidaten (Nullstellen und Extrema in (0, pi/12)): {len(kand)} Funde, {len(versch)} verschiedene Winkel")
    eng = [k for k in kand if abs(k[0] - X) <= ENG]; weit = sorted({round(k[0], 9) for k in kand if abs(k[0] - X) <= WEIT})
    print(f"    im engen Fenster x +- 1,56e-6: {len(eng)};  im weiten Fenster x +- 1 %: {len(weit)} verschiedene Winkel {weit[:12]}")
    k3 = []
    for q in sorted(k[0] for k in kand if k[2].count("I") + k[2].count("R") <= 3):
        if not k3 or q - k3[-1] > 1e-9: k3.append(q)
    print(f"    nur Woerter bis Grad 3 (Vergleich mit k507b): {[round(q, 10) for q in k3]}")
    if kand:
        nah = min(kand, key=lambda k: abs(k[0] - X))
        print(f"    naechster Kandidat: {nah[0]:.9f} ({'Nullstelle' if nah[1]=='N' else 'Extremum'} von Komponente {nah[3]} des Wortes {nah[2]}),"
              f" Abstand {nah[0] - X:+.3e} = {(nah[0] - X) / (ENG / 2):+.1f} sigma")
    iv = []
    for q in sorted(abs(q) for q in info):
        if not iv or q - iv[-1] > 1e-7: iv.append(q)
    print(f"    Harmonische in phi je nicht konstanter Komponente (Menge der vorkommenden Ordnungen: Anzahl): {dict(harm)}")
    print(f"    zur Einordnung (nicht Teil der Regel): alle Nullstellen und Extrema in [0, pi/2), in Einheiten pi/24: {[float(round(q / (math.pi / 24), 6)) for q in iv]}")
alle = sorted(gesamt["V+"][1] + gesamt["V-"][1]); versch = []
for p in alle:
    if not versch or p - versch[-1] > 1e-9: versch.append(p)
lam = len(versch) * 2 * ENG / OBEN
treffer_eng = [p for p in versch if abs(p - X) <= ENG]
print(f"Beide Varianten: {len(versch)} verschiedene Winkel; Zufallserwartung lambda = {len(versch)} * 3,12e-6 / (pi/12) = {lam:.4f}")
# wie viele Kandidaten sind Vielfache von pi/24 oder sonst "triviale" Winkel?
triv = [p for p in versch if abs(p / (math.pi / 48) - round(p / (math.pi / 48))) < 1e-7]
print(f"    davon Vielfache von pi/48: {len(triv)} -> {[round(p / (math.pi / 48)) for p in triv]} (in Einheiten pi/48)")
if versch: print(f"    Verteilung der verschiedenen Winkel in (0, pi/12), 12 Faecher: {np.histogram(versch, bins=12, range=(0, OBEN))[0].tolist()}")
K3 = bool(treffer_eng) and lam < 0.05
print(f"Treffer im engen Fenster: {len(treffer_eng)}; lambda < 0,05: {lam < 0.05}")
print(f"K3 (Treffer nach der Trefferregel): {K3}")
print()
print("Nicht blind (auf Papier, zaehlt nicht): Schliessbedingung delta_I + delta_R + alpha_3 = 0 (mod pi), alpha_3 = k pi/3")
for k in range(3):
    print(f"    k={k}: phi = pi/8 - k pi/6 (mod pi/2) -> {((math.pi/8 - k*math.pi/6) % (math.pi/2)):.6f}")
print(f"    invarianter Versatz 3 phi = {math.degrees(3 * X):.3f} Grad; pi/4 - 2/3 = {math.degrees(math.pi/4 - 2/3):.3f} Grad")
print()
urteil = "traegt" if (K1 and K2 and K3) else ("traegt teilweise" if (K1 and K2) else "widerlegt")
print(f"URTEIL nach Vorab-Notiz: K1={K1}, K2={K2}, K3={K3} -> {urteil}")
