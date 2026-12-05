"""k676 (H446): Ist die Ebenen-Zuordnung hinter B2 dieselbe Wahl wie SA (Lage der Stroeme auf der Fano-Geraden)? T1-T5 gemaess Vorab_H446.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k676_strom_gerade_sa_h446.py > k676_out.txt
Wiederverwendet (exec der Definitionen ohne deren Ausgaben, Muster k667): k552 (com, CF, EDGES, NONCOL, LINES, cases), k661 (Modell, S8, Basis/B2, lage_of), k517 (u, N3, G3, mul, cross),
  k664 (fields_dc, sinZ, fam, SIN_BAS), k667 (rows_a, classify_hit, best_rest, Jcur). Die Pruefgleichung ist die von k510/k512 (Y_ab = 1/2 [U_a,U_b], [sY_e,sY_f] = lam c s (2G) Y_g).
Annahmen (die Vorab-Notiz legt sie nicht fest; jeweils die naheliegendste aus k667/k664):
  (A1) Geladene Kette (Im): U_k = u(2 pi (pos(k)+jI)/3 - dI, n_k), dI = +pi/12, Reihenfolge g, jI = 0 (Feldphasen-Etikett, wie k667). n_k = kanonisch (e1,e2,e4) (Lage (N)) bzw. alle 1344 (N)-Faelle.
  (A2) Strom J_k = [U_{k+1}, U_{k+2}] (Kopie k <-> Kante gegenueber, H263/H264), roh ohne Normierung; Richtung n'_k = n_{k+1} x n_{k+2}/|.|.
  (A3) Re-Feld auf der Strom-Geraden: V_k = u(2 pi (pos(k)+j)/3 - sRe*dc, n'_k), +G <=> sRe = +1 (Phasenvorzeichen wie k662/k664). T1/T2: Fluss-literal dc = delta_nu = pi/6 - x (kappa 2);
      T3/T4 zusaetzlich die Z01-Lesart dc = (pi/6 - x)/2 (kappa 1, k664). Positive Normierung lam >= 0 gemeinsam fuer k = 0,1,2 (wie k667).
  (A4) Pruefgleichung mit 2G (G = -1/2 L(e8) - R(e8)) wie k510/k512; sigma_lam = Vorzeichen sigma, fuer das lam > 0 (Rest ist fuer beide sigma gleich); 'loesbar' = Rest < 1e-9 und lam > 0.
      Stromebene (K-Relation H295): K_a K_b = p K_c + q (2G) K_c, erwartet p = l cos 6d, q = l sin 6d (l = +-1 Lage).
  (A5) Lage a(x): Kopien-Vektor c(x) - c(0) mit c01 <- Komponente von V_2 entlang n'_2, c12 <- V_0 entlang n'_0, c02 <- V_1 entlang n'_1 (Feldebene, 'F', wie die J_k selbst in k667 T3), oder die
      Kantenstroeme [V_a,V_b] entlang n'_a x n'_b ('S', Stromebene, wie k664). a = lage_of(...); Ziel Z01: a = -30 Grad - x/2. s_b-Fit wie k667 rows_a (sIm = +1, S8 c>0).
  (A6) S6 = +G in beiden Sektoren (Phasenvorzeichen delta > 0 bei Im und Re) und positive Frequenz (lam > 0 in der Pruefgleichung); keine weitere Setzung.
"""
import contextlib, io, itertools, math, os
from collections import Counter
import numpy as np
np.set_printoptions(linewidth=220, suppress=True, precision=6, legacy="1.25")
HERE = os.path.dirname(os.path.abspath(__file__)); base = os.path.join(HERE, "..")
def load(path, marker, start=None):
    s = open(path).read()
    if start is not None: s = s[s.index(start):]
    return s[:s.index(marker)] if marker else s
def run(src, name, path, ns=None):
    ns = ns if ns is not None else {}
    ns.update({"__name__": name, "__file__": path})
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(src, name, "exec"), ns)
    return ns
p52 = os.path.join(base, "delta_cp_vorzeichen_h325", "k552_test_h325.py"); src52 = open(p52).read()
n52 = run(src52[:src52.index('print("=== Teil A')], "k552defs", p52)
n52 = run(src52[src52.index("def com(a, b):"):src52.index('print(f"Lagen:')], "k552loes", p52, n52)
p61 = os.path.join(base, "b2_bahn_woerterbuch_h431", "k661_b2_bahn_h431.py")
n61 = run(load(p61, 'print("\\nEnde k661.")'), "k661defs", p61)
p17 = os.path.join(base, "bilder_zusammen_h300", "k517_test_h300.py")
n17 = run(open(p17).read().split("rng = np.random")[0], "k517defs", p17)
p64 = os.path.join(base, "chirale_kopplung_h434", "k664_chirale_kopplung_h434.py")
n64 = run(load(p64, 'print("=" * 128); print("H434'), "k664defs", p64)
LINES = n52["LINES"]; NONCOL = n52["NONCOL"]; cases = n52["cases"]
u = n61["u"]; N3 = n61["N3"]; mul = n61["mul"]; cross = n61["cross"]; DATA = n61["DATA"]; S8 = n61["S8"]; X = n61["X"]; SG, SD = n61["SG"], n61["SD"]
ev = n61["ev"]; aeff = n61["aeff"]; fits = n61["fits"]; line = n61["line"]; same_angles = n61["same_angles"]
lage_of = n61["lage_of"]; wrap = n61["wrap"]; BAS = n61["BAS"]; B2 = n61["B2"]
G3 = n17["G3"]; _eb = n17["e"]; basis = lambda i: _eb[i]; TT = n17["TT"]
sinZ = n64["sinZ"]; SIN_BAS = n64["SIN_BAS"]; fam = n64["fam"]
deg = np.degrees; rad = np.radians
D_IM = math.pi / 12; PI6 = math.pi / 6
sg2, sd2 = S8[-1]
nrm = np.linalg.norm
POS = {"g": {0: 0, 1: 1, 2: 2}, "g^-1": {0: 0, 2: 1, 1: 2}}
def z01(x): return -30.0 - deg(x) / 2
def dadx(f, x, h=1e-6): return (f(x + h) - f(x - h)) / (2 * h) / (180 / math.pi)
XGRID = sorted({round(float(v), 10) for v in list(np.linspace(0.030, 0.050, 9)) + [X, 0.04478, 0.0388, 0.0404]})
E8 = basis(8)
Lm = np.array([mul(E8, basis(i)) for i in range(16)]).T; Rm = np.array([mul(basis(i), E8) for i in range(16)]).T
Gm = -0.5 * Lm - Rm; G2 = 2 * Gm
def com(a, b): return mul(a, b) - mul(b, a)
EDG = [(0, 1), (1, 2), (0, 2)]
def jab(a, b): M = np.zeros((3, 3), complex); M[a, b] = 1j; M[b, a] = -1j; return M
Jm = [jab(*e) for e in EDG]; CFl = {}
for x_ in range(3):
    for y_ in range(3):
        if x_ == y_: continue
        Cm_ = Jm[x_] @ Jm[y_] - Jm[y_] @ Jm[x_]; coef = [np.real(np.trace((1j * Jm[g_]).conj().T @ Cm_)) / 2.0 for g_ in range(3)]
        assert np.allclose(sum(c * 1j * Jm[g_] for g_, c in enumerate(coef)), Cm_); CFl[(x_, y_)] = coef

