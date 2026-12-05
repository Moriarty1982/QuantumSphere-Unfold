"""k660 (H430): Legt das Woerterbuch die Z3-Klasse von delta_e fest? T1-T4 gemaess Vorab_H430.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k660_klasse_woerterbuch_h430.py > k660_out.txt
Wiederverwendet (exec der Definitionen, ohne deren Ausgaben): k517 (g, psi, tau, rot, autom, Imat), k656 (NCASES, fields_from),
k659 (-> k658 -> k525: Pmat, fit, mixing_of, dev, kopien, model, S8).
Begriffe: Kopie k = Feld U_k = u(2 pi k/3 - delta_R, n_k) der Kette, Masse amp_k = 1 + sqrt2 cos(Phase von U_k bezueglich I).
 Variante X = Operator, der die Verschiebung T des Matrixmodells darstellt: g, g^-1, tau = psi g, tau^-1, taub = psibar g, taub^-1.
 Massen-Operator C_X(x) = 1 + (1/sqrt2)(e^{Ix} X + inv); Matrix-Phase delta_e := x (e^{i delta_e} T <-> e^{Ix} X).
 j_e = Index des X-Eigenwerts w^j auf dem Elektron (leichtester Eigenwert); j_e = 0 heisst 'Elektron auf T-Eigenwert 1'.
 eF = Gewicht des Elektron-Eigenraums auf der g-festen Richtung F = (n0+n1+n2)/sqrt3 (und I F).
 S8-Vorzeichen: sign delta_e des Matrixmodells = Vorzeichen der H325-Ablesung (Phase von U_0 bezueglich I, Bereich (-180,180]).
"""
import contextlib, io, math, os
from collections import Counter
import numpy as np
from scipy.optimize import minimize_scalar
np.set_printoptions(linewidth=200, suppress=True, precision=5)
HERE = os.path.dirname(os.path.abspath(__file__)); base = os.path.join(HERE, "..")
def load(path, marker, name):
    s = open(path).read(); s = s[:s.index(marker)]
    ns = {"__name__": name, "__file__": path}
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(s, name, "exec"), ns)
    return ns
n17 = load(os.path.join(base, "bilder_zusammen_h300", "k517_test_h300.py"), "rng = np.random", "k517defs")
n56 = load(os.path.join(base, "vorzeichen_c_h426", "k656_vorzeichen_c_h426.py"), "WIN = {", "k656defs")
p59 = os.path.join(base, "versatz_brannen_h429", "k659_versatz_h429.py")
n59 = load(p59, "\n# =====", "k659defs")
deg = np.degrees; rad = np.radians
e = n17["e"]; mul = n17["mul"]; Imat = n17["Imat"]; PSI = n17["PSI"]; both = n17["both"]; autom = n17["autom"]; u = n17["u"]
NC = n56["NCASES"]; fields_from = n56["fields_from"]; tN = n56["tN"]
km = n59["km"]; Pmat = n59["Pmat"]; fit = n59["fit"]; mixing_of = n59["mixing_of"]; dev = n59["dev"]; kopien = n59["kopien"]; lam0 = n59["lam0"]
Un_of = n59["Un_of"]; S8 = n59["S8"]; model = n59["model"]
R2 = math.sqrt(2.0); W3 = np.exp(2j * np.pi / 3)
wrap = lambda a: ((a + 180.0) % 360.0) - 180.0
if wrap(-180.0) == -180.0: wrap = lambda a: 180.0 - ((180.0 - a) % 360.0)      # Bereich (-180, 180]
PSIB = n17["rot"](-2 * np.pi / 3)
# ---------------------------------------------------------------- Aufbau je Fall
def build(t, dR):
    n8 = [x[:8] for x in t]
    g = both(autom((n8[0], n8[1], n8[2]), (n8[1], n8[2], n8[0])))
    U = fields_from(rad(dR), t)
    B = np.array([x for n in t for x in (n, np.concatenate([np.zeros(8), n[:8]]))]).T          # 16 x 6
    F = (t[0] + t[1] + t[2]) / math.sqrt(3.0); FB = np.array([F, np.concatenate([np.zeros(8), F[:8]])]).T
    gi = g.T
    ops = {"g": g, "g^-1": gi, "tau": PSI @ g, "tau^-1": (PSI @ g).T, "taub": PSIB @ g, "taub^-1": (PSIB @ g).T}
    I6 = B.T @ Imat @ B
    th = [math.atan2(U[k] @ (Imat @ u(0.0, t[k])), U[k] @ u(0.0, t[k])) for k in range(3)]
    amp = np.array([1 + R2 * math.cos(x) for x in th])
    return dict(t=t, g=g, U=U, B=B, FB=FB, ops=ops, I6=I6, th=np.array(deg(th)) % 360.0, amp=amp, read0=wrap(deg(th[0])),
                M={k: B.T @ v @ B for k, v in ops.items()}, leak={k: np.abs(v @ B - B @ (B.T @ v @ B)).max() for k, v in ops.items()})
