"""k644 (Test H416): Selbststabilisierung des Seeds. Teil A: Linearisierung der Bestandsdynamik F0 (Fluss von c G bzw. D_theta + c G).
Teil B: Funktionale F1 (Abschluss-Defekt), F2 (Energie aus S6), F3 (Strom-Defekt aus S10) auf den diskreten Alternativen Z2, S4, S11-Zweig, B2.
Vorab-Notiz: Vorab_H416.md (festgeschrieben, vor der Rechnung). Aufruf aus diesem Ordner: python3 k644_test_h416.py > k644_out.txt
Bausteine unveraendert uebernommen (Kopie, weil die Quellen Skripte mit Ausgabe sind):
  Sedenionen-Produkt, L8, R8, G = -L8/2 - R8, C, S(t) = exp(tG), u(th, q)      aus k515_test_h298.py / k614_test_h386.py / k552_test_h325.py
  Felder U_k = u(2 pi k/3 - delta, n_k), Stroeme Y_ab = 1/2 [U_a, U_b], Lagen (N) 1344 / (G) 336   aus k510_test_h293.py, k515 (H298 T5: Abschluss)
  Darstellungen (eps, k) je Sektor, Im-Positivitaet, 18 von 36                                    aus k641_test_h413.py (K1-a)
Rechenwerkzeuge: Python (numpy, scipy), Gegenprobe Wolfram Language (k644b_gegenprobe.wl).
"""
import itertools
import math
import numpy as np
from scipy.linalg import expm

TOL = 1e-12
rng = np.random.default_rng(644)
N = 16
P = math.pi
X_LEP = 0.0395773407            # phi = Z3 (k368, k641)
BETA = 0.5494056                # beta_sym (k570, k587)
MM = 2 * BETA / (1 + BETA ** 2)  # m_M (H324, H343, H345)


# ------------------------------------------------------------------ Bestandsbausteine
def conj(x):
    y = -x.copy(); y[0] = x[0]; return y


def mul_rek(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])


E = np.eye(N)
TT = np.array([[mul_rek(E[i], E[j]) for j in range(N)] for i in range(N)])


def mul(x, y): return np.tensordot(x, TT, 1).T @ y
def Lm(x): return np.tensordot(x, TT, 1).T               # L(x) y = x y
def Rm(x): return np.einsum('ijk,j->ki', TT, x)          # R(x) y = y x


for _ in range(10):
    _x, _y = rng.normal(size=16), rng.normal(size=16); assert np.allclose(mul(_x, _y), mul_rek(_x, _y))
E8 = E[8]
L8, R8 = Lm(E8), Rm(E8)
G = -0.5 * L8 - R8
C = np.diag([1.0] * 8 + [-1.0] * 8)
KER = [0, 8]; DIR = [i for i in range(N) if i not in KER]
nrm = np.linalg.norm


def S(t): return expm(t * G)


def u(th, q): return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])


def unit(v): return v / np.linalg.norm(v)


EDGES = [(0, 1), (1, 2), (0, 2)]


def fields(delta, trip): return [u(2 * P * k / 3 - delta, trip[k]) for k in range(3)]


def currents(U): return [0.5 * (mul(U[a], U[b]) - mul(U[b], U[a])) for (a, b) in EDGES]


def idx(v): k = int(np.argmax(np.abs(v))); return k, int(np.sign(v[k]))


LINES = sorted({tuple(sorted((a, b, idx(mul(E[a], E[b]))[0]))) for a in range(1, 8) for b in range(1, 8) if a != b})
NONCOL = [t for t in itertools.combinations(range(1, 8), 3) if t not in LINES]


def cases(trips):
    for t in trips:
        for perm in itertools.permutations(t):
            for sg in itertools.product((1, -1), repeat=3):
                yield tuple(s * E[i] for s, i in zip(sg, perm))


CASES_N = list(cases(NONCOL)); CASES_G = list(cases(LINES))
k12, s12 = idx(mul(E[1], E[2]))
CANON_N = (E[1], E[2], E[4]); CANON_G = (E[1], E[2], s12 * E[k12])


def p(*a): print(*a)


def sub(vs):
    Uu, Sv, _ = np.linalg.svd(np.array(vs).T, full_matrices=False); return Uu[:, Sv > 1e-9]


