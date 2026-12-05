"""k682 (H452): Folgt die Lesart C1 (Re-Felder bei delta_nu/2, Stroeme als Kommutatoren) aus Pruefgleichung, S3 und H264? Teile A-D gemaess Vorab_H452.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k682_c1_h452.py > k682_out.txt
Baut auf k676/k679 auf: die Definitionen von k676 (bis 'tN = N3; tG = G3') werden per exec ohne deren Ausgaben geladen
(Pfad relativ zu diesem Ordner: ../strom_gerade_sa_h446/k676_strom_gerade_sa_h446.py). Daraus uebernommen: fields, Jcur, nprime, pg, field_params, cv_F, cv_S, lage_of, classify_hit,
rows_a, fmt_rows, com, mul, G2, CFl, X (= phi), z01. pgY/edgeY/orient wortgleich aus k679, Kcur = 1/2 Jcur (k679).
Annahmen (die Vorab-Notiz legt sie nicht fest; ergaenzt, jeweils die naheliegendste aus k679/H449):
  (A1) Felder W_k = u(2 pi (pos_k + j)/3 - s_Re*delta, n_k), Richtungen kanonisch tN = (e1,e2,e4) [N], tG = (e1,e2,e3) [Gerade o=+1], tGm = (tG1,tG0,tG2) [Gerade o=-1]; Robustheit ueber alle 1344 N- und 336 Geradentripel.
  (A2) Turm der Kommutator-Stufen: Stufe 0 = Felder W (Richtungen n), Stufe l+1 = 1/2 [O_{k+1}, O_{k+2}] mit Richtungen n'_k = n_{k+1} x n_{k+2}/|.| (nprime, Kopie k <-> Kante gegenueber, H263/H264).
      Stufe 1 = Ebene 'Strom', Stufe 2 = 'Strom des Stroms'. Stufen 3 und 4 zusaetzlich (fuer K5, die Schranke 'hoechstens eine Kommutatorstufe').
      Die Phase einer Stufe ist die Phase des Objekts als Feld auf seiner Richtung (field_params); der delta-abhaengige Teil theta_l(delta) = p_k(delta) - p_k(0) wird aus den echten Kommutatoren gemessen.
  (A3) Baumwerte (S3): Im tau = pi/12, Re tau = pi/6. 'Stufe l ist verträglich' = es gibt delta (Feldphase), fuer das (i) die Pruefgleichung auf den Feldern W(delta) exakt loesbar ist (Rest < 1e-9, |lam| > 1e-12)
      und (ii) theta_l(delta) = +-tau modulo der Periode. Periode (Variante 'Klasse'): kleinster Schritt, nach dem die Konfiguration der Stufe l bis auf eine gemeinsame Verschiebung um ein Vielfaches von 120 Grad
      (Klassenwechsel j) wiederkehrt, aus den echten Kommutatoren gemessen; Variante 'streng': ohne Klassenwechsel. Vorzeichen: '+' (theta = +tau) und '+-' getrennt gezaehlt.
  (A4) Klassen: Loesungen modulo der gemessenen Periode der Stufe; (c,delta) -> (-c,-delta) ist s_Re -> -s_Re mit delta -> -delta (gleiche Felder).
  (A5) Teil C: Re-Konfigurationen delta(x) = delta0 - x/2 (kappa = 1, wie H449 'pi/12': (pi/6 - x)/2), delta0 = m pi/12 (m ungerade, 12 Werte in [0,2 pi)), s_Re = +-1, j = 0,1,2, Reihenfolge g/g^-1, Richtungen tN, tG, tGm.
      Pruefgleichung bei x = 0, sigma-Regel (sigma_req = C/(s_Re eps l), C = +1, eps = +1, l = +1 (N), -1 (Gerade), wie k679 A4), Lage F/S wie k679 A5 (Z01 = -30 Grad - x/2), s_b-Fit rows_a (sIm = +1).
"""
import contextlib, io, itertools, math, os, sys, time
from collections import Counter, defaultdict
from fractions import Fraction
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
P676 = os.path.join(HERE, "..", "strom_gerade_sa_h446", "k676_strom_gerade_sa_h446.py")
_s = open(P676).read(); _s = _s[:_s.index("tN = N3; tG = G3")]
ns = {"__name__": "k676pre", "__file__": P676}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(_s, "k676pre", "exec"), ns)
globals().update({k: v for k, v in ns.items() if not k.startswith("__")})
np.set_printoptions(linewidth=220, suppress=True, precision=6, legacy="1.25")
tN = N3; tG = G3; tGm = [tG[1], tG[0], tG[2]]
casesN = list(cases(NONCOL)); casesG = list(cases(LINES))
HDR = "=" * 150
TOL = 1e-9
EPS = +1
PI = math.pi
DIRS = [("N (e1,e2,e4)", tN, +1), ("Gerade o=+1 (e1,e2,e3)", tG, -1), ("Gerade o=-1", tGm, -1)]

