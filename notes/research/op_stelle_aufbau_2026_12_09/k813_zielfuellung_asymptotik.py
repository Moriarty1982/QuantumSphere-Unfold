# -*- coding: utf-8 -*-
"""
k813 — Asymptotik des Ziel-Füllstands: g_n = B(n, 4γ_L/(n+τ)), n → ∞
(v5-r76, Punkt 130).

Anschluss an k812: die Zweig-Suprema g_n wachsen streng monoton
(0.904131 bei n=5 → 0.988402570 bei n=119, alles < 1). k812s Grenzen
notieren: „Trend g_n ↑ lässt asymptotisch g_n → 1 vermuten (n → ∞,
jenseits von N_MAX — nicht untersucht)". k813 misst die Asymptotik:

    g_n = B(n, ε_n) mit ε_n = 4γ_L/(n+τ),  n = 119..1250 (Stichprobe).

An ε_n gilt exakt x_n = γ_L, d. h. η_e(n) = η_t und m_n = γ_L — die
Zielfüllung genau am Zweigrand (k812-Struktur, kein freier Parameter).
Frage: Grenzwert (1?) und Rate (1 − g_n ≈ c·n^(−α)?).

Maschine: dokumentierte k771/k804-Leiter mit den k807/k808-Berichtigungen;
EXAKT-Methode wie k808–k812 (Spaltensummen an den Eintrittspunkten, Ab
analytisch, dps 50). Keine Imports aus k806–k812-Skripten.

Vorab fixiert: Vorab_k813_zielfuellung_asymptotik.md (Commit 38ca7e50,
vor dem Lauf). Protokoll: run/k813_zielfuellung_asymptotik_out.txt
"""
import os
import sys
import math

import sympy as sp
from sympy import Float, sqrt, cosh, sinh, acosh

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_PATH = os.path.join(HERE, "run", "k813_zielfuellung_asymptotik_out.txt")

LINES = []
RESULTS = {}


def out(s=""):
    LINES.append(str(s))
    try:
        print(s)
    except Exception:
        pass


def flush():
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(LINES) + "\n")


def check(name, computed, expected, tol):
    c = sp.Float(str(computed), 60)
    e = sp.Float(str(expected), 60)
    d = abs(c - e)
    ok = d <= tol
    RESULTS[name] = (str(computed), str(expected), tol, ok)
    out(f"  {name}: berechnet={sp.N(c, 12)}  erwartet={expected}  "
        f"|diff|={float(d):.3e}  tol={tol:.1e}  ->  {'PASS' if ok else 'FAIL'}")
    return ok


DPS = 50
N_MAX = 120          # dokumentiertes Leiterende (k811/k812)
N_EXT = 1250         # Stützstellen-Obergrenze dieser Runde (maschinenintern)

eta_t = Float("0.617530", DPS)
tau = Float("-0.719562", DPS)
gamma_L = cosh(2 * eta_t)
s2 = sinh(2 * eta_t)

eps_star_b = sqrt(2 * s2 * gamma_L**2 / (2 * s2 + 1))  # k807 P2


def omega_n(n):
    return 4 / (Float(n, DPS) + tau)


def eta_entry(n, eps):
    x = eps * (Float(n, DPS) + tau) / 4
    if x < 1:
        return None
    return acosh(x) / 2


def pair_eint_m(om, m, eps):
    s = om**2 + m**2
    d = sqrt((om**2 - m**2)**2 + 4 * eps**2)
    lm = (s - d) / 2
    if lm < 0:
        lm = Float(0, DPS)
    return (sqrt((s + d) / 2) + sqrt(lm)) / 2 - (om + m) / 2


def ab_analytic(om, eps):
    M = eps / om
    return (sqrt(om**2 + M**2) - (om + M)) / 2


def B_of(n, eps):
    """B des Intervalls n — EXAKT-Methode (wie k808-k812)."""
    e_n = eta_entry(n, eps)
    e_n1 = eta_entry(n + 1, eps)
    m_n = cosh(2 * e_n)
    m_n1 = cosh(2 * e_n1)
    ab = pair_eint_m(omega_n(n + 1), m_n1, eps)
    s_n1 = ab
    for k in range(1, n + 1):
        s_n1 += pair_eint_m(omega_n(k), m_n1, eps)
    s_n = Float(0, DPS)
    for k in range(1, n + 1):
        s_n += pair_eint_m(omega_n(k), m_n, eps)
    return (s_n1 - ab - s_n) / abs(ab)