def C6(c, X, x):
    R = math.cos(x) * np.eye(6) + math.sin(x) * c["I6"]; A = R @ c["M"][X]
    return np.eye(6) + (A + A.T) / R2
def analyse(c, X, x):
    w, V = np.linalg.eigh(C6(c, X, x)); o = np.argsort(abs(w)); v = V[:, o[0]]
    MX = c["M"][X]; alpha = deg(math.atan2((c["I6"] @ v) @ (MX @ v), v @ (MX @ v))) % 360.0
    Pf = c["B"].T @ c["FB"]; eF = float(sum(np.sum((Pf.T @ V[:, o[i]]) ** 2) for i in range(2)) / 2)
    return dict(w=w, j=int(round(alpha / 120.0)) % 3, alpha=alpha, eF=eF)
def resid(c, X, x):
    w = np.sort(np.linalg.eigvalsh(C6(c, X, x))); return float(np.abs(w - np.sort(np.repeat(c["amp"], 2))).max())
def spec_solutions(c, X, step=5.0, tol=1e-8):
    return [float(x) for x in np.arange(0, 360, step) if resid(c, X, rad(x)) < tol]
VARS = ["g", "g^-1", "tau", "tau^-1", "taub", "taub^-1"]
def jk_offs(rho, dd, s, dR):
    P, _ = Pmat(s); v, U, V, ang = mixing_of(P, rho, dd); lo = lam0(rho, dd); a_, o_ = kopien(dR)
    offs = [(int(np.argmin([abs(x - l) for l in lo])) - int(o_[2 - p])) % 3 for p, x in enumerate(v)]
    return ang, offs
def matrix_eval(x_deg, s, dR, branch="base"):
    P, _ = Pmat(s, branch if branch != "base" else "base"); best = None
    for off in (0.0, 2.4, -2.4, 4.0, -4.0, 6.0, -6.0):                      # Fit-Starts in der Naehe von x; angenommen wird der Zweig rho = 0.9993 (K = 2/3)
        for r0 in (1.0, 0.6, 0.8):
            try: r = fit(P, rad(x_deg + off), r0)
            except Exception: r = None
            if r is not None and abs(r[0] - 0.9993) < 1e-3 and (best is None or abs(wrap(r[1] - x_deg)) < abs(wrap(best[1] - x_deg))): best = r
    if best is None: return None
    rho, dd = best
    if branch == "base":
        ang, offs = jk_offs(rho, dd, s, dR)
    else:
        v, U = km.eig_sorted(km.Cmat(rho, rad(dd)) + P); ang = km.angles(U.conj().T @ Un_of(-1)); lo = lam0(rho, dd); a_, o_ = kopien(dR)
        offs = [(int(np.argmin([abs(x - l) for l in lo])) - int(o_[2 - p])) % 3 for p, x in enumerate(v)]
    return dict(rho=rho, de=dd, dev=dev(ang), offs=offs, ang=ang)
