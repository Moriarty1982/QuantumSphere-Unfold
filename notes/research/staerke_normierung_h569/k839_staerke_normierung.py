"""k839 (Test H569): Folgt die Staerke lam = 2/3 der Strom-Kopplung aus einer Normierungsregel des Bestands (R0-R5)?
Rechenteil T1-T3 gemaess Vorab_H569_Staerke_Normierung.md, OHNE Urteil. Aufruf aus diesem Ordner: python3 k839_staerke_normierung.py > k839_out.txt
Modell: k525_modell.py (relativer Import); Messwerte/sigma wie k478/k729 (JUNO 2026 s12, NuFIT 6.1 s13, k257/H126 s23, d_CP)."""
import math, os, sys, itertools, subprocess
import numpy as np
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "abhaengigkeiten_modellgroessen_k525"))
import k525_modell as km

R2, R3 = math.sqrt(2), math.sqrt(3)
P0 = dict(km.P0); PHI = P0["phi"]
HS = lambda A, B: np.trace(A.conj().T @ B)
nrm = lambda A: math.sqrt(abs(HS(A, A)))
CHK = []
def check(name, ok, info=""): CHK.append((name, bool(ok), info)); print(f"  [{'PASS' if ok else 'FAIL'}] {name} {info}")
def banner(s): print("\n" + "=" * 120 + "\n" + s + "\n" + "=" * 120)

# Messwerte (Wert, sigma): wie k478/k729
MEAS = {"s12": (0.3036, 0.0064), "s13": (0.02248, 0.00056), "s23": (0.470, 0.017)}
DCP_MEAS = (212.0, 26.0, 41.0)   # 212 +26 -41 Grad (k257/H126)
def pulls(A): return {q: (A[q] - MEAS[q][0]) / MEAS[q][1] for q in MEAS}
def dcp_pull(d):
    return (d - DCP_MEAS[0]) / (DCP_MEAS[2] if d < DCP_MEAS[0] else DCP_MEAS[1])

print("k839 / H569 Staerke-Normierung. Messwerte (Wert, sigma): s12 0,3036 / 0,0064 (JUNO 2026); s13 0,02248 / 0,00056 (NuFIT 6.1); s23 0,470 / 0,017 (k257/H126); dCP 212 +26 -41 Grad.")
try:
    mem = subprocess.run(["free", "-g"], capture_output=True, text=True).stdout
except Exception as e:
    mem = f"free nicht verfuegbar: {e}"
print("Speicherpruefung (free -g) vor dem Lauf:\n" + mem)

# --------------------------------------------------------------------- Bausteine
def Eij(i, j): M = np.zeros((3, 3), complex); M[i, j] = 1; return M
def jm(a, b): return 1j * (Eij(a, b) - Eij(b, a))
J01, J12, J02 = jm(0, 1), jm(1, 2), jm(0, 2)
Ja = [J01, J12, J02]
# Kantenstroeme gegenueber Ort k, zyklische Orientierung (a,b) = (k+1,k+2): L_0 = j12, L_1 = i(E20-E02) = -j02, L_2 = j01
Lk = [jm(1, 2), jm(2, 0), jm(0, 1)]
def o_k(d): return np.array([math.cos(d + 2 * math.pi * k / 3) for k in range(3)])
DB = math.pi / 6                                                         # delta_Baum
def dodd(x): return o_k(DB - x) - o_k(DB)
def Pmodel(x, lam, s=1, edge=-1):
    kap = lam * 6 * math.sqrt(2 / 3) * math.sin(x / 2)
    a = math.radians(-P0["a0"]) + edge * x / 2
    return s * kap * (math.cos(a) * km.E1 + math.sin(a) * km.E2)
def Cmat(rho, d): return km.Cmat(rho, d)
def cosang(A, B): return (HS(A, B) / (nrm(A) * nrm(B))).real

# =================================================================== V0
banner("V0  Kontrolle: full_model(lam = 2/3) gegen Register v5.13.0")
F = km.full_model(P0)
REGV = dict(s12=0.304046, s13=0.021797, s23=0.494488, dcp=101.51)
for q, lab in (("s12", "sin2 th12"), ("s13", "sin2 th13"), ("s23", "sin2 th23"), ("dcp", "delta_CP [Grad]")):
    print(f"  {lab:16s}: full_model {F[q]:.6f}  Register {REGV[q]}  Diff {F[q]-REGV[q]:+.2e}")
kap0 = P0["lam"] * 6 * math.sqrt(2 / 3) * math.sin(PHI / 2)
print(f"  kappa = {kap0:.7f} (Register 0,0646253), lam = {P0['lam']}, phi = {PHI}")
check("V0 s12", abs(F["s12"] - REGV["s12"]) < 6e-7); check("V0 s13", abs(F["s13"] - REGV["s13"]) < 6e-7)
check("V0 s23", abs(F["s23"] - REGV["s23"]) < 6e-7); check("V0 dCP", abs(F["dcp"] - REGV["dcp"]) < 6e-3)
check("V0 kappa", abs(kap0 - 0.0646253) < 1e-7, f"({kap0:.8f})")

