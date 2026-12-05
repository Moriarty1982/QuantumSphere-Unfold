"""k687 (H457): Liest S8 im Re-Sektor den Strom oder das Feld (und legt das t, Bit B4, fest)?  Teile A-E gemaess Vorab_H457.md (OHNE Urteil; das Urteil steht in Ergebnis_H457.md).
Aufruf aus diesem Ordner: python3 k687_strom_feld_h457.py > k687_out.txt
Importe (exec der Definitionen ohne deren Ausgaben, Muster k686/k683; keine Ausgaben kopiert):
  k686 (../s8_re_sektor_h456/): bis vor die erste Ausgabezeile des Hauptteils; daraus ALL (Loesungszeilen je (s_Re, Reihenfolge, j)), FORMS, COUNT, rows_for, adm, field_read0,
     und ueber k686 die Namespaces n683 (k683: build_re, sols_r, stF, W_, Wd, Kc, brannen_b, TABA, nprime, ...), n60 (k660: Im-Aufbau build/analyse/spec_solutions), n685 (k685: TSET).
  k682 (C1-Ebenen-Zuordnung, H452) kommt ueber k683 herein (Kc, stF, W_, pg).
Begriffe (wie H430/H452/H453/H456):
  Eine Einheit I (Imat60) fuer Ablesung und Operator. Kopie c = Masse tragendes Objekt (Im: Feld U_c; Re: Strom K_c, N2 aus H453).  amp_c = 1 + sqrt2 cos(theta_c).
  S8a (Beziehung): Vorzeichen von x = Vorzeichen der Ablesung der Kopie 0 bezueglich I.  Ablesobjekt: 'Feld' (Phase der Feldrichtung, H325 Teil C) oder 'Strom' (Phase der Kommutator-Kopie).
  Regel R_C1: jeder Sektor liest die Ebene, die C1 (H452) ihm zuordnet (Im Feld, Re Strom).  Gegenregeln: R_FF (beide Feld), R_SS (beide Strom), R_CS (umgekehrt: Im Strom, Re Feld).
  Zweig '+' : x = +theta_cF; '-' : x = -theta_cF.  Zaehlregel Rang (leichteste Kopie auf F') wie H456; Index (c_F = 2) nur zum Vergleich.
Verbote (Teil D): Z01, Datenfenster und s_b werden NICHT zur Auswahl von t benutzt; sie stehen nur in einer Einordnungszeile (Einordnung, nicht Auswahl).
Alles, was nicht konkret aus dem Bestand folgt, wird in Ergebnis_H457.md als zusaetzliche Wahl gefuehrt.
"""
import contextlib, io, math, os
from collections import Counter
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); base = os.path.join(HERE, "..")
P686 = os.path.join(base, "s8_re_sektor_h456", "k686_s8_re_h456.py")
_s = open(P686).read(); _s = _s[:_s.index('print(HDR); print("H456 (k686)')]
g = {"__name__": "k686pre", "__file__": P686}; _cwd = os.getcwd(); os.chdir(os.path.dirname(P686))
with contextlib.redirect_stdout(io.StringIO()): exec(compile(_s, P686, "exec"), g)
os.chdir(_cwd)
n683 = g["n683"]; n60 = g["n60"]
ALL, FORMS, COUNT, adm, rows_for = g["ALL"], g["FORMS"], g["COUNT"], g["adm"], g["rows_for"]
build_re, sols_r, stF, W_, Wd, Kc, tN, X, D0, Imat60, u60, rank_of, sgn_d, wrap, rad, deg, t_of = (g[k] for k in (
    "build_re", "sols_r", "stF", "W_", "Wd", "Kc", "tN", "X", "D0", "Imat60", "u60", "rank_of", "sgn_d", "wrap", "rad", "deg", "t_of"))
nprime, brannen_b, TABA = n683["nprime"], n683["brannen_b"], n683["TABA"]
sgs = g["sgs"]; R2 = math.sqrt(2.0); HDR = "=" * 150; RANKN = ["leichteste", "mittlere", "schwerste"]
np.set_printoptions(linewidth=200, suppress=True, precision=6, legacy="1.25")
KR = "Rang (leichteste auf F')"; KI = "Index (c_F = 2)"
R1 = [r for j in range(3) for r in ALL[(+1, "g", j)]]          # s_Re = +1, Reihenfolge g, 18 Zeilen (j = -t)
def tset(js): return sorted((-j) % 3 for j in js)

