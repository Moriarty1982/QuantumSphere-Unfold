# k650 (H420): Was lebt im vierten Bereich R4 = span{n3, n3 e8}? T1-T4 gemaess Vorab_H420.md (OHNE Urteil).
# Aufruf aus diesem Ordner: python3 k650_vierter_bereich_h420.py > k650_out.txt
# Definitionen (Wandprodukt mul, u, Gm, Lm, Rm, e[], cases, NONCOL, LINES) aus k648 / k512 kopiert.
import os, itertools, io, contextlib, importlib.util
import numpy as np
np.set_printoptions(linewidth=200, suppress=True)
HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.abspath(os.path.join(HERE, "..", ".."))

def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
def basis(i): v = np.zeros(16); v[i] = 1.0; return v
TT = np.array([[mul_rek(basis(i), basis(j)) for j in range(16)] for i in range(16)])
def mul(x, y): return np.tensordot(x, TT, 1).T @ y
E8 = basis(8); e = [basis(i) for i in range(16)]
def u(th, q): return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])
Lm = np.array([mul(E8, basis(i)) for i in range(16)]).T; Rm = np.array([mul(basis(i), E8) for i in range(16)]).T
Gm = -0.5 * Lm - Rm
def com(a, b): return mul(a, b) - mul(b, a)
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
deg = np.degrees
print(f"Kontrolle: Faelle (N) {len(NCASES)}, (G) {len(GCASES)}, Geraden {len(LINES)}, phi = {PHI}, e8*e8 = {mul(E8,E8)[0]:+.0f}")

def n3_of(t):
    """vierte Richtung: (N): n3 = (n0 n1) n2 (Basisvektor mit Vorzeichen); (G): n3 = (n0 n1) n2 = +-1 (kein R4)."""
    return mul(mul(t[0], t[1]), t[2])
def comp_dirs(t):
    ks = {idx(q)[0] for q in t}; return sorted(set(range(1, 8)) - ks)
n3t = n3_of(tN); print(f"(N) e1,e2,e4: n3 = (e1 e2) e4 = {idx(n3t)[1]:+d} e{idx(n3t)[0]};  n3*e8 = {mul(n3t,E8)[:].nonzero()[0]} Komp {mul(n3t,E8)[mul(n3t,E8).nonzero()[0]]}; (0,n3)-Basisvektor = e{idx(n3t)[0]+8}")
# Basis von R4: b1 = (n3,0), b2 = (0,n3); n3*e8 = ?
def R4basis(n3):
    b1 = np.concatenate([n3[:8], np.zeros(8)]); b2 = np.concatenate([np.zeros(8), n3[:8]])
    return b1, b2
b1, b2 = R4basis(n3t)
print(f"  Pruefung mul(n3, e8) = b2: {np.linalg.norm(mul(b1, E8) - b2):.1e}  (n3 e8 = (0,n3))")
def zproj(w, n3):
    b1, b2 = R4basis(n3); return complex(w @ b1, w @ b2)
def rest(w, n3):
    b1, b2 = R4basis(n3); return float(np.linalg.norm(w - (w @ b1) * b1 - (w @ b2) * b2))

# --- Woerter
def words(U):
    """alle Woerter Laenge 2 und 3 ueber {U0,U1,U2,e8}; jede Klammerung. Schluessel -> Vektor"""
    al = {"U0": U[0], "U1": U[1], "U2": U[2], "E": E8}
    out = {}
    for a, b in itertools.product(al, repeat=2): out[f"({a}{b})"] = mul(al[a], al[b])
    for a, b, c in itertools.product(al, repeat=3):
        out[f"(({a}{b}){c})"] = mul(mul(al[a], al[b]), al[c]); out[f"({a}({b}{c}))"] = mul(al[a], mul(al[b], al[c]))
    # Assoziator-Klassen (je Tripel aus U0,U1,U2,E)
    for a, b, c in itertools.product(al, repeat=3):
        out[f"A[{a},{b},{c}]"] = mul(mul(al[a], al[b]), al[c]) - mul(al[a], mul(al[b], al[c]))
    return out