# =================================================================== T1
banner("T1  Normierungsregeln: P_R = c_R * Sum_k Delta o_k L_k, lam_R = ||P_R||_F / (2 sqrt6 sin(x/2))")
print("  Konventionen: L_k = i(E_ab - E_ba), (a,b,k) zyklisch, ||L_k||_F = sqrt2, Spur(L_j L_k) = 2 delta_jk; Delta o_k = cos(pi/6 - x + 2 pi k/3) - cos(pi/6 + 2 pi k/3) (delta_Baum = pi/6).")
print("  E1, E2 (k525): ||E1||_F = ||E2||_F = 1, orthogonal:", f"{nrm(km.E1):.12f} {nrm(km.E2):.12f} {abs(HS(km.E1,km.E2)):.1e}")
print("  Gram-Matrix der L_k:", np.round(np.array([[HS(a, b).real for b in Lk] for a in Lk]), 12).tolist())
XS = [PHI, 0.1, 0.4]
print(f"  Zuordnung Ort -> Kante/Vorzeichen: Suche ueber alle 3! Permutationen x 2^3 Vorzeichen; Kriterium: Sum_k s_k Delta o_k L_perm(k) = c * P_model(lam=2/3) mit gleichem c fuer x = {XS}")
base = [(j01, "j01") for j01 in []]
Lall = {"L0=j12": Lk[0], "L1=-j02": Lk[1], "L2=j01": Lk[2]}
hits = []
for perm in itertools.permutations(range(3)):
    for sg in itertools.product((1, -1), repeat=3):
        cs, rs = [], []
        for x in XS:
            Q = sum(sg[k] * dodd(x)[k] * Lk[perm[k]] for k in range(3))
            Pm = Pmodel(x, 2 / 3)
            cs.append(cosang(Q, Pm)); rs.append(nrm(Pm) / nrm(Q))
        if all(abs(abs(c) - 1) < 1e-9 for c in cs) and max(rs) - min(rs) < 1e-9 and (cs[0] * np.sign(cs[0]) == cs[0] * np.sign(cs[0])):
            hits.append((perm, sg, cs, rs))
print(f"  Treffer (cos = +-1 fuer alle drei x, gleiches Normverhaeltnis): {len(hits)}")
for perm, sg, cs, rs in hits:
    print(f"    Ort k -> Kante L_{perm}, Vorzeichen s = {sg}; cos = {[round(float(c),12) for c in cs]}; ||P_model||/||Q|| = {rs[0]:.12f}")
check("T1 Zuordnung gefunden (Z01 aus k525 als Strom-Summe darstellbar)", len(hits) > 0)
if hits:
    perm, sg, cs, rs = hits[0]
    sgn0 = int(np.sign(cs[0]))
    # Normalisiere: Q = sgn0 * sum, damit cos=+1
    def Qsum(x, c=1.0): return c * sgn0 * sum(sg[k] * dodd(x)[k] * Lk[perm[k]] for k in range(3))
    print(f"  Gewaehlt: perm = {perm}, s = {sg}, globales Vorzeichen {sgn0:+d}.  (natuerliche zyklische Zuordnung perm = (0,1,2), s = (1,1,1) siehe unten)")
    print("  Modell-P = c * Sum Delta o L:  c(x) = ||P_model||/||Sum|| (Soll 2 sqrt2/3 * ... = sqrt2*(2/3) = {:.12f})".format(R2 * 2 / 3))
    for x in XS:
        Q = Qsum(x); Pm = Pmodel(x, 2 / 3)
        print(f"    x = {x:.7f}: cos = {cosang(Q,Pm):+.14f}, c = {nrm(Pm)/nrm(Q):.14f}, ||P_model - sqrt2 (2/3) Q|| = {nrm(Pm - R2*2/3*Q):.2e}, ||P_model||_F = {nrm(Pm):.10f}, ||Q||_F = {nrm(Q):.10f} (sqrt2 ||Delta o|| = {R2*math.sqrt(6)*math.sin(x/2)*1.0:.10f}), Pm in span(E1,E2): {nrm(Pm - HS(km.E1,Pm).real*km.E1 - HS(km.E2,Pm).real*km.E2):.1e}")
        check(f"T1 Identitaet P_model = sqrt2 (2/3) Sum Delta o L, x = {x}", nrm(Pm - R2 * 2 / 3 * Q) < 1e-12, f"(Rest {nrm(Pm - R2*2/3*Q):.1e})")
    # Projektion der Summe auf die Ebene span(E1,E2) fuer die natuerliche Zuordnung
    x = PHI
    Qn = sum(dodd(x)[k] * Lk[k] for k in range(3))
    Qp = HS(km.E1, Qn).real * km.E1 + HS(km.E2, Qn).real * km.E2
    print(f"  Rein zyklische Zuordnung (L_k zyklisch orientiert, alle Vorzeichen +; verletzt die Ebene span(E1,E2)) bei x = phi: Anteil ausserhalb der Ebene span(E1,E2): {nrm(Qn-Qp)/nrm(Qn):.6f}; cos(Q_nat, P_model) = {cosang(Qn, Pmodel(x,2/3)):+.8f}; cos(proj) = {cosang(Qp, Pmodel(x,2/3)):+.8f}")
    # Schiefheit der Kantenorientierung: Vorzeichen s bezogen auf zyklische L_k
    print(f"  Die Treffer-Zuordnung: Ort 0 -> +j12, Ort 1 -> +j02, Ort 2 -> +j01 (j_ab = i(E_ab - E_ba) mit a < b, also Kante gegenueber Ort k mit Index-Orientierung a<b); in zyklischer Orientierung (a,b,k) zyklisch ist L_1 = i(E20 - E02) = -j02, d.h. Vorzeichen s_1 = -1 relativ zur zyklischen Konvention. Die Treffer sind genau dieses Paar (s, -s) = globales Vorzeichen.")
