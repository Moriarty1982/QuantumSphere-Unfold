"""k686 (H456): Legt der Bestand die S8-Lesart und die Kopien-Zaehlung im Re-Sektor fest (und damit t, Bit B4)?  Teile A-D gemaess Vorab_H456.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k686_s8_re_h456.py > k686_out.txt
Importe (exec der kompletten Skripte ohne deren Ausgaben, nur Definitionen und Tabellen werden benutzt, keine Ausgaben kopiert):
  k683 (../klasse_j_ohne_z5_h453/): build_re, sols_r, resid_r, rank_of, sgn_d, W_, Wd, stF, Kc, fields, X, D0, tN, n60 (k660: Im-Aufbau build/analyse/spec_solutions), Imat60, u60, CA, TAB_B.
  k685 (../t_null_sektor_transport_h455/): TSET (t-Menge je Lesart) fuer die Kontrolle D.
Begriffe (wie H430/H453):
  Kopie c = Masse tragendes Objekt: Im: Feld U_c (H430); Re: Strom-Kopie K_c (N2 aus H453, 'Re-Strom als Kopie').  amp_c = 1 + sqrt2 cos(theta_c), theta_c = Phase der Kopie bezueglich der EINEN Einheit I (Imat60).
  Operator C_g(x) = 1 + (e^{Ix} g + inv)/sqrt2; Loesungen x des Spektrums (6 Stueck, x = +-theta_c mod 120); Kopie c_F auf der g-festen Richtung F' mit 1 + sqrt2 cos x = amp_{cF}; Zweig '+': x = +theta_cF, '-': x = -theta_cF.
  S8-Formen (die im Bestand vorkommenden Lesarten des Vorzeichens):
    S8a  H430-Wortlaut: Vorzeichen von x = Vorzeichen der Ablesung der Kopie 0 bezueglich I (Beziehung, nicht Zahl); Objekt der Ablesung: 'Strom' (Masse tragende Kopie, N2) oder 'Feld' (H325 Teil C: Phase der Richtungen).
    S8b  H325-Nachtrag/H295: delta_e = delta_I, d.h. die Brannen-Phase ist die Feldphase der Elektron-Kopie in derselben Einheit: x = +theta_cF (Zweig '+').
    S8c  'S8-Im' aus H453/H455: festes Vorzeichen sign(x) = -1 (das Ergebnis der Ablesung im Im-Sektor als Zahl).
  Zaehlregel: 'Rang' = leichteste Re-Kopie liegt auf F' (H174/H300/H430 wortlich: Elektron = leichtester Eigenvektor); 'Index' = Kopie c_F = 2 (wie im Im-Sektor).
Keine neue Setzung ausser den benannten Lesarten; was sich nicht aus dem Bestand konkretisieren laesst, wird in Ergebnis_H456.md als zusaetzliche Wahl gefuehrt.
"""
import contextlib, io, math, os
from collections import Counter
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); base = os.path.join(HERE, "..")
def load(rel):
    p = os.path.join(base, rel); ns = {"__name__": "pre", "__file__": p}; cwd = os.getcwd(); os.chdir(os.path.dirname(p))
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(open(p).read(), p, "exec"), ns)
    os.chdir(cwd); return ns
n683 = load("klasse_j_ohne_z5_h453/k683_klasse_j_h453.py"); n685 = load("t_null_sektor_transport_h455/k685_t_null_h455.py")
g_ = lambda k: n683[k]
build_re, sols_r, resid_r, rank_of, sgn_d, W_, Wd, stF, Kc, X, D0, tN, n60, Imat60, u60, CA, TAB_B, rad, deg, wrap, C6r = (g_(k) for k in (
    "build_re", "sols_r", "resid_r", "rank_of", "sgn_d", "W_", "Wd", "stF", "Kc", "X", "D0", "tN", "n60", "Imat60", "u60", "CA", "TAB_B", "rad", "deg", "wrap", "C6r"))
TSET455 = n685["TSET"]
PI = math.pi; R2 = math.sqrt(2.0); HDR = "=" * 150
np.set_printoptions(linewidth=200, suppress=True, precision=6, legacy="1.25")
RANKN = ["leichteste", "mittlere", "schwerste"]
def sgs(v): return {1: "+", -1: "-", 0: "0"}[v]
def t_of(order, j): return ((-j) % 3) if order == "g" else None          # Reihenfolge g: j = -t (N1 aus H453); g^-1 hat Bahn nicht

