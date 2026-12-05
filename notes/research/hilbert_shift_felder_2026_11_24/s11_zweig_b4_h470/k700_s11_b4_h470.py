"""k700 (H470): Ist die Zweig-Rolle von S11 (sigma_Re = sigma_Im, H378) dieselbe Wahl wie die relative Orientierung sigma_rel in B4 (H461)?  Teile A-D gemaess Vorab_H470.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k700_s11_b4_h470.py > k700_out.txt
Importe (exec der Definitionen ohne deren Ausgaben): k691 (../hand_g_orientierung_h461/) bis vor dem Hauptteil: u, Gm, mul, cross, TRIPS (1344 (N)-Tripel), tN, Re_f, Im_f, Cm, autom, both, n664 (k664: rows, X) ...
Definitionen (exakt uebernommen):
  sigma_X (H378, k606 `sl`): Pruefgleichung [Y,Y] = sigma*lambda (2G) Y mit Y = [U_a,U_b]/2 auf den Kanten {0,1},{0,2},{1,2}, J-Matrizen und cf wie in k606;
     sigma*lambda = (L.R)/(R.R) bei sigma = +1 in R; Rest^2 = 1 - (L.R)^2/((L.L)(R.R)); sigma_X := sign(sigma*lambda).  (In H460/H461 heisst diese Groesse sigma_P.)
  epsilon_X (H461, k691): Drehsinn der Phase an den Richtungen: Feld u(2 pi (eps m + j)/3 - s*delta, n_m); Im: Im_f(eps, delta, trip) (j = 0, s = +1); Re: Re_f(eps, j, s, d0, trip).
     sigma_rel = eps_R * eps_I.  (In k691/H461 heisst eps_X dort auch 'sigma_Re, sigma_Im'; hier zur Unterscheidung eps_X.)
  Lage l = +1 (N: nicht-kollineare Tripel), l = -1 (G: Geraden), wie k606 (sigma*lambda = 2 l sin 6 delta).
"""
import contextlib, io, itertools, math, os, time
from collections import Counter, defaultdict
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); base = os.path.join(HERE, "..")
t_start = time.time()
def load_pre(path, marker, name):
    s = open(path).read(); s = s[:s.index(marker)]
    ns = {"__name__": name, "__file__": path}
    cwd = os.getcwd(); os.chdir(os.path.dirname(path))
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(s, name, "exec"), ns)
    os.chdir(cwd); return ns
n691 = load_pre(os.path.join(base, "hand_g_orientierung_h461", "k691_hand_g_orientierung_h461.py"), 'print(HDR); print("H461 (k691)', "k691pre")
n690 = n691  # k691 re-exportiert k690-Namen
u, Gm, mul, cross = n691["u"], n691["Gm"], n691["mul"], n691["cross"]
TRIPS, tN, Re_f, Im_f, Cm, autom, both, mx = n691["TRIPS"], n691["tN"], n691["Re_f"], n691["Im_f"], n691["Cm"], n691["autom"], n691["both"], n691["mx"]
resid_Y, loes, EDGES, n664 = n691["resid_Y"], n691["loes"], n691["EDGES"], n691["n664"]
PI = math.pi; HDR = "=" * 150
PHI = 0.0395773407                       # x = phi (Datenwert, wie k606)
DI = PI / 12
np.set_printoptions(linewidth=200, suppress=True, precision=6)
def pm(x): return f"{int(x):+d}"

# ---------------------------------------------------------------- H378-Pruefgleichung (Port von k606 `sl`, mit k606-Kantenreihenfolge)
EDG = [(0, 1), (0, 2), (1, 2)]
def jm(e):
    m = np.zeros((3, 3), complex); m[e[0], e[1]] = 1j; m[e[1], e[0]] = -1j; return m