def pg(U, I2=None):
    """Pruefgleichung (k510/k512): Rueckgabe (Rest, lam fuer sigma=+1). Rest gleich fuer sigma = -1 (lam -> -lam)."""
    I2 = G2 if I2 is None else I2
    Y = [0.5 * com(U[a], U[b]) for (a, b) in EDG]; Ls, Rs = [], []
    for (x_, y_), coef in CFl.items():
        Ls.append(com(Y[x_], Y[y_])); Rs.append(sum(c * (I2 @ Y[g_]) for g_, c in enumerate(coef)))
    Ls, Rs = np.array(Ls), np.array(Rs)
    if np.sum(Ls ** 2) < 1e-20 or np.sum(Rs ** 2) < 1e-20: return 1.0, 0.0
    lam = np.sum(Ls * Rs) / np.sum(Rs * Rs)
    return float(np.sqrt(np.sum((Ls - lam * Rs) ** 2) / np.sum(Ls ** 2))), float(lam)
def sig_of(U, I2=None):
    """(Rest, sigma_lam, loesend-Liste): sigma_lam = Vorzeichen sigma mit lam > 0."""
    r, lam = pg(U, I2); s = 1 if lam > 0 else -1
    return r, s, ([s] if (r < 1e-9 and abs(lam) > 1e-12) else [])
def fields(delta, trip, order="g", j=0): return [u(2 * math.pi * (POS[order][m] + j) / 3 - delta, trip[m]) for m in range(3)]
def nprime(trip):
    out = []
    for k in range(3):
        d = cross(trip[(k + 1) % 3], trip[(k + 2) % 3]); out.append(d / nrm(d))
    return out
def Jcur(U, rev=False, sh=0):
    out = []
    for k in range(3):
        a, b = U[(k + 1 + sh) % 3], U[(k + 2 + sh) % 3]
        if rev: a, b = b, a
        out.append(com(a, b))
    return out
def field_params(Y, d):
    c, s = Y[:8] @ d[:8], Y[8:] @ d[:8]
    return math.hypot(c, s), deg(math.atan2(s, c)), nrm(Y - np.concatenate([c * d[:8], s * d[:8]]))
def best_rest(Js, Vs):
    num = sum(J @ V for J, V in zip(Js, Vs)); den = sum(V @ V for V in Vs); lam = max(0.0, num / den) if den > 0 else 0.0
    res = [J - lam * V for J, V in zip(Js, Vs)]; nJ = sum(J @ J for J in Js)
    return lam, math.sqrt(sum(r @ r for r in res) / nJ)
def assoc(a, b, c): return float(nrm(mul(mul(a, b), c) - mul(a, mul(b, c))))
def Pmap(trip, npr):
    P8 = sum(np.outer(npr[k][:8], trip[k][:8]) for k in range(3)) + (np.eye(8) - sum(np.outer(trip[k][:8], trip[k][:8]) for k in range(3)))
    return np.block([[P8, np.zeros((8, 8))], [np.zeros((8, 8)), P8]])
def cv_F(V, npr): return np.array([V[2][:8] @ npr[2][:8], V[0][:8] @ npr[0][:8], V[1][:8] @ npr[1][:8]])
def cv_S(V, npr):
    out = []
    for (a, b) in EDG:
        Y = com(V[a], V[b]); d = cross(npr[a], npr[b])[:8]; out.append(0.5 * Y[:8] @ d / nrm(d))
    return np.array(out)
def Re_fields(x, trip, sRe, kap, order, j):
    dc = (PI6 - x) / (2.0 if kap == 1 else 1.0)
    return fields(sRe * dc, trip, order, j)
def lage_cfg(level, kap, sRe, order, j, npr, x):
    f = (lambda xx: lage_of(cv_F(Re_fields(xx, npr, sRe, kap, order, j), npr) - cv_F(Re_fields(0.0, npr, sRe, kap, order, j), npr))[0]) if level == "F" else \
        (lambda xx: lage_of(cv_S(Re_fields(xx, npr, sRe, kap, order, j), npr) - cv_S(Re_fields(0.0, npr, sRe, kap, order, j), npr))[0])
    return f
