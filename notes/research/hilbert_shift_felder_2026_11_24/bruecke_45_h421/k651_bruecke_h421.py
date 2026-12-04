# k651 (H421): Bruecke 45 Grad: T1-T4 gemaess Vorab_H421.md (OHNE Urteil).
# Aufruf aus diesem Ordner: python3 k651_bruecke_h421.py > k651_out.txt
# Definitionen (Sedenion-Produkt, u, Gm, cases, ...) aus k650 kopiert; tau (psi, g, frame, autom) aus k517 kopiert.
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
D = np.pi / 12; PHI = 0.0395773407
def fields_from(delta, trip): return [u(2 * np.pi * k / 3 - delta, trip[k]) for k in range(3)]
NCASES = list(cases(NONCOL)); GCASES = list(cases(LINES))
tN = (e[1], e[2], e[4]); k12, s12 = idx(mul(e[1], e[2])); tG = (e[1], e[2], s12 * e[k12])
def n3_of(t): return mul(mul(t[0], t[1]), t[2])
def R4basis(n3): return np.concatenate([n3[:8], np.zeros(8)]), np.concatenate([np.zeros(8), n3[:8]])
def zproj(w, n3): b1, b2 = R4basis(n3); return complex(w @ b1, w @ b2)
def rest(w, n3): b1, b2 = R4basis(n3); return float(np.linalg.norm(w - (w @ b1) * b1 - (w @ b2) * b2))

# ---- tau (aus k517)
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
def aut_defect(P16): return float(np.abs(np.einsum('kc,ijc->ijk', P16, TT) - np.einsum('ai,bj,abk->ijk', P16, P16, TT)).max())
def tau_of(t):
    n = [q[:8] for q in t]
    g = both(autom((n[0], n[1], n[2]), (n[1], n[2], n[0])))
    return PSI @ g, g
rng = np.random.default_rng(651)
def mm(M, k): return np.linalg.matrix_power(M, k)

print("=" * 110); print("H421 (k651)  Bruecke 45 Grad: T1-T4 gemaess Vorab_H421.md (ohne Urteil)"); print("=" * 110)
print(f"Kontrolle: Faelle (N) {len(NCASES)}, (G) {len(GCASES)}, phi = {PHI}, e8*e8 = {mul(E8,E8)[0]:+.0f}")

# =========================================================== T1
print("\n" + "=" * 110 + "\nT1  Symmetrien auf R4 = span{n3, n3 e8}, n3 = (n0 n1) n2\n" + "=" * 110)
tauN, gN = tau_of(tN); n3c = n3_of(tN); b1, b2 = R4basis(n3c); B = np.vstack([b1, b2]).T
print(f"kanonischer Fall (e1,e2,e4): n3 = {idx(n3c)[1]:+d} e{idx(n3c)[0]}")
print(f"  tau = psi g: Automorphismus-Defekt {aut_defect(tauN):.1e}, tau^3 = 1: {np.allclose(mm(tauN,3), np.eye(16))}, g n3 = {float((gN@n3c)@n3c):+.0f} n3 (Rest {np.linalg.norm(gN@n3c - float((gN@n3c)@n3c)*n3c):.1e})")
Mt = B.T @ tauN @ B
leak = max(np.linalg.norm(tauN @ b - B @ (B.T @ (tauN @ b))) for b in (b1, b2))
print(f"  Rest (tau b - P_R4 tau b) fuer b1, b2: {leak:.1e}  -> R4 tau-invariant: {leak < 1e-12}")
print(f"  2x2-Matrix auf R4 (Basis b1=(n3,0), b2=(0,n3); Spalten = Bilder): {Mt.round(12).tolist()}")
print(f"  Drehwinkel von tau auf R4: {deg(np.arctan2(Mt[1,0], Mt[0,0])):+.6f} deg, det = {np.linalg.det(Mt):+.6f}")
ev = np.linalg.eigvals(Mt); print(f"  Eigenwerte auf R4: {np.round(ev, 6).tolist()}  -> tau-fester Vektor in R4: {np.any(np.abs(ev-1)<1e-9)}")
print(f"  tau-fester Unterraum in R4 hat Dimension {int(np.sum(np.abs(ev-1)<1e-9))}")
# Zufallskontrolle Automorphismus
xs = rng.normal(size=(20, 16)); ys = rng.normal(size=(20, 16))
print(f"  Kontrolle tau(xy) = tau(x) tau(y) an 20 Zufallspaaren: max Abweichung {max(np.abs(tauN@mul(x,y) - mul(tauN@x, tauN@y)).max() for x,y in zip(xs,ys)):.1e}")
U0c = fields_from(D, tN)
print(f"  tau((U0U1)U2) = (U1U2)U0: Abweichung {np.abs(tauN@mul(mul(U0c[0],U0c[1]),U0c[2]) - mul(mul(U0c[1],U0c[2]),U0c[0])).max():.1e}")

