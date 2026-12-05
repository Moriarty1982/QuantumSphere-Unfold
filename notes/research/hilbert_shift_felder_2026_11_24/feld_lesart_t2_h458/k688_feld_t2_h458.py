"""k688 (H458): Was sagt die Feld-Lesart (t = 2) ueber die Mischung, und ist die Spannung zur Messung echt?  Teile A-D gemaess Vorab_H458.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k688_feld_t2_h458.py > k688_out.txt
Importe (nichts kopiert):
  k525 (../../abhaengigkeiten_modellgroessen_k525/k525_modell.py): full_model(p, s, sb, edge), P0.
  k684 (../z5_zuordnung_h454/, exec ohne dessen Ausgaben): A2[(t, eps)] = Lage a(phi), a0 (mod 360), edge (H454-Konvention), s_b-Etikett (aus k683/TABA, H456/H457-Tabelle).
Konvention-Uebersetzung: H454: a = -a0 - edge_H * x/2.  full_model: a = -a0 + edge_fm * x/2.  Also a0_fm = a0_H, edge_fm = -edge_H.  Kontrolle: (t,eps) = (0,+1) = Z01 = full_model-Standard (edge_fm = -1).
Messwerte und Fehler wie in H347 (rueckwaerts_seed_h347/k574_test_h347.py, Zeilen 20-27; dort aus dem Bestand): sin2 th12 = 0.3036 +- 0.0064 (JUNO 2026), sin2 th13 = 0.02248 +- 0.00056 (NuFIT 6.1),
  sin2 th23 = 0.470 +0.017/-0.014, delta_CP = 212 +26/-41 Grad (NO, globaler Fit).  Modellpunkt: Register v5.10.0 (P0 aus k525, phi = 0.0395773407, K = 2/3, lam = 2/3).
Offene Wahlen: s = +-1 (Vorzeichen der Stoerung; s = -1 ist a -> a + 180), edge = +-1 (Kante), s_b = +-1 (Zweigpartner), Reihenfolge eps = +-1 (liefert a0 und edge je t laut H454).
"""
import os, io, contextlib, itertools, math, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); base = os.path.join(HERE, "..")
sys.path.insert(0, os.path.join(base, "..", "abhaengigkeiten_modellgroessen_k525"))
import k525_modell as km
P684 = os.path.join(base, "z5_zuordnung_h454", "k684_z5_h454.py")
n684 = {"__name__": "k684_import", "__file__": P684}
cwd = os.getcwd(); os.chdir(os.path.dirname(P684))
with contextlib.redirect_stdout(io.StringIO()): exec(compile(open(P684).read(), "k684", "exec"), n684)
os.chdir(cwd)
A2, Xdeg = n684["A2"], n684["Xdeg"]
P0 = dict(km.P0)
HDR = "=" * 150
# Messwerte (Quelle: k574_test_h347.py Zeilen 20-27)
S12, SS12 = 0.3036, 0.0064
S13, SS13 = 0.02248, 0.00056
S23, SS23U, SS23D = 0.470, 0.017, 0.014
DCP, SDU, SDD = 212.0, 26.0, 41.0
REG = dict(s12=0.30405, s13=0.02180, s23=0.49449, dcp=101.5)   # Register v5.10.0 (register_v5_10_0.md; Zahlen aus H261/H263, k478/k480)

def model(a0H, edgeH, s, sb):
    return km.full_model(P0, s=s, sb=sb, edge=-edgeH) if False else km.full_model(dict(P0, a0=a0H), s=s, sb=sb, edge=-edgeH)
def a_phi(a0H, edgeH, s):   # Lage in Grad (mod 360), bei s = -1 um 180 versetzt
    return (-a0H - edgeH * Xdeg / 2 + (180 if s == -1 else 0) + 180) % 360 - 180
def sig(m, d, su, sd=None):
    sd = su if sd is None else sd
    return (m - d) / (su if m > d else sd)