def classify_hit(f, xs=XGRID, tol_val=2e-6, tol_der=2e-5):
    vals = [wrap(f(x) - z01(x)) for x in xs]; ders = [dadx(f, x) + 0.5 for x in xs]
    return (max(abs(v) for v in vals) < tol_val and max(abs(d) for d in ders) < tol_der), max(abs(v) for v in vals), max(abs(d) for d in ders)
def rows_a(a, sIm=+1):
    sg_, sd_, cz = (SG, SD, +1) if sIm > 0 else (sg2, sd2, -1); out = []
    for sb in (+1, -1):
        F = ev(sb, aeff(a, sg_), sd_)
        if fits(F):
            sz = sinZ(F, cz); sa = same_angles(F, BAS)
            out.append((sb, ("Basis" if sz * SIN_BAS > 0 else "Partner") if sa else "passt(0,01)", F, sz))
    return out
def fmt_rows(rs):
    return "keins" if not rs else "; ".join(f"s_b {r[0]:+d}: {r[1]} (sin dCP {r[3]:+.5f}, Abw. {max(abs(r[2]['ang'][k] - DATA[k]) for k in ('s12','s13','s23')):.5f})" for r in rs)
def kdesc(k): return f"{k:+.4f}" if abs(k) > 1e-12 else "0"

tN = N3; tG = G3
npN = nprime(tN); npG = nprime(tG)
HDR = "=" * 124
print(HDR); print("H446 (k676)  Strom-Gerade und SA: T1-T5 gemaess Vorab_H446.md (ohne Urteil)"); print(HDR)
print("Annahmen: siehe Kopf der Skriptdatei; Kurzfassung: (A1) Im dI = +pi/12, g, jI = 0; (A2) J_k = [U_k+1, U_k+2]; (A3) Re-Feld u(2 pi (pos+j)/3 - sRe*dc, n'_k), +G <=> sRe = +1, dc = pi/6 - x (kappa 2) bzw. (pi/6 - x)/2 (kappa 1);")
print("   (A4) Pruefgleichung mit 2G, sigma_lam = sigma mit lam > 0; (A5) Lage aus Kopien-Vektor F (Feldebene) oder Kantenstroemen S (Stromebene), Ziel Z01; (A6) S6 = +G beider Sektoren und lam > 0.")
print(f"x = phi = {X:.10f} rad = {deg(X):.5f} Grad; Z01(phi) = {z01(X):.6f} Grad; S8: c>0 {S8[+1]}, c<0 {S8[-1]}; Kontrolle Basis passt {fits(BAS)}, B2 passt {fits(B2)}")
print(f"Kanonisch (N): n_k = (e1,e2,e4); n'_k = {[int(np.argmax(np.abs(v[:8]))) * int(np.sign(v[int(np.argmax(np.abs(v[:8])))])) for v in npN]} (Index mit Vorzeichen); Assoziator Kopien {assoc(*tN):.4f}, Stroeme {assoc(*[np.concatenate([v[:8], np.zeros(8)]) for v in npN]):.4f}")
print(f"Kanonisch (G): n_k = (e1,e2,s e_k12); n'_k Index/Vorzeichen {[int(np.argmax(np.abs(v[:8]))) * int(np.sign(v[int(np.argmax(np.abs(v[:8])))])) for v in npG]}, n_k Index/Vorzeichen {[int(np.argmax(np.abs(v[:8]))) * int(np.sign(v[int(np.argmax(np.abs(v[:8])))])) for v in tG]}; Assoziator Kopien {assoc(*tG):.4f}")
casesN = list(cases(NONCOL)); casesG = list(cases(LINES))
print(f"Faelle (N): {len(casesN)}, (G): {len(casesG)}")
print(f"Kontrolle Pruefgleichung (H293 T2, Erwartung (N) +1, (G) -1 bei +pi/12): (N) {sig_of(fields(D_IM, tN))[2]}, (G) {sig_of(fields(D_IM, tG))[2]}; bei -pi/12: (N) {sig_of(fields(-D_IM, tN))[2]}, (G) {sig_of(fields(-D_IM, tG))[2]}")
print(f"Kontrolle |L(e8) - 2G|_Richtungen max = {np.abs((Lm - G2)[np.ix_(list(range(1,8))+list(range(9,16)), list(range(1,8))+list(range(9,16)))]).max():.1e}")

# ======================================================================================================= T1
print("\n" + HDR + "\nT1  Aequivalenz: Re auf der Strom-Geraden n'_k mit +G (sRe = +1, delta_nu = pi/6) gegen die Stroeme J_k der geladenen Felder; Vergleich mit der H437-Paarung (n_k, -G)\n" + HDR)
U0 = fields(D_IM, tN); J0 = Jcur(U0); Jrev0 = Jcur(U0, rev=True)
print("(a) Kanonischer Fall: J_k auf n'_k (Betrag, Phase, Rest ausserhalb der Feldform):")
for k in range(3):
    A, ph, rest = field_params(J0[k], npN[k]); print(f"    k = {k}: A = {A:.6f}, Phase {ph:+9.4f} Grad, Rest {rest:.2e}")
