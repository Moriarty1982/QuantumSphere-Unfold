# -*- coding: utf-8 -*-
"""
k811 — Registerbreiten-Konditionierung: B(119, ε) = 1 (v5-r74, Punkt 128).

Stufe 3, Route „Leiterende“: dritte, strukturell andere konditionale
ε-Schließungsbedingung nach k809 („Ruhen am Ziel“, geleert) und der
N_gate-Zählroute (Z1, offen). Konditionalisierung am dokumentierten
Leiterende N_MAX = 120 statt am Ziel: WENN die Kaskade an der
Registerbreite exakt den Füllstand 1 erreicht, DANN ε = ε*.

Maschine: dokumentierte k771/k804-Leiter mit den k807/k808-Berichtigungen;
EXAKT-Methode wie k808/k809/k810 (Spaltensummen an den Eintrittspunkten,
Ab analytisch, dps 50). Keine Imports aus k806–k810-Skripten.

Vorab fixiert: Vorab_k811_registerbreite.md (Commit 46e45982, vor dem Lauf).
Protokoll: run/k811_out.txt
"""
import os
import sys
import sympy as sp
from sympy import Float, sqrt, cosh, sinh, acosh, pi as spi

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_PATH = os.path.join(HERE, "run", "k811_out.txt")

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
s2 = sinh(2 * eta_t)

eps_lo = 4 * gamma_L / (N_MAX + tau)          # 0.062538 (k809-Domainrand)
eps_star_b = sqrt(2 * s2 * gamma_L**2 / (2 * s2 + 1))  # k807 P2, 1.6244388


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
    """B des Intervalls n — EXAKT-Methode (wie k808/k809/k810)."""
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
out("k811 Registerbreiten-Konditionierung: B(119, eps) = 1 — Route")
out("'Leiterende' (dritte Stufe-3-Route), dps %d, EXAKT-Methode." % DPS)
out("Vorab-Protokoll: Vorab_k811_registerbreite.md (Commit 46e45982, vor dem Lauf)")
out("=" * 74)

# =====================================================================
# V  Prüfungen vor dem Scan
# =====================================================================
out(f"\nDomain: eps_lo = 4*gamma_L/(120+tau) = {sp.N(eps_lo, 8)},"
    f"  eps*_b = {sp.N(eps_star_b, 10)}")

out("\nV1  k808/k809/k810-Referenzen (tol 5e-8):")
check("V1a B(15, 1/2)", sp.N(B_of(15, Float("0.5", DPS)), DPS),
      "0.94383010", 5e-8)
check("V1b B(8, 1)", sp.N(B_of(8, Float("1", DPS)), DPS),
      "0.92675020", 5e-8)

out("\nV2  k810-Link (tol 5e-8):")
check("V2  B(119, 0.2)", sp.N(B_of(119, Float("0.2", DPS)), DPS),
      "0.99910751", 5e-8)

out("\nV3  Ab analytisch == pair_eint am Eintritt (tol 1e-20):")
for eps_s, n in [("0.5", 49), ("1", 20), ("0.3", 30)]:
    eps = Float(eps_s, DPS)
    e_n = eta_entry(n, eps)
    tval = pair_eint_m(omega_n(n), cosh(2 * e_n), eps)
    aval = ab_analytic(omega_n(n), eps)
    check(f"V3 eps={eps_s} n={n}", sp.N(tval - aval, DPS), 0, 1e-20)

# =====================================================================
# Q1  Scan + Bisektion: g(eps) = B(119, eps) - 1
# =====================================================================
out("\nQ1  Scan von g(eps) = B(119, eps) - 1 ueber 25 lineare Punkte"
    " in [eps_lo, eps*_b]:")


def g(eps):
    return B_of(119, eps) - 1


N_PTS = 25
eps_grid = [eps_lo + (eps_star_b - eps_lo) * Float(i, DPS) / (N_PTS - 1)
            for i in range(N_PTS)]
gvals = [g(e) for e in eps_grid]
for i, (e, gv) in enumerate(zip(eps_grid, gvals)):
    out(f"  eps={sp.N(e, 8)}  g = {sp.N(gv, 9)}")

roots = []
for i in range(N_PTS - 1):
    if gvals[i] == 0:
        roots.append((eps_grid[i], eps_grid[i]))
    elif gvals[i] * gvals[i + 1] < 0:
        roots.append((eps_grid[i], eps_grid[i + 1]))

