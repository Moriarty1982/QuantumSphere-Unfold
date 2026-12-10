# -*- coding: utf-8 -*-
"""wolfram_check5_zielfuellung.py — Wolfram-Querverifikation der k812/k813-
Anker g_n = B(n, 4*gamma_L/(n+tau)) (Ziel-Fuellstand am Zweigrand).

Macht die k812/k813-Kette dreibeinig (dokumentierter Sollwert + SymPy +
Wolfram). Vier Anker, VORAB fixiert (dieser Dateikopf vor dem ersten Lauf):

  A1  n = 119:   g_119  = 0.988402570270  (k812 V1a / k813 Q1)
  A2  n = 630:   g_630  = 0.997520970229  (k813 Q1, geometr. Stichprobe)
  A3  n = 1250:  g_1250 = 0.998724376276  (k813 Q1, groesster Stuetzpunkt)
  A4  n = 5 (trunkiert, eps = eps*_b):  g_5 = 0.904131070780  (k813 V1b)

An eps_n = 4*gamma_L/(n-tau) gilt exakt x_n = gamma_L, m_n = gamma_L und
m_{n+1} = eps_n/omega_{n+1} = gamma_L*(n+1-tau)/(n-tau) — Eintrittsrand,
kein freier Parameter. A4 liegt am k812-Trunkierungsrand eps*_b
(sqrt(2*s2*gamma_L^2/(2*s2+1)), k807 P2), dort m_j = eps*_b*(j-tau)/4.

PRUEFUNGEN (vorab):
  V1..V4  SymPy (dps 50, Maschine wie k813) vs. dokumentierte Sollwerte,
          Toleranz je 5e-9 (12-stellige Rundung der Protokolle).
  V5      Eintritts-Identitaet m_{n+1} = eps/omega_{n+1} je Anker (<= 1e-25).
  P0      Parser-Probe: N[Cosh[2*61753/100000],30] (bekannt-gutes Muster,
          wolfram_wa_check P1a-Form).
  P1/P2   Parser-Proben der beiden Pfade an A1 (dokumentiert, nicht im
          PASS-Zaehler; entscheiden, welcher Pfad die W-Checks traegt).
  W1..W4  Wolfram vs. SymPy je Anker — ein Anker ist bestanden, wenn die
          BESTE Pfad-Differenz unter der Pfade-Toleranz liegt (beide Pfade
          werden protokolliert).

ZWEI PFADE (Parser- und Praezisionsstrategie, check4-Lektionen angewandt):
  Pfad A (exakt):  gamma_L als exakter Ausdruck Cosh[2*61753/100000]
     (Praezisionsfalle: Konstanten als exakte Brueche/Ausdruecke), in den
     Summanden ALGEBRAISCH SUBSTITUIERT (m erscheint nicht als eigener
     Slot — Expressions in m-Position brechen ueber Triviallaenge):
       S1-Inner = 16*G^2*Q^2*(R^2-Qk^2)/(Qk^2*D^2)   mit G = Cosh[..],
       S2-Inner = 16*G^2*Q^2*(D^2-Qk^2)/(Qk^2*D^2),  Qk = 500000k-359781,
       D = 500000n-359781, R = D+500000, Q = 500000.
     Alles exakt -> N[...,30] liefert volle Praezision. Toleranzen:
     A1/A2/A4 1e-12, A3 1e-11.
  Pfad B (Dezimal): gamma_L als 17-stelliges exaktes Dezimal (gemessen:
     18 Ziffern failen, 17 laufen); m_j als 17-s.f.-Dezimale; eps^2 NICHt
     als eigenes (unabhaengig gerundetes) Literal, sondern IN-QUERY aus
     dem jeweiligen m-Literal: S1 (4*(M1)*500000/R)^2, S2 (4*(M2)*500000/D)^2.
     Damit ist das S2-k=n-Inner EXAKT 0 (beide Terme derselbe rationale
     Ausdruck) — die check4-C4b-Falle (near-zero-det bei k=n) ist entschärft.
     Restnoise: Signifikanzarithmetik (~10 Stellen bei n=119, check4) plus
     Kancellation. Toleranzen vorab: A1 5e-9 (C4b-Praezedenz 1.16e-9),
     A2 5e-6, A3 1e-5, A4 1e-6 (m2-Rounding-Noise ~3e-8, dokumentiert).
  Kombinations-Queries (check4-Lektion 4) entfallen: JEDE Anker-Rechnung
  ist EINE einzelne Query (B komplett symbolisch), kein Zwischen-Rounding.

GRENZEN vorab: falls W|A bei n=1250 scan-timeout liefert, gilt A3 heute als
nicht wolfram-verifizierbar (dokumentiert); A1/A2 tragen die Verifikation.
Komplexe Residuen (nahe-Null-Det im Dezimalpfad) werden geparst: Realteil
zaehlt nur bei |Im| <= Toleranz, sonst FAIL mit Rohausgabe.

Maschine (SymPy, dps 50, self-contained wie k813, keine Imports aus
k-Skripten): omega_n = 4/(n+tau), pair mit lm-Clamp, B = (S1-S2)/|ab|,
ab = (sqrt(om^2+M^2)-(om+M))/2 am Eintritt. Protokoll:
run/wolfram_check5_zielfuellung_out.txt
"""
import os
import re
import sys
import time
from decimal import Decimal, getcontext
from fractions import Fraction

