# -*- coding: utf-8 -*-
"""wolfram_check3_s1_ruhekarte.py — Wolfram-Nachrechnung: S1-Profilanker
und Ruhekarte-Kreuzungen (k810).

Schliesst den Wolfram-Merkzettel der k808/k809/k810-Runden ab:

  Teil A — S1-Profilanker (grobe 4-5-stellige Notierungen, k810 S1):
    B(48,1/2)=0.9988, B(61,1/2)=1.001, B(19,1)=0.994, B(33,1)=1.004
  Teil B — Ruhekarte-Kreuzungen (k810 Q1), vollstaendig in Wolfram:
    eps=1/2:  B(53,1/2) < 1 <= B(54,1/2),  eta_Ruhe in [eta_e(53), eta_e(54))
              = [1.2822110, 1.2917952)
    eps=8/5:  B(13,8/5) < 1 <= B(14,8/5),  eta_Ruhe in [eta_e(13), eta_e(14))
              = [1.1371692, 1.1770846)
    mit eta_e(n) = ArcCosh(eps*(n + tau0/pi)/4)/2, ebenfalls in Wolfram.

Jeder Rechenschritt laeuft in Wolfram (exakte Brueche, N 30): zwei
Spaltensummen, analytischer Ab, Kombination B = (S1-S2)/Abs[AB].
Python fuehrt nur Stringaufbau und Toleranz-/Ungleichungsvergleich aus.

Maschine (dokumentiert k771/k804, k807/k808-Berichtigungen):
  tau0/pi = -0.719562 = -359781/500000
  omega_k = 4/(k + tau0/pi);  m_j = eps*(j + tau0/pi)/4  (Eintritt:
  cosh(2 eta_e) = x = eps*(n+tau)/4)
  pair(om, m, eps) = (sqrt(lam+) + sqrt(lam-))/2 - (om+m)/2, kompakte Form
  (sqrt(lam+) + sqrt(lam-))/2 = sqrt(om^2 + m^2 + 2 sqrt(om^2 m^2 - eps^2))/2
  (Randfall om*m = eps: innere Wurzel exakt 0 — domainsicher mit exakten
  Bruechen).
Protokoll: run/wolfram_check3_s1_ruhekarte_out.txt
"""
import os
import sys
from decimal import Decimal
from fractions import Fraction

from wolfram_wa_check import read_appid, query_wa, result_plaintext

TAU = "359781/500000"
HERE = os.path.dirname(os.path.abspath(__file__))

# Teil A: (Name, n, eps_p, eps_q, erwartet, tol)
ANCHORS = [
    ("S1a B(48,1/2)", 48, 1, 2, "0.9988", 5e-5),
    ("S1b B(61,1/2)", 61, 1, 2, "1.001", 5e-4),
    ("S1c B(19,1)", 19, 1, 1, "0.994", 5e-4),
    ("S1d B(33,1)", 33, 1, 1, "1.004", 5e-4),
]

# Teil B: Kreuzungen — (Name, n, eps_p, eps_q, Richtung)
CROSSINGS = [
    ("Q1a B(53,1/2)", 53, 1, 2, "<1"),
    ("Q1b B(54,1/2)", 54, 1, 2, ">=1"),
    ("Q1c B(13,8/5)", 13, 8, 5, "<1"),
    ("Q1d B(14,8/5)", 14, 8, 5, ">=1"),
]

# Teil B2: eta_e am Kreuzungsintervall — (Name, n, eps_p, eps_q, erwartet, tol)
ETA_E = [
    ("Q2a eta_e(53,1/2)", 53, 1, 2, "1.2822110", 5e-7),
    ("Q2b eta_e(54,1/2)", 54, 1, 2, "1.2917952", 5e-7),
    ("Q2c eta_e(13,8/5)", 13, 8, 5, "1.1371692", 5e-7),
    ("Q2d eta_e(14,8/5)", 14, 8, 5, "1.1770846", 5e-7),
]


def m_frac(j: int, p: int, q_: int) -> str:
    """m_j = eps*(j + tau0/pi)/4 mit eps = p/q — exakt VORREDUZIERT.

    Parser-Lektion (gemessen): Compound-Ausdrücke wie
    ((1)*(53 - 359781/500000))/(4*2) zerbrechen in der grossen Summe
    (success=false); reduzierte Brüche (26140219/4000000) gehen durch.
    """
    frac = Fraction(p * (500000 * j - 359781), 2000000 * q_)
    return f"{frac.numerator}/{frac.denominator}"