def dev(o):
    z12 = sig(o["s12"], S12, SS12); z13 = sig(o["s13"], S13, SS13); z23 = sig(o["s23"], S23, SS23U, SS23D)
    zd = [sig(d, DCP, SDU, SDD) for d in (o["dcp"], 360 - o["dcp"])]
    zdm = min(zd, key=abs)
    c3 = z12 ** 2 + z13 ** 2 + z23 ** 2
    return dict(z12=z12, z13=z13, z23=z23, zd=zdm, c2=z12 ** 2 + z13 ** 2, c3=c3, c4=c3 + zdm ** 2, g=max(abs(z12), abs(z13)))
def run(a0H, edgeH, s, sb):
    try:
        o = model(a0H, edgeH, s, sb); o["ok"] = True; o.update(dev(o)); return o
    except Exception as ex:  # noqa: BLE001
        return dict(ok=False, err=str(ex)[:50])
def m360(a): return ((a + 180) % 360) - 180

print(HDR); print("H458 (k688)  Feld-Lesart (t = 2) gegen die gemessene Mischung.  Teile A-D gemaess Vorab_H458.md (ohne Urteil)"); print(HDR)
print(f"x = phi = {P0['phi']} rad = {Xdeg:.5f} Grad; Modellpunkt Register v5.10.0 (K = 2/3, lam = 2/3, a0 = 30 Grad, m_e, m_mu, m_tau PDG).")
print(f"Daten (Quelle H347 k574, Zeilen 20-27): sin2 th12 = {S12} +- {SS12}; sin2 th13 = {S13} +- {SS13}; sin2 th23 = {S23} +{SS23U}/-{SS23D}; delta_CP = {DCP} +{SDU}/-{SDD} Grad (NO, globaler Fit).")
print("sigma: (Modell - Messung)/Fehler der Seite des Modells; chi2_3 = th12 + th13 + th23; chi2_2 = th12 + th13 (die gut gemessenen); delta_CP getrennt (schwach gemessen, beide Zweige delta und 360 - delta, kleinerer Abstand).")

# ============================================================ K1 Kontrolle
print("\n" + HDR + "\nK1  Kontrolle: t = 0, Reihenfolge +1 (Z01), s = +1, s_b = +1 gegen Register v5.10.0\n" + HDR)
v = A2[(0, 1)]; ctl = run(v["a0"], v["edge"], 1, 1)
std = km.full_model(P0)   # k525-Standard (Registerpunkt)
print(f"a0_H = {v['a0']:.6f}, edge_H = {v['edge']:+d} (-> edge_fm = {-v['edge']:+d}); a(phi) = {a_phi(v['a0'], v['edge'], 1):+.6f} Grad (k684: {v['a']:+.6f}); Z01 exakt: {v['hit']}")
for k, rk, fmt in (("s12", "s12", "{:.7f}"), ("s13", "s13", "{:.7f}"), ("s23", "s23", "{:.7f}"), ("dcp", "dcp", "{:.5f}")):
    print(f"  {k:4s}: Maschine {fmt.format(ctl[k])} | k525-Standard {fmt.format(std[k])} | Register {REG[rk]} | |Maschine - Standard| = {abs(ctl[k] - std[k]):.2e} | |Maschine - Register| = {abs(ctl[k] - REG[rk]):.2e}")
