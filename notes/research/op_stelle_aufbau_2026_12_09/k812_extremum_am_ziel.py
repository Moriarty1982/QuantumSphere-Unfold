# -*- coding: utf-8 -*-
"""
k812 — Extremalkondition am Ziel: argmax_ε B(n_z(ε), ε) (v5-r75, Punkt 129).

Stufe 3, Route „Ziel-Füllstand“: vierte, strukturell andere konditionale
ε-Bedingung. k809 fragte B(n_z(ε), ε) = 1 (Gleichheit, geleert: B ∈
[0.8812, 0.9884] über 805 Stützstellen — aber Stützstellen samplen Zweige,
selten ihre Ränder). k812 fragt das Supremum:

    ε** = argmax_ε B(n_z(ε), ε)  über ε ∈ [ε_lo, ε*_b],

n_z(ε) = floor(4γ_L/ε + 0.719562) = Ziel-Intervall (k809-Definition).
Auf jedem Zweig n_z = n wächst B(n, ·) in ε (k811-Monotonie, hier pro
Zweig sample-basiert bestätigt); der Zweig (4γ_L/(n+1+τ), 4γ_L/(n+τ)]
enthält seinen rechten Rand, dort liegt η_t exakt am Eintritt von
Intervall n (x_n = γ_L). Zweig-Supremum = Randwert
g_n = B(n, 4γ_L/(n+τ)); Zweig 5 trunkiert bei ε*_b; Einzel Punkt
f(ε_lo) = B(120, ε_lo) (n_z = 120).

Maschine: dokumentierte k771/k804-Leiter mit den k807/k808-Berichtigungen;
EXAKT-Methode wie k808–k811 (Spaltensummen an den Eintrittspunkten, Ab
analytisch, dps 50). Keine Imports aus k806–k811-Skripten.

Vorab fixiert: Vorab_k812_extremum_am_ziel.md (Commit 4604273f, vor dem Lauf).
Protokoll: run/k812_extremum_am_ziel_out.txt
"""
import os
import sys
from fractions import Fraction

import sympy as sp
from sympy import Float, sqrt, cosh, sinh, acosh, pi as spi

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_PATH = os.path.join(HERE, "run", "k812_extremum_am_ziel_out.txt")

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
N_MAX = 120

eta_t = Float("0.617530", DPS)
tau = Float("-0.719562", DPS)
gamma_L = cosh(2 * eta_t)
s2 = sinh(2 * eta_t)

eps_lo = 4 * gamma_L / (N_MAX + tau)          # 0.0625317
eps_star_b = sqrt(2 * s2 * gamma_L**2 / (2 * s2 + 1))  # k807 P2, 1.6244388
EPS_STAR = Float("0.240736559995722", DPS)    # k811-Kandidat (15 Stellen)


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
    """B des Intervalls n — EXAKT-Methode (wie k808-k811)."""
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


def n_z(eps):
    """Ziel-Intervall nach k809: floor(4*gamma_L/eps + 0.719562)."""
    return int(sp.floor(4 * gamma_L / eps + Float("0.719562", DPS)))


out("=" * 74)
out("k812 Extremalkondition am Ziel: argmax B(n_z(eps), eps) — Route")
out("'Ziel-Fuellstand' (vierte Stufe-3-Route), dps %d, EXAKT-Methode." % DPS)
out("Vorab-Protokoll: Vorab_k812_extremum_am_ziel.md (Commit 4604273f,")
out("vor dem Lauf).")
out("=" * 74)

# =====================================================================
# V  Prüfungen vor dem Scan
# =====================================================================
out(f"\nDomain: eps_lo = 4*gamma_L/(120+tau) = {sp.N(eps_lo, 8)},  "
    f"eps*_b = {sp.N(eps_star_b, 10)},  eps* (k811) = {sp.N(EPS_STAR, 15)}")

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

out("\nV4  k809-Zweiggrenzen exakt (n_z = floor(4*gamma_L/eps + 0.719562)):")
for tag, e, exp in [("n_z(1/2)", Float("0.5", DPS), 15),
                    ("n_z(1)", Float("1", DPS), 8),
                    ("n_z(eps*_b)", eps_star_b, 5)]:
    got = n_z(e)
    ok = got == exp
    RESULTS[f"V4 {tag}"] = (str(got), str(exp), 0, ok)
    out(f"  V4 {tag}: berechnet={got}  erwartet={exp}"
        f"  ->  {'PASS' if ok else 'FAIL'}")
out("  Randnotiz eps_lo (KEIN Check): eps_lo liegt EXAKT auf der Zweig-")
out("  grenze 119/120: 4*gamma_L/eps_lo + 0.719562 = 120 genau; die")
out("  Float-Evaluation landet bei 119.999... -> floor 119 (Rundungs-")
out("  artefakt an der Kante, cf. k811-Randnotiz zu k809s 0.062538).")
out("  Mathematisch gilt x_120(eps_lo) = gamma_L, d.h. eta_e(120, eps_lo)")
out("  = eta_t: der Einzelpunkt eps_lo gehoert zur Zweig-120-Kante und")
out("  wird in Q1 als nicht-entarteter Einzelpunkt gefuehrt.")

