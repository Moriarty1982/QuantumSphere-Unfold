# k652 (H422): Masse waehlt Generation? T1-T4 gemaess Vorab_H422.md (OHNE Urteil).
# Aufruf aus diesem Ordner: python3 k652_masse_generation_h422.py > k652_out.txt
# Definitionen kopiert aus k651 (mul, u, cases, tau_of, R4, word) und k517 (rot, Gm, Cop, Imat).
import itertools
from collections import Counter
import numpy as np
np.set_printoptions(linewidth=200, suppress=True)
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
NCASES = list(cases(NONCOL)); GCASES = list(cases(LINES))
tN = (e[1], e[2], e[4])
def n3_of(t): return mul(mul(t[0], t[1]), t[2])
def R4basis(n3): return np.concatenate([n3[:8], np.zeros(8)]), np.concatenate([np.zeros(8), n3[:8]])
def zproj(w, n3): b1, b2 = R4basis(n3); return complex(w @ b1, w @ b2)
def rest(w, n3): b1, b2 = R4basis(n3); return float(np.linalg.norm(w - (w @ b1) * b1 - (w @ b2) * b2))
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
PSI = rot(2 * np.pi / 3)
KERN = np.diag([1.0 if i in (0, 8) else 0.0 for i in range(16)])
Imat = rot(np.pi / 2) - KERN
def g_of(t):
    n = [q[:8] for q in t]; return both(autom((n[0], n[1], n[2]), (n[1], n[2], n[0])))
def tau_of(t): g = g_of(t); return PSI @ g, g
def Cop(g16, d): A = rot(d) @ g16; return np.eye(16) + (A + np.linalg.inv(A)) / np.sqrt(2)
def mm(M, k): return np.linalg.matrix_power(M, k)
def aut_defect(P16): return float(np.abs(np.einsum('kc,ijc->ijk', P16, TT) - np.einsum('ai,bj,abk->ijk', P16, P16, TT)).max())
KEYS = ["((U0U1)U2)", "(U0(U1U2))", "((U0U2)U1)", "(U0(U2U1))", "((U1U0)U2)", "(U1(U0U2))", "((U1U2)U0)", "(U1(U2U0))", "((U2U0)U1)", "(U2(U0U1))", "((U2U1)U0)", "(U2(U1U0))",
        "A[U0,U1,U2]", "A[U0,U2,U1]", "A[U1,U0,U2]", "A[U1,U2,U0]", "A[U2,U0,U1]", "A[U2,U1,U0]"]
def word(U, key):
    ix = [int(c) for c in key if c.isdigit()]
    a, b, c = (U[i] for i in ix)
    if key.startswith("A"): return mul(mul(a, b), c) - mul(a, mul(b, c))
    if key.startswith("(("): return mul(mul(a, b), c)
    return mul(a, mul(b, c))
def kernang(v):
    """Kernwinkel (deg, mod 180) und cos^2 der Komponenten (1, e8); None falls Kern 0."""
    x1, x8 = float(v[0]), float(v[8])
    if np.hypot(x1, x8) < 1e-12: return None, None, 0.0
    ps = np.arctan2(x8, x1); return float(deg(ps) % 180), float(np.cos(ps) ** 2), float(np.hypot(x1, x8))
def kern_rest(v): return float(np.linalg.norm(np.delete(v, [0, 8])))
# die sechs Woerter der Vorab-Notiz (Schluessel in Reihenfolge der Kopien-Indizes U0 schwer, U2 leicht)
SIX = [("absteigend links  (U0U1)U2", "((U0U1)U2)"), ("aufsteigend rechts U2(U1U0)", "(U2(U1U0))"), ("aufsteigend links  (U2U1)U0", "((U2U1)U0)"),
       ("absteigend rechts U0(U1U2)", "(U0(U1U2))"), ("absteigend Assoziator A[U0,U1,U2]", "A[U0,U1,U2]"), ("aufsteigend Assoziator A[U2,U1,U0]", "A[U2,U1,U0]")]