print("\n  alle 1344 (N)-Faelle: tau konstruierbar fuer jeden Fall (g aus Rahmen (n0,n1,n2) -> (n1,n2,n0))")
dd = []; lk = []; ang = Counter(); detc = Counter(); ordok = 0; orb = 0; ident = 0; fixd = Counter(); gn3 = Counter()
DLS_ID = (D, D - PHI, 0.3, 1.1)
for t in NCASES:
    tau, g = tau_of(t); dd.append(max(aut_defect(tau), aut_defect(g)))
    ordok += int(np.allclose(mm(tau, 3), np.eye(16)))
    n3 = n3_of(t); a1, a2 = R4basis(n3); Bt = np.vstack([a1, a2]).T
    lk.append(max(np.linalg.norm(tau @ b - Bt @ (Bt.T @ (tau @ b))) for b in (a1, a2)))
    M = Bt.T @ tau @ Bt; ang[round(float(deg(np.arctan2(M[1, 0], M[0, 0]))), 6)] += 1; detc[round(float(np.linalg.det(M)), 6)] += 1
    gn3[round(float((g @ n3) @ n3), 6)] += 1
    fixd[int(np.sum(np.abs(np.linalg.eigvals(M) - 1) < 1e-9))] += 1
    for dl in DLS_ID:
        U = fields_from(dl, t)
        orb = max(orb, np.abs(tau @ U[0] - U[1]).max(), np.abs(tau @ U[1] - U[2]).max(), np.abs(tau @ U[2] - U[0]).max())
        ident = max(ident, np.abs(tau @ mul(mul(U[0], U[1]), U[2]) - mul(mul(U[1], U[2]), U[0])).max())
print(f"    max Automorphismus-Defekt (tau und g): {max(dd):.1e}; tau^3 = 1 in {ordok}/{len(NCASES)} Faellen")
print(f"    max Rest aus R4 heraus: {max(lk):.1e}; Drehwinkel auf R4 (Menge, Anzahl): {dict(ang)}; det: {dict(detc)}; g n3 = s n3, s: {dict(gn3)}")
print(f"    Dimension des tau-festen Raums in R4: {dict(fixd)}")
print(f"    Bahn tau U_k = U_k+1 (4 delta, alle Faelle): max Abweichung {orb:.1e}; tau((U0U1)U2) = (U1U2)U0: max Abweichung {ident:.1e}")

print("\n  Konjugation C: (a,b) -> (a,-b), U = u(th,n) -> u(-th,n) (komplexe Konjugation der Felder; zugleich e8 -> -e8; Lage x delta-Flip aus H419 im Feldbild)")
C = np.diag([1.0] * 8 + [-1.0] * 8)
print(f"  C Automorphismus-Defekt {aut_defect(C):.1e}; C e8 = -e8: {np.allclose(C@E8, -E8)}; C auf R4 (b1, b2): {(B.T@C@B).tolist()} (Spiegelung, kein fester Anteil ausser b1)")
print(f"  C u(th,n) = u(-th,n): ja per Definition. Bahn: C U_k(delta; n0,n1,n2) = U'_(-k)(-delta; n0,n2,n1) (Richtungen n1<->n2)")
dC = 0; Cmx = 0
for t in NCASES:
    n3 = n3_of(t); a1, a2 = R4basis(n3); Bt = np.vstack([a1, a2]).T
    Cmx = max(Cmx, np.abs(Bt.T @ C @ Bt - np.diag([1, -1])).max(), max(np.linalg.norm(C@b - Bt@(Bt.T@(C@b))) for b in (a1, a2)))