print("(b) Re-Felder V'_k = u(2 pi (pos+j)/3 - sRe*pi/6, n'_k), Phase und Rest (ohne Etikett P, positive gemeinsame Normierung) gegen J_k = [U_k+1,U_k+2] und gegen J^rev_k = [U_k+2,U_k+1] = -J_k:")
print("   Reihenf. | sRe | j | Phasen V' [Grad]            | lam,Rest gegen J          | lam,Rest gegen J^rev      | Rest0")
zeroJ, zeroR = [], []
for order in ("g", "g^-1"):
    for sRe in (+1, -1):
        for j in range(3):
            V = fields(sRe * PI6, npN, order, j); ph = [round(field_params(V[k], npN[k])[1], 3) for k in range(3)]
            rJ = best_rest(J0, V); rR = best_rest(Jrev0, V)
            if rJ[1] < 1e-9 and rJ[0] > 1e-9: zeroJ.append((order, sRe, j))
            if rR[1] < 1e-9 and rR[0] > 1e-9: zeroR.append((order, sRe, j))
            print(f"   {order:6s}   | {sRe:+d}  | {j} | {str(ph):28s}| {rJ[0]:.4f}, {rJ[1]:.3e}      | {rR[0]:.4f}, {rR[1]:.3e}      | {'J' if rJ[1] < 1e-9 and rJ[0] > 1e-9 else ''}{'R' if rR[1] < 1e-9 and rR[0] > 1e-9 else ''}")
print(f"   Rest-0-Faelle gegen J (positive Normierung, ohne Etikett): {zeroJ}; gegen J^rev: {zeroR}")
print("(c) H437-Paarung: Re-Feld auf n_k mit -G (sRe = -1) gegen J_k mit Etikett P (orthogonal, P n_k = n'_k, kein Automorphismus):")
P0 = Pmap(tN, npN); VH = fields(-PI6, tN, "g", 0); rH = best_rest(J0, [P0 @ v for v in VH])
print(f"    lam {rH[0]:.4f}, Rest {rH[1]:.3e}; ohne P (roh): {best_rest(J0, VH)[1]:.4f}")
phVp = [field_params(fields(+PI6, npN)[k], npN[k])[1] for k in range(3)]; phVn = [field_params(VH[k], tN[k])[1] for k in range(3)]
print(f"    Phasen (n', +G, j 0): {np.round(phVp, 3).tolist()}; Phasen (n, -G, j 0): {np.round(phVn, 3).tolist()}; Differenz (n,-G) - (n',+G): {[round(wrap(a - b), 3) for a, b in zip(phVn, phVp)]}")
print("    Eine C-lineare Abbildung A mit A (n'_k, +G) = (n_k, -G): A = e^{i 60 Grad} P (zentrale Phase mal Richtungs-Etikett). Existiert P als Algebra-Automorphismus? Assoziator Kopien (n) = "
      f"{assoc(*tN):.3f} gegen Stroeme (n') = {assoc(*[np.concatenate([v[:8], np.zeros(8)]) for v in npN]):.3f} -> nein (Automorphismus erhaelt den Assoziator).")
print("    Pruefgleichung auf beiden Seiten (kanonisch), Rest / sigma_lam / loesend: ")
CONF = {"A: (n', +pi/12)": (npN, D_IM), "B: (n, -pi/12)": (tN, -D_IM), "C: (n', +pi/6) Re Fluss-literal +G": (npN, PI6), "D: (n, -pi/6) H437-Paarung": (tN, -PI6),
        "E: (n, +pi/12) Im-Baum": (tN, D_IM), "F: (n', +pi/6+pi/3) = (n', pi/2)": (npN, PI6 + math.pi / 3), "G: (n, -pi/6 + pi/3 = +pi/6)": (tN, PI6)}
for nm, (tr, dl) in CONF.items():
    r, s, sol = sig_of(fields(dl, tr)); print(f"      {nm:42s}: Rest {r:.6f} (|cos 6 delta| = {abs(math.cos(6 * dl)):.6f}), sigma_lam {s:+d}, loesend {sol}")

print("\n(d) Alle (N)-Faelle (1344): je Fall J_k (Im, dI = +pi/12, g, j 0), n'_k, Re auf n'_k, H437-Paarung mit Etikett P je Fall:")
cnt_form = Counter(); cnt_assoc = Counter(); cnt_zJ = Counter(); cnt_zR = Counter(); cnt_zH = Counter(); cnt_zHr = Counter(); cnt_phd = Counter(); cnt_cfg = {k: Counter() for k in CONF}
cnt_phJ = Counter(); cnt_noJ = 0
for trip in casesN:
    npr = nprime(trip); U = fields(D_IM, trip); J = Jcur(U); Jr = Jcur(U, rev=True)
    fp = [field_params(J[k], npr[k]) for k in range(3)]
    cnt_form[(round(max(f[2] for f in fp), 8) == 0, tuple(round(f[0], 6) for f in fp))] += 1
    cnt_phJ[tuple(round(f[1], 4) for f in fp)] += 1
    cnt_assoc[(round(assoc(*trip), 4), round(assoc(*[np.concatenate([v[:8], np.zeros(8)]) for v in npr]), 4))] += 1
    zj = []; zr = []
    for order in ("g", "g^-1"):
        for sRe in (+1, -1):
            for j in range(3):
                V = fields(sRe * PI6, npr, order, j); a = best_rest(J, V); b = best_rest(Jr, V)
                if a[1] < 1e-9 and a[0] > 1e-9: zj.append((order, sRe, j))
                if b[1] < 1e-9 and b[0] > 1e-9: zr.append((order, sRe, j))
    cnt_zJ[tuple(zj)] += 1; cnt_zR[tuple(zr)] += 1
    Pc = Pmap(trip, npr); zh = []; zhr = []
    for order in ("g", "g^-1"):
        for sRe in (+1, -1):
            for j in range(3):
                V = fields(sRe * PI6, trip, order, j); a = best_rest(J, [Pc @ v for v in V])
                if a[1] < 1e-9 and a[0] > 1e-9: zh.append((order, sRe, j))
    cnt_zH[tuple(zh)] += 1
    pv = [field_params(fields(PI6, npr)[k], npr[k])[1] for k in range(3)]; pn = [field_params(fields(-PI6, trip)[k], trip[k])[1] for k in range(3)]
    cnt_phd[tuple(sorted({round(wrap(a - b), 3) for a, b in zip(pn, pv)}))] += 1
    for nm, (trs, dl) in CONF.items():
        tr = npr if "n'" in nm.split(":")[1].split(",")[0] else trip
        r, s, sol = sig_of(fields(dl, tr)); cnt_cfg[nm][(round(r, 6), s, tuple(sol))] += 1