VORAB_A = {"((U0U1)U2)": 240, "(U2(U1U0))": 240, "((U2U1)U0)": 180, "(U0(U1U2))": 180, "A[U0,U1,U2]": 300, "A[U2,U1,U0]": 120}
rng = np.random.default_rng(652)
def amp(k, dl): return 1 + np.sqrt(2) * np.cos(2 * np.pi * k / 3 - dl)

print("=" * 110); print("H422 (k652)  Masse waehlt Generation? T1-T4 gemaess Vorab_H422.md (ohne Urteil)"); print("=" * 110)
print(f"Kontrolle: Faelle (N) {len(NCASES)}, (G) {len(GCASES)}, phi = {PHI}, delta_I = 15 deg, delta* = delta_I - phi = {deg(DS):.6f} deg")

# ================================================================= T1
print("\n" + "=" * 110 + "\nT1  C und tau: [C, tau], Eigenzustaende, Gewicht auf Orten\n" + "=" * 110)
tauN, gN = tau_of(tN)
print(f"Komplexe Struktur: |Imat + 2G| auf Richtungen = {np.abs((Imat + 2*Gm)[np.ix_([i for i in range(16) if i not in (0,8)], [i for i in range(16) if i not in (0,8)])]).max():.1e} (I = -2G); "
      f"Imat^2 = -1 auf Richtungen: {np.allclose((Imat@Imat + np.eye(16)) @ (np.eye(16) - KERN), 0)}")
DEs = {"delta*": DS, "delta_I = 15 deg": D, "30 deg": np.pi / 6, "zufaellig 0.77": 0.77}
for lab, dl in DEs.items():
    dd = dl + 2 * np.pi / 3
    Cm = Cop(gN, dd)
    comm = np.abs(Cm @ tauN - tauN @ Cm).max()
    # C als Polynom in tau: A = e^{I delta} tau (mit dd = delta + 2pi/3)
    A = rot(dl) @ tauN
    poly = np.eye(16) + (A + np.linalg.inv(A)) / np.sqrt(2)
    print(f"  d = {lab:18s}: |[C, tau]|_max auf ganz C x S (16x16) = {comm:.1e}; C = 1 + (e^(I d*) tau + inv)/sqrt2 stimmt: {np.abs(Cm - poly).max():.1e}")
print("  C ist ein Polynom in tau (auch auf dem Kern 1, e8: dort ist rot = 1, g = 1, tau = 1, C = 1 + sqrt2)")
# Alle Faelle: [C,tau]
mxc = 0
for t in NCASES:
    tau, g = tau_of(t); Cm = Cop(g, DS + 2*np.pi/3); mxc = max(mxc, np.abs(Cm @ tau - tau @ Cm).max())
print(f"  alle 1344 (N)-Faelle, delta*: max |[C,tau]| = {mxc:.1e}")

def span_basis(trip):   # 16 x 6 : (n_k,0),(0,n_k)
    return np.array([x for n in trip for x in (np.concatenate([n[:8], np.zeros(8)]), np.concatenate([np.zeros(8), n[:8]]))]).T
def cvec(c, trip):      # komplexer Koeffizientenvektor c (3) -> reeller 16-Vektor  sum_k e^{I arg} |c_k| n_k;  u(th,n) = e^{I th} n
    return sum(np.concatenate([c[k].real * trip[k][:8], c[k].imag * trip[k][:8]]) for k in range(3))
def cof(v, trip):       # reeller 16-Vektor im Spann -> komplexe Koeffizienten
    return np.array([complex(v @ np.concatenate([n[:8], np.zeros(8)]), v @ np.concatenate([np.zeros(8), n[:8]])) for n in trip])
def cmat(M, trip):      # komplex-lineare 3x3 Matrix einer reellen 16x16 auf dem Spann
    return np.array([cof(M @ cvec(np.eye(3)[j].astype(complex), trip), trip) for j in range(3)]).T
