"""k657 (H427): Baum der Kette (H426) gegen Vorzeichen von delta_CP (H325). T1-T4 gemaess Vorab_H427.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k657_baum_dcp_h427.py > k657_out.txt
Wiederverwendet (importiert/ausgefuehrt, nicht neu geschrieben): k552_test_h325 (S, Iop, G, loes, CF, modell, NONCOL, LINES, cases, u, mul),
k656_vorzeichen_c_h426 (Definitionen bis vor 'WIN =': fields_from, chain_order, W_of, kernang, n3_of, amp, NCASES, GCASES, ...).
Die Ablesung der Richtungsphase ist die Zeile aus k552 Teil C: d = atan2(x1 @ (M @ x0), x1 @ x0) als Funktion phase_rel.
"""
import contextlib, io, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
base = os.path.join(HERE, "..")
sys.path.insert(0, os.path.join(base, "delta_cp_vorzeichen_h325"))
sys.path.insert(0, os.path.join(base, "..", "abhaengigkeiten_modellgroessen_k525"))
with contextlib.redirect_stdout(io.StringIO()):
    import k552_test_h325 as h
import k525_modell as km
src = open(os.path.join(base, "vorzeichen_c_h426", "k656_vorzeichen_c_h426.py")).read()
src = src[:src.index("WIN = {")]
ns = {"__name__": "k656defs"}
exec(compile(src, "k656_defs", "exec"), ns)
deg = np.degrees; rad = np.radians
mulk = ns["mul"]; uk = ns["u"]
# Konsistenz der beiden Basen (k552 E, k656 e)
assert np.allclose(h.G, ns["Gm"]) and np.allclose(h.Iop, ns["Rm"]) and np.allclose(h.mul(h.E[3], h.E[5]), ns["mul"](ns["e"][3], ns["e"][5]))
Iop = h.Iop; NC = ns["NCASES"]; GC = ns["GCASES"]; fields_from = ns["fields_from"]; n3_of = ns["n3_of"]; kernang = ns["kernang"]; chain_order = ns["chain_order"]; W_of = ns["W_of"]
D15 = rad(15.0)

def phase_rel(M, x0, x1):          # k552 Teil C, Zeile: d = atan2(x1 @ (M @ x0), x1 @ x0)
    return math.atan2(x1 @ (M @ x0), x1 @ x0)

print("=" * 110); print("H427 (k657)  Baum der Kette gegen Vorzeichen von delta_CP. T1-T4 gemaess Vorab_H427.md (ohne Urteil)"); print("=" * 110)
# Kontrolle: H325-Ablesung reproduziert -15 Grad
th = np.pi / 6; x0 = h.u(2 * np.pi / 3, h.E[2]); x1 = h.S(th) @ x0
print(f"Kontrolle H325 Teil C (x0 = u(2pi/3, e2), x1 = S(pi/6) x0): d = {deg(phase_rel(Iop, x0, x1)):+.6f} Grad bezueglich I = R(e8), {deg(phase_rel(-Iop, x0, x1)):+.6f} bezueglich -I (H325: -15 / +15)")
print(f"Konventionen: Felder H426 U_k = u(2 pi k/3 - delta_R, n_k); delta_I(H426) = sign(c) delta_R; H325-Ablesung d = Phase der Kopie bezueglich der Einheit.\n")

# ====================================================================== T1
print("=" * 110 + "\nT1  Richtungsphase der Kopien im Trefferzustand der Kette, abgelesen wie H325 Teil C\n" + "=" * 110)
def hit_deltas(t, sc, lo, hi):
    return ns["roots_direct"](t, sc, lo, hi, 0.5)