print(f"    Feldform der J_k (Rest = 0, Betraege): {dict(cnt_form)}")
print(f"    Phasen der J_k (Grad) ueber alle Faelle: {dict(cnt_phJ)}")
print(f"    (Assoziator Kopien, Assoziator n') je Fall: {dict(cnt_assoc)}  -> Automorphismus n_k -> n'_k existiert in keinem Fall, wenn die Kopien nicht assoziativ sind (2) und n' assoziativ (0).")
print(f"    Re auf n'_k gegen J_k ohne Etikett, Rest-0-Kombinationen (Reihenf., sRe, j) je Fall: {dict(cnt_zJ)}")
print(f"    Re auf n'_k gegen J^rev_k = [U_k+2, U_k+1], Rest-0-Kombinationen: {dict(cnt_zR)}")
print(f"    H437-Paarung (Re auf n_k, alle Reihenf./sRe/j) gegen J mit Etikett P je Fall, Rest-0-Kombinationen: {dict(cnt_zH)}")
print(f"    Phasendifferenz (n,-G, j0) - (n',+G, j0) ueber alle Faelle: {dict(cnt_phd)}")
print("    Pruefgleichung ueber alle 1344 Faelle, Verteilung (Rest, sigma_lam, loesend):")
for nm in CONF: print(f"      {nm:42s}: {dict(cnt_cfg[nm])}")

# ======================================================================================================= T2
print("\n" + HDR + "\nT2  Ebene: Pruefgleichung des Re-Sektors an Feld- und Stromebene, x = 0 und x != 0\n" + HDR)
print("Hinweis: bei Rest = 1 ist lam ~ 0 (z. B. x = 0), sigma_lam dort ohne Aussage.")
print("Feldebene: Re-Felder V'_k(x) = u(2 pi k/3 - sRe*(pi/6 - x), n'_k) als Generationsfelder in der Pruefgleichung (Y = 1/2 [V_a, V_b]); Erwartung Rest = |cos 6 delta_nu|, delta_nu = pi/6 - x.")
print("   x            | delta_nu [Grad] | |cos 6 dnu| | (n',+G): Rest   sigma_lam loesend | (n',-G): Rest   sigma_lam loesend | (n,+G): Rest   sigma_lam | (n,-G): Rest   sigma_lam")
for xx in [0.0] + XGRID:
    dnu = PI6 - xx; a = sig_of(fields(dnu, npN)); b = sig_of(fields(-dnu, npN)); c = sig_of(fields(dnu, tN)); d = sig_of(fields(-dnu, tN))
    print(f"   {xx:.8f} | {deg(dnu):9.5f}      | {abs(math.cos(6 * dnu)):.6f}   | {a[0]:.6f}  {a[1]:+d}  {a[2]}         | {b[0]:.6f}  {b[1]:+d}  {b[2]}         | {c[0]:.6f}  {c[1]:+d}   | {d[0]:.6f}  {d[1]:+d}")
print("Stromebene (K-Relation H295): K_a K_b = p K_c + q (2G) K_c (a,b,c zyklisch), erwartet p = l cos 6d, q = l sin 6d mit K = 1/2 [U_a, U_b] der Felder U(delta); hier Re-Felder V' als K (Phase 2 pi k/3 - phi_K):")
def Krel(K):
    out = []
    for (a, b, c) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
        P = mul(K[a], K[b]); A_ = np.array([K[c], G2 @ K[c]]).T; co, *_ = np.linalg.lstsq(A_, P, rcond=None); res = nrm(P - A_ @ co) / max(nrm(P), 1e-30)
        out.append((co[0], co[1], res))
    return out
def fmtK(rs): return "; ".join(f"(p {kdesc(p)}, q {kdesc(q)}, Rest {r:.1e})" for p, q, r in rs)
print("  Referenz Im-Baum (N), K_k = 1/2 J_k = 1/2 [U_k+1, U_k+2] (dI = pi/12): " + fmtK(Krel([0.5 * j_ for j_ in J0])))
trG0 = tG; UG0 = fields(D_IM, trG0); JG0 = Jcur(UG0)
print("  Referenz Im-Baum (G), K_k = 1/2 J_k: " + fmtK(Krel([0.5 * j_ for j_ in JG0])))
for lab, tr in (("n' (Strom-Gerade)", npN), ("n (N, kanonisch)", tN)):
    print(f"  Re-Felder auf {lab}:")
    for xx in [0.0, X, 0.030, 0.050]:
        for sRe in (+1, -1):
            dnu = PI6 - xx; K = fields(sRe * dnu, tr); phK = -sRe * dnu
            print(f"     x = {xx:.8f}, sRe {sRe:+d}: phi_K = {deg(phK):9.5f} Grad, cos/sin(3 phi_K) = ({math.cos(3 * phK):+.5f}, {math.sin(3 * phK):+.5f}); " + fmtK(Krel(K)))
print("  Setzung: Gilt die Pruefgleichung in beiden Sektoren (Feldebene fuer Im: 0 Rest bei pi/12; Re an der Feldebene bei pi/6: Rest 1), so ist sie fuer Re nur auf der Stromebene erfuellbar; die Tabelle zeigt, ob die K-Relation fuer die Re-Felder den Rest 0 hat (siehe Spalten p,q,Rest).")