def pgY(Y, I2=None):
    I2 = G2 if I2 is None else I2
    Ls, Rs = [], []
    for (x_, y_), coef in CFl.items():
        Ls.append(com(Y[x_], Y[y_])); Rs.append(sum(c * (I2 @ Y[g_]) for g_, c in enumerate(coef)))
    Ls, Rs = np.array(Ls), np.array(Rs)
    if np.sum(Ls ** 2) < 1e-20 or np.sum(Rs ** 2) < 1e-20: return 1.0, 0.0
    lam = np.sum(Ls * Rs) / np.sum(Rs * Rs)
    return float(np.sqrt(np.sum((Ls - lam * Rs) ** 2) / np.sum(Ls ** 2))), float(lam)
def sgn(l): return 0 if abs(l) < 1e-12 else (1 if l > 0 else -1)
def wr(p): return (p + 180.0) % 360.0 - 180.0
def Kc(O): return [0.5 * c for c in Jcur(O)]
def stF(W): r, lam = pg(list(W)); return dict(rest=r, lam=lam, sg=sgn(lam))
def exact(s): return s['rest'] < TOL and s['sg'] != 0
def orient(trip): return int(np.sign(round(float(mul(trip[0], trip[1])[:8] @ trip[2][:8]), 9)))
def W_(delta, trip, sRe=+1, order="g", j=0): return fields(sRe * delta, trip, order, j)

def tower(W, trip, L):
    objs, dirs = [list(W)], [list(trip)]
    for _ in range(L):
        objs.append(Kc(objs[-1])); dirs.append(nprime(dirs[-1]))
    return objs, dirs
def tphases(W, trip, L):
    """Phasen (Grad), Betrag und Rest der Stufen 0..L aus den echten Kommutatoren."""
    objs, dirs = tower(W, trip, L); P, A, R = [], [], []
    for l in range(L + 1):
        fp = [field_params(objs[l][k], dirs[l][k]) for k in range(3)]
        A.append([f[0] for f in fp]); P.append([f[1] for f in fp]); R.append([f[2] for f in fp])
    return P, A, R

print(HDR); print("H452 (k682)  Folgt die Lesart C1 aus Pruefgleichung, S3 und H264? Teile A-D gemaess Vorab_H452.md (ohne Urteil)"); print(HDR)
print("Annahme (A1)-(A5): siehe Kopf der Datei. Gerechnet in Python (numerisch, 16-dim Cayley-Dickson wie k676); exakte Gegenprobe in k682b_gegenprobe.wl.")
print(f"x = phi = {X:.10f} rad = {deg(X):.5f} Grad; Z01(phi) = {z01(X):.6f} Grad; (N)-Faelle {len(casesN)}, Geradentripel {len(casesG)}; Orientierungen o(tG) = {orient(tG):+d}, o(tGm) = {orient(tGm):+d}, o(tN) = {orient(tN):+d}")

# ======================================================================================================= A
print("\n" + HDR + "\nA  Loesungsmenge der Pruefgleichung fuer die Feldphase delta in [0, 2 pi)  (K1)\n" + HDR)
rng = np.random.default_rng(682)
dl = list(rng.uniform(0, 2 * PI, 60)) + [m * PI / 96 for m in range(192)]
print("A1  Rest(delta) und lam(delta) gegen die Formeln |cos 6 delta| und sigma_dir * 2 sin 6 delta (sigma_N = +1, sigma_G = -1), 252 delta je Richtung, Reihenfolgen g/g^-1, j = 0,1,2:")
for name, trip, l in DIRS:
    mr = ml = 0.0
    for order in ("g", "g^-1"):
        for j in range(3):
            for d in dl:
                s = stF(W_(d, trip, +1, order, j)); mr = max(mr, abs(s['rest'] - abs(math.cos(6 * d))))
                ml = max(ml, abs(s['lam'] - l * 2 * math.sin(6 * d)))
    print(f"    {name:24s}: max |Rest - |cos 6d|| = {mr:.1e}; max |lam - sigma*2 sin 6d| = {ml:.1e}   (sigma = {l:+d})")
print("A2  Nullstellen: feines Raster delta = m pi/1200 (m = 0..2399), Richtung N, g, j = 0: exakte Punkte (Rest < 1e-9, |lam| > 1e-12):")
ex = []
for m in range(2400):
    d = m * PI / 1200; s = stF(W_(d, tN))
    if exact(s): ex.append(m)