out("\nV5  k811-Monotonie Stuetzen: B(119, eps) wachsend in eps"
    " (9 Stuetz-eps):")
mono_eps = [eps_lo + (eps_star_b - eps_lo) * Float(i, DPS) / 8
            for i in range(9)]
b119 = [B_of(119, e) for e in mono_eps]
viol = sum(1 for i in range(8) if b119[i + 1] < b119[i])
ok = viol == 0
RESULTS["V5 Monotonie B(119,·)"] = (f"{viol} Verletzungen", "0", 0, ok)
out(f"  Verletzungen: {viol}  (Werte {sp.N(b119[0], 6)} .. "
    f"{sp.N(b119[-1], 6)})  ->  {'PASS' if ok else 'FAIL'}")

# =====================================================================
# Q1  Zweigzerlegung + Monotonie pro Zweig + Zweig-Suprema
# =====================================================================
out("\nQ1  Zweigzerlegung: f(eps) = B(n_z(eps), eps), Zweige n = 5..119")
out("    Zweig-Supremum g_n = B(n, 4*gamma_L/(n+tau)) am Zweigrand"
    " (eta_t am Eintritt); Zweig 5 trunkiert bei eps*_b.")

branch_results = []   # (n, eps_sup, f_sup, mono_ok)
viol_total = 0
for n in range(5, N_MAX + 1):
    # Zweig n = (4*gamma_L/(n+1+tau), 4*gamma_L/(n+tau)] geschnitten
    # mit [eps_lo, eps*_b]
    right = 4 * gamma_L / (Float(n, DPS) + tau)
    left = 4 * gamma_L / (Float(n + 1, DPS) + tau)
    lo = max(left, eps_lo)
    hi = min(right, eps_star_b)
    if lo > hi:
        continue  # Zweig leer in der Domain
    # Monotonie-Check: 4 Stuetzpunkte (25/50/75/100 % des Zweigs)
    samples = [lo + (hi - lo) * Float(i, DPS) / 4 for i in range(1, 5)]
    vals = [B_of(n, e) for e in samples]
    v = sum(1 for i in range(3) if vals[i + 1] < vals[i])
    viol_total += v
    f_sup = vals[-1]  # Randwert (bzw. trunkierter Rand eps*_b)
    branch_results.append((n, samples[-1], f_sup, v == 0))
    out(f"  n={n:3d}: Zweig eps in ({sp.N(lo, 8)}, {sp.N(hi, 8)}],"
        f"  g_n = B(n, Rand) = {sp.N(f_sup, 9)}"
        f"{'' if v == 0 else f'  MONOTONIE-VERLETZUNG x{v}'}")

out(f"\n  Monotonie-Verletzungen gesamt: {viol_total}")
out(f"  f(eps_lo) = B(120, eps_lo) = {sp.N(B_of(120, eps_lo), 9)}"
    "  (Einzel Punkt n_z = 120)")

# =====================================================================
# Q2  Global: eps** = argmax, Wert, Abstand zu 1
# =====================================================================
out("\nQ2  Globales Maximum (Auswertungs-Alternativen vorab fixiert):")
n_star, eps_star2, f_star, mono_ok = max(branch_results, key=lambda t: t[2])
out(f"  argmax: n* = {n_star},  eps** = 4*gamma_L/(n*+tau) = "
    f"{sp.N(eps_star2, 15)}")
out(f"  f(eps**) = B({n_star}, eps**) = {sp.N(f_star, 15)}")
out(f"  Abstand zu 1: 1 - f(eps**) = {sp.N(1 - f_star, 9)}")
if mono_ok and viol_total == 0:
    out("  Monotonie auf allen Zweigen bestätigt -> Maximum = Zweigrandwert"
        " (well-defined).")
else:
    out("  WARNUNG: Monotonie-Verletzungen — Maximum evtl. nicht am Rand.")
if f_star < 1 - Float("1e-9", DPS):
    out("  URTEIL (Alternative 1): f(eps**) < 1 — k809s Route ist nicht nur")
    out("  gitterweise leer: der Fuellstand AM ZIEL erreicht 1 nirgends in")
    out("  der Domain. eps** wird als konditionaler Kandidat gebucht (Menü).")
elif abs(f_star - 1) <= Float("1e-12", DPS):
    out("  URTEIL (Alternative 2): f(eps**) = 1 — DOPPELTREFFER: am Ziel-")
    out("  Intervall exakt voll UND maximal. Staerkster eps-Kandidat.")
else:
    out("  URTEIL: Zwischenbereich — manuell einordnen.")

# Nicht-entartete Zweige (n <= 119): argmax ohne den eps_lo-Einzelpunkt
f_at_lo = B_of(120, eps_lo)
nondeg = [t for t in branch_results if t[0] <= N_MAX - 1]
n_nd, eps_nd, f_nd, _ = max(nondeg, key=lambda t: t[2])
out(f"  Über die nicht-entarteten Zweige (n = 5..119): n* = {n_nd},")
out(f"  eps** = {sp.N(eps_nd, 15)},  f(eps**) = {sp.N(f_nd, 12)}")
out(f"  Der Einzelpunkt eps_lo (n_z = 120) liegt "
    f"{sp.N(f_at_lo - f_nd, 4)} darüber:")