def solution_table(c, s, dR, label, branch="base"):
    sg = int(np.sign(c["read0"]))
    print(f"  {label}: Kopie-Phasen (Grad) {np.round(c['th'], 4)}, Kopie-Massen {np.round(c['amp'], 5)}, H325-Ablesung der Kopie 0 bezueglich I = {c['read0']:+.4f} Grad -> S8-Vorzeichen {sg:+d}; s (S8) = {s:+d}")
    print("    Variante | x [Grad] | j_e | eF   | j_e=0 | S8-Vorz. ok | Matrix: delta_e(Fit) rho  | max.Abw. Winkel | j-k je Platz e,mu,tau")
    out = {}
    for X in VARS:
        sols = spec_solutions(c, X); out[X] = []
        for x in sols:
            a = analyse(c, X, rad(x)); sok = int(np.sign(wrap(x))) == sg
            ev = matrix_eval(x, s, dR, branch) if abs(a["eF"] - 1) < 1e-6 or a["j"] == 0 or True else None
            out[X].append((x, a["j"], a["eF"], sok, ev))
            es = "kein Fit mit rho=0.9993" if ev is None else f"{ev['de']:9.3f}  {ev['rho']:.4f} | {ev['dev']:.5f} | {ev['offs']}"
            print(f"    {X:8s} | {x:6.1f} | {a['j']}   | {a['eF']:.3f} | {'ja ' if a['j']==0 else 'nein'}   | {'ja  ' if sok else 'nein'}        | {es}")
    return out
# ======================================================================================================= Kopf
print("=" * 110); print("H430 (k660)  Waehlt das Woerterbuch die Z3-Klasse von delta_e? T1-T4 gemaess Vorab_H430.md (ohne Urteil)"); print("=" * 110)
print(f"S8 (aus k659): c>0: (s, sign delta_e) = {S8[+1]};  c<0 (Spiegel): {S8[-1]}")
print(f"Kontrolle Iop = Imat auf den Richtungen: {np.allclose(n56['Rm'] @ u(0.3, e[1]), Imat @ u(0.3, e[1]))}")
# ======================================================================================================= T1
print("\n" + "=" * 110 + "\nT1  Phase im Feld: Operator aus tau und aus g im Kettenzustand (c>0, delta_R = +15 Grad, Lage (N), 1344 Faelle)\n" + "=" * 110)
c0 = build(tN, 15.0)
print(f"Kanonisch (e1,e2,e4): g n_k = n_k+1: {all(np.allclose(c0['g'] @ tN[k], tN[(k+1)%3]) for k in range(3))}; Automorphismus-Defekt g {n17['aut_defect'](c0['g']):.1e}; "
      f"U_k = tau^k U_0: {max(np.abs(np.linalg.matrix_power(PSI @ c0['g'], k) @ c0['U'][0] - c0['U'][k]).max() for k in range(3)):.1e}; Spann invariant (Rest g, tau): {c0['leak']['g']:.1e}, {c0['leak']['tau']:.1e}")
tab0 = solution_table(c0, S8[+1][0], 15.0, "kanonisch c>0")
print("\n  Feine Suche (Schritt 0.05 Grad) nach Spektrum-Loesungen, kanonischer Fall (Minima mit Residuum < 1e-6):")
for X in VARS:
    xs = np.arange(0, 360, 0.05); r = np.array([resid(c0, X, rad(x)) for x in xs]); idxs = [i for i in range(len(xs)) if r[i] < 1e-6]
    print(f"    {X:8s}: {sorted({round(float(xs[i]), 2) for i in idxs})}")