def uses(key): return sum(key.count(s) for s in ("U0", "U1", "U2"))
DELTAS = [("pi/12", D), ("pi/12-phi", D - PHI), ("0", 0.0), ("pi/6", np.pi / 6), ("pi/4", np.pi / 4)]
GRID = [np.radians(x) for x in (3, 7, 12, 17, 22, 28, 35, 41)]   # Fit-Gitter in delta

print("\n" + "=" * 100 + "\nT1  Inhalt von R4 (Lage (N), kanonischer Fall e1,e2,e4, n3 = (e1 e2) e4)\n" + "=" * 100)
W0 = words(fields_from(D, tN))
inR4 = {}
for key in W0:
    zs = {}
    for dn, dl in DELTAS:
        w = words(fields_from(dl, tN))[key]; zs[dn] = (zproj(w, n3t), rest(w, n3t), float(np.linalg.norm(w)))
    if max(abs(z[0]) for z in zs.values()) > 1e-9: inR4[key] = zs
print(f"  Woerter (Laenge 2/3 ueber U0,U1,U2,E=e8 und Assoziatoren): {len(W0)}; mit Anteil in R4 (bei irgendeinem delta): {len(inR4)}")
print("  Aufschluesselung nach Anzahl der U und Typ:")
from collections import Counter
cnt = Counter((uses(k), 'A' if k.startswith('A') else 'W') for k in inR4); print("   ", dict(cnt))
def fit_phase(key):
    ph = []
    for d in GRID:
        z = zproj(words(fields_from(d, tN))[key], n3t); ph.append((np.angle(z), abs(z)))
    return ph
def pfit(key):
    ph = fit_phase(key)
    if min(a for _, a in ph) < 1e-9: return None
    p = np.unwrap([x for x, _ in ph]); A = np.vstack([np.ones(len(GRID)), GRID]).T
    sol, res, *_ = np.linalg.lstsq(A, p, rcond=None); r = float(np.max(np.abs(A @ sol - p)))
    return deg(sol[0]), deg(sol[1]) , r, ph
print("  Liste (nur Woerter mit R4-Anteil; |z| und Phase deg bei pi/12, pi/12-phi; Fit Phase = a + b*delta (b dimensionslos); Rest ausser R4 bei pi/12):")
seen = set()
for key, zs in inR4.items():
    z, rs, nw = zs["pi/12"]
    f = pfit(key)
    fs_ = f"a = {f[0]:8.3f} deg, b = {f[1]/deg(1):+.4f}, Fitrest {f[2]:.1e} rad" if f else "Betrag(delta) hat Nullstellen im Gitter: kein Phasenfit"
    print(f"   {key:28s} U-Grad {uses(key)}  |z|(pi/12) = {abs(z):.5f}  phase = {deg(np.angle(z)):9.4f}  |z|(pi/12-phi) = {abs(zs['pi/12-phi'][0]):.5f} phase = {deg(np.angle(zs['pi/12-phi'][0])):9.4f}  |w| = {nw:.4f} Rest = {rs:.4f} | {fs_}")

print("\n  Kontrolle R4-Woerter mit Kern-Einheit: Woerter mit E (Grad <= 2 in U) haben R4-Anteil: " + str(sorted(k for k in inR4 if 'E' in k)) + "  (leer = keine)")
print("  Woerter Grad 2 (nur U): R4-Anteil: " + str(sorted(k for k in inR4 if uses(k) == 2 and not k.startswith('A'))) + " (leer = keine)")

print("\n  T1 ueber alle 1344 (N)-Faelle: Phasenregel je Wortklasse (n3 = (n0 n1) n2 mit Vorzeichen); Phase = a - delta?")
def sweep(cs, dls, keyfilter=None):
    """pro Fall: n3 und Woerterphasen bei den deltas"""
    res = []
    for t in cs:
        n3 = n3_of(t)
        row = {}
        for dl in dls:
            W = words(fields_from(dl, t))
            for k, w in W.items():
                z = zproj(w, n3); row.setdefault(k, []).append((z, rest(w, n3)))
        res.append(row)
    return res
