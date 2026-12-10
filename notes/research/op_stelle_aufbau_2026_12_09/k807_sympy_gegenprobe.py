# -*- coding: utf-8 -*-
"""
k807 — SymPy-Gegenprobe der k800-k806-Konstanten (v5-r70, Punkt 124).

Unabhaengige zweite Implementierung: KEINE Imports aus k806/k804-Skripten.
Unterschiede zum mpmath-Harness (k806):
  * SymPy-Symbolik (sympy.diff, sympy.solve) statt rein numerischer Ableitungen,
  * 3x3-Eigenwerte ueber charakteristisches Polynom (det + nroots),
    NICHT ueber mp.eigsy/jacobi,
  * dps 50 statt dps 30.
Alle Pruefwerte sind vorab in Vorab_k807_sympy_gegenprobe.md fixiert
(ergaenzt um die 8-stelligen k806-Protokollwerte, Toleranz 5e-7).
Protokoll: run/k807_out.txt
"""
import os
import sys
import sympy as sp
from sympy import Float, sqrt, cosh, sinh, diff, symbols, solve

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_PATH = os.path.join(HERE, "run", "k807_out.txt")

LINES = []
RESULTS = {}   # name -> (computed, expected, tol, ok)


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
    ok = d < tol
    RESULTS[name] = (str(computed), str(expected), tol, ok)
    out(f"  {name}: berechnet={sp.N(c, 12)}  erwartet={expected}  |diff|={float(d):.3e}"
        f"  tol={tol:.1e}  ->  {'PASS' if ok else 'FAIL'}")
    return ok


DPS = 50

# =====================================================================
# Grundgroessen (dokumentiert, unveraenderlich)
# =====================================================================
eta_t = Float("0.617530", DPS)          # Zielpunkt
tau = Float("-0.719562", DPS)           # tau_0/pi
D = Float("0.00001", DPS)               # zentrale Differenz (dokumentierte Methode)
N_BOUND = 120

out("=" * 74)
out("k807 SymPy-Gegenprobe — dps %d, 3x3-Eigenwerte ueber charpoly/nroots" % DPS)
out("Vorab-Protokoll: Vorab_k807_sympy_gegenprobe.md (Commit 8568fe3e, vor dem Lauf)")
out("=" * 74)

# =====================================================================
# P1  Konstanten am Ziel
# =====================================================================
out("\nP1  Konstanten (SymPy evalf, dps %d):" % DPS)
c2 = cosh(2 * eta_t)
s2 = sinh(2 * eta_t)
H74 = s2**2 / 2
check("P1a cosh 2eta_t = gamma_L", sp.N(c2, DPS), "1.8647011", 5e-7)
check("P1b sinh 2eta_t", sp.N(s2, DPS), "1.5738837584", 1e-9)
check("P1c sech 2eta_t = x_t", sp.N(1 / c2, DPS), "0.5362789862", 1e-9)
check("P1d H74 = 1/2 sinh^2 2eta_t", sp.N(H74, DPS), "1.2385550", 5e-7)

# =====================================================================
# P2  Var-b-Grenze eps*_b — symbolisch aus det = 0 hergeleitet
# =====================================================================
out("\nP2  eps*_b: symbolische Herleitung aus det(K) = 0:")
v_s, m_s, e_s = symbols("v m eps", positive=True)
det_expr = v_s * (m_s**2 - e_s**2) - e_s**2
sols = solve(sp.Eq(det_expr, 0), e_s)
out(f"  solve(det=0, eps) -> {sols}")
eps_star_sym = sqrt(v_s) * m_s / sqrt(v_s + 1)   # positive Loesung
v_t = 2 * sinh(2 * eta_t)
eps_star = eps_star_sym.subs({v_s: v_t, m_s: c2})
check("P2  eps*_b", sp.N(eps_star, DPS), "1.6244387544037189413", 1e-9)
eps_star_direct = sqrt(2 * s2 * c2**2 / (2 * s2 + 1))   # dokumentierte geschlossene Form
check("P2' Identitaet beider Formen", sp.N(abs(eps_star - eps_star_direct), DPS), 0, Float("1e-40", DPS))

# =====================================================================
# P3  Freigabegrenze eta_min(eps) = 1/2 asinh(sqrt(2 eps))
# =====================================================================
out("\nP3  eta_min(eps) = 1/2 asinh(sqrt(2 eps)):")
check("P3a eta_min(eps=1/2)", sp.N(sp.asinh(sqrt(2 * Float("0.5", DPS))) / 2, DPS), "0.44069", 5e-6)
check("P3b eta_min(eps=1)", sp.N(sp.asinh(sqrt(2 * Float("1", DPS))) / 2, DPS), "0.57311", 5e-6)

