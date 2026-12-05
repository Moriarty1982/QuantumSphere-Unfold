"""k678 (H448): Geht das H264-Vorzeichen im Re-Sektor wie in H293 in Lage und sigma auf? T1-T5 gemaess Vorab_H448.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k678_h264_vorzeichen_re_h448.py > k678_out.txt
Baut auf k677/k676 auf: die Definitionen von k676 (bis 'tN = N3; tG = G3') werden per exec ohne deren Ausgaben geladen
(Pfad relativ zu diesem Ordner: ../strom_gerade_sa_h446/k676_strom_gerade_sa_h446.py). Aus k676/k677 wiederverwendet: Re_fields, cv_S, lage_of, classify_hit, rows_a, fmt_rows, nprime, fields, Jcur, pg, sig_of, com, mul, G2, CFl.
Annahmen (die Vorab-Notiz legt sie nicht fest; wie in k677/k676, ergaenzt um die Form der Pruefgleichung an der Stromebene):
  (A1) Geladene Kette (Im): U_k = u(2 pi (pos(k)+jI)/3 - dI, n_k), dI = +pi/12, Reihenfolge g, jI = 0; n_k = (e1,e2,e4) (Lage (N)); T5(d) alle 1344 (N)-Faelle.
  (A2) Strom K_k = 1/2 J_k = 1/2 [U_{k+1}, U_{k+2}] (Kopie k <-> Kante gegenueber, H263/H264); Richtung n'_k = n_{k+1} x n_{k+2}/|.|.
  (A3) Re-Strom V_k = u(2 pi (pos(k)+j)/3 - sRe*dc, n'_k) (Re_fields wie k677); +G <=> sRe = +1; 'kap 2' dc = pi/6 - x (Fluss-literal), 'kap 1' dc = (pi/6 - x)/2 (k664-Lesart).
      Fuer die Re-Richtungen auf Geraden (T1/T2/T4) laufen alle 336 geordneten/vorzeichenbehafteten Geradentripel (7 Geraden x 6 Anordnungen x 8 Vorzeichenmuster) als n'_k.
  (A4) PRUEFGLEICHUNG AN DER STROMEBENE (Form S, im Kopf der Ausgabe nochmals genannt): die Re-Stroeme V_k spielen die Rolle der Y_ab der Feld-Pruefgleichung von H293/H295
      (Y_ab = 1/2 [U_a, U_b], [Y_e, Y_f] = lam * sigma * c_ef^g (2G) Y_g, Kantenbasis (01),(12),(02) wie k510/k512/k676). Kopie-Kante-Zuordnung 'gegenueber' (H263): Y_(01) = V_2, Y_(12) = V_0, Y_(02) = -V_1
      (das Minus, weil Y_(02) = 1/2[U_0,U_2] = -K_1; damit reproduziert die Form S fuer Im-Stroeme K_k = 1/2 J_k exakt das Feld-sigma von H293: (N) +1, (G) -1). lam aus der Kleinste-Quadrate-Anpassung mit sigma = +1;
      sigma_lam = sign(lam) (das sigma, fuer das lam > 0), 'loesbar' = Rest < 1e-9 und |lam| > 1e-12. Zusaetzlich die K-Relation (H295): K_a K_b = p K_c + q (2G) K_c ((a,b,c) = (0,1,2)), Rest, p, q.
      Strom-Vorzeichen s_J = +-1 (Reihenfolge im Kommutator, H437 T4a: [U_{k+2},U_{k+1}] = -[U_{k+1},U_{k+2}]): Y -> s_J Y, lam -> s_J lam.
  (A5) epsilon = +1 (i := +2G, H293/H295/S8) in beiden Sektoren; l_Im = +1 ((N)), l_Re = -1 (Gerade, H446 T2/T5); sign(delta) = sRe (S6: +G <=> delta > 0). Regel H293: sigma * sign(delta) * eps * l = C.
  (A6) Lage a(x), Ziel Z01 = -30 Grad - x/2, Treffer (2e-6/2e-5), s_b-Fit rows_a (sIm = +1, S8 c>0): wie k677 (Ebene S, Zuordnung 'gegenueber').
  (A7) Positionsreihenfolge der Re-Phasen 'g' = (0,1,2), 'g^-1' = (0,2,1) (wie k677); sie ist NICHT das Strom-Vorzeichen s_J; beide werden getrennt gefuehrt.
"""
import contextlib, io, itertools, math, os, sys, time
from collections import Counter, defaultdict
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
P676 = os.path.join(HERE, "..", "strom_gerade_sa_h446", "k676_strom_gerade_sa_h446.py")
_s = open(P676).read(); _s = _s[:_s.index("tN = N3; tG = G3")]
ns = {"__name__": "k676pre", "__file__": P676}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(_s, "k676pre", "exec"), ns)
globals().update({k: v for k, v in ns.items() if not k.startswith("__")})
np.set_printoptions(linewidth=220, suppress=True, precision=6, legacy="1.25")
tN = N3; tG = G3; npN = nprime(tN); casesN = list(cases(NONCOL)); casesG = list(cases(LINES))
HDR = "=" * 124
GRID = [0.0] + list(XGRID)
TOL = 1e-9
EPS = +1; L_IM = +1; L_RE = -1

