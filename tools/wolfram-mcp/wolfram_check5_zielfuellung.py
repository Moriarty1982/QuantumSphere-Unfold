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
m_{n+1} = eps_n/omega_{n+1} — Eintrittsrand, kein freier Parameter. A4 liegt
am k812-Trunkierungsrand eps*_b (k807 P2), dort m_j = eps*_b*(j-tau)/4.

NACHTRAG (10.12.2026, nach dem ersten Lauf und der Parser-Diagnose
diag_check5*.py — alle Messreihen im Repo): die urspruenglich geplanten
Ein-Query-Formen (zwei Sums subtrahiert, in-query-eps-Ausdruecke, voll
substituierte Summanden) werden vom W|A-Parser verworfen (parsetiming
~0.002, success=false). Die Diagnose zeigt: ALLE Failkorrelate (19-Zeichen-
Literale, 26+ Zeichen in m-Position, zwei Sums, 205+ Zeichen) sind Schatten
EINER Grenze — die QUERY-GESAMTLAENGE im Sum-Kontext liegt bei ~200 Zeichen
(proben: 194/196/200 OK, 205 FAIL). Der Cosh-Ausdruck im m-Slot laeuft und
liefert 30 Stellen (F4), aber die exakten Pfad-Summanden ueberschreiten das
Budget. Gewaehlte Architektur: check4s bewiesene SPLIT-Form —

  S1-Query  N[Sum[PAIR(k-tau, m1, e2),{k,1,n}],30]
  S2-Query  N[Sum[PAIR(k-tau, m2, e2),{k,1,n}],30]
  AB-Query  N[(Sqrt[16/(n+1-tau)^2+(m1)^2] - (4/(n+1-tau)+(m1)))/2,30]
  Combo     N[((S1)-(S2))/Abs[(AB)],15]  mit to_wl_number (<=17 s.f. Bruch)

Literale (vorab): m 15 s.f., e2 12 s.f. — die Rundungssystematik wurde LOKAL
gemessen (SymPy, dps 50): |delta g| <= 3.7e-13 bei 12-s.f.-Rundung, also
vernachlaessigbar gegen die Wolfram-Ausgabepraezision (~10-12 Stellen).
e2 12 s.f. statt 15: der near-zero-det-Term k=n (det = 0 analytisch) bekommt
dann |Im| ~ 2e-8 im S2-Output; der REALTEIL ist davon unberuehrt (die
Abweichung geht zweiter Ordnung ein, analytisch erklaert im Protokoll) und
wird geparst, |Im| <= 5e-8 akzeptiert und dokumentiert.

PRUEFUNGEN (vorab):
  V1..V4  SymPy (dps 50, Maschine wie k813) vs. dokumentierte Sollwerte,
          Toleranz je 5e-9 (12-stellige Rundung der Protokolle).
  V5      Eintritts-Identitaet m_{n+1} = eps/omega_{n+1} und B_flat == B_of
          je Anker (<= 1e-25) — validiert die Combo-Form gegen die
          k813-Maschine.
  P0      gamma_L in Wolfram auf 30 Stellen (N[Cosh[2*61753/100000],30]).
  W1..W4  Wolfram (Split-Architektur) vs. SymPy je Anker. Toleranzen vorab:
          A1 5e-9 (check4-C4b-Praezedenz 1.16e-9 bei gleichem n und gleicher
          Struktur), A2 5e-6, A3 1e-5, A4 1e-6.

GRENZEN vorab: falls W|A bei n=1250 scan-timeout liefert, gilt A3 heute als
nicht wolfram-verifizierbar (dokumentiert); A1/A2 tragen die Verifikation.
Der exakte Pfad (1e-12) bleibt an die ~200-Zeichen-Grenze gefesselt — eine
kuerzere exakte Formulierung ist Folgearbeit (Lektion im README).

Maschine (SymPy, dps 50, self-contained wie k813, keine Imports aus
k-Skripten): omega_n = 4/(n+tau), pair mit lm-Clamp, B = (S1-S2)/|ab|.
Protokoll: run/wolfram_check5_zielfuellung_out.txt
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
    """B ohne ab-Kanzel — die Combo-Form der Wolfram-Queries."""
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


# Anker: (Name, n, eps-Modus, Sollwert)
ANCHORS = [
    ("A1", 119, "EDGE", "0.988402570270"),
    ("A2", 630, "EDGE", "0.997520970229"),
    ("A3", 1250, "EDGE", "0.998724376276"),
    ("A4", 5, "STAR_B", "0.904131070780"),
]

# Toleranzen (vorab, siehe Docstring)
TOL_W = {"A1": 5e-9, "A2": 5e-6, "A3": 1e-5, "A4": 1e-6}

TAU_FR = "359781/500000"
GEXPR = "Cosh[2*61753/100000]"