print(f"  alle 1344 (N)-Faelle: C bildet R4 auf sich ab als diag(1,-1): max Abweichung {Cmx:.1e}")
Cw = 0
for t in NCASES[:200]:
    U = fields_from(D, t); n3 = n3_of(t)
    z = zproj(mul(mul(U[0], U[1]), U[2]), n3); zc = zproj(mul(mul(C@U[0], C@U[1]), C@U[2]), n3)
    Cw = max(Cw, abs(zc - np.conj(z)))
print(f"  Wortphase unter C: z((CU0 CU1) CU2) = conj z((U0U1)U2) (200 Faelle): max Abweichung {Cw:.1e}  -> Phase a - delta geht in -(a - delta) ueber")
print("  Vorzeichen e8 -> -e8: als Automorphismus definierbar und gleich C (Cayley-Dickson-Spiegelung); eine andere Wahl wird nicht untersucht.")
print("  Lage-Flip allein = L(n3) (H418/H419): x -> n3 x ist kein Automorphismus;", end=" ")
Ln = np.array([mul(n3c, basis(i)) for i in range(16)]).T
print(f"Defekt {aut_defect(Ln):.2f}; Bild von R4: L(n3) b1 = {Ln@b1 @ e[0]:+.0f}*1 + {Ln@b1 @ E8:+.0f}*e8, L(n3) b2 = {Ln@b2 @ e[0]:+.0f}*1 + {Ln@b2 @ E8:+.0f}*e8 (R4 -> Kern, siehe T4)")

print("\n  Umkehr k -> -k: Fall t=(n0,n1,n2) bei delta  gegen  t'=(n0,n2,n1) bei -delta; Wort W (Schluessel wie Reihenfolge der U) mit Phase a(t) - delta gegen a(t') + delta")
KEYS = ["((U0U1)U2)", "(U0(U1U2))", "((U0U2)U1)", "(U0(U2U1))", "((U1U0)U2)", "(U1(U0U2))", "((U1U2)U0)", "(U1(U2U0))", "((U2U0)U1)", "(U2(U0U1))", "((U2U1)U0)", "(U2(U1U0))",
        "A[U0,U1,U2]", "A[U0,U2,U1]", "A[U1,U0,U2]", "A[U1,U2,U0]", "A[U2,U0,U1]", "A[U2,U1,U0]"]
def word(U, key):
    ix = [int(c) for c in key if c.isdigit()]
    a, b, c = (U[i] for i in ix)
    if key.startswith("A"): return mul(mul(a, b), c) - mul(a, mul(b, c))
    if key.startswith("((") : return mul(mul(a, b), c)
    return mul(a, mul(b, c))
def zw(key, t, dl): return zproj(word(fields_from(dl, t), key), n3_of(t))
rev = Counter()
for t in NCASES:
    tp = (t[0], t[2], t[1]); n3, n3p = n3_of(t), n3_of(tp)
    for key in KEYS:
        z = zw(key, t, D); zp = zw(key, tp, -D)
        a = (deg(np.angle(z)) + 15) % 360; ap = (deg(np.angle(zp)) - 15) % 360
        rev[(key, float(round(a, 3) % 360), float(round(ap, 3) % 360))] += 1
byk = {}
for (key, a, ap), n in rev.items(): byk.setdefault(key, []).append((a, ap, n))
for key in KEYS: print(f"   {key:14s} (a, a', Anzahl): {sorted(byk[key])}")
print("   (a = Phase(t, +15 deg) + 15 deg; a' = Phase(t', -15 deg) - 15 deg, d.h. z = e^{i(a - delta)}, z' = e^{i(a' - (-delta))} = e^{i(a' + delta)}; a' = a in allen Faellen)")
# direkte Beziehung der Geradenphasen: z(t,delta) vs z(t',-delta)
dev = Counter()
for t in NCASES:
    tp = (t[0], t[2], t[1])
    for key in KEYS:
        z = zw(key, t, D); zp = zw(key, tp, -D)
        dev[(key, float(round(deg(np.angle(zp / z)) % 360, 3) % 360))] += 1