def phase_of(vec, direction):                                   # H325-Ablesung: Phase der Kopie bezueglich I (wie k660/k683)
    return math.atan2(vec @ (Imat60 @ u60(0.0, direction)), vec @ u60(0.0, direction))
def re_feld_phasen(sRe, order, j):
    W = W_(D0, tN, sRe, order, j); return np.array(deg([phase_of(W[k], tN[k]) for k in range(3)]))
def im_phasen(dR=15.0):
    c = n60["build"](tN, dR); U = c["U"]; K = Kc(U); npr = nprime(tN)
    thS = np.array(deg([phase_of(K[k], npr[k]) for k in range(3)]))
    bet = max(float(np.linalg.norm(K[k] - u60(rad(thS[k]), npr[k]))) for k in range(3))
    return c, np.array(c["th"]), thS, bet
def mem(xs, ths):                                               # alle x in +-theta_c (mod 360)?
    allowed = [wrap(s * t) for t in ths for s in (+1, -1)]
    return all(min(abs(wrap(x - a)) for a in allowed) < 1e-6 for x in xs)
def im_rows(c, read):
    """Im-Sektor: Loesungen x des Spektrums, leichtester Eigenvektor auf F (eF = 1), Kopie auf F, Zweig, Vorzeichen-Beziehung mit Ablesung read."""
    out = []
    for x in n60["spec_solutions"](c, "g"):
        eF = n60["analyse"](c, "g", rad(x))["eF"]; lam = 1 + R2 * math.cos(rad(x)); cF = int(np.argmin(np.abs(c["amp"] - lam)))
        br = "+" if abs(wrap(x - c["th"][cF])) < 1e-6 else "-"
        out.append(dict(x=x, onF=abs(eF - 1) < 1e-6, cF=cF, rk=rank_of({"amp": c["amp"]}, cF), br=br, sg=sgn_d(x), ok=(sgn_d(x) == sgn_d(read))))
    return out

print(HDR); print("H457 (k687)  Liest S8 im Re-Sektor den Strom oder das Feld (und legt das t, Bit B4, fest)?  Teile A-E gemaess Vorab_H457.md (ohne Urteil)"); print(HDR)
print(f"x = phi = {X:.10f} rad = {deg(X):.5f} Grad; Re-Feldphase delta0 = pi/12 (Strom-Phase 30 Grad = Re-Baum pi/6), Richtungen tN = (e1,e2,e4), s_Re = +-1, Reihenfolge g/g^-1, j = 0,1,2 (j = -t fuer g); eine Einheit I.")
print("Importiert (nicht kopiert): k686 (ALL, FORMS, COUNT), k683 (build_re, sols_r, stF, Kc, brannen_b, TABA), k660 (Im: build, analyse, spec_solutions), k682 (Kc, stF, Jcur) ueber k683.")

# ====================================================================================== A
print("\n" + HDR + "\nA  Regel R_C1 'jeder Sektor liest die Ebene, die C1 ihm zuordnet': Im-Sektor nachrechnen (Pflicht), dann Re-Sektor  (K1)\n" + HDR)
c_im, thF_im, thS_im, bet_im = im_phasen(15.0)
print("A0  Im-Sektor (H430: c > 0, delta_R = +15 Grad, I = R(e8)), beide Objekte aus denselben Feldern U_c:")
print(f"    Feld  (Phase der Feldrichtung)       : Kopien-Phasen {np.round(thF_im, 3)} (= -15, 105, 225 = 345, 105, 225), Ablesung der Kopie 0 = {wrap(thF_im[0]):+.3f} Grad (Vorzeichen {sgs(sgn_d(thF_im[0]))}); amp = {np.round(c_im['amp'], 5)}")
print(f"    Strom (Kommutator K_k = 1/2[U_(k+1), U_(k+2)] auf n'_k): Phasen {np.round(thS_im, 3)}, Betrag-Rest {bet_im:.1e}, Ablesung der Kopie 0 = {wrap(thS_im[0]):+.3f} Grad (Vorzeichen {sgs(sgn_d(thS_im[0]))}); Regel 'Phase = -(Summe der beiden anderen Feldphasen)': {np.round([wrap(-(thF_im[(k+1)%3] + thF_im[(k+2)%3])) for k in range(3)], 3)}")
IMF = im_rows(c_im, thF_im[0]); IMS = im_rows(c_im, thS_im[0])
print("    Loesungen x des Im-Spektrums (6): x | leichtester auf F' | Kopie auf F' | Rang | Zweig | sign x | S8a-Feld (sign x = Ablesung Feld) | S8a-Strom (sign x = Ablesung Strom)")
for a, b in zip(IMF, IMS):
    print(f"      x = {a['x']:6.1f} | {str(a['onF']):5s} | c_F = {a['cF']} | {RANKN[a['rk']]:10s} | {a['br']} | {sgs(a['sg'])} | {str(a['ok']):5s} | {str(b['ok']):5s}")