print("\n  lam_R-Tabelle (exakt: ||P_R||_F = c_R ||Sum Delta o_k L_k||_F = c_R sqrt2 ||Delta o||, ||Delta o|| = sqrt6 sin(x/2) => lam_R = c_R sqrt2 sqrt6 /(2 sqrt6) = c_R/sqrt2):")
RULES = {"R0": R2 * 2 / 3, "R1": R2, "R2": 1.0, "R3": 2.0, "R5": 1 / R2,
         "R2a": 2 / 3, "R3a": 4 / 3, "R5a": 2 / (3 * R2)}
EXACT = {"R0": "2/3", "R1": "1", "R2": "1/sqrt2", "R3": "sqrt2", "R4": "1/sqrt2", "R5": "1/2", "R2a": "sqrt2/3", "R3a": "2 sqrt2/3", "R5a": "1/3"}
lamR = {}
for nm, c in RULES.items():
    vals = []
    for x in XS:
        Q = sum(dodd(x)[k] * Lk[k] for k in range(3)) if False else None
        # direkte numerische Norm mit der Treffer-Zuordnung (Norm ist zuordnungsunabhaengig, L_k orthogonal)
        Qs = sum(dodd(x)[k] * Lk[k] for k in range(3))
        vals.append(c * nrm(Qs) / (2 * R2 * R3 * math.sin(x / 2)))
    lamR[nm] = vals[0]
    print(f"    {nm:4s}: c_R = {c:.8f}, lam_R(x) = {[f'{v:.12f}' for v in vals]}, exakt {EXACT[nm]}")
# R4: Massenverschiebung
print("\n  R4: ||C(delta_Baum - x) - C(delta_Baum)||_F, C = Brannen-Zirkulante 1 + rho/sqrt2 (e^{i d} T + e^{-i d} T^2):")
def R4val(rho, dB, norm=lambda C: 1.0):
    out = []
    for x in XS:
        dC = Cmat(rho, dB - x) / norm(Cmat(rho, dB - x)) - Cmat(rho, dB) / norm(Cmat(rho, dB))
        out.append(nrm(dC) / (2 * R2 * R3 * math.sin(x / 2)))
    return out
print(f"    K = 2/3 => w^2 = 6K-2 = 2, rho = 1 (C(1,d) = 1 + (1/sqrt2)(e^{{id}}T + h.c.), Eigenwerte 1 + sqrt2 cos(d + 2 pi k/3), Spur 3, ||C||_F^2 = 6):")
for dB_name, dB in (("delta_Baum = pi/6 (Neutrino-Baum, Nhat)", DB), ("delta0 = 2pi/3 + pi/12 (geladen, H498)", 2 * math.pi / 3 + math.pi / 12), ("delta0 - phi", 2 * math.pi / 3 + math.pi / 12 - PHI)):
    v = R4val(1.0, dB)
    print(f"     [{dB_name}] lam_R4 = {[f'{t:.12f}' for t in v]}  (1/sqrt2 = {1/R2:.12f})")
lamR["R4"] = R4val(1.0, DB)[0]
v_fit = R4val(0.9993036858, 2 * math.pi / 3 + math.pi / 12 - PHI)
print(f"     C-Normierung (Variante 1) rho = 0,9993036858 (Massenfit H496 additiv, Seed): lam_R4 = {v_fit[0]:.12f}")
print(f"     C-Normierung (Variante 2) auf Spur 3: C(1,d) hat Spur 3 bereits => gleich lam_R4 = {R4val(1.0, DB)[0]:.12f}")
print(f"     C-Normierung (Variante 3) C(1,d)/||C||_F * sqrt3 (Frobenius sqrt3): lam_R4 = {R4val(1.0, DB, lambda C: nrm(C)/R3)[0]:.12f} (= 1/2)")
print(f"     C-Normierung (Variante 4) Brannen-Eigenwerte quadriert (Massenmatrix C^2 mit Spur-3-Normierung 3 C^2/Tr C^2):")
def R4mass(rho, dB):
    out = []
    for x in XS:
        f = lambda d: (lambda C: 3 * (C @ C) / np.trace(C @ C).real)(Cmat(rho, d))
        out.append(nrm(f(dB - x) - f(dB)) / (2 * R2 * R3 * math.sin(x / 2)))
    return out