# Ausgewaehlter Operator (Variante g)
sg0 = int(np.sign(c0["read0"])); selg = [(x, j, eF) for (x, j, eF, sok, ev) in tab0["g"] if abs(eF - 1) < 1e-6 and sok]
print(f"\n  g-Operator: Spektrum = Kopie-Massen UND Elektron auf g-fester Richtung F: x in {[(x) for (x, j, eF, sok, ev) in tab0['g'] if abs(eF-1)<1e-6]} Grad (ohne S8); mit S8-Vorzeichen (Ablesung {c0['read0']:+.1f} Grad): {[x for x, j, eF in selg]}")
if selg:
    d = selg[0][0]
    for nm, Xs, sh in (("tau = psi g", "tau", -120.0), ("taub = psibar g", "taub", +120.0)):
        ds = (d + sh) % 360.0
        diff = np.abs(np.eye(16) + (lambda A: (A + A.T) / R2)(n17["rot"](rad(ds)) @ c0["ops"][Xs] if "ops" in c0 else n17["rot"](rad(ds)) @ c0["ops"][Xs]) - (np.eye(16) + (lambda A: (A + A.T) / R2)(n17["rot"](rad(d)) @ c0["g"]))).max()
        print(f"    d = {d:.3f} Grad (g-Form); {nm}: delta* = d {'-' if sh < 0 else '+'} 120 = {ds:.3f} Grad; |C_{Xs}(delta*) - C_g(d)| = {diff:.1e}; d - delta* = {wrap(d - ds):+.1f} Grad")
    print(f"    Zusammenhang mit der Kette: delta_R = 15; d = {d:.3f} = -(delta_R + 120) mod 360: {abs(wrap(d + 15 + 120)) < 1e-9}; delta*(tau) = {(d-120)%360:.3f} = -delta_R + 120 mod 360: {abs(wrap((d-120) + 15 - 120)) < 1e-9}")
# alle 1344 Faelle
sig = Counter(); orb = 0.0; leak = 0.0; rd0 = Counter(); sigsel = Counter(); idc = 0.0
for t in NC:
    c = build(t, 15.0); orb = max(orb, max(np.abs(np.linalg.matrix_power(PSI @ c["g"], k) @ c["U"][0] - c["U"][k]).max() for k in range(3))); leak = max(leak, c["leak"]["g"], c["leak"]["tau"])
    rd0[round(c["read0"], 6)] += 1
    key = []
    for X in ("g", "tau", "taub", "g^-1"):
        key.append((X, tuple((x, analyse(c, X, rad(x))["j"], round(analyse(c, X, rad(x))["eF"], 6)) for x in spec_solutions(c, X))))
    sig[tuple(key)] += 1
    s_ = int(np.sign(c["read0"])); sl = [x for x in spec_solutions(c, "g") if abs(analyse(c, "g", rad(x))["eF"] - 1) < 1e-6 and int(np.sign(wrap(x))) == s_]
    sigsel[tuple(sl)] += 1
    if sl: idc = max(idc, np.abs((np.eye(16) + (lambda A: (A + A.T) / R2)(n17["rot"](rad((sl[0] - 120) % 360)) @ c["ops"]["tau"])) - (np.eye(16) + (lambda A: (A + A.T) / R2)(n17["rot"](rad(sl[0])) @ c["g"]))).max())