selF = [a for a in IMF if a["onF"] and a["ok"]]; selS = [a for a in IMS if a["onF"] and a["ok"]]
print(f"    Auswahl (leichtester Eigenvektor auf F' + S8a): mit Feld    : x = {[a['x'] for a in selF]}, Kopie {[a['cF'] for a in selF]}, Zweig {[a['br'] for a in selF]};")
print(f"                                                    mit Strom   : x = {[a['x'] for a in selS]}, Kopie {[a['cF'] for a in selS]}, Zweig {[a['br'] for a in selS]}.")
KNOWN = (len(selF) == 1 and abs(selF[0]["x"] - 225) < 1e-9 and selF[0]["br"] == "+" and abs(wrap(thF_im[0]) + 15) < 1e-9)
print(f"    Bekannte Im-Ablesung (H430/H456: Kopie 0 bei -15 Grad, d = 225, Zweig +) von 'Feld' reproduziert: {KNOWN};  von 'Strom' reproduziert: {len(selS) == 1 and abs(selS[0]['x'] - 225) < 1e-9 and selS[0]['br'] == '+'}.")
print("    -> Im Im-Sektor liest die Regel das FELD (C1) und gibt die bekannte Ablesung; 'Strom' im Im-Sektor gibt die andere Loesung x = 135 (Zweig -), widerspricht der bekannten Ablesung.")
print("A0b Spektrum-Mitgliedschaft (nachtraeglich gefunden, nicht Teil der Vorab-Regel): Liegen alle 6 Spektrum-x in {+-theta_c} des Objekts? (das Objekt, dessen Phasen die x-Beziehung x = +-theta_cF tragen)")
SOLS_IM = [a["x"] for a in IMF]
print(f"      Im: Feld {mem(SOLS_IM, thF_im)}, Strom {mem(SOLS_IM, thS_im)}")
MEMRE = {}
for j in range(3):
    c = build_re("g", j); S = sols_r(c, "g"); fp = re_feld_phasen(+1, "g", j); MEMRE[j] = (mem(S, fp), mem(S, c["th"]))
print(f"      Re (s_Re = +1, g, j = 0,1,2): Feld {[MEMRE[j][0] for j in range(3)]}, Strom {[MEMRE[j][1] for j in range(3)]}  (Re-Feld-Phasen j = 0: {np.round(re_feld_phasen(+1, 'g', 0), 1)}, Strom: {np.round(build_re('g', 0)['th'], 1)})")
print("      Das Re-Spektrum traegt die Strom-Phasen (Masse tragend, N2); die Feldphase -15 ist in Re keine Phase aus x = +-theta_c.")

print("\nA1  Re-Sektor unter R_C1 (Objekt = Strom): Ablesung der Kopie 0 und Auswahl (Rang, s_Re = +1, Reihenfolge g; t = -j mod 3):")
print("    t | j | Ablesung Strom K_0 (Vorz.) | Ablesung Feld W_0 (Vorz.) | leichteste Kopie | x unter S8a-Strom | Zweig | Zweig + ?")
RE_A = {}
for t in range(3):
    j = (-t) % 3; rows = ALL[(+1, "g", j)]; r0 = rows[0]
    sel = [r for r in rows if r["rk"] == 0 and r["sg"] == r["sS"]]
    RE_A[t] = sel
    print(f"    {t} | {j} | {r0['rS']:+8.3f} ({sgs(r0['sS'])})        | {r0['rF']:+8.3f} ({sgs(r0['sF'])})       | Kopie {sel[0]['cF'] if sel else '-'}         | {[r['x'] for r in sel]} | {[r['br'] for r in sel]} | {[r['br'] == '+' for r in sel]}")