def pgY(Y, I2=None):
    """Form S: [Y_e, Y_f] = lam c (I2) Y_g direkt an den Stroemen Y (Kantenbasis); Rueckgabe (Rest, lam fuer sigma = +1)."""
    I2 = G2 if I2 is None else I2
    Ls, Rs = [], []
    for (x_, y_), coef in CFl.items():
        Ls.append(com(Y[x_], Y[y_])); Rs.append(sum(c * (I2 @ Y[g_]) for g_, c in enumerate(coef)))
    Ls, Rs = np.array(Ls), np.array(Rs)
    if np.sum(Ls ** 2) < 1e-20 or np.sum(Rs ** 2) < 1e-20: return 1.0, 0.0
    lam = np.sum(Ls * Rs) / np.sum(Rs * Rs)
    return float(np.sqrt(np.sum((Ls - lam * Rs) ** 2) / np.sum(Ls ** 2))), float(lam)
def edgeY(K, sJ=1): return [sJ * K[2], sJ * K[0], -sJ * K[1]]          # (01),(12),(02) <- gegenueber, Y_(02) = -K_1
def sgn(l): return 0 if abs(l) < 1e-12 else (1 if l > 0 else -1)
def Krelpq(K):
    a, b, c = 0, 1, 2
    P = mul(K[a], K[b]); A_ = np.array([K[c], G2 @ K[c]]).T; co, *_ = np.linalg.lstsq(A_, P, rcond=None)
    return float(co[0]), float(co[1]), float(nrm(P - A_ @ co) / max(nrm(P), 1e-30))
def stat(K, sJ=1, I2=None):
    r, lam = pgY(edgeY(K, sJ), I2); p, q, rk = Krelpq([sJ * k for k in K]); return dict(rest=r, lam=lam, sg=sgn(lam), p=p, q=q, restK=rk)
def Vre(x, npr, sRe, kap, order, j): return np.array(Re_fields(x, npr, sRe, kap, order, j))
def orient(trip):
    """o = Vorzeichen von (n0 n1 | n2) (Realteil, e-Basis): +1/-1 fuer Geradentripel."""
    return int(np.sign(round(float(mul(trip[0], trip[1])[:8] @ trip[2][:8]), 9)))
def line_of(trip): return tuple(sorted(int(np.argmax(np.abs(v[:8]))) for v in trip))
def pattern(trip): return tuple(int(np.sign(v[int(np.argmax(np.abs(v[:8])))])) for v in trip)
def lagefun(kap, sRe, order, j, npr, asg="gegenueber"):
    def cvv(x): return cv_S(Re_fields(x, npr, sRe, kap, order, j), npr)
    c0 = cvv(0.0)
    def f(x):
        d_ = cvv(x) - c0
        if asg == "Kante k": d_ = np.array([d_[2], d_[0], d_[1]])
        elif asg == "Kante k+1": d_ = np.array([d_[1], d_[2], d_[0]])
        return lage_of(d_)[0]
    return f
def row_desc(cfg, npr=None, asg="gegenueber"):
    kap, sRe, order, j = cfg; f = lagefun(kap, sRe, order, j, npN if npr is None else npr, asg); hit, mv, md = classify_hit(f); a = f(X); return a, dadx(f, X), hit, rows_a(a, +1)
def rng_(vals): return f"{min(vals):+.4f}..{max(vals):+.4f}" if max(vals) - min(vals) > 1e-9 else f"{vals[0]:+.4f}"