d_std = max(abs(ctl[k] - std[k]) for k in ("s12", "s13", "s23", "dcp"))
d_reg = max(abs(round(ctl["s12"], 5) - REG["s12"]), abs(round(ctl["s13"], 5) - REG["s13"]), abs(round(ctl["s23"], 5) - REG["s23"]), abs(round(ctl["dcp"], 1) - REG["dcp"]))
print(f"  max |Maschine - Standard| = {d_std:.2e} (< 1e-6: {d_std < 1e-6}); auf die Registerstellen gerundet (5 bzw. 1 Stelle) max |Differenz| = {d_reg:.1e} (gleich: {d_reg < 1e-9})")
print(f"  Registerwerte sind auf 5 Stellen gerundet; eine Abweichung < 1e-6 gegen die gerundeten Zahlen ist prinzipiell nur bis 5e-6 pruefbar: Pruefung daher gegen den k525-Standard (ungerundet) und gerundet gegen das Register.")
K1 = d_std < 1e-6 and d_reg < 1e-9
print(f"  K1 erfuellt: {K1}")
# Aequivalenz s -> -s  <=>  a -> a + 180
o1 = run(v["a0"], v["edge"], -1, 1); o2 = run(v["a0"] + 180, v["edge"], 1, 1)
print(f"  Kontrolle s -> -s gleich a -> a + 180: max |Differenz| (s12, s13, s23, dcp) = {max(abs(o1[k] - o2[k]) for k in ('s12', 's13', 's23', 'dcp')):.2e}")

# ============================================================ A / B  natuerliche Konfigurationen
print("\n" + HDR + "\nA  Observablen der 6 (t, eps) aus H454 (natuerliche a0, edge) mal s = +-1 mal s_b = +-1 (24 Konfigurationen); |U_e1|^2 und J aus der Maschine nicht ausgegeben (nur Winkel, delta, Ue1)\n" + HDR)
print("   t | eps | a0_H     | edge_H | s  | s_b | a(phi) [Grad] | sin2th12 | sin2th13 | sin2th23 | dCP [Grad] | |U_e1|^2 | s_b-Etikett k684")
nat = []
for t in range(3):
    for eps in (+1, -1):
        w = A2[(t, eps)]
        for s in (1, -1):
            for sb in (1, -1):
                o = run(w["a0"], w["edge"], s, sb)
                nat.append((t, eps, s, sb, o)); ap = a_phi(w["a0"], w["edge"], s)
                if o["ok"]:
                    print(f"   {t} | {eps:+d}  | {w['a0']:+8.3f} | {w['edge']:+d}     | {s:+d} | {sb:+d}  | {ap:+11.4f}  | {o['s12']:.5f}  | {o['s13']:.5f}  | {o['s23']:.5f}  | {o['dcp']:8.3f}   | {o['Ue1']:.5f}  | {w['sb']}")
                else:
                    print(f"   {t} | {eps:+d}  | {w['a0']:+8.3f} | {w['edge']:+d}     | {s:+d} | {sb:+d}  | {ap:+11.4f}  | Massenanpassung gescheitert ({o['err']})")

print("\n" + HDR + "\nB  Abstand zur Messung in sigma je Groesse und chi2 (dieselben 24 Konfigurationen)\n" + HDR)
print("   t | eps | s  | s_b | z(th12) | z(th13) | z(th23) | z(dCP) | chi2_2 (12,13) | chi2_3 (12,13,23) | chi2_4 (+dCP) | max(|z12|,|z13|) | < 3 sigma (12 und 13)")
for t, eps, s, sb, o in nat:
    if o["ok"]:
        print(f"   {t} | {eps:+d}  | {s:+d} | {sb:+d}  | {o['z12']:+7.2f} | {o['z13']:+7.2f} | {o['z23']:+7.2f} | {o['zd']:+6.2f} | {o['c2']:14.2f} | {o['c3']:17.2f} | {o['c4']:13.2f} | {o['g']:16.2f} | {o['g'] < 3}")
best = {}
for t in range(3):
    c = [(o["c2"], eps, s, sb, o) for tt, eps, s, sb, o in nat if tt == t and o["ok"]]
    best[t] = min(c, key=lambda q: q[0])
    b = best[t]; print(f"   beste natuerliche Konfiguration t = {t}: eps = {b[1]:+d}, s = {b[2]:+d}, s_b = {b[3]:+d}: chi2_2 = {b[0]:.2f}, max |z(12,13)| = {b[4]['g']:.2f}, z23 = {b[4]['z23']:+.2f}, chi2_3 = {b[4]['c3']:.2f}")

