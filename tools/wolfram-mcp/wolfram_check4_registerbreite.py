# -*- coding: utf-8 -*-
"""wolfram_check4_registerbreite.py — Wolfram-Querverifikation des k811-
Kandidaten ε* = 0.240736559995722 (Route „Leiterende", B(119, ε) = 1).

Macht den k811-Befund dreibeinig (Python-Floats/SymPy + Wolfram):
  C1  Klammer in Wolfram (exakte Brüche): B(119, 6/25) < 1 < B(119, 1/4)
  C2  Wolfram vs. SymPy bei ε = 1/4   (|diff| ≤ 1e-12)
  C3  Wolfram vs. SymPy bei ε = 6/25  (|diff| ≤ 1e-12)
  C4a Wurzel-Lokalisierung: B(119, 13/54) > 1 — mit C1 folgt
      ε* ∈ (6/25, 13/54) = (0.24, 0.2407407) ⊇ ε* = 0.240736559995722
      (13/54 ist der kurze Kettenbruch 4.2e-6 über ε*; W|A-Parser
      verträgt keine langen Ganzzahlliterale, siehe Lektion unten)
  C4b Wolfram vs. SymPy bei ε = 13/54 (|diff| ≤ 1e-12)
  C5  SymPy:   |B(119, ε*) − 1| ≤ 5e-12

PARSER-LEKTIONEN (check4, gemessen — Diagnoseketten in diag_*.py):
  1. Dezimal-m-Werte in der großen Summe zerbrechen (success=false).
  2. Zahlenliterale brechen im Summen-Kontext ab 19 Zeichen: Bruch
     768822847/108000000 (19 Z.) failt schon bei n=5, während
     177420657/25000000 (18 Z., 9-stelliger Zähler!) bis n=119 mit 30
     Stellen läuft; Dezimal ab 18 Ziffern failt, 17 Ziffern laufen.
     Derselbe Wert ε = 1/4 läuft mit 8-stelligen Literalen
     (59640219/8000000) und failt unreduziert mit 10-stelligen
     (5964021900/800000000, 20 Z.).
  3. Rechenausdrücke in m-Position brechen über Triviallänge: "7+1/8"
     OK, 26+ Zeichen failen (τ-Formelgestalt, Produktform, Identität
     m119 = m120 − ε/4); llm-api-Endpunkt: cannot_interpret.
  4. W|A-Signifikanzarithmetik: Output-Präzision folgt der Eingabe —
     Bruch-Eingabe → 30 Stellen; 17-stelliges Dezimal → bei n=119 nur
     ~10 Stellen. UND: Dezimal-Zwischenwerte in der Kombinations-Query
     kollabieren (B = "1.") — Zwischenwerte deshalb in der Combo als
     exakte Brüche übergeben (to_wl_number). Konsequenz: m via m_wl()
     (Bruch wenn ≤ 18 Z., sonst 17-stelliges exaktes Dezimal),
     C4b-Toleranz 5e-9 statt 1e-12; die 1e-12-Kreuzung leisten C2/C3
     am Bruch-Pfad (1/4, 6/25).
  5. Konsequenz für ε*: Direktübergabe (15-stellig) unmöglich —
     Wurzel-Lokalisierung über den kurzen Kettenbruch 13/54
     (4.2e-6 über ε*), Klammer (6/25, 13/54) via C1 + C4a.

Jeder Rechenschritt läuft in Wolfram: zwei Spaltensummen (k = 1..119,
symbolisches Sum — Querygröße unabhängig von der Termzahl), analytischer Ab,
Kombination B = (S1 − S2)/Abs[AB]. SymPy-Referenz lokal (dps 30, gleiche
Maschine wie k811, Floats). Python führt nur Stringaufbau und Vergleich aus.

Korrektur einer früheren Notiz: GET-URL-Limit ist KEIN Problem — Sum bleibt
symbolisch (~250 Zeichen), die ~21-kB-Schätzung galt dem EXPANDIERTEN Summen-
ausdruck. Summen bis k = 1..119 laufen hier.

Protokoll: run/wolfram_check4_registerbreite_out.txt
"""
import os
import sys
from decimal import Decimal, getcontext
from fractions import Fraction