print(HDR); print("H448 (k678)  H264-Vorzeichen im Re-Sektor gegen H293: T1-T5 gemaess Vorab_H448.md (ohne Urteil)"); print(HDR)
print("FORM DER PRUEFGLEICHUNG AN DER STROMEBENE (Form S): Y_(01) = V_2, Y_(12) = V_0, Y_(02) = -V_1 ('gegenueber', H263; Y_(02) = 1/2 [U_0,U_2] = -K_1); [Y_e, Y_f] = lam * sigma * c_ef^g * (2G) Y_g (k510/k512-Kantenbasis, G = -1/2 L(e8) - R(e8));")
print("   lam = Kleinste-Quadrate-Anpassung mit sigma = +1, sigma_lam = sign(lam) (= sigma mit lam > 0), 'loesbar' = Rest < 1e-9. Daneben die K-Relation K_0 K_1 = p K_2 + q (2G) K_2 (H295: p = l cos 6d, q = +-sin; Vorzeichen q <-> sigma_lam unten geprueft).")
print("Annahme: (A1) Im (N) kanonisch (e1,e2,e4), dI = +pi/12, g, jI = 0; (A2) K_k = 1/2 [U_k+1, U_k+2], n'_k = n_k+1 x n_k+2; (A3) Re V_k = u(2 pi (pos+j)/3 - sRe*dc, n'_k), +G <=> sRe = +1, kap 2: dc = pi/6 - x, kap 1: dc = (pi/6 - x)/2; Re-Richtungen auf Geraden = alle 336 Geradentripel;")
print("Annahme: (A4) Form S wie oben; Strom-Vorzeichen s_J = +-1 = Reihenfolge im Kommutator (Y -> s_J Y); (A5) eps = +1 (i := +2G), l_Im = +1 (N), l_Re = -1 (Gerade), sign(delta) = sRe, Regel sigma * sign(delta) * eps * l = C;")
print("Annahme: (A6) Lage a(x) Ebene S, Zuordnung 'gegenueber', Ziel Z01 = -30 Grad - x/2, s_b-Fit rows_a (sIm +1, S8 c>0); (A7) Positionsreihenfolge g = (0,1,2), g^-1 = (0,2,1) der Re-Phasen ist nicht das Strom-Vorzeichen s_J.")
print(f"x = phi = {X:.10f} rad = {deg(X):.5f} Grad; Z01(phi) = {z01(X):.6f} Grad; x-Raster {len(GRID)} Punkte; (N)-Faelle {len(casesN)}, Geradentripel {len(casesG)}; Kontrolle Basis passt {fits(BAS)}, B2 passt {fits(B2)}")
o_tG = orient(tG); print(f"Kanonische Geradentripel: tG = (e1,e2,e3?) Index/Vorzeichen {[int(np.argmax(np.abs(v[:8]))) * int(np.sign(v[int(np.argmax(np.abs(v[:8])))])) for v in tG]}, Orientierung o = {o_tG:+d}; n'_k von (N): {[int(np.argmax(np.abs(v[:8]))) * int(np.sign(v[int(np.argmax(np.abs(v[:8])))])) for v in npN]}, o = {orient(npN):+d}")

# ======================================================================================================= Kontrolle Im
print("\n" + HDR + "\nKontrolle: Form S an den Im-Stroemen K_k = 1/2 J_k gegen die Feld-Pruefgleichung (H293)\n" + HDR)
UI = fields(D_IM, tN); KI = [0.5 * c for c in Jcur(UI)]
UG = fields(D_IM, tG); KG = [0.5 * c for c in Jcur(UG)]
sI = stat(KI); sG = stat(KG)
print(f"  Im (N), dI = +pi/12: Feld pg Rest/lam = {pg(UI)[0]:.1e}/{pg(UI)[1]:+.4f} (sigma_Feld {sig_of(UI)[1]:+d}); Form S: Rest {sI['rest']:.1e}, lam {sI['lam']:+.4f}, sigma_lam {sI['sg']:+d}; K-Relation p {sI['p']:+.4f}, q {sI['q']:+.4f}, Rest {sI['restK']:.1e}")
print(f"  Im (G), dI = +pi/12: Feld pg Rest/lam = {pg(UG)[0]:.1e}/{pg(UG)[1]:+.4f} (sigma_Feld {sig_of(UG)[1]:+d}); Form S: Rest {sG['rest']:.1e}, lam {sG['lam']:+.4f}, sigma_lam {sG['sg']:+d}; K-Relation p {sG['p']:+.4f}, q {sG['q']:+.4f}, Rest {sG['restK']:.1e}")
print(f"  Regel H293 Feldebene: sigma sign(delta) eps l = C: Im (N): {sig_of(UI)[1]} * (+1) * {EPS} * {L_IM} = {sig_of(UI)[1] * EPS * L_IM:+d}; Im (G): {sig_of(UG)[1]} * (+1) * {EPS} * (-1) = {sig_of(UG)[1] * EPS * (-1):+d}")
CIM = sig_of(UI)[1] * 1 * EPS * L_IM
print(f"  Form-S-Kontrolle: sigma_lam(Form S) = sigma_Feld in (N) und (G): {sI['sg'] == sig_of(UI)[1] and sG['sg'] == sig_of(UG)[1]}; Konstante C_Im (Feldebene, H293) = {CIM:+d}")
nok = 0; csI = Counter()
for trip in casesN:
    U = fields(D_IM, trip); K = [0.5 * c for c in Jcur(U)]; s = stat(K); nok += (s['sg'] == sig_of(U)[1] and s['rest'] < TOL); csI[(s['sg'], round(s['q'], 6))] += 1
print(f"  1344 (N)-Faelle: Form S loesbar und sigma_lam = sigma_Feld in {nok} von {len(casesN)}; Verteilung (sigma_lam, q): {dict(csI)}")