# ------------------------------------------------------------------ Funktionale
def F1_defect(vs):
    """F1 (Abschluss-Defekt): Summe der quadrierten Normen der Anteile der Produkte q_i q_j (q_i Orthonormalbasis der Spanne), die aus der Spanne herausfallen.
    Lambda = (rho + sigma) R_C^dagger R_C mit rho + sigma = 1 (Vorab: nur positiver Faktor). Zweiter Wert (Randnotiz): max-Norm wie H298 closure_rest."""
    Q = sub(vs)
    pr = np.einsum('ai,bj,abk->ijk', Q, Q, TT).reshape(-1, N)   # q_i q_j
    res = pr - (pr @ Q) @ Q.T
    return float(np.sum(res ** 2)), float(np.max(np.linalg.norm(res, axis=1)))


def system_vectors(delta, trip, kern=True):
    U = fields(delta, trip); Y = currents(U)
    return ([E[0], E8] if kern else []) + U + Y


Hm = R8 @ G                                               # H = i G mit i = R(e8) (H325/k552 Teil B: G = -I H, I = R(e8), H >= 0)


def F2_energy(psi):
    psi = psi / np.linalg.norm(psi); return float(psi @ Hm @ psi)


def z_of(psi):
    """Port-Groesse z = <psi, C psi>/|psi|^2 (C Zeitumkehr, k614 A2, H343: z ungerade unter C, a^2 - b^2 ueber a^2 + b^2)."""
    psi = psi / np.linalg.norm(psi); return float(psi @ C @ psi)


def F3_defect(z, m):
    """F3 (Strom-Defekt aus S10): D = |<c z>_nach - c z_vor|^2 mit Gewichten (1 +- m z)/2, z' = (z +- m)/(1 +- m z) (H359, H324); c = 1."""
    w = [(1 + m * z) / 2, (1 - m * z) / 2]; zn = [(z + m) / (1 + m * z), (z - m) / (1 - m * z)]
    return float((w[0] * zn[0] + w[1] * zn[1] - z) ** 2)


MS = (BETA, MM, math.tanh(3 * math.atanh(MM)))            # H356/H359 D, H324/H343/H345, Kern (H345)


def F3_all(zs): return max(F3_defect(z, m) for z in zs for m in MS)


def stats(v):
    v = np.asarray(v, float); return float(v.mean()), float(v.min()), float(v.max())


def outcome(data, other):
    """Daten-Wahl A = data, Alternative B = other (Mittel). Kleiner = stabiler. Gleichstand: relativ 1e-12; beide unter 1e-12 (Skala 1) zaehlt als Null."""
    a, b = data[0], other[0]
    if max(abs(a), abs(b)) < TOL: return "entscheidet nicht (Gleichstand, beide 0)"
    if abs(a - b) <= TOL * max(abs(a), abs(b)): return "entscheidet nicht (Gleichstand)"
    return "waehlt Daten" if a < b else "waehlt gegen Daten"


TABLE = {}


def cell(entry, fn, dlab, olab, d, o, how, src):
    out = outcome(stats(d), stats(o))
    TABLE[(entry, fn)] = out
    sd, so = stats(d), stats(o)
    pad = ' ' * (len(entry) + len(fn) + 5)
    p(f"  [{entry} x {fn}] Daten ({dlab}): Mittel {sd[0]:.12g}, Min {sd[1]:.12g}, Max {sd[2]:.12g} (n = {len(d)})")
    p(f"  {pad} Alternative ({olab}): Mittel {so[0]:.12g}, Min {so[1]:.12g}, Max {so[2]:.12g} (n = {len(o)})")
    p(f"  {pad} Ausgang: {out}")
    p(f"  {pad} Konstruktion: {how}; Fundstelle: {src}")


