"""diag_m119_exakt.py — Kann S2 bei 13/54 mit voller Praezision laufen?
  G1  n=5, m = "7+1/8"                 (kurze Expression ueberhaupt OK?)
  G2  n=5, m = "86146983/12000000*(1-50000/59640219)"  (exaktes m119,
      alle Token <= 8 Ziffern; m119/m120 = 59140219/59640219)
  G3  n=5, m = "7.1187300648148148"    (18 Zeichen, Budget-Test)
  G4  n=5, m = "7.118730064814815"     (16-stellig, korrekter Wert)
Referenz: SymPy S2(13/54, k=1..5) lokal, dps 30.
"""
import sys
import time
import sympy as sp
from sympy import Float, sqrt as ssqrt, acosh
from decimal import Decimal, getcontext
from wolfram_check4_registerbreite import q_sum, run_query, read_appid

getcontext().prec = 60
TAU_F = Float("-0.719562", 30)

def s2_sympy(n: int, eps_dec: str):
    dps = 30
    tau = Float("-0.719562", dps)
    eps = Float(eps_dec, dps)
    def omega(k):
        return 4 / (Float(k, dps) + tau)
    def m119():
        return eps * (Float(119, dps) + tau) / 4
    def pair(om, m):
        s = om**2 + m**2
        d = ssqrt((om**2 - m**2)**2 + 4 * eps**2)
        lm = (s - d) / 2
        if lm < 0:
            lm = Float(0, dps)
        return (ssqrt((s + d) / 2) + ssqrt(lm)) / 2 - (om + m) / 2
    tot = Float(0, dps)
    for k in range(1, n + 1):
        tot += pair(omega(k), m119())
    return tot

def main():
    key = read_appid()
    ref5 = s2_sympy(5, "0.240740740740740740740740740741")
    print(f"SymPy S2(k=1..5, 13/54) = {sp.N(ref5, 20)}")
    mG1 = "7+1/8"
    mG2 = "86146983/12000000*(1 - 50000/59640219)"
    mG3 = "7.1187300648148148"
    mG4 = "7.118730064814815"
    tests = (
        ("G1 n=5  7+1/8      ", mG1),
        ("G2 n=5  exakt-Expr ", mG2),
        ("G3 n=5  Dezimal18  ", mG3),
        ("G4 n=5  Dezimal16  ", mG4),
    )
    for name, m in tests:
        res, err = run_query(key, q_sum(5, m, "169/2916"))
        if err:
            print(f"{name}: FEHLER: {err}")
        else:
            diff = abs(float(res.strip()) - float(ref5))
            print(f"{name}: OK  = {res}   |diff zu SymPy| = {diff:.3e}")
        time.sleep(3)
    return 0

if __name__ == "__main__":
    sys.exit(main())
