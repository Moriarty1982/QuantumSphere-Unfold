"""k502 (Test H285): Rand der Stabilitaet bei endlicher Tiefe; Herkunft der 'kleinsten Verdrehung'; die zwei Routen aus r70.2(d)
auf der Hoehenlinie. Vorab: Vorab_H285_Rand_der_Stabilitaet_Hoehenlinie.md (Commit fc54a17).
Aufruf ohne Argumente; Ausgabe nach stdout (k502_out.txt)."""
import numpy as np
import mpmath as mp
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.linalg import expm

mp.mp.dps = 30
rng = np.random.default_rng(285)
LO, HI = 0.549074, 0.549784          # 2-sigma-Fenster fuer beta_sym (H271)
BLO, BHI = -0.0042, 0.0086           # Fenster fuer B/A (H277)
P0 = float(mp.log(3) / 2)


def zaehl(g):
    return mp.nsum(lambda k: 2 ** (1 - g * mp.sqrt(k * (k + 2) / 3)), [1, mp.inf]) - 1


GL = float(mp.findroot(zaehl, 1.8647))
BS = float(mp.sqrt((mp.mpf(GL) - 1) / (mp.mpf(GL) + 1)))
X = BS ** 2
print("H285 (k502)  Rand der Stabilitaet bei endlicher Tiefe; zwei Routen auf der Hoehenlinie")
print(f"p0 = ln(3)/2 = {P0:.9f}; gamma_L = {GL:.7f}, beta_sym = {BS:.7f}, x = beta^2 = {X:.7f}; Fenster beta [{LO}; {HI}], Fenster B/A [{BLO}; {BHI}]")
print(f"Frames auf der Hoehenlinie t = tan(theta/2): R 0, M {BS:.6f}, P 1, T {1 / BS:.6f}, Gegenpol unendlich; h = (1 - t^2)/(1 + t^2), bei M: {(1 - X) / (1 + X):.6f} = 1/gamma_L = {1 / GL:.6f}")
print()

# --- Felddublett (E, B) in R^6, Erzeuger wie k501 -------------------------------------------------------------------


def cross_mat(n):
    return np.array([[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]])


Z3, I3 = np.zeros((3, 3)), np.eye(3)
D = np.block([[Z3, I3], [-I3, Z3]])                      # Dualitaetsdrehung: E' = B, B' = -E


def schub(n):
    return np.block([[Z3, cross_mat(n)], [-cross_mat(n), Z3]])   # E' = n x B, B' = -n x E


def b_vec(F):
    Ev, Bv = F[:3], F[3:]
    uu = (Ev @ Ev + Bv @ Bv) / 2
    return np.array([(Ev @ Ev - Bv @ Bv) / (2 * uu), Ev @ Bv / uu, np.linalg.norm(np.cross(Ev, Bv)) / uu])


def t_von_h(h):
    return np.sqrt((1 - h) / (1 + h))


def meridian(t):
    """Vertreter auf dem Meridian: |E| = |B|, Winkel theta zwischen E und B, b_S = 0, b_3 >= 0."""
    th = 2 * np.arctan(t)
    return np.array([np.cos(th / 2), np.sin(th / 2), 0, np.cos(th / 2), -np.sin(th / 2), 0])


def rand(t):
    """Vertreter auf dem Rand b_3 = 0: E parallel B, (b_S, b_C) = (sin theta, cos theta)."""
    th = 2 * np.arctan(t)
    return np.array([np.cos(th / 2) + np.sin(th / 2), 0, 0, np.cos(th / 2) - np.sin(th / 2), 0, 0]) / np.sqrt(2)


NZ = np.array([0.0, 0.0, 1.0])


def schub_schritt(t, eta):
    # Schubrichtung n = +z quer zum Feld (r70.1(b)); der Energiefluss des Meridian-Vertreters zeigt dann nach -n.
    return expm(eta * schub(NZ)) @ meridian(t)


def dreh_schritt(t, alpha):
    return expm(alpha * D) @ rand(t)