# ======================================================================================================= T1
print("\n" + HDR + "\nT1  Vorzeichen-Regel im Re-Sektor: Form S an den Re-Stroemen auf allen 336 Geradentripeln; lam, sigma_lam je Orientierung o, kap, x, sRe, Reihenfolge, j; Regel sigma * sign(delta) * eps * l_Re\n" + HDR)
oc = Counter(orient(t) for t in casesG); print(f"  Orientierungen o der 336 Geradentripel: {dict(oc)}; Vorzeichenmuster (Produkt der drei Vorzeichen) x o: {dict(Counter((int(np.prod(pattern(t))), orient(t)) for t in casesG))}")
RES = defaultdict(list)       # (o,kap,xl,sRe,order,j) -> list of stat dicts
t0 = time.time()
for trip in casesG:
    o = orient(trip)
    for kap in (2, 1):
        for xl, xv in (("0", 0.0), ("phi", X)):
            for sRe in (+1, -1):
                for order in ("g", "g^-1"):
                    for j in range(3):
                        RES[(o, kap, xl, sRe, order, j)].append(stat(Vre(xv, trip, sRe, kap, order, j)))
print(f"  (Rechenzeit T1-Schleife {time.time() - t0:.0f} s; {sum(len(v) for v in RES.values())} Auswertungen)")
print("  o  kap x   sRe Reihenf. j | n   | Rest (min..max)        | lam (min..max)         | sigma_lam {Menge} | q (min..max)      | p (min..max)       | l_eff = sigma_lam*sRe*eps | C = sigma_lam*sRe*eps*l_Re")
Cset = defaultdict(set)
for key in sorted(RES, key=lambda k: (k[1], k[2] != "0", -k[3], k[0], k[4], k[5])):
    o, kap, xl, sRe, order, j = key; L = RES[key]
    rs = [s['rest'] for s in L]; ls = [s['lam'] for s in L]; sg = sorted({s['sg'] for s in L}); qs = [s['q'] for s in L]; ps = [s['p'] for s in L]
    leff = sorted({s['sg'] * sRe * EPS for s in L}); Cs = sorted({s['sg'] * sRe * EPS * L_RE for s in L})
    Cset[(kap, xl, sRe, o)].update(Cs)
    print(f"  {o:+d}  {kap}   {xl:3s} {sRe:+d}  {order:6s}  {j} | {len(L):3d} | {rng_(rs).replace('+', ''):22s} | {rng_(ls):22s} | {str(sg):10s}       | {rng_(qs):17s} | {rng_(ps):18s} | {str(leff):10s}               | {Cs}")
print("  Konstante C = sigma_lam * sign(delta) * eps * l_Re (sign(delta) = sRe, eps = +1, l_Re = -1), Menge ueber Reihenfolge und j und Tripel, je (kap, x, sRe, o):")
for k in sorted(Cset, key=lambda k: (k[0], k[1] != "0", -k[2], k[3])): print(f"     kap {k[0]}, x {k[1]:3s}, sRe {k[2]:+d}, o {k[3]:+d}: C in {sorted(Cset[k])}")
print("  Je Fano-Gerade (kanonisches Tripel jeder Gerade, beide Orientierungen; kap 2, x = 0, sRe = +1, g, j = 0): lam, sigma_lam, Rest, q; und kap 1, x = phi:")
seen = {}
for trip in casesG:
    key = (line_of(trip), orient(trip))
    if key not in seen: seen[key] = trip
for key in sorted(seen):
    trip = seen[key]; s2 = stat(Vre(0.0, trip, +1, 2, "g", 0)); s1 = stat(Vre(X, trip, +1, 1, "g", 0))
    print(f"     Gerade {key[0]}, o {key[1]:+d}, Tripel {[int(np.argmax(np.abs(v[:8]))) * int(np.sign(v[int(np.argmax(np.abs(v[:8])))])) for v in trip]}: kap 2 x 0: Rest {s2['rest']:.1e} lam {s2['lam']:+.4f} sigma {s2['sg']:+d} q {s2['q']:+.4f} | kap 1 x phi: Rest {s1['rest']:.3f} lam {s1['lam']:+.4f} sigma {s1['sg']:+d} q {s1['q']:+.4f}")
print("  x-Raster (kanonische Vertreter je Gerade und o, kap 2, sRe = +1, g, j = 0 bzw. alle j, Reihenfolgen): sigma_lam und Vorzeichen von q ueber das Raster (gleich?):")
xr = Counter()
for key, trip in seen.items():
    for kap in (2, 1):
        for sRe in (+1, -1):
            for order in ("g", "g^-1"):
                for j in range(3):
                    sgs = {stat(Vre(xv, trip, sRe, kap, order, j))['sg'] for xv in GRID[1:]}; qsg = {int(np.sign(stat(Vre(xv, trip, sRe, kap, order, j))['q'])) for xv in GRID[1:]}
                    xr[(kap, key[1], sRe, len(sgs) == 1, len(qsg) == 1)] += 1