DLS = [0.0, D, D - PHI, np.pi / 6, np.pi / 4]
RN = sweep(NCASES, DLS)
keysR4 = sorted(inR4)
allkeys = list(RN[0].keys())
nonzero_keys = sorted({k for r in RN for k in allkeys if any(abs(z) > 1e-9 for z, _ in r[k])})
print(f"  Woerter mit R4-Anteil ueber alle (N)-Faelle: {len(nonzero_keys)}; davon nicht in kanonischem Fall: {sorted(set(nonzero_keys)-set(keysR4))[:10]}")
rest_max = max(rr for r in RN for k in nonzero_keys for _, rr in r[k])
print(f"  max. Rest ausserhalb R4 bei diesen Woertern (Betrag |w|=1, Wort ganz in R4?): {rest_max:.2e}")
print("  je Klasse: Betrag |z| (Menge), a = Phase(delta=0) (Menge ueber Faelle, deg), Phase(delta)-a = -delta in allen Faellen?")
for k in nonzero_keys:
    mags = sorted({round(abs(r[k][i][0]), 6) for r in RN for i in range(len(DLS))})
    a0 = Counter(round(deg(np.angle(r[k][0][0])) % 360, 4) % 360 for r in RN)
    ok = all(abs(((np.angle(r[k][i][0]) - np.angle(r[k][0][0]) + DLS[i] + np.pi) % (2 * np.pi)) - np.pi) < 1e-8 for r in RN for i in range(len(DLS)))
    print(f"   {k:28s} |z| in {mags}  a(0) in {dict(sorted(a0.items()))}  Phase = a - delta in allen Faellen: {ok}")
# Phasen am Baum
print("  Fallunabhaengigkeit der Phasen: fuer jede Klasse Zahl verschiedener a-Werte (mod 360):")
print("   " + "; ".join(f"{k}:{len({round(deg(np.angle(r[k][0][0])) % 360, 4) % 360 for r in RN})}" for k in nonzero_keys))
# Assoziator A[U0,U1,U2] gesondert: a(0) in Abh. von n-Vorzeichen/Permutation
print("  A[U0,U1,U2]: a(0) nach Permutation der Richtungen (Vorzeichen der n_k gemittelt):")
perm_a = {}
for t, r in zip(NCASES, RN):
    ks = tuple(idx(q)[0] for q in t); sg = tuple(idx(q)[1] for q in t)
    perm_a.setdefault(ks, set()).add((round(deg(np.angle(r['A[U0,U1,U2]'][0][0])) % 360, 4) % 360))
cA = Counter(frozenset(v) for v in perm_a.values()); print("   verschiedene a-Mengen ueber Tripel-Ordnungen:", {tuple(sorted(k)): v for k, v in cA.items()})
sgn_dep = Counter()
for t, r in zip(NCASES, RN):
    sg = tuple(idx(q)[1] for q in t); sgn_dep[(sg[0]*sg[1]*sg[2], round(deg(np.angle(r['A[U0,U1,U2]'][0][0])) % 360, 3))] += 1
print("   (Produkt der Vorzeichen, a(0) deg) -> Anzahl:", dict(sorted(sgn_dep.items())))
# nach Orientierung der Ordnung (n0 n1) n2 = +n3 Basisvektor: aus Tripel-Zyklus
orient = Counter()
for t, r in zip(NCASES, RN):
    ks = tuple(idx(q)[0] for q in t); n3v = n3_of(t); orient[(idx(n3v)[1] * 0, round(deg(np.angle(r['A[U0,U1,U2]'][0][0])) % 360, 3))] += 1
print("   a(0) ueber alle 1344 (N)-Faelle:", dict(sorted(orient.items())))

# Kontrolle (G) mit Komplement-Richtung m
print("\n  Kontrolle (G): drei Felder auf einer Geraden, R4_G = span{m, m e8} mit m = Komplement-Richtung (4 Richtungen x 2 Vorzeichen)")
cG = Counter(); maxz = 0; maxA = 0; maxAfull = 0
for t in GCASES:
    for m in comp_dirs(t):
        for sm in (1, -1):
            nm = sm * e[m]
            for dl in (D, D - PHI):
                W = words(fields_from(dl, t))
                for k, w in W.items():
                    if uses(k) == 3 and k.startswith('A'):
                        maxA = max(maxA, abs(zproj(w, nm))); maxAfull = max(maxAfull, np.linalg.norm(w))
                    elif uses(k) >= 2 and ('E' not in k): maxz = max(maxz, abs(zproj(w, nm)))
