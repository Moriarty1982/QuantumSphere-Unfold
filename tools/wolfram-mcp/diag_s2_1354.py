"""diag_s2_1354.py — Diagnose: warum failt S2 bei eps=13/54?
Vier gezielte Proben:
  D1  exakt die failende Query (n=119, m=768822847/108000000) — Retry
  D2  gleiche Query, n=5 (ist es die Groesse oder das Literal?)
  D3  n=119, m=86146983/12000000 (8-stellig, Wert "falsch", Parser-Test)
  D4  n=5, m=86146983/12000000 (Kontrolle, erwarte PASS)
"""
import sys
import time
from wolfram_check4_registerbreite import q_sum, run_query, read_appid

def main():
    key = read_appid()
    m119 = "768822847/108000000"      # 9-stellig (S2-Wert bei 13/54)
    m8dig = "86146983/12000000"       # 8-stellig (m120-Wert bei 13/54)
    eps2 = "169/2916"
    tests = (
        ("D1 n=119 m=9stellig (Retry)", q_sum(119, m119, eps2)),
        ("D2 n=5   m=9stellig        ", q_sum(5, m119, eps2)),
        ("D3 n=119 m=8stellig        ", q_sum(119, m8dig, eps2)),
        ("D4 n=5   m=8stellig        ", q_sum(5, m8dig, eps2)),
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