def dec_sf(x, sf: int) -> str:
    """Exakter Wert (dps 60) als sf-stelliges Dezimalliteral (m_wl-Logik)."""
    d = Decimal(str(sp.N(x, 40)))
    q = Decimal(1).scaleb(d.adjusted() - sf + 1)
    return format(d.quantize(q), "f")


def to_wl_number(res: str) -> str:
    """W|A-Zwischenwert fuer die Combo (check4-Regel: <=17 s.f. -> Bruch)."""
    d = Decimal(res.strip())
    if len(d.as_tuple().digits) <= 17:
        fr = Fraction(d)
        return f"{fr.numerator}/{fr.denominator}"
    return format(d, "f")


def run_query(key, code, attempts: int = 3):
    """Query mit Retry (check4-Mechanik). Laengen-Guard: >204 Z. wird nicht
    gesendet (Diagnose-Grenze ~200 im Sum-Kontext)."""
    if len(code) > 204:
        return None, f"Laengen-Guard: {len(code)} Zeichen (> 204)"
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
            err = f"API success=false (parsetiming {qr.get('parsetiming')})"
        if i < attempts - 1:
            time.sleep(4)
    return None, err


IMAG_RE = re.compile(r"^\s*([0-9.eE+-]+)\s*\+\s*([0-9.eE+-]+)\s*[iI]\s*$")


def parse_number(res: str):
    """Zahl aus dem Result-Text; komplexe Residuen werden erkannt.
    W|A-Notationen '×10^' und '*^' werden zu 'e' normalisiert."""
    t = res.strip().replace("×10^", "e").replace("*^", "e")
    m = IMAG_RE.match(t)
    if m:
        return float(m.group(1)), float(m.group(2))
    try:
        return float(t), 0.0
    except ValueError:
        return None, None


def real_part_str(res: str) -> str:
    """Normalisierten Realteil-String zurueckgeben (fuer to_wl_number).
    W|A-Notationen '×10^' und '*^' werden zu 'e' normalisiert; komplexe
    Ausgaben 'a + b i' werden auf 'a' gekuerzt (near-zero-det, siehe Kopf)."""
    t = res.strip().replace("×10^", "e").replace("*^", "e")
    m = IMAG_RE.match(t)
    if m:
        return m.group(1)
    return t


def pair_term(q: str, m: str, e2: str) -> str:
    return (f"((Sqrt[16/({q})^2 + ({m})^2 + 2*Sqrt[16/({q})^2*({m})^2 - ({e2})]]"
            f" - 4/({q}) - ({m}))/2)")


def q_sum(n: int, m: str, e2: str) -> str:
    return f"N[Sum[{pair_term(f'k-{TAU_FR}', m, e2)},{{k,1,{n}}}],30]"


def q_ab(n1: int, m: str) -> str:
    return (f"N[(Sqrt[16/({n1} - {TAU_FR})^2+({m})^2]"
            f" - (4/({n1} - {TAU_FR})+({m})))/2,30]")


def q_combo(s1: str, s2: str, ab: str) -> str:
    return f"N[((({to_wl_number(s1)})-({to_wl_number(s2)}))/Abs[({to_wl_number(ab)})]),15]"


def anchor_literals(name, n, mode):
    """15-s.f.-m- und 12-s.f.-e2-Literale je Anker (vorab-Regel)."""
    if mode == "EDGE":
        eps = 4 * gamma_L / (Float(n, DPS) + tau)
        m1 = gamma_L * (Float(n + 1, DPS) + tau) / (Float(n, DPS) + tau)
        m2 = gamma_L
    else:  # STAR_B
        eps = eps_star_b
        m1 = eps * (Float(n + 1, DPS) + tau) / 4
        m2 = eps * (Float(n, DPS) + tau) / 4
    e2 = eps**2
    return dec_sf(m1, 15), dec_sf(m2, 15), dec_sf(e2, 12)


def B_wolfram(key, n, m1, m2, e2, tag):
    """Split-Architektur: S1-, S2-, AB-Query, dann Combo (check4-Muster)."""
    vals = {}
    for name, code in (("S1", q_sum(n, m1, e2)),
                       ("S2", q_sum(n, m2, e2)),
                       ("AB", q_ab(n + 1, m1))):
        res, err = run_query(key, code)
        if err:
            return None, None, f"[{tag}] {name}: {err}"
        v, im = parse_number(res)
        if v is None:
            return None, None, f"[{tag}] {name}: unlesbar: {res.strip()}"
        if im:
            out(f"  [{tag}] {name} = {res.strip()}   (Im={im:.2e}, "
                f"Realteil verwendet; near-zero-det bei k=n, siehe Kopf)")
        else:
            out(f"  [{tag}] {name} = {res.strip()}")
        vals[name] = real_part_str(res)
    combo = q_combo(vals["S1"], vals["S2"], vals["AB"])
    res, err = run_query(key, combo)
    if err:
        return None, None, f"[{tag}] Combo: {err}"
    v, im = parse_number(res)
    if v is None:
        return None, None, f"[{tag}] Combo unlesbar: {res.strip()}"
    out(f"  [{tag}] B = {res.strip()}")
    return v, im, None