def field_read0(sRe, order, j):
    """H325-Ablesung des FELDES der Kopie 0 (Phase der Richtung n_0 bezueglich I) im Re-Sektor, Feld W_0 = u(2 pi (pos_0 + j)/3 - s_Re delta0, n_0)."""
    W = W_(D0, tN, sRe, order, j); u0 = u60(0.0, tN[0])
    return wrap(deg(math.atan2(W[0] @ (Imat60 @ u0), W[0] @ u0)))
def rows_for(sRe, order, j):
    c = build_re(order, j, sRe); S = sols_r(c, "g"); rS = wrap(float(c["th"][0])); rF = field_read0(sRe, order, j); out = []
    for x in S:
        lam = 1 + R2 * math.cos(rad(x)); cF = int(np.argmin(np.abs(c["amp"] - lam)))
        br = "+" if abs(wrap(x - c["th"][cF])) < 1e-6 else ("-" if abs(wrap(x + c["th"][cF])) < 1e-6 else "?")
        out.append(dict(sRe=sRe, order=order, j=j, x=x, cF=cF, rk=rank_of(c, cF), br=br, sg=sgn_d(x), rS=rS, rF=rF, sS=sgn_d(rS), sF=sgn_d(rF), th=c["th"].copy(), amp=c["amp"].copy()))
    return out
ALL = {}
for sRe in (+1, -1):
    for order in ("g", "g^-1"):
        for j in range(3): ALL[(sRe, order, j)] = rows_for(sRe, order, j)
def adm(rows, cond): return sorted({r["j"] for r in rows if cond(r)})
FORMS = {   # Name -> Praedikat auf einer Loesungszeile
    "S8a-Strom": lambda r: r["sg"] == r["sS"],
    "S8a-Feld":  lambda r: r["sg"] == r["sF"],
    "S8b (x=+theta_cF)": lambda r: r["br"] == "+",
    "S8c (S8-Im, -1)": lambda r: r["sg"] == -1,
}
COUNT = {"Rang (leichteste auf F')": lambda r: r["rk"] == 0, "Index (c_F = 2)": lambda r: r["cF"] == 2, "ohne Zaehlregel": lambda r: True}

print(HDR); print("H456 (k686)  Legt der Bestand die S8-Lesart und die Kopien-Zaehlung im Re-Sektor fest?  Teile A-D gemaess Vorab_H456.md (ohne Urteil)"); print(HDR)
print(f"x = phi = {X:.10f} rad = {deg(X):.5f} Grad; Re-Feldphase delta0 = pi/12 (Strom-Phase 2 delta0 = 30 Grad = Re-Baum pi/6), Richtungen tN = (e1,e2,e4), s_Re = +-1, Reihenfolge g/g^-1, j = 0,1,2 (12 Konfigurationen, j = -t fuer Reihenfolge g); eine Einheit I = Imat60 fuer Ablesung und Operator.")
print("Konfigurationen (s_Re, Reihenfolge, j) -> Loesungen x des Spektrums (6 je Konfiguration): " + str({k: len(v) for k, v in ALL.items()}))