p("=" * 118)
p("H416 (k644)  Selbststabilisierung des Seeds.  Teil A (Linearisierung F0), Teil B (Funktionale F1-F3 x Eintraege)")
p("=" * 118)
_autC = max(abs(np.einsum('ai,bj,abk->ijk', C, C, TT) - np.einsum('kc,ijc->ijk', C, TT)).max() for _ in [0])
p(f"Kontrollen: G antisymmetrisch {nrm(G + G.T):.1e}; [L8, R8] = 0 {nrm(L8 @ R8 - R8 @ L8):.1e}; C Automorphismus (Strukturkonstanten) {_autC:.1e}; "
  f"H = R8 G symmetrisch {nrm(Hm - Hm.T):.1e}; Spektrum H: Kern {np.round(np.linalg.eigvalsh(Hm[np.ix_(KER, KER)]), 10)}, "
  f"Richtungen {sorted(set(np.round(np.linalg.eigvalsh(Hm[np.ix_(DIR, DIR)]), 10)))}, Kopplung Kern-Richtungen {nrm(Hm[np.ix_(KER, DIR)]):.1e}")
p(f"Lagen: {len(LINES)} Geraden -> (G) {len(CASES_G)} Faelle; {len(NONCOL)} Tripel ohne Gerade -> (N) {len(CASES_N)} Faelle; e1 e2 = {'+' if s12 > 0 else '-'}e{k12}")

# =================================================================== TEIL A
p("\n" + "=" * 118)
p("TEIL A (nicht blind): Linearisierung von F0 am Seed-Zustand")
p("=" * 118)
ev = np.linalg.eigvals(G)
p("A1  Eigenwerte von G (16 x 16), Imaginaerteile sortiert: " + ", ".join(f"{z.imag:+.6f}" for z in sorted(ev, key=lambda z: z.imag)))
p(f"    max |Re| = {np.max(abs(ev.real)):.2e}; Vielfachheiten der Betraege der Imaginaerteile: "
  + str({round(float(k), 6): int(np.sum(abs(abs(ev.imag) - k) < 1e-9)) for k in sorted(set(np.round(abs(ev.imag), 6)))}))
for c in (1.0, -1.0, 0.37):
    e = np.linalg.eigvals(c * G)
    p(f"    Eigenwerte von {c:+.2f} G: max |Re| = {np.max(abs(e.real)):.2e}, Betraege der Imaginaerteile {sorted(set(np.round(abs(e.imag), 6)))}")
D0 = lambda pv: sum(pv[i - 1] * Lm(E[i]) for i in range(1, 8))      # Symbol von D_0 zum reellen Impuls p (nur x1..x7; der e0-Anteil ist die Entwicklungsvariable)
Dth = lambda th, pv: S(th) @ D0(pv) @ S(-th)                         # D_theta = S(theta) D_0 S(-theta) (H327)
pv = rng.normal(size=7)
best = None
for c_ in (1.0, -1.0, 0.5, -0.5, 1.5, -1.5, 2.0, -2.0):
    r = max(nrm(S(0.7) @ Lm(E[i]) @ S(-0.7) - (math.cos(c_ * 0.7) * Lm(E[i]) + math.sin(c_ * 0.7) * Lm(E[8 + i]))) for i in range(1, 8))
    if best is None or r < best[0]: best = (r, c_)
p(f"A2  D_theta = S(theta) D_0 S(-theta) (H327); Kontrolle: S(t) L(e_i) S(-t) = L(cos(c t) e_i + sin(c t) e_(8+i)) beste Wahl c = {best[1]}: Rest {best[0]:.1e}")
for th in (0.0, 0.3, P / 12, 1.1):
    for c in (1.0, -1.0):
        M = Dth(th, pv) + c * G
        e = np.linalg.eigvals(M)
        ims = sorted(set(np.round(e.imag, 5)))
        p(f"    theta = {th:.4f}, c = {c:+.0f}: M = D_theta(p) + cG: Rest M + M^T {nrm(M + M.T):.1e}; max |Re| {np.max(abs(e.real)):.2e}; Eigenwerte (Imaginaerteil, gerundet, eindeutig; {len(ims)} Werte) {ims[:8]}{' ...' if len(ims) > 8 else ''}")
M0 = D0(pv) + G
p(f"    Spektrum theta-unabhaengig (S G S^-1 = G, S D_0 S^-1 = D_theta): max Abweichung der sortierten Imaginaerteile theta = 0 gegen 0,3, c = +1: "
  f"{np.max(abs(np.sort(np.linalg.eigvals(M0).imag) - np.sort(np.linalg.eigvals(Dth(0.3, pv) + G).imag))):.1e}")