print(f"   max |Anteil in R4_G| ueber alle (G)-Faelle, m, beide Vorzeichen, delta in {{pi/12, pi/12-phi}}: Woerter Grad>=2 ohne E: {maxz:.2e}; Assoziatoren: {maxA:.2e}; max |A| (voll): {maxAfull:.2e}")

print("\n" + "=" * 100 + "\nT2  Ladung und Uhr (G-Fluss, D_theta-Fluss, Q^L_e8, Q^R_e8 aus H407/op3_family_su2_right_action)\n" + "=" * 100)
from scipy.linalg import expm
def zf(w, n3): return zproj(w, n3)
U0N = fields_from(D, tN); Acan = mul(mul(U0N[0], U0N[1]), U0N[2]) - mul(U0N[0], mul(U0N[1], U0N[2]))
b1, b2 = R4basis(n3t)
Bm = np.vstack([b1, b2]).T
Gblk = Bm.T @ Gm @ Bm
print(f"  G auf R4 (Basis b1 = (n3,0), b2 = (0,n3)) 2x2: {Gblk.tolist()}  Leck aus R4 heraus |G b - P G b| = {max(np.linalg.norm(Gm@b - Bm@(Bm.T@Gm@b)) for b in (b1,b2)):.1e}")
Jm = np.zeros((16, 16)); 
# D_theta-Generator: d/dtheta u(theta, n) = J u, J: (n,0) -> (0,n), (0,n) -> -(n,0) (Multiplikation von rechts mit e8 auf n-Teil, n in Im O)
for k in range(3):
    th = 2 * np.pi * k / 3 - D; uk = U0N[k]; du = np.concatenate([-np.sin(th) * tN[k][:8], np.cos(th) * tN[k][:8]])
    Gu = Gm @ uk
    # G u = c * du ?
    c = float(Gu @ du / (du @ du)); print(f"  U_{k} (n_{k} = e{idx(tN[k])[0]}): G U = c dU/dtheta mit c = {c:+.6f}, Rest {np.linalg.norm(Gu - c*du):.1e}")
dA = np.concatenate([-np.sin(np.angle(complex(1,0))) * 0 * b1, 0 * b1])
Gb1 = Gm @ b1; Gb2 = Gm @ b2
print(f"  G b1 = {float(Gb1@b2):+.4f} b2, G b2 = {float(Gb2@b1):+.4f} b1  (D_theta-Rotation b1 -> b2: Frequenz c = {float(Gb1@b2):+.4f} je Einheit theta)")
print(f"  Kern: G e0 = {float(Gm@e[0]@e[8]):+.4f} e8, G e8 = {float(Gm@e[8]@e[0]):+.4f} e0  (Kernfrequenz)")
for t_ in (0.3, 1.0):
    Ak = expm(t_ * Gm) @ Acan; z0 = zproj(Acan, n3t); z1 = zproj(Ak, n3t)
    zu = [zproj(expm(t_ * Gm) @ U0N[k], n3t) for k in range(1)]
    ang_U = [np.arctan2(*( (expm(t_*Gm)@U0N[k])[[8+idx(tN[k])[0]-0, idx(tN[k])[0]]] )) for k in range(3)]
    print(f"  exp({t_} G) A: R4-Phase vorher {deg(np.angle(z0)):.4f}, nachher {deg(np.angle(z1)):.4f}, Differenz {deg(np.angle(z1/z0)):+.4f} deg ({deg(t_*Gblk[1,0]):+.4f} erwartet); |A| {abs(z0):.4f} -> {abs(z1):.4f}")
    for k in range(3):
        nk = tN[k]; ik = idx(nk)[0]; v0 = np.array([U0N[k][ik], U0N[k][ik+8]]) * idx(nk)[1]; v1 = np.array([(expm(t_*Gm)@U0N[k])[ik], (expm(t_*Gm)@U0N[k])[ik+8]]) * idx(nk)[1]
        print(f"     U_{k}: Phase (cos,sin) {deg(np.arctan2(v0[1], v0[0])):.4f} -> {deg(np.arctan2(v1[1], v1[0])):.4f}, Differenz {deg(np.angle(complex(*v1)/complex(*v0))):+.4f} deg")