# ====================================================================================== A
print("\n" + HDR + "\nA  S8-Vorzeichen im Re-Sektor: dieselbe Regel mit einem i (S8 + S6 + H325-Ablesung)  (K1)\n" + HDR)
print("A0  Im-Referenz (H430, c > 0, delta_R = +15 Grad, I = R(e8)): die Regel und ihr Wert")
c_im = n60["build"](tN, 15.0); sols_im = n60["spec_solutions"](c_im, "g")
print(f"    Kopien-Phasen theta_k bezueglich I [Grad]: {np.round(c_im['th'], 3)}  (= -15, 105, 225); Ablesung der Kopie 0 = {c_im['read0']:+.3f} Grad (Vorzeichen {sgs(sgn_d(c_im['read0']))}); amp = {np.round(c_im['amp'], 5)}; Rang (0 = leichteste) je Kopie: {[rank_of({'amp': c_im['amp']}, k) for k in range(3)]}")
c_im_m = n60["build"](tN, -15.0)
print(f"    Spiegelwelt c < 0 (delta_R = -15): Ablesung der Kopie 0 bezueglich I = {c_im_m['read0']:+.3f}; bezueglich der Zeit-Einheit sign(c) I = {-c_im_m['read0']:+.3f} Grad: gleiche Zahl -15 in beiden Welten (H427 T1) -> 'S8 = -1' ist ein Wert BEZUEGLICH der Zeit-Einheit.")
print("    Spektrum-Loesungen x (6), Gewicht eF des leichtesten Eigenvektors auf F, Kopie auf F, deren Rang, S8a (Vorzeichen x = Vorzeichen Ablesung Kopie 0), Zweig:")
IM = []
for x in sols_im:
    eF = n60["analyse"](c_im, "g", rad(x))["eF"]; lam = 1 + R2 * math.cos(rad(x)); cF = int(np.argmin(np.abs(c_im["amp"] - lam))); rk = rank_of({"amp": c_im["amp"]}, cF)
    br = "+" if abs(wrap(x - c_im["th"][cF])) < 1e-6 else "-"; s8a = sgn_d(x) == sgn_d(c_im["read0"])
    IM.append((x, eF, cF, rk, br, s8a)); print(f"      x = {x:6.1f}: eF = {eF:.3f}, c_F = {cF}, Rang {RANKN[rk]:10s}, Zweig {br}, sign x = {sgs(sgn_d(x))}, S8a erfuellt: {s8a}")
sel = [r for r in IM if abs(r[1] - 1) < 1e-6 and r[5]]
print(f"    Auswahl (leichtester Eigenvektor auf F, S8a): x = {[r[0] for r in sel]} (H430: d = 225), Kopie {[r[2] for r in sel]}, Zweig {[r[4] for r in sel]}; mit S8c (Wert -1) dieselbe Auswahl: {[r[0] for r in IM if abs(r[1]-1) < 1e-6 and sgn_d(r[0]) == -1]}.")
print("    Lesart: Im ist S8 eine Beziehung (sign x = Vorzeichen der Ablesung); S8-Im (fest -1) und S8a fallen im Im-Sektor zusammen, weil die Ablesung -15 Grad ist. Welche der beiden im Re-Sektor mitkommt, ist die Frage.")

print("\nA1  Re: Ablesung der Kopie 0 bezueglich DERSELBEN Einheit I (S6: s_Re = +1 entspricht +G; s_Re = -1 zur Vollstaendigkeit); zwei Objekte: Strom-Kopie K_0 (Masse tragend, N2) und Feld W_0 (H325 Teil C):")
print("    s_Re | Reihenfolge | j | t | Ablesung Strom K_0 [Grad] (Vorz.) | Ablesung Feld W_0 [Grad] (Vorz.) | Kopien-Phasen (Strom)")
for (sRe, order, j), rows in ALL.items():
    r0 = rows[0]; print(f"    {sRe:+d}   | {order:4s}        | {j} | {str(t_of(order, j)):4s} | {r0['rS']:+8.3f} ({sgs(r0['sS'])})                  | {r0['rF']:+8.3f} ({sgs(r0['sF'])})                 | {np.round(r0['th'], 1)}")
print("    Befund A1: Strom-Ablesung = 30 + 120 (pos + j) bei s_Re = +1 (Strom-Phase = -(Summe der Feldphasen) = +2 delta0 + ...), Feld-Ablesung = -15 + 120 (pos + j); beide Objekte tragen in der Klasse j VERSCHIEDENE Vorzeichen:")
for sRe in (+1, -1):
    for order in ("g", "g^-1"):
        sS = [sgs(ALL[(sRe, order, j)][0]['sS']) for j in range(3)]; sF = [sgs(ALL[(sRe, order, j)][0]['sF']) for j in range(3)]
        print(f"      s_Re = {sRe:+d}, {order:4s}: Vorzeichen Strom (j = 0,1,2) = {sS}, Feld = {sF}")
print("    -> 'Ablesung negativ' (der Wert, den S8c als Zahl fest setzt) gilt fuer Strom nur in j = 2, fuer Feld in j = 0 und 2 (s_Re = +1, Reihenfolge g).")