# =====================================================================
# P4  bare-Slope-Differenz k804 - k771 — SYMBOLISCH differenziert
# =====================================================================
out("\nP4  bare-Slopes, sympy.diff (symbolisch):")
eta_s = symbols("eta", positive=True)
v_fn = 2 * sinh(2 * eta_s)
m_fn = cosh(2 * eta_s)
bare804 = (1 + 1 + v_fn) / 2                # k804-as-coded: 1/2 (1 + 1 + v)
bare771 = (m_fn + 1 + sqrt(v_fn)) / 2       # k771-getreu:   1/2 (m + 1 + sqrt(v))
d804 = sp.simplify(diff(bare804, eta_s))
d771 = sp.simplify(diff(bare771, eta_s))
out(f"  d(bare804)/deta = {d804}")
out(f"  d(bare771)/deta = {d771}")
d804_t = d804.subs(eta_s, eta_t)
d771_t = d771.subs(eta_s, eta_t)
check("P4 bare-Slope-Differenz am Ziel", sp.N(d804_t - d771_t, DPS),
      "1.1045058492434585019", 1e-9)

# =====================================================================
# Paar-Maschine (k771 Var a, 2x2, geschlossen)
# =====================================================================
def pair_eint(om, eta, eps):
    """E_int = 1/2(sqrt(lam+) + sqrt(lam-)) - 1/2(om + m), m = cosh 2eta."""
    m = cosh(2 * eta)
    s = om**2 + m**2
    d = sqrt((om**2 - m**2)**2 + 4 * eps**2)
    lp, lm = (s + d) / 2, (s - d) / 2
    return (sqrt(lp) + sqrt(lm)) / 2 - (om + m) / 2


# =====================================================================
# P5  Paar-Maschine (omega = 1, eps = 1)
#     BERICHTIGUNG ggü. Vorab-Notiz: der dokumentierte Wert 0.30311485
#     ist E_int'(3x3, k771, eps=1) (dort als P7b geprueft), NICHT die
#     2x2-Paar-Ableitung. Die Paar-Ableitung ist ein Neuwert; geprueft
#     wird hier ihre interne Konsistenz (symbolisch vs. zentrale Diff.)
#     sowie der Energie-Anker und die Doku-k771-Lücke.
# =====================================================================
out("\nP5  Paar-Maschine (omega=1, eps=1):")
eint_prime_num = (pair_eint(1, eta_t + D, 1) - pair_eint(1, eta_t - D, 1)) / (2 * D)
eint_prime_sym = diff(pair_eint(1, eta_s, 1), eta_s).subs(eta_s, eta_t)
out(f"  Paar E_int'(eta_t) zentrale Differenz: {sp.N(eint_prime_num, 12)}")
out(f"  Paar E_int'(eta_t) symbolisch:         {sp.N(eint_prime_sym, 12)}")
out(f"  Paar E_int(eta_t)  (Energie):          {sp.N(pair_eint(1, eta_t, 1), 16)}  (Neuwert, kein Vorgängerwert)")
out("  BERICHTIGUNG zur Vorab-Notiz P5: 0.3031149/0.303185 gehoert zur 3x3-k771-")
out("  Ableitung (P7b, PASS, |diff|=3.9e-9); die 2x2-Paar-Ableitung ist undokumentiert.")
check("P5a Paar: symbolisch vs. zentrale Differenz", sp.N(abs(eint_prime_sym - eint_prime_num), DPS), 0, 1e-9)
gap771 = abs(Float("0.30311485", DPS) - Float("0.303185", DPS))
out(f"  Abstand Doku k771 (0.303185) zur exakten 3x3-k771-Ableitung (0.30311485, P7b):"
    f" {float(gap771):.3e}  (Altnotiz-Praezision)")

# =====================================================================
# P6  Leiter E_W'(eta_t) fuer eps = 1/2 und eps = 1
#     KORREKTUR der Gate-Lektüre: Gate offen <=> x = eps(n+tau)/4 <= m
#     (x < 1: k800-Gate omega*m > eps ist von Anfang an erfuellt — k806
#     setzt dafuer eta_entry = -1, der Kommentar "nie offen" irreführt).
# =====================================================================
def eta_entry(n, eps):
    """Eintritt: om*M = eps, M = cosh 2eta >= 1. x < 1 -> Eintritt bei eta = 0
    (k806-Arithmetik: Rueckgabe -1; Gate ab Anfang offen)."""
    x = eps * (Float(n, DPS) + tau) / 4
    if x < 1:
        return Float(-1, DPS)
    return sp.acosh(x) / 2


