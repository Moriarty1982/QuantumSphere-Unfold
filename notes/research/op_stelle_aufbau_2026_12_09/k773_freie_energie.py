# k773 — Freie Energie der Stelle bei endlicher Besetzung: Minimum in eta?
# Erkundung, NICHT BLIND (Zielwert eta = 0.6175 bekannt).
#
# Nach k771 (Nullpunktsenergie streng monoton in eta, kein Extremum) prueft
# k773 den zweiten Monotonie-Brecher aus dem README-Entwurf: die freie Energie
#   F(eta) = tau * sum_i ln(2 sinh(omega_i / (2 tau)))
# der gekoppelten Normalmoden gegen die unkoppelten Moden, bei fester
# dimensionloser Temperatur tau = 1/(beta * omega_T). Moden wie in k771:
#   Variante a) direkte Kopplung M-T (omega_M = cosh 2 eta, omega_T = 1)
#   Variante b) Vermittler V nach k185 (omega_V^2 = 2 sinh 2 eta, m = 1),
#               Kopplung eps an M und T
#
# Vorab festgelegte tau-Liste (vor der Auswertung fixiert, README):
#   tau/omega_T in {0.1, 0.3, 1, 3};  eps/omega_T^2 aus der k771-Liste.

import numpy as np

ETA_TARGET = 0.6175
ETA_GRID = np.linspace(1e-4, 2.5, 5001)
TAUS = [0.1, 0.3, 1.0, 3.0]
EPS_VORAB = [0.5, 2/3, 0.75, 1.0, 1.25, 1.5, 2.0,
             np.log(2), 2*np.log(2), np.log(3), np.log(4),
             np.sqrt(2), np.sqrt(3), np.pi/2, 5/3]


def gamma_L(eta):
    return np.cosh(2 * eta)


def moden(eta, eps, variant):
    wT = 1.0
    wM = gamma_L(eta)
    if variant == 'a':
        K = np.array([[wM**2, eps], [eps, wT**2]])
        bare = [wM, wT]
    else:
        wV2 = 2.0 * np.sinh(2 * eta)
        K = np.array([[wM**2, eps, eps],
                      [eps,   wT**2, 0.0],
                      [eps,   0.0,  wV2]])
        bare = [wM, wT, np.sqrt(max(wV2, 0.0))]
    ev = np.linalg.eigvalsh(K)
    if ev[0] < -1e-10:
        return None, bare
    return np.sqrt(np.clip(ev, 0.0, None)), bare


def F(omega, tau):
    omega = np.asarray(omega, dtype=float)
    return tau * np.sum(np.log(2 * np.sinh(omega / (2 * tau))))


def dF(eta, eps, tau, variant):
    w, bare = moden(eta, eps, variant)
    if w is None:
        return np.nan
    return F(w, tau) - F(np.array(bare), tau)


print("k773 - Freie Energie der Stelle bei endlicher Besetzung")
print(f"eta_target = {ETA_TARGET};  tau-Liste vorab: {TAUS}")
print()

for variant, name in [('a', 'a) direkte Kopplung M-T'),
                      ('b', 'b) Vermittler V nach k185, m = 1')]:
    print(f"=== Variante {name} ===")
    print(f"{'tau/wT':>7} {'eps/wT^2':>9} | {'Extremstellen (eta, Typ)':>40} | {'dF am Minimum':>13}")
    funde = []
    for tau in TAUS:
        for eps in EPS_VORAB:
            f = np.array([dF(e, eps, tau, variant) for e in ETA_GRID])
            for i in range(1, len(f) - 1):
                if np.isnan(f[i]) or np.isnan(f[i-1]) or np.isnan(f[i+1]):
                    continue
                d1, d2 = f[i] - f[i-1], f[i+1] - f[i]
                if d1 * d2 < 0:
                    a, b, c = f[i-1], f[i], f[i+1]
                    eta_star = ETA_GRID[i] + 0.5 * (a - c) / (a - 2*b + c)
                    typ = 'min' if b < a and b < c else 'max'
                    if 1e-3 < eta_star < 2.5:
                        funde.append((tau, eps, eta_star, typ, b))
    if not funde:
        print("  keine inneren Extremstellen in der gesamten tau-eps-Wolke")
    else:
        for tau, eps, eta_star, typ, val in funde:
            marke = "  <== nahe eta_target" if abs(eta_star - ETA_TARGET) < 0.02 else ""
            print(f"{tau:7.2f} {eps:9.4f} | {eta_star:18.4f} {typ:>21} | {val:13.6f}{marke}")
        naehe = min(funde, key=lambda t: abs(t[2] - ETA_TARGET))
        print(f"-> naechste Extremstelle bei eta = {naehe[2]:.4f} "
              f"(tau = {naehe[0]}, eps = {naehe[1]:.4f}, {naehe[3]}); "
              f"Abstand zu eta_target: {abs(naehe[2]-ETA_TARGET):.4f}")
    print()
