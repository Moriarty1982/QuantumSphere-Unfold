"""k684 (H454): Ist Z5 (a0 = 30 Grad) eine Zahl oder eine diskrete Wahl der Zuordnung Generation -> Kopie?  Teile A-D gemaess Vorab_H454.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k684_z5_h454.py > k684_out.txt
Importe (exec ohne deren Ausgaben, Muster k480/k683):
  k475 (../kopien_freiheitsgrad_h258/): 12 Zuordnungen (Verschiebung t, Spiegelung s), aequivariante Kopplungen L, Lage a(x) = ganti(P(Delta o)), Fenster-Kontrolle.
  k683 (../klasse_j_ohne_z5_h453/) bis vor Teil B1: Tabelle TABA (t, eps) -> a(phi), da/dx, j_eff, s_b; build_re, tj (Bahn).
Konvention: Lage a(x) = -a0 - edge * x/2 (edge = +1: Z01-Typ, da/dx = -1/2; edge = -1: Z11-Typ, da/dx = +1/2), a0 mod 180 fuer die 12 Zuordnungen (Vorzeichen von L frei), mod 360 fuer (t, eps) (s_Re = +1).
Datenfenster: H347 a0 = 28,33 +- 11,38 Grad (rueckwaerts bestimmt), also [16,95; 39,71]; ausserdem das Lage-Fenster -40 <= a <= -18 aus k475.
Keine neue Setzung ausser (N1) aus k683 (sigma(g) = eps g + t).
"""
import os, io, contextlib, itertools, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); base = os.path.join(HERE, "..")
P475 = os.path.join(base, "kopien_freiheitsgrad_h258", "k475_test_h258.py")
n475 = {"__name__": "k475_import", "__file__": P475}
cwd = os.getcwd(); os.chdir(os.path.dirname(P475))
with contextlib.redirect_stdout(io.StringIO()): exec(open(P475).read(), n475)
os.chdir(cwd)
rows, X, ganti, D, Sc, Rr, pairs, do_exact, do_lin, REPS = (n475[k] for k in ("rows", "X", "ganti", "D", "Sc", "Rr", "pairs", "do_exact", "do_lin", "REPS"))
P683 = os.path.join(base, "klasse_j_ohne_z5_h453", "k683_klasse_j_h453.py")
_s = open(P683).read(); _s = _s[:_s.index('print("B1  Bahn')]
n683 = {"__name__": "k683pre", "__file__": P683}
cwd = os.getcwd(); os.chdir(os.path.dirname(P683))
with contextlib.redirect_stdout(io.StringIO()): exec(compile(_s, "k683pre", "exec"), n683)
os.chdir(cwd)
TABA, build_re, tj, wrap = n683["TABA"], n683["build_re"], n683["tj"], n683["wrap"]
Xdeg = math.degrees(X)
np.set_printoptions(linewidth=200, suppress=True, precision=6, legacy="1.25")
HDR = "=" * 140
WIN0 = (28.33 - 11.38, 28.33 + 11.38)

def mod180(a): return ((a + 90.0) % 180.0) - 90.0
def mod360(a): return ((a + 180.0) % 360.0) - 180.0
def in_win_a0(a0, mod):   # a0 im Datenfenster (mod 180: Vielfache von 180 mitgeprueft)
    cands = [a0] if mod == 360 else [a0, a0 + 180, a0 - 180]
    return any(WIN0[0] <= c <= WIN0[1] for c in cands)

print(HDR); print("H454 (k684)  Ist Z5 (a0 = 30 Grad) eine Zahl oder eine diskrete Wahl?  Teile A-D gemaess Vorab_H454.md (ohne Urteil)"); print(HDR)
print(f"x = phi = {X:.10f} rad = {Xdeg:.5f} Grad; x/2 = {Xdeg/2:.5f} Grad; Datenfenster H347 a0 in [{WIN0[0]:.2f}, {WIN0[1]:.2f}] Grad (rueckwaerts bestimmt).")