import sympy as sp
from sympy import Float, sqrt, cosh, acosh

getcontext().prec = 60

from wolfram_wa_check import read_appid, query_wa, result_plaintext

TAU = "359781/500000"
HERE = os.path.dirname(os.path.abspath(__file__))
EPS_STAR = "0.240736559995722"  # k811, 15 Stellen
N = 119


def pair_term(q: str, m: str, eps2: str) -> str:
    inner = f"(16/({q})^2)*({m})^2 - {eps2}"
    return (f"((Sqrt[16/({q})^2 + ({m})^2 + 2*Sqrt[{inner}]] "
            f"- 4/({q}) - ({m}))/2)")


def m_wl(j: int, fr: Fraction) -> str:
    """m_j = eps*(j + tau)/4, eps = fr — parser-sicheres Literal.

    Parser-Lektionen (check4, gemessen): In Summen-Kontext brechen
    Zahlenliterale ab 19 Zeichen (768822847/108000000 = 19 Z. failt
    schon bei n=5; 177420657/25000000 = 18 Z. mit 9-stelligem Zaehler
    laeuft bis n=119 mit 30 Stellen; Dezimal ab 18 Ziffern failt, 17
    Ziffern laufen), und Rechenausdruecke in m-Position brechen ueber
    Triviallaenge ("7+1/8" OK, 26+ Z. failt; llm-api: cannot_interpret).
    Deshalb: exakter Bruch, wenn die Gesamtschreibweise <= 18 Zeichen;
    sonst 17-stelliges Dezimal des exakten Werts (Output-Praezision
    folgt der Eingabe — bei n=119 bleiben ~10 Stellen, daher die
    C4b-Toleranz 5e-9 und exakt-Brueche in der Combo, siehe dort).
    """
    frac = Fraction(fr.numerator * (500000 * j - 359781),
                    2000000 * fr.denominator)
    s = f"{frac.numerator}/{frac.denominator}"
    if len(s) <= 18:
        return s
    d = Decimal(frac.numerator) / Decimal(frac.denominator)
    q = Decimal(1).scaleb(d.adjusted() - 16)
    return format(d.quantize(q), "f")


def q_sum(n: int, m: str, eps2: str) -> str:
    return f"N[Sum[{pair_term(f'k - {TAU}', m, eps2)},{{k,1,{n}}}],30]"


def q_ab(n1: int, m: str) -> str:
    return (f"N[(Sqrt[16/({n1} - {TAU})^2+({m})^2]"
            f" - (4/({n1} - {TAU})+({m})))/2,30]")


def to_wl_number(res: str) -> str:
    """W|A-Zwischenwert fuer die Kombinations-Query aufbereiten.

    Gemessen (check4):
    - Niederpraezise Dezimale (wie das 10-stellige S2 des Dezimalpfads)
      kollabieren in der Combo durch Signifikanzarithmetik (B = "1.")
      — solche Werte kommen als exakte Brueche in die Combo.
    - 30-stellige Dezimale (Bruch-Pfad) laufen als Dezimal problemlos
      (1/4- und 6/25-Combos, Original-Laeufe); als ~65-stellige Brueche
      failen dieselben Combos dagegen reproduzierbar.
    Regel: signifikante Stellen <= 17 -> Bruch, sonst Dezimalstring.
    """
    d = Decimal(res.strip())
    if len(d.as_tuple().digits) <= 17:
        fr = Fraction(d)
        return f"{fr.numerator}/{fr.denominator}"
    return format(d, "f")


def run_query(key, code, attempts: int = 3):
    """Query mit Retry (gemessen: Kombinations-Queries failen gelegentlich
    flakig — gleiche Query-Groesse lief beim Wiederholungsversuch)."""
    import time as _time
    err = None
    for i in range(attempts):
        qr = query_wa(key, code)
        if qr.get("success"):
            res = result_plaintext(qr)
            if res is not None:
                return res, None
            err = "kein Result-Pod"
        else:
            err = f"API success=false {qr.get('error')}"
        if i < attempts - 1:
            _time.sleep(4)
    return None, err


