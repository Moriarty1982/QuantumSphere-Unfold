"""diag_s2_119_final.py — Entscheidende Messung: S2(13/54, k=1..119)
in Wolfram mit m = 17-stelligem Dezimal vs. SymPy-Exaktwert (dps 30).
Setzt die C4b-Toleranz fest: delta_B = (delta_S1 + delta_S2)/|AB|.
"""
import sys
import sympy as sp
from sympy import Float, sqrt as ssqrt
from wolfram_check4_registerbreite import q_sum, run_query, read_appid

def s2_sympy_full(eps_dec: str, n: int = 119):
    dps = 30
    tau = Float("-0.719562", dps)
    eps = Float(eps_dec, dps)
    def omega(k):
        return 4 / (Float(k, dps) + tau)
    m = eps * (Float(119, dps) + tau) / 4
    def pair(om):
        s = om**2 + m**2
        d = ssqrt((om**2 - m**2)**2 + 4 * eps**2)
        lm = (s - d) / 2
        if lm < 0:
            lm = Float(0, dps)
        return (ssqrt((s + d) / 2) + ssqrt(lm)) / 2 - (om + m) / 2
    tot = Float(0, dps)
    for k in range(1, n + 1):
        tot += pair(omega(k))
    return tot

def main():
    key = read_appid()
    ref = s2_sympy_full("0.240740740740740740740740740741")
    print(f"SymPy S2(13/54, k=1..119) = {sp.N(ref, 22)}")
    res, err = run_query(key, q_sum(119, "7.1187300648148148", "169/2916"))
    if err:
        print(f"Wolfram: FEHLER: {err}")
        return 1
    print(f"Wolfram S2(13/54, k=1..119) = {res}")
    diff = abs(float(res.strip()) - float(ref))
    print(f"|diff| = {diff:.3e}  -> delta_B = diff/0.01673 = {diff/0.01673:.3e}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