print("   Phase von z'(t',-delta)/z(t,delta) je Wort (deg, Anzahl ueber 1344 Faelle):")
for key in KEYS: print(f"     {key:14s}", {k[1]: v for k, v in dev.items() if k[0] == key})
print("   |z'/z| ueber alle Woerter/Faelle:", sorted({round(abs(zw(k, (t[0], t[2], t[1]), -D)/zw(k, t, D)), 6) for t in NCASES[:100] for k in KEYS}))

print("\n  Uhr exp(tG) (Kontrolle):")
from scipy.linalg import expm
print(f"  G auf R4: {(B.T@Gm@B).tolist()}; Leck aus R4: {max(np.linalg.norm(Gm@b - B@(B.T@(Gm@b))) for b in (b1,b2)):.1e}")
for tt in (0.3, 1.0, np.pi):
    X = expm(tt * Gm); Mx = B.T @ X @ B
    print(f"   t = {tt:.4f}: Defekt exp(tG) als Automorphismus {aut_defect(X):.3f}; auf R4 Drehwinkel {deg(np.arctan2(Mx[1,0], Mx[0,0])):+.4f} deg (= {deg(tt*(B.T@Gm@B)[1,0]):+.4f}); Rest {max(np.linalg.norm(X@b - B@(B.T@(X@b))) for b in (b1,b2)):.1e}")
print("   -> exp(tG) ist kein Automorphismus (Defekt > 0), dreht aber R4 gleichfoermig (Uhr); die Wortphase a - delta verschiebt sich um t*G_21.")

# =========================================================== T2
print("\n" + "=" * 110 + "\nT2  Regeln R1-R5: Betrag, Geradenphase, delta mit Gerade = 45 (mod 90)\n" + "=" * 110)
import math
from itertools import permutations
def sgn(p): return int(round(np.linalg.det(np.eye(3)[list(p)])))
def bildungen(t, dl):
    U = fields_from(dl, t); n3 = n3_of(t); out = {}
    out["R1 (U0U1)U2"] = mul(mul(U[0], U[1]), U[2])
    out["R2 A[U0,U1,U2]"] = mul(mul(U[0], U[1]), U[2]) - mul(U[0], mul(U[1], U[2]))
    LL = {p: mul(mul(U[p[0]], U[p[1]]), U[p[2]]) for p in permutations(range(3))}
    RR = {p: mul(U[p[0]], mul(U[p[1]], U[p[2]])) for p in permutations(range(3))}
    for nm, d_ in (("links", LL), ("rechts", RR)):
        out[f"R4 Summe {nm}"] = sum(d_.values()); out[f"R4 sgn-Summe {nm}"] = sum(sgn(p) * v for p, v in d_.items())
    AA = {p: LL[p] - RR[p] for p in LL}
    out["R4 Summe Assoziator"] = sum(AA.values()); out["R4 sgn-Summe Assoziator"] = sum(sgn(p) * v for p, v in AA.items())
    tau, _ = tau_of(t)
    for key in KEYS:
        w = word(U, key)
        out[f"R3 Bahnsumme {key}"] = w + tau @ w + mm(tau, 2) @ w
        out[f"R3 fest(w)=Bahnsumme/3 {key}"] = (w + tau @ w + mm(tau, 2) @ w) / 3
    return out, n3
def zfun(name, t):
    return lambda dl: (lambda o: (zproj(o[0][name], o[1]), rest(o[0][name], o[1]), float(np.linalg.norm(o[0][name]))))(bildungen(t, dl))