print(f"        lam = {[f'{t:.10f}' for t in R4mass(1.0, DB)]} (x-abhaengig, keine feste Zahl; kein Bestandskandidat)")
print("     Faktor sqrt2 in lam_R4: ||C(d-x) - C(d)||_F = 2 sqrt3 sin(x/2) rho (exakt), also lam_R4 = rho/sqrt2; die 1/sqrt2 ist der Koeffizient der Brannen-Form C = 1 + (rho/sqrt2)(...).")
# sqrt2 = Brannen-Faktor?
print("\n  Ist der Faktor sqrt2 in R0 (= sqrt2 * 2/3) der Brannen-Faktor?")
ev = np.linalg.eigvalsh(Cmat(1.0, 0.3)); ev2 = np.array([1 + R2 * math.cos(0.3 + 2 * math.pi * k / 3) for k in range(3)])
print(f"    Eigenwerte C(1,0,3) {np.sort(ev)} gegen 1 + sqrt2 cos(.. + 2 pi k/3) {np.sort(ev2)}: max Abw {np.max(abs(np.sort(ev)-np.sort(ev2))):.1e}")
print(f"    Brannen-Gewicht w = sqrt(6K - 2) = {km.weight(2/3):.12f} = sqrt2 bei K = 2/3: {abs(km.weight(2/3)-R2)<1e-14}; C-Koeffizient rho/sqrt2 = w/2 * ... : C = 1 + (w/2)(e^{{id}}T + h.c.)  (w/2 = 1/sqrt2)")
print(f"    ||L_k||_F = sqrt2 und w = sqrt2 haben denselben Zahlwert; als Zahlen identisch, in der Herleitung zwei getrennte Herkunft: (i) Spur(L_k^2) = 2 fuer L_k = i(E_ab - E_ba) (Frobenius-Norm), (ii) w = sqrt(6K-2) bei K = 2/3.")
print(f"    Test: P = sqrt2 c Sum Delta o L entspricht P = c Sum Delta o (sqrt2 L_k), d.h. sqrt2 = ||L_k||_F (Normierung auf Einheitsnorm der Kantenmatrix) => ||P||_F = 2 c ||Delta o|| = c * 2 * sqrt6 sin(x/2).")
print(f"    Bei c = 2/3 : ||P||_F = (2/3)*2*||Delta o||; kappa = 2 lam ||Delta o|| => lam = c.  (R0: lam = 2/3 = c; die 'sqrt2' ist die Einheitsnorm-Normierung von L_k, nicht ein zusaetzlicher Faktor)")
print("  Zusammenfassung lam_R (Vorab-Erwartung in Klammern):")
EXPECT = {"R0": 2/3, "R1": 1, "R2": 1/R2, "R3": R2, "R4": 1/R2, "R5": 0.5, "R2a": 0.471, "R3a": 0.943, "R5a": 1/3}
for nm in ("R0", "R1", "R2", "R3", "R4", "R5", "R2a", "R3a", "R5a"):
    print(f"    {nm:4s} lam_R = {lamR[nm]:.12f}  exakt {EXACT[nm]:10s} (Erwartung {EXPECT[nm]:.4f}); Abstand zu 2/3: {lamR[nm]-2/3:+.2e}")
check("T1 lam_R0 = 2/3", abs(lamR["R0"] - 2 / 3) < 1e-12); check("T1 lam_R1 = 1", abs(lamR["R1"] - 1) < 1e-12)
check("T1 lam_R2 = 1/sqrt2", abs(lamR["R2"] - 1 / R2) < 1e-12); check("T1 lam_R3 = sqrt2", abs(lamR["R3"] - R2) < 1e-12)
check("T1 lam_R4 = 1/sqrt2", abs(lamR["R4"] - 1 / R2) < 1e-12); check("T1 lam_R5 = 1/2", abs(lamR["R5"] - 0.5) < 1e-12)
check("T1 kein R (ausser R0) = 2/3", all(abs(lamR[n] - 2 / 3) > 1e-6 for n in lamR if n != "R0"))

# =================================================================== T2
banner("T2  Volles Modell (Massenfit je lam neu): Winkel und Pulls fuer lam in der Regelmenge")
LAMS = [("1/3 (R5a)", 1 / 3), ("sqrt2/3 (R2a)", R2 / 3), ("1/2 (R5)", 0.5), ("2/3 (R0)", 2 / 3), ("1/sqrt2 (R2,R4)", 1 / R2),
        ("2 sqrt2/3 (R3a)", 2 * R2 / 3), ("1 (R1)", 1.0), ("sqrt2 (R3)", R2)]
def model_at(lam):
    p = dict(P0); p["lam"] = lam
    try:
        A = km.full_model(p); return A
    except Exception as e:
        return None
print(f"  {'lam':18s} {'lam-Wert':>9s} {'kappa':>9s} {'Lage a [Grad]':>13s} | {'s12':>9s} {'s13':>9s} {'s23':>9s} {'dCP':>8s} | {'P(s12)':>7s} {'P(s13)':>7s} {'P(s23)':>7s} {'P(dCP)':>7s}")
T2 = {}
for nm, lam in LAMS:
    A = model_at(lam)
    kap = lam * 6 * math.sqrt(2 / 3) * math.sin(PHI / 2); a = -30 - math.degrees(PHI) / 2
    if A is None:
        print(f"  {nm:18s} {lam:9.6f} {kap:9.6f} {a:13.5f} | Massenfit gescheitert"); T2[nm] = None; continue
    pl = pulls(A); T2[nm] = (lam, A, pl)
    print(f"  {nm:18s} {lam:9.6f} {kap:9.6f} {a:13.5f} | {A['s12']:9.6f} {A['s13']:9.6f} {A['s23']:9.6f} {A['dcp']:8.3f} | {pl['s12']:+7.2f} {pl['s13']:+7.2f} {pl['s23']:+7.2f} {dcp_pull(A['dcp']):+7.2f}")