cand = [100 + 200 * n for n in range(12)]
print(f"    Anzahl {len(ex)}; Schritte m = {ex}; erwartet pi/12 + (pi/6) n = Schritte 100 + 200 n (12 Stueck): {'gleich' if ex == cand else 'VERSCHIEDEN'}; |lam| dort: {sorted({round(abs(stF(W_(m * PI / 1200, tN))['lam']), 9) for m in ex})}")
mn = min(stF(W_(m * PI / 1200, tN))['rest'] for m in range(2400) if m not in ex)
print(f"    kleinster Rest ausserhalb der exakten Punkte (Raster): {mn:.3e} (= |cos 6d| am Nachbarpunkt, Raster pi/1200 -> |cos(6 d)| >= {abs(math.sin(6 * PI / 1200)):.3e})")
print("A3  Alle 1344 (N)- und 336 Geradentripel (g, j = 0, +G): Zahl exakter Faelle bei den 12 Kandidaten delta = (2n+1) pi/12 gegen den 12 Nichtkandidaten delta = n pi/6 (n = 0..11) und delta = (2n+1) pi/24 (12 Werte):")
cand_d = [(2 * n + 1) * PI / 12 for n in range(12)]; non_d = [n * PI / 6 for n in range(12)] + [(2 * n + 1) * PI / 24 for n in range(12)]
for lab, trips in (("N (1344)", casesN), ("Gerade (336)", casesG)):
    ce = ne = 0; lam_c = set()
    for trip in trips:
        for d in cand_d:
            s = stF(W_(d, trip)); ce += exact(s); lam_c.add(round(abs(s['lam']), 6))
        for d in non_d: ne += exact(stF(W_(d, trip)))
    print(f"    {lab}: Kandidaten exakt {ce} von {12 * len(trips)}, |lam| = {sorted(lam_c)}; Nichtkandidaten exakt {ne} von {24 * len(trips)}")
print("A4  Ergebnis K1 (numerisch): die Pruefgleichung ist exakt loesbar genau fuer delta in pi/12 + (pi/6) Z (12 Stellen in [0, 2 pi)), unabhaengig von Richtungssatz, Reihenfolge und Klasse j; Rest = |cos 6 delta|.")

# ======================================================================================================= B
LMAX = 4
print("\n" + HDR + "\nB  Je Sektor und Ebene: welche Ebene traegt den Baumwert (Turm der Kommutator-Stufen, echte Kommutatoren)\n" + HDR)
print("B1  Turm: Betrag, Rest (ausserhalb der Richtung), Steigung a_l = d theta_l / d delta, Linearitaet, Phasenregel p_{l+1,k} = -(p_{l,k+1} + p_{l,k+2}), Konfiguration (delta = pi/12; Phasen der drei Kopien, Grad):")
GRID = [m * PI / 96 for m in range(192)]
slopes = {}; thetas = {}
for name, trip, l_ in DIRS:
    P0, A0, R0 = tphases(W_(0.0, trip), trip, LMAX)
    TH = {l: [] for l in range(LMAX + 1)}; amax = 0.0; rmax = 0.0; rule_err = 0.0
    for d in GRID:
        P, A, R = tphases(W_(d, trip), trip, LMAX)
        for l in range(LMAX + 1):
            TH[l].append([wr(P[l][k] - P0[l][k]) for k in range(3)])
            amax = max(amax, max(abs(a - 1) for a in A[l])); rmax = max(rmax, max(R[l]))
        for l in range(LMAX):
            for k in range(3): rule_err = max(rule_err, abs(wr(P[l + 1][k] - (-(P[l][(k + 1) % 3] + P[l][(k + 2) % 3])))))
    thetas[name] = TH
    sl = []
    for l in range(LMAX + 1):
        eps = 1e-4; Pe, _, _ = tphases(W_(eps, trip), trip, LMAX)
        a = [wr(Pe[l][k] - P0[l][k]) / deg(eps) for k in range(3)]; sl.append(a)
    ai = [round(sum(a) / 3) for a in sl]
    lin = max(abs(wr(TH[l][m][k] - ai[l] * deg(GRID[m]))) for l in range(LMAX + 1) for m in range(192) for k in range(3))
    equalk = max(abs(TH[l][m][0] - TH[l][m][k]) if abs(TH[l][m][0] - TH[l][m][k]) < 180 else 360 - abs(TH[l][m][0] - TH[l][m][k]) for l in range(LMAX + 1) for m in range(192) for k in range(3))
    slopes[name] = ai
    print(f"    {name:24s}: Steigungen a_0..a_{LMAX} = {ai}; Linearitaet max |theta_l - a_l delta| = {lin:.1e} Grad; theta in den 3 Kopien gleich: max Abw. {equalk:.1e}; max |Betrag-1| = {amax:.1e}; max Rest = {rmax:.1e}; Regel p_(l+1,k) = -(Summe der beiden anderen): max Abw. {rule_err:.1e} Grad")
    Pq, _, _ = tphases(W_(PI / 12, trip), trip, LMAX)
    for l in range(LMAX + 1): print(f"        Stufe {l}: Phasen {[round(wr(p), 3) for p in Pq[l]]}  (Steigung {ai[l]:+d}: delta-Anteil {ai[l] * 15:+d} Grad bei delta = 15 Grad)")