print(f"     (kap, o, sRe, sigma konstant, sign q konstant) -> Anzahl: {dict(sorted(xr.items()))}")
# sigma_lam und q-Vorzeichen
agree = Counter((s['sg'] * int(np.sign(s['q'])) if abs(s['q']) > 1e-12 else None) for L in RES.values() for s in L)
print(f"  Produkt sigma_lam (Form S) * sign(q) (K-Relation, K_0 K_1 = p K_2 + q 2G K_2) ueber alle Auswertungen: {dict(agree)} (-1 heisst: sigma_lam = -sign(q))")
# Unabhaengigkeit von Reihenfolge und j
ind = {}
for (o, kap, xl, sRe, order, j), L in RES.items():
    ind.setdefault((o, kap, xl, sRe), set()).add((tuple(sorted({s['sg'] for s in L})), round(L[0]['lam'], 6), round(L[0]['rest'], 6)))
print("  Hangt (sigma_lam, lam, Rest) an Reihenfolge/j? Je (o, kap, x, sRe) Anzahl verschiedener (sigma-Menge, lam, Rest) ueber (Reihenf., j): " + "; ".join(f"({k[0]:+d},{k[1]},{k[2]},{k[3]:+d}): {len(v)}" for k, v in sorted(ind.items(), key=lambda kv: (kv[0][1], kv[0][2] != "0", -kv[0][3], kv[0][0]))))
# Streuung innerhalb o (alle 168 Tripel gleich?)
wz = Counter()
for (o, kap, xl, sRe, order, j), L in RES.items(): wz[len({(s['sg'], round(s['lam'], 6), round(s['rest'], 6)) for s in L}) == 1] += 1
print(f"  Innerhalb einer Orientierung o alle Tripel gleich (sigma, lam, Rest)? Zellen mit gleichem Wert: {dict(wz)}")

# ======================================================================================================= T2
print("\n" + HDR + "\nT2  Unter S6 (+G, sRe = +1), S8 (eps = +1) und lam > 0: welche Reihenfolge bleibt? sigma_Re muss der Regel genuegen\n" + HDR)
print(f"  Forderung aus der Regel: sigma_Re = C_Im / (sign(delta) eps l_Re) mit C_Im = {CIM:+d} (H293 Feldebene), sign(delta) = +1 (+G), eps = {EPS:+d}, l_Re = {L_RE:+d}: sigma_Re,req = {CIM * 1 * EPS * L_RE:+d}")
SREQ = CIM * 1 * EPS * L_RE
print("  Verbleibende Konfigurationen (o, Reihenf., j, s_J) unter +G mit sigma_lam(s_J) = sigma_Re,req und 'loesbar' (Rest < 1e-9) bzw. ohne Restforderung (nur Vorzeichen von lam):")
print("  kap x   | alle (o, Reihenf., j, s_J)-Zellen: loesbar & sigma ok | nur sigma ok | davon s_J = +1: (o: Reihenf.-Menge, j-Menge) | s_J = -1 | Reihenf.-Menge ueber alle sigma-ok-Zellen | j-Menge")
for kap in (2, 1):
    for xl in ("0", "phi"):
        okS, okV = [], []
        for (o, k_, xl_, sRe, order, j), L in RES.items():
            if k_ != kap or xl_ != xl or sRe != +1: continue
            for sJ in (+1, -1):
                sgs = {sJ * s['sg'] for s in L}; solv = all(s['rest'] < TOL and s['sg'] != 0 for s in L)
                if sgs == {SREQ}:
                    okV.append((o, order, j, sJ))
                    if solv: okS.append((o, order, j, sJ))
        def desc(lst, sJ):
            d = defaultdict(lambda: (set(), set()))
            for (o, order, j, s) in lst:
                if s == sJ: d[o][0].add(order); d[o][1].add(j)
            return "; ".join(f"o {o:+d}: {sorted(v[0])}, j {sorted(v[1])}" for o, v in sorted(d.items())) or "keine"
        print(f"  {kap}   {xl:3s} | loesbar&ok {len(okS):3d} von 24 | sigma ok {len(okV):3d} von 24 | s_J=+1: {desc(okV, +1)} | s_J=-1: {desc(okV, -1)} | Reihenf. {sorted({v[1] for v in okV})} | j {sorted({v[2] for v in okV})}")
