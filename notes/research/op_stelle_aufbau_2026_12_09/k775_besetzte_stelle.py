# k775 — Besetzte Stelle: N_V Quanta im Vermittler als gegenlaeufige Groesse
# Erkundung, NICHT BLIND (Zielwert eta = 0.6175 bekannt).
#
# Nach k771/k773/k774 bleibt als letzter Kandidat der Oszillator-Klasse die
# BESETZUNG: Die Stelle traegt N_V feste Quanta im Vermittler-Modus (Kondensat,
# Kandidat I4). Ihre Energie N_V * omega_V(eta) wächst mit eta und wirkt damit
# gegenlaeufig zu E_int (das sich von unten an 0 naehert):
#
#   E(eta; N_V, eps) = E_int(eta; eps) + N_V * omega_V_eff(eta)
#
# Zwei Lesarten von omega_V_eff (vorab festgelegt, README):
#   (i)  nackter Vermittler: omega_V = sqrt(2 sinh(2 eta))  (m = omega_T)
#   (ii) vermessen: der Eigenwert mit groesstem V-Anteil (Moden-Tracking
#        ueber Eigenvektor-Overlap mit der V-Richtung)
#
# Fragen:
#   1. Gibt es innere Minima von E(eta)?  (k771 sagte voraus: ja, weil der
#      BesetzungsTerm nach +unendlich laeuft, E_int aber negativ bleibt.)
#   2. Welches (N_V, eps) legt das Minimum auf eta_target?
#   3. Ist N_V natuerlich?  Vorab festgelegte N_V-Liste (README):
#      kleine ganze Zahlen {1,2,3,4,5,6,8,10}; eps aus der k771-Liste
#      (nur stabile Werte, H74: 2 eps < sinh^2(2 eta)).

import numpy as np

ETA_TARGET = 0.6175
ETA_GRID = np.linspace(1e-3, 3.0, 6001)
NV_LIST = [1, 2, 3, 4, 5, 6, 8, 10]
EPS_LIST = [0.5, 2/3, 0.75, 1.0, 1.25, 1.5, 2.0,
            np.log(2), 2*np.log(2), np.log(3), np.log(4),
            np.sqrt(2), np.sqrt(3), np.pi/2, 5/3]


def gamma_L(eta):
    return np.cosh(2 * eta)


def omega_V_bare(eta):
    return np.sqrt(2.0 * np.sinh(2 * eta))


def system(eta, eps):
    """Eigenwerte und Eigenvektoren der gekoppelten 3x3-Matrix (Variante b)."""
    wT = 1.0
    wM = gamma_L(eta)
    wV2 = 2.0 * np.sinh(2 * eta)
    K = np.array([[wM**2, eps, eps],
                  [eps,   wT**2, 0.0],
                  [eps,   0.0,  wV2]])
    ev, evec = np.linalg.eigh(K)
    return ev, evec


def E_int(eta, eps):
    ev, _ = system(eta, eps)
    if ev[0] < -1e-10:
        return np.nan
    bare = [gamma_L(eta), 1.0, omega_V_bare(eta)]
    return 0.5 * np.sqrt(np.clip(ev, 0.0, None)).sum() - 0.5 * sum(bare)


def omega_V_getrackt(eta, eps):
    """Eigenwert mit groesstem V-Anteil (dritte Komponente der Eigenvektoren)."""
    ev, evec = system(eta, eps)
    if ev[0] < -1e-10:
        return np.nan
    v_gewichte = evec[2, :] ** 2
    i = int(np.argmax(v_gewichte))
    if ev[i] < 0:
        return np.nan
    return np.sqrt(ev[i])


def E_gesamt(eta, eps, nv, lesung):
    base = E_int(eta, eps)
    if np.isnan(base):
        return np.nan
    if lesung == 'i':
        return base + nv * omega_V_bare(eta)
    w = omega_V_getrackt(eta, eps)
    if np.isnan(w):
        return np.nan
    return base + nv * w


def minima(eps, nv, lesung):
    f = np.array([E_gesamt(e, eps, nv, lesung) for e in ETA_GRID])
    out = []
    for i in range(1, len(f) - 1):
        if np.isnan(f[i]) or np.isnan(f[i-1]) or np.isnan(f[i+1]):
            continue
        d1, d2 = f[i] - f[i-1], f[i+1] - f[i]
        if d1 * d2 < 0:
            a, b, c = f[i-1], f[i], f[i+1]
            eta_star = ETA_GRID[i] + 0.5 * (a - c) / (a - 2*b + c)
            typ = 'min' if b < a and b < c else 'max'
            if 1e-3 < eta_star < 3.0:
                out.append((eta_star, typ, b))
    return out


print("k775 - Besetzte Stelle: N_V Quanta im Vermittler")
print(f"eta_target = {ETA_TARGET};  omega_V(target) = {omega_V_bare(ETA_TARGET):.6f}")
print(f"vorab: N_V aus {NV_LIST}, eps aus {len(EPS_LIST)} Werten (stabile only)")
print()

for lesung in ['i', 'ii']:
    print(f"=== Lesung ({lesung}): omega_V_eff = "
          + ("nackter Vermittler sqrt(2 sinh 2 eta)" if lesung == 'i'
             else "vermessener V-Eigenwert (Moden-Tracking)") + " ===")
    treffer = []
    for eps in EPS_LIST:
        for nv in NV_LIST:
            for (eta_star, typ, val) in minima(eps, nv, lesung):
                if typ == 'min':
                    d = abs(eta_star - ETA_TARGET)
                    marke = "  <== nahe eta_target" if d < 0.02 else ""
                    if d < 0.05:
                        treffer.append((eps, nv, eta_star, val, d))
                        print(f"  eps = {eps:.4f}, N_V = {nv:2d}: Minimum bei "
                              f"eta = {eta_star:.4f} (Abstand {d:.4f}){marke}")
    if not treffer:
        print("  kein (eps, N_V)-Paar mit Minimum nahe eta_target")
        # Diagnose: wo sitzen die Minima ueberhaupt? (kleinster Abstand)
        best = None
        for eps in EPS_LIST:
            for nv in NV_LIST:
                for (eta_star, typ, val) in minima(eps, nv, lesung):
                    if typ == 'min':
                        d = abs(eta_star - ETA_TARGET)
                        if best is None or d < best[4]:
                            best = (eps, nv, eta_star, val, d)
        if best:
            print(f"  naechstliegendes Minimum: eps = {best[0]:.4f}, N_V = {best[1]}, "
                  f"eta = {best[2]:.4f}, Abstand {best[4]:.4f}")
    print()