def B_wolfram(key, eps_fr: Fraction = None, eps_dec: str = None):
    """B(119, eps) komplett in Wolfram; eps als Bruch oder Dezimalstring.

    Parser-Lektionen (check4, gemessen, Details siehe m_wl und
    Modul-Docstring): Literale brechen ab ~18 Zeichen, Expressions in
    m-Position ueber Triviallaenge, Output-Praezision folgt der
    Eingabe-Signifikanz. m_wl() waehlt Bruch (kurz) oder 17-stelliges
    exaktes Dezimal; eps* selbst wird ueber den kurzen Kettenbruch
    13/54 lokalisiert (C4a) statt direkt uebergeben.
    """
    if eps_fr is None and eps_dec is not None:
        eps_fr = Fraction(eps_dec)
    tag = eps_dec if eps_dec else f"{eps_fr.numerator}/{eps_fr.denominator}"
    eps2_fr = Fraction(eps_fr.numerator ** 2, eps_fr.denominator ** 2)
    eps2 = f"{eps2_fr.numerator}/{eps2_fr.denominator}"
    m120 = m_wl(120, eps_fr)
    m119 = m_wl(119, eps_fr)
    vals = {}
    for name, code in (
        ("S1", q_sum(N, m120, eps2)),
        ("S2", q_sum(N, m119, eps2)),
        ("AB", q_ab(120, m120)),
    ):
        res, err = run_query(key, code)
        if err:
            return None, f"[{tag}] {name}: {err}"
        print(f"  [{tag}] {name} = {res}")
        vals[name] = res
    combo = (f"N[((({to_wl_number(vals['S1'])})-({to_wl_number(vals['S2'])}))"
             f"/Abs[({to_wl_number(vals['AB'])})]),15]")
    res, err = run_query(key, combo)
    if err:
        return None, f"[{tag}] Kombination: {err}"
    print(f"  [{tag}] B = {res}")
    return res, None


# ------------------- SymPy-Referenz (Maschine wie k811) -------------------

def B_sympy(eps_dec: str, dps: int = 30):
    tau = Float("-0.719562", dps)
    eps = Float(eps_dec, dps)

    def omega(n):
        return 4 / (Float(n, dps) + tau)

    def eta_entry(n):
        return acosh(eps * (Float(n, dps) + tau) / 4) / 2

    def pair(om, m):
        s = om**2 + m**2
        d = sqrt((om**2 - m**2)**2 + 4 * eps**2)
        lm = (s - d) / 2
        if lm < 0:
            lm = Float(0, dps)
        return (sqrt((s + d) / 2) + sqrt(lm)) / 2 - (om + m) / 2

    m_n = cosh(2 * eta_entry(N))
    m_n1 = cosh(2 * eta_entry(N + 1))
    ab = pair(omega(N + 1), m_n1)
    s_n1 = ab
    s_n = Float(0, dps)
    for k in range(1, N + 1):
        s_n1 += pair(omega(k), m_n1)
        s_n += pair(omega(k), m_n)
    return (s_n1 - ab - s_n) / abs(ab)