print("  Zahlen T2: sigma_lam haengt in den Zellen nur an (o, s_J, sRe), nicht an Reihenfolge g/g^-1 oder j (T1: je (o, kap, x, sRe) genau ein Wert (sigma, lam, Rest)); das geforderte sigma_Re,req verlangt s_J = -o (o = -1: s_J = +1; o = +1: s_J = -1).")
print("  Orientierung der Re-Richtungen n'_k, wenn sie aus der Im-(N)-Kette kommen (T5(d)): o = -1 in allen 1344 Faellen, daher dort s_J = +1 (Kommutator [U_k+1, U_k+2], H264 g-Folge) gefordert.")
print("  Kopplung an die realen Im-Stroeme (k677 T5(a)): Re-Konfigurationen (Reihenf., sRe, j) mit Rest 0 gegen +J_k bzw. -J_k (positive Normierung) im kanonischen (N)-Fall, Im g, dI = +pi/12:")
Jd = Jcur(fields(D_IM, tN)); Jr_ = Jcur(fields(D_IM, tN), rev=True)
zJ = [(o_, s_, j_) for o_ in ("g", "g^-1") for s_ in (+1, -1) for j_ in range(3) if (lambda r: r[1] < 1e-9 and r[0] > 1e-9)(best_rest(Jd, fields(s_ * PI6, npN, o_, j_)))]
zR = [(o_, s_, j_) for o_ in ("g", "g^-1") for s_ in (+1, -1) for j_ in range(3) if (lambda r: r[1] < 1e-9 and r[0] > 1e-9)(best_rest(Jr_, fields(s_ * PI6, npN, o_, j_)))]
print(f"     gegen J (s_J = +1): {zJ}; gegen J^rev = -J (s_J = -1): {zR}; (Feld-Phase pi/6 = Re-Strom-Phase bei kap 2, x = 0; sRe wie in Re_fields)")
sK = [(c, sJ_) for c, sJ_ in [(c, +1) for c in zJ] + [(c, -1) for c in zR]]
print(f"     Re-Konfigurationen mit +G (sRe = +1) und realer Kopplung: {[(c, sJ_) for c, sJ_ in sK if c[1] == +1]}")

# ======================================================================================================= T3
print("\n" + HDR + "\nT3  Mit erzwungener Reihenfolge und j = 0: Lage a(phi), da/dx, s_b (exakt und Toleranz 0,01), Nachbarn\n" + HDR)
print("  Die Prüfgleichung (T2) erzwingt weder g noch g^-1 (Positionsreihenfolge); s_J aendert die Lage nicht (cv_S ist quadratisch in V). Daher alle (Ebene S, +G, j = 0)-Zeilen und zum Vergleich -G:")
print("  kap | sRe | Reihenf. | j | a(phi) [Grad] | a - Z01 | da/dx | Treffer | s_b-Fit (exakt / Toleranz 0,01)")
for kap in (2, 1):
    for sRe in (+1, -1):
        for order in ("g", "g^-1"):
            for j in range(3):
                a, da, hit, rs = row_desc((kap, sRe, order, j))
                if j == 0 or hit: print(f"  {kap}   | {sRe:+d}  | {order:6s}   | {j} | {a:+12.6f} | {wrap(a - z01(X)):+10.6f} | {da:+9.6f} | {str(hit):5s} | {fmt_rows(rs)}")
hl = [(kap, sRe, order, j) for kap in (2, 1) for sRe in (+1, -1) for order in ("g", "g^-1") for j in range(3) if row_desc((kap, sRe, order, j))[2]]
print(f"  Z01-Treffer Ebene S (kap, sRe, Reihenf., j): {hl}")
print(f"  unter +G: {[c for c in hl if c[1] == +1]}")
print("  Nachbarn der +G-Konfigurationen mit j = 0 (Lage-Differenz zu Z01, Grad) und Zuordnung (Kante k / Kante k+1), kap 1:")
for order in ("g", "g^-1"):
    for asg in ("gegenueber", "Kante k", "Kante k+1"):
        out = []
        for j in range(3):
            a, da, hit, rs = row_desc((1, +1, order, j), asg=asg); out.append(f"j {j}: {wrap(a - z01(X)):+9.3f}{'T' if hit else ' '} s_b {[r[0] for r in rs]}")
        print(f"     +G, kap 1, {order:5s}, {asg:10s}: " + " | ".join(out))
print("  Gesamtergebnis T3 unter H263 (j = 0), +G, Ebene S, kap 1, Reihenfolge g bzw. g^-1:")
for order in ("g", "g^-1"):
    a, da, hit, rs = row_desc((1, +1, order, 0)); print(f"     {order:5s}: a = {a:+.8f}, da/dx = {da:+.8f}, Treffer {hit}, s_b: {fmt_rows(rs)}")
print("  Exakter Partner (s_b = -1 mit exakten Winkeln) in einer der +G-Konfigurationen j = 0: " + str([(kap, order) for kap in (2, 1) for order in ("g", "g^-1") if any(r[0] == -1 and r[1] == 'Partner' for r in row_desc((kap, +1, order, 0))[3])]) +
      "; Toleranz-Partner (passt 0,01): " + str([(kap, order) for kap in (2, 1) for order in ("g", "g^-1") if any(r[0] == -1 and r[1] == 'passt(0,01)' for r in row_desc((kap, +1, order, 0))[3])]))

