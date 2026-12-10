"""diag_dezimal_leiter.py — Dezimal-Literal-Laenge: Wo bricht der Parser?
m119 = 7.1187300648148148148... (exakt 768822847/108000000)
Leiter: 16 (Referenz, OK), 18, 20, 22, 25, 30, 40 signifikante Stellen,
jeweils n=5, eps2 = 169/2916. Ziel: laengste funktionierende Stufe mit
>= 15 Output-Stellen (noetig fuer C4b, tol 1e-12).
"""
import sys
import time
from decimal import Decimal, getcontext
from wolfram_check4_registerbreite import q_sum, run_query, read_appid

getcontext().prec = 60

def dec_str(sig: int) -> str:
    d = Decimal(768822847) / Decimal(108000000)
    s = format(d, "f")
    # auf sig signifikante Stellen kürzen (ohne Exponent)
    neg = s.startswith("-")
    digits = s.replace("-", "").replace(".", "").lstrip("0")
    lead = len(s.replace("-", "").split(".")[0].lstrip("0"))
    keep = digits[:sig]
    out = keep[:lead] + "." + keep[lead:] if len(keep) > lead else "0." + keep.zfill(lead)[:lead]
    return ("-" if neg else "") + out

def main():
    key = read_appid()
    for sig in (16, 18, 20, 22, 25, 30, 40):
        m = dec_str(sig)
        res, err = run_query(key, q_sum(5, m, "169/2916"))
        if err:
            print(f"sig={sig:2d}  FEHLER")
        else:
            digits = len(res.replace(".", "").replace("-", "").lstrip("0"))
            print(f"sig={sig:2d}  OK  out_stellen={digits:2d}  {res}")
        time.sleep(3)
    return 0

if __name__ == "__main__":
    sys.exit(main())