print("    Alle Richtungssaetze: Steigungen und Rest der Stufen 0..3 ueber 1344 N- und 336 Geradentripel (delta = pi/12 und 0,3 rad, g, j = 0):")
for lab, trips in (("N (1344)", casesN), ("Gerade (336)", casesG)):
    t0 = time.time(); bad = 0; mxr = 0.0; mxa = 0.0; sl_all = Counter()
    for trip in trips:
        P0, _, _ = tphases(W_(0.0, trip), trip, 3)
        for d in (PI / 12, 0.3):
            P, A, R = tphases(W_(d, trip), trip, 3)
            for l in range(4):
                for k in range(3):
                    th = wr(P[l][k] - P0[l][k]); sl_all[(l, round(th / deg(d)) if abs(th / deg(d) - round(th / deg(d))) < 1e-6 else None)] += 1
                mxr = max(mxr, max(R[l])); mxa = max(mxa, max(abs(a - 1) for a in A[l]))
    print(f"      {lab}: (Stufe, Steigung) -> Anzahl {dict(sorted(sl_all.items(), key=lambda kv: (kv[0][0], str(kv[0][1]))))}; max Rest {mxr:.1e}; max |Betrag-1| {mxa:.1e} (Rechenzeit {time.time() - t0:.0f} s)")
print("    (Steigung a_l = (-2)^l; fuer theta in Grad modulo 360 ist die Steigung nur auf Vielfache von 360/delta messbar, hier an delta = pi/12 und 0,3 rad bestaetigt.)")

AL = slopes["N (e1,e2,e4)"]
print("\nB2  Periode der Konfiguration je Stufe aus den echten Kommutatoren (kleinster Schritt Delta > 0 im Raster pi/96 mit config(delta + Delta) = config(delta) bis auf gemeinsame Verschiebung s):")
PER = {}
for name, trip, l_ in DIRS[:1]:
    for l in range(LMAX + 1):
        res = {}
        for variant, shifts in (("Klasse (s in {0,120,240})", (0.0, 120.0, 240.0)), ("streng (s = 0)", (0.0,))):
            found = None
            for st in range(1, 193):
                ok = True
                for d in (0.0, 0.123, 0.7, 2.5):
                    P1, _, _ = tphases(W_(d, trip), trip, l); P2, _, _ = tphases(W_(d + st * PI / 96, trip), trip, l)
                    okk = any(max(abs(wr(P2[l][k] - P1[l][k] - s)) for k in range(3)) < 1e-7 for s in shifts)
                    if not okk: ok = False; break
                if ok: found = st; break
            res[variant] = found
        PER[l] = res
        print(f"    Stufe {l}: Periode Klasse = {res['Klasse (s in {0,120,240})']} pi/96 = pi/{96 / res['Klasse (s in {0,120,240})']:g}  (erwartet (2 pi/3)/2^l = pi/{1.5 * 2 ** l:g}); streng = {res['streng (s = 0)']} pi/96 = pi/{96 / res['streng (s = 0)']:g} (erwartet 2 pi/2^l = pi/{2 ** (l - 1):g})")
PK = {l: Fraction(PER[l]['Klasse (s in {0,120,240})'], 96) for l in range(LMAX + 1)}     # Periode in Einheiten von pi
PS = {l: Fraction(PER[l]['streng (s = 0)'], 96) for l in range(LMAX + 1)}

print("\nB3  Tabelle Sektor x Ebene: verträgliche Feldphasen delta in [0, 2 pi). Bedingung (i) Pruefgleichung exakt bei delta (12 Stellen), (ii) theta_l(delta) = s*tau modulo Periode, s = +1 bzw. +-1.")
print("    Phasenbedingung exakt in Bruechen von pi (Fraction) mit den gemessenen Steigungen a_l und Perioden; die Phasen selbst werden fuer jede verträgliche delta nochmals an den echten Kommutatoren geprueft (max Abw. unten).")
TAU = {"Im": Fraction(1, 12), "Re": Fraction(1, 6)}
def sols(l, tau, variant, signs):
    per = PK[l] if variant == "Klasse" else PS[l]; out = []
    # delta = r pi, r in [0,2): a_l * s * r = tau (mod 2*per_theta); theta-Periode in delta-Einheiten ist 'per' fuer Konfigurationen; hier theta modulo (2/3 bzw. 2) pi
    modt = Fraction(2, 3) if variant == "Klasse" else Fraction(2)
    # Konvention: Baumwert-Phase der Stufe l = |a_l| * delta (H449: 'delta -> 2 delta'); das gemessene Vorzeichen (-2)^l (abwechselnd) steckt in s = +-1
    for m in range(0, 192 * 8):                    # Raster pi/768 (deckt Stufen bis 4 ab)
        r = Fraction(m, 768)
        for s in signs:
            if ((abs(AL[l]) * r - s * tau) / modt).denominator == 1: out.append((r, s)); break
    return out
