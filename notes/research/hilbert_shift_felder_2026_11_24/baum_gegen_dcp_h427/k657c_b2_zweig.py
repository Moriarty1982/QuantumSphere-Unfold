"""Nachtrag nach der Hauptrechnung k657, vervollstaendigt T4 der Vorab-Notiz (B2-Zweig fehlte). Ohne Urteil.
k657c: B2-Zweig der Seed-Liste (s_b = -1 zusammen mit a -> 180 Grad - a, wie k574b 'Spiegelzweig') auf der Basis von k657 T3/T4.
Aufruf aus diesem Ordner: python3 k657c_b2_zweig.py > k657c_out.txt
Wiederverwendet: Setup aus k657_baum_dcp_h427.py (importiert nicht, weil dort T1-T4 mitliefen; die Definitionen bis T3 sind wortgleich uebernommen).
Spiegelung wie k574b: a = radians(-a0) + edge*x/2 (k525 full_model, edge = -1); a' = pi - a; a0' = -deg(a' - edge*x/2), d. h. a0' = -180 - a0 - x (Grad), da edge = -1.
delta_e (Vorzeichen: Cmat) bleibt unveraendert (S8: Vorzeichen aus der H325-Ablesung des Kettenbaums; Daten: sign delta_e = s = sigma)."""
import contextlib, io, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); base = os.path.join(HERE, "..")
sys.path.insert(0, os.path.join(base, "delta_cp_vorzeichen_h325")); sys.path.insert(0, os.path.join(base, "..", "abhaengigkeiten_modellgroessen_k525"))
with contextlib.redirect_stdout(io.StringIO()):
    import k552_test_h325 as h
import k525_modell as km
src = open(os.path.join(base, "vorzeichen_c_h426", "k656_vorzeichen_c_h426.py")).read(); src = src[:src.index("WIN = {")]
ns = {"__name__": "k656defs"}; exec(compile(src, "k656_defs", "exec"), ns)
deg = np.degrees; rad = np.radians; uk = ns["u"]; Iop = h.Iop; NC = ns["NCASES"]; GC = ns["GCASES"]; fields_from = ns["fields_from"]
D15 = rad(15.0)
def phase_rel(M, x0, x1): return math.atan2(x1 @ (M @ x0), x1 @ x0)
CF0 = dict(h.CF); CFa = {k: [-c for c in v] for k, v in h.CF.items()}
P0 = dict(km.P0); orig_C = km.Cmat
def model(sd, s, sb=1, p=None):
    km.Cmat = (lambda rho, d: orig_C(rho, -d)) if sd < 0 else orig_C
    try: return km.full_model(p or P0, s=s, sb=sb)
    finally: km.Cmat = orig_C
def sigma_of(U, Ialg, CF):
    h.CF = CF
    try: return h.loes(list(U), Ialg)
    finally: h.CF = CF0
def b2_params(p):
    a = math.radians(-p["a0"]) + (-1) * p["phi"] / 2          # edge = -1 (Basis)
    a2 = math.pi - a
    q = dict(p); q["a0"] = float(-math.degrees(a2 - (-1) * p["phi"] / 2)); return q
PB2 = b2_params(P0)
print("=" * 110); print("Nachtrag nach der Hauptrechnung k657, vervollstaendigt T4 der Vorab-Notiz (B2-Zweig fehlte)"); print("=" * 110)
print(f"Basis: a0 = {P0['a0']:.4f} Grad, phi = {P0['phi']:.7f} rad (x = {math.degrees(P0['phi']):.5f} Grad), edge = -1, s_b = +1.")
print(f"B2: s_b = -1, a -> 180 - a, d. h. a0' = -180 - a0 - x = {PB2['a0']:.5f} Grad = {PB2['a0'] % 360:.5f} (mod 360); k574b: -180 - a0 - x (Spiegelzweig).")
ST_N = {+1: [fields_from(D15, NC[0])], -1: [fields_from(-D15, (NC[0][0], NC[0][2], NC[0][1]))]}
ST_G = {+1: [fields_from(D15, GC[0])], -1: [fields_from(-D15, (GC[0][0], GC[0][2], GC[0][1]))]}
TT = {"N": {+1: NC[0], -1: (NC[0][0], NC[0][2], NC[0][1])}, "G": {+1: GC[0], -1: (GC[0][0], GC[0][2], GC[0][1])}}
STS = {"N": ST_N, "G": ST_G}
def line(tag, f): return f"s12={f['s12']:.5f} s13={f['s13']:.5f} s23={f['s23']:.5f} |Ue1|^2={f['Ue1']:.5f} sin dCP={f['sd']:+.6f} dCP={f['dcp']:.2f}"
print("\n" + "=" * 110 + "\nTeil 1  Basis gegen B2-Zweig; delta_e (S8, aus der Kette) unveraendert. 'sin dCP' bez. Flavor-i; tau = Vorzeichen des Kettenbaums bez. fest I.\n" + "=" * 110)
rows = []
for sc in (+1, -1):
    for fi_lab, fi in (("fest I", +1), ("Zeit-Einheit sign(c)I", sc)):
        for conv, CFx, lage in (("(i) von links", CF0, "N"), ("(ii) von rechts", CFa, "G"), ("(i) von links", CF0, "G"), ("(ii) von rechts", CFa, "N")):
            U = STS[lage][sc][0]; sg = int(str(sigma_of(U, fi * Iop, CFx)).strip("[]"))
            dd = deg(phase_rel(fi * Iop, uk(0.0, TT[lage][sc][0]), U[0])); d_fest = deg(phase_rel(Iop, uk(0.0, TT[lage][sc][0]), U[0])); tau = int(np.sign(d_fest))
            sd8 = int(np.sign(dd)); cons = sg * sd8 == 1
            hauptfall = (conv.startswith("(i) ") and lage == "N") or (conv.startswith("(ii)") and lage == "G")
            for quelle, sde in (("S8 (delta_e = Ablesung d)", sd8), ("Daten (sign delta_e = s)", sg)):
                fb = model(sde, sg, +1, P0); f2 = model(sde, sg, -1, PB2)
                same = abs(fb['s12'] - f2['s12']) < 1e-4 and abs(fb['s13'] - f2['s13']) < 1e-4 and abs(fb['s23'] - f2['s23']) < 1e-4 and abs(fb['Ue1'] - f2['Ue1']) < 1e-4
                flip = np.sign(fb['sd']) != np.sign(f2['sd'])
                rel = fi * sc
                if quelle.startswith("S8") and not cons: pass
                print(f"\n c={sc:+d}, Flavor-i = {fi_lab}, {conv}, Lage ({lage}){'  [Hauptfall k657]' if hauptfall else ''}: sigma = {sg:+d}, d(Flavor-i) = {dd:+.3f}, d(fest I) = {d_fest:+.3f}, tau = {tau:+d}, S8-konsistent = {cons}")
                print(f"   {quelle:28s} sign delta_e = {sde:+d}")
                print(f"     Basis: {line('', fb)}; bez. Zeit-Einheit sin = {rel*fb['sd']:+.6f}")
                print(f"     B2   : {line('', f2)}; bez. Zeit-Einheit sin = {rel*f2['sd']:+.6f}")
                print(f"     Winkel gleich: {'ja' if same else 'NEIN'}; sin dCP dreht: {'ja' if flip else 'nein'}; tau unveraendert (Kette nicht beruehrt): {tau:+d}")
                rows.append((sc, fi_lab, conv, lage, hauptfall, cons, quelle, same, flip))