for lab, CS in (("(N) 1344 Faelle", NC), ("(G) 336 Faelle (Kontrolle)", GC)):
    for sc, (lo, hi) in ((+1, (0.0, 60.0)), (-1, (-60.0, 0.0))):
        from collections import Counter
        cnt = Counter(); dI_rel_I = Counter(); dI_rel_sc = Counter(); nohit = 0; tcos = Counter()
        for t in CS:
            hs = hit_deltas(t, sc, lo, hi)
            if not hs: nohit += 1; continue
            for dR in hs:
                dl = rad(dR); U = fields_from(dl, t)
                ds = []; dsa = []
                for k in range(3):
                    x0 = uk(2 * np.pi * k / 3, t[k]); x1 = U[k]
                    ds.append(deg(phase_rel(Iop, x0, x1)))                      # gemeinsamer Versatz bezueglich I (H325-Ablesung), Kopie k gegen u(2 pi k/3)
                    dsa.append(deg(phase_rel(Iop, uk(0.0, t[k]), x1)) - 120.0 * k)    # absolute Ablesung gegen u(0,n_k), um 2 pi k/3 bereinigt
                    # Kontrolle: absolute Ablesung der Kopie 0 (Phase von U_0 bezueglich u(0,n_0))
                d0abs = deg(phase_rel(Iop, uk(0.0, t[0]), U[0]))
                key = (round(dR, 3), tuple(round(x, 4) for x in ds), round(d0abs, 4), tuple(round(((x + 180) % 360) - 180, 4) for x in dsa))
                cnt[key] += 1
                tcos[round(kernang(mulk(n3_of(t), W_of(t, dl, sc)[0]))[1], 6)] += 1
        print(f"\n--- {lab}, c = {sc:+d}, Fenster delta_R in ({lo:+.0f},{hi:+.0f}) ---")
        print(f"  Faelle ohne Treffer: {nohit}; cos^2 am Treffer: {dict(tcos)}")
        for key, n in cnt.items():
            print(f"  {n:5d} Faelle: delta_R(Treffer) = {key[0]:+.3f}; H325-Ablesung d_k bezueglich I (k=0,1,2, gegen u(2pi k/3)) = {key[1]}; Kopie 0 absolut = {key[2]:+.4f}; absolut minus 2pi k/3 = {key[3]}")
            dR = key[0]
            print(f"         -> bezueglich I: d = {key[1][0]:+.3f} = {'-' if key[1][0]*dR<0 else '+'}delta_R; delta_I(H426) = sign(c) delta_R = {sc*dR:+.3f}; d/delta_I(H426) = {key[1][0]/(sc*dR):+.3f};  bezueglich der Zeit-Einheit sign(c) I: d_t = {sc*key[1][0]:+.3f}, d_t/delta_I(H426) = {sc*key[1][0]/(sc*dR):+.3f}")

# ====================================================================== T2
print("\n" + "=" * 110 + "\nT2  Fluss exp(theta G) aus dem reellen Feld gegen die Kette\n" + "=" * 110)
worst = 0.0
for t in NC[::37]:
    for thv in (rad(30), rad(-30), rad(75), rad(-10)):
        Uf = [h.S(thv) @ h.u(2 * np.pi * k / 3, t[k]) for k in range(3)]
        worst = max(worst, max(np.linalg.norm(Uf[k] - fields_from(thv / 2, t)[k]) for k in range(3)))
print(f"Fluss S(theta) u(2pi k/3, n_k) = U_k(delta_R = theta/2) (Rest {worst:.1e}): delta_R = +theta/2 (H325 Teil A), Kernwinkel -3theta/2")
def chain_scan(t, sc, step_deg=0.25):
    out = []
    grid = rad(np.arange(-120 + step_deg / 2, 120, step_deg)); f = lambda dl: kernang(mulk(n3_of(t), W_of(t, dl, sc)[0]))[1] - 0.5
    vals = [f(x) for x in grid]
    for i in range(len(grid) - 1):
        if vals[i] * vals[i + 1] < 0:
            a, b = grid[i], grid[i + 1]
            for _ in range(50):
                m = 0.5 * (a + b)
                if f(a) * f(m) <= 0: b = m
                else: a = m
            out.append(round(float(deg(0.5 * (a + b))), 4))
    return out
for lab, CS in (("(N)", NC), ("(G) Kontrolle", GC)):
    for sc in (+1, -1):
        c2 = Counter()
        for t in CS:
            hs = chain_scan(t, sc)  # delta_R in (-120,120) Grad
            hs = [x for x in hs if -60 < x < 60]
            c2[tuple(hs)] += 1
        print(f"  {lab}, c = {sc:+d}: Treffer cos^2 = 1/2 in delta_R (-60,60), also theta = 2 delta_R: {dict((tuple(2*x for x in k), v) for k, v in c2.items())}")