# Kontrolle: Phase auf Richtungen = Multiplikation mit e^{I a}
c0 = np.array([1 + 0.5j, -0.3 + 0.2j, 0.7j])
print(f"  Kontrolle: rot(a) cvec(c) = cvec(e^(Ia) c): {np.abs(rot(0.9) @ cvec(c0, tN) - cvec(np.exp(0.9j) * c0, tN)).max():.1e}; Imat cvec(c) = cvec(i c): {np.abs(Imat @ cvec(c0, tN) - cvec(1j*c0, tN)).max():.1e}")
Ct = cmat(Cop(gN, DS + 2 * np.pi / 3), tN); Tt = cmat(tauN, tN)
print(f"  Komplexe 3x3-Matrix von tau auf dem Spann (komplexe Struktur I=-2G):\n{np.round(Tt, 6)}")
print(f"  [C,tau] auf dem komplexen Spann: {np.abs(Ct @ Tt - Tt @ Ct).max():.1e}; C hermitesch: {np.abs(Ct - Ct.conj().T).max():.1e}; tau unitaer: {np.abs(Tt @ Tt.conj().T - np.eye(3)).max():.1e}")
# reale Kontrolle der Spann-Invarianz
B6 = span_basis(tN); Cr = Cop(gN, DS + 2 * np.pi / 3)
print(f"  Spann (reell 6) C-invariant: Rest {np.abs(Cr @ B6 - B6 @ (B6.T @ Cr @ B6)).max():.1e}; tau-invariant: {np.abs(tauN @ B6 - B6 @ (B6.T @ tauN @ B6)).max():.1e}")
for lab, dl in (("delta*", DS), ("delta_I", D)):
    Cc = cmat(Cop(gN, dl + 2 * np.pi / 3), tN)
    w, V = np.linalg.eigh(Cc)
    Tw = np.einsum('ij,jk,ki->i', V.conj().T, Tt, V)      # <v|tau|v>
    print(f"\n  Eigenzustaende von C (komplex, Spann), {lab} = {deg(dl):.4f} deg, nach Eigenwert aufsteigend:")
    for j in range(3):
        v = V[:, j]; wts = np.abs(v) ** 2
        res = np.linalg.norm(Tt @ v - Tw[j] * v)
        print(f"    l = {w[j]:+.6f}: Gewicht auf Ort 0/1/2 = {np.round(wts, 6).tolist()} (max {wts.max():.6f}); tau-Eigenwert {np.round(Tw[j], 6)} (arg {deg(np.angle(Tw[j])):+.3f} deg, Rest {res:.1e})")
    ref = [1 + np.sqrt(2) * np.cos(lab_ + 2 * np.pi * k / 3 + 2 * np.pi / 3 if False else dl + 2 * np.pi / 3 + 2 * np.pi * k / 3) for lab_ in [0] for k in range(3)]
    print(f"    Kontrolle Spektrum = 1 + sqrt2 cos(d + 2 pi k/3), d = delta+2pi/3: {np.round(np.sort(ref), 6).tolist()} gegen {np.round(w, 6).tolist()}")
    wmin = np.argmin(np.abs(w)); F = np.ones(3) / np.sqrt(3)
    print(f"    leichtester Eigenzustand (|l| minimal): Ueberlapp mit (1,1,1)/sqrt3 (g-fest, reell): {abs(np.vdot(F, V[:, wmin])):.6f}")
    print(f"    Fourier-Moden f_j = (1, w^j, w^2j)/sqrt3: Ueberlapp mit Eigenzustaenden (Zeile j):")
    om = np.exp(2j * np.pi / 3)
    for jj in range(3):
        f = np.array([om ** (jj * k) for k in range(3)]) / np.sqrt(3)
        print(f"      f_{jj}: " + " ".join(f"{abs(np.vdot(f, V[:, j])):.6f}" for j in range(3)))
print("\n  Ergebnis T1: siehe Zahlen; Eigenzustaende sind Fourier-Moden mit Gewicht 1/3 je Ort.")

# ================================================================= T2
print("\n" + "=" * 110 + "\nT2  Massengeordnete Woerter (Kopien-Lesart m_k = 1 + sqrt2 cos(2 pi k/3 - delta))\n" + "=" * 110)
print("  Kopienmassen (signiert) bei verschiedenen delta:")
for lab, dl in (("15 deg", D), ("15 deg - phi", DS), ("30 deg", np.pi / 6), ("7 deg", np.radians(7)), ("45 deg", np.radians(45))):
    m = [amp(k, dl) for k in range(3)]
    order = "".join(f"U{k}" + (">" if i < 2 else "") for i, k in enumerate(np.argsort(m)[::-1]))
    print(f"    delta = {lab:13s}: m0, m1, m2 = {m[0]:.6f}, {m[1]:.6f}, {m[2]:.6f}; Ordnung {order}")