# ======================================================================================================= T4
print("\n" + HDR + "\nT4  Konsistenz mit dem Im-Sektor: gleiche Regel/Konstante, epsilon je Sektor\n" + HDR)
print("  Regel sigma * sign(delta) * eps * l = C; epsilon je Sektor aus eps = sigma * sign(delta) * l / C (C aus Im-Feldebene = +1):")
print(f"  Im (N), Feldebene H293: sigma {sig_of(UI)[1]:+d}, sign(delta) +1, l +1 -> eps_Im = {sig_of(UI)[1] * 1 * L_IM * CIM:+d}")
print(f"  Im (N), Stromebene Form S (K = 1/2 J): sigma_lam {sI['sg']:+d} -> eps_Im(S) = {sI['sg'] * 1 * L_IM * CIM:+d}")
print("  Re (Form S, Gerade, l_Re = -1, sign(delta) = sRe), eps_Re = sigma_lam * sRe * l_Re / C_Im je (o, kap, x, sRe) (Mengen ueber Reihenfolge, j, Tripel; nur loesbare Zellen markiert):")
for kap in (2, 1):
    for xl in ("0", "phi"):
        for sRe in (+1, -1):
            for o in (+1, -1):
                es = set(); solv = True
                for (o_, k_, xl_, s_, order, j), L in RES.items():
                    if (o_, k_, xl_, s_) == (o, kap, xl, sRe):
                        es.update(s['sg'] * sRe * L_RE * CIM for s in L); solv &= all(s['rest'] < TOL for s in L)
                print(f"     kap {kap}, x {xl:3s}, sRe {sRe:+d}, o {o:+d}: eps_Re in {sorted(es)}; loesbar {solv}")
print("  Im-Sektor in Lage (G) (Gegenstueck, H293 T5(c)): sigma_Feld (G) = " + str(sig_of(UG)[1]) + f" -> Regel mit l = -1: sigma sign(delta) eps l = {sig_of(UG)[1] * 1 * EPS * -1:+d}")
print("  Gemischte Paarung nach H295 Befund 1 (Phase mit +2G, Algebra mit -2G, d. h. eps -> -eps): Form S mit I2 = -2G an Im (N) und Re (kap 2, x = 0, sRe = +1, g, j = 0, alle o):")
print(f"     Im (N): sigma_lam(I2 = +2G) = {stat(KI)['sg']:+d}, (I2 = -2G) = {stat(KI, I2=-G2)['sg']:+d}")
for o in (+1, -1):
    trip = next(t for t in casesG if orient(t) == o); s_p = stat(Vre(0.0, trip, +1, 2, "g", 0)); s_m = stat(Vre(0.0, trip, +1, 2, "g", 0), I2=-G2)
    print(f"     Re o {o:+d}: sigma_lam(I2 = +2G) = {s_p['sg']:+d}, (I2 = -2G) = {s_m['sg']:+d}; Rest {s_p['rest']:.1e}")
print("  Gleiche Paarung in beiden Sektoren heisst: Im und Re haben dasselbe eps (aus gleichem C); gemischte Paarung heisst eps_Re = -eps_Im. Zahlen s. o.")

# ======================================================================================================= T5
print("\n" + HDR + "\nT5  Fallen\n" + HDR)
print("(a) lam > 0 gegen |lam|: mit |lam| (Normierung ohne Vorzeichen) loesen beide sigma = +-1 jede Zelle mit Rest 0; lam > 0 waehlt eins. lam = 0 / unloesbare Faelle:")
n_all = 0; n_l0 = 0; n_solv = 0; n_notsolv = 0
for L in RES.values():
    for s in L:
        n_all += 1; n_l0 += s['sg'] == 0; n_solv += (s['rest'] < TOL and s['sg'] != 0); n_notsolv += (s['rest'] >= TOL)
print(f"    {n_all} Auswertungen (Geradentripel x kap x x x sRe x Reihenf. x j): lam = 0: {n_l0}; loesbar (Rest < 1e-9, lam != 0): {n_solv}; nicht loesbar (Rest >= 1e-9): {n_notsolv}")
zz = Counter()
for (o, kap, xl, sRe, order, j), L in RES.items():
    for s in L: zz[(kap, xl, s['rest'] < TOL)] += 1
print(f"    loesbar nach (kap, x): {dict(sorted(zz.items(), key=lambda kv: (kv[0][0], kv[0][1] != '0', kv[0][2])))}")
print("    lam = 0 Faelle (Rest 1 gesetzt, sigma ohne Aussage) bei Form S auf Geraden: " + (str(sorted({(k[1], k[2]) for k, L in RES.items() if any(s['sg'] == 0 for s in L)})) if n_l0 else "keine"))
print("    Re (Form S) auf Richtungen ohne Gerade (N, kanonisch (e1,e2,e4) und n'): siehe (c).")
print("(b) Feldebene statt Stromebene (nicht blind; Erwartung nicht loesbar ausser dort, wo cos 6 delta = 0): Re-Felder V als Felder in der Feld-Pruefgleichung (Y = 1/2 [V_a, V_b]) auf Geraden (336 Tripel), delta = dc:")
fb = defaultdict(set)
for trip in casesG[::7]:
    for kap in (2, 1):
        for xl, xv in (("0", 0.0), ("phi", X)):
            for sRe in (+1, -1):
                V = Vre(xv, trip, sRe, kap, "g", 0); r, lam = pg(list(V)); fb[(kap, xl, sRe)].add((round(r, 6), sgn(lam), round(lam, 5)))