print("  (Pull = (Modell - Messung)/sigma; dCP-Pull mit 41 bzw. 26 Grad je nach Seite; Lage a = -30 Grad - x/2 ist lam-unabhaengig (Z01); Massenfit je lam neu ueber solve_charged)")
check("T2 alle acht Massenfits erfolgreich", all(v is not None for v in T2.values()))
# Rueckwaerts
print("\n  Rueckwaerts: lam, das s13 trifft, und lam-Intervalle")
def pull_lam(lam, q):
    A = model_at(lam); return None if A is None else (A[q] - MEAS[q][0]) / MEAS[q][1]
def s13_minus(lam): 
    A = model_at(lam); return A["s13"] - MEAS["s13"][0]
grid = np.round(np.arange(0.3, 1.5 + 1e-9, 0.002), 6)
G = {}
for lam in grid:
    A = model_at(float(lam))
    G[float(lam)] = None if A is None else (A["s12"], A["s13"], A["s23"], A["dcp"])
fails = [l for l, v in G.items() if v is None]
print(f"  Scan lam in [0,3; 1,5] Schritt 0,002: {len(grid)} Punkte, Massenfit gescheitert bei {len(fails)} Punkten" + (f" (z. B. {fails[:6]})" if fails else ""))
ok_l = [l for l, v in G.items() if v is not None]
s13v = np.array([G[l][1] for l in ok_l])
roots = []
for i in range(len(ok_l) - 1):
    f0, f1 = s13v[i] - MEAS["s13"][0], s13v[i + 1] - MEAS["s13"][0]
    if f0 * f1 < 0:
        try: roots.append(brentq(s13_minus, ok_l[i], ok_l[i + 1], xtol=1e-12))
        except Exception as e: print("   brentq-Fehler", e)
for r in roots:
    A = model_at(r)
    print(f"  lam(s13 = Messwert 0,02248) = {r:.9f}  (Modell dort: s12 {A['s12']:.6f} ({(A['s12']-MEAS['s12'][0])/MEAS['s12'][1]:+.2f}s), s23 {A['s23']:.6f} ({(A['s23']-MEAS['s23'][0])/MEAS['s23'][1]:+.2f}s), dCP {A['dcp']:.2f}); r/(2/3) = {r/(2/3):.6f}; r - 2/3 = {r-2/3:+.6f}")
print(f"  Wurzeln insgesamt im Scan: {len(roots)}")
def pullfun(q): return lambda lam: pull_lam(lam, q)
def intervals(cond, name):
    flags = [(l, cond(l)) for l in ok_l]
    runs = []; cur = None
    for (l, f) in flags:
        if f and cur is None: cur = [l, l]
        elif f and cur is not None: cur[1] = l
        elif not f and cur is not None: runs.append(cur); cur = None
    if cur is not None: runs.append(cur)
    out = []
    for lo, hi in runs:
        # Raender verfeinern per Bisektion der Bedingung
        def refine(a, b, inside_a):
            for _ in range(50):
                m = 0.5 * (a + b); fm = cond(m)
                if fm == inside_a: a = m
                else: b = m
            return a
        lo_r = lo if lo <= ok_l[0] else refine(lo - 0.002, lo, False) if False else lo
        # praezise: Rand zwischen (lo-0.002, nicht erfuellt) und lo (erfuellt)
        if lo > ok_l[0]:
            a, b = lo - 0.002, lo
            for _ in range(45):
                m = 0.5 * (a + b)
                if cond(m): b = m
                else: a = m
            lo_r = b
        if hi < ok_l[-1]:
            a, b = hi, hi + 0.002
            for _ in range(45):
                m = 0.5 * (a + b)
                if cond(m): a = m
                else: b = m
            hi_r = a
        else: hi_r = hi
        out.append((lo_r, hi_r))
    print(f"  {name}: " + (", ".join(f"[{a:.5f}; {b:.5f}]" for a, b in out) if out else "leer") + (f"   (2/3 = 0,66667 {'darin' if any(a <= 2/3 <= b for a,b in out) else 'nicht darin'})"))
    return out
def pz(l, q):
    A = model_at(l); return None if A is None else abs((A[q] - MEAS[q][0]) / MEAS[q][1])
def cnd(q, n): return lambda l: (lambda v: v is not None and v <= n)(pz(l, q))
def cnd2(n): return lambda l: (lambda a, b: a is not None and b is not None and a <= n and b <= n)(pz(l, "s13"), pz(l, "s12"))
def cnd3(n): return lambda l: all((lambda v: v is not None and v <= n)(pz(l, q)) for q in ("s13", "s12", "s23"))
IV = {}
IV["s13<=1"] = intervals(cnd("s13", 1), "|Pull s13| <= 1")
IV["s13<=2"] = intervals(cnd("s13", 2), "|Pull s13| <= 2")
IV["s12<=1"] = intervals(cnd("s12", 1), "|Pull s12| <= 1")
IV["s12<=2"] = intervals(cnd("s12", 2), "|Pull s12| <= 2")
IV["both1"] = intervals(cnd2(1), "|Pull s13| <= 1 UND |Pull s12| <= 1")
IV["both2"] = intervals(cnd2(2), "|Pull s13| <= 2 UND |Pull s12| <= 2")
IV["all3_2"] = intervals(cnd3(2), "|Pull s13|,|Pull s12|,|Pull s23| <= 2 (s23 zusaetzlich)")
print("  Pull von s23 (kaum von lam abhaengig): " + ", ".join(f"{l:.2f}:{(model_at(l)['s23']-MEAS['s23'][0])/MEAS['s23'][1]:+.2f}" for l in (0.3, 0.5, 2/3, 1.0, 1.5)))
# Bestandsregeln im 2-sigma-Fenster?
print("\n  Bestandsregeln R1-R3 (Fundstelle H255/H258, H264, H293) in allen drei Winkeln innerhalb 2 sigma?")
for nm, lam in (("R1 (lam=1)", 1.0), ("R2 (1/sqrt2)", 1 / R2), ("R3 (sqrt2)", R2)):
    A = model_at(lam); pl = pulls(A)
    print(f"    {nm:14s}: Pulls s12 {pl['s12']:+.2f}, s13 {pl['s13']:+.2f}, s23 {pl['s23']:+.2f}; alle <= 2 sigma: {all(abs(v) <= 2 for v in pl.values())}")