# ======================================================================================================= T3 / T4
def lagen_tabelle(titel, npr, trip):
    print(f"\nLage a(x) und s_b-Fit, Re auf {titel}: n' = {[int(np.argmax(np.abs(v[:8]))) * int(np.sign(v[int(np.argmax(np.abs(v[:8])))])) for v in npr]} (Index mit Vorzeichen)")
    print("  Ebene | kap | sRe | Reihenf. | j | a(phi) [Grad] | a - Z01     | da/dx(phi) | max|a-Z01| Raster | Treffer | Familie              | s_b-Fit (sIm +1)")
    store = {}
    for level in ("F", "S"):
        for kap in (2, 1):
            for sRe in (+1, -1):
                for order in ("g", "g^-1"):
                    for j in range(3):
                        f = lage_cfg(level, kap, sRe, order, j, npr, X); a_ = f(X); hit, mv, md = classify_hit(f); d_ = dadx(f, X); rs = rows_a(a_, +1)
                        store[(level, kap, sRe, order, j)] = (a_, hit, rs)
                        print(f"  {level}     | {kap}   | {sRe:+d}  | {order:6s}   | {j} | {a_:+12.6f}  | {wrap(a_ - z01(X)):+11.6f} | {d_:+10.7f} | {mv:10.2e}        | {str(hit):5s}   | {str(fam(a_)):20s} | {fmt_rows(rs)}")
    return store
print("\n" + HDR + "\nT3  Gesamtkette: Im (N), +G, H430, S8; Re auf der Strom-Geraden n'_k mit +G. Lage a(x) gegen Z01 und s_b-Fit\n" + HDR)
print("Kontrolle (k667 T3): geladene Felder dI(x) = (pi/6 - x)/2, Kantenstroeme [U_a,U_b] entlang n_a x n_b: Lage j = 0 -> a(phi) = -31.1338072932 (Z01), da/dx = -1/2; reproduziert hier ueber J = Re-Felder (F, kap 2, sRe -1, g, j 0):")
fk = lage_cfg("F", 2, -1, "g", 0, npN, X); print(f"    a(phi) = {fk(X):+.10f}, da/dx = {dadx(fk, X):+.7f} (Z01 {z01(X):+.10f})")
ST3 = lagen_tabelle("der Strom-Geraden der kanonischen (N)-Kette", npN, tN)
print("  Zusammenfassung T3 (Treffer = Z01 exakt auf dem Raster und da/dx = -1/2):")
for key, (a_, hit, rs) in ST3.items():
    if hit: print(f"    Treffer: Ebene {key[0]}, kap {key[1]}, sRe {key[2]:+d}, {key[3]}, j {key[4]}: a = {a_:+.6f}; s_b: {fmt_rows(rs)}")
hits3 = [k for k, v in ST3.items() if v[1]]
print(f"    Anzahl Treffer: {len(hits3)}; davon mit +G (sRe +1): {[k for k in hits3 if k[2] == +1]}; mit -G: {[k for k in hits3 if k[2] == -1]}")
print(f"    +G-Zeilen mit nichtleerem s_b-Fit (exakt oder Toleranz 0,01): {[(k, [r[0] for r in v[2]]) for k, v in ST3.items() if k[2] == +1 and v[2]]}")
print(f"    -G-Zeilen mit nichtleerem s_b-Fit: {[(k, [(r[0], r[1]) for r in v[2]]) for k, v in ST3.items() if k[2] == -1 and v[2]]}")

print("\n" + HDR + "\nT4  Gegenstueck nicht-SA: Generationen in Lage (G): Stroeme auf derselben Geraden wie die Felder; Re auf dieser Geraden mit +G\n" + HDR)
ST4 = lagen_tabelle("der Geraden der (G)-Kette", npG, tG)
same = all(abs(wrap(ST4[k][0] - ST3[k][0])) < 1e-9 for k in ST3)
print(f"  Lage a(phi) (alle 48 Konfigurationen) (G) gegen (N): identisch auf 1e-9: {same}; Treffer (G): {[k for k, v in ST4.items() if v[1]]}")
print("  Alle (G)-Faelle (336): n'_k gegen n_k, Im-Strom, Re auf n'_k gegen J_k (Rest-0-Kombinationen), Pruefgleichung:")
cG = Counter(); cF = Counter(); cZ = Counter(); cS = Counter(); cZr = Counter(); cAs = Counter()
for trip in casesG:
    npr = nprime(trip); signs = tuple(int(round(float(npr[k][:8] @ trip[k][:8]))) for k in range(3)); cG[signs] += 1
    U = fields(D_IM, trip); J = Jcur(U); Jr = Jcur(U, rev=True); fp = [field_params(J[k], npr[k]) for k in range(3)]
    cF[(round(max(f[2] for f in fp), 8) == 0, tuple(round(f[0], 6) for f in fp), tuple(round(f[1], 3) for f in fp))] += 1
    cAs[(round(assoc(*trip), 4), round(assoc(*[np.concatenate([v[:8], np.zeros(8)]) for v in npr]), 4))] += 1
    zj = []; zr = []
    for order in ("g", "g^-1"):
        for sRe in (+1, -1):
            for j in range(3):
                V = fields(sRe * PI6, npr, order, j); a = best_rest(J, V); b = best_rest(Jr, V)
                if a[1] < 1e-9 and a[0] > 1e-9: zj.append((order, sRe, j))
                if b[1] < 1e-9 and b[0] > 1e-9: zr.append((order, sRe, j))
    cZ[tuple(zj)] += 1; cZr[tuple(zr)] += 1
    s_im = sig_of(fields(D_IM, trip)); s_re = sig_of(fields(PI6, npr)); s_re2 = sig_of(fields(D_IM, npr)); cS[((round(s_im[0], 6), s_im[1], tuple(s_im[2])), (round(s_re[0], 6), s_re[1]), (round(s_re2[0], 6), s_re2[1], tuple(s_re2[2])))] += 1