PGSET = {Fraction(2 * n + 1, 12) for n in range(12)}
rows = {}
chk = 0.0
print("    Konvention: Phase der Stufe l im Sinn der Baumwerte = |a_l| delta (a_l = (-2)^l gemessen); '+' heisst |a_l| delta = +tau, '+-' laesst auch -tau zu (das gemessene Vorzeichen (-2)^l wechselt mit l und wird nicht ausgewertet).")
for sec in ("Im", "Re"):
    for l in range(LMAX + 1):
        for variant in ("Klasse", "streng"):
            for signs in ((+1,), (+1, -1)):
                S = sols(l, TAU[sec], variant, signs); Sp = [(r, s) for (r, s) in S if r in PGSET]
                per = PK[l] if variant == "Klasse" else PS[l]
                cls_phase = {(r % per) for r, s in S}; cls = {(r % per) for r, s in Sp}
                rows[(sec, l, variant, len(signs))] = (len(S), len(Sp), len(cls_phase), len(cls), sorted(cls), [str(r) for r, s in Sp])
                for r, s in Sp:
                    d = float(r) * PI; P0, _, _ = tphases(W_(0.0, tN), tN, l); P, _, _ = tphases(W_(d, tN), tN, l)
                    for k in range(3):
                        tgt = s * deg(float(TAU[sec]) * PI) * (1 if AL[l] > 0 else -1)
                        chk = max(chk, abs(wr(P[l][k] - P0[l][k] - tgt)) if variant == "streng" else min(abs(wr(P[l][k] - P0[l][k] - tgt - c)) for c in (0.0, 120.0, 240.0)))
print(f"    Kontrolle der Phasen an echten Kommutatoren bei allen verträglichen delta (Richtung N): max Abw. {chk:.1e} Grad")
print("    Spalten: Sektor, Stufe l (0 Feld, 1 Strom, 2 Strom des Stroms, 3/4 zusaetzlich), Variante, Vorzeichen | nur Phase: Loesungen in [0,2pi) / Klassen | Phase und Pruefgleichung: Loesungen / Klassen (modulo Periode) | Klassen (delta/pi mod Periode)")
for sec in ("Im", "Re"):
    for l in range(LMAX + 1):
        for variant in ("Klasse", "streng"):
            for ns_ in (1, 2):
                n1, n2, c1, c2, cl, rr = rows[(sec, l, variant, ns_)]
                print(f"    {sec} l={l} {variant:6s} {'+' if ns_ == 1 else '+-'} | {n1:3d} / {c1} | {n2:3d} / {c2} | {[str(c) for c in cl]}   delta/pi = {rr[:6]}{'...' if len(rr) > 6 else ''}")
print("\n    Tabelle (Hauptvariante: Klasse, Vorzeichen +-, Anzahl verträglicher Klassen = Zahl der Klassen modulo Periode, die Phase UND Pruefgleichung erfuellen):")
print("    Sektor | Feld (l=0) | Strom (l=1) | Strom des Stroms (l=2) | l=3 | l=4")
for sec in ("Im", "Re"):
    print(f"    {sec:6s} | " + " | ".join(f"{rows[(sec, l, 'Klasse', 2)][3]}" for l in range(LMAX + 1)))
print("    Tabelle (streng, Vorzeichen +): Sektor | l=0..4")
for sec in ("Im", "Re"):
    print(f"    {sec:6s} | " + " | ".join(f"{rows[(sec, l, 'streng', 1)][3]}" for l in range(LMAX + 1)))
print("    Tabelle (Klasse, Vorzeichen +):  Sektor | l=0..4")
for sec in ("Im", "Re"):
    print(f"    {sec:6s} | " + " | ".join(f"{rows[(sec, l, 'Klasse', 1)][3]}" for l in range(LMAX + 1)))
print("    Nur Phasenbedingung (ohne Pruefgleichung), Klasse, +-: Sektor | Klassen je Stufe (Rest kommt von der Pruefgleichung):")
for sec in ("Im", "Re"):
    print(f"    {sec:6s} | " + " | ".join(f"{rows[(sec, l, 'Klasse', 2)][2]}" for l in range(LMAX + 1)))
print("    Die nicht verträglichen Felder: Rest der Pruefgleichung bei der Phasenloesung der falschen Stufe (Beispiele):")
for sec, l, dd in (("Im", 1, PI / 24), ("Im", 2, PI / 48), ("Re", 0, PI / 6), ("Re", 2, PI / 24)):
    s = stF(W_(dd, tN)); print(f"      {sec}, Stufe {l}: delta = {deg(dd):.4f} Grad: Rest {s['rest']:.6f} = |cos 6 delta| = {abs(math.cos(6 * dd)):.6f}, lam {s['lam']:+.4f}")
