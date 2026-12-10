"""probe_m_expr.py — Test: m als Produktausdruck mit kurzen Literalen
statt als 9-stelliger Bruch. Ziel: S2 bei eps = 13/54 zum Laufen bringen.
m119 = 13*59140219/108000000 (reduziert 9-stellig, parser-toedlich)
     = (13*59140219)/(108*1000000)  — alle Literale <= 8 Stellen.
"""
import sys
from wolfram_check4_registerbreite import q_sum, run_query, read_appid

def main():
    key = read_appid()
    m119_expr = "(13*59140219)/(108*1000000)"
    eps2 = "169/2916"
    code = q_sum(119, m119_expr, eps2)
    print(f"Query-Laenge: {len(code)}")
    print(f"Query: {code[:120]}...")
    res, err = run_query(key, code)
    if err:
        print(f"S2 (m als Ausdruck): FEHLER: {err}")
        return 1
    print(f"S2 (m als Ausdruck) = {res}")
    # Referenz: m119 exakt = 768822847/108000000 = 7.118730805...
    # erwarteter Wert ~ Summe, SymPy-Wert steht im check4-Lauf (S1 lag bei
    # -0.60122, S2 sollte nahe -0.61794 (bei 6/25) bzw. -0.61812 (bei 1/4)
    # liegen, 13/54 knapp unter 1/4 -> erwartet ~ -0.618105...)
    return 0

if __name__ == "__main__":
    sys.exit(main())
