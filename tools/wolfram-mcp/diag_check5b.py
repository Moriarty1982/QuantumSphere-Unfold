# -*- coding: utf-8 -*-
"""diag_check5b.py — zweite Bisektion: Differenz-im-Summanden statt zwei Sums.

Befund von diag_check5.py: D1 (ein Sum, Literale) OK; D2 (Ausdruck im
e2-Slot) FAIL; D3 (zwei Sums subtrahiert) FAIL — parsetiming ~0.002, sofortige
Parser-Verwerfung. Neue Stufen (Differenzform):

  E1  Sum[(PAIR(k,m1,e2) - PAIR(k,m2,e2)),{k,1,5}], kurze e2-Literale
  E2  E1 + /Abs[ab-form] in derselben Query (eine Query je Anker?)
  E3  E2 bei n=119 (voller A1)
  E4  m-Slot = Cosh[2*61753/100000] (Funktionsanwendung, 20 Z.), kurzes e2
  E5  voll substituierte Differenz mit exakten G-Ausdruecken, n=5 (Pfad A)
  E6  E5 bei n=119

Ziel: die laengstmoegliche EINE-Query pro Anker finden, die W|A parsegt.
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
M1 = "1.8804661554641147"
M2 = "1.8647010712055868"
E2 = "0.0039766061068557537"  # dec17(eps_119^2), exakt berechnet
G = "Cosh[2*61753/100000]"


def pair(q, m, e2):
    return (f"((Sqrt[16/({q})^2 + ({m})^2 + 2*Sqrt[16/({q})^2*({m})^2 - ({e2})]]"
            f" - 4/({q}) - ({m}))/2)")


def ab(n1, m):
    return (f"(Sqrt[16/({n1} - {TAU})^2+({m})^2]"
            f" - (4/({n1} - {TAU})+({m})))/2")


QK = "(500000*k-359781)"


def pair_sub1(kq, R, D):
    """Pfad-A-S1, voll substituiert: m = G*R/D, e2 = 16*G^2*Q^2/D^2."""
    return (f"((Sqrt[16*500000^2/{kq}^2 + {G}^2*({R})^2/({D})^2 "
            f"+ 2*Sqrt[16*{G}^2*500000^2*(({R})^2-{kq}^2)/({kq}^2*({D})^2)]] "
            f"- 4*500000/{kq} - {G}*({R})/({D}))/2)")


def pair_sub2(kq, D):
    """Pfad-A-S2, voll substituiert: m = G."""
    return (f"((Sqrt[16*500000^2/{kq}^2 + {G}^2 "
            f"+ 2*Sqrt[16*{G}^2*500000^2*(({D})^2-{kq}^2)/({kq}^2*({D})^2)]] "
            f"- 4*500000/{kq} - {G})/2)")


PROBES = [
    ("E1 Diff-Sum, kurze e2, n=5", lambda: (
        f"N[Sum[({pair(f'k-{TAU}', M1, E2)} - {pair(f'k-{TAU}', M2, E2)}),{{k,1,5}}],30]")),
    ("E2 Diff-Sum + /Abs[ab], n=5", lambda: (
        f"N[Sum[({pair(f'k-{TAU}', M1, E2)} - {pair(f'k-{TAU}', M2, E2)}),{{k,1,5}}]"
        f"/Abs[{ab(6, M1)}],30]")),
    ("E3 E2 bei n=119", lambda: (
        f"N[Sum[({pair(f'k-{TAU}', M1, E2)} - {pair(f'k-{TAU}', M2, E2)}),{{k,1,119}}]"
        f"/Abs[{ab(120, M1)}],30]")),
    ("E4 m-Slot = Cosh-Ausdruck, n=5", lambda: (
        f"N[Sum[{pair(f'k-{TAU}', G, E2)},{{k,1,5}}],30]")),
    ("E5 Pfad-A-Diff substituiert, n=5", lambda: (
        f"N[Sum[({pair_sub1(QK, R1v, D1v)} - {pair_sub2(QK, D1v)}),{{k,1,5}}],30]")),
    ("E6 E5 bei n=119", lambda: (
        f"N[Sum[({pair_sub1(QK, R1v, D1v)} - {pair_sub2(QK, D1v)}),{{k,1,119}}],30]")),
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
            print(f"  Fehlerkoerper: {json.dumps(qr, ensure_ascii=False)[:300]}")
        else:
            for pod in qr.get("pods", []):
                if pod.get("title") == "Result":
                    for sub in pod.get("subpods", []):
                        print(f"  Result: {sub.get('plaintext')}")
                    break
    return 0


if __name__ == "__main__":
    sys.exit(main())