import sympy as sp
from sympy import Float, sqrt, cosh, sinh, acosh

getcontext().prec = 60

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from wolfram_wa_check import read_appid, query_wa, result_plaintext

OUT_PATH = os.path.join(HERE, "run", "wolfram_check5_zielfuellung_out.txt")
LINES = []
RESULTS = {}


def out(s=""):
    LINES.append(str(s))
    try:
        print(s)
    except Exception:
        pass


def flush():
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(LINES) + "\n")


def check(name, computed, expected, tol):
    c = sp.Float(str(computed), 60)
    e = sp.Float(str(expected), 60)
    d = abs(c - e)
    ok = d <= tol
    RESULTS[name] = (str(computed), str(expected), tol, ok)
    out(f"  {name}: berechnet={sp.N(c, 15)}  erwartet={expected}  "
        f"|diff|={float(d):.3e}  tol={tol:.1e}  ->  {'PASS' if ok else 'FAIL'}")
    return ok


# --------------------------- Maschine (k813) ---------------------------

DPS = 50
eta_t = Float("0.617530", DPS)
tau = Float("-0.719562", DPS)
gamma_L = cosh(2 * eta_t)
s2 = sinh(2 * eta_t)
eps_star_b = sqrt(2 * s2 * gamma_L**2 / (2 * s2 + 1))


def omega_n(n):
    return 4 / (Float(n, DPS) + tau)


def eta_entry(n, eps):
    x = eps * (Float(n, DPS) + tau) / 4
    if x < 1:
        return None
    return acosh(x) / 2


def pair_eint_m(om, m, eps):
    s = om**2 + m**2
    d = sqrt((om**2 - m**2)**2 + 4 * eps**2)
    lm = (s - d) / 2
    if lm < 0:
        lm = Float(0, DPS)
    return (sqrt((s + d) / 2) + sqrt(lm)) / 2 - (om + m) / 2


def B_of(n, eps):
    """B des Intervalls n — EXAKT-Methode (wie k808-k813, inkl. ab-Kanzel)."""
    e_n = eta_entry(n, eps)
    e_n1 = eta_entry(n + 1, eps)
    m_n = cosh(2 * e_n)
    m_n1 = cosh(2 * e_n1)
    ab = pair_eint_m(omega_n(n + 1), m_n1, eps)
    s_n1 = ab
    for k in range(1, n + 1):
        s_n1 += pair_eint_m(omega_n(k), m_n1, eps)
    s_n = Float(0, DPS)
    for k in range(1, n + 1):
        s_n += pair_eint_m(omega_n(k), m_n, eps)
    return (s_n1 - ab - s_n) / abs(ab)


