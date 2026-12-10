# k774 — Umkehrfrage: welche laufende Kopplung eps(eta) bricht die Monotonie?
# Erkundung, NICHT BLIND (Zielwert eta = 0.6175 bekannt).
#
# NACHTRAG 10.12.2026 (Korrektur + blinde Gegenprobe):
#   Der Parabelschritt in extrema_familie() ist um den Faktor dEta korrigiert
#   (fehlte im Original; Korrektur nach PR #899; historische Ausgaben im
#   run/-Ordner). Die korrigierten F2-Minima (Variante b) wurden am 10.12.2026
#   durch eine blinde, unabhaengige Wolfram-Probe (ChatGPT-Connector
#   wolfram.WolframLanguageEvaluator, stetige Minimierung ohne Grid-Scan, ohne
#   Nennung von Erwartungswerten) bestaetigt: eta = 1,73413 (c=1/2), 1,59734
#   (c=2/3), 1,43476 (c=3/4), 1,55912 (c=ln 2); Variante a: keine inneren
#   Minima.
#
# Nach k771/k773 steht fest: Bei konstantem eps gibt es kein Extremum von
# E_int(eta). Die Stelle braucht eine zweite, gegenlaeufig eta-abhaengige
# Groesse. k774 beantwortet die Umkehrfrage dreistufig:
#
#   1. Anforderungsprofil: Welcher Slope eps'(eta) ist noetig, damit
#      dE_int/deta = 0 gilt?  (Vektorfeld der Nullkline, unabhaengig von
#      einer konkreten Familie.)  Teilantwort aus k771-Argument: eps' > 0,
#      die Kopplung muss mit eta WACHSEN.
#   2. Familien (vorab festgelegt, README):
#        F1: eps(eta) = c * 2 sinh(2 eta)      (k185-Skala, m = omega_T)
#        F2: eps(eta) = c * cosh(2 eta)        (M-Skala)
#        F3: eps(eta) = c * cosh^2(2 eta)      (M-Skala quadratisch)
#      Fuer jede Familie: Gibt es c mit innerem Minimum von
#      E_int(eta; eps_c(eta)), und welches c legt es auf eta_target?
#   3. c* gegen die vorab festgelegte Liste vergleichen.
#
# Vorab festgelegte c-Liste (README, vor Auswertung):
#   c in {1/2, 2/3, 3/4, 1, 5/4, 3/2, 5/3, 4/3, 2, ln 2, 2 ln 2, ln 3, sqrt 2, sqrt 3, pi/2}

import numpy as np

ETA_TARGET = 0.6175
ETA_GRID = np.linspace(1e-4, 2.5, 5001)
C_VORAB = [0.5, 2/3, 0.75, 1.0, 1.25, 1.5, 5/3, 4/3, 2.0,
           np.log(2), 2*np.log(2), np.log(3), np.sqrt(2), np.sqrt(3), np.pi/2]


def gamma_L(eta):
    return np.cosh(2 * eta)


def bare_moden(eta, variant):
    wT = 1.0
    wM = gamma_L(eta)
    if variant == 'a':
        return [wM, wT]
    return [wM, wT, np.sqrt(2.0 * np.sinh(2 * eta))]


def E_int(eta, eps, variant):
    wT = 1.0
    wM = gamma_L(eta)
    if variant == 'a':
        K = np.array([[wM**2, eps], [eps, wT**2]])
    else:
        wV2 = 2.0 * np.sinh(2 * eta)
        K = np.array([[wM**2, eps, eps],
                      [eps,   wT**2, 0.0],
                      [eps,   0.0,  wV2]])
    ev = np.linalg.eigvalsh(K)
    if ev[0] < -1e-10:
        return np.nan
    return 0.5 * np.sqrt(np.clip(ev, 0.0, None)).sum() - 0.5 * sum(bare_moden(eta, variant))


# ---------- Stufe 1: Nullkline eps'_req(eta, eps) ----------
def nullkline(eta, eps, variant, d=1e-5):
    dE_deta = (E_int(eta + d, eps, variant) - E_int(eta - d, eps, variant)) / (2 * d)
    dE_deps = (E_int(eta, eps + d * eps if eps > d else eps + d, variant)
               - E_int(eta, max(eps - d * eps, 1e-9), variant)) / (2 * d * eps if eps > d else 2 * d)
    if np.isnan(dE_deta) or np.isnan(dE_deps) or dE_deps == 0:
        return np.nan
    return -dE_deta / dE_deps