tabS = {t: bool(RE_A[t]) for t in range(3)}
print(f"    Zulaessige t unter R_C1 (Rang, S8a-Strom): alle Zweige t in {tset(adm(R1, lambda r: FORMS['S8a-Strom'](r) and r['rk'] == 0))}; nur Zweig '+': t in {tset(adm(R1, lambda r: FORMS['S8a-Strom'](r) and r['rk'] == 0 and r['br'] == '+'))}.")
print(f"    Zum Vergleich Index (c_F = 2): alle Zweige t in {tset(adm(R1, lambda r: FORMS['S8a-Strom'](r) and r['cF'] == 2))}; nur Zweig '+': t in {tset(adm(R1, lambda r: FORMS['S8a-Strom'](r) and r['cF'] == 2 and r['br'] == '+'))}.")
R1m = [r for j in range(3) for r in ALL[(-1, "g", j)]]
print(f"    Spiegel s_Re = -1 (S6 mit -G): (Rang, S8a-Strom) alle Zweige t in {tset(adm(R1m, lambda r: FORMS['S8a-Strom'](r) and r['rk'] == 0))}; Zweig '+': t in {tset(adm(R1m, lambda r: FORMS['S8a-Strom'](r) and r['rk'] == 0 and r['br'] == '+'))}.")
print("    Der Wert 'Ablesung negativ' (S8c) gilt fuer Strom nur bei j = 2 (t = 1): S8a ist je Klasse eine eigene Bedingung, kein fester Wert; wie H456 A1.")

# ====================================================================================== B
print("\n" + HDR + "\nB  Gegenregeln 'beide Sektoren lesen dasselbe Objekt' und die umgekehrte Zuordnung: was geben sie im Im-Sektor? (K1)\n" + HDR)
def im_outcome(obj):
    sel = selF if obj == "Feld" else selS; ok = len(sel) == 1 and abs(sel[0]["x"] - 225) < 1e-9 and sel[0]["br"] == "+"
    return sel, ok
RULES = [("R_C1 (Im Feld, Re Strom)", "Feld", "Strom"), ("R_FF (beide Feld)", "Feld", "Feld"), ("R_SS (beide Strom)", "Strom", "Strom"), ("R_CS (Im Strom, Re Feld)", "Strom", "Feld")]
print("    Regel                     | Im liest | Im: x, Kopie, Zweig                    | reproduziert Im (225, Zweig +)? | Re liest | Re (Rang): t alle Zweige | Re (Rang): t nur Zweig +")
RESB = {}
for name, oi, orr in RULES:
    sel, ok = im_outcome(oi); pf = FORMS["S8a-Strom"] if orr == "Strom" else FORMS["S8a-Feld"]
    ta = tset(adm(R1, lambda r: pf(r) and r["rk"] == 0)); tp = tset(adm(R1, lambda r: pf(r) and r["rk"] == 0 and r["br"] == "+")); RESB[name] = (ok, ta, tp)
    print(f"    {name:25s} | {oi:5s}    | x {[a['x'] for a in sel]}, Kopie {[a['cF'] for a in sel]}, Zweig {str([a['br'] for a in sel]):6s} | {str(ok):5s}                           | {orr:6s}   | {ta}                | {tp}")
print("    Befund B1: Im-Sektor trennt NUR nach dem Objekt im Im-Sektor: Feld reproduziert, Strom nicht.  R_FF und R_C1 lesen im Im-Sektor beide das Feld: der Im-Sektor kann sie NICHT unterscheiden.")
print("    Befund B2: R_SS und R_CS scheitern am Im-Sektor (x = 135, Zweig -).  R_FF scheitert NICHT am Im-Sektor; R_FF unterscheidet sich von R_C1 erst im Re-Sektor (Zweig +: t = 2 gegen t in {0, 2}).")
print("    Befund B3: Was R_C1 von R_FF trennt, ist allein die Zuordnung 'Re liest die Ebene, die die Re-Massen traegt' (A0b: Spektrum-Mitgliedschaft; N2/C1).  Diese Uebertragung des Kriteriums 'Objekt der S8-Beziehung = Objekt, dessen Phasen x = +-theta_cF tragen' auf den Re-Sektor steht im Bestand nicht als Satz (H430/H325 formulieren S8a nur fuer den Im-Sektor): zusaetzliche Wahl (oder nachtraegliches Kriterium).")

