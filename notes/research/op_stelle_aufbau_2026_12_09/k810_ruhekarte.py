# -*- coding: utf-8 -*-
"""
k810 — Ruhekarte: η_Ruhe(ε) — wo die Kaskade entlang der Leiter ruht
(v5-r73, Punkt 127).

Descriptive Karte, KEIN Fit, KEINE Schließungsbehauptung: für festes ε wird
die erste Kreuzung B(n, ε) = 1 entlang der Leiter gesucht; η_Ruhe(ε) ∈
[η_e(n*), η_e(n*+1)). Maschine: dokumentierte k771/k804-Leiter mit den
k807/k808-Berichtigungen; EXAKT-Methode wie k808/k809 (Spaltensummen an den
Eintrittspunkten, Ab analytisch, dps 50). Keine Imports aus k806-k809.

Vorab fixiert: Vorab_k810_ruhekarte.md (Commit 57fba849, vor dem Lauf).
Protokoll: run/k810_out.txt
"""
import os
import sys
import sympy as sp
from sympy import Float, sqrt, cosh, sinh, acosh, pi as spi

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_PATH = os.path.join(HERE, "run", "k810_out.txt")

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
    out(f"  {name}: berechnet={sp.N(c, 12)}  erwartet={expected}  |diff|={float(d):.3e}"
        f"  tol={tol:.1e}  ->  {'PASS' if ok else 'FAIL'}")
    return ok


DPS = 50
N_MAX = 120

eta_t = Float("0.617530", DPS)
tau = Float("-0.719562", DPS)
gamma_L = cosh(2 * eta_t)


def omega_n(n):
    return 4 / (Float(n, DPS) + tau)


def eta_entry(n, eps):
    x = eps * (Float(n, DPS) + tau) / 4
    if x < 1:
        return None
    return acosh(x) / 2


def n_first(eps):
    """Erster Eintritt: kleinstes n mit eps*(n+tau)/4 >= 1."""
    x0 = 1 / eps - tau
    nf = int(sp.ceiling(x0))
    while eta_entry(nf, eps) is None:
        nf += 1
    return nf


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
    """B des Intervalls n — EXAKT-Methode (wie k808/k809)."""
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


out("=" * 74)
out("k810 Ruhekarte: erste Kreuzung B(n, eps) = 1 entlang der Leiter,")
out("eta_Ruhe(eps) in [eta_e(n*), eta_e(n*+1)) — dps %d, EXAKT-Methode." % DPS)
out("Vorab: Vorab_k810_ruhekarte.md (Commit 57fba849, vor dem Lauf)")
out("=" * 74)

eps_h = Float("0.5", DPS)
eps_1 = Float("1", DPS)

# =====================================================================
# S1  k808-Profilanker (EXAKT, halbe ulp der 4-stelligen Notierung)
# =====================================================================
out("\nS1  k808-Profilanker:")
check("S1a B(48, 1/2)", sp.N(B_of(48, eps_h), DPS), "0.9988", 5e-5)
check("S1b B(61, 1/2)", sp.N(B_of(61, eps_h), DPS), "1.001", 5e-4)
check("S1c B(19, 1)", sp.N(B_of(19, eps_1), DPS), "0.994", 5e-4)
check("S1d B(33, 1)", sp.N(B_of(33, eps_1), DPS), "1.004", 5e-4)

# =====================================================================
# S2  k809-Referenzen
# =====================================================================
out("\nS2  k809-Referenzen (tol 5e-8):")
check("S2a B(15, 1/2)", sp.N(B_of(15, eps_h), DPS), "0.94383010", 5e-8)
check("S2b B(8, 1)", sp.N(B_of(8, eps_1), DPS), "0.92675020", 5e-8)

# =====================================================================
# S3  Ab analytisch = Paar-Termin am Eintritt (Stichproben)
# =====================================================================
out("\nS3  Ab analytisch == pair_eint am Eintritt (tol 1e-20):")
for eps, n in [(eps_h, 49), (eps_1, 20), (Float("0.3", DPS), 30)]:
    e_n = eta_entry(n, eps)
    tval = pair_eint_m(omega_n(n), cosh(2 * e_n), eps)
    aval = ab_analytic(omega_n(n), eps)
    check(f"S3 n={n}", sp.N(tval - aval, DPS), 0, 1e-20)