def eps_edge(n):
    """Zweigrand-ε: 4γ_L/(n+τ); dort x_n = γ_L, η_e(n) = η_t."""
    return 4 * gamma_L / (Float(n, DPS) + tau)


out("=" * 74)
out("k813 Asymptotik des Ziel-Fuellstands: g_n = B(n, 4*gamma_L/(n+tau)),")
out("n -> unendlich (Stichprobe bis %d) — v5-r76, dps %d, EXAKT-Methode."
    % (N_EXT, DPS))
out("Vorab-Protokoll: Vorab_k813_zielfuellung_asymptotik.md (Commit")
out("38ca7e50, vor dem Lauf).")
out("=" * 74)

# =====================================================================
# V  Prüfungen vor dem Scan
# =====================================================================
out(f"\nV1  k812-Anker (tol 5e-9):")
check("V1a g_119 = B(119, eps_119)", sp.N(B_of(119, eps_edge(119)), DPS),
      "0.988402570270", 5e-9)
check("V1b g_5 trunkiert = B(5, eps*_b)", sp.N(B_of(5, eps_star_b), DPS),
      "0.904131071", 5e-9)

out("\nV2  k811-Link (tol 5e-8):")
check("V2  B(119, 0.2)", sp.N(B_of(119, Float("0.2", DPS)), DPS),
      "0.99910751", 5e-8)

out("\nV3  Ab analytisch == pair_eint am Eintritt (tol 1e-20):")
for eps_s, n in [("0.5", 49), ("1", 20), ("0.0630603", 119)]:
    eps = Float(eps_s, DPS)
    e_n = eta_entry(n, eps)
    tval = pair_eint_m(omega_n(n), cosh(2 * e_n), eps)
    aval = ab_analytic(omega_n(n), eps)
    check(f"V3 eps={eps_s} n={n}", sp.N(tval - aval, DPS), 0, 1e-20)

out("\nV4  Eintrittsfaehigkeit: x_n = eps_n*(n+tau)/4 = gamma_L >= 1"
    " an allen Stuetzstellen:")
ok_all = True
for n in [119, 150, 315, 800, 1250]:
    x = eps_edge(n) * (Float(n, DPS) + tau) / 4
    ok = x >= 1
    ok_all = ok_all and ok
    RESULTS[f"V4 x_{n} = gamma_L"] = (sp.N(x, 12), sp.N(gamma_L, 12), 0, ok)
    out(f"  n={n:4d}: x_n = {sp.N(x, 12)}  (gamma_L = {sp.N(gamma_L, 12)})"
        f"  ->  {'PASS' if ok else 'FAIL'}")

# =====================================================================
# Q1  Brücke n = 119..150 + geometrische Stichprobe
# =====================================================================
out("\nQ1  g_n = B(n, eps_n), eps_n = 4*gamma_L/(n+tau):")
out("    Bruecke n = 119..150 (alle n), dann geometrische Stichprobe:")

samples = []   # (n, g_n als Float für Fit, g_n als sympy für Protokoll)
for n in list(range(119, 151)) + [160, 200, 250, 315, 400, 500, 630, 800,
                                  1000, 1250]:
    g = B_of(n, eps_edge(n))
    samples.append((n, float(g), g))
    out(f"  n={n:5d}:  g_n = {sp.N(g, 12)}   1 - g_n = {sp.N(1 - g, 9)}")
    if n % 10 == 0 or n in (119, 1250):
        flush()   # Zwischenstand sichern

# Monotonie der Stichprobe
viol = sum(1 for i in range(len(samples) - 1)
           if samples[i + 1][1] < samples[i][1])
out(f"\n  Monotonie-Verletzungen in der Stichprobe: {viol}")

# =====================================================================
# Q2  Rate-Fit: 1 - g_n ≈ c * n^(-alpha)  (log-log-Regression)
# =====================================================================
out("\nQ2  Rate-Fit 1 - g_n ≈ c * n^(-alpha) (log-log-Regression über die"
    " Stichprobe n >= 119):")