# ============================================================ C  t = 2, alle offenen Wahlen
print("\n" + HDR + "\nC  t = 2: alle offenen Wahlen frei: a0 in {a0(t=2, eps=+1), a0(t=2, eps=-1)} = {-90, 150} (Reihenfolge), edge_H = +-1 (auch unnatuerlich), s = +-1, s_b = +-1 (16 Konfigurationen)\n" + HDR)
print("   a0_H     | edge_H | s  | s_b | natuerlich (eps) | a(phi) [Grad] | sin2th12 | sin2th13 | sin2th23 | dCP    | z12     | z13     | z23     | z(dCP) | chi2_2 | chi2_3 | max|z12,z13| | < 3 sigma")
t2 = []
nat_pairs = {(round(A2[(2, e)]["a0"] % 360, 3), A2[(2, e)]["edge"]): e for e in (1, -1)}
for a0H in sorted({round(A2[(2, e)]["a0"], 6) for e in (1, -1)}):
    for edgeH, s, sb in itertools.product((1, -1), (1, -1), (1, -1)):
        o = run(a0H, edgeH, s, sb); isn = nat_pairs.get((round(a0H % 360, 3), edgeH), None)
        t2.append((a0H, edgeH, s, sb, isn, o))
        if o["ok"]:
            print(f"   {a0H:+8.3f} | {edgeH:+d}     | {s:+d} | {sb:+d}  | {('eps = %+d' % isn) if isn else '-':16s} | {a_phi(a0H, edgeH, s):+11.4f}  | {o['s12']:.5f}  | {o['s13']:.5f}  | {o['s23']:.5f}  | {o['dcp']:6.1f} | {o['z12']:+7.2f} | {o['z13']:+7.2f} | {o['z23']:+7.2f} | {o['zd']:+6.1f} | {o['c2']:6.1f} | {o['c3']:6.1f} | {o['g']:11.2f} | {o['g'] < 3}")
        else:
            print(f"   {a0H:+8.3f} | {edgeH:+d}     | {s:+d} | {sb:+d}  | Massenanpassung gescheitert ({o['err']})")
ok2 = [q for q in t2 if q[5]["ok"]]
bt = min(ok2, key=lambda q: q[5]["c2"])
within3 = [q for q in ok2 if q[5]["g"] < 3]
print(f"   Beste t = 2-Konfiguration (min chi2_2): a0_H = {bt[0]:+.1f}, edge_H = {bt[1]:+d}, s = {bt[2]:+d}, s_b = {bt[3]:+d} ({'natuerlich eps=%+d' % bt[4] if bt[4] else 'unnatuerliche Kombination'}): z12 = {bt[5]['z12']:+.2f}, z13 = {bt[5]['z13']:+.2f}, z23 = {bt[5]['z23']:+.2f}, zd = {bt[5]['zd']:+.2f}, chi2_2 = {bt[5]['c2']:.2f}, chi2_3 = {bt[5]['c3']:.2f}")
print(f"   Konfigurationen mit |z12| < 3 und |z13| < 3: {len(within3)} von {len(ok2)}")
nat_t2 = [q for q in ok2 if q[4]]
print(f"   Davon natuerliche (a0, edge)-Paare (eps = +-1, mal s, s_b): {len(nat_t2)}; mit < 3 sigma: {len([q for q in nat_t2 if q[5]['g'] < 3])}; min max|z12,z13| = {min(q[5]['g'] for q in nat_t2):.2f}")
print(f"   Alle 16: min max|z12,z13| = {min(q[5]['g'] for q in ok2):.2f}; min |z12| = {min(abs(q[5]['z12']) for q in ok2):.2f}; min |z13| = {min(abs(q[5]['z13']) for q in ok2):.2f}")
K2 = all(q[5]["g"] >= 3 for q in nat_t2)
K3 = len(within3) == 0
print(f"   K2 (alle t = 2-Konfigurationen mit natuerlichem (a0, edge) mal s, s_b liegen in th12 oder th13 >= 3 sigma neben der Messung): {K2}")
print(f"   K3 (auch bei freier Kante, s, s_b und beiden Reihenfolge-a0 keine Konfiguration unter 3 sigma in th12 und th13): {K3}")
# stetige Zusatzpruefung der Lage (rueckwaerts: welche Lage braucht die Messung?)
print("\n   Zusatz (nicht Teil der Kriterien, Einordnung): Lage a (Grad) stetig, s = +1, s_b = +-1, edge_fm = 0 (a = -a0): alle a mit |z12| < 3 und |z13| < 3 (Schritt 1 Grad):")
for sb in (1, -1):
    good = []; mn = (1e9, None)
    for a in range(-180, 180):
        try:
            o = km.full_model(dict(P0, a0=-float(a)), s=1, sb=sb, edge=0); d = dev(o)
        except Exception:  # noqa: BLE001
            continue
        if d["g"] < mn[0]: mn = (d["g"], a, d)
        if d["g"] < 3: good.append(a)
    def runs(g):
        r = []
        for a in g:
            if r and a == r[-1][1] + 1: r[-1][1] = a
            else: r.append([a, a])
        return r
    print(f"     s_b = {sb:+d}: Fenster {runs(good)} Grad; min max|z12,z13| = {mn[0]:.2f} bei a = {mn[1]} Grad (z12 {mn[2]['z12']:+.2f}, z13 {mn[2]['z13']:+.2f}, z23 {mn[2]['z23']:+.2f})")
