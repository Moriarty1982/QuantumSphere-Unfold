# -*- coding: utf-8 -*-
"""diag_check5c.py — dritte Bisektion: Isolierung der brechenden Neuerung.

Bekannt: D1 (Summand ~120 Z., m="2", e2="1", n=5) OK; check4-Präzedenz
(Summand ~130 Z., m=18-Z.-Bruch, e2=Bruch, n=119) OK. Alles Laengere/
Neuere failt. Stufen:

  F1  D1-Struktur, m = 17-stelliges Dezimal, e2 = "1", n=5
  F2  D1-Struktur, m = "2", e2 = 21-Z.-Dezimal, n=5
  F3  wie F1 bei n=119 (S2-Query-Form von A1)
  F4  Cosh[2*61753/100000] im m-Slot, e2 = "1", n=5
  F5  check4-eigene proven-Query (m=18-Z.-Bruch, e2=Bruch) bei n=119 (Soll)
  F7  gekuerzter exakter S2-Summand: (Sqrt[(2000000*Sqrt[D^2-Qk^2]/(Qk*D)+G)^2
      + 16*500000^2/D^2] - 2000000/Qk - G)/2, ~175 Z., n=5
  F8  F7 bei n=119
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from wolfram_wa_check import read_appid, query_wa

TAU = "359781/500000"
D1v = 59140219
M2 = "1.8647010712055868"
E2 = "0.0039766061068557537"
G = "Cosh[2*61753/100000]"
QK = "(500000*k-359781)"


def pair(q, m, e2):
    return (f"((Sqrt[16/({q})^2 + ({m})^2 + 2*Sqrt[16/({q})^2*({m})^2 - ({e2})]]"
            f" - 4/({q}) - ({m}))/2)")


PROBES = [
    ("F1 Dezimal-m, kurzes e2, n=5",
     lambda: f"N[Sum[{pair(f'k-{TAU}', M2, '1')},{{k,1,5}}],30]"),
    ("F2 kurzes m, Dezimal-e2, n=5",
     lambda: f"N[Sum[{pair(f'k-{TAU}', '2', E2)},{{k,1,5}}],30]"),
    ("F3 Dezimal-m, kurzes e2, n=119",
     lambda: f"N[Sum[{pair(f'k-{TAU}', M2, '1')},{{k,1,119}}],30]"),
    ("F4 Cosh im m-Slot, n=5",
     lambda: f"N[Sum[{pair(f'k-{TAU}', G, '1')},{{k,1,5}}],30]"),
    ("F5 check4-proven (Bruch/Bruch), n=119",
     lambda: f"N[Sum[{pair(f'k-{TAU}', '177420657/25000000', '169/2916')},{{k,1,119}}],30]"),
    ("F7 gekuerzter exakter S2, n=5",
     lambda: (f"N[Sum[((Sqrt[(2000000*Sqrt[{D1v}^2-{QK}^2]/({QK}*{D1v})+{G})^2 "
              f"+ 16*500000^2/{D1v}^2] - 2000000/{QK} - {G})/2),{{k,1,5}}],30]")),
    ("F8 F7 bei n=119",
     lambda: (f"N[Sum[((Sqrt[(2000000*Sqrt[{D1v}^2-{QK}^2]/({QK}*{D1v})+{G})^2 "
              f"+ 16*500000^2/{D1v}^2] - 2000000/{QK} - {G})/2),{{k,1,119}}],30]")),
]


def main():
    key = read_appid()
    if not key:
        print("KEIN KEY")
        return 2
    print(f"key_len={len(key)}")
    for name, build in PROBES:
        code = build()
        print(f"\n--- {name}  (len={len(code)})")
        try:
            qr = query_wa(key, code)
        except Exception as exc:
            print(f"  Netzwerk-Fehler: {exc}")
            continue
        ok = qr.get("success")
        print(f"  success={ok}")
        if not ok:
            print(f"  parsetiming={qr.get('parsetiming')} inputstring[:120]={qr.get('inputstring','')[:120]}")
        else:
            for pod in qr.get("pods", []):
                if pod.get("title") == "Result":
                    for sub in pod.get("subpods", []):
                        print(f"  Result: {sub.get('plaintext')}")
                    break
    return 0


if __name__ == "__main__":
    sys.exit(main())
