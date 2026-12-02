"""k571 (Test H344): Zwei Arme am Mittelpunkt vorbei - Ablenkwinkel aus dem Bestand.
Vorab: Vorab_H344_Zwei_Arme_Ablenkung.md (Commit 4ddd551).
Teil A (K-a): Ablenkung von Null- und zeitartigen Geodaeten im isotropen PPN-Feld (erste Ordnung, Parameter gamma)
              und exakt in Schwarzschild (Bahngleichung); Vergleich mit b*delta/(2m) = 1/v^2 + gamma.
Teil B (K-b): Skalar-Tensor (Einstein-Rahmen m~, Skalar mit Kopplung alpha, Materie an A^2 g~, A = exp(alpha phi)):
              Jordan-Metrik, Kepler-Masse, PPN gamma(alpha); Licht im Jordan- und Einstein-Rahmen numerisch.
Teil C (K-c): Halbachsen-Lesart symbolisch (sympy): Zeitanteil a, Raumanteil b, b/a = mu = v^2.
Aufruf: python k571_test_h344.py > k571_out.txt
"""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

BETA = 0.5494056  # beta_sym (Zaehlpostulat), nur als eine Probengeschwindigkeit


def ablenkung_metrik(Afun, Bfun, m, v, b=1.0, L=4e4):
    """Geodaete in ds^2 = -A(r) dt^2 + B(r) (dx^2 + dy^2); Hamilton-Form, Masse 1 (zeitartig) oder 0 (v = 1).
    Start bei x = -L, y = b mit Impuls in +x; Ende bei x = +L; Rueckgabe Winkel der Endrichtung (Ablenkung zur Masse hin > 0).
    Startimpuls aus der Massenschale bei r = sqrt(L^2+b^2) berechnet; Restfehler O(m b/L) wird durch Fit 1/L entfernt."""
    def rhs(s, y):
        x, yy, px, py = y
        r = np.hypot(x, yy)
        A, B = Afun(r, m), Bfun(r, m)
        dA, dB = (Afun(r * (1 + 1e-7), m) - Afun(r * (1 - 1e-7), m)) / (2e-7 * r), (Bfun(r * (1 + 1e-7), m) - Bfun(r * (1 - 1e-7), m)) / (2e-7 * r)
        p2 = px * px + py * py
        # H = 1/2 [ -E^2/A + p^2/B ];  dH/dr = 1/2 [ E^2 dA/A^2 - p^2 dB/B^2 ]
        dHdr = 0.5 * (E * E * dA / A**2 - p2 * dB / B**2)
        return [px / B, py / B, -dHdr * x / r, -dHdr * yy / r]
    if v < 1:
        E = 1 / np.sqrt(1 - v * v)
        msq = 1.0
    elif v > 1:  # raumartige Geodaete (Tachyon-Sonde), Massenquadrat -1
        E = 1 / np.sqrt(v * v - 1)
        msq = -1.0
    else:
        E, msq = 1.0, 0.0
    r0 = np.hypot(L, b)
    # Massenschale bei r0: -E^2/A + p^2/B = -msq
    p0 = np.sqrt(Bfun(r0, m) * (E * E / Afun(r0, m) - msq))
    ev = lambda s, y: y[0] - L
    ev.terminal, ev.direction = True, 1
    sol = solve_ivp(rhs, [0, 10 * L * Bfun(r0, m) / p0], [-L, b, p0, 0.0], events=ev, rtol=1e-12, atol=1e-13, method="DOP853")
    px, py = sol.y_events[0][0][2], sol.y_events[0][0][3]
    return -np.arctan2(py, px)


def ablenkung_endlich_L(Afun, Bfun, m, v, b=1.0):
    # Richardson in 1/L: Abschneidefehler ~ c/L
    d1 = ablenkung_metrik(Afun, Bfun, m, v, b, L=2e4)
    d2 = ablenkung_metrik(Afun, Bfun, m, v, b, L=4e4)
    return 2 * d2 - d1


def ppn(gamma):
    return (lambda r, m: 1 - 2 * m / r), (lambda r, m: 1 + 2 * gamma * m / r)


