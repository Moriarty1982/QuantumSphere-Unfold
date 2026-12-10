# -*- coding: utf-8 -*-
"""wolfram_check2_b_anker.py — Wolfram-Nachrechnung der B-Anker (k810 S2).

Nachholung des Wolfram-Merkzettels: die beiden schaerften Anker der
Bombe-Rechnungen werden von Wolfram|Alpha (Full Results API, exakte
Brueche) unabhaengig nachgerechnet — als dritte Implementierung neben
Python-Floats (k808/k809) und SymPy (k807-k810).

Jeder Rechenschritt laeuft in Wolfram:
  1. S1 = Sum_{k=1..n} pair(omega_k, m_{n+1}, eps)   (exakte Brueche, N 30)
  2. S2 = Sum_{k=1..n} pair(omega_k, m_n,     eps)   (exakte Brueche, N 30)
  3. AB = (sqrt(omega_{n+1}^2 + m_{n+1}^2) - (omega_{n+1} + m_{n+1}))/2
     (analytischer Ab; am Eintritt exakt pair_eint, S3-Identitaet k810)
  4. B  = (S1 - S2)/Abs[AB]                          (Wolfram kombiniert)

Python fuehrt NUR Stringaufbau, -uebergabe und den Toleranzvergleich aus.
Alle Eingaben exakte rationale Zahlen (Praezisionsfalle: signifikante
Stellen der Eingabe!). Maschine: omega_k = 4/(k + tau0/pi), tau0/pi =
-0.719562 = -359781/500000; m_j = eps*(j + tau0/pi)/4 = cosh(2 eta_e(j))
am Eintritt; pair = (sqrt(lam+) + sqrt(lam-))/2 - (om + m)/2 mit
lam± = ((om^2 + m^2) ± sqrt((om^2 - m^2)^2 + 4 eps^2))/2.

Sollwerte und Toleranzen: k810_ruhekarte.py S2 (k809-Referenzen,
tol 5e-8). Protokoll: run/wolfram_check2_b_anker_out.txt
"""
import os
import sys
from decimal import Decimal

from wolfram_wa_check import read_appid, query_wa, result_plaintext

TAU = "359781/500000"  # |tau_0/pi| = 0.719562 exakt
HERE = os.path.dirname(os.path.abspath(__file__))

ANCHORS = [
    # (Name, n, m_{n+1}, m_n, eps^2, erwartet, tol)
    ("S2a B(15, 1/2)", 15, "7640219/4000000", "7140219/4000000",
     "1/4", "0.94383010", 5e-8),
    ("S2b B(8, 1)", 8, "4140219/2000000", "3640219/2000000",
     "1", "0.92675020", 5e-8),
]


def pair_term(q: str, m: str, eps2: str) -> str:
    """pair(om, m, eps) mit om = 4/q — kompakte, Wolfram-parsbare Form.

    Identitaet (lokal verifiziert, 15 Stellen): (√lam+ + √lam-)/2 =
    √(om² + m² + 2√(om² m² − eps²))/2, denn (√lam+ + √lam-)² =
    om² + m² + 2√(lam+ lam-) und lam+ lam- = om² m² − eps².
    Am Rand om·m = eps (k = n in der m_n-Summe) ist die innere Wurzel
    exakt 0 — mit exakten Bruechen everywhere domainsicher.
    """
    inner = f"(16/({q})^2)*({m})^2 - {eps2}"
    return (f"((Sqrt[16/({q})^2 + ({m})^2 + 2*Sqrt[{inner}]] "
            f"- 4/({q}) - ({m}))/2)")


def q_sum(n: int, m: str, feps2: str) -> str:
    return (f"N[Sum[{pair_term(f'k - {TAU}', m, feps2)},{{k,1,{n}}}],30]")


def q_ab(n1: int, m: str) -> str:
    q = f"{n1} - {TAU}"
    return (f"N[(Sqrt[16/({q})^2+({m})^2]"
            f" - (4/({q})+({m})))/2,30]")


def to_wl_number(res: str) -> str:
    """W|A-plaintext -> WL-sicherer Dezimalstring (fixed, exakt)."""
    d = Decimal(res.strip())
    return format(d, "f")


def run_query(key, code):
    qr = query_wa(key, code)
    if not qr.get("success"):
        return None, f"API success=false {qr.get('error')}"
    res = result_plaintext(qr)
    if res is None:
        return None, "kein Result-Pod"
    return res, None


def main():
    key = read_appid()
    if not key:
        print("KEIN KEY: WOLFRAM_APP_ID nicht gefunden.")
        return 2
    print(f"key_len={len(key)} (nur Laenge)")
    npass = 0
    for name, n, m_n1, m_n, feps2, expected, tol in ANCHORS:
        print(f"\n=== {name}: n={n} (S1: m(n+1)={m_n1}, S2: m(n)={m_n}, "
              f"4eps^2={feps2})")
        s1 = s2 = ab = None
        for tag, code in (
            ("S1", q_sum(n, m_n1, feps2)),
            ("S2", q_sum(n, m_n, feps2)),
            ("AB", q_ab(n + 1, m_n1)),
        ):
            res, err = run_query(key, code)
            if err:
                print(f"  {tag}: FEHLER {err}")
                break
            print(f"  {tag}-Query: {code}")
            print(f"  {tag} = {res}")
            if tag == "S1":
                s1 = res
            elif tag == "S2":
                s2 = res
            else:
                ab = res
        if not (s1 and s2 and ab):
            print(f"  {name}: abgebrochen (fehlende Zwischenwerte)")
            continue
        combo = (f"N[((({to_wl_number(s1)})-({to_wl_number(s2)}))"
                 f"/Abs[({to_wl_number(ab)})]),12]")
        res, err = run_query(key, combo)
        if err:
            print(f"  Kombination: FEHLER {err}")
            continue
        print(f"  Kombination: {combo}")
        print(f"  B = {res}")
        try:
            x = float(res)
        except ValueError:
            print(f"  {name}: B unlesbar '{res}'")
            continue
        diff = abs(x - float(expected))
        ok = diff <= tol
        npass += ok
        print(f"  {name}: wolfram={res}  erwartet={expected}  "
              f"diff={diff:.3e}  -> {'PASS' if ok else 'FAIL'} (tol {tol:.0e})")
    print(f"\nErgebnis: {npass}/{len(ANCHORS)} PASS")
    return 0 if npass == len(ANCHORS) else 1


if __name__ == "__main__":
    sys.exit(main())