JJ = [jm(e) for e in EDG]
PAIRS = [(a, b) for a in range(3) for b in range(3) if a != b]
CF = {q: [np.trace((1j * JJ[g]).conj().T @ (JJ[q[0]] @ JJ[q[1]] - JJ[q[1]] @ JJ[q[0]])) / 2 for g in range(3)] for q in PAIRS}
G2 = 2 * Gm
def sl(U):
    """(sigma*lambda, Rest^2) wie k606 sl: L = [Y_q1,Y_q2], R = sum_g cf (2G) Y_g, Y_e = [U_a,U_b]/2"""
    Y = [cross(U[a], U[b]) for (a, b) in EDG]
    GY = [G2 @ y for y in Y]
    L = np.concatenate([mul(Y[a], Y[b]) - mul(Y[b], Y[a]) for (a, b) in PAIRS])
    R = np.concatenate([sum(float(np.real(CF[q][g])) * GY[g] for g in range(3)) for q in PAIRS])
    lr = float(L @ R); rr = float(R @ R); ll = float(L @ L)
    return lr / rr, 1.0 - lr * lr / (ll * rr)
def field(eps, j, s, d, trip): return [u(2 * PI * (eps * m + j) / 3 - s * d, trip[m]) for m in range(3)]

# ---------------------------------------------------------------- Lagen N und G (wie k606)
E = [np.eye(16)[i] for i in range(16)]
def idx(v): return int(np.argmax(np.abs(v)))
lines = sorted({tuple(sorted((a, b, idx(mul(E[a], E[b]))))) for a in range(1, 8) for b in range(1, 8) if a != b})
noncol = [t for t in itertools.combinations(range(1, 8), 3) if t not in lines]
def cases(trips): return [tuple(sg[k] * E[perm[k]] for k in range(3)) for t in trips for perm in itertools.permutations(t) for sg in itertools.product((1, -1), repeat=3)]
cN, cG = cases(noncol), cases(lines)
def key(tr): return tuple(tuple(np.round(x[:8]).astype(int)) for x in tr)
setN = {key(t) for t in cN}; setT = {key(t) for t in TRIPS}
print(HDR); print("H470 (k700)  Zweig-Rolle von S11 (sigma_Re = sigma_Im, H378) gegen relative Orientierung sigma_rel (H461); Teile A-D gemaess Vorab_H470.md (ohne Urteil)"); print(HDR)
print(f"Importzeit {time.time() - t_start:.0f} s. Fano-Geraden {lines}; Konfigurationen (N) {len(cN)}, (G) {len(cG)} (k606: 1344, 336); (N) gleich k691-TRIPS als Menge: {setN == setT}.")
print("Definitionen: sigma_X := sign(sigma*lambda) der Pruefgleichung (H378 k606 sl, = sigma_P in H460/H461); eps_X := Drehsinn der Phasen (H461). Feld u(2 pi (eps m + j)/3 - s delta, n_m).")
# Kontrolle gegen k606 (Zahlen aus k606_out.txt)
dE, dNm, dNp = DI - PHI, PI / 6 - PHI, PI / 6 + PHI
t0 = tN
print("Z1 Kontrolle gegen k606_out.txt (kanonisch (e1,e2,e4), eps = +1, j = 0, s = +1): sigma*lambda, Rest^2")
for nm, d, ref in (("pi/12 - phi (Im)", dE, (1.9438753084, 0.0553371964)), ("pi/6 - phi (Re)", dNm, (0.4704771891, 0.9446628036)), ("pi/6 + phi (Re verworfen)", dNp, (-0.4704771891, 0.9446628036))):
    v = sl(field(1, 0, 1, d, t0)); print(f"    {nm:28s}: {v[0]:+.10f}, {v[1]:.10f}   (k606 N: {ref[0]:+.10f}, {ref[1]:.10f}; Abw. {abs(v[0] - ref[0]):.1e}, {abs(v[1] - ref[1]):.1e})")
g0 = cG[0]
vG = sl(field(1, 0, 1, dE, g0)); print(f"    erste G-Konfiguration, pi/12 - phi: {vG[0]:+.10f}, {vG[1]:.10f}   (k606 G: -1.9438753084, 0.0553371964)")
# Kontrolle gegen k517 resid_Y / loes (sigma_P) am Baumpunkt
print(f"    k517 loes (sigma_P) am Baumpunkt delta = pi/12, eps = +1: {loes(n691['currents'](field(1, 0, 1, DI, t0)))}  (sigma*lambda dort: {sl(field(1, 0, 1, DI, t0))[0]:+.6f})")