print("Teil A: Algebra auf der Hoehenlinie")
r1 = r2 = r3 = r4 = 0
for _ in range(400):
    t = rng.uniform(0, 3)
    eta, al = rng.uniform(0, 1.2), rng.uniform(0, 0.6)
    b0m, b0r = b_vec(meridian(t)), b_vec(rand(t))
    r3 = max(r3, abs(t_von_h(b0m[1]) - t), abs(b0m[0]), abs(t_von_h(b0r[1]) - t), abs(b0r[2]))
    Fb = schub_schritt(t, eta)
    bb = b_vec(Fb)
    r1 = max(r1, abs(t_von_h(bb[1]) - (t + np.tanh(eta)) / (1 + t * np.tanh(eta))), abs(bb[0]))
    Fd = dreh_schritt(t, al)
    bd = b_vec(Fd)
    th = 2 * np.arctan(t) + 2 * al
    r2 = max(r2, abs(bd[1] - np.cos(th)), abs(bd[2]))
    if th < np.pi:
        r4 = max(r4, abs(t_von_h(bd[1]) - (t + np.tan(al)) / (1 - t * np.tan(al))))
print(f"  A1 Vertreter: Meridian (b_S = 0) und Rand (b_3 = 0) haben die Hoehe t, max. Rest {r3:.1e}")
print(f"     Schub quer zum Feld (Richtung n, Energiefluss nach -n) auf Meridian-Vertretern: t -> (t + tanh eta)/(1 + t tanh eta), bleibt auf dem Meridian; max. Rest (400 Proben) {r1:.1e}")
print(f"     Dualitaetsdrehung auf Rand-Vertretern: theta -> theta + 2 alpha, bleibt auf dem Rand; max. Rest {r2:.1e}; als t -> (t + tan a)/(1 - t tan a): {r4:.1e}")
t = sp.symbols("t", real=True)
f = sp.Function("f")(t)
Vi = lambda g: sp.Rational(1, 2) * (1 + t ** 2) * sp.diff(g, t)
Vk = lambda g: sp.Rational(1, 2) * (1 - t ** 2) * sp.diff(g, t)
Vj = lambda g: t * sp.diff(g, t)
kom = lambda Va, Vb: sp.simplify(Va(Vb(f)) - Vb(Va(f)))
print("  A2 Vektorfelder V_i = (1 + t^2)/2 d/dt (Drehung), V_k = (1 - t^2)/2 d/dt (Schub), V_j = t d/dt (Dehnung, Frame-Leiter H276):")
ka = [sp.simplify(kom(Vi, Vk) + Vj(f)), sp.simplify(kom(Vj, Vi) + Vk(f)), sp.simplify(kom(Vj, Vk) + Vi(f))]
print(f"     [V_i, V_k] + V_j = {ka[0]}   [V_j, V_i] + V_k = {ka[1]}   [V_j, V_k] + V_i = {ka[2]}   (angewandt auf f(t))")
print("     Wandalgebra als 2x2-Matrizen (halbe Einheiten i/2, j/2, k/2): Vergleich der Strukturkonstanten")
jj, ii = np.array([[1.0, 0], [0, -1]]), np.array([[0.0, 1], [-1, 0]])
kk = jj @ ii
c = lambda a, b: a @ b - b @ a
basis = np.array([(ii / 2).ravel(), (jj / 2).ravel(), (kk / 2).ravel()]).T
kb = []
for nm, lhs in (("[i/2, k/2]", c(ii / 2, kk / 2)), ("[j/2, i/2]", c(jj / 2, ii / 2)), ("[j/2, k/2]", c(jj / 2, kk / 2))):
    co = np.linalg.lstsq(basis, lhs.ravel(), rcond=None)[0]
    kb.append(np.round(co, 12))
    print(f"       {nm} = {co[0]:+.0f} i/2 {co[1]:+.0f} j/2 {co[2]:+.0f} k/2")