print("    Robustheit der Zaehlung ueber alle Richtungssaetze: Pruefgleichung ist direkt-unabhaengig (A3); die Phasen theta_l sind es (B1, Steigungen).")
print("B4  Zusatz (nicht Kriterium): Pruefgleichung auf Stufen-Objekte statt auf die Felder (Y = 1/2 [U_a, U_b] mit U = Strom K bzw. K2; U = Objekt auf der Richtung n'):")
for name, trip, l_ in DIRS[:2]:
    for d in (PI / 12, PI / 24, PI / 6, PI / 48):
        objs, dirs = tower(W_(d, trip), trip, 2)
        print(f"    {name:24s} delta = {deg(d):7.3f} Grad: Feld Rest {pg(objs[0])[0]:.4f}; U = Strom (Phase {deg(2 * d):.1f} Grad): Rest {pg(objs[1])[0]:.4f}; U = Strom des Stroms (Phase {deg(4 * d):.1f} Grad): Rest {pg(objs[2])[0]:.4f}")
print("    Lesart: Die Prüfgleichung gilt fuer die Felder der Stufe 0 (U = Felder, Y = ihre Ströme); auf einen Strom als U angewandt (Re: Strom bei pi/6) ist sie bei pi/6 nicht loesbar (Rest 1), siehe oben.")

# ======================================================================================================= C
print("\n" + HDR + "\nC  Re-Loesungen: Aequivalenz unter Bestandssymmetrien, Z01-Treffer, s_b (K4)\n" + HDR)
def Wd(d0, x, trip, sRe, order, j): return fields(sRe * (d0 - x / 2.0), trip, order, j)
def lagefun(level, d0, sRe, order, j, trip):
    cvf = cv_F if level == "F" else cv_S
    def cvv(x): return cvf(Wd(d0, x, trip, sRe, order, j), trip)
    c0 = cvv(0.0)
    return lambda x: lage_of(cvv(x) - c0)[0]
def sig_cfg(d0, sRe, order, j, trip):
    W = Wd(d0, 0.03, trip, sRe, order, j); K = Kc(W)
    return (tuple(np.round(np.concatenate(W), 7)), tuple(np.round(np.concatenate(K), 7)))
TABC = []
t0 = time.time()
M_ODD = [m for m in range(1, 24, 2)]
for name, trip, l_ in DIRS:
    for m in M_ODD:
        d0 = m * PI / 12
        for sRe in (+1, -1):
            for order in ("g", "g^-1"):
                for j in range(3):
                    W = Wd(d0, 0.0, trip, sRe, order, j); sf = stF(W); sr = (1 if sRe * EPS * l_ > 0 else -1)
                    fF = lagefun("F", d0, sRe, order, j, trip); fS = lagefun("S", d0, sRe, order, j, trip)
                    hF = classify_hit(fF)[0]; hS = classify_hit(fS)[0]
                    aS = fS(X); aF = fF(X); sw, sk = sig_cfg(d0, sRe, order, j, trip)
                    TABC.append(dict(name=name, trip=trip, l=l_, m=m, sRe=sRe, order=order, j=j, sf=sf, sr=sr, pr=exact(sf), hF=hF, hS=hS, aF=aF, aS=aS, sw=sw, sk=sk))
print(f"  Aufzaehlung {len(TABC)} Konfigurationen (3 Richtungen x 12 delta0 x 2 s_Re x 2 Reihenfolgen x 3 Klassen j), Rechenzeit {time.time() - t0:.0f} s; delta0 = m pi/12 (m ungerade), delta(x) = delta0 - x/2")
REC = [t for t in TABC if t['pr']]
print(f"  Pruefgleichung exakt (x = 0): {len(REC)} von {len(TABC)} (alle ungeraden m, alle Richtungen, Reihenfolgen, Klassen, Vorzeichen)")
RE_C = [t for t in REC if t['m'] % 4 in (1, 3)]      # alle ungeraden m: Pruefgleichung ok
# Re-Phasenbedingung (Stufe 1, +-): 2 delta0 = +-pi/6 mod 2 pi/3  <=>  m = 1 mod 4 (+) oder m = 3 mod 4 (-)
RE_PLUS = [t for t in REC if t['m'] % 4 == 1]; RE_MINUS = [t for t in REC if t['m'] % 4 == 3]
print(f"  davon Re-Phasenbedingung Stufe 1 (2 delta0 = +pi/6 mod 2pi/3, d. h. m = 1 mod 4): {len(RE_PLUS)}; (2 delta0 = -pi/6, m = 3 mod 4): {len(RE_MINUS)}")
print("  Aequivalenzen: Felder-Signatur (S1: delta0 -> delta0 + 2 pi/3 ist j -> j-1 (gleiche Felder); S3: (s_Re, delta0) -> (-s_Re, -delta0) gleiche Felder) und Strom-Signatur (S2: delta0 -> delta0 + pi/3 ist j'-Wechsel der Stroeme):")
for lab, SET in (("m = 1 mod 4 (+)", RE_PLUS), ("m = 3 mod 4 (-)", RE_MINUS), ("beide", RE_PLUS + RE_MINUS)):
    nf = len({(t['name'], t['order'], t['sw']) for t in SET}); nk = len({(t['name'], t['order'], t['sk']) for t in SET})
    print(f"    {lab:18s}: {len(SET)} Konfigurationen; verschiedene Felder-Konfigurationen {nf}; verschiedene Strom-Konfigurationen {nk} (je Richtungssatz und Reihenfolge: {nf // 6} bzw. {nk // 6})")
