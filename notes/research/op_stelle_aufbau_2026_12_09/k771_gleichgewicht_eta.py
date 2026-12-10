# k771 — A1 direkt: hat die Kopplungsenergie der Stelle ein Extremum in eta?
# Erkundung, NICHT BLIND (Zielwert eta = 0.6175 aus der Datenpaarung H98 bekannt).
#
# Frage (aus op_mediator_profile_2026_11_18, "A1 direkt"):
#   Gibt es im Bestand eine Groesse, die eta als Gleichgewicht festlegt,
#   etwa ein Extremum der Kopplungsenergie bei verstimmten Spektren (A3)?
#
# Aufbau der Stelle (Minimalmodell, Einheiten: omega_T = 1, d.h. ln 2 * T_H):
#   - M-Mode:   omega_M = gamma_L = cosh(2 eta)   (Auslesefrequenz-Notiz 17.11.: omega_M/omega_T = gamma_L)
#   - T-Mode:   omega_T = 1
#   - Variante (a): direkte Kopplung M-T mit eps (H74-Situation)
#   - Variante (b): Vermittler V nach k185-Kinematik, omega_V^2 = 2 m^2 sinh(2 eta), m = omega_T,
#                   Kopplungen eps an M und T (eigener Zustand zwischen den Sektoren)
#   Kopplungsenergie E_int(eta) = E_Nullpunkt(gekoppelt) - 1/2 Summe omega_i (unkoppelt).
#
# Vorab festgelegte Vergleichsliste fuer eps/omega_T^2 (vor der Auswertung fixiert,
# in README notiert): [1/2, 2/3, 3/4, 1, 5/4, 3/2, 2, ln 2, 2 ln 2, ln 3, ln 4,
#                      sqrt(2), sqrt(3), pi/2, 5/3]

import numpy as np

ETA_TARGET = 0.6175          # aus gamma_L = 1.8647 (Datenpaarung H98), NICHT blind
EPS_GRID = np.logspace(-3, 1.3, 60)   # eps/omega_T^2
ETA_GRID = np.linspace(1e-4, 2.5, 5001)

# Vorab fixierte Vergleichsliste (identisch zur README):
VORAB = [0.5, 2/3, 0.75, 1.0, 1.25, 1.5, 2.0,
         np.log(2), 2*np.log(2), np.log(3), np.log(4),
         np.sqrt(2), np.sqrt(3), np.pi/2, 5/3]


def gamma_L(eta):
    return np.cosh(2 * eta)


def e_int(eta, eps, variant):
    """Kopplungsenergie E_int bei gegebenem eta und eps."""
    wT = 1.0
    wM = gamma_L(eta)
    if variant == 'a':                       # direkte Kopplung M-T
        K = np.array([[wM**2, eps],
                      [eps,   wT**2]])
        bare = [wM, wT]
    elif variant == 'b':                     # Vermittler V (k185), m = 1
        wV2 = 2.0 * np.sinh(2 * eta)
        K = np.array([[wM**2, eps, eps],
                      [eps,   wT**2, 0.0],
                      [eps,   0.0,  wV2]])
        bare = [wM, wT, np.sqrt(max(wV2, 0.0))]
    else:
        raise ValueError(variant)
    ev = np.linalg.eigvalsh(K)
    if ev[0] < -1e-10:
        return np.nan                        # instabiler Bereich (negative Mode)
    return 0.5 * np.sqrt(np.clip(ev, 0.0, None)).sum() - 0.5 * sum(bare)


def extrema(variant, eps):
    """Innere Extremstellen von E_int(eta) auf dem Gitter."""
    f = np.array([e_int(e, eps, variant) for e in ETA_GRID])
    out = []
    for i in range(1, len(f) - 1):
        if np.isnan(f[i]) or np.isnan(f[i-1]) or np.isnan(f[i+1]):
            continue
        d1, d2 = f[i] - f[i-1], f[i+1] - f[i]
        if d1 * d2 < 0:                      # Vorzeichenwechsel der Ableitung
            # Parabelschritt fuer die Lage
            a, b, c = f[i-1], f[i], f[i+1]
            eta_star = ETA_GRID[i] + 0.5 * (a - c) / (a - 2*b + c)
            typ = 'min' if (b < a and b < c) else 'max'
            out.append((eta_star, typ, b))
    return out