dI = P / 12
SEED_A = {}
for lab, trip in (("(N)", CANON_N), ("(G)", CANON_G)):
    U = fields(dI, trip)
    psi0 = unit(np.cos(P / 4) * E[0] + np.sin(P / 4) * E8 + U[0] + U[1] + U[2])
    for c in (1.0, -1.0):
        M = D0(pv) + c * G; t = 0.9
        flow = lambda x: expm(t * M) @ x
        h = 1e-6; Jn = np.array([(flow(psi0 + h * E[i]) - flow(psi0 - h * E[i])) / (2 * h) for i in range(N)]).T
        mu = np.linalg.eigvals(Jn)
        lam = np.log(mu.astype(complex)) / t
        p(f"    Seed-Zustand {lab} (Kern 45 Grad + U_k bei pi/12, normiert), c = {c:+.0f}, p fest: numerische Jacobi-Matrix des Flusses (t = {t}); max ||mu| - 1| = {np.max(abs(abs(mu) - 1)):.1e}; "
          f"max |Re(lambda)| = {np.max(abs(lam.real)):.1e}; Jacobi gegen exp(tM): {nrm(Jn - expm(t * M)):.1e}; |M psi0| = {nrm(M @ psi0):.3f} (Orbit, kein Fixpunkt)")
p("    Befund: M ist reell antisymmetrisch (D_theta(p) und G je), die Linearisierung eines linearen Flusses ist M selbst; alle Eigenwerte rein imaginaer: neutral stabil, kein Attraktor.")

# =================================================================== TEIL B
p("\n" + "=" * 118)
p("TEIL B: Funktionale x Eintraege.  Regel: Kleiner = stabiler; Vergleich der Mittel; Gleichstand relativ 1e-12 (beide < 1e-12 = Null).")
p("=" * 118)
p("Hilfsbefund: C ist ein Automorphismus (Cayley-Dickson (a,b) -> (a,-b)), C G C = -G, C R8 C = -R8, damit C H C = H (H = R8 G); S10-Defekt gerade in z -> -z.")
p(f"  Kontrolle C H C - H: {nrm(C @ Hm @ C - Hm):.1e}; C R8 C + R8: {nrm(C @ R8 @ C + R8):.1e}; C G C + G: {nrm(C @ G @ C + G):.1e}")

# ------------------------------------------------------------------ Z2
p("\n--- Z2: Kern bei 45 Grad (Daten) gegen 0 Grad ---")
p("Konstruktion (primaer, nach H387/H392 Kernblock D4): Zustand = der Kern allein; F1 auf der komplexen Geraden span{e0, e8} (Kern-Spanne), F2 und F3 auf dem Strahl z(a) = cos a e0 + sin a e8.")
zr = lambda a: np.cos(math.radians(a)) * E[0] + np.sin(math.radians(a)) * E8
f1K = F1_defect([E[0], E8])[0]
cell("Z2", "F1", "45 Grad", "0 Grad", [f1K], [f1K],
     "Spanne {e0, e8} unabhaengig vom Winkel (auf dem Kern ist F1 die Identitaet, H387 B1)", "k614 Teil B1, k620; H387 B1")
cell("Z2", "F2", "45 Grad", "0 Grad", [F2_energy(zr(45))], [F2_energy(zr(0))], "E = <z, H z> mit H = R8 G (3/2 auf dem Kern), normiert", "k552 Teil B (H = 3/2 auf Kern); H343/H404 (S6)")
cell("Z2", "F3", "45 Grad", "0 Grad", [F3_all([z_of(zr(45))])], [F3_all([z_of(zr(0))])],
     f"z = <z,Cz> = cos 2a (a = 45: {z_of(zr(45)):+.3f}; a = 0: {z_of(zr(0)):+.3f}); D mit Gewichten (1 +- m z)/2, max ueber m in (beta_sym, m_M, Kern-Staerke)", "k614 A2 (Kern-Strahl, <C>); H359 (Gewichte); H415 K3")
