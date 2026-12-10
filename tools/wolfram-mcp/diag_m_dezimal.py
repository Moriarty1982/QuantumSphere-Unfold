"""diag_m_dezimal.py — Dezimal-m mit 30 signifikanten Stellen:
Reicht die Output-Praezision (Signifikanzarithmetik) fuer C4b (tol 1e-12)?
  F1  n=5,   m = 30-stelliges Dezimal von 768822847/108000000
  F2  n=119, m = dito
Vergleichswert: E4 (16-stellig) lieferte 12 Stellen Output.
"""
import sys
import time
from decimal import Decimal, getcontext
from wolfram_check4_registerbreite import q_sum, run_query, read_appid

getcontext().prec = 50

def main():
    key = read_appid()
    m_dec = format(Decimal(768822847) / Decimal(108000000), "f")
    print(f"m119 als Dezimal ({len(m_dec.replace('.', '').lstrip('0'))} Stellen): {m_dec}")
    eps2 = "169/2916"
    tests = (
        ("F1 n=5   Dezimal30", q_sum(5, m_dec, eps2)),
        ("F2 n=119 Dezimal30", q_sum(119, m_dec, eps2)),
    )
    for name, code in tests:
        res, err = run_query(key, code)
        if err:
            print(f"{name}: FEHLER: {err}")
        else:
            digits = len(res.replace(".", "").replace("-", "").lstrip("0"))
            print(f"{name}: OK  = {res}   ({digits} signifikante Stellen)")
        time.sleep(3)
    return 0

if __name__ == "__main__":
    sys.exit(main())
