"""k677 (H447): Legt der Bestand die Reihenfolge der Re-Stroeme (g oder g^-1) und damit die Klasse j fest? T1-T5 gemaess Vorab_H447.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k677_reihenfolge_re_h447.py > k677_out.txt
Baut auf k676 (H446) auf: die Definitionen von k676 (bis zur Zeile 'tN = N3; tG = G3', also k552/k661/k517/k664 und k676-Hilfsfunktionen) werden per exec ohne deren Ausgaben geladen
(Pfad relativ zu diesem Ordner: ../strom_gerade_sa_h446/k676_strom_gerade_sa_h446.py). Hilfsfunktionen aus k676: Re_fields, cv_F, cv_S, lage_of, classify_hit, rows_a, fmt_rows, nprime, fields, Jcur, best_rest, pg, sig_of.
Annahmen (die Vorab-Notiz legt sie nicht fest; wie in k676):
  (A1) Geladene Kette (Im): U_k = u(2 pi (pos(k)+jI)/3 - dI, n_k), dI = +pi/12, Reihenfolge g, jI = 0. n_k = kanonisch (e1,e2,e4) (Lage (N)); T5(d) alle 1344 (N)-Faelle.
  (A2) Strom J_k = [U_{k+1}, U_{k+2}] (Kopie k <-> Kante gegenueber, H263/H264), roh; Richtung n'_k = n_{k+1} x n_{k+2}/|.|.
  (A3) Re-Feld V_k = u(2 pi (pos(k)+j)/3 - sRe*dc, n'_k); +G <=> sRe = +1; 'kap 2' = dc = pi/6 - x (Fluss-literal), 'kap 1' = dc = (pi/6 - x)/2 (k664-Lesart); Namensgebung unveraendert gegenueber k676/H446.
  (A4) Lage a(x): Ebene F = Kopien-Vektor aus Feldkomponenten (cv_F), Ebene S = Kantenstroeme [V_a,V_b] entlang n'_a x n'_b (cv_S); a = lage_of(c(x) - c(0)); Ziel Z01 = -30 Grad - x/2;
      Treffer = max|a-Z01| < 2e-6 auf dem x-Raster und |da/dx + 1/2| < 2e-5 (classify_hit, wie k676). s_b-Fit wie k667 rows_a (sIm = +1, S8 c>0), 'Basis'/'Partner' nur bei exakten Winkeln, sonst 'passt(0,01)'.
  (A5) Zuordnung Kopie <-> Kante (H263): 'gegenueber' = Komponenten (c01,c12,c02) <- (V_2,V_0,V_1) (Bestand); 'Kante k' = (d2,d0,d1); 'Kante k+1' = (d1,d2,d0) (wie k676 T5(c) 'Kante k' / 'verschoben').
  (A6) S6 = +G (sRe = +1); H264 'Kommutator zyklisch in g-Folge' = Re-Reihenfolge g (positions {0,1,2}); Partner einer Konfiguration (Ebene, kap, sRe, Reihenf., j) = (Ebene, kap, -sRe, umgekehrte Reihenf., j'), j' gesucht.
  (A7) Gleichheit 'komponentenweise' = Rest ||A-B||/||A|| < 1e-9 an x = 0 und auf dem x-Raster (max). Vier Groessen: Feld (16 Komp. je Ort), cv (Feld- bzw. Stromebenen-Vektor), Lage a, Konjugation K = diag(1_8,-1_8) auf dem Feld.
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
tN = N3; npN = nprime(tN); casesN = list(cases(NONCOL))
HDR = "=" * 124
GRID = [0.0] + list(XGRID)
CFGS = [(lev, kap, sRe, order, j) for lev in ("F", "S") for kap in (2, 1) for sRe in (+1, -1) for order in ("g", "g^-1") for j in range(3)]
Kc = np.concatenate([np.ones(8), -np.ones(8)])          # Konjugation K = diag(1_8, -1_8)
def Vf(x, npr, sRe, kap, order, j): return np.array(Re_fields(x, npr, sRe, kap, order, j))   # (3,16)
def cvf(lev, V, npr): return (cv_F if lev == "F" else cv_S)(V, npr)
def rel(a, b): return float(nrm(a - b) / max(nrm(a), 1e-30))
def lagefun(lev, kap, sRe, order, j, npr, assign="gegenueber"):
    cvx = cv_F if lev == "F" else cv_S
    def cvv(x): return cvx(Re_fields(x, npr, sRe, kap, order, j), npr)
    c0 = cvv(0.0)
    def f(x):
        d_ = cvv(x) - c0
        if assign == "Kante k": d_ = np.array([d_[2], d_[0], d_[1]])
        elif assign == "Kante k+1": d_ = np.array([d_[1], d_[2], d_[0]])
        return lage_of(d_)[0]
    return f
def kdesc2(r): return f"{r:.2e}"
print(HDR); print("H447 (k677)  Reihenfolge der Re-Stroeme: T1-T5 gemaess Vorab_H447.md (ohne Urteil)"); print(HDR)
print("Annahme: (A1) Im (N) kanonisch, dI = +pi/12, g, jI = 0; (A2) J_k = [U_k+1, U_k+2], n'_k = n_k+1 x n_k+2; (A3) Re V_k = u(2 pi (pos+j)/3 - sRe*dc, n'_k), +G <=> sRe = +1; dc = pi/6 - x ('kap 2') bzw. (pi/6 - x)/2 ('kap 1');")
print("Annahme: (A4) Lage a(x) aus Feldebene F (cv_F) oder Stromebene S (cv_S), Ziel Z01 = -30 Grad - x/2, Treffer wie k676 (2e-6 / 2e-5), s_b-Fit rows_a (sIm +1, S8 c>0);")
print("Annahme: (A5) Zuordnung Kopie<->Kante: gegenueber (Bestand, H263) = (V_2,V_0,V_1); Kante k = (d2,d0,d1); Kante k+1 = (d1,d2,d0); (A6) S6 = +G (sRe +1), H264 = Re-Reihenfolge g; (A7) Gleichheit = Rest < 1e-9 an x = 0 und auf dem x-Raster.")
print(f"x = phi = {X:.10f} rad = {deg(X):.5f} Grad; Z01(phi) = {z01(X):.6f} Grad; x-Raster {len(GRID)} Punkte (x = 0 und {len(XGRID)} Punkte 0.03..0.05 + Sonderpunkte); (N)-Faelle {len(casesN)}")
print(f"n'_k (kanonisch, Index mit Vorzeichen) = {[int(np.argmax(np.abs(v[:8]))) * int(np.sign(v[int(np.argmax(np.abs(v[:8])))])) for v in npN]}; Kontrolle Basis passt {fits(BAS)}, B2 passt {fits(B2)}")
# Kontrolle K = Konjugation: Automorphismus der Multiplikation? antilinear bezueglich I = L(e8)-Phase?
rng = np.random.default_rng(1); okaut = True; mx = 0.0
for _ in range(20):
    a_, b_ = rng.normal(size=16), rng.normal(size=16); d_ = nrm(mul(Kc * a_, Kc * b_) - Kc * mul(a_, b_)); mx = max(mx, d_)
print(f"Kontrolle K = diag(1_8,-1_8): max |K(ab) - (Ka)(Kb)| ueber 20 Zufallspaare = {mx:.2e} (Automorphismus der Multiplikation: {mx < 1e-12}); K L(e8) K + L(e8) max = {np.abs(np.diag(Kc) @ Lm @ np.diag(Kc) + Lm).max():.2e}, "
      f"K L(e8) K - L(e8) max = {np.abs(np.diag(Kc) @ Lm @ np.diag(Kc) - Lm).max():.2e}")
fK = lambda x: u(2 * math.pi * 0.0 / 3 - 0.3, npN[0])
uu = u(0.7, npN[0]); print(f"Kontrolle K u(a, n) = u(-a, n): |K u(0.7,n) - u(-0.7,n)| = {nrm(Kc * uu - u(-0.7, npN[0])):.2e}")

# ======================================================================================================= T1
print("\n" + HDR + "\nT1  Identitaet (a): Partner (-sRe, umgekehrte Reihenfolge, j') je Konfiguration; Gleichheit von Feld, cv, Lage und von K(Feld) an x = 0 und auf dem Raster\n" + HDR)
print("Spalten je Konfiguration A = (Ebene, kap, sRe, Reihenf., j): fuer jede Groesse das j' mit kleinstem Rest (max ueber Raster) und der Rest. Groessen: Feld = alle 16 Komponenten je Ort; Re8 = nur erste 8 Komp.; K-Feld = K(Feld_A) gegen Feld_B;")
print("   cv = Vektor der Ebene (F: V_k . n'_k; S: Kantenstroeme) raw; dcv = cv(x) - cv(0); Lage = |a_A - a_B| in Grad (max ueber Raster x > 0).")
print("   Ebene kap sRe Reihenf. j | Feld j',Rest      | Re8 j',Rest       | K-Feld j',Rest    | cv j',Rest        | dcv j',Rest       | Lage j',max|da|   | Kontrolle G->-G (gleiche Reihenf.) bestes j',Rest(Feld)")
def partner_stats(lev, kap, sRe, order, j):
    rev = "g^-1" if order == "g" else "g"
    A = {x: Vf(x, npN, sRe, kap, order, j) for x in GRID}; res = {}
    cvA = {x: cvf(lev, A[x], npN) for x in GRID}; fA = lagefun(lev, kap, sRe, order, j, npN)
    for jp in range(3):
        B = {x: Vf(x, npN, -sRe, kap, rev, jp) for x in GRID}; cvB = {x: cvf(lev, B[x], npN) for x in GRID}; fB = lagefun(lev, kap, -sRe, rev, jp, npN)
        rf = max(rel(A[x], B[x]) for x in GRID); r8 = max(rel(A[x][:, :8], B[x][:, :8]) for x in GRID); rk = max(rel(A[x] * Kc, B[x]) for x in GRID)
        rc = max(rel(cvA[x], cvB[x]) for x in GRID); rd = max(rel(cvA[x] - cvA[0.0], cvB[x] - cvB[0.0]) if nrm(cvA[x] - cvA[0.0]) > 1e-12 else nrm(cvB[x] - cvB[0.0]) for x in GRID)
        rl = max(abs(wrap(fA(x) - fB(x))) for x in XGRID)
        res[jp] = dict(Feld=rf, Re8=r8, Kfeld=rk, cv=rc, dcv=rd, Lage=rl)
    ctrl = min(max(rel(A[x], Vf(x, npN, -sRe, kap, order, jp)) for x in GRID) for jp in range(3))
    cj = min(range(3), key=lambda jp: max(rel(A[x], Vf(x, npN, -sRe, kap, order, jp)) for x in GRID))
    return res, (cj, ctrl)
T1 = {}; MAPS = defaultdict(lambda: defaultdict(set))
for cfg in CFGS:
    res, ctrl = partner_stats(*cfg); T1[cfg] = (res, ctrl); lev, kap, sRe, order, j = cfg; cols = []
    for q in ("Feld", "Re8", "Kfeld", "cv", "dcv", "Lage"):
        jb = min(range(3), key=lambda jp: res[jp][q]); cols.append(f"{jb}, {res[jb][q]:.2e}")
        if res[jb][q] < (1e-9 if q != "Lage" else 1e-7): MAPS[q][cfg].add(jb)
        for jp in range(3):
            if res[jp][q] < (1e-9 if q != "Lage" else 1e-7): MAPS[q][cfg].add(jp)
    print(f"   {lev}     {kap}   {sRe:+d}  {order:6s}  {j} | " + " | ".join(f"{c:17s}" for c in cols) + f" | {ctrl[0]}, {ctrl[1]:.2e}")
print("Abbildung j -> j' (alle j' mit Rest < Schwelle; Schwelle 1e-9, Lage 1e-7 Grad) je Groesse:")
for q in ("Feld", "Re8", "Kfeld", "cv", "dcv", "Lage"):
    exact = {cfg: sorted(MAPS[q][cfg]) for cfg in CFGS if MAPS[q][cfg]}
    allj = Counter()
    for cfg, js in exact.items():
        allj[(cfg[4], tuple(js))] += 1
    print(f"  {q:6s}: Konfigurationen mit Partner (Rest < Schwelle): {len(exact)} von {len(CFGS)}; Verteilung (j, [j']): {dict(sorted(allj.items()))}")
    mapok = {}
    for cfg, js in exact.items():
        mapok.setdefault(cfg[4], set()).add(tuple(js))
    print(f"          j -> j' je j ueber alle Ebenen/kap/Reihenfolgen: " + "; ".join(f"{k} -> {sorted(v)}" for k, v in sorted(mapok.items())))
print("  Schluss T1 (Zahlen): j' = (-j) mod 3 ist die Abbildung des Feldes (K-Feld); Rest 0 bedeutet: K(Feld(sRe, g, j)) = Feld(-sRe, g^-1, -j) komponentenweise; alle 48 Konfigurationen siehe Zeilen oben.")
# Operator-Tests
print("Operator-Tests (x = 0 und Raster, kanonisch (N)):")
for kap in (2, 1):
    for sRe in (+1, -1):
        for order in ("g", "g^-1"):
            rev = "g^-1" if order == "g" else "g"
            for j in range(3):
                jp = (-j) % 3
                rk = max(rel(Vf(x, npN, sRe, kap, order, j) * Kc, Vf(x, npN, -sRe, kap, rev, jp)) for x in GRID)
                rg = max(rel(Vf(x, npN, sRe, kap, order, j), Vf(x, npN, -sRe, kap, order, j)) for x in GRID)          # nur G -> -G, gleiches j
                rp = max(rel(Vf(x, npN, sRe, kap, order, j)[[0, 2, 1]], Vf(x, npN, sRe, kap, rev, j)) for x in GRID)  # Ortspermutation 1<->2 gegen Reihenfolge-Umkehr bei gleichem sRe, j
                rp2 = max(rel(Vf(x, npN, sRe, kap, order, j)[[0, 2, 1]], Vf(x, npN, sRe, kap, rev, j)[[0, 1, 2]] * 1.0) for x in GRID)
                if j == 0 and sRe == 1: print(f"   kap {kap}, {order:5s} -> Umkehr: K-Feld(sRe,{order},j={j}) vs Feld(-sRe,{rev},-j={jp}): Rest {rk:.2e} | nur G->-G, gleiche Reihenf., gleiches j: Rest {rg:.3f} | Ortspermutation (1 2) statt Reihenfolge-Umkehr: Rest {rp:.3f}")
# Reihenfolge-Umkehr allein = Ortspermutation der Phasen, aber Richtungen n'_k bleiben am Ort: Phasenbild
print("Phasen am Ort k (Grad, bezueglich n'_k) bei x = 0: (sRe, Reihenf., j) -> (phi_0, phi_1, phi_2):")
for sRe in (+1, -1):
    for order in ("g", "g^-1"):
        print("   " + "; ".join(f"({sRe:+d},{order},{j}): " + str([round(field_params(Vf(0.0, npN, sRe, 2, order, j)[k], npN[k])[1], 3) for k in range(3)]) for j in range(3)))
# T1 Strom (Kommutator) unter K: cv_S aus K(V) gleich cv_S(V), weil K Automorphismus und cv_S die Realteile nimmt -> numerisch pruefen
rr = 0.0
for cfg in CFGS:
    lev, kap, sRe, order, j = cfg
    for x in GRID:
        V = Vf(x, npN, sRe, kap, order, j); rr = max(rr, nrm(cv_S(V * Kc, npN) - cv_S(V, npN)), nrm(cv_F(V * Kc, npN) - cv_F(V, npN)))
print(f"Kontrolle: cv_F und cv_S sind invariant unter K (max |cv(KV) - cv(V)| ueber 48 Konfigurationen und Raster) = {rr:.2e}")

# ======================================================================================================= T2
print("\n" + HDR + "\nT2  Reihenfolge aus S6 (+G): welche Reihenfolge trifft Z01, je Ebene, kap, j (Treffer: exakt auf dem Raster, da/dx = -1/2)\n" + HDR)
print("  Ebene | kap | sRe | Reihenf. | j | a(phi) [Grad] | a - Z01     | da/dx(phi) | max|a-Z01| Raster | Treffer")
HITS = {}
for cfg in CFGS:
    lev, kap, sRe, order, j = cfg; f = lagefun(lev, kap, sRe, order, j, npN); hit, mv, md = classify_hit(f); HITS[cfg] = (hit, f(X), dadx(f, X), mv)
    if sRe == +1 or hit: print(f"  {lev}     | {kap}   | {sRe:+d}  | {order:6s}   | {j} | {f(X):+12.6f}  | {wrap(f(X) - z01(X)):+11.6f} | {dadx(f, X):+10.7f} | {mv:10.2e}        | {hit}")
hl = [c for c, v in HITS.items() if v[0]]
print(f"  Treffer insgesamt (48 Konfigurationen): {hl}")
for lev in ("F", "S"):
    for sRe in (+1, -1):
        print(f"  Ebene {lev}, {'+G' if sRe > 0 else '-G'}: Treffer-Konfigurationen (kap, Reihenf., j) = {[(c[1], c[3], c[4]) for c in hl if c[0] == lev and c[2] == sRe]}")
print("  H264 'Kommutator zyklisch in g-Folge' (Re-Reihenfolge g) gegen S6 (+G): Ebene S -> " + str([(c[1], c[3], c[4]) for c in hl if c[0] == "S" and c[2] == +1]) + "; Ebene F -> " + str([(c[1], c[3], c[4]) for c in hl if c[0] == "F" and c[2] == +1]))
print("  Pruefung Reihenfolge nur durch S6 erzwungen? Je Ebene, +G, jede (kap, j): nur eine Reihenfolge trifft:")
for lev in ("F", "S"):
    for kap in (2, 1):
        for j in range(3):
            o = [c[3] for c in hl if c[0] == lev and c[1] == kap and c[2] == +1 and c[4] == j]
            if o: print(f"      Ebene {lev}, kap {kap}, +G, j {j}: treffende Reihenfolge {o}")
print("  Zusammenhang mit T1: Treffer (S, 1, +G, g, 0) und (S, 1, -G, g^-1, 0) bzw. (F, 2, -G, g, 0) und (F, 2, +G, g^-1, 0) sind K-Partner (j' = -j); die Ebene legt fest, welcher Partner +G traegt.")

# ======================================================================================================= T3
print("\n" + HDR + "\nT3  Klasse j gegen Zuordnung Kopie k <-> Kante (gegenueber, Kante k, Kante k+1): Lage, Treffer, und Rest gegen (gegenueber, j')\n" + HDR)
ASS = ("gegenueber", "Kante k", "Kante k+1")
print("  Je (Ebene, kap, sRe, Reihenf.): Zuordnung / j -> a(phi) [Grad] (a - Z01 in Klammern, T = Treffer)")
for lev in ("F", "S"):
    for kap in (2, 1):
        for sRe in (+1, -1):
            for order in ("g", "g^-1"):
                row = []
                for asg in ASS:
                    cells = []
                    for j in range(3):
                        f = lagefun(lev, kap, sRe, order, j, npN, asg); hit, mv, md = classify_hit(f)
                        cells.append(f"{f(X):+9.3f}({wrap(f(X) - z01(X)):+8.3f}){'T' if hit else ' '}")
                    row.append(f"{asg:10s} j0,1,2: " + " ".join(cells))
                print(f"  Ebene {lev} kap {kap} {sRe:+d} {order:5s} | " + " | ".join(row))
print("  Rest der cv-Vektoren (raw und Differenz, max ueber x-Raster): Zuordnung a mit j gegen (gegenueber) mit j'; Rest 0 bei welchem Paar?")
def cvv_assign(lev, kap, sRe, order, j, asg, x):
    d = cvf(lev, Vf(x, npN, sRe, kap, order, j), npN)
    if asg == "Kante k": return np.array([d[2], d[0], d[1]])
    if asg == "Kante k+1": return np.array([d[1], d[2], d[0]])
    return d
T3MAP = defaultdict(set); T3SH = defaultdict(set)
print("  Ebene kap sRe Reihenf. | Zuordnung    j -> j' (Rest raw)  | j -> j' (Rest Differenz)")
for lev in ("F", "S"):
    for kap in (2, 1):
        for sRe in (+1, -1):
            for order in ("g", "g^-1"):
                for asg in ASS[1:]:
                    cr = []; cd = []
                    for j in range(3):
                        best = None; bestd = None
                        for jp in range(3):
                            rr_ = max(rel(cvv_assign(lev, kap, sRe, order, jp, "gegenueber", x), cvv_assign(lev, kap, sRe, order, j, asg, x)) for x in GRID)
                            dd_ = max(nrm((cvv_assign(lev, kap, sRe, order, jp, "gegenueber", x) - cvv_assign(lev, kap, sRe, order, jp, "gegenueber", 0.0)) - (cvv_assign(lev, kap, sRe, order, j, asg, x) - cvv_assign(lev, kap, sRe, order, j, asg, 0.0))) for x in GRID)
                            if best is None or rr_ < best[1]: best = (jp, rr_)
                            if bestd is None or dd_ < bestd[1]: bestd = (jp, dd_)
                        cr.append(f"{j}->{best[0]} ({best[1]:.1e})"); cd.append(f"{j}->{bestd[0]} ({bestd[1]:.1e})")
                        if best[1] < 1e-9: T3MAP[(lev, asg)].add((j, best[0])); T3SH[(order, sRe, asg)].add((best[0] - j) % 3)
                    print(f"  {lev}     {kap}   {sRe:+d}  {order:5s}  | {asg:10s}   {'  '.join(cr)}  | {'  '.join(cd)}")
print("  Verschiebung s = (j' - j) mod 3 mit Rest 0 gegen 'gegenueber' (alle Ebenen, kap; je Reihenfolge, sRe, Zuordnung; eine Zahl = einheitlich):")
for key, v in sorted(T3SH.items()): print(f"    Reihenf. {key[0]:5s}, sRe {key[1]:+d}, {key[2]:10s}: s = {sorted(v)}")
print("  Gemeint: (Zuordnung, j) hat denselben cv-Vektor (Rest 0) wie (gegenueber, j' = j + s mod 3); j und Zuordnung sind damit nicht getrennt unterscheidbar (Feld- und Stromebene, alle kap, sRe, Reihenf.).")
print("  Treffer ueber alle 3 x 48 = 144 Konfigurationen (Z01 exakt):")
H3 = []
for lev in ("F", "S"):
    for kap in (2, 1):
        for sRe in (+1, -1):
            for order in ("g", "g^-1"):
                for j in range(3):
                    for asg in ASS:
                        f = lagefun(lev, kap, sRe, order, j, npN, asg); hit, mv, md = classify_hit(f)
                        if hit: H3.append((lev, kap, sRe, order, j, asg))
for h_ in H3: print("    Treffer:", h_)
print(f"    Anzahl {len(H3)}; mit +G: {[h for h in H3 if h[2] == +1]}")

# ======================================================================================================= T4
print("\n" + HDR + "\nT4  Gesamtergebnis: S6 (+G), Ebene S, H263 (gegenueber), H264 (g-Folge): verbleibende Konfigurationen, Lage, da/dx, s_b (exakt und Toleranz 0,01), Nachbarn\n" + HDR)
def row_desc(cfg, asg="gegenueber"):
    lev, kap, sRe, order, j = cfg; f = lagefun(lev, kap, sRe, order, j, npN, asg); hit, mv, md = classify_hit(f); a = f(X); rs = rows_a(a, +1)
    return a, dadx(f, X), hit, rs
print("  Alle Konfigurationen (S, kap, +G, g, j) mit gegenueber:")
print("  Ebene | kap | Reihenf. | j | a(phi) [Grad] | a - Z01 | da/dx | Treffer | s_b-Fit (exakt / Toleranz 0,01)")
for kap in (2, 1):
    for j in range(3):
        a, da, hit, rs = row_desc(("S", kap, +1, "g", j)); print(f"  S     | {kap}   | g        | {j} | {a:+12.6f} | {wrap(a - z01(X)):+10.6f} | {da:+9.6f} | {str(hit):5s} | {fmt_rows(rs)}")
print("  Zum Vergleich ohne H264 (beide Reihenfolgen), S6 und Ebene S:")
for kap in (2, 1):
    for order in ("g", "g^-1"):
        for j in range(3):
            a, da, hit, rs = row_desc(("S", kap, +1, order, j)); print(f"  S     | {kap}   | {order:6s}   | {j} | {a:+12.6f} | {wrap(a - z01(X)):+10.6f} | {da:+9.6f} | {str(hit):5s} | {fmt_rows(rs)}")
print("  Zusammenfassung T4 (S6, Ebene S, H263 gegenueber, H264 g):")
res4 = [(kap, j, row_desc(("S", kap, +1, "g", j))) for kap in (2, 1) for j in range(3)]
hit4 = [(kap, j) for kap, j, r in res4 if r[2]]; print(f"    Treffer: {hit4}")
for kap, j, (a, da, hit, rs) in res4:
    if rs: print(f"    nichtleerer s_b-Fit: kap {kap}, j {j}: a = {a:+.6f}, da/dx = {da:+.7f}, {'Treffer' if hit else 'kein Z01-Treffer'}: {fmt_rows(rs)}")
print(f"    exakte Partner (s_b = -1 mit Winkeln exakt, 'Partner') unter S6/Ebene S/g: {[(kap, j) for kap, j, r in res4 if any(x[0] == -1 and x[1] == 'Partner' for x in r[3])]}")
print(f"    Toleranz-Partner (s_b = -1, passt 0,01): {[(kap, j) for kap, j, r in res4 if any(x[0] == -1 and x[1] == 'passt(0,01)' for x in r[3])]}")
print("  Nachbarn: j = 2-Nachbar von (S, 1, +G, g, 0) und die Zuordnungen Kante k / Kante k+1 (T3) in dieser Kette:")
for asg in ASS:
    for j in range(3):
        a, da, hit, rs = row_desc(("S", 1, +1, "g", j), asg); print(f"    S, kap 1, +G, g, j {j}, {asg:10s}: a = {a:+12.6f}, da/dx = {da:+9.6f}, a - Z01 = {wrap(a - z01(X)):+10.6f}, Treffer {hit}, s_b: {fmt_rows(rs)}")
print("  Aequivalenz im Treffer-Zweig (S, kap 1, +G, g): (gegenueber, j=0) = (Kante k, j=1) = (Kante k+1, j=2) im Z01-Treffer (siehe Zeilen oben); (gegenueber, j=1/2) = Zeilen mit a - Z01 = +-120 Grad. H263 'gegenueber' + j = 0 und (Kante k, j = 1) sind dieselbe Lage.")
print("  sigma/Pruefgleichung: Re-Sektor an der Stromebene auf einer Fano-Geraden (k676 T2); hier unveraendert: (S, 1, +G, g, 0) ist die einzige Konfiguration mit Z01-Treffer unter S6, S, g.")

# ======================================================================================================= T5
print("\n" + HDR + "\nT5  Fallen\n" + HDR)
print("(a) Reihenfolge der geladenen Stroeme (H437 T4a) gegen Re-Reihenfolge: J_k des Im-Sektors (dI = +pi/12) mit Im-Reihenfolge g bzw. g^-1, Re auf n'_k (sRe, Reihenf., j, delta = pi/6), Rest 0 (positive Normierung) gegen J bzw. J^rev:")
for iorder in ("g", "g^-1"):
    U = fields(D_IM, tN, iorder, 0); J = Jcur(U); Jr = Jcur(U, rev=True)
    zJ = [(o, s, j) for o in ("g", "g^-1") for s in (+1, -1) for j in range(3) if (lambda r: r[1] < 1e-9 and r[0] > 1e-9)(best_rest(J, fields(s * PI6, npN, o, j)))]
    zR = [(o, s, j) for o in ("g", "g^-1") for s in (+1, -1) for j in range(3) if (lambda r: r[1] < 1e-9 and r[0] > 1e-9)(best_rest(Jr, fields(s * PI6, npN, o, j)))]
    ph = [round(field_params(J[k], npN[k])[1], 3) for k in range(3)]; r_, sg_, sol_ = sig_of(U)
    print(f"    Im-Reihenfolge {iorder:5s}: Phasen J_k {ph}; Rest-0-Re-Konfigurationen gegen J: {zJ}; gegen J^rev: {zR}; Pruefgleichung Im: Rest {r_:.2e}, sigma_lam {sg_:+d}, loesend {sol_}")
print("    Ueber alle 1344 (N)-Faelle (Im g bzw. g^-1): Rest-0-Re-Konfigurationen gegen J / J^rev (Verteilung):")
for iorder in ("g", "g^-1"):
    cJ = Counter(); cR = Counter()
    for trip in casesN:
        npr = nprime(trip); U = fields(D_IM, trip, iorder, 0); J = Jcur(U); Jr = Jcur(U, rev=True)
        cJ[tuple((o, s, j) for o in ("g", "g^-1") for s in (+1, -1) for j in range(3) if (lambda r: r[1] < 1e-9 and r[0] > 1e-9)(best_rest(J, fields(s * PI6, npr, o, j))))] += 1
        cR[tuple((o, s, j) for o in ("g", "g^-1") for s in (+1, -1) for j in range(3) if (lambda r: r[1] < 1e-9 and r[0] > 1e-9)(best_rest(Jr, fields(s * PI6, npr, o, j))))] += 1
    print(f"      Im {iorder}: gegen J {dict(cJ)}; gegen J^rev {dict(cR)}")
print("    Die Re-Reihenfolge der Z01-Treffer (T2) ist durch die Lage a(x) bestimmt (Re-Felder allein); die Im-Reihenfolge geht nur ueber J_k ein (s. o.) und ueber die s_b-Zeile (sIm).")
print("(b) g <-> g^-1 zugleich in beiden Sektoren (gemeinsamer Spiegel, H426): s_b muss gleich bleiben. (b1) Re-Reihenfolge umgekehrt bei fester +G und Im unveraendert; (b2) beide Sektoren gespiegelt: Re (-sRe, g^-1, -j) mit sIm = -1 (S8 c<0) und Im dI -> -dI, Reihenf. g^-1:")
print("    Ebene kap j | (b0) Ausgangs (sRe +1, g, j): a, s_b | (b1) (+1, g^-1, j): a, s_b | (b2) (-1, g^-1, -j), sIm +1: a, s_b | (b2') (-1, g^-1, -j), sIm -1 (S8 c<0): a, s_b")
for lev in ("F", "S"):
    for kap in (2, 1):
        for j in range(3):
            c0 = row_desc((lev, kap, +1, "g", j)); c1 = row_desc((lev, kap, +1, "g^-1", j)); c2 = row_desc((lev, kap, -1, "g^-1", (-j) % 3)); a2 = c2[0]
            c2m = rows_a(a2, -1)
            print(f"    {lev}     {kap}   {j} | {c0[0]:+9.3f} {fmt_rows(c0[3]) if c0[3] else 'keins':45.45s} | {c1[0]:+9.3f} {fmt_rows(c1[3]) if c1[3] else 'keins':45.45s} | {c2[0]:+9.3f} {fmt_rows(c2[3]) if c2[3] else 'keins':45.45s} | {fmt_rows(c2m) if c2m else 'keins'}")
print("    Im-Sektor unter Spiegel: Pruefgleichung (N): dI = +pi/12, g: sigma, loesend", sig_of(fields(D_IM, tN, "g"))[1:], "; dI = -pi/12, g^-1:", sig_of(fields(-D_IM, tN, "g^-1"))[1:], "; dI = +pi/12, g^-1:", sig_of(fields(D_IM, tN, "g^-1"))[1:], "; dI = -pi/12, g:", sig_of(fields(-D_IM, tN, "g"))[1:])
print("(c) Ebene F, kap 2 unter S6 (+G): Treffer, Reihenfolge, s_b, gegen Ebene S, kap 1:")
for cfg in (("F", 2, +1, "g^-1", 0), ("F", 2, +1, "g", 0), ("S", 1, +1, "g", 0)):
    a, da, hit, rs = row_desc(cfg); print(f"    {cfg}: a = {a:+.10f}, da/dx = {da:+.8f}, Treffer {hit}, s_b: {fmt_rows(rs)}")
fa = lagefun("F", 2, +1, "g^-1", 0, npN); fb = lagefun("S", 1, +1, "g", 0, npN)
print(f"    Lage F/2/+G/g^-1/0 gegen S/1/+G/g/0: max |Delta a| ueber Raster = {max(abs(wrap(fa(x) - fb(x))) for x in XGRID):.2e} Grad; cv-Rest siehe T1 (K-Partner nur innerhalb derselben Ebene und kap).")
print("    Ebene F verlangt unter +G die Reihenfolge g^-1, Ebene S die Reihenfolge g; H264 (g-Folge) trifft nur mit Ebene S (siehe T2).")
print("(d) Robustheit ueber 1344 (N)-Faelle: je Fall alle 48 Konfigurationen, Treffer (Z01 exakt) und s_b-Zeilen (wie oben), Verteilung der Treffer-Mengen; Rechenzeit gedruckt am Ende.")
t0 = time.time()
def hits_of(trip):
    npr = nprime(trip); out = []
    for cfg in CFGS:
        lev, kap, sRe, order, j = cfg; f = lagefun(lev, kap, sRe, order, j, npr)
        xs = (0.03, X, 0.05)
        ok = all(abs(wrap(f(x) - z01(x))) < 2e-6 for x in xs) and abs(dadx(f, X) + 0.5) < 2e-5
        if ok:
            rs = rows_a(f(X), +1); out.append((cfg, tuple((r[0], r[1]) for r in rs)))
    return tuple(out)
cntH = Counter(); cntS = Counter(); n_done = 0
for trip in casesN:
    hs = hits_of(trip); cntH[tuple(h[0] for h in hs)] += 1
    n_done += 1
print(f"    Fall-Mengen der Treffer (alle 1344 Faelle): {dict(cntH)}")
print(f"    Treffer mit +G und gegenueber, je Ebene: ", {k: sum(v for kk, v in cntH.items() for h in [kk] if k in [c for c in kk]) for k in sorted({c for kk in cntH for c in kk if c[2] == +1})})
print(f"    Anzahl der Faelle mit genau den vier H446-Treffern: {cntH.get((('F', 2, +1, 'g^-1', 0), ('F', 2, -1, 'g', 0), ('S', 1, +1, 'g', 0), ('S', 1, -1, 'g^-1', 0)), 0)} von {len(casesN)}; Rechenzeit {time.time() - t0:.1f} s")
print("    s_b der Treffer (kanonischer Fall): " + "; ".join(f"{c}: {fmt_rows(row_desc(c)[3])}" for c in hl))
# K-Identitaet ueber alle 1344 Faelle (Feld)
bad = 0; mxr = 0.0
for trip in casesN:
    npr = nprime(trip)
    for kap in (2, 1):
        for sRe in (+1, -1):
            for order in ("g", "g^-1"):
                rev = "g^-1" if order == "g" else "g"
                for j in range(3):
                    for x in (0.0, X):
                        r = rel(Vf(x, npr, sRe, kap, order, j) * Kc, Vf(x, npr, -sRe, kap, rev, (-j) % 3)); mxr = max(mxr, r); bad += r > 1e-9
print(f"    K-Identitaet K(Feld(sRe,g,j)) = Feld(-sRe,g^-1,-j) ueber 1344 Faelle x 24 Kombinationen x 2 Punkte: Ausnahmen {bad}, max Rest {mxr:.2e}")
print("\nEnde k677.")