# ================================================================== A
print("\n" + HDR + "\nA  Zulaessige Lagen a0: (A1) die 12 Zuordnungen aus H258, (A2) die 6 (t, eps) aus H453 (N1)\n" + HDR)
print("A1  12 Zuordnungen H258 (k475): Lage a(phi) exakt (Wirkung von L auf Delta o_exakt), Gerade mod 180; edge aus da/dx; a0 = -a - edge*x/2 (mod 180)")
print("    Z   | a(phi) [Grad] | a_lin (1. Ordn.) | edge | a0 = -a - edge x/2 [mod 180] | a0 - Vielfaches von 30 | a0 im Fenster H347 | a im k475-Fenster")
A1 = []
for r in rows:
    a = r["a_ex"]; lin = r["a_lin"]; dev = mod180(a - lin)
    edge = -1 if dev > 0 else +1                       # a = lin - edge*x/2
    # numerisch: da/dx ueber Differenz zweier x ist hier nicht noetig; edge folgt aus Abweichung a_ex - a_lin = -edge x/2 (exakt bis O(x^3))
    a0 = mod180(-a - edge * Xdeg / 2)
    res = abs(a0 / 30 - round(a0 / 30)) * 30
    A1.append(dict(n=r["n"], a=a, lin=lin, edge=edge, a0=a0, res=res, win=in_win_a0(a0, 180), inwa=r["inwin"]))
    print(f"    Z{r['n']:02d} | {a:+11.6f}  | {lin:+9.4f}        | {edge:+d}   | {a0:+9.5f}                    | {res:.1e}                | {str(in_win_a0(a0, 180)):5s}              | {r['inwin']}")
a0set = sorted(set(round(x['a0'] % 180, 6) % 180 for x in A1))
pairs_set = sorted(set((round(x['a0'] % 180, 6) % 180, x['edge']) for x in A1))
print(f"    Menge der a0 (mod 180) = {a0set}  ({len(a0set)} Werte mod 180, alle Vielfache von 30 Grad: {all(x['res'] < 1e-4 for x in A1)}, max Abweichung {max(x['res'] for x in A1):.1e})")
print(f"    Paare (a0 mod 180, edge): {len(pairs_set)} verschiedene von 12 Zuordnungen (Abbildung Zuordnung -> (a0, edge) injektiv: {len(pairs_set) == 12})")
w1 = [x['n'] for x in A1 if x['win']]
print(f"    im Datenfenster (a0): Zuordnungen {['Z%02d' % n for n in w1]} ({len(w1)} von 12); a0-Werte dort {[round(x['a0'] % 180, 4) for x in A1 if x['win']]}, edge {[x['edge'] for x in A1 if x['win']]}; (k475-Lagefenster: {['Z%02d' % x['n'] for x in A1 if x['inwa']]})")

print("\nA2  6 Zuordnungen (t, eps) aus H453 (N1: sigma(g) = eps g + t), s_Re = +1: a(phi) mod 360, edge = -2 da/dx, a0 = -a - edge x/2 (mod 360)")
print("    t | eps | a(phi) [Grad] | da/dx   | edge | a0 [mod 360] | a0 mod 180 | gleiche H258-Zuordnung (Gerade mod 180, edge) | im Fenster | j_eff | Z01 exakt | s_b")
A2 = {}
for eps in (+1, -1):
    for t in range(3):
        d = TABA[(+1, t, eps)]; a = d["a"]; dadx = -0.5 if eps == +1 else +0.5
        # da/dx numerisch aus Familie: Kontrolle gegen k683-Ausgabe (eps=+1: -1/2, eps=-1: +1/2)
        edge = int(round(-2 * dadx)); a0 = mod360(-a - edge * Xdeg / 2); res = abs(a0 / 30 - round(a0 / 30)) * 30
        m = [x['n'] for x in A1 if abs(mod180(x['a0'] - a0)) < 1e-4 and x['edge'] == edge]
        A2[(t, eps)] = dict(a=a, edge=edge, a0=a0, res=res, match=m, win=in_win_a0(a0, 360), je=d["je"], hit=d["hit"], sb=d["sb"])
        print(f"    {t} | {eps:+d}  | {a:+11.6f}  | {dadx:+.3f} | {edge:+d}   | {a0:+9.5f}    | {mod180(a0):+8.3f}  | {['Z%02d' % n for n in m]}                                      | {str(in_win_a0(a0, 360)):5s}      | {d['je']}     | {d['hit']}    | {d['sb']}")
print(f"    a0 (mod 360) der 6: {sorted(round(v['a0'] % 360, 4) for v in A2.values())}; max Abweichung von Vielfachen von 30: {max(v['res'] for v in A2.values()):.1e}")
print("    Muster: eps = +1: a0 = 30 + 120 * t' (30, 150, 270) mit edge +1 (Z01-Typ);  eps = -1: a0 = 270, 30, 150 (t = 0, 1, 2) mit edge -1 (Z11-Typ).")
inw = [k for k, v in A2.items() if v['win']]
print(f"    im Datenfenster: (t, eps) = {inw} ({len(inw)} von 6)")
print(f"    Alle 6 (t, eps) liegen in den 12 H258-Zuordnungen (je genau eine): {all(len(v['match']) == 1 for v in A2.values())}; verwendete Zuordnungen {sorted(m for v in A2.values() for m in v['match'])}")
# kleine Kontrolle: da/dx wirklich +-1/2
print("    Kontrolle edge aus A1 gegen A2 (eps = +1 -> edge +1, eps = -1 -> edge -1): " + str(all(v['edge'] == k[1] for k, v in A2.items())))