print("  Zuordnung (Richtung N, g, s_Re = +1): m -> j -> Strom-Klasse j_eff (Gleichheit der Strom-Signatur mit der von (m=1, j=0, j_eff=0; sonst j_eff = 1, 2 nach der Signatur der m = 1-Konfigurationen)):")
ref = {}
for jj in range(3):
    t = [t for t in TABC if t['name'] == DIRS[0][0] and t['m'] == 1 and t['sRe'] == 1 and t['order'] == "g" and t['j'] == jj][0]; ref[t['sk']] = jj
for m in (1, 5, 9, 13, 17, 21, 3, 7, 11):
    row = []
    for jj in range(3):
        t = [t for t in TABC if t['name'] == DIRS[0][0] and t['m'] == m and t['sRe'] == 1 and t['order'] == "g" and t['j'] == jj][0]
        row.append(ref.get(t['sk'], "-"))
    print(f"      m = {m:2d} (delta0 = {m * 15:3d} Grad): j = 0,1,2 -> j_eff {row}")
print("  Z01-Treffer (Lage S oder F) unter den Re-verträglichen Konfigurationen (Pruefgleichung exakt UND Phasenbedingung Stufe 1), nach s_Re / sigma-Regel / Reihenfolge / m mod 4 / j_eff:")
cH = Counter()
for t in RE_PLUS + RE_MINUS:
    jeff = None
    cH[(t['sRe'], t['order'], 'm mod 4 = %d' % (t['m'] % 4), 'sigma ok' if t['sf']['sg'] == t['sr'] else 'sigma falsch', 'Z01 S' if t['hS'] else ('Z01 F' if t['hF'] else 'kein Z01'))] += 1
for k_, v in sorted(cH.items(), key=str): print(f"      {k_}: {v}")
print("  Konfigurationen mit Z01 (Lage S) und sigma-Regel, s_Re = +1 (S6) [+G], Richtung N: Liste (m, order, j) und s_b:")
HITS = [t for t in RE_PLUS + RE_MINUS if t['hS'] and t['sf']['sg'] == t['sr']]
for t in [t for t in HITS if t['name'] == DIRS[0][0]]:
    print(f"      s_Re {t['sRe']:+d}, m = {t['m']:2d} ({t['m'] * 15} Grad), {t['order']}, j = {t['j']}: Lage S a(phi) = {t['aS']:+.8f}; s_b: {fmt_rows(rows_a(t['aS'], +1))}")
print("  Alle Richtungssaetze (N, G+, G-): Z01-Treffer (Lage S) mit sigma-Regel, nach (s_Re, m, order, j):")
for name, trip, l_ in DIRS:
    print(f"      {name:24s}: " + str(sorted({(t['sRe'], t['m'], t['order'], t['j']) for t in HITS if t['name'] == name})))
print("  Alle Z01-Treffer ohne die sigma-Regel (Re-verträglich, Lage S oder F):")
for name, trip, l_ in DIRS:
    print(f"      {name:24s}: S: " + str(sorted({(t['sRe'], t['m'], t['order'], t['j']) for t in RE_PLUS + RE_MINUS if t['name'] == name and t['hS']})) + " | F: " + str(sorted({(t['sRe'], t['m'], t['order'], t['j']) for t in RE_PLUS + RE_MINUS if t['name'] == name and t['hF']})))
print("  s_b ueber alle Treffer (Lage S, sigma-Regel): " + str(Counter(tuple((r[0], r[1]) for r in rows_a(t['aS'], +1)) for t in HITS)))
print("  Strom-Klassen der Treffer (Signatur-Gleichheit): " + str(len({(t['name'], t['order'], t['sk']) for t in HITS})) + " verschiedene (je Richtungssatz und Reihenfolge)")
print("  Prufung der Aequivalenz S2 (delta0 + pi/3 mit j -> j-1 gleiche Strom-Konfiguration): Treffer (m, j) und (m+4, j+1 mod 3) sind identisch?")
bad = 0; cnt = 0
for t in TABC:
    if t['name'] != DIRS[0][0] or t['sRe'] != 1: continue
    t2 = [u for u in TABC if u['name'] == t['name'] and u['sRe'] == 1 and u['order'] == t['order'] and u['m'] == (t['m'] + 4 - 1) % 24 + 1 and u['j'] == t['j']]
    # (m + 4) mit Umlauf; pruefe Gleichheit der Strom-Signatur bei passendem j-Wechsel
    cnt += 1
    cands = [u for u in TABC if u['name'] == t['name'] and u['sRe'] == 1 and u['order'] == t['order'] and u['m'] == ((t['m'] + 4 - 1) % 24) + 1 and u['sk'] == t['sk']]
    bad += (len(cands) == 0)
print(f"      {cnt} Konfigurationen geprueft; ohne Partner (delta0 + pi/3, anderes j, gleiche Strome): {bad}")