# Kanonischer Fall: Wort und Kernwinkel am Treffer
t = ns["tN"]
for sc, thv in ((+1, np.pi / 6), (-1, -np.pi / 6), (+1, -np.pi / 6), (-1, np.pi / 6)):
    dl = thv / 2; W, o = W_of(t, dl, sc); kw = kernang(mulk(n3_of(t), W))
    print(f"  kanonisch c = {sc:+d}, theta = {deg(thv):+.0f}: Ordnung {o}, Wort {ns['wordstr'](o)}, Kernwinkel {kw[0]:.4f}, cos^2 = {kw[1]:.6f}")
print("  Zeit: Unter exp(t c G) ist theta = c t. Phase der Richtungen d(t) bezueglich R(e8) und Rate:")
for c in (+1, -1):
    x0 = h.u(2 * np.pi / 3, h.E[2]); ts = np.linspace(0.0, 0.2, 5)
    ph = [phase_rel(Iop, x0, h.S(c * tt) @ x0) for tt in ts]
    rate = (ph[1] - ph[0]) / (ts[1] - ts[0]); ratei = (phase_rel(c * Iop, x0, h.S(c * ts[1]) @ x0)) / ts[1]
    print(f"   c = {c:+d}: dphi/dt bezueglich R(e8) = {rate:+.5f} (H425: -c/2 = {-c/2:+.1f}); bezueglich I = sign(c) R(e8): {ratei:+.5f} (positiv)")
print("  Hit in Uhrzeit t = theta/c: c = +1: theta = +30 Grad -> t = +30 Grad > 0; c = -1: theta = -30 Grad -> t = (-30)/(-1) = +30 Grad > 0 (beide Welten laufen vorwaerts in t)")

# ====================================================================== T3
print("\n" + "=" * 110 + "\nT3  sin delta_CP fuer den Kettenbaum\n" + "=" * 110)
CF0 = dict(h.CF); CFa = {k: [-c for c in v] for k, v in h.CF.items()}
P0 = dict(km.P0); orig_C = km.Cmat
def model(sd, s, sb=1):
    km.Cmat = (lambda rho, d: orig_C(rho, -d)) if sd < 0 else orig_C
    try: return km.full_model(P0, s=s, sb=sb)
    finally: km.Cmat = orig_C
def sigma_of(U, Ialg, CF, perm=(0, 1, 2)):
    h.CF = CF
    try: return h.loes([U[i] for i in perm], Ialg)
    finally: h.CF = CF0
def sigma_all(states, Ialg, CF, perm=(0, 1, 2)):
    c = Counter()
    for U in states: c[str(sigma_of(U, Ialg, CF, perm))] += 1
    return c
ST_N = {+1: [fields_from(D15, t) for t in NC], -1: [fields_from(-D15, (t[0], t[2], t[1])) for t in NC]}
ST_G = {+1: [fields_from(D15, t) for t in GC], -1: [fields_from(-D15, (t[0], t[2], t[1])) for t in GC]}
def dI_state(t0, U, M):                       # H325-Ablesung der Kopie 0 bezueglich M
    return deg(phase_rel(M, uk(0.0, t0[0]), U[0]))