def eps_fuer_eta(variant, eta_target):
    """eps, dessen inneres Extremum bei eta_target liegt (Bisektion ueber die
    tiefste innere Extremstelle), sonst nan."""
    def abstand(eps):
        ex = extrema(variant, eps)
        ex = [e for e in ex if 1e-3 < e[0] < 2.5]
        if not ex:
            return np.nan, None
        naehe = min(ex, key=lambda e: abs(e[0] - eta_target))
        return naehe[0] - eta_target, naehe
    lo, hi = 1e-3, 20.0
    f_lo, _ = abstand(lo)
    if np.isnan(f_lo):
        return np.nan, None
    # Ist eta_target ueberhaupt erreichbar?  eps-Sweep nach der Extremstelle.
    sweep = []
    for eps in EPS_GRID:
        d, _ = abstand(eps)
        if not np.isnan(d):
            sweep.append((eps, d))
    best = min(sweep, key=lambda t: abs(t[1])) if sweep else (np.nan, None)
    if abs(best[1]) > 5e-3:
        return best[0], best[1]              # naechste erreichbare Stelle
    # Bisektion auf den Durchgang
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        d, ex = abstand(mid)
        if np.isnan(d):
            lo = mid
            continue
        if d > 0:
            lo = mid
        else:
            hi = mid
        if hi - lo < 1e-6:
            break
    d, ex = abstand(0.5 * (lo + hi))
    return 0.5 * (lo + hi), ex


def stabilitaet(eta, eps):
    """H74: stabil, solange 2 eps < |omega_M^2 - omega_T^2| = sinh^2(2 eta)."""
    return 2 * eps < np.sinh(2 * eta) ** 2


print("k771 - A1 direkt: Extremum der Kopplungsenergie in eta")
print(f"eta_target = {ETA_TARGET}  (gamma_L = {gamma_L(ETA_TARGET):.6f})")
print(f"eta_grid: {ETA_GRID[0]}..{ETA_GRID[-1]}, {len(ETA_GRID)} Punkte; "
      f"eps/omega_T^2: {EPS_GRID[0]:.4g}..{EPS_GRID[-1]:.4g}")
print()

for variant, name in [('a', 'a) direkte Kopplung M-T (H74)'),
                      ('b', 'b) Vermittler V nach k185, omega_V^2 = 2 sinh(2 eta), m = 1')]:
    print(f"=== Variante {name} ===")
    print(f"{'eps/wT^2':>10} | {'Extremstellen (eta, Typ)':>44} | {'stabil (H74) bei Extremum':>26}")
    belegt = []
    for eps in VORAB + [EPS_GRID[0], EPS_GRID[-1]]:
        if eps in belegt:
            continue
        belegt.append(eps)
        ex = extrema(variant, eps)
        ex = [e for e in ex if 1e-3 < e[0] < 2.5]
        if not ex:
            print(f"{eps:10.4f} | {'keine innere Extremstelle':>44} | -")
        else:
            zs = ", ".join(f"{e[0]:.4f} {e[1]}" for e in ex[:4])
            st = ["ja" if stabilitaet(e[0], eps) else "NEIN" for e in ex[:4]]
            print(f"{eps:10.4f} | {zs:>44} | {'/'.join(st):>26}")
    eps_star, ex_star = eps_fuer_eta(variant, ETA_TARGET)
    if ex_star is None or np.isnan(eps_star):
        print(f"-> Kein eps mit Extremum bei eta_target gefunden.")
    else:
        st = "ja" if stabilitaet(ex_star[0], eps_star) else "NEIN"
        print(f"-> eps* = {eps_star:.6f} legt Extremum ({ex_star[1]}) bei "
              f"eta = {ex_star[0]:.6f}; H74-stabil: {st}")
        dmin = min(abs(eps_star - v) for v in VORAB)
        print(f"   Abstand zur naechsten vorab festgelegten Groesse: {dmin:.4f}")
    print()

# Richtungssinn: Monotonie-Check Variante (a) bei kleinem eps
print("=== Monotonie-Check Variante a, eps = 1e-3 ===")
f = [e_int(e, 1e-3, 'a') for e in ETA_GRID[::250]]
d = np.diff(f)
print("Vorzeichenwechsel der Aenderung:", np.sum(d[:-1] * d[1:] < 0),
      "(0 = streng monoton)")