print("     Matrizen: [i, k]/2 = +j, [j, i]/2 = +k, [j, k]/2 = +i (je in halben Einheiten). Vektorfelder: [V_i, V_k] = -V_j, [V_j, V_i] = -V_k,")
print("     [V_j, V_k] = -V_i. Alle drei Vorzeichen sind umgekehrt: X -> -V_X ist ein Isomorphismus (Vektorfelder einer Linkswirkung). Es ist")
print("     dieselbe Algebra sl(2, R) mit denselben Typen: eine Drehung (i), zwei Spiegel (j, k).")
print(f"     V_i + V_k = d/dt: {sp.simplify(Vi(f) + Vk(f) - sp.diff(f, t))};  V_i - V_k = t^2 d/dt: {sp.simplify(Vi(f) - Vk(f) - t ** 2 * sp.diff(f, t))}")
print(f"     [V_j, d/dt] + d/dt = {sp.simplify(Vj(sp.diff(f, t)) - sp.diff(Vj(f), t) + sp.diff(f, t))};  [V_j, t^2 d/dt] - t^2 d/dt = {sp.simplify(Vj(t ** 2 * sp.diff(f, t)) - t ** 2 * sp.diff(Vj(f), t) - t ** 2 * sp.diff(f, t))}")
print("     => Die Einbahn-Richtungen (H277) sind d/dt (verschiebt R, fest ist nur der Gegenpol) und t^2 d/dt (fest ist nur R); beide sind")
print("        Eigenrichtungen der Dehnung, wie n+ und n- unter j.")


def t_fluss(A, B, s):
    w2 = A * B
    if w2 > 1e-14:
        return A * np.tan(np.sqrt(w2) * s) / np.sqrt(w2)
    if w2 < -1e-14:
        return A * np.tanh(np.sqrt(-w2) * s) / np.sqrt(-w2)
    return A * s


r = 0
for _ in range(200):
    A, B, s = rng.uniform(0.3, 1.5), rng.uniform(-1.5, 1.5), rng.uniform(0.05, 0.6)
    sol = solve_ivp(lambda s_, y: A + B * y * y, [0, s], [0.0], method="DOP853", rtol=1e-12, atol=1e-14)
    r = max(r, abs(sol.y[0, -1] - t_fluss(A, B, s)))
print(f"  A3 t' = A + B t^2 von R aus = A tan(sqrt(AB) s)/sqrt(AB) (H277), max. Rest (200 Proben) {r:.1e}; A = a + b, B = a - b")
print()

# ---------------------------------------------------------------------------------------------------------------------
print("Teil B: drei Arten 'beide Routen zugleich' von R aus, gleiche Gewichte")
N6 = schub(NZ)
F0 = meridian(0.0)
print("  B1 Feldraum (ein gemeinsamer Fluss, H284 E2):")
for s in (0.2, BS, P0):
    bv = b_vec(expm(s * (D + N6)) @ F0)
    print(f"     s = {s:.6f}: b_C = {bv[1]:.6f} (cos 2s / cosh 2s = {np.cos(2 * s) / np.cosh(2 * s):.6f}), t = {t_von_h(bv[1]):.6f}")
print("  B2 Hoehenlinie mit Wechsel (N Doppelschritte: Drehung s/2N am Rand-Vertreter, Schub s/2N am Meridian-Vertreter):")


def wechsel(s, N, a=0.5, b=0.5):
    tt = 0.0
    for _ in range(N):
        tt = t_von_h(b_vec(dreh_schritt(tt, a * s / N))[1])
        tt = t_von_h(b_vec(schub_schritt(tt, b * s / N))[1])
    return tt


for s in (BS, P0):
    row = []
    for N in (10, 100, 1000, 10000):
        row.append(f"N = {N}: {wechsel(s, N):.9f} (Fehler {wechsel(s, N) - s:+.2e})")
    print(f"     s = {s:.9f}: " + "; ".join(row))
e1, e2 = abs(wechsel(P0, 100) - P0), abs(wechsel(P0, 1000) - P0)
print(f"     Fehlerordnung: Fehler(N = 100)/Fehler(N = 1000) = {e1 / e2:.2f} (1/N); Grenzwert t(s) = s")
print(f"     M (t = beta_sym) wird bei s = beta_sym erreicht; bei s = p0 ist t = {P0:.6f} (im Fenster: {LO <= P0 <= HI}).")
print("     Andere Gewichte a : b (Drehung : Schub), a + b = 1, N = 2000, gegen die Riccati-Loesung:")
for a in (0.3, 0.5, 0.7):
    tw = wechsel(P0, 2000, a, 1 - a)
    print(f"       a = {a}: Wechsel {tw:.6f}, Formel {t_fluss(1.0, 2 * a - 1, P0):.6f}")
print("  B3 fortlaufende Projektion ohne neuen Vertreter (Drehung um alpha in N Schritten, nach jedem Schritt (b_S, b_C) -> (0, b_C)):")
al = np.arctan(BS)
for N in (1, 10, 100, 1000):
    h = 1.0
    for _ in range(N):
        h = h * np.cos(2 * al / N)
    print(f"       N = {N:5d}: Hoehe nach Drehung um alpha = arctan beta: {h:.6f}  (ohne Projektion {np.cos(2 * al):.6f})")