out(f"\n  Vorzeichenwechsel: {len(roots)}")
eps_roots = []
for j, (a, b) in enumerate(roots):
    fa, fb = g(a), g(b)
    for _ in range(200):
        m = (a + b) / 2
        fm = g(m)
        if abs(fm) == 0 or (b - a) < Float("1e-12", DPS):
            break
        if fa * fm < 0:
            b, fb = m, fm
        else:
            a, fa = m, fm
    eps_star = (a + b) / 2
    eps_roots.append(eps_star)
    out(f"  Wurzel {j + 1}: eps* = {sp.N(eps_star, 15)}"
        f"  (g = {sp.N(g(eps_star), 6)}, B(119) = {sp.N(1 + g(eps_star), 12)})")

# =====================================================================
# Q2  eta_Ruhe(eps*) und Skalenvergleich
# =====================================================================
out("\nQ2  eta_Ruhe(eps*) = [eta_e(119, eps*), eta_e(120, eps*))"
    "  + Skalenvergleich:")
doc_eta_scales = [("eta_t", eta_t),
                  ("pi*x_t/2", spi * (1 / gamma_L) / 2),
                  ("eta_min(1)", sp.asinh(sqrt(2)) / 2),
                  ("eta_min(1/2)", sp.asinh(sqrt(1)) / 2),
                  ("eta_max", Float(3, DPS))]
for j, eps_star in enumerate(eps_roots):
    e_lo_ = eta_entry(119, eps_star)
    e_hi_ = eta_entry(120, eps_star)
    mid = (e_lo_ + e_hi_) / 2
    out(f"  Wurzel {j + 1}: eps* = {sp.N(eps_star, 15)}")
    out(f"    eta_Ruhe in [{sp.N(e_lo_, 10)}, {sp.N(e_hi_, 10)}),"
        f"  Mitte = {sp.N(mid, 10)}")
    diffs = [(tag, abs(sp.N(mid - v, DPS))) for tag, v in doc_eta_scales]
    tag_min, d_min = min(diffs, key=lambda t: t[1])
    out(f"    naechste eta-Skala: {tag_min}, |diff| = {sp.N(d_min, 6)}")

out("\nQ2' eps* vs. dokumentierte eps-Skalen {1/2, 1, H74, eps*_b, gamma_L}:")
doc_eps_scales = [("1/2", Float("0.5", DPS)),
                  ("1", Float("1", DPS)),
                  ("H74", s2**2 / 2),
                  ("eps*_b", eps_star_b),
                  ("gamma_L", gamma_L)]
for j, eps_star in enumerate(eps_roots):
    diffs = [(tag, abs(sp.N(eps_star - v, DPS))) for tag, v in doc_eps_scales]
    tag_min, d_min = min(diffs, key=lambda t: t[1])
    out(f"  Wurzel {j + 1}: eps* = {sp.N(eps_star, 15)}  naechste eps-Skala:"
        f" {tag_min} = {sp.N(dict(doc_eps_scales)[tag_min], 10)},"
        f" |diff| = {sp.N(d_min, 6)}")
out("  Look-elsewhere: 1 Wurzel x (5 eta- + 5 eps-Skalen); Zufallstreffer")
out("  sind a-priori plausibel, nur strukturell begruendete Treffer zaehlen.")

# =====================================================================
# Q3  Schwellenfamilie eps_n = 4*gamma_L/(n + tau)  (Menü, deskriptiv)
# =====================================================================
out("\nQ3  Schwellenfamilie eps_n = 4*gamma_L/(n+tau) in der Domain"
    " (Menü, kein Schließungsanspruch):")
best = None
for n in range(4, N_MAX + 1):
    e_n = 4 * gamma_L / (Float(n, DPS) + tau)
    if eps_lo <= e_n <= eps_star_b:
        diffs = [(tag, abs(sp.N(e_n - v, DPS))) for tag, v in doc_eps_scales]
        tag_min, d_min = min(diffs, key=lambda t: t[1])
        if best is None or d_min < best[3]:
            best = (n, e_n, tag_min, d_min)
        out(f"  n={n:3d}: eps_{n} = {sp.N(e_n, 8)}"
            f"  (naechste Skala {tag_min}, |diff| = {sp.N(d_min, 6)})")
if best:
    out(f"  Bester: n={best[0]}, eps_{best[0]} = {sp.N(best[1], 10)},"
        f" |diff| zu {best[2]}: {sp.N(best[3], 6)}"
        f"  (deskriptiv, kein Befund-Kriterium)")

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
if eps_roots:
    out(f"Route 'Leiterende': {len(eps_roots)} Wurzel(n) B(119, eps) = 1 —"
        " Vergleich mit dokumentierten Skalen siehe Q2/Q2'.")
else:
    out("Route 'Leiterende': KEINE Wurzel — k810-Klammer widerlegt (unexpected).")
out("Einordnung: konditionale Schliessungsbedingung (Stufe 3) — ein Treffer")
out("auf dokumentierter Skala waere der erste eps-Kandidat; OP1 sonst weiter")
out("offen.")
flush()
sys.exit(1 if n_fail else 0)