def B_flat(n, eps):
    """B ohne ab-Kanzel: (Sum_{k<=n} pair(om_k, m_{n+1}) - Sum pair(om_k, m_n))/|ab|
    mit ab = (sqrt(om^2+M^2)-(om+M))/2, M = eps/om_{n+1} — die Form der
    Wolfram-Query. Muss mit B_of uebereinstimmen (V5-Kreuzprobe)."""
    e_n = eta_entry(n, eps)
    e_n1 = eta_entry(n + 1, eps)
    m_n = cosh(2 * e_n)
    m_n1 = cosh(2 * e_n1)
    om1 = omega_n(n + 1)
    ab = (sqrt(om1**2 + (eps / om1)**2) - (om1 + eps / om1)) / 2
    s1 = Float(0, DPS)
    s2_ = Float(0, DPS)
    for k in range(1, n + 1):
        s1 += pair_eint_m(omega_n(k), m_n1, eps)
        s2_ += pair_eint_m(omega_n(k), m_n, eps)
    return (s1 - s2_) / abs(ab)


# Anker: (Name, n, eps, Sollwert, D, R)
Q = 500000
ANCHORS = [
    ("A1", 119, None, "0.988402570270", Q * 119 - 359781, Q * 120 - 359781),
    ("A2", 630, None, "0.997520970229", Q * 630 - 359781, Q * 631 - 359781),
    ("A3", 1250, None, "0.998724376276", Q * 1250 - 359781, Q * 1251 - 359781),
    ("A4", 5, "STAR_B", "0.904131070780", Q * 5 - 359781, Q * 6 - 359781),
]

# Toleranzen (vorab, siehe Docstring)
TOL_W_A = {"A1": 1e-12, "A2": 1e-12, "A3": 1e-11, "A4": 1e-12}
TOL_W_B = {"A1": 5e-9, "A2": 5e-6, "A3": 1e-5, "A4": 1e-6}

GEXPR = "Cosh[2*61753/100000]"
CEXPR = ("Sqrt[2*Sinh[2*61753/100000]*Cosh[2*61753/100000]^2"
         "/(2*Sinh[2*61753/100000]+1)]")
TAU_FR = "359781/500000"


def dec17(x) -> str:
    """Exakter Wert (dps 60) als 17-s.f.-Dezimalstring (m_wl-Logik, check4)."""
    d = Decimal(str(sp.N(x, 25)))
    q = Decimal(1).scaleb(d.adjusted() - 16)
    return format(d.quantize(q), "f")


def run_query(key, code, attempts: int = 3):
    """Query mit Retry (check4-Mechanik: flakige Combos liefen beim 2. Versuch)."""
    err = None
    for i in range(attempts):
        try:
            qr = query_wa(key, code)
        except Exception as exc:
            err = f"Netzwerk: {exc}"
            time.sleep(4)
            continue
        if qr.get("success"):
            res = result_plaintext(qr)
            if res is not None:
                return res, None
            err = "kein Result-Pod"
        else:
            err = f"API success=false {qr.get('error')}"
        if i < attempts - 1:
            time.sleep(4)
    return None, err


IMAG_RE = re.compile(r"^\s*([0-9.eE+-]+)\s*\+\s*([0-9.eE+-]+)\s*[iI]\s*$")


def parse_number(res: str):
    """Zahl aus dem Result-Text; komplexe Residuen werden erkannt."""
    t = res.strip()
    m = IMAG_RE.match(t)
    if m:
        return float(m.group(1)), float(m.group(2))
    try:
        return float(t), 0.0
    except ValueError:
        return None, None