# ====================================================================================== C
print("\n" + HDR + "\nC  Zweig: Folgt Zweig '+' im Re-Sektor aus S3 (gemeinsamer Versatz)? Ist Zweig '-' mit S3 unvertraeglich?  (K2)\n" + HDR)
print("C0  S3 im Bestand: 'Baeume pi/6 und pi/12 mit gemeinsamem Versatz' (H173, H273); H291/H455: Versatz = Phase e^{i phi} auf C^7 bei festem Kern; H430: der Versatz j = k + 1 im Im-Sektor ist psi.")
print("    Zwei Lesarten sind pruefbar: (S3-W) Wert/Winkel: Baumwerte und gemeinsame Verschiebung phi (wirkt auf die Kopien-Phasen theta_k, Betraege amp_k);")
print("    (S3-Z) Z3-Struktur: Brannen-Versatz b_k - k (amp_k = 1 + sqrt2 cos(x + 120 b_k)) ist in allen Kopien gleich ('einheitlich'), im Im-Sektor (1,1,1) (H430/H453).")
print("C1  (S3-W) Ist das Spektrum (und damit alles, was S3 ueber Baumwerte und phi sagt) blind gegen den Zweig?  Loesungsmenge unter x -> -x, Zeilenzahlen je Zweig, an Baum und 30 +- phi, Im und Re:")
def closed_neg(xs): return all(any(abs(wrap(-x - y)) < 1e-6 for y in xs) for x in xs)
chk = []
for lab, th0 in (("Re 30", 30.0), ("Re 30 - phi", 30.0 - deg(X)), ("Re 30 + phi", 30.0 + deg(X)), ("Im -15", -15.0), ("Im -15 - phi", -15.0 - deg(X)), ("Im -15 + phi", -15.0 + deg(X))):
    ths = [th0 + 120 * k for k in range(3)]; am = np.array([1 + R2 * math.cos(rad(t)) for t in ths])
    xs = sorted({round((s * t) % 360, 6) for t in ths for s in (1, -1)}); lams = sorted(np.round(am, 9))
    ok = closed_neg(xs); chk.append(ok)
    nplus = sum(1 for x in xs if any(abs(wrap(x - t)) < 1e-6 for t in ths)); nminus = sum(1 for x in xs if any(abs(wrap(x + t)) < 1e-6 for t in ths))
    print(f"      {lab:14s}: x-Menge {np.round(xs, 3)} unter x -> -x abgeschlossen: {ok}; Zeilen mit Zweig + (x = +theta): {nplus}, Zweig - (x = -theta): {nminus}")
dev = 0.0
for xx in (17.0, 41.3, deg(X), 100.0):
    for j in range(3):
        cc = build_re("g", j); dev = max(dev, float(np.abs(np.linalg.eigvalsh(g["C6r"](cc, "g", rad(xx))) - np.linalg.eigvalsh(g["C6r"](cc, "g", -rad(xx)))).max()))
    dev = max(dev, float(np.abs(np.linalg.eigvalsh(n60["C6"](c_im, "g", rad(xx))) - np.linalg.eigvalsh(n60["C6"](c_im, "g", -rad(xx)))).max()))
print(f"    Matrix-Kontrolle: Spektrum von C(x) gegen C(-x) (Re j = 0,1,2 mit C6r, Im mit k660-C6; x = 17, 41,3, phi, 100 Grad): max Abweichung {dev:.1e}")
print(f"    -> Spektrum, Baumwerte, Betraege und die gemeinsame Verschiebung phi sehen den Zweig nicht (Abgeschlossenheit {all(chk)}); (S3-W) laesst beide Zweige zu.  Die Bahn (C_tau(x - 120) = C_g(x)) gilt fuer beide Zweige (H456, Rest 1e-16).")
print("C2  (S3-Z) einheitlicher Z3-Versatz  <=>  Zweig '+', exakt ueber alle Konfigurationen (s_Re = +-1, Reihenfolge g, j = 0,1,2: 36 Zeilen mit je 6 x; dazu 6 Im-Zeilen):")
cnt = Counter()
for (sRe, order, j), rows in ALL.items():
    if order != "g": continue
    for r in rows:
        b = brannen_b(r["amp"], r["x"]); off = [None if b[k] is None else (b[k] - k) % 3 for k in range(3)]; uni = (None not in off) and len(set(off)) == 1
        cnt[(r["br"], uni)] += 1