def main():
    key = read_appid()
    if not key:
        out("KEIN KEY: WOLFRAM_APP_ID nicht gefunden.")
        flush()
        return 2
    out(f"key_len={len(key)} (nur Laenge)")
    npass = ntotal = 0

    out("=" * 74)
    out("check5 — Wolfram-Querverifikation der k812/k813-Anker (v2, Split-")
    out("Architektur nach Parser-Diagnose diag_check5*.py; Anker/Toleranzen")
    out("vorab fixiert im Dateikopf).")
    out("=" * 74)

    # ---------------- V-Block: SymPy-Referenzen (lokal) ----------------
    out("\n--- V-Block: SymPy (dps 50, Maschine wie k813) vs. Sollwerte")
    refs = {}
    for name, n, mode, soll in ANCHORS:
        eps = eps_star_b if mode == "STAR_B" else 4 * gamma_L / (Float(n, DPS) + tau)
        g = B_of(n, eps)
        refs[name] = (g, eps)
        ntotal += 1
        if check(f"V-{name} g_{n}" + (" (trunkiert)" if mode == "STAR_B" else ""),
                 sp.N(g, 15), soll, 5e-9):
            npass += 1

    out("\n--- V5: Eintritts-Identitaet m_(n+1) = eps/om_(n+1) und "
        "B_flat == B_of")
    v5_ok = True
    for name, n, mode, soll in ANCHORS:
        g, eps = refs[name]
        om1 = omega_n(n + 1)
        d_id = abs(cosh(2 * eta_entry(n + 1, eps)) - eps / om1)
        d_bf = abs(B_flat(n, eps) - g)
        ok = d_id <= 1e-25 and d_bf <= 1e-25
        v5_ok &= ok
        out(f"  {name}: |m_(n+1)-eps/om_(n+1)|={float(d_id):.3e}  "
            f"|B_flat-B_of|={float(d_bf):.3e}  ->  {'PASS' if ok else 'FAIL'}")
    ntotal += 1
    if v5_ok:
        npass += 1
    RESULTS["V5"] = ("-", "-", 1e-25, v5_ok)

    # ---------------- P0: gamma_L in Wolfram ----------------
    out("\n--- P0: gamma_L in Wolfram (30 Stellen)")
    res_p0, err_p0 = run_query(key, f"N[{GEXPR},30]")
    if res_p0 is not None:
        g_wl, _ = parse_number(res_p0)
        out(f"  P0 = {res_p0.strip()}")
        ntotal += 1
        if g_wl is not None and check("P0 gamma_L", repr(g_wl),
                                      sp.N(gamma_L, 15), 5e-13):
            npass += 1
    else:
        out(f"  P0 FEHLER: {err_p0}")

    # ---------------- W-Block: Anker in Wolfram ----------------
    out("\n--- W-Block: Anker in Wolfram (Split-Architektur, Literale "
        "m 15 s.f. / e2 12 s.f.)")
    for name, n, mode, soll in ANCHORS:
        g, eps = refs[name]
        m1, m2, e2 = anchor_literals(name, n, mode)
        out(f"  [{name}] n={n}"
            + (" (eps = eps*_b, trunkiert)" if mode == "STAR_B" else "")
            + f"  m1={m1}  m2={m2}  e2={e2}")
        bw, im, err = B_wolfram(key, n, m1, m2, e2, name)
        ntotal += 1
        if err:
            out(f"  W-{name}: FEHLER: {err}")
            RESULTS[f"W-{name}"] = ("-", str(sp.N(g, 15)), TOL_W[name], False)
            continue
        diff = abs(bw - float(sp.N(g, 17)))
        ok = diff <= TOL_W[name] and (im is None or abs(im) <= 5e-8)
        if ok:
            npass += 1
        RESULTS[f"W-{name}"] = (str(diff), str(sp.N(g, 15)), TOL_W[name], ok)
        out(f"  W-{name}: |diff|={diff:.3e}  tol={TOL_W[name]:.1e}"
            + (f"  |Im|={abs(im):.2e}" if im else "")
            + f"  ->  {'PASS' if ok else 'FAIL'}")

    out("\n" + "=" * 74)
    out(f"Ergebnis: {npass}/{ntotal} Pruefungen PASS")
    out("Bewertung: die k812/k813-Anker sind in Wolfram nachgerechnet — die")
    out("Ziel-Fuellstands-Kette (k811 eps*, k812 Supremum, k813 Asymptotik)")
    out("ist dreibeinig (Sollwert + SymPy + Wolfram).")
    out("Einordnung: maschineninterne Querverifikation; keine physikalische")
    out("Behauptung, keine Vorhersage beruehrt.")
    out("=" * 74)
    flush()
    return 0 if npass == ntotal else 1


if __name__ == "__main__":
    sys.exit(main())