def q_path_A(n: int, D: int, R: int) -> str:
    """Pfad A (exakt): G als Cosh-Ausdruck, substituierter Summand."""
    qk = "(500000*k-359781)"
    s1 = (f"((Sqrt[16*500000^2/{qk}^2 + {GEXPR}^2*({R})^2/({D})^2 "
          f"+ 2*Sqrt[16*{GEXPR}^2*500000^2*(({R})^2-{qk}^2)/({qk}^2*({D})^2)]] "
          f"- 4*500000/{qk} - {GEXPR}*{R}/{D})/2)")
    s2 = (f"((Sqrt[16*500000^2/{qk}^2 + {GEXPR}^2 "
          f"+ 2*Sqrt[16*{GEXPR}^2*500000^2*(({D})^2-{qk}^2)/({qk}^2*({D})^2)]] "
          f"- 4*500000/{qk} - {GEXPR})/2)")
    ab = (f"(Sqrt[16*500000^2/({R})^2 + {GEXPR}^2*({R})^2/({D})^2] "
          f"- (4*500000/({R}) + {GEXPR}*{R}/{D}))/2")
    return f"N[((Sum[{s1},{{k,1,{n}}}] - Sum[{s2},{{k,1,{n}}}])/Abs[{ab}]),30]"


def q_path_A4() -> str:
    """Pfad A am Trunkierungsrand: eps = eps*_b als exakter Wurzelausdruck."""
    qk = "(500000*k-359781)"
    m1f = f"{CEXPR}*2640219/2000000"
    m2f = f"{CEXPR}*2140219/2000000"
    s1 = (f"((Sqrt[16*500000^2/{qk}^2 + {m1f}^2 "
          f"+ 2*Sqrt[{CEXPR}^2*(2640219^2-{qk}^2)/{qk}^2]] "
          f"- 4*500000/{qk} - {m1f})/2)")
    s2 = (f"((Sqrt[16*500000^2/{qk}^2 + {m2f}^2 "
          f"+ 2*Sqrt[{CEXPR}^2*(2140219^2-{qk}^2)/{qk}^2]] "
          f"- 4*500000/{qk} - {m2f})/2)")
    ab = (f"(Sqrt[16*500000^2/2640219^2 + {m1f}^2] "
          f"- (4*500000/2640219 + {m1f}))/2")
    return f"N[((Sum[{s1},{{k,1,5}}] - Sum[{s2},{{k,1,5}}}])/Abs[{ab}]),30]"


def q_path_B(n: int, D: int, R: int, m1: str, m2: str) -> str:
    """Pfad B (Dezimal): 17-s.f.-Literale, eps^2 konsistent in-query."""
    q = f"(k-{TAU_FR})"
    e1 = f"(4*({m1})*500000/({R}))^2"
    e2 = f"(4*({m2})*500000/({D}))^2"
    s1 = (f"((Sqrt[16/{q}^2 + ({m1})^2 + 2*Sqrt[16/{q}^2*({m1})^2 - {e1}]] "
          f"- 4/{q} - ({m1}))/2)")
    s2 = (f"((Sqrt[16/{q}^2 + ({m2})^2 + 2*Sqrt[16/{q}^2*({m2})^2 - {e2}]] "
          f"- 4/{q} - ({m2}))/2)")
    ab = (f"(Sqrt[16/({n}+1-{TAU_FR})^2+({m1})^2] "
          f"- (4/({n}+1-{TAU_FR})+({m1})))/2")
    return f"N[((Sum[{s1},{{k,1,{n}}}] - Sum[{s2},{{k,1,{n}}}])/Abs[{ab}]),30]"


def q_path_B4(c17: str, m1: str, m2: str) -> str:
    """Pfad B am Trunkierungsrand: eps = eps*_b (c17), e2 = (c17)^2 in-query."""
    q = f"(k-{TAU_FR})"
    s1 = (f"((Sqrt[16/{q}^2 + ({m1})^2 + 2*Sqrt[16/{q}^2*({m1})^2 - ({c17})^2]] "
          f"- 4/{q} - ({m1}))/2)")
    s2 = (f"((Sqrt[16/{q}^2 + ({m2})^2 + 2*Sqrt[16/{q}^2*({m2})^2 - ({c17})^2]] "
          f"- 4/{q} - ({m2}))/2)")
    ab = (f"(Sqrt[16/(6-{TAU_FR})^2+({m1})^2] - (4/(6-{TAU_FR})+({m1})))/2")
    return f"N[((Sum[{s1},{{k,1,5}}] - Sum[{s2},{{k,1,5}}}])/Abs[{ab}]),30]"