print("     Lagen der Lesarten: t = 0: -31.13 (Z01), t = 1: -151.13 bzw. -28.87 (Z11), t = 2: +88.87 (Z03) bzw. -148.87 (Z09); s = -1 verschiebt um 180 Grad.")

# ============================================================ D  t = 1 Einordnung
print("\n" + HDR + "\nD  Einordnung t = 1 (H456: Lage -151,13 Grad, s_b = -1; mit s -> -s aequivalent a + 180) und Gesamtvergleich der besten Konfiguration je t\n" + HDR)
for eps in (1, -1):
    w = A2[(1, eps)]
    for s, sb in itertools.product((1, -1), (1, -1)):
        o = run(w["a0"], w["edge"], s, sb)
        if o["ok"]:
            print(f"   t = 1, eps = {eps:+d}, s = {s:+d}, s_b = {sb:+d}: a = {a_phi(w['a0'], w['edge'], s):+9.3f} | th12 {o['s12']:.5f} ({o['z12']:+.2f} s), th13 {o['s13']:.5f} ({o['z13']:+.2f} s), th23 {o['s23']:.5f} ({o['z23']:+.2f} s), dCP {o['dcp']:.1f} ({o['zd']:+.2f} s) | chi2_2 {o['c2']:.2f}, chi2_3 {o['c3']:.2f}, chi2_4 {o['c4']:.2f}  [{w['sb']}]")
print("   Aequivalenzen: (t = 1, eps = +1, s = -1) hat a = +28.87 = Lage von (t = 1, eps = -1, s = +1) mit +180 -> gleiche Zeilen bis s_b (siehe Tabelle A/B).")
print("   Beste natuerliche Konfiguration je t (chi2_2 = th12 + th13):")
for t in range(3):
    b = best[t]; o = b[4]
    print(f"     t = {t}: eps {b[1]:+d}, s {b[2]:+d}, s_b {b[3]:+d}: z12 {o['z12']:+.2f}, z13 {o['z13']:+.2f}, z23 {o['z23']:+.2f}, zdCP {o['zd']:+.2f} | chi2_2 {o['c2']:.2f}, chi2_3 {o['c3']:.2f}, chi2_4 {o['c4']:.2f}")
print("Ende k688.")