print(f"\n  Alle 1344 Faelle: max |tau^k U_0 - U_k| = {orb:.1e}; max Spann-Rest = {leak:.1e}; Ablesung der Kopie 0: {dict(rd0)}")
print(f"  Verschiedene Loesungsmengen (g, tau, taub, g^-1; je (x, j_e, eF)) ueber alle Faelle: {len(sig)}")
for k, v in sig.items(): print(f"    {v} Faelle: " + "; ".join(f"{X}: {[(x, j, ef) for x, j, ef in sl]}" for X, sl in k))
print(f"  Gewaehlte g-Phase d (Spektrum + Elektron auf F + S8-Vorzeichen) ueber alle Faelle: {dict(sigsel)}; max |C_tau(d - 120) - C_g(d)| = {idc:.1e}")
# ======================================================================================================= T2
print("\n" + "=" * 110 + "\nT2  Uebersetzung ins Matrixmodell k525 (T <-> g, D = diag(1,-1,1), S8)\n" + "=" * 110)
D = np.diag([1.0, -1.0, 1.0])
if selg:
    d = selg[0][0]; M6 = C6(c0, "g", rad(d)); Mc = np.array([[M6[2 * j, 2 * k] + 1j * M6[2 * j + 1, 2 * k] for k in range(3)] for j in range(3)])
    print(f"  Komplexe 3x3-Matrix von C_g(d) in der Basis (n_k, I n_k): D Mc D = Cmat(1, d) von k525: {np.allclose(D @ Mc @ D, km.Cmat(1.0, rad(d)))}  (d = {d:.3f} Grad, rho = 1)")
    print(f"  T = D S D^-1 (S: n_k -> n_k+1): {np.allclose(km.T, D @ np.array([[0,0,1],[1,0,0],[0,1,0]], float) @ D)}")
    for (x, j, eF, sok, ev) in tab0["g"]:
        if abs(x - d) < 1e-6:
            print(f"  Matrix delta_e = d = {d:.3f} (S8-Vorzeichen {'ok' if sok else 'nein'}); Fit mit Stoerung P(s={S8[+1][0]:+d}): delta_e = {ev['de']:.4f}, rho = {ev['rho']:.5f}; Klasse "
                  f"{'= Datenklasse (227,36 fuer s=-1, 132,64 fuer s=+1)' if ev['dev'] < 0.01 else 'nicht Datenklasse'} (max.Abw. Winkel {ev['dev']:.5f}); j-k je Platz = {ev['offs']}")
            print(f"    Winkel: s12 {ev['ang']['s12']:.5f}, s23 {ev['ang']['s23']:.5f}, s13 {ev['ang']['s13']:.5f}, |Ue1|^2 {ev['ang']['Ue1']:.5f}")
print("  Zur Einordnung: Datenklassen delta_e = 132,64 (s=+1) bzw. 227,36 (s=-1); j_e = 0 (Elektron auf T-Eigenwert 1) trifft genau diese beiden Klassen (siehe Tabelle j_e=0, Variante g).")
# ======================================================================================================= T3
print("\n" + "=" * 110 + "\nT3  Alternativen (Tabelle oben, kanonischer Fall) und Vertraeglichkeits-Kennzahlen\n" + "=" * 110)
print("  Kennzahlen je Variante (kanonisch c>0): Orbit U_k = X^k U_0 (Rest); X n_k = n_k+1 (Richtungsschritt); X wirkt auf den Richtungen als reelle Verschiebung (ohne Phase)?; Elektron-Eigenwert-Index fuer 'Elektron auf F':")
for X in VARS:
    A = c0["ops"][X]
    orbit = max(np.abs(np.linalg.matrix_power(A, k) @ c0["U"][0] - c0["U"][k]).max() for k in range(3)); orbit_rev = max(np.abs(np.linalg.matrix_power(A, k) @ c0["U"][0] - c0["U"][(-k) % 3]).max() for k in range(3))
    step = [int(np.argmax([abs(float(A @ tN[k] @ tN[m])) + abs(float(A @ tN[k] @ Imat @ tN[m])) for m in range(3)])) for k in range(3)]
    phase = deg(math.atan2(float((Imat @ A @ tN[0]) @ (A @ tN[0] - 0)), 1.0)) if False else None
    fix = int(round(np.sum(np.abs(np.linalg.eigvals(c0["M"][X]) - 1) < 1e-8)))
    jF = analyse(c0, X, rad(0.0)); 
    print(f"    {X:8s}: Orbit-Rest U_k = X^k U_0: {orbit:.2e}; Orbit mit k -> -k: {orbit_rev:.2e}; Ziel von n_0 unter X: n_{step[0]}, n_1 -> n_{step[1]}, n_2 -> n_{step[2]}; dim X-fester Raum auf dem Spann (reell): {fix}; F ist X-Eigenvektor mit Eigenwert-Index "
          f"{int(round((deg(math.atan2((c0['I6'] @ (c0['B'].T @ c0['FB'][:, 0])) @ (c0['M'][X] @ (c0['B'].T @ c0['FB'][:, 0])), (c0['B'].T @ c0['FB'][:, 0]) @ (c0['M'][X] @ (c0['B'].T @ c0['FB'][:, 0])))) % 360) / 120)) % 3}")