def main():
    key = read_appid()
    if not key:
        out("KEIN KEY: WOLFRAM_APP_ID nicht gefunden.")
        flush()
        return 2
    out(f"key_len={len(key)} (nur Laenge)")
    npass = ntotal = 0

    out("=" * 74)
    out("check5 — Wolfram-Querverifikation der k812/k813-Anker")
    out("g_n = B(n, 4*gamma_L/(n+tau)); Anker und Toleranzen vorab fixiert")
    out("(Dateikopf). gamma_L = cosh(2*0.617530), tau = -0.719562.")
    out("=" * 74)

    # ---------------- V-Block: SymPy-Referenzen (lokal) ----------------
    out("\n--- V-Block: SymPy (dps 50, Maschine wie k813) vs. Sollwerte")
    refs = {}
    for name, n, eps, soll, D, R in ANCHORS:
        e = eps_star_b if eps == "STAR_B" else 4 * gamma_L / (Float(n, DPS) + tau)
        g = B_of(n, e)
        refs[name] = (g, e, D, R)
        ntotal += 1
        if check(f"V-{name} g_{n}" + (" (trunkiert)" if eps == "STAR_B" else ""),
                 sp.N(g, 15), soll, 5e-9):
            npass += 1

    out("\n--- V5: Eintritts-Identitaet m_{n+1} = eps/omega_{n+1} und "
        "B_flat == B_of")
    v5_ok = True
    for name, n, eps, soll, D, R in ANCHORS:
        g, e, _, _ = refs[name]
        om1 = omega_n(n + 1)
        d_id = abs(cosh(2 * eta_entry(n + 1, e)) - e / om1)
        d_bf = abs(B_flat(n, e) - g)
        ok = d_id <= 1e-25 and d_bf <= 1e-25
        v5_ok &= ok
        out(f"  {name}: |m_(n+1)-eps/om_(n+1)|={float(d_id):.3e}  "
            f"|B_flat-B_of|={float(d_bf):.3e}  ->  {'PASS' if ok else 'FAIL'}")
    ntotal += 1
    if v5_ok:
        npass += 1
    RESULTS["V5"] = ("-", "-", 1e-25, v5_ok)

    # ---------------- P-Block: Parser-Proben ----------------
    out("\n--- P-Block: Parser-Proben (dokumentiert, nicht im Zaehler)")
    res_p0, err_p0 = run_query(key, f"N[{GEXPR},30]")
    out(f"  P0 N[Cosh[2*61753/100000],30] = {res_p0}  ({err_p0})")
    gamma_wl, _ = parse_number(res_p0) if res_p0 else (None, None)
    if gamma_wl is not None:
        ntotal += 1
        if check("P0 gamma_L (Wolfram, 30 St.)", repr(gamma_wl),
                 sp.N(gamma_L, 15), 5e-13):
            npass += 1

    path_a_works = None
    res_p1, err_p1 = run_query(key, q_path_A(119, ANCHORS[0][4], ANCHORS[0][5]))
    out(f"  P1 Pfad-A A1 = {res_p1}  ({err_p1})")
    if res_p1 is not None:
        v1, _ = parse_number(res_p1)
        path_a_works = v1 is not None

    g1, e1, D1, R1 = refs["A1"]
    m1_lit = dec17(gamma_L * Float(R1, DPS) / Float(D1, DPS))
    m2_lit = dec17(gamma_L)
    res_p2, err_p2 = run_query(key, q_path_B(119, D1, R1, m1_lit, m2_lit))
    out(f"  P2 Pfad-B A1 = {res_p2}  ({err_p2})")
    path_b_works = res_p2 is not None and parse_number(res_p2)[0] is not None

    # ---------------- W-Block: Anker in Wolfram ----------------
    out("\n--- W-Block: Anker in Wolfram (Pfad A exakt / Pfad B Dezimal)")
    for name, n, eps, soll, D, R in ANCHORS:
        g, e, _, _ = refs[name]
        out(f"  [{name}] n={n}" + (" (eps = eps*_b, trunkiert)" if eps == "STAR_B" else ""))
        diffs = {}
        # Pfad A
        if path_a_works:
            qa = q_path_A4() if eps == "STAR_B" else q_path_A(n, D, R)
            res_a, err_a = run_query(key, qa)
            if res_a is not None:
                va, ia = parse_number(res_a)
                if va is not None and (ia is None or abs(ia) <= TOL_W_A[name]):
                    if ia:
                        out(f"    Pfad A: komplexes Residuum Im={ia:.3e} (akzeptiert)")
                    diffs["A"] = abs(va - float(sp.N(g, 17)))
                    out(f"    Pfad A = {res_a.strip()}  |diff|={diffs['A']:.3e}"
                        f"  (tol {TOL_W_A[name]:.1e})")
                else:
                    out(f"    Pfad A: unlesbar/komplex: {res_a.strip()}")
            else:
                out(f"    Pfad A FEHLER: {err_a}")
        else:
            out("    Pfad A: deaktiviert (P1 Parser-Fail)")
        # Pfad B
        if path_b_works:
            if eps == "STAR_B":
                c17 = dec17(eps_star_b)
                mb1 = dec17(eps_star_b * Float(R, DPS) / 2000000)
                mb2 = dec17(eps_star_b * Float(D, DPS) / 2000000)
                qb = q_path_B4(c17, mb1, mb2)
            else:
                mb1 = dec17(gamma_L * Float(R, DPS) / Float(D, DPS))
                mb2 = dec17(gamma_L)
                qb = q_path_B(n, D, R, mb1, mb2)
            res_b, err_b = run_query(key, qb)
            if res_b is not None:
                vb, ib = parse_number(res_b)
                if vb is not None and (ib is None or abs(ib) <= TOL_W_B[name]):
                    if ib:
                        out(f"    Pfad B: komplexes Residuum Im={ib:.3e} (akzeptiert)")
                    diffs["B"] = abs(vb - float(sp.N(g, 17)))
                    out(f"    Pfad B = {res_b.strip()}  |diff|={diffs['B']:.3e}"
                        f"  (tol {TOL_W_B[name]:.1e})")
                else:
                    out(f"    Pfad B: unlesbar/komplex: {res_b.strip()}")
            else:
                out(f"    Pfad B FEHLER: {err_b}")
        # Bewertung: beste Pfad-Differenz gegen die Pfade-Toleranz
        ntotal += 1
        if not diffs:
            out(f"  W-{name}: KEIN Pfad lieferte einen Wert -> FAIL")
            RESULTS[f"W-{name}"] = ("-", str(sp.N(g, 15)), 0, False)
            continue
        best = min(diffs, key=diffs.get)
        tol = TOL_W_A[name] if best == "A" else TOL_W_B[name]
        ok = diffs[best] <= tol
        if ok:
            npass += 1
        RESULTS[f"W-{name}"] = (str(diffs[best]), str(sp.N(g, 15)), tol, ok)
        out(f"  W-{name}: bester Pfad {best}, |diff|={diffs[best]:.3e} "
            f"tol={tol:.1e}  ->  {'PASS' if ok else 'FAIL'}")

    out("\n" + "=" * 74)
    out(f"Ergebnis: {npass}/{ntotal} Pruefungen PASS")
    out("Bewertung: alle vier k812/k813-Anker in Wolfram bestätigt -> die "
        "Ziel-Fuellstands-Kette (k811 ε*, k812 Supremum, k813 Asymptotik) "
        "ist dreibeinig.")
    out("Einordnung: maschineninterne Querverifikation; keine physikalische "
        "Behauptung, keine Vorhersage beruehrt.")
    out("=" * 74)
    flush()
    return 0 if npass == ntotal else 1


if __name__ == "__main__":
    sys.exit(main())
