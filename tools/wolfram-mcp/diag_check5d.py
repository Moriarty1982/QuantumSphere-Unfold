# -*- coding: utf-8 -*-
"""diag_check5d.py — vierte Bisektion: exakter Pfad in Split-Architektur.

Befund diag_check5c.py: F4 (Cosh[2*61753/100000] im m-Slot) OK mit 30
Stellen; F1/F2 (17-stellige Dezimale in m und e2) OK; F7/F8 (tiefe
Sqrt-Verschachtelung, 205 Z.) FAIL. check4-Architektur (S1-, S2-, AB-Query
getrennt, Combo mit to_wl_number) ist damit der Weg. Stufen:

  G1  S2-Form exakt: m = G, e2 = (4*G*500000/D)^2 (Ausdruck im e2-Slot), n=5
  G2  S1-Form exakt, voll substituierter Summand (~185 Z.), n=5
  G3  S1-Form mit Ausdruck-m1 (G*R/D im m-Slot) + e2-Ausdruck, n=5
  G4  AB-Form top-level mit Ausdruck-m1 (kein Sum)
  G5  G2 bei n=119
  G6  G1 bei n=119

Wenn G1+G2 (oder G3) und G4 laufen: Pfad A komplett exakt (30-stellige
S1/S2/AB), Combo mit 30-stelligen Dezimalen (check4-C2/C3-Präzedenz).
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from wolfram_wa_check import read_appid, query_wa

TAU = "359781/500000"
D1v = 59140219
R1v = 59640219
G = "Cosh[2*61753/100000]"
QK = "(500000*k-359781)"
M1EXPR = f"({G}*{R1v}/{D1v})"
E2EXPR = f"(4*{G}*500000/{D1v})^2"


def pair(q, m, e2):
    return (f"((Sqrt[16/({q})^2 + ({m})^2 + 2*Sqrt[16/({q})^2*({m})^2 - ({e2})]]"
            f" - 4/({q}) - ({m}))/2)")


def sub_s1():
    """Voll substituierter S1-Summand (m = G*R/D, e2 = 16G^2Q^2/D^2)."""
    return (f"((Sqrt[16*500000^2/{QK}^2 + {G}^2*({R1v})^2/({D1v})^2 "
            f"+ 2*Sqrt[16*{G}^2*500000^2*(({R1v})^2-{QK}^2)/({QK}^2*({D1v})^2)]] "
            f"- 4*500000/{QK} - {G}*{R1v}/{D1v})/2)")


PROBES = [
    ("G1 S2 exakt, e2-Ausdruck, n=5",
     lambda: f"N[Sum[{pair(f'k-{TAU}', G, E2EXPR)},{{k,1,5}}],30]"),
    ("G2 S1 exakt substituiert, n=5",
     lambda: f"N[Sum[{sub_s1()},{{k,1,5}}],30]"),
    ("G3 S1 Ausdruck-m1 + e2-Ausdruck, n=5",
     lambda: f"N[Sum[{pair(f'k-{TAU}', M1EXPR, E2EXPR)},{{k,1,5}}],30]"),
    ("G4 AB top-level, Ausdruck-m1",
     lambda: (f"N[(Sqrt[16/(6 - {TAU})^2+{M1EXPR}^2] "
              f"- (4/(6 - {TAU})+{M1EXPR}))/2,30]")),
    ("G5 G2 bei n=119",
     lambda: f"N[Sum[{sub_s1()},{{k,1,119}}],30]"),
    ("G6 G1 bei n=119",
     lambda: f"N[Sum[{pair(f'k-{TAU}', G, E2EXPR)},{{k,1,119}}],30]"),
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
            print(f"  parsetiming={qr.get('parsetiming')}  len(input)={len(qr.get('inputstring',''))}")
        else:
            for pod in qr.get("pods", []):
                if pod.get("title") == "Result":
                    for sub in pod.get("subpods", []):
                        print(f"  Result: {sub.get('plaintext')}")
                    break
    return 0


if __name__ == "__main__":
    sys.exit(main())