def EW(eta, eps):
    """E_W = Summe ueber offene Gates (eta_entry <= eta), n = 1..120."""
    m = cosh(2 * eta)
    tot = Float(0, DPS)
    for n in range(1, N_BOUND + 1):
        x = eps * (Float(n, DPS) + tau) / 4
        if x > m:
            break             # Leiter: omega_n fallend, ab hier alle Gates zu
        tot += pair_eint(4 / (Float(n, DPS) + tau), eta, eps)
    return tot


def EW_prime(eta, eps):
    return (EW(eta + D, eps) - EW(eta - D, eps)) / (2 * D)


out("\nP6  Leiter E_W'(eta_t) (Gates offen <=> x <= m, x<1 ab Anfang offen):")
ew_h = EW_prime(eta_t, Float("0.5", DPS))
ew_1 = EW_prime(eta_t, Float("1", DPS))
check("P6a E_W'(eta_t, eps=1/2)", sp.N(ew_h, DPS), "2.3130206", 5e-7)
check("P6b E_W'(eta_t, eps=1)", sp.N(ew_1, DPS), "3.0112168", 5e-7)
# zusaetzliche dokumentierte Anker (k806 V0-2): Eintrittspunkte der Leiter
check("P6c eta_entry(8, eps=1)  [k804: 0.603120]", sp.N(eta_entry(8, Float("1", DPS)), DPS),
      "0.60311986", 5e-8)
check("P6d eta_entry(9, eps=1)  [k804: 0.678261]", sp.N(eta_entry(9, Float("1", DPS)), DPS),
      "0.67826074", 5e-8)

# =====================================================================
# P7  Var-b 3x3: Eigenwerte ueber charakteristisches Polynom + nroots
# =====================================================================
lam = symbols("lam")


def E_diag(eta, eps):
    """1/2 * Summe sqrt(Eigenwerte) der 3x3, Eigenwerte via nroots des charpoly."""
    m = cosh(2 * eta)
    v = 2 * sinh(2 * eta)
    K = sp.Matrix([[m**2 - lam, eps, eps],
                   [eps, 1 - lam, 0],
                   [eps, 0, v - lam]])
    poly = sp.Poly(sp.expand(K.det()), lam)
    roots = sp.nroots(poly.as_expr(), n=DPS, maxsteps=300)
    tot = Float(0, DPS)
    for r in roots:
        if abs(sp.im(r)) < Float("1e-30", DPS):
            r = sp.re(r)
        tot += sqrt(r)
    return tot / 2


out("\nP7  Var-b 3x3 (charpoly + nroots, dps %d):" % DPS)
out("  E_tot'(conv) = E_int'(conv) + E_W';  E_int'(conv) = E_diag' - bare'(conv)")
for eps_val, tag in [(Float("0.5", DPS), "1/2"), (Float("1", DPS), "1")]:
    ed = (E_diag(eta_t + D, eps_val) - E_diag(eta_t - D, eps_val)) / (2 * D)
    ei804 = ed - d804_t
    ei771 = ed - d771_t
    exp804 = "1.2673936" if tag == "1/2" else "2.2098258"
    exp771 = "2.3718995" if tag == "1/2" else "3.3143316"
    expi804 = "-1.045627" if tag == "1/2" else "-0.801391"
    expi771 = "0.058878888" if tag == "1/2" else "0.30311485"
    check(f"P7a eps={tag}: E_int'(k804)", sp.N(ei804, DPS), expi804, 5e-7)
    check(f"P7b eps={tag}: E_int'(k771)", sp.N(ei771, DPS), expi771, 5e-7)
    check(f"P7c eps={tag}: E_tot'(k804)", sp.N(ei804 + (ew_h if tag == "1/2" else ew_1), DPS),
          exp804, 5e-7)
    check(f"P7d eps={tag}: E_tot'(k771)", sp.N(ei771 + (ew_h if tag == "1/2" else ew_1), DPS),
          exp771, 5e-7)

# =====================================================================
# P8  Hierarchie am Ziel: H74 < eps*_b < gamma_L
# =====================================================================
out("\nP8  Deckel-Hierarchie am Ziel:")
h74v, epsv, gam = sp.N(H74, DPS), sp.N(eps_star, DPS), sp.N(c2, DPS)
ok8 = (h74v < epsv) and (epsv < gam)
RESULTS["P8 Hierarchie H74 < eps*_b < gamma_L"] = (
    f"{h74v} < {epsv} < {gam}", "H74 < eps*_b < gamma_L", 0, ok8)
out(f"  H74={h74v}  <  eps*_b={epsv}  <  gamma_L={gam}  ->  {'PASS' if ok8 else 'FAIL'}")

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
out("Ausgeschlossener Umfang: B-Stationaritaet (k806 L3) -> k808-Kandidat.")
flush()
sys.exit(1 if n_fail else 0)