print("     Die Drehung friert ein (Hoehe -> 1): Ohne neuen Vertreter am Rand gibt es keine Drehroute auf der Hoehe. B2 setzt also voraus, dass")
print("     nach jedem Schritt wieder ein reiner Zustand derselben Hoehe genommen wird ('ein Frame ist eine Hoehe').")
print()

# ---------------------------------------------------------------------------------------------------------------------
print("Teil C: endliche Tiefe (A = 1)")
print("  C1 feste Punkte von t' = 1 + B t^2 auf dem Kreis (t und Gegenpol): B < 0: t* = +-1/sqrt(-B) (zwei); B = 0: nur der Gegenpol (einer);")
print("     B > 0: keiner, der Gegenpol wird in der Tiefe pi/(2 sqrt(B)) erreicht und durchlaufen.")
for B in (-0.5, -X, -0.0042, 0.0, 0.0018, 0.0086, 0.5):
    if B < 0:
        txt = f"t* = {1 / np.sqrt(-B):.4f}; T (t = {1 / BS:.4f}) erreichbar: {1 / np.sqrt(-B) > 1 / BS}; P erreichbar: {1 / np.sqrt(-B) > 1}"
    elif B == 0:
        txt = "t = s; T bei s = 1/beta = %.4f; Gegenpol erst bei unendlicher Tiefe" % (1 / BS)
    else:
        txt = f"Gegenpol bei s = {np.pi / (2 * np.sqrt(B)):.4f}; T bei s = {np.arctan(np.sqrt(B) / BS) / np.sqrt(B):.4f}"
    print(f"     B = {B:+.4f}: {txt}")
print("  C2 Schranken aus den vier Frames des Bestands:")
print(f"     T erreichbar von R aus  <=>  B > -beta^2 = -x = {-X:.6f}")
sT = 1 / BS
print(f"     Gegenpol nicht vor T: fuer jedes B > 0 erfuellt (T liegt bei endlichem t vor dem Gegenpol). Keine obere Schranke aus den Frames allein.")
print(f"     Intervall aus den Frames: B/A in ({-X:.4f}; +unendlich). Fenster der W-Masse: [{BLO}; {BHI}]. Das Fenster liegt ganz im Intervall: keine Einschraenkung.")
for L in (sT, 5.0, 10.0, 16.94, 37.0, 100.0):
    print(f"     Leiter der Laenge L = {L:7.3f}: Gegenpol nicht erreicht  <=>  B < (pi/2L)^2 = {(np.pi / (2 * L)) ** 2:.6f}")
Lw = np.pi / (2 * np.sqrt(BHI))
Lz = np.pi / (2 * np.sqrt(0.0018))
print(f"     Die obere Schranke schneidet das Fenster erst ab L > {Lw:.2f} Tiefeneinheiten ({Lw / P0:.1f} Wandtiefen p0). Der Fluss des Zaehlpostulats (B/A = +0,0018)")
print(f"     erreicht den Gegenpol bei s = {Lz:.2f} ({Lz / P0:.1f} Wandtiefen).")
print("  C3 ohne Laengenangabe: 'jede Hoehe unterhalb des Gegenpols wird erreicht' <=> B >= 0; 'der Gegenpol wird in keiner endlichen Tiefe")
print("     erreicht' <=> B <= 0. Zusammen B = 0. Gleichwertig: Der Fluss hat genau einen festen Punkt (den Gegenpol).")
print("     Im Bestand steht keine der beiden Aussagen: r70 nennt vier Frames bei endlichem t; der Gegenpol ist dort der entfernte Teil (r70.2(b)),")
print("     kein Frame und kein fester Punkt eines Flusses.")
print()