GRIDD = np.radians([0, 7, 15, 29, 60, 101, 200, 317])
def analyse(name, t, quiet=False):
    f = zfun(name, t); vals = [f(d) for d in GRIDD]
    mags = [abs(v[0]) for v in vals]
    mag = mags[0]
    if max(mags) < 1e-10:
        return f"  {name:36s} |z| = 0 (verschwindet fuer alle delta; Rest ausserhalb R4 {max(v[1] for v in vals):.1e}, |Wort| {vals[0][2]:.4f})", None
    z0 = vals[0][0]
    ok = all(abs(v[0] - z0 * np.exp(-1j * d)) < 1e-9 for v, d in zip(vals, GRIDD)) and max(mags) - min(mags) < 1e-9
    if not ok: return f"  {name:36s} nicht von der Form z0 e^(-i delta): |z| in [{min(mags):.4f},{max(mags):.4f}]", None
    c = deg(np.angle(z0)) % 360
    roots = sorted(((c - 45) % 90 + 90 * m) for m in range(2))   # delta in [0,180) mit c - delta = 45 mod 90
    def lp(dd): return (c - dd) % 180
    return (f"  {name:36s} |z| = {mag:.6f}  Phase = {c:9.4f} - delta (Rest ausser R4 {max(v[1] for v in vals):.1e}; |Wort| {vals[0][2]:.4f}); Gerade = {c%180:.4f} - delta (mod 180); "
            f"Gerade=45 (mod 90) bei delta in [0,180) = {roots[0]:.4f}, {roots[1]:.4f} deg; Gerade bei 15 deg: {lp(15):.4f}, bei 30: {lp(30):.4f}, bei 15 deg - phi: {lp(15 - deg(PHI)):.4f} deg"), (mag, c)
names0, _ = None, None
bd0, _ = bildungen(tN, D)
for nm in bd0:
    if nm.startswith("R3 fest"): continue
    if nm.startswith("R3 Bahnsumme") : pass
    s, _r = analyse(nm, tN); print(s)
print("\n  Hinweis: Fuer R3 'tau-fester Anteil' = Bahnsumme/3, hat denselben Betrag/3; R3 Wort-weise: siehe oben (alle 18 Woerter) .")
print("\n  Ueber alle 1344 (N)-Faelle (delta-Form z = z0 e^{-i delta} geprueft; Menge (Betrag, Phase c mod 360) je Bildung):")
sumres = {nm: Counter() for nm in bd0 if not nm.startswith("R3 fest")}
formdev = 0.0
for t in NCASES:
    bA, n3 = bildungen(t, 0.0); bB, _ = bildungen(t, 0.7)
    for nm in sumres:
        zA = zproj(bA[nm], n3); zB = zproj(bB[nm], n3)
        formdev = max(formdev, abs(zB - zA * np.exp(-0.7j)), abs(abs(zA) - abs(zB)))
        if abs(zA) < 1e-10: sumres[nm]["null"] += 1
        else: sumres[nm][(round(abs(zA), 5), round(float(deg(np.angle(zA))), 3) % 360)] += 1
print(f"   (Form z = z0 e^(-i delta) in allen Faellen bei delta = 0 und 0.7 rad geprueft: max Abweichung {formdev:.1e})")
for nm, res in sumres.items():
    print(f"   {nm:36s} {dict(res) if len(res) < 14 else str(len(res)) + ' verschiedene Werte (z. B. ' + str(list(res.items())[:4]) + ')'}")
# R3 tau-fester Anteil in R4 (alle 18 Woerter, kanonisch + alle Faelle)
print("\n  R3: tau-fester Anteil (Bahnsumme/3) jedes der 18 Woerter, norm (kanonisch, 3 delta; ueber alle Faelle max):")
mx = 0
for key in KEYS:
    vs = []
    for dl in (D, D - PHI, 0.4):
        U = fields_from(dl, tN); w = word(U, key); tau = tauN; fw = (w + tau @ w + mm(tau, 2) @ w) / 3; vs.append(float(np.linalg.norm(fw)))
    print(f"    {key:14s} |P_fix w| = {vs}")
for t in NCASES:
    tau, _ = tau_of(t); U = fields_from(D - PHI, t)
    for key in KEYS:
        w = word(U, key); mx = max(mx, np.linalg.norm(w + tau @ w + mm(tau, 2) @ w))