print("\nA2  Vergleich der Lesarten als Mengen von Loesungszeilen (s_Re = +1, Reihenfolge g, 3 j x 6 x = 18 Zeilen; Teilmengen: leichteste auf F'):")
R1 = [r for j in range(3) for r in ALL[(+1, "g", j)]]
def keyset(rows, pred): return {(r["j"], r["x"]) for r in rows if pred(r)}
SETS = {n: keyset(R1, p) for n, p in FORMS.items()}
SETS_rk = {n: keyset([r for r in R1 if r["rk"] == 0], p) for n, p in FORMS.items()}
for n, s in SETS.items(): print(f"    {n:20s}: {len(s):2d} von 18 Zeilen; leichteste auf F': {len(SETS_rk[n])} von 6; (j, x): {sorted(SETS_rk[n])}")
names = list(FORMS)
print("    Paarvergleich (alle 18 Zeilen | nur leichteste auf F'):  gleich?  Teilmenge?")
for i in range(len(names)):
    for k in range(i + 1, len(names)):
        a, b = names[i], names[k]
        print(f"      {a:20s} vs {b:20s}: gleich {SETS[a] == SETS[b]} | {SETS_rk[a] == SETS_rk[b]};  {a} in {b}: {SETS[a] <= SETS[b]} | {SETS_rk[a] <= SETS_rk[b]};  {b} in {a}: {SETS[b] <= SETS[a]} | {SETS_rk[b] <= SETS_rk[a]}")
print("    Eindeutigkeit des x je Klasse j (leichteste auf F', Reihenfolge g, s_Re = +1): Anzahl x je (Form, j):")
for n, p in FORMS.items(): print(f"      {n:20s}: " + str({j: sorted(r['x'] for r in R1 if r['j'] == j and r['rk'] == 0 and p(r)) for j in range(3)}))

print("\nA3  Welche Klassen j (t = -j) lassen die Re-Regeln zu, je S8-Form und Zaehlregel (s_Re = +1, Reihenfolge g); zweite Zeile je Form: nur Zweig '+' (wie im Im-Sektor):")
TAB = {}
for n, p in FORMS.items():
    for cn, cp in COUNT.items():
        js = adm(R1, lambda r: p(r) and cp(r)); jsp = adm(R1, lambda r: p(r) and cp(r) and r["br"] == "+"); TAB[(n, cn)] = (js, jsp)
    print(f"    {n:20s}: " + " | ".join(f"{cn[:6]}: j {TAB[(n, cn)][0]} (Zweig +: {TAB[(n, cn)][1]})" for cn in COUNT))
print("    Zweig je Klasse j bei leichtester auf F' und S8a-Strom (x = +-150 Grad; Zweig + heisst x = +theta_cF):")
for j in range(3):
    rr = [r for r in ALL[(+1, "g", j)] if r["rk"] == 0 and r["sg"] == r["sS"]][0]; print(f"      j = {j} (t = {t_of('g', j)}): c_F = {rr['cF']}, x = {rr['x']:.0f}, Zweig {rr['br']}")