print("k774 - Umkehrfrage: laufende Kopplung eps(eta) gegen die Monotonie")
print(f"eta_target = {ETA_TARGET}")
print()
print("=== Stufe 1: Nullkline eps'_req(eta, eps) (Variante a | b) ===")
print(f"{'eta':>7} {'eps':>8} | {'eps\'_req (a)':>14} | {'eps\'_req (b)':>14}")
for eta in [0.3, 0.6175, 1.0, 1.5]:
    for eps in [0.5, 1.0, 2.0]:
        na = nullkline(eta, eps, 'a')
        nb = nullkline(eta, eps, 'b')
        print(f"{eta:7.4f} {eps:8.3f} | {na:14.4f} | {nb:14.4f}")
print()

# ---------- Stufe 2: Familien ----------
FAMILIEN = {
    'F1: eps = c*2 sinh(2 eta)':   lambda eta, c: c * 2.0 * np.sinh(2 * eta),
    'F2: eps = c*cosh(2 eta)':     lambda eta, c: c * gamma_L(eta),
    'F3: eps = c*cosh^2(2 eta)':   lambda eta, c: c * gamma_L(eta) ** 2,
}


def extrema_familie(variant, fam, c):
    f = np.array([E_int(e, fam(e, c), variant) for e in ETA_GRID])
    out = []
    for i in range(1, len(f) - 1):
        if np.isnan(f[i]) or np.isnan(f[i-1]) or np.isnan(f[i+1]):
            continue
        d1, d2 = f[i] - f[i-1], f[i+1] - f[i]
        if d1 * d2 < 0:
            a, b, cc = f[i-1], f[i], f[i+1]
            # Korrektur (PR #899): Parabelvertex mit Gitterabstand dEta —
            # im Original fehlte dieser Faktor.
            dEta = ETA_GRID[1] - ETA_GRID[0]
            eta_star = ETA_GRID[i] + dEta * 0.5 * (a - cc) / (a - 2*b + cc)
            typ = 'min' if b < a and b < cc else 'max'
            if 1e-3 < eta_star < 2.5:
                out.append((eta_star, typ))
    return out


print("=== Stufe 2: Familien-Scan (innere Minima je c) ===")
for variant in ['a', 'b']:
    print(f"--- Variante {variant} ---")
    for famname, fam in FAMILIEN.items():
        funde = []
        for c in C_VORAB:
            ex = extrema_familie(variant, fam, c)
            mins = [e for e in ex if e[1] == 'min']
            if mins:
                funde.append((c, mins))
        if not funde:
            print(f"  {famname}: keine inneren Minima in der gesamten c-Liste")
        else:
            for c, mins in funde:
                zs = ", ".join(f"eta={e[0]:.4f}" for e in mins[:3])
                marke = "  <== nahe eta_target" if any(abs(e[0] - ETA_TARGET) < 0.02 for e in mins) else ""
                print(f"  {famname}, c = {c:.4f}: Minimum bei {zs}{marke}")
print()

# ---------- Stufe 3: c* fuer Minimum auf eta_target ----------
print("=== Stufe 3: c* mit Minimum auf eta_target (Bisektion ueber c) ===")


def naehestes_minimum(variant, fam, c):
    ex = [e for e in extrema_familie(variant, fam, c) if e[1] == 'min']
    if not ex:
        return np.nan
    return min(e[0] for e in ex)


for variant in ['a', 'b']:
    for famname, fam in FAMILIEN.items():
        def abstand(c):
            e = naehestes_minimum(variant, fam, c)
            return e - ETA_TARGET if not np.isnan(e) else np.nan
        sweep = [(c, abstand(c)) for c in np.logspace(-2, 2, 80)]
        sweep = [(c, d) for c, d in sweep if not np.isnan(d)]
        if not sweep:
            print(f"  Variante {variant}, {famname}: kein Minimum erreichbar")
            continue
        best = min(sweep, key=lambda t: abs(t[1]))
        if abs(best[1]) > 5e-3:
            print(f"  Variante {variant}, {famname}: naechstes Minimum eta = "
                  f"{best[0] and ETA_TARGET + best[1]:.4f} bei c = {best[0]:.4f} "
                  f"(Abstand {abs(best[1]):.4f} zu eta_target)")
            continue
        lo = max(c for c, d in sweep if d <= 0) if any(d <= 0 for _, d in sweep) else best[0]
        hi = min(c for c, d in sweep if d > 0) if any(d > 0 for _, d in sweep) else best[0]
        for _ in range(50):
            mid = 0.5 * (lo + hi)
            d = abstand(mid)
            if np.isnan(d):
                lo = mid
                continue
            if d > 0:
                hi = mid
            else:
                lo = mid
            if hi - lo < 1e-8:
                break
        c_star = 0.5 * (lo + hi)
        dmin = min(abs(c_star - v) for v in C_VORAB)
        naechster = min(C_VORAB, key=lambda v: abs(v - c_star))
        print(f"  Variante {variant}, {famname}: c* = {c_star:.6f} "
              f"(naechster vorab-Wert {naechster:.4f}, Abstand {dmin:.4f})")