# ================================================================================================================ A
print("\n" + HDR + "\nA  Beziehung sigma_X <-> eps_X je Sektor ueber alle Konfigurationszeilen (Lagen N, G; Kopien = Zuordnung j und Reihenfolge eps; Zeitvorzeichen s; delta-Zweig)\n" + HDR)
DELTAS = [("Im: pi/12 - phi", dE), ("Im/Re: pi/12 (Baum)", DI), ("Re: pi/6 - phi", dNm), ("Re: pi/6 + phi", dNp), ("Re: 0,3", 0.3)]
store = {}                                    # (lage, label, eps, j, s) -> Liste (sigma*lambda, rest2) ueber alle Tripel
tA = time.time()
maxdev = {"sl": 0.0, "rest": 0.0}
rows = 0
for lname, lage, cs in (("N", +1, cN), ("G", -1, cG)):
    for lab, d in DELTAS:
        for eps in (1, -1):
            for j in range(3):
                for s in (1, -1):
                    vals = [sl(field(eps, j, s, d, tr)) for tr in cs]
                    store[(lname, lab, eps, j, s)] = vals
                    pred = 2 * lage * math.sin(6 * s * d); rpred = math.cos(6 * d) ** 2
                    maxdev["sl"] = max(maxdev["sl"], max(abs(v[0] - pred) for v in vals)); maxdev["rest"] = max(maxdev["rest"], max(abs(v[1] - rpred) for v in vals)); rows += len(vals)
print(f"A0 Zeilen gerechnet: {rows} (Lage x delta-Zweig x eps x j x s x Tripel); Rechenzeit {time.time() - tA:.0f} s")
print(f"A1 Formel sigma*lambda = 2 l sin(6 s delta), Rest^2 = cos^2(6 delta) (l = +1 N, -1 G) gegen ALLE Zeilen: max |Abw.| sigma*lambda {maxdev['sl']:.1e}, Rest^2 {maxdev['rest']:.1e}")
print("A2 sigma_X = sign(sigma*lambda) nach (Lage, delta-Zweig, s) und eps; Mengen der auftretenden Werte ueber alle j und alle Tripel:")
print(f"   {'Lage':4s} {'delta':22s} {'s':>3s} | eps=+1: sigma (Zeilen) | eps=-1: sigma (Zeilen) | eps-unabhaengig | = l*s*sign sin 6 delta")
indep = True; formula = True
for lname, lage in (("N", +1), ("G", -1)):
    for lab, d in DELTAS:
        for s in (1, -1):
            sets = {}
            for eps in (1, -1):
                c = Counter()
                for j in range(3):
                    for v in store[(lname, lab, eps, j, s)]: c[int(np.sign(round(v[0], 9)))] += 1
                sets[eps] = c
            ok = set(sets[1]) == set(sets[-1]) and len(sets[1]) == 1
            pr = int(lage * s * np.sign(math.sin(6 * d)))
            indep &= ok; formula &= (set(sets[1]) == {pr})
            print(f"   {lname:4s} {lab:22s} {pm(s):>3s} | {dict(sets[1])} | {dict(sets[-1])} | {ok} | {pm(pr)} {set(sets[1]) == {pr}}")
print(f"A3 Ergebnis: sigma_X ist in allen Zeilen eps_X-unabhaengig (und j-unabhaengig): {indep}; sigma_X = l * s * sign(sin 6 delta) in allen Zeilen: {formula}.")
# j- und eps-Abhaengigkeit der Zahl selbst (nicht nur des Vorzeichens)
spread = max(max(v[0] for v in store[k]) - min(v[0] for v in store[k]) for k in store)
cross_eps = max(abs(store[(l_, lab, 1, j, s)][i][0] - store[(l_, lab, -1, j2, s)][i][0]) for (l_, lab, e_, j, s) in list(store)[::7] if e_ == 1 for j2 in range(3) for i in range(0, len(store[(l_, lab, 1, j, s)]), 97))
print(f"A4 Zahlenwert: Streuung von sigma*lambda ueber Tripel innerhalb je (Lage, delta, eps, j, s): max {spread:.1e}; |sigma*lambda(eps=+1) - sigma*lambda(eps=-1)| (Stichprobe, alle j): max {cross_eps:.1e}")
print("   => eps_X (Drehsinn) und j (Kopie-Klasse) gehen in sigma_X nicht ein; sigma_X haengt nur an (Lage l, Zeitvorzeichen s, Winkel delta).")
# Zusatzlesart: s_X = eps_X (der Sektor wird als Ganzes konjugiert: K auf einem Sektor allein, (eps, s) -> (-eps, -s))
print("A5 Zusatzlesart 'Sektor als Ganzes konjugiert' (s_X = eps_X; K auf einem Sektor allein bildet (eps,s) auf (-eps,-s) ab): dann gilt in den Zeilen s = eps:  sigma_X = l * eps_X * sign(sin 6 delta) (Gegenprobe aus der Tabelle A2: eps = s = -1 gibt das Vorzeichen von s = -1).")
ok5 = all(set(int(np.sign(round(v[0], 9))) for j in range(3) for v in store[(l_, lab, e_, j, e_)]) == {int(l * e_ * np.sign(math.sin(6 * d)))} for (l_, l) in (("N", 1), ("G", -1)) for lab, d in DELTAS for e_ in (1, -1))
print(f"   geprueft in allen Zeilen mit s = eps: {ok5}")