rows3 = []
print("Zustand: c>0 -> delta_R=+15, Baum der Kette. Spiegelbild (c,delta)->(-c,-delta) mit k->-k: c<0, delta_R=-15, t'=(n0,n2,n1).")
print("Flavor-i = fest I = R(e8) oder Zeit-Einheit des Zweigs sign(c) I. delta_e: (S8) delta_e = H325-Ablesung d in der Flavor-i-Einheit; (Daten) sign delta_e = s = sigma.")
for sc in (+1, -1):
    for fi_lab, fi in (("Flavor-i = fest I", +1), ("Flavor-i = Zeit-Einheit sign(c)I", sc)):
        Ialg = fi * Iop
        for conv, CFx in (("(i) von links", CF0), ("(ii) von rechts", CFa)):
            for lage, ST, CS in (("(N)", ST_N, NC), ("(G)", ST_G, GC)):
                cnt = sigma_all(ST[sc], Ialg, CFx)
                if len(cnt) != 1: print("   UNEINDEUTIG", sc, fi_lab, conv, lage, cnt); continue
                sg = int(list(cnt)[0].strip("[]"))
                dd = dI_state(CS[0] if sc > 0 else (CS[0][0], CS[0][2], CS[0][1]), ST[sc][0], Ialg)
                sd8 = int(np.sign(dd))
                fD = model(sg, sg)                       # Daten
                f8 = model(sd8, sg)                      # S8, s aus Pruefgleichung
                cons = (sg * sd8 == 1)
                tphys = sc                              # physikalische Zeit-Einheit des Zweigs: sign(c) I; sin bez. dieser: fi*sc * sd (Flavor-i = fi*I)
                rel = fi * sc
                rows3.append((sc, fi_lab, conv, lage, sg, dd, sd8, cons, fD, f8, rel))
                print(f"  c={sc:+d}, {fi_lab:34s} {conv:15s} {lage}: sigma={sg:+d}, d_I(Flavor-i)={dd:+.3f}, S8: sign delta_e={sd8:+d} -> s*sign={sg*sd8:+d} ({'konsistent' if cons else 'WIDERSPRUCH zu Daten'}); "
                      f"[Daten: sin2 th13={fD['s13']:.5f}, |Ue1|^2={fD['Ue1']:.4f}, sin dCP(Flavor-i)={fD['sd']:+.6f}, bez. Zeit-Einheit {rel*fD['sd']:+.6f}, dCP={fD['dcp']:.2f}]  "
                      f"[S8: sin2 th13={f8['s13']:.5f}, |Ue1|^2={f8['Ue1']:.4f}, sin dCP(Flavor-i)={f8['sd']:+.6f}, bez. Zeit-Einheit {rel*f8['sd']:+.6f}]")
print("\nBeantwortung Kernfrage T3 (Konvention (i)+(N) und (ii)+(G), konsistent mit S8):")
for r in rows3:
    sc, fi_lab, conv, lage, sg, dd, sd8, cons, fD, f8, rel = r
    if (conv.startswith("(i)") and lage == "(N)") or (conv.startswith("(ii)") and lage == "(G)"):
        print(f"   c={sc:+d} {fi_lab:34s} {conv:15s} {lage}: konsistent={cons}, sin dCP bez. Flavor-i = {fD['sd']:+.6f}, bez. Zeit-Einheit des Zweigs = {rel*fD['sd']:+.6f}, dCP(Flavor-i) = {fD['dcp']:.2f}")

# ====================================================================== T4
print("\n" + "=" * 110 + "\nT4  Unabhaengigkeit: jede Bestandswahl einzeln umdrehen (alle anderen auf Basis)\n" + "=" * 110)
print("Basis: c>0, (i) von links, Lage (N), Flavor-i = I = R(e8), pi = id, s_b = +1, k-Numerierung +, Wirkungsseite n3.W.")
print("Marker: tau = Vorzeichen von d (H325-Ablesung bezueglich fest I) des Kettenbaums (Treffer delta_R, c>0). sin = sin dCP bezueglich I mit sign delta_e = s = sigma (Daten, wie k552c).")
print("Winkel passen = (sin2 th13, |Ue1|^2) = (0.02180, 0.6808) der Basis.")
def chain_hits_gen(t, nu, sc, side="n3.W", step=0.5):
    """Treffer delta_R in (-60,60) fuer Felder u(nu 2 pi k/3 - delta, n_k); Massenordnung amp mit nu."""
    def fl(dl): return [uk(nu * 2 * np.pi * k / 3 - dl, t[k]) for k in range(3)]
    def order(dl):
        a = [1 + np.sqrt(2) * np.cos(nu * 2 * np.pi * k / 3 - dl) for k in range(3)]; hh = int(np.argsort(a)[::-1][0]); st = 1 if sc > 0 else -1
        return tuple((hh + st * j) % 3 for j in range(3))
    def f(dl):
        U = fl(dl); o = order(dl); W = mulk(mulk(U[o[0]], U[o[1]]), U[o[2]])
        if side == "W.n3": v = mulk(W, n3_of(t))
        else: v = mulk(n3_of(t), W)
        k = kernang(v); return np.nan if k[1] is None else k[1] - 0.5
    grid = rad(np.arange(0.05, 60.0, step)); grid = np.concatenate([-grid[::-1], grid]); vals = [f(x) for x in grid]; out = []
    for i in range(len(grid) - 1):
        if np.isnan(vals[i]) or np.isnan(vals[i + 1]) or abs(grid[i + 1] - grid[i]) > rad(2): continue
        if vals[i] * vals[i + 1] < 0:
            a, b = grid[i], grid[i + 1]
            for _ in range(50):
                m = 0.5 * (a + b)
                if f(a) * f(m) <= 0: b = m
                else: a = m
            out.append(round(float(deg(0.5 * (a + b))), 4))
    return out, fl