gridd = np.radians(np.linspace(0.001, 59.999, 6000))
okw = [all(amp(0, x) > amp(1, x) > amp(2, x) for x in [d_]) for d_ in gridd]
print(f"  Fenster m0 > m1 > m2 in (0,60): erfuellt fuer alle {int(np.sum(okw))}/{len(okw)} Gitterpunkte; ausserhalb (60..120)?",
      Counter("".join(map(str, np.argsort([amp(k, x) for k in range(3)])[::-1])) for x in np.radians(np.arange(0.5, 360, 1.0))))
print("  Rand: m0 = m1 bei delta = 60 deg (m0 - m1 = ", f"{amp(0, np.pi/3) - amp(1, np.pi/3):.1e}), m1 = m2 bei delta = 0 (m1 - m2 = {amp(1, 0.0) - amp(2, 0.0):.1e})")

print("\n  Kanonischer Fall (e1,e2,e4): Kernwinkel (mod 180, cos^2) von n3.W und W.n3, Rest ausserhalb Kern, und R4-Phase a:")
n3c = n3_of(tN)
for lab, dl in (("15 deg", D), ("15 deg - phi", DS), ("30 deg", np.pi / 6)):
    print(f"   delta = {lab}:")
    U = fields_from(dl, tN)
    for nm, key in SIX:
        W = word(U, key); a = deg(np.angle(zproj(W, n3c))) + deg(dl)
        out = []
        for side, v in (("n3.W", mul(n3c, W)), ("W.n3", mul(W, n3c))):
            ka, c2, mag = kernang(v)
            out.append(f"{side}: " + ("Kern 0" if ka is None else f"{ka:8.4f} deg, cos^2 {c2:.6f}, |Kern| {mag:.4f}, Rest {kern_rest(v):.1e}"))
        print(f"    {nm:38s} a = {a%360:7.3f}; " + " | ".join(out))

print("\n  Alle 1344 (N)-Faelle: Menge (Kernwinkel mod 180 deg, cos^2) je Wort und Seite, delta = 15 deg, 15 deg - phi, 30 deg;")
print("  zugleich Gesetz Kernwinkel(delta) = Kernwinkel(15 deg) -+ (delta - 15 deg) (mod 180; n3.W: minus, W.n3: plus) an delta = 7, 41 deg, Rest ausserhalb Kern, |Kern|")
LAW = {}
for nm, key in SIX:
    for side in ("n3.W", "W.n3"):
        res = {lab: Counter() for lab in ("15", "15-phi", "30")}; mags = []; rs = 0.0; lawdev = 0.0
        for t in NCASES:
            n3 = n3_of(t)
            def kv(dl):
                W = word(fields_from(dl, t), key); v = mul(n3, W) if side == "n3.W" else mul(W, n3); return v
            for lab, dl in (("15", D), ("15-phi", DS), ("30", np.pi / 6)):
                v = kv(dl); ka, c2, mag = kernang(v)
                res[lab][(None if ka is None else round(ka, 4) % 180, None if c2 is None else round(c2, 5))] += 1
                if lab == "15": mags.append(mag); rs = max(rs, kern_rest(v))
            k15 = kernang(kv(D))[0]
            for dl in np.radians([7, 41]):
                kk = kernang(kv(dl))[0]
                if k15 is not None and kk is not None: sg_ = -1 if side == 'n3.W' else 1; lawdev = max(lawdev, abs(((kk - (k15 + sg_ * (deg(dl) - 15))) + 90) % 180 - 90))
        LAW[(key, side)] = lawdev
        print(f"   {nm:38s} {side}: |Kern| in [{min(mags):.5f},{max(mags):.5f}], Rest max {rs:.1e}, Gesetz-Abweichung {lawdev:.1e} deg")
        for lab in res: print(f"        delta={lab:7s}: {dict(res[lab])}")