# ================================================================================================================ B
print("\n" + HDR + "\nB  sigma_Re * sigma_Im gegen sigma_rel = eps_R * eps_I (gleiches Tripel in beiden Sektoren, wie k691/Bestand)\n" + HDR)
print("Re-Zeilen: eps_R, j_R, s_R, delta_R in {pi/6 - phi, pi/6 + phi}; Im-Zeilen: eps_I, j_I = 0, s_I in {+1, -1}, delta_I = pi/12 - phi (H293 hat s_I = +1, j_I = 0; s_I = -1 als Erweiterung).")
def sg(v): return int(np.sign(round(v[0], 9)))
cB = Counter(); cF = Counter(); nrows = 0; eqcount = 0
cB_S6 = Counter(); cB_all = Counter()
for lname in ("N", "G"):
    for lab_R, dR in (("pi/6 - phi", "Re: pi/6 - phi"), ("pi/6 + phi", "Re: pi/6 + phi")):
        for eR, jR, sR in itertools.product((1, -1), range(3), (1, -1)):
            vR = store[(lname, dR, eR, jR, sR)]
            for eI, sI in itertools.product((1, -1), (1, -1)):
                vI = store[(lname, "Im: pi/12 - phi", eI, 0, sI)]
                n_ = len(vR)
                # gleiches Tripel i in beiden Sektoren: Produkt der Vorzeichen
                pr = Counter(sg(a) * sg(b) for a, b in zip(vR, vI))
                for p_, c_ in pr.items():
                    srel = eR * eI
                    cB_all[(lname, lab_R, p_, srel)] += c_
                    nrows += c_; eqcount += c_ * (p_ == srel)
                    if sR == 1 and sI == 1: cB_S6[(lname, lab_R, p_, srel)] += c_
                    cF[(lab_R, sR, sI, srel, p_ * srel)] += c_
print(f"B1 alle {nrows} Paarzeilen: sigma_Re*sigma_Im == sigma_rel in {eqcount} Zeilen ({eqcount / nrows:.4f}).")
print("B2 Zaehlung (Lage, Re-Zweig, sigma_Re*sigma_Im, sigma_rel): Zeilen, alle s_R, s_I:")
for k in sorted(cB_all): print(f"    {k}: {cB_all[k]}")
print("B3 nur gemeinsame Hand S6 (s_R = s_I = +1), Zaehlung (Lage, Re-Zweig, sigma_Re*sigma_Im, sigma_rel):")
for k in sorted(cB_S6): print(f"    {k}: {cB_S6[k]}")
print("B4 Faktor F = (sigma_Re*sigma_Im) * sigma_rel je (Re-Zweig, s_R, s_I, sigma_rel); F ist konstant, wenn der Faktor nur an Zweig und s liegt:")
agg = defaultdict(set)
for (lab_R, sR, sI, srel, F), c in cF.items(): agg[(lab_R, sR, sI, srel)].add(F)
for k in sorted(agg): print(f"    Zweig {k[0]}, s_R {pm(k[1])}, s_I {pm(k[2])}, sigma_rel {pm(k[3])}: F in {sorted(agg[k])}")
print("B5 Folge: sigma_Re*sigma_Im = s_R * s_I * beta_Re * beta_Im  mit beta_X = sign(sin 6 delta_X) (l kuerzt sich, eps und j gehen nicht ein). Der Faktor zwischen beiden Groessen ist s_R*s_I*beta_Re*beta_Im*eps_R*eps_I.")
print("   Bei S6 (s_R = s_I = +1) bleibt beta_Re*beta_Im: +1 am Zweig pi/6 - phi, -1 am Zweig pi/6 + phi. sigma_rel nimmt in jedem dieser Faelle beide Werte an (Tabelle B3).")
# Zusatzlesart A5
cz = Counter()
for lname in ("N", "G"):
    for lab_R, dR in (("pi/6 - phi", "Re: pi/6 - phi"), ("pi/6 + phi", "Re: pi/6 + phi")):
        for eR in (1, -1):
            for eI in (1, -1):
                vR = store[(lname, dR, eR, 0, eR)]; vI = store[(lname, "Im: pi/12 - phi", eI, 0, eI)]
                for a, b in zip(vR, vI): cz[(lab_R, eR * eI, sg(a) * sg(b))] += 1