# ====================================================================================== B
print("\n" + HDR + "\nB  Zaehlregel: H174/H300 lesen im Im-Sektor nach Rang oder nach Index?  Uebertragung mit der Massenordnung aus H357  (K2)\n" + HDR)
print("B0  Wortlaut im Bestand: H174: 'Zweig mit dem Elektron auf dem T-Eigenwert 1'; H300 T2: 'Das Elektron sitzt auf der g-festen Richtung (n0 + n1 + n2)/sqrt3'; H430 T1: 'Elektron auf der g-festen Richtung (H174, H300) laesst davon nur +-(delta_R + 120) zu'; k660 analyse(): Elektron = Eigenvektor zum kleinsten |Eigenwert| (np.argsort(abs(w)), o[0]); sel_im verlangt eF = 1 fuer genau diesen Vektor.")
print("    -> Die Regel ist eine Rang-Aussage (Elektron = leichteste Generation); ein Kopien-Index kommt in H174/H300/H430 als Bedingung nicht vor.")
print("B1  Im-Sektor, exakt an der Kette: fuer alle 6 Spektrum-Loesungen: liegt der leichteste Eigenvektor auf F (eF = 1), welche Kopie (Index), welcher Rang:")
only_rank = [(r[0], r[2], r[3]) for r in IM if abs(r[1] - 1) < 1e-6]
print(f"      eF = 1 bei x = {[r[0] for r in IM if abs(r[1] - 1) < 1e-6]}: Kopie-Index {[r[2] for r in IM if abs(r[1] - 1) < 1e-6]}, Rang {[RANKN[r[3]] for r in IM if abs(r[1] - 1) < 1e-6]}; eF < 1 bei x = {[r[0] for r in IM if abs(r[1] - 1) >= 1e-6]} (dort liegt eine andere Kopie auf F: Index {[r[2] for r in IM if abs(r[1] - 1) >= 1e-6]}).")
print(f"      Menge {{x : leichtester auf F}} = Menge {{x : Kopie 2 auf F}}: {sorted(r[0] for r in IM if abs(r[1]-1)<1e-6) == sorted(r[0] for r in IM if r[2] == 2)}  -> im Im-Sektor sind Rang- und Index-Lesart nicht unterscheidbar.")
print("    Grund: Kopien-Index ist im Im-Sektor die Reihenfolge der Ankunft (U_0 schwerste, dann im Umlaufsinn, H425/H426): Index 2 = leichteste ist Folge der Kette, kein eigenes Postulat.  Im Re-Sektor gibt es keine solche Kette; der Index folgt aus pos + j:")
print("B2  Re: welche Kopie ist die schwerste/leichteste je Klasse j (s_Re = +1, Reihenfolge g), und ob Index- und Rang-Lesart zusammenfallen:")
for j in range(3):
    c = build_re("g", j); rk = [rank_of(c, k) for k in range(3)]
    print(f"      j = {j} (t = {t_of('g', j)}): Strom-Phasen {np.round(c['th'], 0)}, amp {np.round(c['amp'], 4)}, Rang je Kopie {rk}: schwerste = Kopie {rk.index(2)}, leichteste = Kopie {rk.index(0)}; 'leichteste = Kopie 2' (Index-Lesart faellt mit Rang zusammen): {rk.index(0) == 2}")
print("    Index- und Rang-Lesart fallen im Re-Sektor nur in j = 2 (t = 1) zusammen; sonst sind sie verschiedene Aussagen.  (Im Im-Sektor: schwerste = Kopie 0, leichteste = Kopie 2.)")
print("B3  Massenordnung im Re-Sektor (H357-Aussage): die Rang-Regel braucht eine eindeutige leichteste Re-Generation.  Betrag amp_k = |1 + sqrt2 cos(theta_k)|, m_k ~ amp_k^2 an den Punkten Re-Baum pi/6 und pi/6 +- phi (Brannen-Phase der Strom-Kopien), sowie Im-Baum:")
def amps(th0): return np.array([1 + R2 * math.cos(rad(th0 + 120 * k)) for k in range(3)])
for lab, th0 in (("Re-Baum 30", 30.0), ("Re 30 - phi", 30.0 - deg(X)), ("Re 30 + phi", 30.0 + deg(X)), ("Im-Baum -15 (15)", -15.0), ("Im 15 + phi", -15.0 - deg(X))):
    a = amps(th0); m = np.sort(a ** 2); print(f"      {lab:18s}: |amp| sortiert {np.round(np.sort(np.abs(a)), 4)}, m ~ {np.round(m, 4)}; kleinster Abstand der m: {min(m[1] - m[0], m[2] - m[1]):.4f}; leichteste eindeutig: {m[1] - m[0] > 1e-6}; Delta m_21/Delta m_31 = {(m[1] - m[0]) / (m[2] - m[0]):.4f}")