print("  Elektron auf anderer Richtung (T <-> g, Elektron auf den g-Eigenmoden b = 1, 2 statt b = 0): Zeilen 'g' der Tabelle mit j_e = 1 bzw. 2, S8-Vorzeichen-Spalte und Datenabweichung dort.")
# ======================================================================================================= T4
print("\n" + "=" * 110 + "\nT4  Spiegel (c, delta) -> (-c, -delta), k -> -k, und B2-Zweig\n" + "=" * 110)
tM = (tN[0], tN[2], tN[1]); cM = build(tM, -15.0)
print(f"  Spiegelzustand: Tripel (n0, n2, n1), delta_R = -15; g' n'_k = n'_k+1: {all(np.allclose(cM['g'] @ tM[k], tM[(k+1)%3]) for k in range(3))}; g' = g^-1: {np.allclose(cM['g'], c0['g'].T)}; U_k = tau'^k U_0: "
      f"{max(np.abs(np.linalg.matrix_power(PSI @ cM['g'], k) @ cM['U'][0] - cM['U'][k]).max() for k in range(3)):.1e}")
tabM = solution_table(cM, S8[-1][0], -15.0, "Spiegel c<0")
sgM = int(np.sign(cM["read0"])); selM = [x for (x, j, eF, sok, ev) in tabM["g"] if abs(eF - 1) < 1e-6 and sok]
print(f"  Spiegel: gewaehlte g-Phase d' (Spektrum + Elektron auf F + S8-Vorzeichen) = {selM} Grad; kanonisch d = {[x for x, j, eF in selg]}; d' = -d mod 360: {bool(selM) and bool(selg) and abs(wrap(selM[0] + selg[0][0])) < 1e-9}")
cs = Counter()
for t in NC:
    c = build((t[0], t[2], t[1]), -15.0); s_ = int(np.sign(c["read0"]))
    cs[(round(c["read0"], 6), tuple(x for x in spec_solutions(c, "g") if abs(analyse(c, "g", rad(x))["eF"] - 1) < 1e-6 and int(np.sign(wrap(x))) == s_))] += 1
print(f"  Spiegel, alle 1344 Faelle (Ablesung, gewaehlte d'): {dict(cs)}")
print("\n  B2-Zweig (s_b = -1, a -> 180 - a): Woerterbuch (Elektron auf F, S8-Vorzeichen) haengt nicht von s_b ab; Matrix-Auswertung bei derselben Phase:")
for lab, cc, s, dR, sel in (("kanonisch c>0", c0, S8[+1][0], 15.0, [x for x, j, eF in selg]), ("Spiegel c<0", cM, S8[-1][0], -15.0, selM)):
    for x in sel:
        evb = matrix_eval(x, s, dR, "base"); ev2 = matrix_eval(x, s, dR, "B2")
        print(f"    {lab}: x = {x:.1f}: Basis delta_e = {evb['de']:.3f}, max.Abw. {evb['dev']:.5f}, j-k {evb['offs']}; B2 delta_e = {ev2['de']:.3f}, max.Abw. {ev2['dev']:.5f}, j-k {ev2['offs']}, sin dCP {ev2['ang']['sd']:+.4f} (Basis {evb['ang']['sd']:+.4f})")
print("\nEnde k660.")