for k in sorted(fb, key=lambda k: (k[0], k[1] != "0", -k[2])):
    dcv = (PI6 - (0 if k[1] == "0" else X)) / (2.0 if k[0] == 1 else 1.0)
    print(f"    kap {k[0]}, x {k[1]:3s}, sRe {k[2]:+d}: delta = {deg(dcv):.5f} Grad, |cos 6 delta| = {abs(math.cos(6 * dcv)):.6f}; (Rest, sigma_lam, lam) Menge: {sorted(fb[k])}; loesbar: {any(a < TOL and b != 0 for a, b, c in fb[k])}")
print("(c) l_Re = +1 Kontrolle (Re auf Richtungen ohne Gerade): Re-Stroeme auf n (N, e1,e2,e4) und n' (N) bzw. alle 1344 (N)-Faelle n_k selbst, Form S (kap 2, x = 0, sRe = +1, g, j = 0):")
for lab, tr in (("n (N, kanonisch)", tN), ("n' (N, kanonisch)", npN)):
    s = stat(Vre(0.0, tr, +1, 2, "g", 0)); print(f"    {lab:20s}: Rest {s['rest']:.3e}, lam {s['lam']:+.4f}, sigma_lam {s['sg']:+d}; K-Relation p {s['p']:+.3f}, q {s['q']:+.3f}, Rest {s['restK']:.1e}")
cN = Counter()
for trip in casesN:
    s = stat(Vre(0.0, trip, +1, 2, "g", 0)); cN[(round(s['rest'], 6) < 1e-9, s['sg'])] += 1
print(f"    alle 1344 (N)-Faelle als Re-Richtungen (Form S, kap 2, x = 0, +G): (loesbar, sigma_lam) -> Anzahl {dict(cN)}")
print("    (Re auf Richtungen ohne Gerade hat an der Stromebene Rest 1, lam = 0: kein sigma_Re mit l_Re = +1 ablesbar; l = +1 liegt nur im Im-Sektor (N), Feldebene, vor.)")
print("(d) Robustheit ueber die 1344 (N)-Faelle des Im-Sektors: Re-Richtungen n'_k = n_k+1 x n_k+2 je Fall; Form S (loesbar, sigma_lam, o) und Z01-Treffer der Lage (S, +G, j = 0, kap 1/2, g/g^-1):")
t0 = time.time(); cD = Counter(); cH = Counter(); cO = Counter()
for trip in casesN:
    npr = nprime(trip); o = orient(npr); cO[o] += 1
    s = stat(Vre(0.0, npr, +1, 2, "g", 0)); cD[(o, s['rest'] < TOL, s['sg'])] += 1
    for kap in (2, 1):
        for order in ("g", "g^-1"):
            f = lagefun(kap, +1, order, 0, npr); xs = (0.03, X, 0.05)
            ok = all(abs(wrap(f(x) - z01(x))) < 2e-6 for x in xs) and abs(dadx(f, X) + 0.5) < 2e-5; cH[(kap, order, ok)] += 1
print(f"    Orientierung o der n'_k ueber die 1344 Faelle: {dict(cO)}; Form S (kap 2, x 0, +G, g, 0): (o, loesbar, sigma_lam) -> Anzahl {dict(cD)}")
print(f"    Z01-Treffer (+G, j = 0, Ebene S) je (kap, Reihenf.): {dict(sorted(cH.items()))}; Rechenzeit {time.time() - t0:.0f} s")
cS = Counter()
for trip in casesN:
    npr = nprime(trip)
    for order in ("g", "g^-1"):
        for sJ in (+1, -1):
            s = stat(Vre(0.0, npr, +1, 2, order, 0), sJ=sJ); cS[(orient(npr), order, sJ, s['sg'])] += 1
print(f"    (o, Reihenf., s_J, sigma_lam) -> Anzahl ueber 1344 Faelle (kap 2, x 0, +G, j 0): {dict(sorted(cS.items()))}")
print("\nEnde k678.")
print("\nStartwerte fuer die Wolfram-Gegenprobe: x = %.12f; Form S Re (tG, kap 2, x 0, sRe +1, g, j 0): lam %+.8f sigma %+d; Z01(phi) = %.10f; a(S, kap 1, +G, g, 0) = %.10f; a(S, kap 1, +G, g^-1, 0) = %.10f" % (
    X, stat(Vre(0.0, tG, +1, 2, "g", 0))['lam'], stat(Vre(0.0, tG, +1, 2, "g", 0))['sg'], z01(X), row_desc((1, +1, "g", 0))[0], row_desc((1, +1, "g^-1", 0))[0]))