print(f"    n'_k . n_k Vorzeichen (s0,s1,s2): {dict(cG)}")
print(f"    Feldform der J_k (Rest 0?, Betraege, Phasen): {dict(cF)}")
print(f"    (Assoziator Kopien, n'): {dict(cAs)} (beide Tripel assoziativ: Felder und Stroeme liegen auf einer Geraden)")
print(f"    Re auf n'_k gegen J_k: {dict(cZ)}; gegen J^rev: {dict(cZr)}")
print(f"    Pruefgleichung Im (n'=n-Linie: Rest, sigma_lam, loesend bei +pi/12) | Re (n', +pi/6: Rest, sigma_lam) | Re (n', +pi/12): {dict(cS)}")
print("  s_b-Vergleich T3 gegen T4: Lage a(phi) und damit der s_b-Fit stimmen in allen 48 Konfigurationen ueberein (siehe 'identisch'); Unterschiede zwischen (N) und (G) zeigen sich nur in sigma (T1, T5).")

# ======================================================================================================= T5
print("\n" + HDR + "\nT5  Fallen\n" + HDR)
print("(a) S6: +G beider Sektoren, positive Frequenz. Konfiguration T3: Im (N) delta_I = +pi/12 (Phase 2 pi k/3 - delta, delta > 0 = +G), Re (n', sRe = +1, delta_nu = pi/6 - x > 0 = +G):")
for lab, U in (("Im (N), +pi/12", fields(D_IM, tN)), ("Re (n'), +pi/6 (x = 0)", fields(PI6, npN)), (f"Re (n'), +pi/6 - phi (x = phi)", fields(PI6 - X, npN)), ("Re (n'), +pi/12 (Referenz loesbarer Wert)", fields(D_IM, npN)),
               ("Re (n), +pi/12 (Referenz, falls Re auf n)", fields(D_IM, tN))):
    r, lam = pg(U); s = 1 if lam > 0 else -1
    print(f"    {lab:44s}: Rest {r:.6f}, lam(sigma +1) {lam:+.6f}, sigma_lam {s:+d}, loesend {sig_of(U)[2]}")
print("    Vorzeichenregel H293 T5(c): sigma * sign(delta) * eps * l = +1 mit eps = +1 (i := +2G), l = +1 (N) bzw. -1 (G): Im (N, +): sigma = +1; Re (n' = G-Linie, +): sigma = -1; Re (n' = G-Linie, -G, delta < 0): sigma = +1.")
for lab, U in (("Re (n'), -pi/12 (-G)", fields(-D_IM, npN)), ("Im (N), -pi/12 (-G, Spiegel)", fields(-D_IM, tN))):
    r, lam = pg(U); s = 1 if lam > 0 else -1; print(f"    {lab:44s}: Rest {r:.6f}, lam(sigma +1) {lam:+.6f}, sigma_lam {s:+d}, loesend {sig_of(U)[2]}")
print("    Lesart S6: +G in beiden Sektoren heisst delta > 0 in beiden; dann ist sigma_Im = +1 (N) und sigma_Re = -1 (G-Linie): das Vorzeichen sigma unterscheidet sich, wenn die Pruefgleichung in beiden Sektoren mit demselben i := +2G gelesen wird.")
print("    Bei gleichem sigma in beiden Sektoren braucht der Re-Sektor auf der G-Linie delta < 0 (-G) -- das ist die H437-Paarung (n, -G) im Vorzeichen sigma, siehe T1 (Zeilen B, D).")

print("(b) Gemischte Paarung (Phase mit I, Algebra mit -I) nach k512 T1: exp(delta I_ph) auf u(2 pi k/3, n_k), Pruefgleichung mit I_alg, delta = +pi/12, alle Faelle; L(e8) = +2G, R(e8) = -2G auf Richtungen:")
OPS = {"L(e8)": Lm, "R(e8)": Rm}
for pn, Iph in OPS.items():
    for an, Ialg in OPS.items():
        row = []
        for lab, cs in (("(N)", casesN), ("(G)", casesG)):
            cnt = Counter()
            for trip in cs:
                U0_ = [u(2 * math.pi * k / 3, trip[k]) for k in range(3)]; U_ = [math.cos(D_IM) * x_ + math.sin(D_IM) * (Iph @ x_) for x_ in U0_]
                cnt[str(sig_of(U_, I2=Ialg)[2])] += 1
            row.append(f"{lab} {dict(cnt)}")
        print(f"    Phase mit {pn}, Algebra mit {an} ({'C-linear' if pn == an else 'gemischt (antilinear)'}): " + ";  ".join(row))
print("    Gemischt auf der Strom-Geraden (n') der kanonischen (N)-Kette: Phase +delta (L) bzw. -delta (R), Algebra +2G bzw. -2G:")
for pn, Iph in OPS.items():
    for an, Ialg in OPS.items():
        U0_ = [u(2 * math.pi * k / 3, npN[k]) for k in range(3)]; U_ = [math.cos(PI6) * x_ + math.sin(PI6) * (Iph @ x_) for x_ in U0_]
        r, s, sol = sig_of(U_, I2=Ialg); print(f"      Phase {pn}, Algebra {an}, delta = pi/6: Rest {r:.6f}, sigma_lam {s:+d}")