print("B6 mit der Zusatzlesart A5 (s_X = eps_X, j = 0): Zaehlung (Re-Zweig, sigma_rel, sigma_Re*sigma_Im):")
for k in sorted(cz): print(f"    {k}: {cz[k]}")
print("   Ergebnis: auch dann gilt sigma_Re*sigma_Im = sigma_rel nur am Zweig pi/6 - phi (dort Gleichheit); am Zweig pi/6 + phi ist sie Gegenzeichen. Die Gleichsetzung ist nur mit dem Zweig selbst als Eingabe moeglich (zirkulaer).")

# ================================================================================================================ C
print("\n" + HDR + "\nC  Zweig unter B4 (Z01: t = 0, ein g, j = 0), S6 (s_Re = +1), S8 ohne die Zweig-Rolle von S11\n" + HDR)
print("C1 B4-Zeile Z01: eps_R = eps_I = +1 (ein g, sigma_rel = +1), j_R = 0, s_R = s_I = +1 (S6: +G). Beide Re-Zweige, alle Tripel:")
for lname, cs in (("N", cN), ("G", cG)):
    for lab_R, dR in (("pi/6 - phi", "Re: pi/6 - phi"), ("pi/6 + phi", "Re: pi/6 + phi")):
        vR = store[(lname, dR, 1, 0, 1)]; vI = store[(lname, "Im: pi/12 - phi", 1, 0, 1)]
        pr = Counter((sg(a), sg(b), sg(a) * sg(b)) for a, b in zip(vR, vI))
        print(f"    Lage {lname}, Zweig {lab_R}: (sigma_Re, sigma_Im, Produkt) -> Zeilen {dict(pr)}; |sigma*lambda|_Re {abs(vR[0][0]):.5f}, Rest^2 {vR[0][1]:.5f}")
print("C2 Was B4/S6 an den beiden Zweigen unterscheidet: Kopplungsterm |W[G]| (H461 G2), Bahn und Prüfgleichung loesbar am Zweig? (alle 1344 (N)-Tripel, Z01-Zeile):")
Wsum = n691["Wsum"]
def Wabs(dR, trip): return abs(Wsum(Re_f(1, 0, 1, dR, trip), Im_f(1, dE, trip), n691["G16"]))
ws = {lab: [Wabs(dR, t) for t in TRIPS[::56]] for lab, dR in (("pi/6 - phi", dNm), ("pi/6 + phi", dNp))}
print("    |W[G]| (24 Tripel):", {k: (round(min(v), 6), round(max(v), 6)) for k, v in ws.items()}, " -> Kopplung ist an beiden Zweigen gleich (3/2), waehlt den Zweig nicht.")
# Orbit (H459 C): Bahn der Re-Felder unter tau_(+G) = psi g an beiden Zweigen
tau_p = n691["PSI"] @ n691["gN"]
def orb(F): return max(mx(np.linalg.matrix_power(tau_p, k) @ F[0], F[k]) for k in range(3))
print("    Bahn Re-Felder (eps_R = +1, j = 0) unter tau_(+G) = psi g, kanonisch: Zweig pi/6 - phi", f"{orb(Re_f(1, 0, 1, dNm, tN)):.1e}", ", Zweig pi/6 + phi", f"{orb(Re_f(1, 0, 1, dNp, tN)):.1e}", " (beide Bahn ja, Rest 0).")
# Observable: k664 rows mit x = +phi (Daten) und x = -phi (Zweig pi/6 + phi: dc = (pi/6 + phi)/2)
print("C3 Observable im k664-Modell (kappa = 1, Z01-Lesart, s_Re = +1, s_Im = +1, ein g, j = 0) mit x = +phi (Re-Phase aus pi/6 - phi) und x = -phi (aus pi/6 + phi); `rows` aus k664 (Rollen: Basis/Partner/passt/keins):")
Xsave = n664["X"]
for xv, nm in ((Xsave, "x = +phi (Zweig pi/6 - phi)"), (-Xsave, "x = -phi (Zweig pi/6 + phi)")):
    n664["X"] = xv
    try:
        a, rs = n664["rows"](1, +1, +1, "g", 0); print(f"    {nm}: Lage a = {a:+.5f}; {n664['fmt'](a, rs)}")
    except Exception as ex: print(f"    {nm}: Fehler {ex!r}")