# =================================================================== T3
banner("T3  Drehungsform: X(lam) = ad(C0)^-1 P, X1 = X/x (H498/H499)")
D0 = 2 * math.pi / 3 + math.pi / 12 - PHI
C0 = Cmat(1.0, D0)
print(f"  C0 = C(1, delta0), delta0 = 2pi/3 + pi/12 - phi = {math.degrees(D0):.6f} Grad (fest, wie H498); Eigenwerte {np.linalg.eigvalsh(C0)}")
def solve_X(P, C):
    l, V = np.linalg.eigh(C); Pt = V.conj().T @ P @ V
    Xt = np.zeros((3, 3), complex)
    for m in range(3):
        for n in range(3):
            if m != n: Xt[m, n] = -1j * Pt[m, n] / (l[n] - l[m])
    return V @ Xt @ V.conj().T, np.max(abs(np.diag(Pt)))
# Zerlegung H499: Basis D = diag(1,-1,1); L_k^{H499} = -i eps_k; n = (1,1,1)/sqrt3; B_k = Spur(L_k D P D)/2; b = B x n
Dm = np.diag([1.0, -1.0, 1.0]).astype(complex)
eps = np.zeros((3, 3, 3))
for a_, b_, c_ in ((0, 1, 2), (1, 2, 0), (2, 0, 1)): eps[a_, b_, c_] = 1; eps[a_, c_, b_] = -1
LH = [-1j * eps[k] for k in range(3)]
nhat = np.ones(3) / R3
Ldot = lambda v: sum(v[k] * LH[k] for k in range(3))
acomm = lambda A, B: A @ B + B @ A
def decomp(X, P, C):
    PD = Dm @ P @ Dm; B = np.array([(HS(LH[k], PD) / 2).real for k in range(3)])
    b = np.cross(B, nhat)
    # alpha, beta aus den Luecken (geschlossene Form H499) fuer rho = 1
    d = None
    return B, b
def alpha_beta(delta, rho=1.0):
    l0_ = 1 + R2 * rho * math.cos(delta)
    lp = 1 + rho / R2 * (-math.cos(delta) + R3 * math.sin(delta)); lm = 1 + rho / R2 * (-math.cos(delta) - R3 * math.sin(delta))
    gp_, gm_ = 1 / (lp - l0_), 1 / (lm - l0_)
    return (gp_ - gm_) / 2, (gp_ + gm_) / 2
S_SET = [("1/2", 0.5), ("1/sqrt2", 1 / R2), ("1", 1.0), ("sqrt2", R2), ("3/2", 1.5), ("sqrt3", R3), ("2", 2.0), ("3", 3.0)]
def nearest_S(v):
    return min(S_SET, key=lambda t: abs(v - t[1]))
def run_T3(label, Cfix, xs_small, lamlist):
    print(f"\n  --- Variante {label} ---")
    res = {}
    for x in xs_small:
        print(f"   x = {x:g}:")
        print(f"   {'lam':16s} {'||X1||_F':>12s} {'eig X1 (aufsteigend)':>46s} {'max|eig|':>11s} {'alpha_eff=alpha|b|/x':>21s} {'beta_eff=beta|b|/x':>19s} | naechstes S (||X1||) Abw | naechstes S (max|eig|) Abw")
        for nm, lam in lamlist:
            P = Pmodel(x, lam)
            X, diag = solve_X(P, Cfix)
            X1 = X / x
            herm = np.max(abs(X - X.conj().T)); probe = np.max(abs(1j * (X @ Cfix - Cfix @ X) - P))
            ev = np.linalg.eigvalsh(X1)
            B, b = decomp(X, P, Cfix)
            dl = D0 if Cfix is C0 else math.atan2(0, 1)
            al, be = alpha_beta(DELTA_USED[0])
            Xcf = al * Ldot(b) + be * acomm(Ldot(nhat), Ldot(b))
            cfres = np.max(abs(Dm @ X @ Dm - Xcf))
            n1 = nrm(X1); mx = np.max(abs(ev))
            sn, sm = nearest_S(n1), nearest_S(mx)
            print(f"   {nm:16s} {n1:12.8f} {str(np.round(ev,8).tolist()):>46s} {mx:11.8f} {al*np.linalg.norm(b)/x:21.8f} {be*np.linalg.norm(b)/x:19.8f} | {sn[0]:8s} {n1-sn[1]:+.3e} | {sm[0]:8s} {mx-sm[1]:+.3e}")
            res[(x, nm)] = dict(n1=n1, mx=mx, ev=ev, herm=herm, probe=probe, diag=diag, cfres=cfres, lam=lam, al=al*np.linalg.norm(b)/x, be=be*np.linalg.norm(b)/x)
        # je Einheit lam und lam*, das ein S-Element traefe
    return res