print("(c) Reihenfolge im Kommutator und Zuordnung Kopie k <-> Kante k (kanonisch, Re (n', +G, g, j) gegen verschiedene Stroeme, positive Normierung):")
print("    Strom-Wahl                                         | Phasen [Grad]                | passende Re-Basis (Reihenf., sRe, j) mit Rest 0")
for lab, Jx in (("J_k = [U_k+1, U_k+2] (Bestand, gegenueber)", Jcur(U0)), ("J^rev_k = [U_k+2, U_k+1] = -J_k", Jcur(U0, rev=True)), ("Kopie k <-> Kante k: [U_k, U_k+1] = J_k+2", Jcur(U0, sh=-1)),
                ("[U_k+2, U_k] = J_k+1 (zyklisch verschoben)", Jcur(U0, sh=1)), ("Antikommutator {U_k+1, U_k+2}", [mul(U0[(k + 1) % 3], U0[(k + 2) % 3]) + mul(U0[(k + 2) % 3], U0[(k + 1) % 3]) for k in range(3)])):
    if sum(nrm(x_) for x_ in Jx) < 1e-9: print(f"    {lab:52s} | identisch 0 (kein Strom)"); continue
    dirs = npN if "Kopie k <-> Kante k" not in lab else [npN[(k + 2) % 3] for k in range(3)]
    if "[U_k+2, U_k] = J_k+1" in lab: dirs = [npN[(k + 1) % 3] for k in range(3)]
    ph = [round(field_params(Jx[k], dirs[k])[1], 3) for k in range(3)]
    found = [(order, sRe, j) for order in ("g", "g^-1") for sRe in (+1, -1) for j in range(3) if (lambda r: r[1] < 1e-9 and r[0] > 1e-9)(best_rest(Jx, [u(2 * math.pi * (POS[order][k] + j) / 3 - sRe * PI6, dirs[k]) for k in range(3)]))]
    print(f"    {lab:52s} | {str(ph):28s} | {found}")
print("    Ueber alle (N)-Faelle gegen J^rev (siehe T1 (d)):", dict(cnt_zR))
print("    Lage bei x: Re (n', +G) in Feld/Stromebene gegen die Lage der Kopie<->Kante-k-Zuordnung (Z3-Verschiebung der Kantenamplituden um eine Stelle):")
for level in ("F", "S"):
    for kap in (2, 1):
        V = Re_fields(X, npN, +1, kap, "g", 0); V0_ = Re_fields(0.0, npN, +1, kap, "g", 0)
        cvf = (cv_F if level == "F" else cv_S); d_ = cvf(V, npN) - cvf(V0_, npN)
        out = []
        for nm, cvv in (("gegenueber", d_), ("Kante k (c01<-o0,c12<-o1,c02<-o2)", np.array([d_[2], d_[0], d_[1]])), ("verschoben", np.array([d_[1], d_[2], d_[0]]))):
            a_ = lage_of(cvv)[0]; out.append(f"{nm}: a = {a_:+.4f} (Fam. {fam(a_)}; s_b {fmt_rows(rows_a(a_, +1))})")
        print(f"      Ebene {level}, kap {kap}, +G: " + " | ".join(out))

print("(d) Kontrolle Re auf einer anderen Fano-Geraden (nicht der Strom-Geraden). Strom-Gerade der kanonischen Kette = Indizes", sorted(int(np.argmax(np.abs(v[:8]))) for v in npN), "; Geraden:", LINES)
nlin = Counter(); rows_d = []
for ln in LINES:
    a, b, c = ln; trp = (basis(a), basis(b), mul(basis(a), basis(b))); trp = tuple(trp)
    r, s, sol = sig_of(fields(PI6, trp)); r2, s2, sol2 = sig_of(fields(D_IM, trp)); r3, s3, sol3 = sig_of(fields(-D_IM, trp))
    zj = [(order, sRe, j) for order in ("g", "g^-1") for sRe in (+1, -1) for j in range(3) if (lambda q: q[1] < 1e-9 and q[0] > 1e-9)(best_rest(J0, fields(sRe * PI6, trp, order, j)))]
    fk_ = lage_cfg("F", 2, +1, "g", 2, trp, X); a_ = fk_(X)
    rows_d.append((ln, r, s, s2, sol2, s3, sol3, zj, a_))
    print(f"    Gerade {ln}: Re (+pi/6): Rest {r:.4f} sigma_lam {s:+d}; (+pi/12): sigma_lam {s2:+d} loesend {sol2}; (-pi/12): sigma_lam {s3:+d} loesend {sol3}; Rest 0 gegen J_k (Re +/-G, alle j): {zj}; Lage F kap 2 +G j 2: a = {a_:+.4f}")
print(f"    Verteilung sigma_lam (Re +pi/12) ueber die 7 Geraden: {dict(Counter(r[3] for r in rows_d))}; (-pi/12): {dict(Counter(r[5] for r in rows_d))}; Lage a(phi) auf allen 7 Geraden gleich: {len({round(r[8], 8) for r in rows_d}) == 1}")
print("    Alle 336 geordneten/vorzeichenbehafteten Re-Tripel auf Geraden: Rest 0 gegen J_k (positive Normierung, Re +-G, j, Reihenf.):")
cntd = Counter(); cnts = Counter()
for trip in casesG:
    zj = tuple((order, sRe, j) for order in ("g", "g^-1") for sRe in (+1, -1) for j in range(3) if (lambda q: q[1] < 1e-9 and q[0] > 1e-9)(best_rest(J0, fields(sRe * PI6, trip, order, j))))
    cntd[zj] += 1; r_, s_, sol_ = sig_of(fields(D_IM, trip)); cnts[(s_, tuple(sol_))] += 1
print(f"      {dict(cntd)}")
print(f"    sigma_lam (+pi/12) aller 336 Geradenfaelle: {dict(cnts)} -> nur l = -1 zaehlt fuers Vorzeichen, die Strom-Gerade selbst ist dafuer nicht ausgezeichnet.")
print("\nEnde k676.")
print("\nStartwerte fuer die Wolfram-Gegenprobe: x = %.12f; a(F, kap2, sRe -1, g, j0) = %.10f; a(F, kap2, sRe +1, g, j0..2) = %s; Z01(phi) = %.10f" % (X, ST3[("F", 2, -1, "g", 0)][0], [round(ST3[("F", 2, +1, "g", j)][0], 8) for j in range(3)], z01(X)))