print(f"    Re: Zweig + einheitlich {cnt[('+', True)]}, Zweig + nicht einheitlich {cnt[('+', False)]}, Zweig - einheitlich {cnt[('-', True)]}, Zweig - nicht einheitlich {cnt[('-', False)]} (Summe {sum(cnt.values())})")
cim = Counter()
for a in IMF:
    b = brannen_b(c_im["amp"], a["x"]); off = [None if b[k] is None else (b[k] - k) % 3 for k in range(3)]; uni = (None not in off) and len(set(off)) == 1; cim[(a["br"], uni)] += 1
_bi = brannen_b(c_im["amp"], 225.0); _offi = [(_bi[k] - k) % 3 for k in range(3)]
print(f"    Im: Zweig + einheitlich {cim[('+', True)]}, Zweig + nicht einheitlich {cim[('+', False)]}, Zweig - einheitlich {cim[('-', True)]}, Zweig - nicht einheitlich {cim[('-', False)]}  (gewaehltes x = 225: b = {_bi}, Versatz b_k - k = {_offi}, c_F = 2)")
EQV = cnt[('+', False)] == 0 and cnt[('-', True)] == 0
print(f"    Aequivalenz Zweig '+' <=> einheitlicher Versatz im Re-Sektor (und Im): {EQV and cim[('-', True)] == 0 and cim[('+', False)] == 0}.  Zweig '-' ist mit (S3-Z) unvertraeglich, mit (S3-W) vertraeglich.")
print("C3  Welcher Versatz-WERT? (S3-Z mit gleichem Wert wie Im, b_k - k = (1,1,1), d.h. c_F = 2 = Kopie 2 auf F', Zweig '+'): zugelassene t je Regel (s_Re = +1, Reihenfolge g):")
for lab, pf in (("S8a-Strom", FORMS["S8a-Strom"]), ("S8a-Feld", FORMS["S8a-Feld"]), ("S8c (-1)", FORMS["S8c (S8-Im, -1)"])):
    jI = adm(R1, lambda r: pf(r) and r["br"] == "+" and r["cF"] == 2); jR = adm(R1, lambda r: pf(r) and r["br"] == "+" and r["rk"] == 0)
    print(f"      {lab:10s}: Zweig +, c_F = 2 (Versatz wie Im): t in {tset(jI)};   Zweig +, Rang 0 (Versatz -c_F beliebig): t in {tset(jR)}; Versatz-Werte (-c_F mod 3) der Rang-Zeilen: {sorted({(-r['cF']) % 3 for r in R1 if pf(r) and r['br'] == '+' and r['rk'] == 0})}")
print("    Befund C3: 'Versatz wie Im' (Wert 1) und Rang-Lesart schliessen sich unter R_C1 aus (Rang-Zeilen haben Versatz 2 bzw. 0, nicht 1); 'Versatz wie Im' faellt mit der Index-Lesart (c_F = 2) zusammen und gibt t = 2.")
print("    Ergebnis C: Exakt gilt: Zweig + <=> einheitlicher Z3-Versatz.  S3 im Bestandswortlaut (Baumwerte, gemeinsame Phase phi) sieht den Zweig nicht (C1).  'Zweig + folgt aus S3' ist deshalb nur mit der Uebertragung 'S3 verlangt einheitlichen Z3-Versatz auch im Re-Sektor' wahr (= H453 Variante Ca / H456 S8b): zusaetzliche Wahl.")