p("  Randrechnung (b), NICHT Kriterium: Z2 gekoppelt an den Fluss S(theta) (Kernwinkel = -3 delta, k552 Teil A): 45 Grad <-> delta = pi/12 (Im-Baum), 0 Grad <-> delta = 0; Spanne {Kern, U_k, Y_ab}:")
for lab, trip in (("(N)", CANON_N), ("(G)", CANON_G)):
    f45, f0 = F1_defect(system_vectors(P / 12, trip)), F1_defect(system_vectors(0.0, trip))
    p(f"     {lab}: F1(delta = pi/12) = {f45[0]:.6g} (max-Norm {f45[1]:.4g}); F1(delta = 0) = {f0[0]:.6g} (max-Norm {f0[1]:.4g})")
p("     Die Vorab-Notiz legt nicht fest, ob die Z2-Alternative nur den Kern oder den gekoppelten Zustand meint; die Randrechnung geht nicht in die Tabelle ein.")

# ------------------------------------------------------------------ S4
p("\n--- S4: (N) 1344 Konfigurationen (Daten) gegen (G) 336 ---")
p("Konstruktion: je Konfiguration (Tripel, Reihenfolge, Vorzeichen) Felder U_k = u(2 pi k/3 - delta, n_k) bei delta = pi/12 (Im-Baum, S3), Stroeme Y_ab = 1/2 [U_a, U_b]; Kern als Gerade span{e0, e8} in der Spanne; Seed-Zustand Psi = (Kern 45 Grad + U0 + U1 + U2) normiert (wie Teil A).")
f1N = [F1_defect(system_vectors(dI, t)) for t in CASES_N]; f1G = [F1_defect(system_vectors(dI, t)) for t in CASES_G]
cell("S4", "F1", "(N)", "(G)", [x[0] for x in f1N], [x[0] for x in f1G], "Summe der Rest-Normen^2 der Produkte der Spanne {e0, e8, U_k, Y_ab} (dim 8), Mittel ueber die Konfigurationen der Klasse",
     "H298 T5 (Abschluss, closure_rest), H293 (Lage, 1344/336)")
p(f"  Nebenwert max-Norm (wie H298 closure_rest; Mittel, Min, Max): (N) {stats([x[1] for x in f1N])}, (G) {stats([x[1] for x in f1G])}")
p(f"  Zusatz: Anzahl Konfigurationen (N) mit F1 = 0: {sum(1 for x in f1N if x[0] < 1e-12)}; (G) mit F1 = 0: {sum(1 for x in f1G if x[0] < 1e-12)}")


def psi_seed(trip, delta=dI):
    U = fields(delta, trip); return np.cos(P / 4) * E[0] + np.sin(P / 4) * E8 + U[0] + U[1] + U[2]


e2N = [F2_energy(psi_seed(t)) for t in CASES_N]; e2G = [F2_energy(psi_seed(t)) for t in CASES_G]
cell("S4", "F2", "(N)", "(G)", e2N, e2G, "E = <Psi, H Psi> mit H = R8 G fuer Psi = (Kern 45 Grad + U0 + U1 + U2) normiert", "k552 Teil B (H = 1/2 auf allen Richtungen, 3/2 auf dem Kern)")
zsN = [[z_of(U) for U in fields(dI, t)] + [z_of(psi_seed(t))] for t in CASES_N]; zsG = [[z_of(U) for U in fields(dI, t)] + [z_of(psi_seed(t))] for t in CASES_G]
f3N = [F3_all(z) for z in zsN]; f3G = [F3_all(z) for z in zsG]
cell("S4", "F3", "(N)", "(G)", f3N, f3G, "z jedes Feldes U_k und des Seed-Zustands = <psi, C psi>; D mit Gewichten (1 +- m z)/2, max ueber z und m in (beta_sym, m_M, Kern-Staerke)",
     "H359 (Gewichte), k614 A2 (z = <C>); H415 K3 (Drift 0 unter S10)")
p(f"  Kontrolle: z-Listen in (N) und (G) gleich: groesster Unterschied der sortierten z-Listen (erste 50 Konfigurationen (N) gegen erste 50 (G)) "
  f"{max(np.max(abs(np.sort(np.array(a)) - np.sort(np.array(b)))) for a, b in zip(zsN[:50], zsG[:50])):.1e}")