print("    H357 (Ergebnis, nicht neu gerechnet): die normale Ordnung (enges Paar leicht, schwerste einzeln) gilt an allen vier Punkten pi/6 +- phi, pi/12 +- phi; die Grenzen der invertierten Fenster liegen >= 10,2 phi entfernt (K1 von H357: Grenze >= 3 phi).  Die Zahlen oben zeigen dasselbe fuer die Kopien-Beträge: die leichteste Re-Kopie ist ueberall eindeutig.")
print("B4  Was NICHT im Bestand steht: H174/H300 sprechen vom geladenen Lepton (Im-Sektor).  'Die leichteste Re-Generation (nu_1, normale Ordnung H357) liegt auf der g-festen Richtung F'' ist die Uebertragung der Rang-Regel auf den Re-Sektor (Analogie); dass die LEICHTESTE und nicht eine andere Re-Generation auf F' liegt, folgt aus H174/H357 nicht (H453: 'welche Re-Generation auf F' liegt, steht nicht im Bestand').  Die Uebertragung ist hier benannt (N-Rang), nicht hergeleitet.")
print("    Prueffrage: Wie viele der drei Re-Kopien koennten auf F' liegen (Spektrum + F'-Eigenvektor): alle drei (je zwei x = +-theta_c, 6 Loesungen je Konfiguration, Rest < 1e-15) -> die Regel waehlt, sie folgt nicht aus dem Spektrum: " + str(all(len({r['cF'] for r in v}) == 3 for v in ALL.values())))

# ====================================================================================== C
print("\n" + HDR + "\nC  Zulaessige t unter A + B, OHNE Z01, ohne Datenfenster und ohne s_b; dann Pruefgleichung, Bahn, S3\n" + HDR)
print("C0  Zulaessige t (= -j mod 3, Reihenfolge g, s_Re = +1) je (S8-Form, Zaehlregel):")
print("    S8-Form              | Zaehlregel               | alle Zweige: j -> t       | nur Zweig '+': j -> t")
for n in FORMS:
    for cn in COUNT:
        js, jsp = TAB[(n, cn)]; print(f"    {n:20s} | {cn:24s} | {str(js):10s} -> t {str(sorted((-j) % 3 for j in js)):10s} | {str(jsp):10s} -> t {str(sorted((-j) % 3 for j in jsp))}")
print("    Kern: S8a (Beziehung) waehlt je Klasse j den ZWEIG, nicht die Klasse: bei leichtester auf F' ist S8a-Strom in jeder Klasse j mit genau einem x erfuellbar (j = 0, 1: Zweig +; j = 2: Zweig -); die Einschraenkung auf j in {0, 1} entsteht erst mit 'Zweig +' (x = +theta_cF = S8b, delta_e = delta_I).")
print("    Zusatz zum Zweig: Im Im-Sektor folgt der Zweig '+' aus S8a (x = 135 widerspricht der Ablesung -15); im Re-Sektor folgt aus S8a der Zweig '+' nur in j = 0, 1.  Die Forderung 'Zweig +' (S8b) als eigene Aussage ist die ℂ-Linearitaet 'Brannen-Phase = Feldphase der Elektron-Kopie' (H325-Nachtrag) und gilt fuer jedes j.")
print("C1  Kandidatenmengen (j -> t = -j mod 3), s_Re = +1, Reihenfolge g:")
KR = "Rang (leichteste auf F')"; KI = "Index (c_F = 2)"
for lab, key in (("Rang + S8a-Strom (nur Zweig +, wie H455)", ("S8a-Strom", KR)), ("Rang + S8a-Strom (alle Zweige, S8 waehlt den Zweig)", ("S8a-Strom", KR)), ("Rang + S8a-Feld", ("S8a-Feld", KR)), ("Rang + S8b", ("S8b (x=+theta_cF)", KR)), ("Rang + S8c (S8-Im)", ("S8c (S8-Im, -1)", KR)), ("Index + S8a-Strom", ("S8a-Strom", KI)), ("Index + S8a-Feld", ("S8a-Feld", KI)), ("Index + S8b", ("S8b (x=+theta_cF)", KI)), ("Index + S8c (S8-Im)", ("S8c (S8-Im, -1)", KI))):
    js, jsp = TAB[key]; use = jsp if "nur Zweig +" in lab else js; print(f"    {lab:56s}: j {str(use):10s} -> t {sorted((-j) % 3 for j in use)}")