# ====================================================================================== D
print("\n" + HDR + "\nD  Zulaessige t unter A + C (ohne Z01, Datenfenster, s_b); trennt eine Bestandsbedingung t = 0 von t = 2?  (K3, K4)\n" + HDR)
A_all = tset(adm(R1, lambda r: FORMS["S8a-Strom"](r) and r["rk"] == 0)); A_plus = tset(adm(R1, lambda r: FORMS["S8a-Strom"](r) and r["rk"] == 0 and r["br"] == "+"))
print(f"D0  A (R_C1: Strom, Rang): t in {A_all}; A + C ((S3-Z), Zweig +): t in {A_plus}  -> nicht eindeutig (K3).  Ohne die Uebertragung C bleiben alle drei t.")
print("D1  Bestandsbedingungen je Klasse j (t = -j mod 3), s_Re = +1, Reihenfolge g; gleich fuer alle j heisst: trennt nicht:")
print("    t | j | Pruefgl. Rest x=0 | Rest x=phi | lam-Vorzeichen (H264) x=0 | Bahn-Rest | |amp| sortiert (Baum) | leichteste / schwerste Kopie | Strom-Ablesung Kopie 0")
SEP = {}
for t in range(3):
    j = (-t) % 3; s0 = stF(Wd(D0, 0.0, tN, +1, "g", j)); s1 = stF(Wd(D0, X, tN, +1, "g", j)); c0 = build_re("g", j)
    ob = max(float(np.abs(np.linalg.matrix_power(c0["ops"]["tau"], k) @ c0["K"][0] - c0["K"][k]).max()) for k in range(3))
    rk = [rank_of(c0, k) for k in range(3)]
    SEP[j] = (round(s0["rest"], 9), round(s1["rest"], 9), s1["sg"], round(ob, 9), tuple(np.round(np.sort(np.abs(c0["amp"])), 6)))
    print(f"    {t} | {j} | {s0['rest']:.2e}          | {s1['rest']:.6f}   | {sgs(s0['sg'])} (x=phi: {sgs(s1['sg'])})            | {ob:.1e} | {np.round(np.sort(np.abs(c0['amp'])), 4)} | Kopie {rk.index(0)} / Kopie {rk.index(2)}          | {c0['th'][0]:+.1f} Grad")
same = len({SEP[j] for j in range(3)}) == 1
print(f"    Pruefgleichung (Rest, lam-Vorzeichen), Bahn und Betrags-Satz (S3) sind fuer alle j gleich: {same}.  H264-Vorzeichen (lam > 0, nur das Strom-Vorzeichen, H448) ebenso.  -> keine dieser Bedingungen trennt t = 0 von t = 2.")
print("D2  Bleibt eine Bestandsbedingung, die j = 0 (t = 0) von j = 1 (t = 2) trennt?  Zuordnung der Massenordnung zum Ort (H422/H247/H263, Kopien-Lesart): 'Ort 0 traegt die schwerste Kopie' (im Im-Sektor hergeleitet: U_0 schwerste im Fenster (0, 60 Grad)):")
heavy0 = [j for j in range(3) if rank_of(build_re("g", j), 0) == 2]; light0 = [j for j in range(3) if rank_of(build_re("g", j), 0) == 0]
th0 = {j: build_re("g", j)["th"][0] for j in range(3)}
print(f"    Re (Rang, S8a-Strom): schwerste Kopie ist Kopie 0 bei j in {heavy0} (t in {tset(heavy0)}); leichteste ist Kopie 0 bei j in {light0}; Kopie-0-Phase je j: {np.round([th0[j] for j in range(3)], 1)} (Fenster (0, 60) nur j = 0).  Im: Kopie 0 = schwerste (th = -15, amp {c_im['amp'][0]:.4f}).")
t_d2 = sorted(set(tset(adm(R1, lambda r: FORMS['S8a-Strom'](r) and r['rk'] == 0 and r['br'] == '+'))) & set(tset(heavy0)))
print(f"    Kombination A + C + D2: t in {t_d2} (eindeutig: {len(t_d2) == 1}).  H422 ist im Im-Sektor hergeleitet; fuer den Re-Sektor gibt es keinen Bestandssatz 'Ort 0 traegt die schwerste Kopie' (H453: 'Klasse j geht in keine Regel ein'; H263/Z5 setzt j = 0): Uebertragung = zusaetzliche Wahl, und sie steht dem H263/Z5-Satz 'j = 0' (H447, H449) nahe; ob gleichwertig, ist hier nicht geprueft (nachtraeglich gefunden).")
print("D3  Einordnung, NICHT zur Auswahl benutzt (Z01 / Datenfenster / s_b): Lage a(phi), Z01-Treffer, s_b je t (k683 TABA, s_Re = +1, eps = +1):")
for t in range(3):
    d = TABA[(+1, t, +1)]; print(f"      t = {t}: a(phi) = {d['a']:+10.4f} Grad, Z01 exakt {d['hit']}, s_b {d['sb']}")