xs = [math.log(n) for n, fg, _ in samples]
ys = [math.log(1.0 - fg) for _, fg, _ in samples]
N = len(xs)
mx = sum(xs) / N
my = sum(ys) / N
sxx = sum((x - mx) ** 2 for x in xs)
sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
alpha = -sxy / sxx
c_fit = math.exp(my + alpha * mx)
# Residuen / R^2
ss_tot = sum((y - my) ** 2 for y in ys)
ss_res = sum((y - (my - alpha * (x - mx))) ** 2 for x, y in zip(xs, ys))
r2 = 1 - ss_res / ss_tot
out(f"  alpha = {alpha:.4f}   c = {c_fit:.6f}   R^2 = {r2:.6f}   "
    f"(N = {N} Punkte)")

out("\n  Lokale Steigungen (Differenzen benachbarter Stuetzpunkte):")
for i in range(1, len(samples)):
    n0, f0, _ = samples[i - 1]
    n1, f1, _ = samples[i]
    if n1 == n0:
        continue
    a_loc = math.log((1.0 - f0) / (1.0 - f1)) / math.log(n1 / n0)
    if i % 5 == 0 or i == len(samples) - 1:
        out(f"  n {n0}->{n1}: alpha_lokal = {a_loc:.4f}")

# =====================================================================
# Q3  c vs. dokumentierte Skalen (falls alpha ≈ 1)
# =====================================================================
out("\nQ3  c vs. dokumentierte Skalen (deskriptiv, nur strukturell")
out("    begruendete Treffer zaehlen; Look-elsewhere: 1 Konstante x 7"
    " Skalen):")
doc_scales = [("gamma_L - 1", gamma_L - 1),
              ("x_t = sech(2 eta_t)", 1 / gamma_L),
              ("H74 = sinh^2(2 eta_t)/2", s2**2 / 2),
              ("eps*_b - 1", eps_star_b - 1),
              ("pi*x_t/2", sp.pi * (1 / gamma_L) / 2),
              ("eta_t", eta_t),
              ("1", Float(1, DPS))]
for tag, v in doc_scales:
    d = abs(sp.Float(c_fit, DPS) - v)
    out(f"  {tag:24s} = {sp.N(v, 10)}   |diff| = {sp.N(d, 6)}")

# =====================================================================
# Q4  Urteil (Alternativen vorab fixiert)
# =====================================================================
out("\nQ4  Urteil (Alternativen vorab fixiert):")
g_last = samples[-1][2]
out(f"  groesster Stuetzpunkt: n = {samples[-1][0]}, g_n = "
    f"{sp.N(g_last, 12)},  1 - g_n = {sp.N(1 - g_last, 9)}")
if viol == 0 and r2 > 0.999 and 0.5 <= alpha <= 1.5:
    out("  (i) Sauberes Potenzgesetz: 1 - g_n ≈ c * n^(-alpha) mit alpha =")
    out(f"      {alpha:.4f}, c = {c_fit:.6f} (R^2 = {r2:.6f}). g_n -> 1:")
    out("      k812s Leere wird asymptotisch begruendet — fuer jede")
    out("      ENDLICHE dokumentierte Leiter bleibt 'Ruhen am Ziel' uner-")
    out("      reichbar; der Grenzwert 1 wird nur fuer n -> unendlich")
    out("      angenaehert.")
elif viol == 0 and g_last > samples[0][1]:
    out("  (iii) Kein sauberes Potenzgesetz im Fenster (R^2 = "
        f"{r2:.6f}) —")
    out("      Kurve berichtet, keine Zwangsdeutung.")
else:
    out("  Manuell einordnen (Monotonie-Versto oder Grenzfall).")

# =====================================================================
# Zusammenfassung
# =====================================================================
out("\n" + "=" * 74)
n_fail = 0
for name, (comp, exp, tol, ok) in RESULTS.items():
    if not ok:
        n_fail += 1
        out(f"FAIL: {name}")
out(f"Ergebnis: {len(RESULTS) - n_fail}/{len(RESULTS)} Pruefungen PASS"
    + ("" if n_fail == 0 else f", {n_fail} FAIL"))
out(f"Asymptotik: 1 - g_n ≈ {c_fit:.6f} * n^(-{alpha:.4f}) (R^2 = "
    f"{r2:.6f}); g_n -> 1 nur asymptotisch.")
out("Einordnung: maschineninterne Mathematik jenseits von N_MAX — keine")
out("physikalische Behauptung ueber Rungs > 120; k812s strukturelle Leere")
out("der Ziel-Routen bleibt fuer endliche Leiter bestehen.")
flush()
sys.exit(1 if n_fail else 0)