# Eigenmode: A, G A, G^2 A
GA = Gm @ Acan; G2A = Gm @ GA
print(f"  A in R4 (Rest {rest(Acan, n3t):.1e}); G A in R4 (Rest {rest(GA, n3t):.1e}); G^2 A = {float(G2A@Acan/(Acan@Acan)):+.6f} A (Rest {np.linalg.norm(G2A - (G2A@Acan/(Acan@Acan))*Acan):.1e}) => A Eigenmode von G^2 mit -(1/4), wie U_k: G^2 U_k = " + ", ".join(f"{float((Gm@Gm@U0N[k])@U0N[k]):+.4f}" for k in range(3)))
print("  Die Wirkung von G ist auf jeder Ebene {n, n e8}, n in Im O, dieselbe (Frequenz 1/2), unabhaengig von n; A und die U_k laufen gleich schnell.")

# Ladung
with contextlib.redirect_stdout(io.StringIO()):
    _spec = importlib.util.spec_from_file_location("fs", os.path.join(RES, "op3_family_su2_right_action_2026_11_14.py"))
    fs = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(fs)
    PSI, SU3, P0, Pc, P3, P3b, Qstar_fs = fs.setup()
I16 = np.eye(16)
def Lop(x): return np.array([mul(x, basis(i)) for i in range(16)]).T
def Rop(x): return np.array([mul(basis(i), x) for i in range(16)]).T
def QL(uu): return P0 @ (0.5 * I16 - 0.5j * Lop(uu)) @ P0 + (2 / 3) * P3 + (1 / 3) * P3b
def QR(uu): return P0 @ (0.5 * I16 - 0.5j * Rop(uu)) @ P0 + (2 / 3) * P3 + (1 / 3) * P3b
QLs, QRs = QL(e[8]), QL(e[8]) * 0 + QR(e[8])
print(f"  Kontrolle Q^L_e8 = Q_* aus fs.setup(): {np.linalg.norm(QLs - Qstar_fs):.1e};  |[Q^L_e8, G]| = {np.linalg.norm(QLs@Gm-Gm@QLs):.1e}, |[Q^R_e8, G]| = {np.linalg.norm(QRs@Gm-Gm@QRs):.1e}")
def sectors(Q):
    w, V = np.linalg.eigh((Q + Q.conj().T) / 2); out = {}
    for q in sorted({round(x, 6) for x in w}):
        Vq = V[:, np.abs(w - q) < 1e-6]; out[q] = Vq @ Vq.conj().T
    return out
def sw(v, SEC):  # Gewichte eines (komplexen) Vektors auf den Sektoren
    v = np.asarray(v, complex); return {q: float(np.real(v.conj() @ P @ v) / np.real(v.conj() @ v)) for q, P in SEC.items() if np.real(v.conj() @ P @ v) / np.real(v.conj() @ v) > 1e-9}
def fmt(d): return "; ".join(f"q={q:.4f}: {x:.4f}" for q, x in d.items())
SEC = {"Q^L_e8": sectors(QLs), "Q^R_e8": sectors(QRs)}
print("  Sektor-Gewichte (q) von b1, b2 fuer jede der 7 Richtungen n3 = e_m und des Assoziators A (komplexe Linie, normiert), Ladungen Q^L_e8 und Q^R_e8:")
for nm, S in SEC.items():
    print(f"   {nm}:")
    for mm in range(1, 8):
        bb1, bb2 = R4basis(e[mm])
        print(f"     n3 = e{mm}: b1 {fmt(sw(bb1, S))}  | b2 {fmt(sw(bb2, S))}  | b1+i b2 {fmt(sw(bb1+1j*bb2, S))}  | b1-i b2 {fmt(sw(bb1-1j*bb2, S))}")
    print(f"     A (kanon. Fall, n3=e7): {fmt(sw(Acan, S))}")
    for k in range(3):
        print(f"     U_{k} (n = e{idx(tN[k])[0]}, delta = pi/12): {fmt(sw(U0N[k], S))}")