n664["X"] = Xsave
print("    Anmerkung: Das Observable-Modell k664 nimmt den Datenwert phi als Eingabe (x); dass x = -phi die Daten nicht trifft, ist Daten-Eingabe (H245/H413: Positivitaet), nicht Folge von B4, S6, S8.")
print("C4 Ergebnis: Unter B4 (Z01), S6, S8 bleiben beide Zweige zulaessig (sigma_rel = +1, Kopplung |W| = 3/2, Bahn ja an beiden). Den Zweig wechselt nur das Vorzeichen von sin 6 delta_Re, das mit eps_R, j, t nicht zusammenhaengt.")

# ================================================================================================================ D
print("\n" + HDR + "\nD  Kontrolle: Erzwingt B4 die reelle Form (G = 1)?  Feldebene: antilineare Selbstsymmetrie K*A der Z01-Konfiguration (A in den 1344 Automorphismen aus signierten Permutationen)\n" + HDR)
def aut_for(t):
    return both(autom((tN[0][:8], tN[1][:8], tN[2][:8]), (t[0][:8], t[1][:8], t[2][:8])))
AUTS = [aut_for(t) for t in TRIPS]
def as_set_eq(F, Gf): return max(min(float(np.max(np.abs(f - g))) for g in Gf) for f in F)
def count_sym(dR, dI):
    FR = Re_f(1, 0, 1, dR, tN); FI = Im_f(1, dI, tN); cnt = 0; cnt_lin = 0; best = 9.0
    for A in AUTS:
        r = max(as_set_eq([A @ Cm @ f for f in FR], FR), as_set_eq([A @ Cm @ f for f in FI], FI))     # antilinear: A K
        best = min(best, r); cnt += r < 1e-9
        r2 = max(as_set_eq([A @ f for f in FR], FR), as_set_eq([A @ f for f in FI], FI)); cnt_lin += r2 < 1e-9
    return cnt, cnt_lin, best
for nm, dR, dI in (("Z01, Datenzweig (pi/6 - phi, pi/12 - phi)", dNm, dE), ("Z01, Baum (pi/12, pi/12)", DI, DI), ("Kontrolle delta = 0 beide Sektoren", 0.0, 0.0), ("Kontrolle delta = pi/6 (Sektoren)", PI / 6, PI / 6)):
    c, cl, b = count_sym(dR, dI)
    print(f"D1 {nm}: Automorphismen A (von 1344) mit A K F = F (beide Sektoren, als Menge): {c}; mit A F = F (linear): {cl}; kleinster Rest antilinear {b:.2e}")
print("D2 B4 selbst: die Optionen (eps, j, t) sind lineare Abbildungen (psi-Potenzen, g-Schritte, Umbenennen k -> -k = Automorphismus A der G2, H460 K1: Rest 6e-16); sie waehlen unter den Bestandsabbildungen, erzeugen keine antilineare Symmetrie.")
print("D3 Uebernommen (nicht neu hergeleitet): H414 K1-K3 (2688 Abbildungen, vier Klassen; unter S6 wirken die ungeraden Elemente als z -> A z-quer mit det A = -1, nie G = +/-1), H413 K2 (reelle Form nicht erzwungen, aendert Messgroessen).")
print(f"\nGesamtrechenzeit {time.time() - t_start:.0f} s.\nEnde k700.")
