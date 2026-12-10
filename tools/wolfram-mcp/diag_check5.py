# -*- coding: utf-8 -*-
"""diag_check5.py — Bisektion der check5-Parser-Fails (success=false, leerer
Fehler). check4's bewiesene Bausteine: Sum+N[...,30] mit PAIR (m/e2-Literale)
und Combo N[((a)-(b))/Abs[(c)],15]. check5's NEUE Struktur: ZWEI Sums subtra-
hiert + Abs-Division in EINER Query. Stufen:

  D1  ein Sum, PAIR, kurze Literale, n=5           (check4-Praezedenz)
  D2  ein Sum, PAIR mit e2 = (4*(m)*500000/D)^2    (in-query-eps-Form)
  D3  zwei Sums subtrahiert, kurze Literale        (Struktur-Test)
  D4  D3 + /Abs[ab]                                (Struktur-Test)
  D5  voller Pfad-B-A1-Querytext                   (Original)
  D6  wie D5, aber N[...,15] statt 30              (Praezisions-Flag-Test)
  D7  wie D5, aber Klammern reduced: N[(Sum-Sum)/Abs[ab],30]

Jede Stufe: voller API-Fehlerkoerper bei success=false (Roh-JSON).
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
M1 = "1.8804628759712471"
M2 = "1.8647010712055882"


def pair(q, m, e2):
    return (f"((Sqrt[16/({q})^2 + ({m})^2 + 2*Sqrt[16/({q})^2*({m})^2 - ({e2})]]"
            f" - 4/({q}) - ({m}))/2)")


def ab(n1, m):
    return (f"(Sqrt[16/({n1} - {TAU})^2+({m})^2]"
            f" - (4/({n1} - {TAU})+({m})))/2")


PROBES = [
    ("D1 ein Sum, kurze e2", lambda: (
        f"N[Sum[{pair(f'k-{TAU}', '2', '1')},{{k,1,5}}],30]")),
    ("D2 ein Sum, in-query-e2", lambda: (
        f"N[Sum[{pair(f'k-{TAU}', M2, f'(4*({M2})*500000/{D1v})^2')},{{k,1,5}}],30]")),
    ("D3 zwei Sums subtrahiert", lambda: (
        f"N[(Sum[{pair(f'k-{TAU}', M1, '1')},{{k,1,5}}] "
        f"- Sum[{pair(f'k-{TAU}', M2, '1')},{{k,1,5}}]),30]")),
    ("D4 + /Abs[ab]", lambda: (
        f"N[(Sum[{pair(f'k-{TAU}', M1, '1')},{{k,1,5}}] "
        f"- Sum[{pair(f'k-{TAU}', M2, '1')},{{k,1,5}}])/Abs[{ab(6, M1)}],30]")),
    ("D5 voller Pfad-B-A1", lambda: (
        f"N[((Sum[{pair(f'k-{TAU}', M1, f'(4*({M1})*500000/{R1v})^2')},{{k,1,119}}] "
        f"- Sum[{pair(f'k-{TAU}', M2, f'(4*({M2})*500000/{D1v})^2')},{{k,1,119}}])"
        f"/Abs[{ab(120, M1)}]),30]")),
    ("D6 wie D5, N[...,15]", lambda: (
        f"N[((Sum[{pair(f'k-{TAU}', M1, f'(4*({M1})*500000/{R1v})^2')},{{k,1,119}}] "
        f"- Sum[{pair(f'k-{TAU}', M2, f'(4*({M2})*500000/{D1v})^2')},{{k,1,119}}])"
        f"/Abs[{ab(120, M1)}]),15]")),
    ("D7 reduzierte Klammern", lambda: (
        f"N[(Sum[{pair(f'k-{TAU}', M1, f'(4*({M1})*500000/{R1v})^2')},{{k,1,119}}] "
        f"- Sum[{pair(f'k-{TAU}', M2, f'(4*({M2})*500000/{D1v})^2')},{{k,1,119}}])"
        f"/Abs[{ab(120, M1)}],30]")),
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
        print(f"  query: {code[:200]}{'...' if len(code) > 200 else ''}")
        try:
            qr = query_wa(key, code)
        except Exception as exc:
            print(f"  Netzwerk-Fehler: {exc}")
            continue
        ok = qr.get("success")
        print(f"  success={ok}")
        if not ok:
            print(f"  Fehlerkoerper: {json.dumps(qr, ensure_ascii=False)[:600]}")
        else:
            for pod in qr.get("pods", []):
                if pod.get("title") == "Result":
                    for sub in pod.get("subpods", []):
                        print(f"  Result: {sub.get('plaintext')}")
                    break
    return 0


if __name__ == "__main__":
    sys.exit(main())