def schwarzschild_bahn(m, v, b=1.0):
    """exakt: u'' + u = m/h^2 + 3 m u^2 (zeitartig, h = Drehimpuls je Masse = E v b) bzw. u'' + u = 3 m u^2 (Licht)."""
    if v < 1:
        E = 1 / np.sqrt(1 - v * v)
        h = E * v * b
        src = lambda u: m / h**2 + 3 * m * u * u
    elif v > 1:  # raumartig: Vorzeichen des Massenterms gekippt
        E = 1 / np.sqrt(v * v - 1)
        h = E * v * b
        src = lambda u: -m / h**2 + 3 * m * u * u
    else:
        src = lambda u: 3 * m * u * u
    ev = lambda phi, y: y[0]
    ev.terminal, ev.direction = True, -1
    s = solve_ivp(lambda phi, y: [y[1], src(y[0]) - y[0]], [0, 4 * np.pi], [0.0, 1.0 / b], events=ev, rtol=1e-12, atol=1e-14, first_step=1e-7)
    return s.t_events[0][0] - np.pi


print("== Teil A (K-a): b*delta/(2m) gegen 1/v^2 + gamma, m/b = 1e-4 ==")
m = 1e-4
maxrel = 0.0
for gamma, name in ((1.0, "ART (gamma = 1)"), (0.0, "Newton (gamma = 0)"), (-1.0, "skalar/Nordstroem (gamma = -1)")):
    A, B = ppn(gamma)
    for v in (0.3, BETA, 0.8, 1.0):
        d = ablenkung_endlich_L(A, B, m, v)
        soll = 1 / v**2 + gamma
        num = d / (2 * m)
        rel = abs(num - soll) / abs(soll) if soll != 0 else abs(num - soll)
        maxrel = max(maxrel, rel)
        print(f"  {name:32s} v = {v:.4f}: numerisch {num: .6f}, Formel {soll: .6f}, Abweichung {rel:.2e}{' (absolut)' if soll == 0 else ''}")
print(f"  groesste Abweichung Teil A (PPN): {maxrel:.2e}")
print("  Schwarzschild exakt (Bahngleichung):")
for v in (0.3, BETA, 0.8, 1.0):
    d = schwarzschild_bahn(m, v)
    print(f"    v = {v:.4f}: b*delta/(2m) = {d/(2*m):.6f}, 1/v^2 + 1 = {1/v**2+1:.6f}, rel. {abs(d/(2*m)-(1/v**2+1))/(1/v**2+1):.2e}")
print("  Licht: Zeitanteil (g_00) = 2m/b, Raumanteil (g_ij) = 2 gamma m/b; Anteil Raum/Zeit = gamma v^2.")

print("\n== Teil B (K-b): Skalar-Tensor, Einstein-Rahmen m~ = 1e-4 ==")
r_, mt, al = sp.symbols("r mt alpha", positive=True)
phi = -al * mt / r_                       # Skalar der Quelle (Ladung alpha m~)
A2 = sp.series(sp.exp(2 * al * phi), mt, 0, 2).removeO()
g00_J = sp.expand(sp.series(-(1 - 2 * mt / r_) * A2, mt, 0, 2).removeO())
gij_J = sp.expand(sp.series((1 + 2 * mt / r_) * A2, mt, 0, 2).removeO())
mK = sp.simplify(sp.diff(g00_J, mt) * r_ / 2 * mt)
gam = sp.simplify(sp.diff(gij_J, mt) * r_ / 2 * mt / mK)
print(f"  Jordan g_00 = {g00_J},  g_ij = {gij_J}")
print(f"  Kepler-Masse m_K = {mK},  PPN gamma = {gam}")
print(f"  Licht je Kepler-Masse: (1+gamma)/2 * 4 m_K/b = {sp.simplify((1+gam)/2*4*mK)}/b  (= 4 m~/b)")
for a in (0.0, 0.1, 0.3, 1.0):
    mk = 1e-4 * (1 + a * a)
    g = (1 - a * a) / (1 + a * a)
    AJ, BJ = (lambda r, M, mk=mk: 1 - 2 * mk / r), (lambda r, M, mk=mk, g=g: 1 + 2 * g * mk / r)
    dJ = ablenkung_endlich_L(AJ, BJ, None, 1.0)
    AE, BE = ppn(1.0)
    dE = ablenkung_endlich_L(AE, BE, 1e-4, 1.0)
    print(f"  alpha = {a:.1f}: gamma = {g:.5f}; Licht Jordan {dJ/1e-4:.5f} m~/b, Einstein {dE/1e-4:.5f} m~/b; je Kepler-Masse {dJ/mk:.5f} m_K/b, Formel 4/(1+a^2) = {4/(1+a*a):.5f}")
