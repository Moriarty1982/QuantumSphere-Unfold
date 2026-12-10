"""diag_m_expr_exakt.py — S2 mit EXAKTEM m119 als kurze Identitaet:
m119 = m120 - eps/4 = "86146983/12000000 - 13/216" (alle Token kurz).
  H1  n=5    (erwartet OK, 30-stellig)
  H2  n=119  (entscheidend: |diff zu SymPy| ~ 1e-14?)
Vergleich: Dezimal-m lieferte nur 10 Stellen (diff 1.9e-11).
"""
import sys
import time
from wolfram_check4_registerbreite import q_sum, run_query, read_appid
from diag_s2_119_final import s2_sympy_full
import sympy as sp

def main():
    key = read_appid()
    m_exact = "86146983/12000000 - 13/216"
    tests = (
        ("H1 n=5  ", q_sum(5, m_exact, "169/2916"), 5),
        ("H2 n=119", q_sum(119, m_exact, "169/2916"), 119),
    )
    for name, code, n in tests:
        res, err = run_query(key, code)
        if err:
            print(f"{name}: FEHLER: {err}")
        else:
            ref = s2_sympy_full("0.240740740740740740740740740741", n)
            diff = abs(float(res.strip()) - float(ref))
            digits = len(res.replace(".", "").replace("-", "").lstrip("0"))
            print(f"{name}: OK  = {res}  ({digits} St.)  |diff| = {diff:.3e}")
        time.sleep(3)
    return 0

if __name__ == "__main__":
    sys.exit(main())
