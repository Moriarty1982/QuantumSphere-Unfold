# -*- coding: utf-8 -*-
"""
k809 — Ruhen am Ziel: ε-Selektion über die Stationsbedingung B = 1
(Stufe 3, Route „Ruhen" aus dem k806-Urteil; v5-r72, Punkt 126).

Konditionale Schliessungsbedingung, KEIN Fit: fuer welche ε gilt
B(n_z(ε), ε) = 1, wobei n_z(ε) = floor(4γ_L/ε − τ) das Intervall ist,
das η_t enthält? Maschine: dokumentierte k771/k804-Leiter mit den
k807/k808-Berichtigungen; EXAKT-Methode wie k808 (Spaltensummen an den
Eintrittspunkten, Ab analytisch, dps 50). Keine Imports aus k806-k808.

Vorab fixiert: Vorab_k809_ruhen_am_ziel.md (Commit b9802ec7, vor dem Lauf).
Protokoll: run/k809_out.txt
"""
import os
import sys
import sympy as sp
from sympy import Float, sqrt, cosh, sinh, acosh

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_PATH = os.path.join(HERE, "run", "k809_out.txt")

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
gamma_L = cosh(2 * eta_t)                    # 1.86470107121...



def omega_n(n):
    return 4 / (Float(n, DPS) + tau)


def eta_entry(n, eps):
    x = eps * (Float(n, DPS) + tau) / 4
    if x < 1:
        return None
    return acosh(x) / 2


def pair_eint_m(om, m, eps):
    """2x2-Paar-Maschine, geschlossen; lambda_- am Eintritt auf 0 geklemmt."""
    s = om**2 + m**2
    d = sqrt((om**2 - m**2)**2 + 4 * eps**2)
    lm = (s - d) / 2
    if lm < 0:
        lm = Float(0, DPS)
    return (sqrt((s + d) / 2) + sqrt(lm)) / 2 - (om + m) / 2


def ab_analytic(om, eps):
    M = eps / om
    return (sqrt(om**2 + M**2) - (om + M)) / 2


def n_z(eps):
    """Intervall am Ziel: groesstes n mit eps*(n+tau)/4 <= gamma_L."""
    return int(sp.floor(4 * gamma_L / eps - tau))


def B_of(n, eps):
    """B des Intervalls n (zwischen eta_e(n) und eta_e(n+1)) — EXAKT-Methode."""
    e_n = eta_entry(n, eps)
    e_n1 = eta_entry(n + 1, eps)
    m_n = cosh(2 * e_n)
    m_n1 = cosh(2 * e_n1)
    om_n1 = omega_n(n + 1)
    ab = pair_eint_m(om_n1, m_n1, eps)       # = ab_analytic (V3)
    s_n1 = ab                                 # ColSum(n+1) = Summe_{k<=n} @ m_n1 + Mode n+1
    for k in range(1, n + 1):
        s_n1 += pair_eint_m(omega_n(k), m_n1, eps)
    s_n = Float(0, DPS)                       # ColSum(n) = Summe_{k<=n} @ m_n
    for k in range(1, n + 1):
        s_n += pair_eint_m(omega_n(k), m_n, eps)
    auf = s_n1 - ab - s_n
    return auf / abs(ab)


out("=" * 74)
out("k809 Ruhen am Ziel: B(n_z(eps), eps) = 1 — Zweige n=5..119, eps in")
out("(0.062538, eps*_b], EXAKT-Methode (dps %d), konditional, kein Fit." % DPS)
out("Vorab: Vorab_k809_ruhen_am_ziel.md (Commit b9802ec7, vor dem Lauf)")
out("=" * 74)

eps_h = Float("0.5", DPS)
eps_1 = Float("1", DPS)
eps_star_b = Float("1.6244387544037189413", DPS)
H74 = sinh(2 * eta_t) ** 2 / 2

# =====================================================================
# V1  Reproduktion der k808-korrigierten Referenzen
# =====================================================================
out("\nV1  k808-Referenzen (tol 5e-8):")
check("V1a B_exakt(15, 1/2)", sp.N(B_of(15, eps_h), DPS), "0.94383010", 5e-8)
check("V1b B_exakt(8, 1)", sp.N(B_of(8, eps_1), DPS), "0.92675020", 5e-8)

# =====================================================================
# V2  Zweiggrenzen
# =====================================================================
out("\nV2  Zweiggrenzen n_z(eps) = floor(4*gamma_L/eps - tau):")
check("V2a n_z(1/2)", float(n_z(eps_h)), 15, 0)
check("V2b n_z(1)", float(n_z(eps_1)), 8, 0)
check("V2c n_z(eps*_b)", float(n_z(eps_star_b)), 5, 0)