print("\nZusammenfassung Teil 1 (Hauptfaelle (i)+(N), (ii)+(G), S8 und Daten):")
for r in rows:
    if r[4]: print(f"   c={r[0]:+d} {r[1]:22s} {r[2]:16s} ({r[3]}) {r[6]:28s}: S8-konsistent={r[5]}, Winkel gleich={r[7]}, sin dCP dreht={r[8]}")

print("\n" + "=" * 110 + "\nTeil 2  Gibt es bei festgehaltenem delta_e zwei Modellpunkte mit gleichen Winkeln und entgegengesetztem sin dCP?  Und ist B2 der Spiegel (c,delta) -> (-c,-delta)?\n" + "=" * 110)
print("Vier Punkte (sign delta_e = +1/-1 gegen s_b/a-Zweig), s = +1:")
pts = {}
for sde in (+1, -1):
    for lab, sb, p in (("Basis", +1, P0), ("B2", -1, PB2)):
        f = model(sde, +1, sb, p); pts[(sde, lab)] = f
        print(f"   sign delta_e={sde:+d} {lab:5s}: {line('', f)}")
def eq(f, g): return all(abs(f[k] - g[k]) < 1e-4 for k in ("s12", "s13", "s23", "Ue1"))
print("Paare gleicher Winkel (Toleranz 1e-4):")
keys = list(pts)
for i in range(4):
    for j in range(i + 1, 4):
        a, b = keys[i], keys[j]
        if eq(pts[a], pts[b]):
            print(f"   {a} == {b}: Winkel gleich; sin dCP {pts[a]['sd']:+.6f} / {pts[b]['sd']:+.6f} -> {'entgegengesetzt' if np.sign(pts[a]['sd']) != np.sign(pts[b]['sd']) else 'gleich'}; delta_e {'gleich' if a[0] == b[0] else 'umgedreht'}")
fixed = [(sde) for sde in (+1, -1) if eq(pts[(sde, 'Basis')], pts[(sde, 'B2')]) and np.sign(pts[(sde, 'Basis')]['sd']) != np.sign(pts[(sde, 'B2')]['sd'])]
print(f"Bei festem delta_e zwei Punkte mit gleichen Winkeln und entgegengesetztem sin dCP (Basis gegen B2): fuer sign delta_e in {fixed}")
print(f"Spiegel (c,delta)->(-c,-delta) dreht delta_e (S8: d -> -d); Basis mit delta_e umgedreht (ohne B2): {line('', pts[(-1,'Basis')])}")
print(f"   -> Winkel gleich zur Basis (delta_e +): {eq(pts[(-1,'Basis')], pts[(1,'Basis')])}; B2 mit delta_e umgedreht gleich zur Basis (delta_e +): {eq(pts[(-1,'B2')], pts[(1,'Basis')])}")
print("Kette: das Spiegelbild (c,delta)->(-c,-delta) liefert in k657 T3 bez. Zeit-Einheit sign(c)I dasselbe sin dCP wie die Basis (Winkel gleich, sigma ausgeglichen); es aendert delta_e bez. fest I (d -> -d), aber nicht sin bez. Zeit-Einheit.")
print("\nEnde k657c.")
