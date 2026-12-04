#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""k640 / H412: Was folgt im Bestand, wenn sich das Graviton schneller als das Licht bewegt?

Hauptrechnung (Python: numpy, sympy, mpmath, scipy). Kein Urteil.
Aufruf (aus diesem Ordner):  python3 k640_test_h412.py > k640_out.txt
Teile: A Kinematik (Spin 2, Fierz-Pauli, m^2 = -mu^2), C(ii) Wirkung der Bestandsabbildungen,
C(iii,iv) Gas tachyonischer Gravitonen (rho, P, w), C(v) GW170817, D Tabelle.
Einheiten: c = hbar = 1, Massen/Energien in Einheiten von mu, wenn nicht anders vermerkt.
"""
import numpy as np
import sympy as sp
import mpmath as mp
from scipy import integrate

mp.mp.dps = 40
BETA = 0.5494056          # beta_sym (Bestand)
GAMMA_L = 1.8646998       # gamma_L (Bestand)
X = BETA ** 2             # Omega_m = beta^2 = x
PPLUS = 1.0 / (1.0 + X)   # Konvention F, Materie-Gewicht
PMINUS = X / (1.0 + X)    # Konvention F, Tachyon-Gewicht


def head(t):
    print("\n" + "=" * 100)
    print(t)
    print("=" * 100)


print("k640 H412 Hauptrechnung (Python). Kein Urteil.")
print(f"Eingaben: beta_sym = {BETA}, gamma_L = {GAMMA_L}, x = beta^2 = {X:.7f}")
print(f"Kontrolle beta = sqrt((gL-1)/(gL+1)) = {np.sqrt((GAMMA_L-1)/(GAMMA_L+1)):.7f}")
print(f"Konvention F: p+ = {PPLUS:.7f}, p- = {PMINUS:.7f}, p+ - p- = {PPLUS-PMINUS:.7f}, 1/gamma_L = {1/GAMMA_L:.7f}")

# ---------------------------------------------------------------------------------------------
head("A. Kinematik: Spin-2-Feld mit Fierz-Pauli-Masse m^2 = -mu^2  (omega^2 = k^2 - mu^2)")
# ---------------------------------------------------------------------------------------------
om, k, mu, v, u = sp.symbols("omega k mu v u", positive=True)
vg = sp.diff(sp.sqrt(k**2 - mu**2), k)
print("A1 Dispersion: omega^2 = k^2 - mu^2;  v_g = d omega/dk =", sp.simplify(vg), " = k/omega")
vph = sp.sqrt(k**2 - mu**2) / k
print("A2 v_ph = omega/k =", vph, ";  v_g * v_ph =", sp.simplify(vg * vph), "(= 1 exakt)")
# E(v), p(v)
Ev = mu / sp.sqrt(v**2 - 1)
pv = mu * v / sp.sqrt(v**2 - 1)
print("A3 E(v) =", Ev, ";  p(v) =", pv)
print("   E^2 - p^2 =", sp.simplify(Ev**2 - pv**2), " (= -mu^2, raumartiger Viererimpuls)")
print("   p/E =", sp.simplify(pv / Ev), " (= v)")
print("   Grenzwerte:")
print("   v -> 1+ : E ->", sp.limit(Ev, v, 1, "+"), ", p ->", sp.limit(pv, v, 1, "+"))
print("   v -> oo : E ->", sp.limit(Ev, v, sp.oo), ", p ->", sp.limit(pv, v, sp.oo), "(Druck ohne Energie)")
dE = sp.simplify(sp.diff(Ev, v))
dp = sp.simplify(sp.diff(pv, v))
print("A4 dE/dv =", dE, " (<0);  dp/dv =", dp, " (<0: negative traege Masse im Sinn dp/dv)")
print("   Vergleich subluminal, Masse m: dp/dv = gamma^3 m > 0.")
# Rahmen mit E' < 0
gam_u = 1 / sp.sqrt(1 - u**2)
Ep = gam_u * (Ev - u * pv)
sol = sp.solve(sp.Eq(Ev - u * pv, 0), u)
print("A5 E' = gamma_u (E - u p) = gamma_u E (1 - u v); E' = 0 bei u =", sol, "; E' < 0 fuer u > 1/v (u < 1 verlangt v > 1)")
for vv in [BETA ** -1, GAMMA_L, 1.01, 2.0, 10.0, 1e3]:
    print(f"   v = {vv:<10.6g}: u_krit = 1/v = {1/vv:.7f}"
          + ("   (= beta_sym, Frame M)" if abs(1/vv-BETA) < 1e-6 else ""))
print("   Energievorzeichen des Einzelquants ist rahmenabhaengig; E'^2 - p'^2 = -mu^2 bleibt invariant.")
# Rate k < mu
print("A6 Instabilitaet: fuer k < mu ist omega^2 = k^2 - mu^2 < 0; Wachstumsrate Gamma(k) = sqrt(mu^2 - k^2), Maximum mu bei k = 0")
for kk in [0.0, 0.5, 0.9, 0.99, 1.0]:
    print(f"   k/mu = {kk:4.2f}: Gamma/mu = {np.sqrt(max(1-kk**2,0)):.6f}")
print("   Zeitskala 1/mu.")
# negative Masse m < 0 mit m^2 > 0
print("A7 Vergleich negative Masse m < 0 mit m^2 > 0: omega^2 = k^2 + m^2 haengt nur von m^2 ab.")
for kk in [0.1, 1.0, 10.0]:
    m = -1.0
    w_ = np.sqrt(kk**2 + m**2)
    print(f"   k = {kk:5.1f}, m = {m}: omega = {w_:.6f}, v_g = k/omega = {kk/w_:.6f} < 1, v_ph = {w_/kk:.6f} > 1")
print("   => m < 0 (m^2 > 0) ist kinematisch von m > 0 nicht zu unterscheiden, v_g < 1. v > 1 heisst m^2 < 0, nicht m < 0.")

# Fierz-Pauli: Zahl der Polarisationen ---------------------------------------------------------
eta = np.diag([1.0, -1.0, -1.0, -1.0])
idx = [(a, b) for a in range(4) for b in range(a, 4)]


def basis_h(a, b):
    h = np.zeros((4, 4))
    h[a, b] = 1.0
    h[b, a] = 1.0
    return h


BASIS = [basis_h(a, b) for a, b in idx]


def fp_constraints(pvec):
    """Zeilen: p^mu h_{mu nu} = 0 (4) und eta^{mu nu} h_{mu nu} = 0 (1), auf den 10 Parametern (untere Indizes)."""
    rows = []
    for nu in range(4):
        rows.append([(pvec @ h)[nu] for h in BASIS])
    rows.append([np.trace(np.linalg.inv(eta) @ h) for h in BASIS])
    return np.array(rows)


def nullspace(M, tol=1e-10):
    uu, ss, vt = np.linalg.svd(M)
    rank = int((ss > tol).sum())
    return vt[rank:].T, rank


def gram_signature(ns):
    """Signatur der Form h_{mu nu} h^{mu nu} auf dem Nullraum."""
    Hs = [sum(c * b for c, b in zip(ns[:, j], BASIS)) for j in range(ns.shape[1])]
    G = np.array([[np.trace(eta @ Hi @ eta @ Hj) for Hj in Hs] for Hi in Hs])
    ev = np.linalg.eigvalsh((G + G.T) / 2)
    return int((ev > 1e-9).sum()), int((ev < -1e-9).sum()), int((abs(ev) <= 1e-9).sum())


print("\nA8 Polarisationszahl (Rang der Fierz-Pauli-Bedingungen p^mu h_mu_nu = 0, Spur = 0 auf 10 Komponenten):")
cases = {
    "massiv m^2 = +1 (zeitartig)": (np.sqrt(0.7**2 + 1.0), 0.7),
    "masselos m^2 = 0": (0.7, 0.7),
    "tachyonisch m^2 = -1 (raumartig)": (np.sqrt(1.7**2 - 1.0), 1.7),
}
for name, (E_, k_) in cases.items():
    pv_ = np.array([E_, k_, 0.0, 0.0])
    C = fp_constraints(pv_)
    ns, rank = nullspace(C)
    dim = ns.shape[1]
    s = gram_signature(ns)
    extra = ""
    if abs(E_**2 - k_**2) < 1e-9:
        # Eichbahn h = p_mu xi_nu + p_nu xi_mu mit p^mu xi_mu = 0 (3 Parameter)
        plow = eta @ pv_
        nxi, _ = nullspace(pv_.reshape(1, 4))
        orb = []
        for j in range(nxi.shape[1]):
            xl = nxi[:, j]
            hh = np.outer(plow, xl) + np.outer(xl, plow)
            orb.append(np.array([hh[a_, b_] for (a_, b_) in idx]))
        orb = np.array(orb)
        gauge_rank = np.linalg.matrix_rank(orb, tol=1e-9)
        okTT = np.abs(C @ orb.T).max()
        extra = f"; Eichbahn h = p xi + xi p (p.xi=0): Rang {gauge_rank}, Rest in TT {okTT:.1e}; physikalisch {dim}-{gauge_rank} = {dim-gauge_rank}"
    print(f"   {name:<36}: Rang {rank}, Nullraum-Dimension {dim}; Signatur der Norm h_mn h^mn auf dem Nullraum (+,-,0) = {s}{extra}")
print("   Lesart (kleine Gruppe): massiv SO(3) -> Spin 2 -> 5; masselos ISO(2) -> Helizitaet +-2 -> 2;")
print("   tachyonisch (raumartiger Impuls): kleine Gruppe SO(2,1) nichtkompakt, 5 Komponenten, die Norm ist indefinit (siehe Signatur oben).")

# ---------------------------------------------------------------------------------------------
head("C(ii). Wirkung der Bestandsabbildungen auf (omega, k, m^2)")
# ---------------------------------------------------------------------------------------------
print("Konvention: Mode (omega, k) mit omega^2 = k^2 + m^2; v = v_g = k/omega (subluminal) bzw. dw/dk = k/omega (tachyonisch).")
print("Abbildungen (je mit Quelle im Katalog k640_katalog.md):")
print("  Z   : z -> iz (Drehung im Feldraum, kommutiert mit Lorentz, r07/r20.1): (omega,k,m^2) -> (omega,k,m^2); nur bilineare Invarianten wechseln das Vorzeichen.")
print("  H79 : Tachyonbild der Wirkung, Rapiditaet i*pi: (omega,k_z) -> (-omega,-k_z): v_g -> v_g, m^2 -> m^2 (Vorzeichen auf der Wirkung, kein Dispersionswechsel).")
print("  J_B : Rapiditaet i*pi/2 (M-T-Achse, r51), reell gelesen (der Faktor i faellt weg): (omega,k) -> (k,omega), m^2 -> -m^2, v -> 1/v.")
print("  B_k : H77 Lesart B bei festem k: omega^2 = k^2 - m^2, m^2 -> -m^2.")
print("  B_w : H77 Lesart B bei festem omega: k'^2 = omega^2 + m^2.")
print("  S_b : Schub (H170, H285) mit tanh(eta) = b: v -> (v + b)/(1 + v b); m^2 invariant; Lichtkegel fest.")


def make_mode_from_v(vv, kscale=1.0):
    """Mode mit Gruppengeschwindigkeit vv bei k = kscale. Rueckgabe (omega, k, m2)."""
    if vv < 1:
        w_ = kscale / vv
        return (w_, kscale, w_**2 - kscale**2)
    if vv == 1:
        return (kscale, kscale, 0.0)
    w_ = kscale / vv
    return (w_, kscale, w_**2 - kscale**2)  # m2 < 0


def vg_of(w_, k_, m2):
    if w_ is None:
        return None
    return k_ / w_ if w_ != 0 else np.inf


def map_Z(m):
    w_, k_, m2 = m
    return (w_, k_, m2)


def map_H79(m):
    w_, k_, m2 = m
    return (-w_, -k_, m2)


def map_JB(m):
    w_, k_, m2 = m
    return (k_, w_, -m2)


def map_Bk(m):
    w_, k_, m2 = m
    new_w2 = k_**2 - m2
    if new_w2 <= 0:
        return None  # evaneszent: omega'^2 <= 0
    return (np.sqrt(new_w2), k_, -m2)


def map_Bw(m):
    w_, k_, m2 = m
    new_k2 = w_**2 + m2
    if new_k2 <= 0:
        return None  # evaneszent: k'^2 <= 0
    return (w_, np.sqrt(new_k2), -m2)


def schub(b):
    def f(m):
        w_, k_, m2 = m
        g = 1 / np.sqrt(1 - b**2)
        return (g * (w_ + b * k_), g * (k_ + b * w_), m2)
    return f


maps = [("Z", map_Z), ("H79", map_H79), ("J_B", map_JB), ("B_k", map_Bk), ("B_w", map_Bw),
        ("S_beta", schub(BETA)), ("S_-beta", schub(-BETA))]
tests = [("0.3", 0.3), ("beta_sym", BETA), ("0.9", 0.9), ("1 (masselos)", 1.0), ("1.2", 1.2),
         ("1/beta_sym", 1 / BETA), ("gamma_L", GAMMA_L)]
print("\nTabelle C(ii): Bild von v_g (und m^2 bei k = 1) je Abbildung und Eingangsgeschwindigkeit")
hdr = f"{'Eingang v':<14}{'m^2':>10} | " + " | ".join(f"{n:^22}" for n, _ in maps)
print(hdr)
for name, vv in tests:
    m = make_mode_from_v(vv)
    cells = []
    for n, f in maps:
        r = f(m)
        if r is None:
            cells.append(f"{'evaneszent':^22}")
        else:
            cells.append(f"v'={vg_of(*r):8.5f} m2'={r[2]:8.4f}".center(22))
    print(f"{name:<14}{m[2]:10.4f} | " + " | ".join(cells))
print("Hinweis: v' = k'/omega' des Bildimpulses (omega',k'); fuer den Schub ist das gleich (v+b)/(1+vb) (Kontrolle unten). S_-beta bei v = 1/beta_sym: omega' = 0 (Schwellenrahmen, A5).")
print("\nKontrolle Geschwindigkeitsaddition S_b: (v+b)/(1+vb) gegen k'/omega' (b = beta_sym):")
for name, vv in tests:
    r = schub(BETA)(make_mode_from_v(vv))
    print(f"  v = {vv:8.5f}: k'/omega' = {r[1]/r[0]:.7f}, (v+b)/(1+vb) = {(vv+BETA)/(1+vv*BETA):.7f}")

print("\nLichtkegel: masseloses Graviton (v = 1, m^2 = 0) unter allen Abbildungen:")
for n, f in maps:
    r = f(make_mode_from_v(1.0))
    print(f"  {n:<8}: v' = {abs(vg_of(*r)):.12f}, m^2' = {r[2]:.3e}  -> fest")

print("\nSchub-Bahn der Eckpunkte der Hoehenlinie (b = tanh eta = beta_sym), Koordinate t als Geschwindigkeit gelesen:")
for nm, t in [("R", 0.0), ("M", BETA), ("P", 1.0), ("T", 1 / BETA), ("Gegenpol", np.inf)]:
    tt = (t + BETA) / (1 + t * BETA) if np.isfinite(t) else 1 / BETA
    print(f"  {nm:<9} t = {t:<10.6g} -> {tt:.7f}")
print(f"  Der Schub mit b = beta_sym bildet den Gegenpol (v = infinity, Schwelle) auf 1/beta_sym = {1/BETA:.7f} ab und R auf M; P bleibt fest.")
print(f"  Hoehenlinie M <-> T: t -> 1/t: beta_sym -> {1/BETA:.7f}; t -> -1/t: {-1/BETA:.7f}")

print("\nSchub-Invarianz der Ueberlichtigkeit: (v+b)/(1+vb) > 1  <=>  v > 1 (fuer |b| < 1). Kein Schub macht aus v < 1 ein v > 1.")
for vv in [0.5, 0.9, 0.99, 1.0, 1.01, 2.0]:
    print(f"  v = {vv:5.2f}: b = +-0.99 -> {((vv+0.99)/(1+vv*0.99)):.6f} / {((vv-0.99)/(1-vv*0.99)) if abs(1-vv*0.99)>1e-12 else float('inf'):.6f}")

print("\nBestandsgeschwindigkeiten > 1, die aus Abbildungen oder Frame-Zahlen entstehen (ohne neue Zahl):")
cand = {
    "1/beta_sym (J_B von v=beta; Schub(beta) von Schwelle; T-Frame)": 1 / BETA,
    "gamma_L (q aus H78: Querlicht)": GAMMA_L,
    "1/beta_sym^2 (T-Lage in b/a = v^2, H344)": 1 / X,
    "sqrt(gamma_L)": np.sqrt(GAMMA_L),
    "B_w von v=beta: sqrt(2 - beta^2)": np.sqrt(2 - X),
    "B_k von v=1/sqrt2 ...: k'^2 = k^2 (1 + ...) (nur v>1/sqrt2)": None,
}
for nm, vv in cand.items():
    if vv is None:
        continue
    print(f"  {nm:<66}: v = {vv:.7f}, v-1 = {vv-1:.4e}")
print("  B_k: fuer v < 1/sqrt(2) = 0.7071 ist das Bild evaneszent (k < m, Rate sqrt(m^2-k^2)); v = beta_sym = 0.5494 ist evaneszent.")
print("  B_k fuer 1/sqrt2 < v < 1: 1/v'^2 = 2 - 1/v^2 (Beispiel v = 0.9 -> v' =", f"{1/np.sqrt(2-1/0.81):.6f}).")
print("  Der Eingang v < 1 braucht ein massives Graviton m^2 > 0 mit gegebenem Wert; dieser Eingang steht im Bestand nirgends (nur Vergleichsmodell, gesetzt).")

# ---------------------------------------------------------------------------------------------
head("C(iii, iv). Gas tachyonischer Gravitonen: rho, P, w")
# ---------------------------------------------------------------------------------------------
print("Modell: ebene Wellen, zeitlich und isotrop gemittelt, Amplitude A = 1 je Mode (wie H72/H73: Gewichte multiplizieren den Energie-Impuls-Tensor).")
print("Einzelmode (skalarartiger Beitrag je Polarisation; die 5 Polarisationen haben denselben kinematischen Faktor):")
print("  rho1 = A^2 omega^2/2,  P1 = A^2 k^2/6 (isotrop gemittelt),  w = k^2/(3 omega^2) = v^2/3  (omega^2 = k^2 - mu^2)")
print("  Variante gleiche Teilchenzahl n: rho = n omega, P = n k^2/(3 omega) -> dasselbe w = v^2/3 je Schale.")
print("  Konvention F: Gewicht Materie p+ = %.7f, Tachyon p- = %.7f; F3: Energie der Mode mit Phase -1 hat das Vorzeichen minus." % (PPLUS, PMINUS))


def shell(vv):
    om2 = 1.0 / (vv**2 - 1.0) if np.isfinite(vv) else 0.0
    k2 = vv**2 / (vv**2 - 1.0) if np.isfinite(vv) else 1.0
    return 0.5 * om2, k2 / 6.0  # rho1, P1 in Einheiten A^2 mu^2


print("\nC1 Einzelschale (mu = A = 1):")
print(f"{'v':>12} {'rho1':>12} {'P1':>12} {'w=P/rho':>10} {'v^2/3':>10}")
for vv in [1.0001, 1.01, 1 / BETA, GAMMA_L, 3.3129, 10.0, 1e3, np.inf]:
    r1, P1 = shell(vv) if np.isfinite(vv) else (0.0, 1 / 6.0)
    w = P1 / r1 if r1 > 0 else np.inf
    print(f"{vv:12.5g} {r1:12.5e} {P1:12.5e} {w:10.5g} {vv**2/3 if np.isfinite(vv) else np.inf:10.5g}")
print("  Schwelle v -> oo: rho1 -> 0, P1 -> 1/6: Druck ohne Energie (w -> +oo); jede Schale hat w = v^2/3 > 1/3, nie -1.")

print("\nC2 Einzelschale, gelesen in M und in T (F3: Vorzeichen minus im T-Bild), Konvention-F-Gewichte:")
print("  M-Lesart  : T_ges = p+ T_M(v) + p- (-T_M(v)) = (p+ - p-) T_M(v): Faktor %.7f = 1/gamma_L, rho > 0, w = v^2/3 unveraendert." % (PPLUS - PMINUS))
print("  T-Lesart  : Gewichte vertauscht (H73 nachtraeglich): T_ges = (p- - p+) T_M(v): Faktor %.7f, rho < 0, w = v^2/3 unveraendert (negatives rho, positives P/rho)." % (PMINUS - PPLUS))
for vv in [1 / BETA, GAMMA_L]:
    r1, P1 = shell(vv)
    print(f"  v = {vv:.5f}: M-Lesart rho = {(PPLUS-PMINUS)*r1:.5f}, P = {(PPLUS-PMINUS)*P1:.5f}, w = {P1/r1:.5f}; T-Lesart rho = {(PMINUS-PPLUS)*r1:.5f}, P = {(PMINUS-PPLUS)*P1:.5f}, w = {P1/r1:.5f}")

print("\nC3 Verteilung gleichverteilt in der Rapiditaet theta (v = coth theta, omega = mu sinh theta, k = mu cosh theta), theta in (0, Theta]:")
print("  rho = int sinh^2/2, P = int cosh^2/6 (A = 1, dtheta):")
print(f"{'Theta':>8} {'rho':>14} {'P':>14} {'w':>10} {'v(Theta)':>10}")
for Th in [0.1, 0.5, 1.0, 2.0, 5.0, 10.0]:
    rho_, _ = integrate.quad(lambda t: np.sinh(t) ** 2 / 2, 0, Th)
    P_, _ = integrate.quad(lambda t: np.cosh(t) ** 2 / 6, 0, Th)
    print(f"{Th:8.2f} {rho_:14.6e} {P_:14.6e} {P_/rho_:10.5f} {1/np.tanh(Th):10.5f}")
print("  Theta -> oo: w -> 1/3 von oben; Theta -> 0 (nahe der Schwelle): w -> +oo. Nie unter 1/3.")

print("\nC4 Boltzmann-artige Verteilung (f = exp(-omega/T), k >= mu, d^3k/(2pi)^2... Faktor 1/(2 pi^2) gekuerzt), T in Einheiten mu:")
print("  (Bose-Verteilung 1/(e^{omega/T}-1) ist infrarot logarithmisch divergent bei omega -> 0 und hier nicht verwendbar.)")
print(f"{'T/mu':>8} {'rho':>14} {'P':>14} {'w':>10}")
for TT in [0.1, 0.5, 1.0, 3.0, 10.0, 100.0]:
    # k dk = omega d omega -> k^2 dk = k omega d omega, k = sqrt(omega^2 + 1)
    rho_, _ = integrate.quad(lambda w_: np.sqrt(w_**2 + 1) * w_ * w_ * np.exp(-w_ / TT), 0, 60 * TT + 60)
    P_, _ = integrate.quad(lambda w_: (np.sqrt(w_**2 + 1) ** 3 * w_ / (3 * w_)) * np.exp(-w_ / TT) , 0, 60 * TT + 60)
    # P = (1/3) int k^2 dk f k^2/omega = (1/3) int k^3 f d omega (dk = omega d omega / k)
    print(f"{TT:8.2f} {rho_:14.6e} {P_:14.6e} {P_/rho_:10.5f}")
print("  w >= 1/3 in allen Faellen; fuer T >> mu -> 1/3 (Strahlung), fuer T << mu groesser.")

print("\nC5 Zwei Schalen mit Konvention-F-Gewichten: Schale 1 (Geschwindigkeit v1) in M mit Gewicht p+, Schale 2 (v2) im T-Bild mit Gewicht p- und F3-Vorzeichen minus:")
print("  rho = p+ rho1 - p- rho2, P = p+ P1 - p- P2; w = P/rho. (H72: Lambda-artig verlangt beide Normvorzeichen und zwei Schalen.)")
f_ = lambda vv: (3 + vv**2) / (vv**2 - 1.0) if np.isfinite(vv) else 1.0   # (rho+P) * 6 / mu^2 ... proportional zu rho + P


def rhoP(v1, v2, wM, wT):
    r1, P1 = shell(v1) if np.isfinite(v1) else (0.0, 1 / 6.0)
    r2, P2 = shell(v2) if np.isfinite(v2) else (0.0, 1 / 6.0)
    return wM * r1 - wT * r2, wM * P1 - wT * P2


vs = [("1/beta", 1 / BETA), ("gamma_L", GAMMA_L), ("1/beta^2", 1 / X), ("oo(Schwelle)", np.inf)]
print("  M-Lesart (p+ auf Schale 1, p- auf Schale 2):  w(v1, v2) und Vorzeichen rho")
print(f"  {'v1 \\ v2':<14}" + "".join(f"{n:>22}" for n, _ in vs))
for n1, v1 in vs:
    row = []
    for n2, v2 in vs:
        r, P = rhoP(v1, v2, PPLUS, PMINUS)
        row.append(f"w={P/r:9.4f} rho{'+' if r>0 else '-'}" if abs(r) > 1e-14 else "rho=0 (P=%.3f)" % P)
    print(f"  {n1:<14}" + "".join(f"{c:>22}" for c in row))
print("  T-Lesart (Gewichte vertauscht: p- auf Schale 1, p+ auf Schale 2):")
print(f"  {'v1 \\ v2':<14}" + "".join(f"{n:>22}" for n, _ in vs))
for n1, v1 in vs:
    row = []
    for n2, v2 in vs:
        r, P = rhoP(v1, v2, PMINUS, PPLUS)
        row.append(f"w={P/r:9.4f} rho{'+' if r>0 else '-'}" if abs(r) > 1e-14 else "rho=0 (P=%.3f)" % P)
    print(f"  {n1:<14}" + "".join(f"{c:>22}" for c in row))

print("\nC6 Bedingung w = -1 (rho + P = 0): p+ (rho1+P1) = p- (rho2+P2), mit (rho+P) ~ (3+v^2)/(v^2-1) =: g(v), g: (1,oo) -> (oo,1), monoton fallend.")
print("  M-Lesart: g(v2)/g(v1) = p+/p- = 1/x = %.5f. Zu jedem v1 gibt es hoechstens ein v2 (v2 < v1): ein freier Parameter bleibt." % (1 / X))
_g_min = 1.0 / X
print("  T-Lesart: g(v2)/g(v1) = x = %.5f (verlangt g(v1) >= 1/x = %.5f, also v1 <= %.5f)." % (X, _g_min, np.sqrt((3 + _g_min) / (_g_min - 1))))
gv = sp.symbols("gv", positive=True)


def v_of_g(gval):
    # (3+v^2)/(v^2-1) = g  -> v^2 = (3+g)/(g-1)
    return np.sqrt((3 + gval) / (gval - 1)) if gval > 1 else np.inf


print(f"  {'v1':>12} {'v2 (M-Lesart)':>16} {'rho':>10} {'v2 (T-Lesart)':>16} {'rho':>10}")
for n1, v1 in [("1/beta", 1 / BETA), ("gamma_L", GAMMA_L), ("1.1", 1.1), ("1.5", 1.5), ("3", 3.0), ("oo", np.inf)]:
    g1 = f_(v1)
    gM = g1 / X          # M-Lesart: g(v2) = g1 / x ... aus p+ g1 = p- g2 -> g2 = g1 p+/p- = g1/x
    gT = g1 * X          # T-Lesart: g2 = g1 p-/p+ = g1 x
    v2M = v_of_g(gM)
    v2T = v_of_g(gT) if gT > 1 else np.nan
    rM = rhoP(v1, v2M, PPLUS, PMINUS)[0] if np.isfinite(v2M) else np.nan
    rT = rhoP(v1, v2T, PMINUS, PPLUS)[0] if np.isfinite(v2T) else np.nan
    print(f"  {n1:>12} {v2M:16.6f} {rM:10.4e} {v2T:16.6f} {rT:10.4e}")
print("  Analytisch: bei w = -1 gilt rho = (1/8)[p+ (g1-1) - p- (g2-1)] = -(p+ - p-)/8 = -1/(8 gamma_L) (M-Lesart), +1/(8 gamma_L) (T-Lesart), in Einheiten A^2 mu^2,")
print("  unabhaengig von v1: numerisch %.6f gegen -1/(8 gamma_L) = %.6f." % (rhoP(1.5, 1.144436, PPLUS, PMINUS)[0], -1 / (8 * GAMMA_L)))
print("  Das Vorzeichen von rho_Lambda folgt der Lesart (M: rho < 0, P > 0; T: rho > 0, P < 0); die Hoehe hat den Faktor 1/(8 gamma_L) bei gleicher Amplitude A beider Schalen,")
print("  aber A^2 mu^2 und das Paar (v1, v2) sind frei. Eine bestimmte Groesse ohne freien Parameter entsteht nicht.")

print("\nC7 Rahmenabhaengigkeit der Energie:")
print("  Einzelquant: E' = gamma_u E (1 - u v): negativ fuer u > 1/v. Anteil der Richtungen mit E' < 0 im isotropen Gas: (1 - 1/(u v))/2 fuer u v > 1.")
print(f"  {'v':>10} {'u':>8} {'Anteil E<0':>12}")
for vv in [1 / BETA, GAMMA_L, 3.0, 100.0]:
    for uu in [0.3, BETA, 0.8, 0.95]:
        frac = max(0.0, (1 - 1 / (uu * vv)) / 2)
        print(f"  {vv:10.5f} {uu:8.5f} {frac:12.6f}")
print("  Isotropes Gas, gelesen im bewegten Rahmen u < 1: rho' = gamma_u^2 (rho + u^2 P) = gamma_u^2 rho (1 + u^2 w); Vorzeichen von rho' = Vorzeichen von rho, solange w > -1/u^2.")
for wv in [1 / 3, (1 / BETA) ** 2 / 3, -1.0]:
    print(f"  w = {wv:8.5f}: 1 + u^2 w > 0 fuer alle u < 1: {all(1+uu**2*wv>0 for uu in np.linspace(0,0.999999,1001))}")
print("  => Das Vorzeichen von rho des Gases ist unter allen u < 1 invariant, wenn w > -1. Bei w = -1 ist rho' = rho (Lorentz-invariant).")
print("  Negatives rho entsteht im Bestand nur ueber die F3-Vorzeichenkonvention des T-Bildes (Lesart), nicht aus der Kinematik der Mode.")

# ---------------------------------------------------------------------------------------------
head("C(v). GW170817: -3e-15 < v - 1 < 7e-16")
# ---------------------------------------------------------------------------------------------
HBAR = mp.mpf("6.582119569e-16")   # eV s
HPL = mp.mpf("4.135667696e-15")    # eV s
YEAR = mp.mpf("3.15576e7")
MPC = mp.mpf("3.0856775814913673e22")
H0 = mp.mpf("67.4e3") / MPC        # 1/s
HC = mp.mpf("1.973269804e-7")      # eV m
LAMBDA = mp.mpf("1.1056e-52")      # 1/m^2 (Eingabe, gemessen; nicht Bestand)
MPL = mp.mpf("1.220890e28")        # eV
dp = mp.mpf("7e-16")
dm = mp.mpf("-3e-15")
print("Exakt: omega^2 = k^2 - mu^2 -> v_g = k/omega = sqrt(1 + mu^2/E^2) mit E = hbar omega (beobachtete Frequenz).")
print("       v - 1 = sqrt(1 + mu^2/E^2) - 1 ; obere Schranke delta+ = 7e-16 -> mu_max = E sqrt((1+delta)^2 - 1).")
print("       Aufgabenformel v = 1/sqrt(1 - mu^2/E^2) entspricht 1/v_ph mit E = hbar k; Kontrolle unten (Unterschied relativ ~1e-15).")
print("       Untere Schranke -3e-15 trifft Tachyonen nicht (v > 1 immer).")
mumax = {}
print(f"\n{'f [Hz]':>8} {'E [eV]':>14} {'mu_max [eV]':>16} {'mu_max(E=hbar k)':>18} {'rel. Abw.':>12} {'v-1 bei mu_max':>16} {'1/mu_max [s]':>14} {'[Jahre]':>12}")
for f in [30, 100, 300]:
    E = HPL * f
    mm = E * mp.sqrt((1 + dp) ** 2 - 1)
    mm_alt = E * mp.sqrt(1 - 1 / (1 + dp) ** 2)
    vm1 = mp.sqrt(1 + (mm / E) ** 2) - 1
    tau = HBAR / mm
    mumax[f] = mm
    print(f"{f:8d} {mp.nstr(E,6):>14} {mp.nstr(mm,6):>16} {mp.nstr(mm_alt,6):>18} {mp.nstr(abs(mm-mm_alt)/mm,3):>12} {mp.nstr(vm1,4):>16} {mp.nstr(tau,5):>14} {mp.nstr(tau/YEAR,5):>12}")
print("  Naeherung mu_max ~ E sqrt(2 delta) = ", mp.nstr(HPL * 100 * mp.sqrt(2 * dp), 6), "eV bei 100 Hz (gleich dem exakten Wert auf ~1e-15 relativ).")

print("\nBestandsgeschwindigkeiten (aus C(ii) und Frame-Zahlen): v - 1 und Verhaeltnis zur oberen Schranke; benoetigtes mu bei f = 100 Hz:")
E100 = HPL * 100
print(f"{'Bestandsgeschwindigkeit':<56} {'v':>10} {'v-1':>10} {'(v-1)/7e-16':>13} {'Ordn.':>6} {'mu bei 100Hz [eV]':>20} {'mu/mu_max':>11} {'ausgeschl.':>11}")
for nm, vv in [("1/beta_sym (J_B, Schub(beta)(oo), T-Frame)", 1 / BETA), ("gamma_L", GAMMA_L), ("1/beta_sym^2", 1 / X),
               ("sqrt(gamma_L)", np.sqrt(GAMMA_L)), ("sqrt(2 - beta^2) (B_w von v = beta)", np.sqrt(2 - X)),
               ("B_k von v = 0.9 (Beispiel)", 1 / np.sqrt(2 - 1 / 0.81))]:
    vv = mp.mpf(vv)
    mu_needed = E100 * mp.sqrt(vv ** 2 - 1)
    ratio = (vv - 1) / dp
    print(f"{nm:<56} {mp.nstr(vv,7):>10} {mp.nstr(vv-1,4):>10} {mp.nstr(ratio,3):>13} {mp.nstr(mp.log10(ratio),3):>6} {mp.nstr(mu_needed,4):>20} {mp.nstr(mu_needed/mumax[100],3):>11} {'ja':>11}")
print("  Kein Bestandsbild einer Abbildung liefert v - 1 unter 7e-16; jedes liegt 14 bis 16 Groessenordnungen darueber.")

print("\nBestandsmassen-Skalen als Gravitonmasse mu (Skalen von aussen oder Frame-Zahlen):")
H0eV = HBAR * H0
sqLam = HC * mp.sqrt(LAMBDA)
scales = [
    ("H0 (67,4 km/s/Mpc)", H0eV),
    ("sqrt(Lambda) (Lambda = 1.1056e-52 /m^2, gemessen)", sqLam),
    ("H0 * beta_sym", H0eV * mp.mpf(BETA)),
    ("H0 * sqrt(1 - beta^2) (Omega_Lambda = 1 - beta^2)", H0eV * mp.sqrt(1 - mp.mpf(X))),
    ("mu_max(100 Hz)", mumax[100]),
    ("Planck-Masse", MPL),
]
print(f"{'Skala':<54} {'mu [eV]':>14} {'v-1 bei 30 Hz':>15} {'100 Hz':>12} {'300 Hz':>12} {'GW170817':>10} {'1/mu [Jahre]':>14} {'mu/mu_max(100)':>16}")
for nm, m_ in scales:
    cells = []
    for f in [30, 100, 300]:
        E = HPL * f
        cells.append(mp.sqrt(1 + (m_ / E) ** 2) - 1)
    ok = all(c < dp for c in cells)
    tau = HBAR / m_ / YEAR
    print(f"{nm:<54} {mp.nstr(m_,4):>14} {mp.nstr(cells[0],3):>15} {mp.nstr(cells[1],3):>12} {mp.nstr(cells[2],3):>12} {('erlaubt' if ok else 'ausgeschl.'):>10} {mp.nstr(tau,4):>14} {mp.nstr(m_/mumax[100],3):>16}")
print(f"\nH0 = {mp.nstr(H0,6)} /s, hbar H0 = {mp.nstr(H0eV,5)} eV (Hubble-Zeit 1/H0 = {mp.nstr(1/H0/YEAR/1e9,4)} Gyr).")
print("Instabilitaet fuer k < mu: Zeitskala 1/mu. Bei mu = mu_max (100 Hz): ", mp.nstr(HBAR / mumax[100], 4), "s =", mp.nstr(HBAR / mumax[100] / 3600, 4), "h;",
      "bei mu = H0: ", mp.nstr(1 / H0 / YEAR, 4), "Jahre (Hubble-Zeit). Die Moden mit k < mu haben Wellenlaenge > 2 pi / mu:")
print("   lambda_c = 2 pi hbar c / mu: mu_max -> %s m, mu = H0 -> %s m (%s Gly)" % (
    mp.nstr(2 * mp.pi * HC / mumax[100], 4), mp.nstr(2 * mp.pi * HC / H0eV, 4), mp.nstr(2 * mp.pi * HC / H0eV / mp.mpf("9.4607e15") / 1e9, 4)))

# ---------------------------------------------------------------------------------------------
head("D. Tabelle: Pruefpunkt x (Ergebnis | aus Bestand oder gesetzt | GW170817 ok?)")
# ---------------------------------------------------------------------------------------------
rows = [
    ("(i) Kinematik v > 1",
     "m^2 = -mu^2 (nicht m < 0); v_g = k/omega > 1, v_ph = omega/k < 1, v_g v_ph = 1; E = mu/sqrt(v^2-1), p = mu v/sqrt(v^2-1); v -> 1+: E,p -> oo; v -> oo: E -> 0, p -> mu; dE/dv, dp/dv < 0",
     "Standardkinematik, exakt; Spin-2: 5 Komponenten, aber raumartiger Impuls (Norm indefinit); mu^2 < 0 ist im Bestand nirgends gegeben (neue Setzung)",
     "ja, wenn mu <= mu_max (1.5e-20 eV bei 100 Hz)"),
    ("(i) Rahmen mit E' < 0",
     "Einzelquant: u > 1/v (u < 1); fuer v = 1/beta_sym genau u > beta_sym; isotropes Gas: rho' = gamma_u^2 rho (1+u^2 w) behaelt sein Vorzeichen",
     "Kinematik; Vorzeichen des Gases ueber F3-Konvention gesetzt (Lesart)",
     "unabhaengig von mu"),
    ("(i) Instabilitaet",
     "Rate sqrt(mu^2 - k^2) fuer k < mu, Zeitskala 1/mu; mu_max -> 1/mu = 4.3e4 s; mu = H0 -> 14.5 Gyr",
     "Standardfeldtheorie; Bestand: tachyonische Moden mit k < m schon in H71/H76 als instabil benannt",
     "mu = mu_max: Instabilitaet nach Stunden (nur Moden mit k < mu_max, Wellenlaenge > 8e13 m); mu = H0: Hubble-Zeit"),
    ("(ii) Abbildungen auf (omega,k,m^2)",
     "Z (z -> iz), H79 (i pi): v, m^2 unveraendert; J_B (i pi/2): v -> 1/v, m^2 -> -m^2; H77 B: m^2 -> -m^2 (v' bei festem k bzw. omega: 1/v'^2 = 2 - 1/v^2 bzw. v'^2 = 2 - v^2); Schub: v -> (v+b)/(1+vb), Lichtkegel fest, v<1 bleibt <1",
     "Abbildungen aus dem Bestand (hergeleitet bzw. Lesart); Eingang m^2 > 0 (massives Graviton) steht im Bestand nicht (gesetzt)",
     "alle Bildgeschwindigkeiten > 1 (1.30, 1.365, 1.820, 1.865, 3.31) sind um 14-16 Groessenordnungen ausgeschlossen"),
    ("(ii) masseloses Graviton",
     "v = 1, m^2 = 0 ist unter Z, H79, J_B, H77 B, Schub (beide Vorzeichen) fest",
     "hergeleitet (Lichtkegel = Fixpunkt)",
     "ja (v = 1)"),
    ("(iii) rahmenunabhaengige negative Masse/Energie",
     "Einzelmode: E-Vorzeichen rahmenabhaengig; isotropes Gas: Vorzeichen rho invariant fuer w > -1; rho < 0 nur ueber F3 (T-Lesart); dp/dv < 0 (kinematisch, rahmenunabhaengig, aber keine negative Energie)",
     "F3-Vorzeichen: Lesart/gesetzt; H78/H79: keine unabhaengigen T-Quanten",
     "unabhaengig von mu (Vorzeichen)"),
    ("(iv) Gas, w",
     "Einzelschale w = v^2/3 > 1/3 (Schwelle: w -> oo, Druck ohne Energie); gleichverteilt in Rapiditaet und Boltzmann: w >= 1/3; M- und T-Lesart gleiches w, rho_M > 0, rho_T < 0 mit Faktor 1/gamma_L",
     "hergeleitet (Kinematik); Gewichte aus Konvention F",
     "unabhaengig von mu"),
    ("(iv) Lambda-artig (w = -1)",
     "nur mit zwei Schalen und Vorzeichen +/- (H72); zu jedem v1 ein v2, ein freier Parameter bleibt; bei w = -1 ist rho = -+1/(8 gamma_L) A^2 mu^2 unabhaengig von v1 (M: rho<0, T: rho>0), A^2 mu^2 und v1 frei; Bestandspaare (1/beta, gamma_L, 1/beta^2, Schwelle) ergeben w(Paar) siehe C5, keines -1",
     "nicht festgelegt (Hoehe und Paar frei); keine bestimmte Groesse",
     "unabhaengig von mu"),
    ("(v) Schranke mu_max",
     "30 Hz: %s eV; 100 Hz: %s eV; 300 Hz: %s eV" % tuple(mp.nstr(mumax[f], 3) for f in (30, 100, 300)),
     "Daten (gemessene Eingabe); Bestand gibt keine Gravitonmasse",
     "per Konstruktion"),
    ("(v) Bestandsgeschwindigkeiten",
     "1.30 ... 3.31 alle ausgeschlossen (v-1 ~ 0.3-2.3 gegen 7e-16)",
     "aus Abbildungen/Frame-Zahlen",
     "nein (14-16 Groessenordnungen)"),
    ("(v) Bestandsmassen-Skalen",
     "H0 (1.4e-33 eV), sqrt(Lambda) (2.1e-33), H0*beta (7.9e-34): v-1 ~ 1e-42 erlaubt; Planck-Masse ausgeschlossen",
     "H0 und Lambda gemessen (Eingabe); Omega_m = beta^2 liefert H0*sqrt(1-beta^2)",
     "H0-Skalen ja; Planck nein"),
]
w1 = 30
for nm, res, src, gw in rows:
    print(f"* {nm}\n    Ergebnis      : {res}\n    Bestand/gesetzt: {src}\n    GW170817      : {gw}")

print("\nEnde k640.")