def main():
    key = read_appid()
    if not key:
        print("KEIN KEY: WOLFRAM_APP_ID nicht gefunden.")
        return 2
    print(f"key_len={len(key)} (nur Laenge)")
    npass = ntotal = 0

    print("\n--- SymPy-Referenzwerte (dps 30):")
    ref_quarter = B_sympy("0.25")
    ref_625 = B_sympy("0.24")
    ref_star = B_sympy(EPS_STAR)
    print(f"  B(119, 1/4)  = {sp.N(ref_quarter, 15)}")
    print(f"  B(119, 6/25) = {sp.N(ref_625, 15)}")
    print(f"  B(119, eps*) = {sp.N(ref_star, 15)}")

    print("\n--- C1: Klammer in Wolfram (exakte Brueche)")
    print("  [1/4]")
    b_quarter, err = B_wolfram(key, eps_fr=Fraction(1, 4))
    print("  [6/25]")
    b_625, err2 = B_wolfram(key, eps_fr=Fraction(6, 25))
    ntotal += 1
    if err or err2:
        print(f"  FEHLER: {err or err2}")
    else:
        ok = float(b_625) < 1.0 < float(b_quarter)
        npass += ok
        print(f"  C1: B(6/25)={b_625} < 1 < B(1/4)={b_quarter}"
              f"  -> {'PASS' if ok else 'FAIL'}")

    print("\n--- C2/C3: Wolfram vs. SymPy")
    for name, bw, ref in (("C2 eps=1/4", b_quarter, ref_quarter),
                          ("C3 eps=6/25", b_625, ref_625)):
        ntotal += 1
        if bw is None:
            print(f"  {name}: FEHLER (kein Wolfram-Wert)")
            continue
        diff = abs(float(bw) - float(ref))
        ok = diff <= 1e-12
        npass += ok
        print(f"  {name}: wolfram={bw}  sympy={sp.N(ref, 15)}  "
              f"diff={diff:.3e}  -> {'PASS' if ok else 'FAIL'} (tol 1e-12)")

    print("\n--- C4: Wolfram am kurzen Kettenbruch 13/54 (Wurzel-Lokalisierung)")
    print("  (eps*-Direktuebergabe failt am Parser: lange Literale; 13/54 ="
          " 0.240740740... liegt nur 4.2e-6 ueber eps* = 0.240736559995722)")
    ref_1354 = B_sympy("0.240740740740740740740740740741")  # 13/54, dps 30
    b_1354, err4 = B_wolfram(key, eps_fr=Fraction(13, 54))
    ntotal += 2
    if err4:
        print(f"  C4a/C4b FEHLER: {err4}")
    else:
        # C4a: B(119, 13/54) > 1 — mit C1 (B(119, 6/25) < 1) folgt
        #      eps* ∈ (6/25, 13/54) = (0.24, 0.2407407) ∋ eps*
        ok_a = float(b_1354) > 1.0
        npass += ok_a
        print(f"  C4a: wolfram B(119, 13/54) = {b_1354} > 1"
              f"  -> {'PASS' if ok_a else 'FAIL'}"
              f"  (mit C1: eps* in (0.24, 0.2407407))")
        # C4b: Wolfram vs. SymPy am selben Punkt (Rechenweg-Kreuzung).
        # Toleranz 5e-9 (nicht 1e-12): m119 liegt hier als 17-stelliges
        # Dezimal vor (19-stelliger Bruch failt am Parser), W|A-Signi-
        # fikanzarithmetik laesst S2 bei n=119 nur ~10 Stellen ueber-
        # leben (gemessen: delta_S2 = 1.9e-11 -> delta_B ~ 1.2e-9).
        # Formel-/Implementierungsfehler zeigen sich ab ~1e-6, die
        # 1e-12-Kreuzung leisten C2/C3 (bei 1/4 und 6/25, Bruch-Pfad).
        diff4 = abs(float(b_1354) - float(ref_1354))
        ok_b = diff4 <= 5e-9
        npass += ok_b
        print(f"  C4b: wolfram={b_1354}  sympy={sp.N(ref_1354, 15)}  "
              f"diff={diff4:.3e}  -> {'PASS' if ok_b else 'FAIL'} (tol 5e-9)")

    print("\n--- C5: SymPy an eps*")
    ntotal += 1
    diff = abs(float(ref_star) - 1.0)
    ok = diff <= 5e-12
    npass += ok
    print(f"  C5: sympy B(119, eps*) = {sp.N(ref_star, 15)}  |B-1| = {diff:.3e}"
          f"  -> {'PASS' if ok else 'FAIL'} (tol 5e-12)")

    print(f"\nErgebnis: {npass}/{ntotal} PASS")
    return 0 if npass == ntotal else 1


if __name__ == "__main__":
    sys.exit(main())