LAM8 = [("1/3", 1 / 3), ("sqrt2/3", R2 / 3), ("1/2", 0.5), ("2/3", 2 / 3), ("1/sqrt2", 1 / R2), ("2sqrt2/3", 2 * R2 / 3), ("1", 1.0), ("sqrt2", R2)]
DELTA_USED = [D0]
RA = run_T3("A: C0 fest bei delta0(phi) (wie H498), P bei x = phi", C0, [PHI], LAM8)
RB = run_T3("A: C0 fest bei delta0(phi) (wie H498), P bei x = 1e-4 (erste Ordnung)", C0, [1e-4], LAM8)
# Variante B: C0 mit delta0(x)
def run_T3_B(xs):
    print(f"\n  --- Variante B: C0(x) mit delta0 = 2pi/3 + pi/12 - x (Limes x -> 0: delta0 = 3 pi/4 exakt) ---")
    res = {}
    for x in xs:
        d0 = 2 * math.pi / 3 + math.pi / 12 - x; Cx = Cmat(1.0, d0); DELTA_USED[0] = d0
        print(f"   x = {x:g} (delta0 = {math.degrees(d0):.6f} Grad):")
        print(f"   {'lam':16s} {'||X1||_F':>12s} {'max|eig X1|':>12s} {'alpha_eff':>12s} {'beta_eff':>12s} | naechstes S (||X1||) Abw | naechstes S (max|eig|) Abw")
        for nm, lam in LAM8:
            P = Pmodel(x, lam); X, diag = solve_X(P, Cx); X1 = X / x
            ev = np.linalg.eigvalsh(X1); B, b = decomp(X, P, Cx); al, be = alpha_beta(d0)
            n1 = nrm(X1); mx = np.max(abs(ev)); sn, sm = nearest_S(n1), nearest_S(mx)
            print(f"   {nm:16s} {n1:12.8f} {mx:12.8f} {al*np.linalg.norm(b)/x:12.8f} {be*np.linalg.norm(b)/x:12.8f} | {sn[0]:8s} {n1-sn[1]:+.3e} | {sm[0]:8s} {mx-sm[1]:+.3e}")
            res[(x, nm)] = dict(n1=n1, mx=mx, probe=np.max(abs(1j*(X@Cx-Cx@X)-P)), herm=np.max(abs(X-X.conj().T)), diag=diag, lam=lam)
    DELTA_USED[0] = D0
    return res
RC = run_T3_B([1e-4, 1e-6])
DELTA_USED[0] = D0
# je Einheit lam (aus Variante A, x = 1e-4) und lam*, das ein S-Element traefe
print("\n  Je Einheit lam (Variante A, x = 1e-4, X1 linear in lam) und lam*(s) = s / (Wert je lam):")
P1u = Pmodel(1e-4, 1.0); X1u, _ = solve_X(P1u, C0); X1u = X1u / 1e-4
n_u = nrm(X1u); m_u = np.max(abs(np.linalg.eigvalsh(X1u)))
print(f"   ||X1|| / lam = {n_u:.10f};  max|eig X1| / lam = {m_u:.10f}  (lam-Linearitaet: Abw. von lam=2/3 gegen (2/3)*Einheit: {abs(RB[(1e-4,'2/3')]['n1']-2/3*n_u):.1e})")
print(f"   {'S-Element s':>12s} {'lam*(||X1||)':>14s} {'lam*(max|eig|)':>16s}  (Abstand zu den acht lam der Menge: ||X1||, max|eig|)")
LAMVALS = [v for _, v in LAM8]
for sn_, sv in S_SET:
    l1, l2 = sv / n_u, sv / m_u
    d1 = min(abs(l1 - v) for v in LAMVALS); d2 = min(abs(l2 - v) for v in LAMVALS)
    print(f"   {sn_:>12s} {l1:14.8f} {l2:16.8f}  ({d1:.2e}, {d2:.2e})")