print("  Klasse j_eff der Strom-Konfiguration (Richtung N, +G, delta0 = pi/12 + (pi/3) n mit passendem j: gleiche Stroeme wie j = j_eff bei m = 1): Lage a(phi), Abstand zu Z01, Familie Z01 + 120 k, s_b:")
for order in ("g", "g^-1"):
    for sRe in (+1, -1):
        for jj in range(3):
            t = [u for u in TABC if u['name'] == DIRS[0][0] and u['m'] == 1 and u['sRe'] == sRe and u['order'] == order and u['j'] == jj][0]
            dz = wrap(t['aS'] - z01(X)); fam_ = [k for k in range(-1, 2) if abs(wrap(dz - 120 * k)) < 2e-6]
            fS = lagefun("S", PI / 12, sRe, order, jj, tN)
            print(f"      {order:4s} s_Re {sRe:+d} j_eff {jj}: a(phi) = {t['aS']:+10.6f}, a - Z01 = {dz:+9.4f} Grad, da/dx = {dadx(fS, X):+.4f}, Z01-Familie k = {fam_ if fam_ else '-'}, Z01 exakt {t['hS']}; s_b (Lage S): {fmt_rows(rows_a(t['aS'], +1))}")
print("  Zaehlung (Richtung N; +G und sigma-Regel: s_Re = +1, Familie '+', m = 1 mod 4): Re-verträgliche Strom-Klassen j_eff = 0,1,2 je Reihenfolge; exakte Z01-Treffer; Z01 modulo 120 Grad; s_b = +1 / -1 / keiner:")
for order in ("g", "g^-1"):
    cls = [[u for u in TABC if u['name'] == DIRS[0][0] and u['m'] == 1 and u['sRe'] == 1 and u['order'] == order and u['j'] == jj][0] for jj in range(3)]
    ex_ = sum(t['hS'] for t in cls); fm = sum(1 for t in cls if abs(wrap(wrap(t['aS'] - z01(X)) - 120 * round(wrap(t['aS'] - z01(X)) / 120))) < 2e-6)
    sbs = [tuple(r[0] for r in rows_a(t['aS'], +1)) for t in cls]
    print(f"      {order:4s}: 3 Klassen; exakte Z01-Treffer {ex_}; Z01 mod 120 Grad {fm}; s_b je Klasse {sbs}")

# ======================================================================================================= D
print("\n" + HDR + "\nD  Kontrolle gegen H449 (k679): Konfiguration delta = pi/12 (m = 1), g, +G, j = 0\n" + HDR)
for name, trip, l_ in DIRS:
    W0 = Wd(PI / 12, 0.0, trip, +1, "g", 0); W1 = Wd(PI / 12, X, trip, +1, "g", 0)
    s0, s1 = stF(W0), stF(W1)
    fS = lagefun("S", PI / 12, +1, "g", 0, trip); hS, mvS, mdS = classify_hit(fS); aS = fS(X)
    # Strom-Ebene der Pruefgleichung (Form S an echten K) = Feld-Ebene
    K0 = Kc(W0); sS = pgY([K0[2], K0[0], -K0[1]])
    dd = PI / 12 - X / 2
    print(f"  {name:24s}: x = 0: Rest {s0['rest']:.1e}, lam {s0['lam']:+.4f}; Ebene S (echte K): Rest {sS[0]:.1e}, lam {sS[1]:+.4f} (Differenz {abs(sS[1] - s0['lam']) + abs(sS[0] - s0['rest']):.1e}); x = phi: Rest {s1['rest']:.6f} (|cos 6 delta(phi)| = {abs(math.cos(6 * dd)):.6f}); Lage S a(phi) = {aS:+.8f} (Z01 = {z01(X):+.8f}), da/dx = {dadx(fS, X):+.6f}, Treffer {hS} (max Abw. {mvS:.1e}/{mdS:.1e}); s_b: {fmt_rows(rows_a(aS, +1))}")
print(f"  H449-Zahlen (Wert aus k679_out.txt): Rest bei x = phi: 0,118; Lage -31,1338 Grad; Z01 = {z01(X):.4f} Grad. Hier Rest N (x=phi): {stF(Wd(PI / 12, X, tN, +1, 'g', 0))['rest']:.4f}.")
n36 = 0; n72 = 0
for name, trip, l_ in DIRS:
    for d0name, d0 in (("pi/12", PI / 12), ("pi/6", PI / 6)):
        for order in ("g", "g^-1"):
            for sRe in (+1, -1):
                for j in range(3):
                    s = stF(fields(sRe * d0, trip, order, j)); n72 += 1; n36 += exact(s)
print(f"  H449-Zaehlung (3 Richtungen x delta in {{pi/12, pi/6}} x 2 Reihenfolgen x 2 s_Re x 3 j = {n72}): Pruefgleichung exakt in {n36}  (H449: 36 von 72, alle bei pi/12, 0 bei pi/6)")
print("\nEnde k682.")