# ------------------------------------------------------------------ S11-Zweig
p("\n--- S11-Zweig: 18 Darstellungen mit eps_Re = eps_Im (Daten: sigma_Re = sigma_Im) gegen 18 mit eps_Re != eps_Im ---")
reps = [(e, k) for e in (+1, -1) for k in range(3)]


def fund(d):
    d = d % (2 * P / 3)
    return 2 * P / 3 - d if d > P / 3 else d


def brannen(d, K=2.0 / 3.0):
    a = math.sqrt(6 * K - 2); return np.array([1 + a * math.cos(d + 2 * P * k / 3) for k in range(3)])


def rep_x(Tt, e, k, phi): return e * Tt + 2 * P * k / 3 + phi


def re_is_data(x, phi): return abs(fund(x) - (P / 6 - abs(phi))) < 1e-9


phis = [X_LEP, -X_LEP]
pairs = list(itertools.product(reps, reps))
cacheF1 = {}


def F1_class_mean(x, cases_, tag):
    key = (round(x, 10), tag)
    if key not in cacheF1: cacheF1[key] = float(np.mean([F1_defect(system_vectors(x, t))[0] for t in cases_]))
    return cacheF1[key]


def value(fn, xR, xI, cases_, tag):
    if fn == "F1": return F1_class_mean(xR, cases_, tag) + F1_class_mean(xI, cases_, tag)
    if fn == "F2":
        return sum(F2_energy(np.cos(-3 * x) * E[0] + np.sin(-3 * x) * E8 + sum(fields(x, cases_[0]))) for x in (xR, xI))
    zs = [z_of(U) for x in (xR, xI) for U in fields(x, cases_[0])]
    return F3_all(zs)


rows = {"F1": ([], []), "F2": ([], []), "F3": ([], [])}
nsel = 0; nadm_none = 0
for (eR, kR), (eI, kI) in pairs:
    adm = [ph for ph in phis if np.min(brannen(rep_x(P / 12, eI, kI, ph))) >= -1e-12]
    if not adm: nadm_none += 1; continue
    data = all(re_is_data(rep_x(P / 6, eR, kR, ph), ph) for ph in adm); nsel += data
    assert data == (eR == eI)
    for fn in rows:
        v = float(np.mean([value(fn, rep_x(P / 6, eR, kR, ph), rep_x(P / 12, eI, kI, ph), CASES_N, "N") for ph in adm]))
        rows[fn][0 if eR == eI else 1].append(v)
p(f"Kontrolle k641 K1-a: Darstellungswahlen mit Re-Datenzweig bei Im-Positivitaet: {nsel} von {len(pairs)} (erwartet 18); Darstellungen ohne zulaessiges phi: {nadm_none}")
p("Konstruktion: je Darstellung (eps, k)_Re, (eps, k)_Im und phi = +-0,0395773 (nur die mit Im-Positivitaet zulaessigen, gemittelt) Brannen-Koordinaten x_S = eps T_S + 2 pi k/3 + phi (T_Re = pi/6, T_Im = pi/12, k641 K1-a);")
p("   Sektor-Zustand = Felder U_k = u(2 pi k/3 - x_S, n_k) (Lage (N), H293-Feldbild), Wert = Summe ueber beide Sektoren; F1: Klassenmittel der 1344 (N)-Konfigurationen; F2, F3: Konfiguration e1, e2, e4 (F2 mit Kern bei -3 x_S, k552 Teil A).")
for fn, src in (("F1", "H298 T5; k641 K1-a"), ("F2", "k552 Teil B; k641 K1-a"), ("F3", "H359; k641 K1-a")):
    cell("S11-Zweig", fn, "eps_Re = eps_Im, 18", "eps_Re != eps_Im, 18", rows[fn][0], rows[fn][1], "wie oben", src)
f1G_rows = ([], [])
for (eR, kR), (eI, kI) in pairs:
    adm = [ph for ph in phis if np.min(brannen(rep_x(P / 12, eI, kI, ph))) >= -1e-12]
    if not adm: continue
    f1G_rows[0 if eR == eI else 1].append(float(np.mean([value("F1", rep_x(P / 6, eR, kR, ph), rep_x(P / 12, eI, kI, ph), CASES_G, "G") for ph in adm])))