print("\n  Liste aller delta in (0, 60 deg) mit cos^2(Kernwinkel) = 1/2 (Gerade 45 mod 90), kanonischer Fall, Gitterscan 0.002 deg + Bisektion, je Wort/Seite:")
def f_c2(t, key, side, dl):
    W = word(fields_from(dl, t), key); n3 = n3_of(t); v = mul(n3, W) if side == "n3.W" else mul(W, n3)
    ka, c2, mag = kernang(v); return (np.nan if c2 is None else c2 - 0.5)
grid = np.radians(np.arange(0.002, 60.0, 0.1))
for nm, key in SIX:
    for side in ("n3.W", "W.n3"):
        vals = [f_c2(tN, key, side, x) for x in grid]; roots = []
        for i in range(len(grid) - 1):
            if np.isnan(vals[i]) or np.isnan(vals[i+1]): continue
            if vals[i] == 0 or vals[i] * vals[i + 1] < 0:
                lo, hi = grid[i], grid[i + 1]
                for _ in range(50):
                    mid = 0.5 * (lo + hi)
                    if f_c2(tN, key, side, lo) * f_c2(tN, key, side, mid) <= 0: hi = mid
                    else: lo = mid
                roots.append(round(float(deg(0.5 * (lo + hi))), 6))
        print(f"    {nm:38s} {side}: delta = {roots} deg   (aus dem Gesetz: Gerade = a - delta (mod 180), a_Vorab = {VORAB_A[key]} deg)")
print("  (gleiche Rechnung in (G)-Kontrolle weiter unten)")

print("\n  Ist (U0U1)U2 = +-Konjugat von U2(U1U0)? (kanonisch, mehrere delta, alle 1344 Faelle bei delta*)")
mxp = mxm = 0.0
for dl in (D, DS, 0.37, 2.2):
    U = fields_from(dl, tN); W1 = word(U, "((U0U1)U2)"); W2 = word(U, "(U2(U1U0))")
    mxp = max(mxp, np.abs(W1 - conj(W2)).max()); mxm = max(mxm, np.abs(W1 + conj(W2)).max())
print(f"    kanonisch: max |W1 - conj W2| = {mxp:.1e}; max |W1 + conj W2| = {mxm:.1e}")
mp = mmn = 0.0
for t in NCASES:
    U = fields_from(DS, t); W1 = word(U, "((U0U1)U2)"); W2 = word(U, "(U2(U1U0))")
    mp = max(mp, np.abs(W1 - conj(W2)).max()); mmn = max(mmn, np.abs(W1 + conj(W2)).max())
print(f"    alle 1344 (N)-Faelle, delta*: max |W1 - conj W2| = {mp:.1e}; max |W1 + conj W2| = {mmn:.1e}")
U = fields_from(D, tN)
print(f"    conj(U_k) = -U_k (U_k rein imaginaer): {max(np.abs(conj(x) + x).max() for x in U):.1e}; also W1 = -conj(W2)  (dreimal Vorzeichen).")
# Kernwinkel von n3 W1 gegen n3 W2 und W2 n3
for dl in (D, DS):
    U = fields_from(dl, tN); W1 = word(U, "((U0U1)U2)"); W2 = word(U, "(U2(U1U0))")
    print(f"    delta = {deg(dl):.4f}: Kernwinkel n3.W1 = {kernang(mul(n3c, W1))[0]:.4f}; W2.n3 = {kernang(mul(W2, n3c))[0]:.4f}; n3.W2 = {kernang(mul(n3c, W2))[0]:.4f}; W1.n3 = {kernang(mul(W1, n3c))[0]:.4f}  (deg mod 180)")