print(f"    max |Bahnsumme| ueber alle 1344 Faelle, 18 Woerter, delta = pi/12 - phi: {mx:.1e}")
# Verschiebung der Phase a unter tau
print("\n  Phase a (z = e^{i(a - delta)}) von w, tau w, tau^2 w fuer die 18 Woerter, kanonischer Fall (a in deg mod 360):")
for key in KEYS:
    U = fields_from(0.0, tN); w = word(U, key); a = [deg(np.angle(zproj(mm(tauN, m) @ w, n3c))) % 360 for m in range(3)]
    print(f"    {key:14s} a: {a[0]:8.3f} {a[1]:8.3f} {a[2]:8.3f}  (Verschiebung je tau: {((a[1]-a[0]+180)%360)-180:+.3f}, {((a[2]-a[1]+180)%360)-180:+.3f})")

# R5
print("\n  R5 (Fester Startpunkt der Bahn): nur Bericht, siehe Fundstellen am Ende dieser Ausgabe (grep, Python gibt sie nicht neu aus).")

# =========================================================== T3
print("\n" + "=" * 110 + "\nT3  Vereinigung ueber die tau-Bahn: delta in [0,360) mit irgendeinem Wort der Bahn bei Gerade 45 (mod 90)\n" + "=" * 110)
H293 = [15 + 30 * n for n in range(12)]
def deltaset(cs):
    s = set()
    for c in cs: 
        for m in range(4): s.add(round(((c - 45) % 90 + 90 * m) % 360, 6))
    return sorted(s)
def a_of(key, t, m):
    tau, _ = tau_of(t); U = fields_from(0.0, t); w = word(U, key); return float(deg(np.angle(zproj(mm(tau, m) @ w, n3_of(t)))) % 360)
a60 = [k for k in KEYS if abs(a_of(k, tN, 0) - 60) < 1e-6]
print(f"  Woerter mit a = 60 deg im kanonischen Fall: {a60}")
allok = True
for key in a60:
    cs = [a_of(key, tN, m) for m in range(3)]
    s = [float(x) for x in deltaset(cs)]
    print(f"   Bahn von {key}: Phasen a_m = {[round(float(c),3) for c in cs]}; delta in [0,360) = {s}; gleich {{15+30n}}: {s == H293}")
# ueber alle Faelle, alle a = 60 Woerter
cmp_ = Counter(); 
for t in NCASES:
    tau, _ = tau_of(t); U = fields_from(0.0, t); n3 = n3_of(t)
    for key in KEYS:
        w = word(U, key); c0 = deg(np.angle(zproj(w, n3))) % 360
        if abs(c0 - 60) < 1e-6:
            cs = [deg(np.angle(zproj(mm(tau, m) @ w, n3))) % 360 for m in range(3)]
            cmp_[(key, deltaset(cs) == H293)] += 1
print(f"  alle 1344 Faelle: Woerter mit a(0) = 60 deg: (Wort, delta-Menge = H293-Menge {{15+30n}}) -> Anzahl: {dict(cmp_)}")
print(f"  cos 6 delta = 0: delta = 15 + 30 n deg (12 Werte in [0,360)): {H293}")
# nur ein Wort (nicht Bahn)
print("  Zum Vergleich ein Einzelwort a = 60 deg: delta in [0,360) mit Gerade 45 (mod 90):", deltaset([60.0]), " (4 Werte)")
print("  Vereinigung ueber die Bahn eines beliebigen Wortes (alle 18 Woerter, kanonischer Fall): " + str(Counter(tuple(deltaset([a_of(k, tN, m) for m in range(3)])) == tuple(H293) for k in KEYS)))

# =========================================================== T4
print("\n" + "=" * 110 + "\nT4  Transport R6: Kernanteil von n3 W und W n3 (Komponenten auf 1 und e8)\n" + "=" * 110)
def kern(v):
    return float(v[0]), float(v[8]), float(np.linalg.norm(np.delete(v, [0, 8])))
def t4_line(t, dl, key, quiet=False):
    U = fields_from(dl, t); W = word(U, key); n3 = n3_of(t); L = mul(n3, W); R = mul(W, n3)
    out = []
    for nm, v in (("n3.W", L), ("W.n3", R)):
        x1, x8, rs = kern(v); ps = np.arctan2(x8, x1); out.append((nm, x1, x8, rs, deg(ps), float(np.cos(ps) ** 2) if np.hypot(x1, x8) > 1e-12 else float('nan')))
    return out