# alle 1344 Faelle: Sektorgewicht von A: verschiedene Muster
for nm, S in SEC.items():
    pats = Counter()
    for t in NCASES:
        U0 = fields_from(D, t); A_ = mul(mul(U0[0], U0[1]), U0[2]) - mul(U0[0], mul(U0[1], U0[2]))
        pats[tuple(sorted((round(q, 3), round(x, 3)) for q, x in sw(A_, S).items()))] += 1
    print(f"  {nm}: Sektormuster von A ueber 1344 (N)-Faelle (Muster -> Anzahl): " + str(dict(pats)))

print("\n" + "=" * 100 + "\nT3  Bedingungen (c1)-(c5) fuer A(delta) = (U0U1)U2 - U0(U1U2) in R4\n" + "=" * 100)
from scipy.optimize import brentq
def assoc(dl, t):
    U = fields_from(dl, t); return mul(mul(U[0], U[1]), U[2]) - mul(U[0], mul(U[1], U[2])), U
def currents_sum(U):
    return sum(0.5 * com(U[a], U[b]) for a in range(3) for b in range(a + 1, 3))
STEP = np.radians(0.01); GR = np.arange(0, 2 * np.pi + STEP / 2, STEP)
def scan(t, n3):
    rows = []
    for dl in GR:
        A, U = assoc(dl, t); z = zproj(A, n3)
        rows.append((abs(z) ** 2, rest(A, n3), float(np.angle(z)), float(A @ sum(U)), float(A @ currents_sum(U)), float(np.linalg.norm(A))))
    return np.array(rows)
S = scan(tN, n3t)
print(f"  Gitter delta = 0 .. 360 deg, Schritt 0.01 deg ({len(GR)} Punkte), kanonischer (N)-Fall e1,e2,e4, n3 = e7")
print(f"  |A|^2 in R4: min {S[:,0].min():.12f} max {S[:,0].max():.12f}; |A|^2 gesamt: min {(S[:,5]**2).min():.12f} max {(S[:,5]**2).max():.12f}; Rest ausserhalb R4: max {S[:,1].max():.1e}")
print(f"  <A, Summenfeld>: max |.| {np.abs(S[:,3]).max():.1e};  <A, Summenstrom (Sum_a<b 1/2[U_a,U_b])>: max |.| {np.abs(S[:,4]).max():.1e}")
psi = np.unwrap(S[:, 2]); b_, a_ = np.polyfit(GR, psi, 1); print(f"  Phase psi(delta) von A in R4: Fit psi = {deg(a_):.6f} deg + ({b_:.6f}) * delta, max Abweichung {deg(np.abs(a_ + b_ * GR - psi)).max():.1e} deg")
print("  (c1) Phase in R4 = Kernwinkel psi eines Kernzustands cos psi 1 + sin psi e8 (psi frei): A = n3 (cos psi + sin psi e8) mit psi = -60 deg - delta;")
print(f"       Bedingung 'A in R4' erfuellt fuer alle delta (Rest max {S[:,1].max():.1e}) in jeder der 1344 (N)-Faelle (T1). psi(pi/12) = {deg(np.angle(zproj(assoc(D,tN)[0], n3t))):.4f} deg, psi(pi/12-phi) = {deg(np.angle(zproj(assoc(D-PHI,tN)[0], n3t))):.4f} deg, psi(0) = {deg(np.angle(zproj(assoc(0.0,tN)[0], n3t))):.4f}")
print("       Kernwinkel von A als Kernzustand ist mod 180 (A ~ -A) bzw. mod 360; kein delta ausgezeichnet, solange psi frei ist (c1 ist fuer alle delta wahr, d.h. keine Bedingung an delta).")
def roots(f):
    out = []
    v = np.array([f(x) for x in GR])
    for i in range(len(GR) - 1):
        if v[i] == 0: out.append(GR[i])
        elif v[i] * v[i+1] < 0:
            out.append(brentq(f, GR[i], GR[i+1], xtol=1e-14))
    return out
