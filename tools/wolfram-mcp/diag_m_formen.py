"""diag_m_formen.py — Welche m-Darstellung frisst der Parser?
  E1  n=5,   m = Tau-Formelgestalt (13*(119 - 359781/500000))/216
  E2  n=119, m = Tau-Formelgestalt
  E3  n=5,   m = Produktform (13*59140219)/(108*1000000)  (Isolation)
  E4  n=5,   m = Dezimal 7.118730065740741
Alle mit eps2 = 169/2916 (13/54). E1/E2 waeren der universelle Fix.
"""
import sys
import time
from wolfram_check4_registerbreite import q_sum, run_query, read_appid

def m_tau(j: int, p: int, q: int) -> str:
    # m_j = (p/q)*(j + tau)/4, tau = -359781/500000
    return f"({p}*({j} - 359781/500000))/(4*{q})"

def main():
    key = read_appid()
    eps2 = "169/2916"
    mE = m_tau(119, 13, 54)
    mP = "(13*59140219)/(108*1000000)"
    mD = "7.118730065740741"
    tests = (
        ("E1 n=5   tau-Form ", q_sum(5, mE, eps2)),
        ("E2 n=119 tau-Form ", q_sum(119, mE, eps2)),
        ("E3 n=5   Produkt  ", q_sum(5, mP, eps2)),
        ("E4 n=5   Dezimal  ", q_sum(5, mD, eps2)),
    )
    for name, code in tests:
        res, err = run_query(key, code)
        if err:
            print(f"{name}: FEHLER: {err}")
        else:
            print(f"{name}: OK  = {res}")
        time.sleep(3)
    return 0

if __name__ == "__main__":
    sys.exit(main())
