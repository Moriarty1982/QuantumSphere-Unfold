# -*- coding: utf-8 -*-
"""diag_check5e.py — Laengen-Hypothese: W|A v2/query verwirft Sum-Queries
ueber ~200 Zeichen GESAMTlaenge (erkennbar an parsetiming ~0.002 und
success=false). Erklaert check4s "19-Zeichen-Literale" und "26+ Zeichen in
m-Position" als Schatten derselben Grenze.

  H1  geplante A1-S2-Query, m 15 s.f., e2 12 s.f.  -> 199 Z.  (muss laufen)
  H2  wie H1, e2 15 s.f.                           -> 201 Z.  (muss failen,
      wenn die Grenze bei ~200 liegt)
  H3  A1-S1-Query, m1 15 s.f., e2 12 s.f.          -> ~199 Z.
  H4  AB-Query top-level (no Sum), m1 15 s.f.      -> ~110 Z.
  H5  A4-S2-Query (eps*_b-Literale), n=5           -> ~190 Z.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from wolfram_wa_check import read_appid, query_wa

TAU = "359781/500000"


def pair(q, m, e2):
    return (f"((Sqrt[16/({q})^2 + ({m})^2 + 2*Sqrt[16/({q})^2*({m})^2 - ({e2})]]"
            f" - 4/({q}) - ({m}))/2)")


M2_15 = "1.86470107120559"     # 15 s.f.
M1_15 = "1.88046615546411"     # 15 s.f.
E2_12 = "0.00397660610686"     # 12 s.f.
E2_15 = "0.003976606106855754"  # 16 s.f.
C_15 = "1.62443875440372"      # eps*_b, 15 s.f.
M1A4 = "2.30024724380477"      # eps*_b*(6-tau)/4, 15 s.f.
M2A4 = "1.86436756514694"      # eps*_b*(5-tau)/4, 15 s.f.
E2A4 = "2.63880155167"         # eps*_b^2, 12 s.f.


def q_s2(n, m, e2):
    return f"N[Sum[{pair(f'k-{TAU}', m, e2)},{{k,1,{n}}}],30]"


def q_ab(n1, m):
    return (f"N[(Sqrt[16/({n1} - {TAU})^2+({m})^2]"
            f" - (4/({n1} - {TAU})+({m})))/2,30]")


PROBES = [
    ("H1 A1-S2, 199 Z.", q_s2(119, M2_15, E2_12)),
    ("H2 A1-S2, 201 Z.", q_s2(119, M2_15, E2_15)),
    ("H3 A1-S1, ~199 Z.", q_s2(119, M1_15, E2_12)),
    ("H4 AB top-level", q_ab(120, M1_15)),
    ("H5 A4-S2, n=5", q_s2(5, M2A4, E2A4)),
]


def main():
    key = read_appid()
    if not key:
        print("KEIN KEY")
        return 2
    print(f"key_len={len(key)}")
    for name, code in PROBES:
        print(f"\n--- {name}  (len={len(code)})")
        try:
            qr = query_wa(key, code)
        except Exception as exc:
            print(f"  Netzwerk-Fehler: {exc}")
            continue
        ok = qr.get("success")
        print(f"  success={ok}")
        if not ok:
            print(f"  parsetiming={qr.get('parsetiming')}")
        else:
            for pod in qr.get("pods", []):
                if pod.get("title") == "Result":
                    for sub in pod.get("subpods", []):
                        print(f"  Result: {sub.get('plaintext')}")
                    break
    return 0


if __name__ == "__main__":
    sys.exit(main())