def phase_at(dl): A, _ = assoc(dl, tN); return float(np.angle(zproj(A, n3t)))
def wrap(x): return (x + np.pi) % (2 * np.pi) - np.pi
print("  (c2) |A|^2 extremal in delta: d|A|^2/ddelta = 0 fuer alle delta (|A|^2 = %.12f konstant, Schwankung %.1e): Bedingung leer/immer wahr, kein delta ausgezeichnet" % (S[:,5].mean()**2, S[:,0].max()-S[:,0].min()))
print("  (c3) A orthogonal Summenfeld und Summenstrom: fuer alle delta wahr (n3 steht senkrecht auf n_k, n_a n_b): keine Bedingung an delta")
r4 = roots(lambda x: np.sin(phase_at(x)))
print("  (c4) A reell (Phase 0 oder pi): sin(psi) = 0 bei delta [deg] = " + ", ".join(f"{deg(x):.6f}" for x in r4))
r5 = roots(lambda x: wrap(phase_at(x) - np.pi / 4))
print("  (c5) Phase von A = 45 deg: bei delta [deg] = " + ", ".join(f"{deg(x):.6f}" for x in r5) + "  (mod 360; fuer -A zusaetzlich +180)")
r5b = roots(lambda x: wrap(phase_at(x) - np.pi / 4 - np.pi))
print("       mit Phase -135 deg (= 45 deg fuer -A): delta = " + ", ".join(f"{deg(x):.6f}" for x in r5b))
print(f"       delta = pi/12 = 15 deg gibt psi = {deg(phase_at(D)):.4f} deg (45 deg bei 15 deg erreicht ein Einzel-Wort ((U1U0)U2): 60 - delta, nicht A)")
print(f"       Einzelwoerter mit Phase a - delta = 45 deg bei delta = 15 deg: a = 60 deg: ((U1U0)U2), (U2(U0U1)), A[U1,U2,U0] (a(0) = 60 deg)")
# welche delta liefern Phase von A = +-(3 delta)? Vergleich mit Kernphase 3 delta (G) bzw 6 delta (N)
print("  Vergleich Kernphasen (H295 T5): 3 delta = 45 deg bei delta = 15 deg; psi_A = -60 - delta = 3 delta (mod 360) bei delta = " + ", ".join(f"{deg(x):.4f}" for x in roots(lambda x: wrap(phase_at(x) - 3 * x))[:6]))
print("                                  psi_A = 6 delta (mod 360) bei delta = " + ", ".join(f"{deg(x):.4f}" for x in roots(lambda x: wrap(phase_at(x) - 6 * x))[:8]))
print("                                  psi_A = -3 delta bei delta = " + ", ".join(f"{deg(x):.4f}" for x in roots(lambda x: wrap(phase_at(x) + 3 * x))[:8]))
# alle (N)-Faelle: Bedingungen c3 an 5 deltas
mx3 = 0
for t in NCASES:
    for dl in (D, D - PHI, 0.3, 1.1):
        A, U = assoc(dl, t); mx3 = max(mx3, abs(A @ sum(U)), abs(A @ currents_sum(U)))
print(f"  (c3) ueber alle 1344 (N)-Faelle, 4 delta: max |<A,Summenfeld>|, |<A,Summenstrom>| = {mx3:.1e}")
# G
print("\n  Lage (G): R4_G = span{m, m e8} (Komplement m); A != 0, aber nicht in R4_G")
tAG = []
for t in GCASES:
    A, U = assoc(D, t); tAG.append(np.linalg.norm(A))
print(f"   |A|(pi/12) ueber (G)-Faelle: min {min(tAG):.6f}, max {max(tAG):.6f}")
A, U = assoc(D, tG); big = [(i, round(float(A[i]), 4)) for i in np.nonzero(np.abs(A) > 1e-9)[0]]
print(f"   (G) e1,e2,s e_k12 bei pi/12: Komponenten von A: {big};  Richtung-Indizes der U: {[idx(q)[0] for q in tG]}; Komplement m = {comp_dirs(tG)}")
print("   Hier liegt A im Kern/Strom-Bereich bzw. auf den Feldrichtungen, nicht in R4_G (T1-Kontrolle: Anteil 0 fuer alle m, beide Vorzeichen, beide delta)")