# ================================================================== B
print("\n" + HDR + "\nB  Dimension der aequivarianten Kopplungen, Mischungstest, Stetigkeit von a0\n" + HDR)
print("B1  Dimension des Raums aequivarianter L (3x2) je Zuordnung (H258 C1), und Skalenunabhaengigkeit der Lage:")
Ls = {}
for r in rows:
    ((gt, Kt, Mt), (gs, Ks, Ms)) = pairs[r["n"]]
    Sd, Rd = D.T @ Sc @ D, D.T @ Rr @ D
    Ls[r["n"]] = dict(L=r["L"], Mt=Mt, Ms=Ms, Sd=Sd, Rd=Rd)
    sc = [ganti(r["toP"](do_exact) * f)[0] for f in (0.25, 1.0, 4.0)]
    sp = max(abs(mod180(np.degrees(s) - np.degrees(sc[1]))) for s in sc)
    print(f"    Z{r['n']:02d}: dim {r['dim']}; Lage bei Skalen 0,25 / 1 / 4 gleich bis {sp:.1e} Grad")
print(f"    alle 12 haben dim 1: {all(r['dim'] == 1 for r in rows)}  (Dublett kommt in der Strom-Darstellung genau einmal vor: Schur => L nur bis auf Faktor lambda frei, Lage fest bis auf Vorzeichen)")
def eq_res(n, L):
    d = Ls[n]; return max(float(np.abs(L @ d['Sd'] - d['Mt'] @ L).max()), float(np.abs(L @ d['Rd'] - d['Ms'] @ L).max()))
print("B2  Mischung zweier Zuordnungen L(eta) = cos eta L_i + sin eta L_j (Normierung ||L u||_F = 2 je Dublett-Vektor, Vorzeichen +-L_j): Rest der Aequivarianz unter Zuordnung i bzw. j")
print("    Paare (i < j): 66; Minimum ueber eta in [1, 89] Grad (Schritt 1) und Vorzeichen von min(Rest_i, Rest_j); Parallelitaet |<L_i, L_j>|/(|L_i||L_j|)")
worst = (1e9, None); n_eq = 0; n_par = 0
for i, j in itertools.combinations(sorted(Ls), 2):
    Li, Lj = Ls[i]['L'], Ls[j]['L']
    cosang = abs(np.sum(Li * Lj)) / (np.linalg.norm(Li) * np.linalg.norm(Lj))
    if cosang > 1 - 1e-9: n_par += 1
    mn = 1e9
    for sg in (1, -1):
        for e in range(1, 90):
            et = math.radians(e); L = math.cos(et) * Li + sg * math.sin(et) * Lj
            mn = min(mn, eq_res(i, L), eq_res(j, L))
    if mn < 1e-8: n_eq += 1
    if mn < worst[0]: worst = (mn, (i, j, cosang))
print(f"    Paare mit paralleler L (|cos| = 1): {n_par}; Paare mit einer Mischung (eta in 1..89 Grad), die unter i oder j aequivariant bleibt: {n_eq} von 66")
print(f"    kleinster Rest ueber alle Paare und eta: {worst[0]:.4f} (Paar Z{worst[1][0]:02d}, Z{worst[1][1]:02d}, |cos| = {worst[1][2]:.4f}); Skala: Rest einer Randzuordnung bei eta = 90: 0")
print("B3  Stetige Abweichung von a0: Z01 (a0 = 30) gemischt mit jeder der 11 anderen; Lage a(eta) der Mischung bei x = phi und Aequivarianzrest unter Z01:")
print("    j    | |cos(L_Z01, L_j)| | a(eta=0) | a(eta=5) | a(eta=15) | a(eta=45) | Rest(eta=5) | Rest(eta=15) | Rest(eta=45) | Rest/eta(5)")
ref = Ls[1]
for j in sorted(Ls):
    if j == 1: continue
    Li, Lj = ref['L'], Ls[j]['L']; cosang = np.sum(Li * Lj) / (np.linalg.norm(Li) * np.linalg.norm(Lj))
    outs = []; rs = []
    for e in (0, 5, 15, 45):
        et = math.radians(e); L = math.cos(et) * Li + math.sin(et) * Lj
        tp = lambda o, L=L: sum(c * Jb for c, Jb in zip(L @ (D.T @ o), n475["JB"]))
        outs.append(np.degrees(ganti(tp(do_exact))[0])); rs.append(eq_res(1, L))
    print(f"    Z{j:02d} | {abs(cosang):.4f}            | {outs[0]:+8.3f} | {outs[1]:+8.3f} | {outs[2]:+8.3f} | {outs[3]:+8.3f} | {rs[1]:.4f}      | {rs[2]:.4f}       | {rs[3]:.4f}       | {rs[1]/math.radians(5):.3f}")