def scenario(name, conv="i", lage="N", perm=(0, 1, 2), sb=1, nu=+1, side="n3.W", sc=+1, fi=+1, pos=None):
    CS = NC if lage == "N" else GC; CFx = CF0 if conv == "i" else CFa
    sub = CS[::6] if len(CS) > 400 else CS[::3]            # jeder 6. (N)- bzw. 3. (G)-Fall
    taus = Counter(); cnt = Counter(); hits0 = Counter(); nohit = 0
    for t in sub:
        hs, fl = chain_hits_gen(t, nu, sc, side)
        hs = [x for x in hs if pos is None or (x > 0) == (pos > 0)]; hs = sorted(hs, key=abs)
        if not hs: nohit += 1; continue
        hits0[tuple(hs)] += 1
        dl = rad(hs[0]); U = fl(dl)
        tau = int(np.sign(np.mean([phase_rel(Iop, uk(nu * 2 * np.pi * k / 3, t[k]), U[k]) for k in range(3)])))
        taus[tau] += 1; cnt[str(sigma_of(U, fi * Iop, CFx, perm))] += 1
    if len(taus) != 1 or len(cnt) != 1:
        print(f"  {name:48s}: Treffer {dict(hits0)} ohne-Treffer {nohit}; tau {dict(taus)}, sigma {dict(cnt)} (uneinheitlich oder leer)"); return None
    tau = list(taus)[0]; sg = int(list(cnt)[0].strip("[]")); f = model(sg, sg, sb)
    ok = abs(f['s13'] - 0.02180) < 1e-4 and abs(f['Ue1'] - 0.6808) < 1e-3
    print(f"  {name:48s}: Treffer delta_R {list(hits0)[:1]} ({sum(hits0.values())} Faelle, ohne {nohit}); tau = {tau:+d}; sigma = {sg:+d}; sin dCP = {f['sd']:+.6f} ({f['dcp']:.2f} Grad); Winkel passen: {'ja' if ok else 'NEIN'} (s13 {f['s13']:.5f}, Ue1^2 {f['Ue1']:.4f})")
    return tau, f['sd'], ok
base = scenario("Basis")
rowsT4 = [("Basis", base)]
for nm, kw in (("Konvention (i) -> (ii)", dict(conv="ii")), ("Lage (N) -> (G), Treffer delta_R > 0 (kleinster)", dict(lage="G", pos=+1)), ("Lage (N) -> (G), Treffer delta_R < 0 (kleinster)", dict(lage="G", pos=-1)),
               ("pi = id -> (0 1)", dict(perm=(1, 0, 2))), ("pi = id -> (0 2)", dict(perm=(2, 1, 0))), ("pi = id -> (1 2) (k -> -k Numerierung der Kopien im Pruefgl.)", dict(perm=(0, 2, 1))),
               ("s_b = +1 -> -1", dict(sb=-1)), ("Numerierung der Phasen k -> -k (nu = -1) in Feldern", dict(nu=-1)),
               ("Seite der Wirkung n3.W -> W.n3", dict(side="W.n3")),
               ("Flavor-i = I -> -I", dict(fi=-1)), ("Zeit c = +1 -> -1", dict(sc=-1))):
    rowsT4.append((nm, scenario(nm, **kw)))
print("\nTabelle T4 (relativ zur Basis; tau = Vorzeichen Kettenbaum bez. I, sin = sin dCP bez. I):")
bt, bs, _ = base
for nm, r in rowsT4:
    if r is None: print(f"  {nm:60s}: nicht auswertbar"); continue
    tau, sd, ok = r
    ft = tau != bt; fs = np.sign(sd) != np.sign(bs)
    verdict = "inert" if not ft and not fs else ("GEMEINSAM" if ft and fs else ("GETRENNT: nur Baum" if ft else "GETRENNT: nur sin dCP"))
    print(f"  {nm:60s}: tau {'flippt' if ft else 'bleibt'}, sin dCP {'flippt' if fs else 'bleibt'}, Winkel {'ok' if ok else 'verworfen'} -> {verdict}")
print("\nEnde k657.")