gm1, sig = 2.1e-5, 2.3e-5
# gamma - 1 = -2 a^2/(1+a^2); 2-sigma-Grenze: |gamma - 1| < gm1 + 2 sig (einseitig nach unten, Skalar macht gamma < 1)
lim = gm1 + 2 * sig
a2 = lim / (2 - lim)
print(f"  Cassini gamma - 1 = (2.1 +- 2.3)e-5: Skalar gibt gamma < 1; 2-sigma-Grenze |gamma-1| < {lim:.1e} => alpha^2 < {a2:.2e}")
print("  direkter Beitrag des Skalars zur Lichtablenkung: 0 (Maxwell konform invariant, Spur T = 0; Null-Geodaeten im Jordan- und Einstein-Rahmen gleich)")

print("\n== Teil C (K-c): Halbachsen-Lesart, b/a = mu = v^2 ==")
a_, v_ = sp.symbols("a v", positive=True)
bb = a_ * v_**2
pref = 2 / v_**2   # 2m/(b v^2), Newton-Anteil, in Einheiten m/b
tab = {
    "grosse Halbachse (a+b)/a": sp.simplify(pref * (a_ + bb) / a_),
    "Kreisradius a/a": sp.simplify(pref * a_ / a_),
    "kleine Halbachse (a-b)/a": sp.simplify(pref * (a_ - bb) / a_),
}
soll = {"ART": 2 * (1 / v_**2 + 1), "Newton": 2 * (1 / v_**2), "Nordstroem": 2 * (1 / v_**2 - 1)}
for (k, ex), (n, s) in zip(tab.items(), soll.items()):
    print(f"  {k:28s} -> {sp.expand(ex)}   {n}: {sp.expand(s)}   Differenz {sp.simplify(ex - s)}   bei v = 1: {ex.subs(v_, 1)}")
# Energiegewichtung statt Amplitude: b^2/a^2 = v^4
ex2 = sp.expand(pref * (1 + v_**4))
print(f"  Energie-Gewichtung (1 + b^2/a^2): {ex2} => gamma_eff = v^2; bei v = 1 gleich ART, bei v = beta_sym gamma_eff = {BETA**2:.5f}")
# Frames des Bestands
for nm, mu in (("R", 0.0), ("M", BETA**2), ("P", 1.0)):
    print(f"  Frame {nm}: mu = {mu:.5f} = v^2 mit v = {np.sqrt(mu):.5f}; (a+b)/a = {1+mu:.5f}, (a-b)/a = {1-mu:.5f}")
# J-Paritaet der Halbachsen: J (a,b) -> (i conj b, i conj a), Betraege tauschen
print("  J-Paritaet: J tauscht |a| und |b|; |a|+|b| ist J-gerade (wie alle Energiegroessen in H159), |a|-|b| ist J-ungerade (wie die Ladung).")
print("  => Ablenkwinkel als J-gerade Groesse = ART-Arm; als J-ungerade Groesse = skalarer Arm (bei P null).")

print("\n== Teil D (Zusatz nach Autorfrage 02.12., nachtraeglich, nicht in der Vorab-Notiz): Tachyon-Sonde v > 1 ==")
print("  Raumartige Geodaete im selben Feld; PPN-Formel b*delta/(2m) = 1/v^2 + gamma gilt auch fuer v > 1.")
for v in (1 / BETA, 2.0, 5.0):
    A, B = ppn(1.0)
    d = ablenkung_endlich_L(A, B, m, v)
    ds = schwarzschild_bahn(m, v)
    print(f"  v = {v:.5f}: PPN numerisch {d/(2*m):.6f}, Schwarzschild exakt {ds/(2*m):.6f}, Formel 1/v^2 + 1 = {1/v**2+1:.6f}  (positiv = zur Masse hin)")
print(f"  T-Frame des Bestands: mu_T = 1/beta_sym^2 = {1/BETA**2:.5f} = v_T^2; grosse Halbachse (a+b)/a = 1 + 1/mu_T... in Einheiten 2m/(b v^2): (1 + v^2) -> b*delta/(2m) = {BETA**2+1:.5f}")
print("  Lesart: eine Tachyon-Sonde wird angezogen (zur Masse hin), schwaecher als Licht; Grenzwert v -> inf: nur Raumanteil 2 gamma m/b.")