# =====================================================================
# V3  Ab analytisch = Paar-Termin am Eintritt (Stichproben)
# =====================================================================
out("\nV3  Ab analytisch == pair_eint am Eintritt (tol 1e-20):")
for eps, n in [(eps_h, 16), (eps_h, 61), (eps_1, 9), (eps_1, 120)]:
    e_n = eta_entry(n, eps)
    tval = pair_eint_m(omega_n(n), cosh(2 * e_n), eps)
    aval = ab_analytic(omega_n(n), eps)
    check(f"V3 n={n}, eps={eps}", sp.N(tval - aval, DPS), 0, 1e-20)

# =====================================================================
# Q1  Scan: Vorzeichenwechsel von f_n(eps) = B(n, eps) - 1 je Zweig
# =====================================================================
out("\nQ1  Scan ueber Zweige n = 5..119 (Randwerte, dann Bisektion):")
roots = []
branches_with_crossing = 0
eval_note = []
f_min = None
f_max = None
for n in range(5, 120):
    lo = 4 * gamma_L / (Float(n + 1, DPS) + tau)     # exclusiv
    hi = 4 * gamma_L / (Float(n, DPS) + tau)         # inclusiv
    hi = min(hi, eps_star_b)                          # dokumentierter Var-b-Kontext
    if lo >= hi:
        continue
    # 7 Stuetzstellen je Zweig (Raender + 5 innere) — faengt auch doppelte
    # Wurzeln, die ein reiner Randvergleich verdecken wuerde
    samples = [lo + (hi - lo) * Float(i, DPS) / 6 for i in range(7)]
    f_prev = B_of(n, samples[0]) - 1
    f_min = f_prev if n == 5 else min(f_min, f_prev)
    f_max = f_prev if n == 5 else max(f_max, f_prev)
    for i in range(1, 7):
        e_i = samples[i]
        f_i = B_of(n, e_i) - 1
        f_min = min(f_min, f_i)
        f_max = max(f_max, f_i)
        if f_i == 0:
            roots.append((n, e_i))
        elif f_prev * f_i < 0:
            branches_with_crossing += 1
            a, b_ = samples[i - 1], e_i
            fa = f_prev
            for _ in range(60):
                mid = (a + b_) / 2
                fm = B_of(n, mid) - 1
                if abs(fm) == 0 or (b_ - a) < Float("1e-16", DPS):
                    break
                if fa * fm < 0:
                    b_ = mid
                else:
                    a, fa = mid, fm
            eps_root = (a + b_) / 2
            roots.append((n, eps_root))
            eval_note.append(f"n={n}: eps* = {sp.N(eps_root, 12)}  (B = 1)")
        f_prev = f_i

out(f"  Zweige mit Vorzeichenwechsel: {branches_with_crossing}")
for s_ in eval_note:
    out(f"  {s_}")
out(f"  B-Bereich ueber alle Stuetzstellen: min = {sp.N(f_min, 8) + 1}  max = {sp.N(f_max, 8) + 1}"
    "  (B = f + 1)")

# =====================================================================
# Vergleich mit dokumentierten eps-Skalen + Look-elsewhere
# =====================================================================
out("\nQ1' Wurzeln vs. dokumentierte eps-Skalen {1/2, 1, H74, eps*_b, gamma_L}:")
doc_scales = [("1/2", eps_h), ("1", eps_1), ("H74", sp.N(H74, DPS)),
              ("eps*_b", eps_star_b), ("gamma_L", sp.N(gamma_L, DPS))]
if not roots:
    out("  KEINE Wurzel gefunden — Ruhen am Ziel selektiert kein eps.")
else:
    best = None
    for n, er in roots:
        diffs = [(tag, abs(sp.N(er - v, DPS))) for tag, v in doc_scales]
        tag_min, d_min = min(diffs, key=lambda t: t[1])
        out(f"  eps* = {sp.N(er, 12)} (Zweig n={n}, n_z={n}): naechste dokumentierte"
            f" Skala {tag_min}, |diff| = {sp.N(d_min, 6)}")
        if best is None or d_min < best[2]:
            best = (n, er, d_min, tag_min)
    if best is not None:
        out(f"  Bester: n={best[0]}, eps*={sp.N(best[1], 12)}, |diff| zu {best[3]}:"
            f" {sp.N(best[2], 6)}")
out("  Look-elsewhere: 115 Zweige getestet; Zufallstreffer a-priori wahrscheinlich,")
out("  nur strukturell begruendete Treffer zaehlen als Befund.")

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
out(f"Ruhen-Wurzeln gesamt: {len(roots)} (Zweige mit Wechsel: {branches_with_crossing})")
out("Einordnung: konditionale Schliessung — WENN Ruhen am Ziel gefordert wird,")
out("DANN eps = eps*; ob das reale eps ein eps* ist, bleibt das offene Datum (OP1).")
out("Ausgeschlossen: N_gate-Zahlroute (Z1 offen, i4_registerbreite.md).")
flush()
sys.exit(1 if n_fail else 0)