p(f"  Randnotiz, NICHT Kriterium: F1 mit (G)-Klassenmittel statt (N): gleiche Klasse {stats(f1G_rows[0])}, ungleiche Klasse {stats(f1G_rows[1])}")
Fx = {x: F1_class_mean(x, CASES_N, "N") for x in (P / 6 - X_LEP, P / 6 + X_LEP, P / 12 - X_LEP, P / 12 + X_LEP)}
p("  Randnotiz: F1 (N-Klassenmittel) bei Re pi/6 - phi, Re pi/6 + phi, Im pi/12 - phi, Im pi/12 + phi: " + ", ".join(f"{v:.9g}" for v in Fx.values()))

# ------------------------------------------------------------------ B2
p("\n--- B2: Vorzeichen von delta_CP: sin delta < 0 (Daten, Zweig +theta mit H125) gegen sin delta > 0 (Spiegelzweig -theta) ---")
p("Konstruktion: Zweigwahl (s_b mit a -> 180 - a) im Modell k525/k552 ist auf S die Wahl zwischen Zustand nach +theta und Spiegelzustand nach -theta (k552 Teil A: C S(theta) = S(-theta) C). "
  "Auswertung auf diesen beiden S-Vertretern (Im-Baum theta = pi/6, Kern -+45 Grad, delta = +-pi/12, Seed-Zustand aus Kern + U_k; je 60 Konfigurationen (N) und (G)). Die Matrixebene (k525) wird nicht ausgewertet: kein Funktional ist dort definiert.")


def branch_state(sgn, trip):
    th = sgn * P / 6; U0 = [S(th) @ u(2 * P * k / 3, trip[k]) for k in range(3)]; zc = S(th) @ E[0]
    return zc, U0


b2 = {"F1": ([], []), "F2": ([], []), "F3": ([], [])}
for trips in (CASES_N[:60], CASES_G[:60]):
    for t in trips:
        res = []
        for sgn in (+1, -1):
            zc, U = branch_state(sgn, t); Y = currents(U)
            f1 = F1_defect([E[0], E8] + U + Y)[0]; psi = zc + U[0] + U[1] + U[2]
            res.append((f1, F2_energy(psi), F3_all([z_of(psi)] + [z_of(x) for x in U])))
        for i, fn in enumerate(("F1", "F2", "F3")):
            b2[fn][0].append(res[0][i]); b2[fn][1].append(res[1][i])
for fn, src in (("F1", "k552 Teil A; H298 T5"), ("F2", "k552 Teil A/B"), ("F3", "k552 Teil A; H359")):
    cell("B2", fn, "Zweig +theta", "Zweig -theta", b2[fn][0], b2[fn][1], "wie oben", src)
dmax = {fn: max(abs(np.array(b2[fn][0]) - np.array(b2[fn][1]))) for fn in b2}
p(f"  Groesster Unterschied Zweig +theta gegen -theta je Konfiguration: F1 {dmax['F1']:.1e}, F2 {dmax['F2']:.1e}, F3 {dmax['F3']:.1e} (C-Invarianz)")

# ------------------------------------------------------------------ Zusammenfassung
p("\n" + "=" * 118)
p("TABELLE (Ausgaenge)")
p("=" * 118)
p(f"{'Eintrag':12s} | {'F1 Abschluss':42s} | {'F2 Energie S6':42s} | {'F3 Strom S10':42s}")
for en in ("Z2", "S4", "S11-Zweig", "B2"):
    p(f"{en:12s} | " + " | ".join(f"{TABLE[(en, fn)]:42s}" for fn in ("F1", "F2", "F3")))
daten = {fn: [en for en in ("Z2", "S4", "S11-Zweig", "B2") if TABLE[(en, fn)] == "waehlt Daten"] for fn in ("F1", "F2", "F3")}
gegen = {fn: [en for en in ("Z2", "S4", "S11-Zweig", "B2") if TABLE[(en, fn)] == "waehlt gegen Daten"] for fn in ("F1", "F2", "F3")}
p("\nwaehlt Daten:", daten); p("waehlt gegen Daten:", gegen)
p("(Kein Urteil nach dem Kriterium der Vorab-Notiz in dieser Datei; das schreibt der Auftraggeber.)")
p("Fertig.")