# ---------------------------------------------------------------------------------------------------------------------
print("Teil D: 'kleinste Verdrehung' oder 'gleiche Gewichte' aus Bekanntem")
al_ = sp.symbols("alpha", real=True)
S = sp.pi ** 4 / 90 - sp.pi ** 2 * al_ ** 2 / 12 + sp.pi * al_ ** 3 / 12 - al_ ** 4 / 48
print(f"  D1 Casimir (k449): S(0) = {S.subs(al_, 0)}, S(pi) = {sp.simplify(S.subs(al_, sp.pi))}, S(pi)/S(0) = {sp.simplify(S.subs(al_, sp.pi) / S.subs(al_, 0))}")
print(f"     S'(pi) = {sp.simplify(sp.diff(S, al_).subs(al_, sp.pi))}, S''(pi) = {sp.simplify(sp.diff(S, al_, 2).subs(al_, sp.pi))}, S''(0) = {sp.simplify(sp.diff(S, al_, 2).subs(al_, 0))}")
d_ = sp.symbols("delta", real=True)
print(f"     S(pi + delta) - S(pi) = {sp.expand(S.subs(al_, sp.pi + d_) - S.subs(al_, sp.pi))}")
for dv in (0.1, 0.5, 1.0):
    val = float((S.subs(al_, sp.pi + dv) - S.subs(al_, sp.pi)))
    print(f"       delta = {dv}: S(pi + delta) - S(pi) = {val:+.5f}  => Bosonen-Vorzeichen (E = -S): {-val:+.5f} (Verdrehung senkt die Energie); Fermionen-Vorzeichen (E = +S): {val:+.5f} (Verdrehung kostet)")
print("     Der Spiegel (alpha = pi) ist mit Bosonen-Vorzeichen ein Maximum, mit Fermionen-Vorzeichen ein Minimum der Casimir-Energie.")
print("     'Verdrehung kostet' gilt also nur mit Fermionen-Vorzeichen. Die Statistik je Frame ist OP1 selbst (r24); dazu ist alpha - pi <-> K gesetzt.")
print("  D2 G: siehe H278 (G erhaelt u^2; B/A -> e^t B/A; Richtung und Tiefe nicht im Bestand). Keine neue Rechnung.")
BAz = 0.0018
print(f"  D3 Zaehlregel: Die Zaehlsumme haengt nur an gamma_L; eine Groesse fuer K oder fuer die Gewichte der Routen enthaelt sie nicht.")
print(f"     Lage des Zaehlpostulats: t(p0) = beta_sym verlangt B/A = {float(mp.findroot(lambda B: mp.tan(mp.sqrt(B) * P0) / mp.sqrt(B) - BS, 0.002)):+.6f} (Drehung ueberwiegt leicht; H277: +0,0018).")
print("  D4 Gewichte aus dem Bestand (a : b = Drehung : Schub, Normierung a + b = 1), Lesart t(p0):")
liste = (("1 : 1 (Gleichgewichtung)", 1, 1), ("1 : x (Portgewichte)", 1, X), ("x : 1 (Portgewichte, umgekehrt)", X, 1), ("3 : 1 (H267 ohne Vorzeichen)", 3, 1),
         ("1 : 3", 1, 3), ("1 : 2 (Links- zu Rechtsgewicht von G)", 1, 2), ("2 : 1", 2, 1))
for nm, a, b in liste:
    B = (a - b) / (a + b)
    tv = t_fluss(1.0, B, P0)
    print(f"     {nm:40s} B/A = {B:+.6f}, t(p0) = {tv:.6f}, im Fenster: {LO <= tv <= HI}")
print("     Nur 1 : 1 liegt im Fenster; das ist die Setzung aus H276 in neuer Gestalt (vorab: zaehlt nicht als Treffer).")
print()
k1a = max(r1, r2, r4) < 1e-10
k1b = all(x == 0 for x in ka)
k1c = abs(e1 / e2 - 10) < 1.0 and abs(wechsel(P0, 10000) - P0) < 1e-4
print(f"Pruefgroessen K1: Moebius-Wirkung an Feldvektoren (Rest < 1e-10): {k1a}; Kommutatoren exakt: {k1b}; Wechsel -> t = s mit Fehler ~ 1/N: {k1c}")
print(f"Pruefgroessen K2: Intervall aus den Frames (-x; unendlich) liegt im Fenster [{BLO}; {BHI}]: {(-X >= BLO)}")
print(f"Pruefgroessen K3: Casimir-Vorzeichen eindeutig: False (haengt an der Statistik); Eintrag der Liste D4 ausser 1 : 1 im Fenster: {any(LO <= t_fluss(1.0, (a - b) / (a + b), P0) <= HI for _, a, b in liste[1:])}")