print("C1b Zweig '+' und einheitlicher Brannen-Versatz (b_k - k = const, T <-> g als gleichmaessige Verschiebung): Zweig '+' <=> einheitlich? (alle 18 Zeilen s_Re = +1, Reihenfolge g; Brannen-Index b_k aus amp_k = 1 + sqrt2 cos(x + 120 b_k)):")
bran = n683["brannen_b"]; agree = []
for r in R1:
    b = bran(r["amp"], r["x"]); off = [None if b[k] is None else (b[k] - k) % 3 for k in range(3)]; uni = (None not in off) and len(set(off)) == 1
    agree.append((r["br"] == "+") == uni)
print(f"    Zweig '+' genau dann einheitlicher Versatz: {all(agree)} (in {sum(agree)} von {len(agree)} Zeilen).  Die Bahn (C_tau(x - 120) = C_g(x)) gilt fuer beide Zweige (k683 B2, Rest 1e-16): sie schliesst Zweig '-' nicht aus.")
R1m = [r for j in range(3) for r in ALL[(-1, "g", j)]]
for n, p in (("S8a-Strom", FORMS["S8a-Strom"]), ("S8a-Feld", FORMS["S8a-Feld"])):
    print(f"    s_Re = -1 (Spiegel, S6 mit -G): (Rang, {n}) j {adm(R1m, lambda r: p(r) and r['rk'] == 0)} (Zweig +: {adm(R1m, lambda r: p(r) and r['rk'] == 0 and r['br'] == '+')}); s_Re = +1: j {adm(R1, lambda r: p(r) and r['rk'] == 0)} (Zweig +: {adm(R1, lambda r: p(r) and r['rk'] == 0 and r['br'] == '+')})")
print("C2  Unterscheiden Pruefgleichung (H449/H452), Bahn (H430) oder S3 die Klassen j (s_Re = +1, Reihenfolge g)?")
print("    j | t | Pruefgleichung Rest x = 0 | Rest x = phi | Bahn tau^k K_0 = K_k (Rest) | Strom-Betraege |amp| sortiert x = 0 | x = phi")
for j in range(3):
    s0 = stF(Wd(D0, 0.0, tN, +1, "g", j)); s1 = stF(Wd(D0, X, tN, +1, "g", j)); c0 = build_re("g", j, +1)
    ob = max(float(np.abs(np.linalg.matrix_power(c0["ops"]["tau"], k) @ c0["K"][0] - c0["K"][k]).max()) for k in range(3))
    cX = [1 + R2 * math.cos(rad(30.0 - deg(X) + 120 * (k + j))) for k in range(3)]
    print(f"    {j} | {t_of('g', j)} | {s0['rest']:.2e} | {s1['rest']:.6f} | {ob:.1e} | {np.round(np.sort(np.abs(c0['amp'])), 4)} | {np.round(np.sort(np.abs(cX)), 4)}")
ob_inv = [max(float(np.abs(np.linalg.matrix_power(build_re('g^-1', j)['ops']['tau'], k) @ build_re('g^-1', j)['K'][0] - build_re('g^-1', j)['K'][k]).max()) for k in range(3)) for j in range(3)]
print(f"    Reihenfolge g^-1: Bahn-Rest {np.round(ob_inv, 3)} (nein, H430 'T <-> g^-1 nein', H454); g^-1 ist damit ausgeschlossen (eps = -1).")
print("    Pruefgleichung, Bahn und die Massen-Betraege (S3: Baeume pi/6, pi/12 mit Versatz) sind in j gleich oder permutiert: sie sehen nur die Menge der drei Kopien, nicht, welche Generation welche Kopie traegt (H453: 'Klasse j geht in keine Regel ein').")
print("    H449/H452-Restwert 0,118453 = |cos 6 delta(phi)| ist fuer alle j gleich: " + str(len({round(stF(Wd(D0, X, tN, +1, 'g', j))['rest'], 9) for j in range(3)}) == 1))
print("C3  Nur zur Einordnung (NICHT zur Auswahl benutzt): Lage a(phi), Z01 und s_b der in C0 uebrig bleibenden t aus der Tabelle TABA (k683):")
TABA = n683["TABA"]
for t in range(3):
    d = TABA[(+1, t, +1)]; print(f"    t = {t}: j_eff = {d['je']}, a(phi) = {d['a']:+10.4f}, Z01 exakt {d['hit']}, s_b {d['sb']}")