print("\n  Kontrolle (G) (336 Faelle): n3 = +-1; Kernanteil von n3 W / W n3 der sechs Woerter, delta = 15 deg: Menge (Kernwinkel mod 180, cos^2)")
for nm, key in SIX:
    for side in ("n3.W", "W.n3"):
        res = Counter()
        for t in GCASES:
            n3 = n3_of(t); W = word(fields_from(D, t), key); v = mul(n3, W) if side == "n3.W" else mul(W, n3)
            ka, c2, mag = kernang(v); res[(None if ka is None else round(ka, 3) % 180, None if c2 is None else round(c2, 4), round(mag, 4))] += 1
        print(f"    {nm:38s} {side}: {dict(res) if len(res) < 6 else str(len(res)) + ' Werte'}")

# ================================================================= T3
print("\n" + "=" * 110 + "\nT3  Eigenmoden-Produkte (blind): R4-Phase gegen freie Phase e^{I alpha_j}\n" + "=" * 110)
print("  Konstruktion (Wahl, offen ausgegeben): Felder V_j = reelle 16-Vektoren zu den normierten Eigenvektoren c_j von C (komplex, Spann, I = -2G),")
print("  V_j = sum_k [Re c_jk (n_k,0) + Im c_jk (0,n_k)] (= sum_k c_jk n_k mit u(th,n) = e^{I th} n). Natuerlichste Phasenwahl: Elektron = reeller g-fester Vektor (1,1,1)/sqrt3;")
print("  Myon/Tau: Fourier-Moden f_j = (1, w^j, w^2j)/sqrt3 (erste Komponente reell positiv). Freie Phase: V_j -> rot(alpha_j) V_j = e^{I alpha_j} V_j.")
print("  Massenordnung: absteigend (tau-artig = schwerster Eigenwert, myon, elektron = leichtester |l|); Worte V_a V_b V_c analog U0 U1 U2 (U0 schwerste Kopie).")
Cc = cmat(Cop(gN, DS + 2 * np.pi / 3), tN)
w, V = np.linalg.eigh(Cc)
order = np.argsort(-w)         # absteigend: schwerster Eigenwert zuerst (Amplituden alle positiv bei delta*)
print(f"  Eigenwerte absteigend: {np.round(w[order], 6).tolist()} (alle positiv: {bool(np.all(w > 0))})")
Vf = []
for j in order:
    v = V[:, j].copy()
    # Phase: erste Komponente reell positiv (Fourier-Konvention), g-fester Vektor (1,1,1) ist dann reell
    v = v * np.exp(-1j * np.angle(v[0])); Vf.append(v)
for lab, v in zip(("tau-artig", "myon-artig", "elektron-artig"), Vf): print(f"    {lab:15s}: c = {np.round(v, 6).tolist()}")
print(f"  Elektron-artig = reeller g-fester Vektor (1,1,1)/sqrt3: {np.abs(Vf[2] - np.ones(3)/np.sqrt(3)).max():.1e}")
def fields_eig(trip, alphas):
    return [rot(a) @ cvec(v, trip) for v, a in zip(Vf, alphas)]
# Woerter in Massenordnung: V[0]=schwer, V[1]=mittel, V[2]=leicht
SIXM = SIX
def zdata(t, alphas, key):
    U = fields_eig(t, alphas); W = word(U, key); n3 = n3_of(t); z = zproj(W, n3)
    return z, float(np.linalg.norm(W)), rest(W, n3)
a0 = (0.0, 0.0, 0.0)
print(f"\n  Kanonischer Fall, alpha = 0: Betrag, Phase, Anteil in R4 (|z|^2/|W|^2), Rest ausserhalb R4 je Wort (V-Reihenfolge wie U):")
for nm, key in SIXM:
    z, nW, rs = zdata(tN, a0, key)
    print(f"    {nm:38s} |W| = {nW:.6f}, z = {z:.6f}, |z| = {abs(z):.6f}, arg z = {deg(np.angle(z)):8.3f} deg, Anteil R4 {abs(z)**2/nW**2 if nW > 1e-12 else float('nan'):.6f}, Rest {rs:.6f}")