print("   lam = 2/3 selbst liefert ||X1|| = {:.8f}, max|eig| = {:.8f}.".format(2 / 3 * n_u, 2 / 3 * m_u))
# Exakter Limes x -> 0: P1 = lim P/x = lam * sqrt6 * (cos a0 E1 + sin a0 E2), a0 = -30 Grad (Z01); X1 = ad(C0)^-1 P1
def P1lim(lam): return lam * R2 * R3 * (math.cos(math.radians(-30)) * km.E1 + math.sin(math.radians(-30)) * km.E2)
print("\n  Exakter Limes x -> 0 (P1 = lim P/x, a = -30 Grad; keine Endlichkeitskorrektur):")
print(f"   {'lam':10s} | {'Var A (C0 bei delta0(phi)): ||X1||':>34s} {'max|eig|':>10s} | {'Var B (C0 bei 3pi/4): ||X1||':>28s} {'max|eig|':>10s} | B: Abw max|eig| zu 2*lam  | naechstes S (A: ||X1||, max|eig|; B: ||X1||, max|eig|) mit Abw")
LIM = {}
C3p4 = Cmat(1.0, 3 * math.pi / 4)
for nm, lam in LAM8:
    XA, _ = solve_X(P1lim(lam), C0); XB, _ = solve_X(P1lim(lam), C3p4)
    evA = np.linalg.eigvalsh(XA); evB = np.linalg.eigvalsh(XB)
    vals = dict(A_n=nrm(XA), A_m=np.max(abs(evA)), B_n=nrm(XB), B_m=np.max(abs(evB)))
    LIM[nm] = vals
    sn = [nearest_S(vals[k]) for k in ("A_n", "A_m", "B_n", "B_m")]
    print(f"   {nm:10s} | {vals['A_n']:34.12f} {vals['A_m']:10.8f} | {vals['B_n']:28.12f} {vals['B_m']:10.8f} | {vals['B_m']-2*lam:+.2e} | " + "; ".join(f"{t[0]} {vals[k]-t[1]:+.1e}" for t, k in zip(sn, ("A_n", "A_m", "B_n", "B_m"))))
print("   Variante B, Limes: ||X1||_F = 2 sqrt2 lam, max|eig X1| = 2 lam (numerisch bestaetigt oben; exakt in k839b); Variante A: lineare lam-Skalierung ohne Wert in S bei den acht lam (siehe Tabelle).")
print("  Treffer-Tabelle EXAKTER LIMES (|Abw| < 1e-6 gegen S):")
nh_lim = 0
for nm, lam in LAM8:
    for vk, vl in (("A_n", "A: ||X1||"), ("A_m", "A: max|eig|"), ("B_n", "B: ||X1||"), ("B_m", "B: max|eig|")):
        v = LIM[nm][vk]; sS = nearest_S(v)
        if abs(v - sS[1]) < 1e-6:
            nh_lim += 1; print(f"   TREFFER (Limes): lam = {nm}, {vl} = {v:.12f} = {sS[0]} (Abw {v-sS[1]:+.2e})")
print(f"   Anzahl Treffer im exakten Limes: {nh_lim}")
check("T3 Limes Variante B: max|eig X1| = 2 lam fuer alle acht lam", all(abs(LIM[n]['B_m'] - 2 * l) < 1e-12 for n, l in LAM8))
check("T3 Limes Variante B: ||X1|| = 2 sqrt2 lam fuer alle acht lam", all(abs(LIM[n]['B_n'] - 2 * R2 * l) < 1e-12 for n, l in LAM8))
# Treffer: |Abw| < 1e-6 im Limes x -> 0
print("\n  Treffer-Tabelle (|Abw| < 1e-6 gegen S bei ENDLICHEM x, Variante A x = 1e-4, Variante B x = 1e-6 (O(x)-Reste verdecken Treffer; massgeblich ist der exakte Limes oben)):")
nh = 0
for nm, lam in LAM8:
    for lab, R_, key in (("A x=1e-4", RB, (1e-4, nm)), ("B x=1e-6", RC, (1e-6, nm))):
        r = R_[key]
        for qn, qv in (("||X1||", r["n1"]), ("max|eig|", r["mx"])):
            s = nearest_S(qv)
            if abs(qv - s[1]) < 1e-6:
                nh += 1; print(f"   TREFFER: lam = {nm}, {lab}, {qn} = {qv:.10f} = {s[0]} (Abw {qv-s[1]:+.2e})")
print(f"   Anzahl Treffer: {nh}")
# Kontrollen
allr = list(RA.values()) + list(RB.values()) + list(RC.values())
check("T3 X hermitesch (alle)", max(r["herm"] for r in allr) < 1e-12, f"(max {max(r['herm'] for r in allr):.1e})")
check("T3 Probe ||i[X,C0] - P|| (alle)", max(r["probe"] for r in allr) < 1e-12, f"(max {max(r['probe'] for r in allr):.1e})")
check("T3 P senkrecht zum Kommutanten (Diagonale in Eigenbasis)", max(r["diag"] for r in allr) < 1e-12, f"(max {max(r['diag'] for r in allr):.1e})")
check("T3 Zerlegung H499 X = alpha b.L + beta {n.L,b.L} reproduziert X (Variante A)", max(r["cfres"] for r in list(RA.values()) + list(RB.values())) < 1e-10, f"(max {max(r['cfres'] for r in list(RA.values())+list(RB.values())):.1e})")
print("  Kontrolle H498: ||X||_HS bei lam = 2/3, x = phi: {:.8f} (H498: 0.08687099); ||X||^2 = {:.6e} (H495: 7,5466e-3)".format(RA[(PHI, '2/3')]['n1'] * PHI, (RA[(PHI, '2/3')]['n1'] * PHI) ** 2))
check("T3 Kontrolle ||X|| = 0,08687099 (H498)", abs(RA[(PHI, '2/3')]['n1'] * PHI - 0.08687099) < 2e-8)

banner("PASS/FAIL-Liste")
for n, ok, info in CHK: print(f"  [{'PASS' if ok else 'FAIL'}] {n} {info}")
print(f"\nGesamt: {sum(1 for _,o,_ in CHK if o)} PASS, {sum(1 for _,o,_ in CHK if not o)} FAIL.  Ende k839 (kein Urteil).")