# ====================================================================================== D
print("\n" + HDR + "\nD  Kontrolle: H455-Tabelle (Index/Rang x S8-Im/S8-R, Zweig +) reproduzieren\n" + HDR)
print("    Lesart der Uebertragung (Wahl, S8) | H455 (k685 TSET) | k686 (Zweig +, Strom-Ablesung)")
ok = True
for (wl, s8), ts in TSET455.items():
    cp = COUNT[KI] if wl.startswith("Index") else COUNT[KR]; pf = FORMS["S8c (S8-Im, -1)"] if s8 == "S8-Im" else FORMS["S8a-Strom"]
    js = adm(R1, lambda r: cp(r) and pf(r) and r["br"] == "+"); t_k = sorted((-j) % 3 for j in js); ok &= (t_k == sorted(ts))
    print(f"    {wl[:5]:5s} | {s8:6s} | t {ts} | t {t_k}  gleich: {t_k == sorted(ts)}")
print(f"    H455-Tabelle reproduziert: {ok}  (Index + S8-Im: t = 0; Index + S8-R: t = 2; Rang + S8-R: t in {{0, 2}}; Rang + S8-Im: keine Klasse)")
print(f"    H453 Ca (Index, Zweig +): S8-Im j = {CA['S8-Im']}, S8-R j = {CA['S8-R']}: gleich {CA['S8-Im'] == [0] and CA['S8-R'] == [1]}")
print("    Neu gegenueber H455: ohne die Beschraenkung 'Zweig +' lassen auch (Rang, S8-Im) und (Rang, S8a) jede Klasse zu; die H455-Zeile 'Rang, S8-Im: keine Klasse' gilt nur im Zweig +.")

# ====================================================================================== Kriterien
print("\n" + HDR + "\nKriterien (Zahlen; das Urteil steht in Ergebnis_H456.md)\n" + HDR)
eqSR_Im = SETS_rk["S8a-Strom"] == SETS_rk["S8c (S8-Im, -1)"]; eqSF_Im = SETS_rk["S8a-Feld"] == SETS_rk["S8c (S8-Im, -1)"]; eqSF_SS = SETS_rk["S8a-Feld"] == SETS_rk["S8a-Strom"]
print(f"K1  S8-Lesart im Re-Sektor: Im ist S8a eine Beziehung (sign x = Ablesung Kopie 0 bezueglich I); mit einer Einheit I gibt dieselbe Regel im Re-Sektor S8a-Strom (Masse tragende Kopie) bzw. S8a-Feld (H325-Objekt). Gleichheit der Zeilenmengen (leichteste auf F'): Strom = S8-Im: {eqSR_Im}; Feld = S8-Im: {eqSF_Im}; Feld = Strom: {eqSF_SS}.")
print(f"    j-Mengen (Rang, alle Zweige): Strom {TAB[('S8a-Strom', KR)][0]}, Feld {TAB[('S8a-Feld', KR)][0]}, S8-Im {TAB[('S8c (S8-Im, -1)', KR)][0]}; nur Zweig +: Strom {TAB[('S8a-Strom', KR)][1]}, Feld {TAB[('S8a-Feld', KR)][1]}, S8-Im {TAB[('S8c (S8-Im, -1)', KR)][1]}.")
print(f"K2  Zaehlregel: Im Rang (wortlich, k660 analyse) = Index (Kette); Re: Rang-Lesart ist die wortliche, Index ist keine Bestandsregel; H357 liefert eine eindeutige leichteste Re-Kopie; die Uebertragung auf den Re-Sektor (leichteste auf F') ist Analogie (N-Rang).")
print(f"K3  Eindeutiges t unter (A + B): (Rang, S8a-Strom, alle Zweige): t in {sorted((-j) % 3 for j in TAB[('S8a-Strom', KR)][0])}; mit Zweig +: t in {sorted((-j) % 3 for j in TAB[('S8a-Strom', KR)][1])}; Pruefgleichung, Bahn, S3 unterscheiden die Klassen nicht (C2).")
print("K4  Das eindeutige t ist t = 0: es gibt kein eindeutiges t; t = 0 ist in jeder Lesart enthalten, die den Zweig + zulaesst und die leichteste auf F' legt (j = 0), aber t = 2 (j = 1) ebenso.")
print("\nEnde k686.")