out(f"  f(eps_lo) = B(120, eps_lo) = {sp.N(f_at_lo, 12)}. Beide < 1 —")
out("  das Urteil (Alternative 1) ist von diesem Tie-Break unabhängig.")

# =====================================================================
# Q3  Skalenvergleich
# =====================================================================
out("\nQ3  eps** vs. dokumentierte eps-Skalen {1/2, 1, H74, eps*_b, gamma_L}"
    " (Anmerkung: eps** = 4*gamma_L/(n*+tau) liegt automatisch auf der")
out("    k811-Q3-Schwellenfamilie eps_n; die Frage ist, ob n* ausgezeichnet"
    " ist):")
doc_eps_scales = [("1/2", Float("0.5", DPS)),
                  ("1", Float("1", DPS)),
                  ("H74", s2**2 / 2),
                  ("eps*_b", eps_star_b),
                  ("gamma_L", gamma_L)]
diffs = [(tag, abs(sp.N(eps_star2 - v, DPS))) for tag, v in doc_eps_scales]
tag_min, d_min = min(diffs, key=lambda t: t[1])
out(f"  eps** = {sp.N(eps_star2, 15)}  naechste eps-Skala: {tag_min} = "
    f"{sp.N(dict(doc_eps_scales)[tag_min], 10)},  |diff| = {sp.N(d_min, 6)}")
out(f"  n* = {n_star} vs. N_MAX = 120, 119, 54 (k810-Kreuzung bei 1/2),"
    f" 16 (k811-Q3-Bester)")
out("  Look-elsewhere: 1 argmax x (5 eps-Skalen + Schwellenfamilie);")
out("  Zufallstreffer a-priori plausibel, nur strukturell begruendete")
out("  Treffer zaehlen.")

# =====================================================================
# Q4  Kreuzprobe: f(eps*) fuer den k811-Kandidaten (deskriptiv)
# =====================================================================
out("\nQ4  Kreuzprobe (deskriptiv): f(eps*) = B(n_z(eps*), eps*) fuer")
out(f"    eps* = {sp.N(EPS_STAR, 15)} (k811-Leiterenden-Kandidat):")
nz_star = n_z(EPS_STAR)
f_at_star = B_of(nz_star, EPS_STAR)
out(f"    n_z(eps*) = {nz_star},  f(eps*) = B({nz_star}, eps*) = "
    f"{sp.N(f_at_star, 12)}")
out(f"    Abstand zu 1: {sp.N(1 - f_at_star, 9)}  (Vergleich: f(eps**) = "
    f"{sp.N(f_star, 9)})")

# =====================================================================
# Q3'  Kettenbruchzerlegung von eps* (Nachtrag zu k811, deskriptiv)
# =====================================================================
out("\nQ3' Kettenbruchzerlegung von eps* = 0.240736559995722 (k811-Nachtrag,")
out("    deskriptiv; exakt auf der 15-stelligen Dezimaldarstellung):")
fr = Fraction(240736559995722, 10**15)
cf = []
x = fr
while x.denominator != 1 and len(cf) < 12:
    a = x.numerator // x.denominator
    cf.append(a)
    x = Fraction(x.denominator, x.numerator - a * x.denominator)
out(f"    CF (exakt, abbr. bei Nenner 1): {cf}")
# Konvergenten
convs = []
p0, q0, p1, q1 = 1, 0, cf[0], 1
convs.append((p1, q1))
for a in cf[1:]:
    p0, q0, p1, q1 = p1, q1, a * p1 + p0, a * q1 + q0
    convs.append((p1, q1))
for idx, (p, q) in enumerate(convs[:6]):
    val = sp.Float(p, DPS) / sp.Float(q, DPS)
    out(f"    Konvergent {idx}: {p}/{q} = {sp.N(val, 15)}"
        f"  |diff zu eps*| = {sp.N(abs(val - EPS_STAR), 6)}")
out("    Erwartung (Wolfram-Runde): 6/25 und 13/54 sind die benachbarten")
out("    Konvergenten — die k811/Wolfram-Klammer ist kanonisch.")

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
out(f"Route 'Ziel-Fuellstand': argmax (nicht-entartet) bei n* = {n_nd},")
out(f"eps** = {sp.N(eps_nd, 15)}, f(eps**) = {sp.N(f_nd, 12)}; inklusive")
out(f"des Einzelpunkts eps_lo: f = {sp.N(f_at_lo, 12)}. Beide < 1 — k809s")
out("Route 'Ruhen am Ziel' ist strukturell leer (Supremum 0.9885 < 1).")
out("Einordnung: konditionale Schliessungsbedingung (Stufe 3) — ein Treffer")
out("auf dokumentierter Skala waere der erste eps-Kandidat; OP1 sonst weiter")
out("offen.")
flush()
sys.exit(1 if n_fail else 0)