# =====================================================================
# Q1  Ruhekarte
# =====================================================================
out("\nQ1  Ruhekarte (eps-Gitter laut Vorab: 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.7, 1, 1.3, 1.6):")
eps_grid = ["0.1", "0.15", "0.2", "0.3", "0.4", "0.5", "0.7", "1", "1.3", "1.6"]
map_rows = []
for eps_str in eps_grid:
    eps = Float(eps_str, DPS)
    nf = n_first(eps)
    n_star = None
    prev_n, prev_f = None, None
    tail_ge1 = True
    for n in range(nf, N_MAX):
        f = B_of(n, eps) - 1
        if prev_f is not None and prev_f < 0 <= f:
            a_n, b_n = prev_n, n
            a_e, b_e = None, None
            # Bisektion in n (B stetig im Intervall-Index? n diskret —
            # hier: Bisektion ueber n ist nicht moeglich; stattdessen
            # die Kreuzung liegt zwischen den Intervallen n-1 und n.
            # Bericht: Kreuzung zwischen Intervall prev_n und n.
            n_star = (prev_n, n)
            break
        prev_n, prev_f = n, f
    if n_star is None:
        map_rows.append((eps, None, None, None, sp.N(B_of(N_MAX - 1, eps) - 1 + 1, 6)))
        out(f"  eps={eps_str}: KEIN Ruhen bis n={N_MAX - 1}"
            f"  (B(119) = {sp.N(B_of(N_MAX - 1, eps), 8)})")
        continue
    e_lo = eta_entry(n_star[0], eps)
    e_hi = eta_entry(n_star[1], eps)
    map_rows.append((eps, n_star, e_lo, e_hi, None))
    out(f"  eps={eps_str}: Kreuzung zwischen Intervall {n_star[0]} und {n_star[1]}"
        f"  ->  eta_Ruhe in [{sp.N(e_lo, 8)}, {sp.N(e_hi, 8)})")

# Vergleich mit dokumentierten eta-Skalen
out("\nQ1' eta_Ruhe-Mitten vs. dokumentierte eta-Skalen:")
doc_scales = [("eta_t", eta_t),
              ("pi*x_t/2", spi * (1 / gamma_L) / 2),
              ("eta_min(1)", sp.asinh(sqrt(2)) / 2),
              ("eta_min(1/2)", sp.asinh(sqrt(1)) / 2),
              ("eta_max", Float(3, DPS))]
hits = []
for row in map_rows:
    eps, n_star, e_lo, e_hi, tail = row
    if n_star is None:
        continue
    mid = (e_lo + e_hi) / 2
    diffs = [(tag, abs(sp.N(mid - v, DPS))) for tag, v in doc_scales]
    tag_min, d_min = min(diffs, key=lambda t_: t_[1])
    out(f"  eps={sp.N(eps, 6)}: eta_Ruhe-Mitte = {sp.N(mid, 8)}  naechste Skala {tag_min},"
        f" |diff| = {sp.N(d_min, 5)}")
    hits.append((eps, mid, tag_min, d_min))
if hits:
    best = min(hits, key=lambda h: h[3])
    out(f"  Bester: eps={sp.N(best[0], 6)}, eta_Ruhe-Mitte={sp.N(best[1], 8)},"
        f" |diff| zu {best[2]}: {sp.N(best[3], 5)}")
out("  Look-elsewhere: bis zu 10 eps x 5 Skalen; Zufallstreffer wahrscheinlich,")
out("  nur strukturell begruendete Treffer zaehlen als Befund.")

# eps-Unabhaengigkeit der Ruheskala?
etas = [float((r[2] + r[3]) / 2) for r in map_rows if r[1] is not None]
if len(etas) >= 2:
    spread = max(etas) - min(etas)
    out(f"  Streuung der eta_Ruhe-Mitten ueber {len(etas)} eps-Werte: {spread:.4f}"
        f"  (klein => naherungsweise eps-unabhaengige Ruheskala)")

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
out("Einordnung: descriptive Karte — kein Schliessungsanspruch; OP1 bleibt")
out("offen (k809: beide dokumentierten Stufe-3-Routen geleert/offen).")
flush()
sys.exit(1 if n_fail else 0)