# Fundstellen
print("\n  Fundstellen im Bestand (git grep; siehe Skriptende, hier nur Aufruf, Ausgabe unten)")
import subprocess
ROOT = os.path.abspath(os.path.join(RES, "..", ".."))
def gg(pat, paths, n=10):
    try:
        r = subprocess.run(["git", "-C", ROOT, "grep", "-n", "-I", "-i", "-E", pat, "--"] + paths, capture_output=True, text=True).stdout.splitlines()
    except Exception as ex: return [str(ex)]
    return [l[:230] for l in r[:n]] + ([f"   ... ({len(r)} Treffer insgesamt)"] if len(r) > n else [])
PATHS = ["sources/research/parts/*.tex", "notes/research"]
for nm, pat in (("(c1) Kernwinkel", "Kernwinkel"), ("(c1)/(c4) Assoziator-Phase", "Assoziator.{0,40}Phase|Phase.{0,40}Assoziator"), ("(c3) Summenfeld", "Summenfeld"), ("(c4) reell (S8, Phase 0/pi)", "reell.{0,40}S8|S8.{0,40}reell"), ("(c5) 45 Grad Kern", "Kernwinkel.{0,20}45|45.{0,20}Kernwinkel"), ("(c2) Assoziator Betrag extremal", "Assoziator.{0,40}(extremal|Betrag|konstant)")):
    print(f"  {nm}:")
    for l in gg(pat, PATHS): print("     " + l)

print("\n" + "=" * 100 + "\nT4  Gewicht |A|^2 (Maß, Bericht): Lage x Vorzeichen delta x delta = pi/12 -+ phi\n" + "=" * 100)
tab = {}
def wgt(cs, dl):
    v = []
    for t in cs:
        A, _ = assoc(dl, t); v.append(float(A @ A))
    return v
for lage, cs in (("N (1344 Faelle)", NCASES), ("G (336 Faelle)", GCASES)):
    for sgn in (+1, -1):
        for dn, dl in (("pi/12 - phi", D - PHI), ("pi/12 + phi", D + PHI), ("pi/12", D)):
            v = wgt(cs, sgn * dl); tab[(lage, sgn, dn)] = (min(v), max(v), sorted({round(x, 9) for x in v}))
print("  Lage | Vorz. delta | delta | min |A|^2 | max |A|^2 | verschiedene Werte (gerundet 1e-9)")
for (lage, sgn, dn), (mn, mx, vals) in tab.items():
    print(f"  {lage:16s} | {'+' if sgn>0 else '-'} | {dn:12s} | {mn:.9f} | {mx:.9f} | {vals[:6]}{' ...' if len(vals)>6 else ''}")
ours = tab[("N (1344 Faelle)", +1, "pi/12 - phi")]
allm = {k: v for k, v in tab.items() if k[2] != "pi/12"}
print(f"  Unsere Welt (N, +, pi/12 - phi): |A|^2 = {ours[0]:.9f} (alle Faelle gleich: {ours[0]==ours[1] or abs(ours[0]-ours[1])<1e-9})")
mx_all = max(v[1] for v in allm.values()); mn_all = min(v[0] for v in allm.values())
print(f"  Groesster Wert in der Tabelle (ohne pi/12): {mx_all:.9f} bei " + ", ".join(f"{k[0].split()[0]},{'+' if k[1]>0 else '-'},{k[2]}" for k, v in allm.items() if abs(v[1]-mx_all) < 1e-9 ))
print(f"  Kleinster Wert in der Tabelle: {mn_all:.9f} bei " + ", ".join(f"{k[0].split()[0]},{'+' if k[1]>0 else '-'},{k[2]}" for k, v in allm.items() if abs(v[0]-mn_all) < 1e-9 ))
chkG = max(abs(float(assoc(dl, tG)[0] @ assoc(dl, tG)[0]) - (2 - 2 * np.cos(6 * dl))) for dl in np.linspace(0, 3, 61))
print(f"  Nachtrag (nach dem ersten Lauf): Lage (G), e1,e2,s e_k12: |A|^2 = 2 - 2 cos(6 delta) ueber 61 delta in [0,3]: max Abweichung {chkG:.1e}; A liegt auf e8 (Kern), nicht in R4_G; extremal bei delta = n*30 deg, |A|^2(pi/12) = 2")
print("Ende k650.")