def phase_dependence(t, key, ntest=12):
    z0, _, _ = zdata(t, a0, key)
    res = {"alpha_e": [], "alpha_mu": [], "alpha_tau": [], "alle gleich": [], "zufaellig": []}
    for _ in range(ntest):
        a = rng.uniform(0, 2 * np.pi)
        for nme, al in (("alpha_tau", (a, 0, 0)), ("alpha_mu", (0, a, 0)), ("alpha_e", (0, 0, a)), ("alle gleich", (a, a, a)), ("zufaellig", tuple(rng.uniform(0, 2*np.pi, 3)))):
            z, _, _ = zdata(t, al, key); res[nme].append((abs(z) / max(abs(z0), 1e-300), float(deg(np.angle(z / z0)) if abs(z0) > 1e-12 and abs(z) > 1e-12 else np.nan), al))
    return z0, res
print("\n  Abhaengigkeit von der freien Phase (kanonischer Fall): fuer jedes Wort max. Abweichung von |z|/|z0| = 1 und Phasenaenderung arg(z/z0) (deg) bei einzelner / gemeinsamer / zufaelliger Phase:")
dep_summary = {}
for nm, key in SIXM:
    z0, res = phase_dependence(tN, key)
    parts = []
    for nme in res:
        rr = [r[0] for r in res[nme]]; ph = [r[1] for r in res[nme]]
        parts.append(f"{nme}: |z|/|z0| in [{min(rr):.4f},{max(rr):.4f}], dArg in [{np.nanmin(ph):+.1f},{np.nanmax(ph):+.1f}]" if not np.all(np.isnan(ph)) else f"{nme}: |z|/|z0| in [{min(rr):.4f},{max(rr):.4f}], dArg n/a")
    dep_summary[key] = res
    print(f"    {nm:38s} |z0| = {abs(z0):.6f}\n        " + "\n        ".join(parts))
# Lineares Gesetz? Ganzzahlige Koeffizienten c mit dArg = c . alpha (mod 360), c in {-3..3}^3, ueber alle Stichproben (einzeln, gemeinsam, zufaellig)
print("\n  Test auf dArg = c_tau alpha_tau + c_mu alpha_mu + c_e alpha_e (mod 360), c ganz in -3..3, ueber 5 x 12 Stichproben je Wort:")
LINFIT = {}
for nm, key in SIXM:
    res = dep_summary[key]; sam = [r for nme in res for r in res[nme]]
    if any(np.isnan(r[1]) for r in sam): print(f"    {nm:38s} z0 = 0 (|z| haengt von der Phase ab; kein Phasengesetz)"); LINFIT[key] = "z0=0"; continue
    sols = [c for c in itertools.product(range(-3, 4), repeat=3) if all(abs(((r[1] - deg(np.dot(c, r[2])) + 180) % 360) - 180) < 1e-6 for r in sam)]
    LINFIT[key] = sols
    print(f"    {nm:38s} Loesungen (c_tau, c_mu, c_e): {sols}   (|z| konstant)")
print("\n  Alle 1344 (N)-Faelle, alpha = 0: Menge (|z|, Phase mod 360) und Anteil in R4; danach Phasen-Abhaengigkeit (3 Zufallsphasen je Fall, max |dArg|, max Betragsaenderung)")
for nm, key in SIXM:
    cnt = Counter(); maxd = 0.0; maxb = 0.0; mrest = 0.0; fr = []
    for t in NCASES:
        z0, nW, rs = zdata(t, a0, key)
        cnt[(round(abs(z0), 4), round(float(deg(np.angle(z0)) % 360), 2) % 360 if abs(z0) > 1e-9 else None)] += 1; fr.append(abs(z0)**2 / nW**2 if nW > 1e-12 else np.nan)
        for _ in range(3):
            al = tuple(rng.uniform(0, 2 * np.pi, 3)); z, _, _ = zdata(t, al, key)
            maxb = max(maxb, abs(abs(z) - abs(z0)))
            if abs(z0) > 1e-9 and abs(z) > 1e-9: maxd = max(maxd, abs(((deg(np.angle(z / z0)) + 180) % 360) - 180))
    print(f"    {nm:38s} Menge {dict(cnt) if len(cnt) < 8 else str(len(cnt)) + ' Werte'}; Anteil R4 [{np.nanmin(fr):.4f},{np.nanmax(fr):.4f}]; max|dArg| {maxd:.2f} deg; max Betragsaend. {maxb:.2e}")