print("    Variante Index (c_F = 2) + Zweig '+' + S8a-Strom: t in " + str(tset(adm(R1, lambda r: FORMS['S8a-Strom'](r) and r['cF'] == 2 and r['br'] == '+'))) + "  (eindeutig t = 2; Index ist keine Bestandsregel im Re-Sektor, H456 B).  R_FF + Rang + Zweig +: t in " + str(tset(adm(R1, lambda r: FORMS['S8a-Feld'](r) and r['rk'] == 0 and r['br'] == '+'))) + ".")

# ====================================================================================== E
print("\n" + HDR + "\nE  Kontrolle: H456-Tabelle (Rang/Index x S8a-Strom/Feld/S8b/S8c; alle Zweige | Zweig +) reproduzieren\n" + HDR)
H456 = {  # aus Ergebnis_H456.md, Tabelle C (t-Mengen)
    ("S8a-Strom", KR): ([0, 1, 2], [0, 2]), ("S8a-Feld", KR): ([0, 1, 2], [2]), ("S8b (x=+theta_cF)", KR): ([0, 1, 2], [0, 1, 2]), ("S8c (S8-Im, -1)", KR): ([0, 1, 2], []),
    ("S8a-Strom", KI): ([0, 1, 2], [2]), ("S8a-Feld", KI): ([0, 1, 2], [0, 2]), ("S8c (S8-Im, -1)", KI): ([0, 1, 2], [0])}
okE = True
for (fn, cn), (ta, tp) in H456.items():
    p = FORMS[fn]; cp = COUNT[cn]
    a = tset(adm(R1, lambda r: p(r) and cp(r))); b = tset(adm(R1, lambda r: p(r) and cp(r) and r["br"] == "+")); okE &= (a == ta and b == tp)
    print(f"    {fn:20s} + {cn:24s}: alle Zweige t {a} (H456 {ta}) | Zweig + t {b} (H456 {tp})  gleich: {a == ta and b == tp}")
print(f"    H456-Tabelle reproduziert: {okE}.  Zweig je Klasse (Rang, S8a-Strom): " + str({j: [r['br'] for r in ALL[(+1, 'g', j)] if r['rk'] == 0 and r['sg'] == r['sS']] for j in range(3)}) + "  (H456: j = 0, 1 Zweig +, j = 2 Zweig -).")

# ====================================================================================== Kriterien
print("\n" + HDR + "\nKriterien (Zahlen; das Urteil steht in Ergebnis_H457.md)\n" + HDR)
print(f"K1  R_C1 reproduziert Im (225, Zweig +, Ablesung -15): {KNOWN}.  Gegenregeln am Im-Sektor: R_SS scheitert {not RESB['R_SS (beide Strom)'][0]}, R_CS scheitert {not RESB['R_CS (Im Strom, Re Feld)'][0]}, R_FF scheitert {not RESB['R_FF (beide Feld)'][0]} (reproduziert Im).  Re-Objekt = Strom folgt nur ueber die Uebertragung 'Objekt der S8a-Beziehung = Masse tragende Ebene' (A0b, B3).")
print(f"K2  Zweig - ist mit (S3-Z) unvertraeglich (Aequivalenz exakt: {EQV}); mit S3 im Wortlaut (Baumwerte, phi) vertraeglich (C1: Zweig-blind {all(chk)}).")
print(f"K3  t unter A + C: {A_plus} (nicht eindeutig); Pruefgleichung, H264-lam, Bahn, S3-Betraege j-blind: {same}; nur die Uebertragung 'Ort 0 = schwerste Kopie' (D2) gibt {t_d2}.")
print(f"K4  Eindeutiges t = 0: unter A + C nein (t in {A_plus}); unter A + C + D2 (Uebertragung) t in {t_d2}.")
print("\nEnde k687.")