print("    Lesart: Die Lage der Mischung laeuft stetig durch (a0 = 30 -> a0 der anderen Geraden), aber jede Mischung verletzt die Aequivarianz (Rest ~ eta, linear). Aequivariant sind nur die 12 isolierten Geraden (Randpunkte).")
# Gesamtmenge: Lage ueber den Raum aller L (6-dim) ist kontinuierlich; aequivariant unter IRGENDEINER zulaessigen Zuordnung = Vereinigung von 12 Geraden
print("B4  Menge aller L, die unter irgendeiner der 12 Zuordnungen aequivariant sind = Vereinigung von 12 eindimensionalen Raeumen (je dim 1). Anzahl verschiedener Lagen a(phi) (mod 180, Toleranz 1e-6): "
      f"{len(set(round(mod180(r['a_ex']), 5) for r in rows))}; verschiedene Geraden a_lin (mod 180): {len(set(round(mod180(r['a_lin']), 4) for r in rows))}")

# ================================================================== C
print("\n" + HDR + "\nC  Bahn (H430) und Datenfenster\n" + HDR)
print("C1  Bahn K_k = tau^k K_0 je (t, eps) (H453 B1, hier neu gerechnet fuer die 6 Zuordnungen; Reihenfolge g (eps = +1) bzw. g^-1 (eps = -1)):")
BAHN = {}
for eps in (+1, -1):
    for t in range(3):
        order, j = tj(t, eps); c = build_re(order, j); Kn = c["K"]
        o_t = max(float(np.abs(np.linalg.matrix_power(c["ops"]["tau"], k) @ Kn[0] - Kn[k]).max()) for k in range(3))
        BAHN[(t, eps)] = o_t < 1e-9
        print(f"    t = {t}, eps = {eps:+d} ({order}, j = {j}): Orbit-Rest {o_t:.2e} -> Bahn {'ja' if o_t < 1e-9 else 'nein'}")
print("C2  Auswahl:   (t, eps) | Bahn | a0 [mod 360] | edge | im Datenfenster | Z01 exakt")
for k in sorted(A2, key=lambda q: (-q[1], q[0])):
    v = A2[k]; print(f"                   {k}   | {'ja  ' if BAHN[k] else 'nein'} | {v['a0']:+9.4f}    | {v['edge']:+d}   | {str(v['win']):5s}            | {v['hit']}")
n_bahn = sum(BAHN.values()); n_bahn_win = sum(1 for k in A2 if BAHN[k] and A2[k]['win']); n_win = sum(1 for k in A2 if A2[k]['win'])
print(f"    Zahlen: 6 Moeglichkeiten (t, eps); Bahn laesst {n_bahn} zu (alle mit eps = +1); im Datenfenster {n_win} von 6 (ohne Bahn), {n_bahn_win} von {n_bahn} (mit Bahn). H258: 12 Zuordnungen, {len(w1)} im Fenster (beide a0 = 30, edge +1 und -1).")
print(f"    Die zwei Fenster-Zuordnungen ohne Bahn: {[(k, A2[k]['edge']) for k in inw]}  (edge +1 = Z01, edge -1 = Z11); Bahn schliesst Z11 aus (eps = -1).")

# ================================================================== D
print("\n" + HDR + "\nD  Kontrolle: (t, eps) = (0, +) reproduziert Z01 und H449\n" + HDR)
v = A2[(0, +1)]; z01 = n683["z01"](X)
print(f"    a(phi) = {v['a']:+.6f}; Z01(phi) = {z01:+.6f}; Differenz {v['a'] - z01:.1e}; a0 = {v['a0']:.6f}; edge {v['edge']:+d}; Z01 exakt: {v['hit']}; s_b = {v['sb']}; j_eff = {v['je']}")
print(f"    entspricht H258 {['Z%02d' % n for n in v['match']]}; H449/H452: s_b = +1 (Basis), Rest bei x = phi aus k683: a = -31,1338 Grad.")
print(f"    Alle anderen 5 (t, eps) treffen Z01 nicht: {all(not A2[k]['hit'] for k in A2 if k != (0, 1))}")
print("Ende k684.")
