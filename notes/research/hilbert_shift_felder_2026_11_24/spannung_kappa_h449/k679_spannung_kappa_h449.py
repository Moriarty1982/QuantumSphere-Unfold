"""k679 (H449): Spannung kappa = 1 gegen 2: passen Pruefgleichung und Z01 im Re-Sektor zu derselben Lesart? T1-T5 gemaess Vorab_H449.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k679_spannung_kappa_h449.py > k679_out.txt
Baut auf k678/k677/k676 auf: die Definitionen von k676 (bis 'tN = N3; tG = G3') werden per exec ohne deren Ausgaben geladen
(Pfad relativ zu diesem Ordner: ../strom_gerade_sa_h446/k676_strom_gerade_sa_h446.py). Aus k676/k678 uebernommen: fields, Jcur, nprime, pg, sig_of, cv_F, cv_S, lage_of,
classify_hit, rows_a, fmt_rows, field_params, com, mul, G2, CFl; pgY/edgeY/orient/line_of aus k678 (hier wortgleich neu definiert).
NEU gegenueber k676-k678: Ebene und kappa werden NICHT unabhaengig gewaehlt. Der Re-Sektor wird als FELDER W_k = u(2 pi (pos_k + j)/3 - s_Re*delta, n_k) gelesen;
die Stroeme sind die tatsaechlichen Kommutatoren K_k = 1/2 [W_{k+1}, W_{k+2}] (Zuordnung H263: Kopie k <-> Kante gegenueber). Pruefgleichung und Lage kommen aus diesen Objekten.
Annahmen (die Vorab-Notiz legt sie nicht fest; wie in k678, ergaenzt):
  (A1) Feldphase delta(x): 'pi/12' (Im-Baum, kappa 1): delta = (pi/6 - x)/2; 'pi/6' (Re-Baum, kappa 2): delta = pi/6 - x (Konvention k676 Re_fields). s_Re = +1 <=> +G (S6, sign(delta) = s_Re).
  (A2) Richtungen n_k der Felder: 'Gerade o=+1' = tG = (e1,e2,e3?) kanonisch, 'Gerade o=-1' = (tG1, tG0, tG2), 'ohne Gerade' = tN = (e1,e2,e4) (kanonisch (N)); fuer T1/T5(d) alle 336 Geradentripel
      bzw. alle 1344 (N)-Faelle. Reihenfolge g = Positionen (0,1,2), g^-1 = (0,2,1); j = 0,1,2.
  (A3) Pruefgleichung (Form k510/k512, 2G = G2): [Y_e,Y_f] = lam * sigma * c_ef^g (2G) Y_g; lam Kleinste-Quadrate-Anpassung mit sigma = +1; sigma_lam = sign(lam); 'exakt' = Rest < 1e-9 und |lam| > 1e-12.
      Ebene F (Feldebene): Y_ab = 1/2 [W_a, W_b]. Ebene S (Stromebene, echte Kommutator-Stroeme): Y_(01) = K_2, Y_(12) = K_0, Y_(02) = -K_1 (Form S von k678 an den echten K_k).
      Beide sind ANALYTISCH dieselbe Gleichung (Y_(01) = 1/2 [W_0,W_1] = K_2 usw.); die Identitaet wird numerisch gedruckt. Zusatzspalte W: Form S mit den Feldern W selbst als Y (k678-Lesart 'W ist schon ein Strom').
  (A4) Positive Frequenz (lam > 0 unter +G) wie in k678 T2: sigma_lam muss der Regel sigma * sign(delta) * eps * l = C genuegen (C = +1 aus H293 Im (N), eps = +1 (S8, i := +2G),
      l = +1 ohne Gerade, l = -1 auf einer Geraden (H446 T2/T5)); sigma_req = C / (s_Re * eps * l). Ohne diese Regel (nur Rest) werden die Zaehlungen zusaetzlich getrennt angegeben.
  (A5) Lage: Kopien-Vektor c(x) - c(0), a = lage_of(...); Ebene F: c = cv_F(W, n) = Komponente der FELDER W entlang n ([W_2.n_2, W_0.n_0, W_1.n_1]);
      Ebene S: c = cv_S(W, n) = Komponente der echten Kommutator-Stroeme K entlang n' (identisch cv_F(K, n'), numerisch geprueft). Ziel Z01 = -30 Grad - x/2, Treffer (2e-6/2e-5) ueber das x-Raster von k678.
      s_b-Fit: rows_a(a(phi), sIm = +1) (S8 c > 0), wie k678.
  (A6) 'konsistent' (T2): Pruefgleichung exakt auf Ebene F/S (identisch) bei x = 0 UND sigma_lam = sigma_req UND s_Re = +1 UND Z01 exakt auf mindestens einer Lage-Ebene (F oder S); Varianten
      (ohne sigma-Regel; ohne s_Re-Einschraenkung; gleiche Ebene fuer Pruefgleichung und Lage ist wegen der Identitaet F = S der Pruefgleichung nicht zusaetzlich einschraenkend) getrennt gezaehlt.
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
tN = N3; tG = G3; casesN = list(cases(NONCOL)); casesG = list(cases(LINES))
HDR = "=" * 150
TOL = 1e-9
EPS = +1; L_LINE = -1; L_NOLINE = +1

def pgY(Y, I2=None):
    I2 = G2 if I2 is None else I2
    Ls, Rs = [], []
    for (x_, y_), coef in CFl.items():
        Ls.append(com(Y[x_], Y[y_])); Rs.append(sum(c * (I2 @ Y[g_]) for g_, c in enumerate(coef)))
    Ls, Rs = np.array(Ls), np.array(Rs)
    if np.sum(Ls ** 2) < 1e-20 or np.sum(Rs ** 2) < 1e-20: return 1.0, 0.0
    lam = np.sum(Ls * Rs) / np.sum(Rs * Rs)
    return float(np.sqrt(np.sum((Ls - lam * Rs) ** 2) / np.sum(Ls ** 2))), float(lam)
def edgeY(K, sJ=1): return [sJ * K[2], sJ * K[0], -sJ * K[1]]
def sgn(l): return 0 if abs(l) < 1e-12 else (1 if l > 0 else -1)
def orient(trip): return int(np.sign(round(float(mul(trip[0], trip[1])[:8] @ trip[2][:8]), 9)))
def acom(a, b): return mul(a, b) + mul(b, a)
tGm = [tG[1], tG[0], tG[2]]
DIRS = [("Gerade o=+1", tG, -1), ("Gerade o=-1", tGm, -1), ("ohne Gerade (N)", tN, +1)]   # (Name, Richtungen, l)

def Wf(d0, x, trip, sRe, order, j):
    dc = (PI6 - x) / (2.0 if d0 == "pi/12" else 1.0)
    return fields(sRe * dc, trip, order, j)
def Kcur(W): return [0.5 * c for c in Jcur(W)]
def phases_deg(d0, x, sRe, order, j):
    dc = (PI6 - x) / (2.0 if d0 == "pi/12" else 1.0)
    return [deg(2 * math.pi * (POS[order][m] + j) / 3 - sRe * dc) for m in range(3)]
def wr(p): return (p + 180.0) % 360.0 - 180.0
def stF(W): r, lam = pg(list(W)); return dict(rest=r, lam=lam, sg=sgn(lam))
def stS(W): r, lam = pgY(edgeY(Kcur(W))); return dict(rest=r, lam=lam, sg=sgn(lam))
def stWd(W): r, lam = pgY(edgeY(list(W))); return dict(rest=r, lam=lam, sg=sgn(lam))
def exact(s): return s['rest'] < TOL and s['sg'] != 0
def lagefun(level, d0, sRe, order, j, trip):
    cvf = cv_F if level == "F" else cv_S
    def cvv(x): return cvf(Wf(d0, x, trip, sRe, order, j), trip)
    c0 = cvv(0.0)
    return lambda x: lage_of(cvv(x) - c0)[0]
def lage_row(level, cfg, trip):
    d0, sRe, order, j = cfg; f = lagefun(level, d0, sRe, order, j, trip); hit, mv, md = classify_hit(f); a = f(X)
    return a, dadx(f, X), hit, mv, md
def sbtxt(a): return fmt_rows(rows_a(a, +1))
def sb_list(a): return [(r[0], r[1]) for r in rows_a(a, +1)]

print(HDR); print("H449 (k679)  Spannung kappa = 1 gegen kappa = 2: T1-T5 gemaess Vorab_H449.md (ohne Urteil)"); print(HDR)
print("Annahme: (A1) Feldphase delta(x): 'pi/12' (Im-Baum, kappa 1) delta = (pi/6 - x)/2; 'pi/6' (Re-Baum, kappa 2) delta = pi/6 - x; s_Re = +1 <=> +G (S6); Phase des Feldes W_k = 2 pi (pos_k + j)/3 - s_Re delta.")
print("Annahme: (A2) Richtungen: 'Gerade o=+1' tG, 'Gerade o=-1' (tG1,tG0,tG2), 'ohne Gerade (N)' tN = (e1,e2,e4); T1/T5(d): alle 336 Geradentripel bzw. alle 1344 (N)-Faelle; Reihenfolge g=(0,1,2), g^-1=(0,2,1); j = 0,1,2.")
print("Annahme: (A3) Pruefgleichung [Y_e,Y_f] = lam sigma c (2G) Y_g (k510/k512); Ebene F: Y = 1/2 [W_a,W_b]; Ebene S: Y_(01) = K_2, Y_(12) = K_0, Y_(02) = -K_1 mit den echten Kommutator-Stroemen K_k = 1/2 [W_k+1, W_k+2] (H263 'gegenueber');")
print("         F und S sind dieselbe Gleichung (Identitaet unten geprueft); Zusatzspalte W: Form S mit den Feldern W selbst als Y (k678-Lesart, W schon ein Strom). 'exakt' = Rest < 1e-9, |lam| > 1e-12.")
print("Annahme: (A4) lam > 0 unter +G wie k678 T2: sigma_lam = sigma_req = C / (s_Re eps l), C = +1 (H293 Im (N)), eps = +1 (S8), l = +1 ohne Gerade, l = -1 auf Gerade (H446); Zaehlungen ohne diese Regel zusaetzlich.")
print("Annahme: (A5) Lage F = Komponenten der FELDER W entlang n (cv_F), Lage S = Komponenten der echten Kommutator-Stroeme entlang n' (cv_S = cv_F(K, n'), geprueft); Ziel Z01 = -30 Grad - x/2, Treffer 2e-6/2e-5 ueber das x-Raster; s_b-Fit rows_a (sIm +1, S8 c>0).")
print("Annahme: (A6) konsistent = Pruefgleichung exakt (x = 0, Ebene F = S) UND sigma_lam = sigma_req UND s_Re = +1 UND Z01 exakt auf Lage F oder S; Varianten getrennt gezaehlt.")
print(f"x = phi = {X:.10f} rad = {deg(X):.5f} Grad; Z01(phi) = {z01(X):.6f} Grad; (N)-Faelle {len(casesN)}, Geradentripel {len(casesG)}; Orientierungen: o(tG) = {orient(tG):+d}, o(tG-vertauscht) = {orient(tGm):+d}, o(tN) = {orient(tN):+d}; Basis passt {fits(BAS)}, B2 passt {fits(B2)}")
CFG = [(d0, sRe, order, j) for d0 in ("pi/12", "pi/6") for order in ("g", "g^-1") for sRe in (+1, -1) for j in range(3)]

# ======================================================================================================= T1
print("\n" + HDR + "\nT1  Kommutator-Abbildung: Phase, Betrag, Umlaufrichtung, Richtung, Klasse j der Stroeme K_k = 1/2 [W_k+1, W_k+2] fuer Felder W_k (alle Konfigurationen)\n" + HDR)
print("  Konvention: Phase p_k = atan2(Im-Teil, Re-Teil) der Komponente von K_k entlang n'_k = n_k+1 x n_k+2 / |.| (field_params); Feldphase phi_k = 2 pi (pos_k + j)/3 - s_Re delta;")
print("  Abbildung geprueft: p_K,k = -(phi_k+1 + phi_k+2) (mod 360)? Umlauf = Vorzeichen von wr(p_1 - p_0) (Schritt in k-Richtung, in Positionen: g = +, g^-1 = -); Betrag = |K_k . n'_k|; Rest = Anteil von K_k ausserhalb n'_k.")
t0 = time.time()
agg = defaultdict(lambda: dict(n=0, ok=0, amp=[], res=[], err=[], line=set()))
for name, trip, l in DIRS:
    for cfg in CFG:
        d0, sRe, order, j = cfg; W = Wf(d0, 0.0, trip, sRe, order, j); K = Kcur(W); npr = nprime(trip)
        ph = phases_deg(d0, 0.0, sRe, order, j); pk = []; amps = []; ress = []
        for k in range(3):
            a_, p_, r_ = field_params(K[k], npr[k]); pk.append(p_); amps.append(a_); ress.append(r_)
        pred = [-(ph[(k + 1) % 3] + ph[(k + 2) % 3]) for k in range(3)]
        err = max(abs(wr(pk[k] - pred[k])) for k in range(3))
        dF = [wr(ph[(k + 1) % 3] - ph[k]) for k in range(2)]; dK = [wr(pk[(k + 1) % 3] - pk[k]) for k in range(2)]
        aggk = agg[(d0, sRe, order, j)]
        aggk['n'] += 1; aggk['ok'] += err < 1e-8; aggk['amp'] += amps; aggk['res'] += ress; aggk['err'].append(err)
print("  Konfiguration (delta, s_Re, Reihenf., j) | Feldphasen phi_k [Grad] | Strom-Phasen p_k [Grad] (Gerade o=+1) | -(Summe der beiden anderen) | max Abw. (alle 3 Richtungssaetze) | Betrag min..max | Rest max | Umlauf Feld/Strom | delta_K = (p_0 - 2 pi pos_0/3 ...)")
for cfg in CFG:
    d0, sRe, order, j = cfg; trip = tG; W = Wf(d0, 0.0, trip, sRe, order, j); K = Kcur(W); npr = nprime(trip)
    ph = phases_deg(d0, 0.0, sRe, order, j); pk = [field_params(K[k], npr[k])[1] for k in range(3)]
    pred = [(-(ph[(k + 1) % 3] + ph[(k + 2) % 3])) for k in range(3)]
    dc = (PI6 - 0.0) / (2.0 if d0 == "pi/12" else 1.0)
    # Stromphase in der Form 2 pi (pos_k + j')/3 + s_K * 2 delta: bestimme s_K (Vorzeichen des delta-Anteils) und j' aus p_k
    pos = [POS[order][m] for m in range(3)]
    best = None
    for sK in (+1, -1):
        for jj in range(3):
            e = max(abs(wr(pk[m] - deg(2 * math.pi * (pos[m] + jj) / 3 + sK * 2 * sRe * dc))) for m in range(3))
            if best is None or e < best[0]: best = (e, sK, jj)
    fu = wr(ph[1] - ph[0]); ku = wr(pk[1] - pk[0]); ag = agg[cfg]
    print(f"  {d0:5s} {sRe:+d} {order:5s} {j} | {[round(wr(p), 2) for p in ph]} | {[round(wr(p), 2) for p in pk]} | {[round(wr(p), 2) for p in pred]} | {max(ag['err']):.1e} | {min(ag['amp']):.6f}..{max(ag['amp']):.6f} | {max(ag['res']):.1e} | F {fu:+.0f} / K {ku:+.0f} | Strom = 2 pi (pos + j'={best[2]})/3 + ({best[1]:+d}) 2 s_Re delta, Abw. {best[0]:.1e}")
tot = sum(a['n'] for a in agg.values()); okn = sum(a['ok'] for a in agg.values())
print(f"  Zusammenfassung (3 Richtungssaetze x 24 Konfigurationen = {tot}): p_K,k = -(phi_k+1 + phi_k+2) exakt (< 1e-8) in {okn} von {tot}; Betrag |K_k . n'_k| = 1 und Rest 0 in allen: min {min(min(a['amp']) for a in agg.values()):.6f}, max {max(max(a['amp']) for a in agg.values()):.6f}, Rest max {max(max(a['res']) for a in agg.values()):.1e}")
# alle Richtungen
nbad = 0; nall = 0; mx = 0.0; mxa = 0.0
for trips in (casesG, casesN):
    for trip in trips:
        npr = nprime(trip)
        for cfg in [(d0, sRe, order, 0) for d0 in ("pi/12", "pi/6") for order in ("g", "g^-1") for sRe in (+1, -1)]:
            d0, sRe, order, j = cfg; W = Wf(d0, 0.0, trip, sRe, order, j); K = Kcur(W); ph = phases_deg(d0, 0.0, sRe, order, j)
            for k in range(3):
                a_, p_, r_ = field_params(K[k], npr[k]); pred = -(ph[(k + 1) % 3] + ph[(k + 2) % 3])
                e = abs(wr(p_ - pred)); mx = max(mx, e); mxa = max(mxa, abs(a_ - 1.0) + r_); nall += 1; nbad += e > 1e-8
print(f"  Alle 336 Geradentripel und alle 1344 (N)-Faelle (je 8 Konfigurationen mit j = 0, 3 Strome): {nall} Strome, Abbildung p_K = -(Summe der beiden anderen) verletzt in {nbad}; max Phasenabw. {mx:.1e} Grad; max |Betrag - 1| + Rest {mxa:.1e}  (Rechenzeit {time.time() - t0:.0f} s)")
print("  Lesart der Abbildung: p_K,k = -(phi_k+1 + phi_k+2) = 2 pi (pos_k - 2j)/3 + 2 s_Re delta  (Summe der drei Positionen = 3 = 0 mod 3).")
print("   -> Phase: delta -> 2 delta (doppelt); das Vorzeichen des delta-Anteils kehrt um (Feld -s_Re delta, Strom +2 s_Re delta); der Positionsanteil pos_k bleibt, der Umlauf in k ist in der Konvention p_K = -Summe gleich dem des Feldes (Spalte 'Umlauf': F und K gleich);")
print("      Klasse: j' = -2j = j (mod 3), also j -> j (bei delta = pi/6 ist 2 delta = 60 Grad = -60 Grad mod 120 Grad; die Anpassung 'Strom = 2 pi (pos + j')/3 +- 2 s_Re delta' ist dort mehrdeutig, die Abbildung p_K = -Summe ist es nicht); Betrag 1 (Normierung 1/2 [,]);")
print("      Richtung n'_k = n_k+1 x n_k+2 / |.| (Kopie k <-> Kante gegenueber, H263), Rest 0 (Strom liegt in der Ebene der Richtung n'_k).")
print("      Umlaufrichtung: in der Konvention p_K = +Summe (H293-Papierform 'Summe der beiden anderen') ist sie gegenueber dem Feld umgekehrt (Positionsanteil -2 pi pos_k/3); in der gerechneten Konvention p_K = -Summe (Phase relativ zur Richtung n'_k) ist sie gleich. Beide Lesarten haben 2 delta und umgekehrtes delta-Vorzeichen.")

# ======================================================================================================= T2
print("\n" + HDR + "\nT2  Tabelle aller Kombinationen (x = 0 fuer die Pruefgleichung; Lage a(phi), da/dx am x-Raster); 'F'/'S' = Pruefgleichung Feld-/Stromebene, 'W' = Form S mit W als Y\n" + HDR)
ident = 0.0
print("  Richtung           delta  Reihenf. s_Re j | F: lam / sigma / Rest | S (echte K): lam / sigma / Rest | W: lam / sigma / Rest | sigma_req | Lage F: a(phi) da/dx Z01 | Lage S: a(phi) da/dx Z01 | konsistent")
TAB = []
t0 = time.time()
for name, trip, l in DIRS:
    for cfg in CFG:
        d0, sRe, order, j = cfg
        W = Wf(d0, 0.0, trip, sRe, order, j); sf, ss, sw = stF(W), stS(W), stWd(W)
        ident = max(ident, abs(sf['lam'] - ss['lam']) + abs(sf['rest'] - ss['rest']))
        sr = (1 if sRe * EPS * l > 0 else -1)
        aF, dF_, hF, mvF, mdF = lage_row("F", cfg, trip); aS, dS_, hS, mvS, mdS = lage_row("S", cfg, trip)
        pr = exact(sf); sigok = pr and sf['sg'] == sr; z = hF or hS
        cons = bool(sigok and sRe == +1 and z)
        TAB.append(dict(name=name, trip=trip, l=l, cfg=cfg, sf=sf, ss=ss, sw=sw, sr=sr, aF=aF, dF=dF_, hF=hF, aS=aS, dS=dS_, hS=hS, pr=pr, sigok=sigok, z=z, cons=cons))
        print(f"  {name:16s} {d0:5s} {order:5s}   {sRe:+d}  {j} | {sf['lam']:+8.4f} {sf['sg']:+d} {sf['rest']:.1e} | {ss['lam']:+8.4f} {ss['sg']:+d} {ss['rest']:.1e} | {sw['lam']:+8.4f} {sw['sg']:+d} {sw['rest']:.1e} | {sr:+d} | {aF:+9.4f} {dF_:+8.5f} {'ja ' if hF else 'nein'} | {aS:+9.4f} {dS_:+8.5f} {'ja ' if hS else 'nein'} | {'KONSISTENT' if cons else ''}")
print(f"  (Rechenzeit T2-Tabelle {time.time() - t0:.0f} s) Identitaet Ebene F = Ebene S (echte K) der Pruefgleichung: max |lam_F - lam_S| + |Rest_F - Rest_S| = {ident:.1e}")
def nz(f): return [t for t in TAB if f(t)]
def short(t): d0, sRe, order, j = t['cfg']; return (t['name'], d0, order, sRe, j)
print(f"  Pruefgleichung exakt (x = 0, alle s_Re): {len(nz(lambda t: t['pr']))} von {len(TAB)}; davon delta = pi/12: {len(nz(lambda t: t['pr'] and t['cfg'][0] == 'pi/12'))}, delta = pi/6: {len(nz(lambda t: t['pr'] and t['cfg'][0] == 'pi/6'))}; Form W exakt: {len(nz(lambda t: exact(t['sw'])))} (delta = pi/6: {len(nz(lambda t: exact(t['sw']) and t['cfg'][0] == 'pi/6'))}, delta = pi/12: {len(nz(lambda t: exact(t['sw']) and t['cfg'][0] == 'pi/12'))})")
print(f"  Z01-Treffer Lage F: {[short(t) for t in nz(lambda t: t['hF'])]}")
print(f"  Z01-Treffer Lage S: {[short(t) for t in nz(lambda t: t['hS'])]}")
print(f"  Zusammen Z01 (F oder S) und sRe = +1: {sorted({(t['cfg'][0], t['cfg'][2], 'F' if t['hF'] else '', 'S' if t['hS'] else '') for t in TAB if t['z'] and t['cfg'][1] == +1})}")
print(f"  Pruefgleichung exakt UND Z01 (F oder S) [ohne sigma-Regel, alle s_Re]: {len(nz(lambda t: t['pr'] and t['z']))}: {[short(t) + (('F' if t['hF'] else ''), ('S' if t['hS'] else '')) for t in nz(lambda t: t['pr'] and t['z'])]}")
print(f"  ... mit sRe = +1: {len(nz(lambda t: t['pr'] and t['z'] and t['cfg'][1] == +1))}; mit sRe = +1 und sigma_lam = sigma_req: {len(nz(lambda t: t['cons']))}")
CONS = nz(lambda t: t['cons'])
print(f"  KONSISTENTE Lesarten (Definition A6): {len(CONS)}: {[short(t) + (('F' if t['hF'] else ''), ('S' if t['hS'] else '')) for t in CONS]}")
CONSW = nz(lambda t: exact(t['sw']) and t['sw']['sg'] == t['sr'] and t['cfg'][1] == +1 and t['z'])
print(f"  Variante 'W' (die Re-Felder selbst sind schon die Stroeme, k678-Lesart; NICHT die echten Kommutator-Stroeme): Form W exakt UND sigma = sigma_req UND s_Re = +1 UND Z01 (F oder S): {len(CONSW)}: {[short(t) + (('F' if t['hF'] else ''), ('S' if t['hS'] else '')) for t in CONSW]}")
print("  Konsistent bei Spiegelung der Regel (Strom-Vorzeichen s_K = -s_Re, d. h. '+G' im Strom-Sinn: s_Re = -1 der Felder), sigma_lam = sigma_req(s_Re = +1) und s_Re = -1:")
alt = nz(lambda t: t['pr'] and t['z'] and t['cfg'][1] == -1 and t['sf']['sg'] == (1 if EPS * t['l'] > 0 else -1))
print(f"     {len(alt)}: {[short(t) + (('F' if t['hF'] else ''), ('S' if t['hS'] else '')) for t in alt]}")

# ======================================================================================================= T3
print("\n" + HDR + "\nT3  Unter S6 (+G), S8, H263: Anzahl konsistenter Lesarten, Reihenfolge, Ebene, s_b (exakt / Toleranz 0,01), Partner\n" + HDR)
print(f"  Anzahl konsistenter Lesarten (A6): {len(CONS)}; Reihenfolgen darunter: {sorted({t['cfg'][2] for t in CONS})}; delta darunter: {sorted({t['cfg'][0] for t in CONS})}; j darunter: {sorted({t['cfg'][3] for t in CONS})}; Richtungen: {sorted({t['name'] for t in CONS})}")
for t in CONS:
    d0, sRe, order, j = t['cfg']
    for lv, a, hit in (("F", t['aF'], t['hF']), ("S", t['aS'], t['hS'])):
        if hit:
            print(f"   {t['name']:16s} delta {d0}, {order}, s_Re {sRe:+d}, j {j}: Lage {lv}: a(phi) = {a:+.8f}, Z01 = {z01(X):+.8f}, Pruefgleichung {t['sf']['lam']:+.4f}/{t['sf']['sg']:+d}/{t['sf']['rest']:.1e}; s_b: {sbtxt(a)}")
for t in CONSW:
    for lv, a, hit in (("F", t['aF'], t['hF']), ("S", t['aS'], t['hS'])):
        if hit: print(f"   Variante W: {t['name']:16s} delta {t['cfg'][0]}, {t['cfg'][2]}, s_Re {t['cfg'][1]:+d}, j {t['cfg'][3]}: Lage {lv}: a(phi) = {a:+.8f}; Form W lam {t['sw']['lam']:+.4f} sigma {t['sw']['sg']:+d}; s_b: {sbtxt(a)}")
print("  Exakter Partner (s_b = -1, exakte Winkel) unter den konsistenten Lesarten: " + str([short(t) for t in CONS for lv, a, hit in (("F", t['aF'], t['hF']), ("S", t['aS'], t['hS'])) if hit and any(r[0] == -1 and r[1] == 'Partner' for r in rows_a(a, +1))]))
print("  Toleranz-Partner (s_b = -1, passt 0,01): " + str([short(t) for t in CONS for lv, a, hit in (("F", t['aF'], t['hF']), ("S", t['aS'], t['hS'])) if hit and any(r[0] == -1 and r[1] == 'passt(0,01)' for r in rows_a(a, +1))]))
print("  Reihenfolge erzwungen? Konsistente Lesarten je Reihenfolge g / g^-1 (gleiche j-Menge, sonst gleich?):")
for order in ("g", "g^-1"):
    print(f"     {order}: {[short(t) for t in CONS if t['cfg'][2] == order]}")
print("  Zum Vergleich (Z01 getroffen und Pruefgleichung exakt, ohne sigma-Regel, s_Re = +1) und mit sigma-Regel verletzt:")
for t in nz(lambda t: t['pr'] and t['z'] and t['cfg'][1] == +1 and not t['cons']):
    d0, sRe, order, j = t['cfg']; print(f"     {short(t)}: sigma_lam {t['sf']['sg']:+d}, sigma_req {t['sr']:+d}; Lage F/S Z01 {t['hF']}/{t['hS']}")
print("  Alle Z01-Treffer mit s_Re = +1 (Pruefgleichung unabhaengig) und ihre Pruefgleichung (x = 0), Lage und s_b:")
for t in nz(lambda t: t['z'] and t['cfg'][1] == +1 and t['cfg'][3] == 0):
    d0, sRe, order, j = t['cfg']
    for lv, a, hit in (("F", t['aF'], t['hF']), ("S", t['aS'], t['hS'])):
        if hit: print(f"     {t['name']:16s} delta {d0}, {order}, j 0, Lage {lv}: a = {a:+.8f}, Pruefgleichung Rest {t['sf']['rest']:.3e}, lam {t['sf']['lam']:+.4f}, sigma {t['sf']['sg']:+d} (req {t['sr']:+d}); s_b: {sbtxt(a)}")

# ======================================================================================================= T4
print("\n" + HDR + "\nT4  Gegen H325 und H446: Baum und Richtungen der konsistenten Lesarten\n" + HDR)
if not CONS: print("  keine konsistente Lesart (A6).")
for t in CONS:
    d0, sRe, order, j = t['cfg']
    print(f"   {t['name']:16s} delta {d0} -> {'Im-Baum (theta = +-pi/6, H325 Teil A)' if d0 == 'pi/12' else 'Re-Baum (theta = +-pi/3, H325 Teil A)'}; Richtungen {'auf einer Fano-Geraden' if t['l'] == -1 else 'ohne Gerade'} (l = {t['l']:+d}); Reihenf. {order}, j {j}; Strom-Phase (x = 0) = 2 delta = {2 * deg(PI6 / (2.0 if d0 == 'pi/12' else 1.0)):.1f} Grad")
print("  Lage der exakten Pruefgleichung (x = 0), s_Re = +1, je delta/Richtung: sigma_lam, sigma_req, Rest (j = 0, g):")
for name, trip, l in DIRS:
    for d0 in ("pi/12", "pi/6"):
        W = Wf(d0, 0.0, trip, +1, "g", 0); sf = stF(W); print(f"     {name:16s} delta {d0}: Rest {sf['rest']:.3e}, lam {sf['lam']:+.4f}, sigma_lam {sf['sg']:+d}, sigma_req {(1 if EPS * l > 0 else -1):+d}")
print("  Alle 7 Geraden / 336 Geradentripel: Pruefgleichung (x = 0, +G, g, j 0) exakt? sigma_lam je Orientierung o:")
cL = Counter()
for trip in casesG:
    for d0 in ("pi/12", "pi/6"):
        s = stF(Wf(d0, 0.0, trip, +1, "g", 0)); cL[(d0, orient(trip), exact(s), s['sg'])] += 1
print(f"     (delta, o, exakt, sigma_lam) -> Anzahl: {dict(sorted(cL.items()))}")
print("  Welche Richtungssaetze (336 Gerade / 1344 N) erfuellen die konsistente Bedingung A6 (ohne Lage; Lage siehe T5(d)): sigma_lam = sigma_req mit l(Gerade) = -1, l(N) = +1:")
for lab, trips, l in (("Gerade", casesG, -1), ("N", casesN, +1)):
    cc = Counter()
    for trip in trips:
        for d0 in ("pi/12", "pi/6"):
            s = stF(Wf(d0, 0.0, trip, +1, "g", 0)); cc[(d0, exact(s), s['sg'] == (1 if EPS * l > 0 else -1))] += 1
    print(f"     {lab}: (delta, exakt, sigma_lam = sigma_req) -> Anzahl {dict(sorted(cc.items()))}")

# ======================================================================================================= T5
print("\n" + HDR + "\nT5  Fallen\n" + HDR)
print("(a) Strom-Vorzeichen s_J (Y -> s_J Y: lam -> s_J lam, sigma_lam -> s_J sigma_lam) und Antikommutator (Y = 1/2 {W_a,W_b}) statt Kommutator; Lage: s_J = -1 kehrt den Kopien-Vektor c(phi) - c(0) um (Winkel +180 Grad, siehe unten):")
for name, trip, l in DIRS:
    for d0 in ("pi/12", "pi/6"):
        W = Wf(d0, 0.0, trip, +1, "g", 0); K = Kcur(W); Yp = edgeY(K); Ym = edgeY(K, -1); sp, sm = pgY(Yp), pgY(Ym)
        Ya = [0.5 * acom(W[a], W[b]) for (a, b) in [(0, 1), (1, 2), (0, 2)]]; ra, la = pgY(Ya)
        cvp = cv_S(W, trip); cvm = -cvp
        print(f"     {name:16s} delta {d0}: s_J = +1: Rest {sp[0]:.1e}, lam {sp[1]:+.4f}; s_J = -1: Rest {sm[0]:.1e}, lam {sm[1]:+.4f}; Antikommutator: Rest {ra:.3e}, lam {la:+.4f}")
fl = {}
for d0 in ("pi/12", "pi/6"):
    f = lagefun("S", d0, +1, "g", 0, tN); d_ = cv_S(Wf(d0, X, tN, +1, "g", 0), tN) - cv_S(Wf(d0, 0.0, tN, +1, "g", 0), tN)
    print(f"     Lage-Winkel a(phi) fuer c und -c (s_J = +-1): delta {d0}: {lage_of(d_)[0]:+.6f} / {lage_of(-d_)[0]:+.6f} Grad (Differenz = {wrap(lage_of(-d_)[0] - lage_of(d_)[0]):+.6f})")
print("(b) x = phi != 0: Rest der Pruefgleichung Ebene F = S bei x = phi (delta(phi)), gegen |cos 6 delta|, |sin 3 phi|, |sin 6 phi|:")
for name, trip, l in DIRS:
    for d0 in ("pi/12", "pi/6"):
        dd = (PI6 - X) / (2.0 if d0 == "pi/12" else 1.0)
        W0 = Wf(d0, 0.0, trip, +1, "g", 0); W1 = Wf(d0, X, trip, +1, "g", 0); s0, s1 = stF(W0), stF(W1); w1 = stWd(W1); w0 = stWd(W0)
        print(f"     {name:16s} delta {d0}: x = 0: Rest {s0['rest']:.3e} (lam {s0['lam']:+.4f}); x = phi: delta(phi) = {deg(dd):.5f} Grad, Rest F=S {s1['rest']:.6f} (lam {s1['lam']:+.5f}), |cos 6 delta| = {abs(math.cos(6 * dd)):.6f}, |sin 3 phi| = {abs(math.sin(3 * X)):.6f}, |sin 6 phi| = {abs(math.sin(6 * X)):.6f}; Form W: x = 0 Rest {w0['rest']:.3e}, x = phi Rest {w1['rest']:.6f}, |cos 3 delta| = {abs(math.cos(3 * dd)):.6f}")
print("(c) Im-Sektor zur Kontrolle durch dieselbe Konsistenz-Pruefung (Im: Felder U = W mit delta = pi/12, +G, g, j = 0; Richtungen (N) kanonisch bzw. Gerade; Erwartung H293: sigma_Feld (N) = +1, (G) = -1, Rest 0; H430: B2/Basis-Lage):")
for name, trip, l in DIRS:
    if name == "Gerade o=-1": continue
    cfg = ("pi/12", +1, "g", 0); W = Wf("pi/12", 0.0, trip, +1, "g", 0); sf = stF(W); ss = stS(W)
    aF, dF_, hF, mvF, mdF = lage_row("F", cfg, trip); aS, dS_, hS, mvS, mdS = lage_row("S", cfg, trip)
    print(f"     {name:16s}: Pruefgleichung F/S Rest {sf['rest']:.1e}/{ss['rest']:.1e}, lam {sf['lam']:+.4f}, sigma_lam {sf['sg']:+d}; Lage F: a(phi) {aF:+.6f} da/dx {dF_:+.5f} Z01 {hF}; Lage S: a(phi) {aS:+.6f} da/dx {dS_:+.5f} Z01 {hS} (max Abw. Wert {mvS:.1e}, Ableitung {mdS:.1e})")
    for lv, a, hit in (("F", aF, hF), ("S", aS, hS)):
        if hit: print(f"         s_b (Lage {lv}): {sbtxt(a)}")
UI = fields(D_IM, tN); UG = fields(D_IM, tG)
print(f"     Kontrolle H293: pg (N) {pg(UI)[0]:.1e}/{pg(UI)[1]:+.4f}, pg (G) {pg(UG)[0]:.1e}/{pg(UG)[1]:+.4f}; C = sigma * sign(delta) * eps * l: (N) {sig_of(UI)[1] * 1 * EPS * 1:+d}, (G) {sig_of(UG)[1] * 1 * EPS * -1:+d} (C = +1 in beiden: Regel reproduziert)")
print("     Basis-/B2-Lage (k661): Basis passt " + str(fits(BAS)) + ", B2 passt " + str(fits(B2)) + "; in der Im-(N)-Zeile (delta = pi/12, g) oben die Lage S/F und ihr s_b-Fit.")
print("(d) Robustheit ueber die 1344 (N)-Faelle und die 336 Geradentripel (+G, j = 0, g/g^-1, delta pi/12 und pi/6): Pruefgleichung exakt, sigma_lam = sigma_req, Z01 auf Lage F / S, konsistent (A6):")
for lab, trips, l in (("N (1344)", casesN, +1), ("Gerade (336)", casesG, -1)):
    t0 = time.time(); cD = Counter(); cH = Counter(); cC = Counter()
    for trip in trips:
        for d0 in ("pi/12", "pi/6"):
            for order in ("g", "g^-1"):
                cfg = (d0, +1, order, 0); s = stF(Wf(d0, 0.0, trip, +1, order, 0)); pr_ = exact(s); so = pr_ and s['sg'] == (1 if EPS * l > 0 else -1)
                hf = lage_row("F", cfg, trip)[2]; hs = lage_row("S", cfg, trip)[2]
                cD[(d0, order, pr_, so)] += 1; cH[(d0, order, hf, hs)] += 1; cC[(d0, order, bool(so and (hf or hs)))] += 1
    print(f"   {lab}: (Rechenzeit {time.time() - t0:.0f} s)")
    print(f"      (delta, Reihenf., Pruefgleichung exakt, sigma ok) -> Anzahl: {dict(sorted(cD.items()))}")
    print(f"      (delta, Reihenf., Z01 Lage F, Z01 Lage S) -> Anzahl: {dict(sorted(cH.items()))}")
    print(f"      konsistent (A6): {dict(sorted(cC.items()))}")
print("\nEnde k679.")
sel = [t for t in TAB if t['cfg'] == ("pi/12", +1, "g", 0) and t['name'] == "ohne Gerade (N)"][0]
print("\nStartwerte fuer die Wolfram-Gegenprobe: x = %.12f; Z01(phi) = %.10f; a_S(pi/12, g, +G, j0, N) = %.10f; a_F(pi/6, g^-1, +G, j0, N) = %.10f; a_S(pi/12, g, +G, j0, Gerade o+1) = %.10f; lam F (pi/12, g, N) = %+.10f" % (
    X, z01(X), sel['aS'], [t for t in TAB if t['cfg'] == ("pi/6", +1, "g^-1", 0) and t['name'] == "ohne Gerade (N)"][0]['aF'], [t for t in TAB if t['cfg'] == ("pi/12", +1, "g", 0) and t['name'] == "Gerade o=+1"][0]['aS'], sel['sf']['lam']))