W3 = ["((U0U1)U2)", "A[U0,U1,U2]", "((U1U0)U2)"]
for lab, dl in (("delta = 15 deg", D), ("delta = 15 deg - phi", D - PHI), ("delta = 30 deg", np.pi / 6)):
    print(f"  kanonischer (N)-Fall, {lab}:")
    for key in W3:
        for nm, x1, x8, rs, ps, c2 in t4_line(tN, dl, key):
            print(f"    {key:14s} {nm}: Kern (1, e8) = ({x1:+.6f}, {x8:+.6f}), Rest ausserhalb Kern {rs:.1e}; Kernwinkel {ps:+.4f} deg (mod 180: {ps%180:.4f}); cos^2 = {c2:.6f}")
CACHE = {}
for t in NCASES + GCASES:
    for dl in (D, D - PHI):
        for key in W3: CACHE[(id(t), dl, key)] = t4_line(t, dl, key)
print("  alle 1344 (N)-Faelle: Betrag des Kernanteils, Rest ausserhalb Kern, Kernwinkel-Menge (mod 360), cos^2-Menge:")
for lab, dl in (("15 deg", D), ("15 deg - phi", D - PHI)):
    for key in W3:
        for k, nm in ((0, "n3.W"), (1, "W.n3")):
            ms = []; rsx = 0; psl = Counter(); cs = Counter()
            for t in NCASES:
                r = CACHE[(id(t), dl, key)][k]; ms.append(np.hypot(r[1], r[2])); rsx = max(rsx, r[3]); psl[float(round(r[4] % 360, 3) % 360)] += 1; cs[round(r[5], 6)] += 1
            print(f"    delta = {lab:12s} {key:14s} {nm}: |Kern| in [{min(ms):.6f},{max(ms):.6f}], Rest max {rsx:.1e}; Kernwinkel {dict(sorted(psl.items()))}; cos^2 {dict(sorted(cs.items()))}")
print("\n  Kontrolle Lage (G): n3 = (n0 n1) n2 = +-1 (kein R4); Kernanteil von n3 W und W n3, 336 Faelle:")
for lab, dl in (("15 deg", D), ("15 deg - phi", D - PHI)):
    for key in W3:
        for k, nm in ((0, "n3.W"), (1, "W.n3")):
            ms = []; rsx = 0; psl = Counter(); cs = Counter()
            for t in GCASES:
                r = CACHE[(id(t), dl, key)][k]; ms.append(np.hypot(r[1], r[2])); rsx = max(rsx, r[3]); psl[float(round(r[4] % 360, 3) % 360)] += 1; cs[round(r[5], 6) if r[5] == r[5] else 'nan'] += 1
            print(f"    delta = {lab:12s} {key:14s} {nm}: |Kern| in [{min(ms):.6f},{max(ms):.6f}], Rest ausserhalb Kern max {rsx:.4f}; Kernwinkel {dict(sorted(psl.items())) if len(psl) < 8 else str(len(psl)) + ' Werte'}; cos^2 {dict(cs) if len(cs) < 6 else str(len(cs)) + ' Werte'}")
print(f"  n3 in (G) ueber 336 Faelle: {Counter(round(float(n3_of(t)[0]),6) for t in GCASES)} (Komponente auf 1)")

# =========================================================== Zusammenfassung
print("\n" + "=" * 110 + "\nZUSAMMENFASSUNG (Zahlen aus den Abschnitten oben)\n" + "=" * 110)
print(f"  tau dreht R4 um {dict(ang)} deg (Anzahl der 1344 Faelle), R4 tau-invariant in allen Faellen: {max(lk) < 1e-12}, Automorphismus-Defekt max {max(dd):.1e}")
print(f"  tau-fester Raum in R4: Dimension {dict(fixd)}; max |Bahnsumme eines Worts| = {mx:.1e}")
print("  Konjugation C (= e8 -> -e8): Automorphismus, spiegelt R4 (diag(1,-1)); Wortphase a - delta -> -(a - delta).")
print("  Uhr exp(tG): dreht R4 gleichfoermig, kein Automorphismus (Kontrolle).")
print("Ende k651.")