def pair_term(q_expr: str, m_expr: str, eps2: str) -> str:
    inner = f"(16/({q_expr})^2)*({m_expr})^2 - {eps2}"
    return (f"((Sqrt[16/({q_expr})^2 + ({m_expr})^2 + 2*Sqrt[{inner}]] "
            f"- 4/({q_expr}) - ({m_expr}))/2)")


def q_sum(n: int, m_expr: str, eps2: str) -> str:
    return f"N[Sum[{pair_term(f'k - {TAU}', m_expr, eps2)},{{k,1,{n}}}],30]"


def q_ab(n1: int, m_expr: str) -> str:
    return (f"N[(Sqrt[16/({n1} - {TAU})^2+({m_expr})^2]"
            f" - (4/({n1} - {TAU})+({m_expr})))/2,30]")


def q_eta_e(n: int, p: int, q_: int) -> str:
    x = f"(({p})*({n} - {TAU}))/(4*{q_})"
    return f"N[ArcCosh[{x}]/2,12]"


def to_wl_number(res: str) -> str:
    return format(Decimal(res.strip()), "f")


def run_query(key, code):
    qr = query_wa(key, code)
    if not qr.get("success"):
        return None, f"API success=false {qr.get('error')}"
    res = result_plaintext(qr)
    if res is None:
        return None, "kein Result-Pod"
    return res, None


def compute_B(key, n, p, q_, tag=""):
    """B(n, p/q) komplett in Wolfram; gibt (B_str, None) oder (None, err)."""
    eps2 = str(Fraction(p * p, q_ * q_))
    m_n1 = m_frac(n + 1, p, q_)
    m_n = m_frac(n, p, q_)
    vals = {}
    for name, code in (
        ("S1", q_sum(n, m_n1, eps2)),
        ("S2", q_sum(n, m_n, eps2)),
        ("AB", q_ab(n + 1, m_n1)),
    ):
        res, err = run_query(key, code)
        if err:
            return None, f"{tag}{name}: {err}"
        print(f"  {tag}{name} = {res}")
        vals[name] = res
    combo = (f"N[((({to_wl_number(vals['S1'])})-({to_wl_number(vals['S2'])}))"
             f"/Abs[({to_wl_number(vals['AB'])})]),12]")
    res, err = run_query(key, combo)
    if err:
        return None, f"{tag}Kombination: {err}"
    print(f"  {tag}B = {res}")
    return res, None


def main():
    key = read_appid()
    if not key:
        print("KEIN KEY: WOLFRAM_APP_ID nicht gefunden.")
        return 2
    print(f"key_len={len(key)} (nur Laenge)")
    npass = ntotal = 0

    print("\n=== Teil A: S1-Profilanker (k810 S1) ===")
    for name, n, p, q_, expected, tol in ANCHORS:
        ntotal += 1
        print(f"\n--- {name}")
        b, err = compute_B(key, n, p, q_)
        if err:
            print(f"  FEHLER: {err}")
            continue
        x = float(b)
        diff = abs(x - float(expected))
        ok = diff <= tol
        npass += ok
        print(f"  {name}: wolfram={b}  erwartet={expected}  diff={diff:.3e}"
              f"  -> {'PASS' if ok else 'FAIL'} (tol {tol:.0e})")

    print("\n=== Teil B: Ruhekarte-Kreuzungen (k810 Q1) ===")
    for name, n, p, q_, direction in CROSSINGS:
        ntotal += 1
        print(f"\n--- {name} (Erwartung: B {direction})")
        b, err = compute_B(key, n, p, q_)
        if err:
            print(f"  FEHLER: {err}")
            continue
        x = float(b)
        ok = (x < 1.0) if direction == "<1" else (x >= 1.0)
        npass += ok
        print(f"  {name}: wolfram={b}  B {direction}?  "
              f"-> {'PASS' if ok else 'FAIL'}")

    print("\n=== Teil B2: eta_e am Kreuzungsintervall (k810 Q1-Grenzen) ===")
    for name, n, p, q_, expected, tol in ETA_E:
        ntotal += 1
        code = q_eta_e(n, p, q_)
        res, err = run_query(key, code)
        if err:
            print(f"  {name}: FEHLER {err}")
            continue
        x = float(res)
        diff = abs(x - float(expected))
        ok = diff <= tol
        npass += ok
        print(f"  {name}: wolfram={res}  erwartet={expected}  "
              f"diff={diff:.3e}  -> {'PASS' if ok else 'FAIL'} (tol {tol:.0e})")

    print(f"\nErgebnis: {npass}/{ntotal} PASS")
    return 0 if npass == ntotal else 1


if __name__ == "__main__":
    sys.exit(main())