print("\n  Bestandsgroesse? Phase ist nur dann Bestandsgroesse, wenn dArg = 0 fuer jede freie Phase; sonst haengt sie an der willkuerlichen Phasenwahl (ausser an der des Elektrons, die der Bestand fixiert: reell).")

# ================================================================= T4
print("\n" + "=" * 110 + "\nT4  Fenster der Massenordnung und die 45-Grad-Bedingung\n" + "=" * 110)
def order_of(dl): return tuple(int(k) for k in np.argsort([amp(k, dl) for k in range(3)])[::-1])
def kernang_word_desc_left(t, dl):
    U = fields_from(dl, t); p = order_of(dl); Uo = [U[i] for i in p]; W = mul(mul(Uo[0], Uo[1]), Uo[2])
    return kernang(mul(n3_of(t), W))
print("  Massenordnung absteigend p (Kopie-Indizes), Wort (U_p0 U_p1) U_p2 (n3.W, kanonisch), bei delta = 15 + 30 n (H293-Menge):")
for n_ in range(12):
    dl = np.radians(15 + 30 * n_); ka, c2, mag = kernang_word_desc_left(tN, dl)
    print(f"    delta = {15+30*n_:3d} deg: Ordnung {order_of(dl)}; Kernwinkel {ka:8.4f} deg (mod 180), cos^2 {c2:.6f}")
print("  Fenster der Ordnung (0,1,2) = m0>m1>m2: delta in (0, 60 deg), Kernwinkel von n3.((U0U1)U2) = 60 - delta (mod 180):")
for dl_deg in (1e-6, 5, 10, 14, 15, 15.5, 16, 20, 30, 45, 59, 60 - 1e-6):
    dl = np.radians(dl_deg); ka, c2, mag = kernang(mul(n3c, word(fields_from(dl, tN), "((U0U1)U2)")))
    print(f"    delta = {dl_deg:9.4f} deg: Kernwinkel {ka:8.4f}, cos^2 {c2:.6f} (cos^2 - 1/2 = {c2 - 0.5:+.6f}); Ordnung {order_of(dl)}")
print("  Randwerte (exakt delta = 0 und 60 deg): Kernwinkel / cos^2 der sechs Woerter, n3.W, kanonisch:")
for dl_deg in (0.0, 60.0):
    dl = np.radians(dl_deg); U = fields_from(dl, tN); print(f"    delta = {dl_deg:5.1f} deg: m = {[round(amp(k, dl), 6) for k in range(3)]}")
    for nm, key in SIX:
        ka, c2, mag = kernang(mul(n3c, word(U, key))); print(f"       {nm:38s} Kernwinkel {ka:8.4f}, cos^2 {c2:.6f}")
print("  Fenster-Treffer der sechs Woerter (n3.W und W.n3, kanonisch): delta in (0,60 deg) mit cos^2 = 1/2 siehe T2; hier Zaehlung aus dem Gesetz a - delta = 45 mod 90:")
for nm, key in SIX:
    a = VORAB_A[key]; ds = [x for x in np.arange(0.0, 60.0 + 1e-9, 0.5) if abs(((a - x - 45 + 45) % 90) - 45) < 1e-9]
    ds = sorted({round((a - 45) % 90 + 90 * m_, 6) for m_ in range(3) if 0 < (a - 45) % 90 + 90 * m_ < 60})
    print(f"    {nm:38s} a = {a}: delta in (0,60) = {ds}")
print("\nZUSAMMENFASSUNG (Zahlen aus den Abschnitten oben)")
print("  T1: [C,tau] = 0 (siehe Zahlen oben); Eigenzustaende von C = Fourier-Moden mit Gewicht 1/3 je Ort; kein Eigenzustand auf einem Ort.")
print("  T2/T4: siehe Tabellen der sechs Woerter; Hinweis: Gesetz-Abweichungen:", {f"{k[0]}|{k[1]}": f"{v:.1e}" for k, v in LAW.items()})
print("  T3: dArg-Gesetze (c_tau,c_mu,c_e) je Wort:", {k: v for k, v in LINFIT.items()})
print("Ende k652.")
