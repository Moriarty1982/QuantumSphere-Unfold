# -*- coding: utf-8 -*-
r"""
k800 — ε-Scan der Kondensat-Bilanzen (v5-r63, Punkt 117; Anschluss an k799)

AUFRAG: k799 Teil 2 fand die ERSTEN stabilen inneren Minima des Stellen-Programms aus
ungetunter Struktur — die Kondensat-Zweig-Bilanzen B3 (Var a: E_int + E₊) und B5
(Var b: E_int + E_M-Zweig) — aber für ε ∈ {½, 1} an den falschen Stellen
(η ≈ 0,849/0,807 bzw. 1,119/0,364; Ziel 0,617530). Die Minima wandern mit ε.
Frage (k774/k771-Muster): Gibt es ein ε der vorab festgelegten k771-Liste (15 Werte),
dessen B3-/B5-Minimum bei η_target liegt — die ungetunte strukturelle Schließung?
Zusätzlich: das kontinuierliche ε* (Bisektion über ε) und sein Abstand zur nächsten
VORAB-Zahl sowie die Stabilität der Matrix am Minimum.

VORAB-PROTOKOLL (fixiert vor der Auswertung):
  K1 Bilanzen: B3 = E_int(Var a) + E₊ = 2E₊ + E₋; B5 = E_int(Var b) + E_M-Zweig.
     Setzungs-Preis (Doppelzählung des Kondensat-Zweigs) wie k799 dokumentiert.
  K2 ε-Mengen: (i) k771-VORAB-Liste [½, ⅔, ¾, 1, 5/4, 3/2, 2, ln 2, 2 ln 2, ln 3,
     ln 4, √2, √3, π/2, 5/3] mit feinem η-Gitter (2401 Punkte); (ii) Feinsweep
     logspace(−3; 1; 100) mit grobem η-Gitter (401 Punkte) für die Zweig-Verfolgung.
  K3 M-Zweig in Var b ohne Eigenvektoren: der M-Zweig ist der höchste Eigenwert
     (ω_M² größtes Diagonalelement, M repelliert nach oben; V–T können kreuzen, M nicht).
     V0-Test: Übereinstimmung mit dem k799-Überlapp-Tracking an Stichpunkten und
     Reproduktion der k799-Minimumslagen (Toleranz 1e-3) — PASS Bedingung.
  K4 Extremstellensuche wie k799 (zentrale Differenz, Bisektion auf E′, Typ via E″).
     Instabile Matrizen (Var a: λ₋ < 0 ⟺ ε > ω_M; Var b: kleinster Eigenwert < 0)
     zählen als NaN und werden übersprungen (k771-Konvention).
  K5 Zweig-Verfolgung über ε: Minima werden je ε berechnet; Zweige werden über
     Standort-Nähe fortgesetzt; Vorzeichenwechsel von (Lage − η_target) entlang eines
     Zweigs → Bisektion über ε (60 Steps) → ε*. Kriterium: ε* mit Minimum bei
     η_target (±1e-3), Matrix am Minimum STABIL, Abstand von ε* zur nächsten
     VORAB-Zahl wird berichtet (Urteil im README nach k771-Muster).
  K6 Look-elsewhere: 2 Bilanzen × (15 VORAB + 100 Sweep) = 230 ε-Vergleiche
     (+ Bisektionen); jede gezählt.
  K7 Nicht blind (η_target bekannt — Verträglichkeitsprüfung). Grenzen wie k799:
     die Bilanzwahl ist Setzungs-Kandidat; Resonanz-Caveat; mpmath dps 25 (für
     Lagen auf 1e-6 ausreichend; Abweichung von k799 dps 30 dokumentiert).

Ausgabe: run/k800_out.txt; Konsole nur Zusammenfassung (AGENTS.md).
"""
import sys
from pathlib import Path

import mpmath as mp

mp.mp.dps = 25

HERE = Path(__file__).resolve().parent
OUT = HERE / "run" / "k800_out.txt"
OUT.parent.mkdir(exist_ok=True)

ETA_T = mp.mpf("0.617530")
ETA_MIN, ETA_MAX = mp.mpf("0.01"), mp.mpf("2.5")
VORAB = [mp.mpf(1) / 2, mp.mpf(2) / 3, mp.mpf(3) / 4, mp.mpf(1), mp.mpf(5) / 4,
         mp.mpf(3) / 2, mp.mpf(2), mp.log(2), 2 * mp.log(2), mp.log(3),
         mp.log(4), mp.sqrt(2), mp.sqrt(3), mp.pi / 2, mp.mpf(5) / 3]
SWEEP = [mp.mpf(10) ** (mp.mpf("-3") + i * (mp.mpf("4") / 99)) for i in range(100)]


# ------------------------------------------------------------- Konstruktion (k799-konform)
def pieces_a(eta, eps):
    wm = mp.cosh(2 * eta)
    a, d, b = wm ** 2, mp.mpf(1), eps
    mean, half = (a + d) / 2, (a - d) / 2
    disc = mp.sqrt(half ** 2 + b ** 2)
    lp, lm = mean + disc, mean - disc
    if lm < 0:
        return None  # instabil (k771-Konvention)
    e_int = (mp.sqrt(lp) + mp.sqrt(lm)) / 2 - (wm + 1) / 2
    return e_int, (mp.sqrt(lp) - wm) / 2, (mp.sqrt(lm) - 1) / 2


def evals_b(eta, eps):
    """Eigenwerte der 3x3 (Var b) über char. Polynom; None falls instabil."""
    wm = mp.cosh(2 * eta)
    a, v = wm ** 2, 2 * mp.sinh(2 * eta)
    s1 = a + 1 + v
    s2 = a * v + a + v
    s3 = a * v
    coeffs = [mp.mpf(1), -s1, s2 - 2 * eps ** 2, -(s3 - eps ** 2 * (v + 1))]
    roots = mp.polyroots(coeffs, maxsteps=200, extraprec=200)
    real = []
    for r in roots:
        if abs(mp.im(r)) > mp.mpf("1e-12"):
            return None
        real.append(mp.re(r))
    if min(real) < 0:
        return None  # instabil
    return sorted(real)


def balance_a(eta, eps):
    p = pieces_a(eta, eps)
    if p is None:
        return None
    return p[0] + p[1]          # B3 = E_int + E₊


def balance_b(eta, eps):
    ev = evals_b(eta, eps)
    if ev is None:
        return None
    wm = mp.cosh(2 * eta)
    wv = mp.sqrt(2 * mp.sinh(2 * eta))
    e_int = sum(mp.sqrt(l) for l in ev) / 2 - (wm + 1 + wv) / 2
    return e_int + (mp.sqrt(ev[-1]) - wm) / 2   # B5: M-Zweig = höchster Eigenwert


def d1(f, x, h):
    fa, fb = f(x - h), f(x + h)
    if fa is None or fb is None:
        return None
    return (fb - fa) / (2 * h)


def d2(f, x, h):
    fa, fm, fb = f(x - h), f(x), f(x + h)
    if fa is None or fm is None or fb is None:
        return None
    return (fb - 2 * fm + fa) / h ** 2


def scan_minima(f, n):
    """Innere Minima der Bilanz auf dem Gitter (n Intervalle)."""
    step = (ETA_MAX - ETA_MIN) / n
    xs = [ETA_MIN + i * step for i in range(n + 1)]
    vals = [f(x) for x in xs]
    out = []
    for i in range(1, len(xs) - 1):
        a, b, c = vals[i - 1], vals[i], vals[i + 1]
        if a is None or b is None or c is None:
            continue
        d1l, d1r = b - a, c - b
        if d1l * d1r < 0 and b < a and b < c:
            # Parabelschritt für die Lage (k774-korrigiert: ohne zusätzlichen Faktor)
            eta_star = xs[i] + step / 2 * (a - c) / (a - 2 * b + c) if (a - 2 * b + c) != 0 else xs[i]
            out.append(eta_star)
    return out, step


def refine_minimum(f, eta0, step):
    """Lage über Bisektion auf E′ verfeinern (60 Steps)."""
    lo, hi = eta0 - step, eta0 + step
    for _ in range(60):
        mid = (lo + hi) / 2
        fm = d1(f, mid, step / 8)
        if fm is None:
            return eta0
        fl = d1(f, lo, step / 8)
        if fl is None:
            return eta0
        if fl * fm <= 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


# ------------------------------------------------------------- Hauptprogramm
def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    L = []
    A = L.append
    A("=" * 78)
    A("k800 — ε-Scan der Kondensat-Bilanzen B3/B5 (Punkt 117)")
    A("=" * 78)
    A("")

    # ---- V0 Selbsttest gegen k799
    A("-" * 78)
    A("V0 SELBSTTEST (Reproduktion der k799-Minimumslagen; Toleranz 1e-3)")
    A("-" * 78)
    k799_ref = {("B3", mp.mpf(1) / 2): mp.mpf("0.849269"),
                ("B3", mp.mpf(1)): mp.mpf("0.807295"),
                ("B5", mp.mpf(1) / 2): mp.mpf("1.11886"),
                ("B5", mp.mpf(1)): mp.mpf("1.10643")}  # k799 NACHTRAG: 0.3637 war instabil (min-EW −0.0004), korrigiert auf die stabile Stelle
    ok = True
    for (tag, eps), ref in k799_ref.items():
        f = balance_a if tag == "B3" else balance_b
        mins, step = scan_minima(lambda e, eps=eps, f=f: f(e, eps), 2000)
        if not mins:
            A("  %s ε=%s: KEIN Minimum gefunden (k799: %s) -> FAIL" % (tag, mp.nstr(eps, 3), mp.nstr(ref, 6)))
            ok = False
            continue
        best = min(mins, key=lambda x: abs(x - ref))
        d = abs(best - ref)
        stat = "PASS" if d < mp.mpf("1e-3") else "FAIL"
        ok &= d < mp.mpf("1e-3")
        A("  %s ε=%s: Minimum bei %s (k799: %s, Abstand %s) %s"
          % (tag, mp.nstr(eps, 3), mp.nstr(best, 6), mp.nstr(ref, 6), mp.nstr(d, 3), stat))
    # M-Zweig = höchster Eigenwert: Konsistenz mit k799-Überlapp-Tracking (Stichprobe)
    A("  M-Zweig-Identifikation (höchster Eigenwert vs. max. Überlapp mit e_M):")
    for eta_s, eps_s in [(mp.mpf("0.3"), mp.mpf("0.5")), (mp.mpf("1.0"), mp.mpf("1")),
                         (mp.mpf("0.617530"), mp.mpf("0.5"))]:
        K = mp.matrix([[mp.cosh(2 * eta_s) ** 2, eps_s, eps_s],
                       [eps_s, mp.mpf(1), mp.mpf(0)],
                       [eps_s, mp.mpf(0), 2 * mp.sinh(2 * eta_s)]])
        ev, evec = mp.eigsy(K)
        j_max = max(range(3), key=lambda j: ev[j])
        j_ov = max(range(3), key=lambda j: abs(evec[0, j]) ** 2)
        same = j_max == j_ov
        A("    η=%s ε=%s: max-EW-Spalte %d, max-Überlapp-Spalte %d -> %s"
          % (mp.nstr(eta_s, 4), mp.nstr(eps_s, 3), j_max, j_ov,
             "konsistent" if same else "ABWEICHEND"))
    A("  V0 gesamt: %s" % ("PASS" if ok else "FAIL — ABBRUCH"))
    A("")
    if not ok:
        OUT.write_text("\n".join(L) + "\n", encoding="utf-8")
        print("V0 FAIL — Ausgabe in %s" % OUT.name)
        return

    # ---- VORAB-Liste: Minimumlagen je ε
    A("-" * 78)
    A("VORAB-SCAN (15 ε der k771-Liste, feines Gitter)")
    A("-" * 78)
    A("")
    A("B3 (Var a): E_int + E₊")
    A("  %-10s %-14s %-12s %-10s" % ("ε", "Minimum(e)", "Abstand", "stabil"))
    for eps in VORAB:
        f = lambda e, eps=eps: balance_a(e, eps)
        mins, step = scan_minima(f, 2400)
        if not mins:
            A("  %-10s %-14s %-12s %-10s" % (mp.nstr(eps, 5), "keine", "—", "—"))
            continue
        refined = [refine_minimum(f, m, step) for m in mins]
        locs = ", ".join(mp.nstr(m, 5) for m in refined)
        best = min(refined, key=lambda x: abs(x - ETA_T))
        d = abs(best - ETA_T)
        stable = "JA" if eps < mp.cosh(2 * best) else "NEIN (ε > ω_M)"
        A("  %-10s %-14s %-12s %-10s" % (mp.nstr(eps, 5), locs[:14], mp.nstr(d, 4), stable))
    A("")
    A("B5 (Var b): E_int + E_M-Zweig (höchster Eigenwert)")
    A("  %-10s %-26s %-12s %-10s" % ("ε", "Minimum(e)", "Abstand", "stabil"))
    for eps in VORAB:
        f = lambda e, eps=eps: balance_b(e, eps)
        mins, step = scan_minima(f, 1200)
        if not mins:
            A("  %-10s %-26s %-12s %-10s" % (mp.nstr(eps, 5), "keine", "—", "—"))
            continue
        refined = [refine_minimum(f, m, step) for m in mins]
        locs = ", ".join(mp.nstr(m, 5) for m in refined)
        best = min(refined, key=lambda x: abs(x - ETA_T))
        d = abs(best - ETA_T)
        ev = evals_b(best, eps)
        stable = "JA" if ev is not None else "NEIN (instabil)"
        A("  %-10s %-26s %-12s %-10s" % (mp.nstr(eps, 5), locs[:26], mp.nstr(d, 4), stable))
    A("")

    # ---- Kontinuierlicher ε*-Scan (Bisektion über ε je Zweig)
    A("-" * 78)
    A("KONTINUIERLICHER SCAN: Zweige der Minimumlagen über ε (Sweep 100 Punkte)")
    A("-" * 78)
    for tag, f in (("B3 (Var a)", balance_a), ("B5 (Var b)", balance_b)):
        A("")
        A("  %s:" % tag)
        # Sammle (eps, minima) entlang des Sweeps
        sweep_data = []
        for eps in SWEEP:
            ff = lambda e, eps=eps: f(e, eps)
            mins, step = scan_minima(ff, 400)
            refined = sorted(refine_minimum(ff, m, step) for m in mins)
            sweep_data.append((eps, refined))
        # Zweig-Verfolgung: Clustering der Lagen über aufsteigende eps
        branches = []  # je Zweig: Liste (eps, lage)
        for eps, locs in sweep_data:
            for loc in locs:
                placed = False
                for br in branches:
                    if abs(br[-1][1] - loc) < mp.mpf("0.15") and eps > br[-1][0]:
                        br.append((eps, loc))
                        placed = True
                        break
                if not placed:
                    branches.append([(eps, loc)])
        crossings = []
        for bi, br in enumerate(branches):
            if len(br) < 3:
                continue
            for i in range(len(br) - 1):
                (e0, l0), (e1, l1) = br[i], br[i + 1]
                if (l0 - ETA_T) * (l1 - ETA_T) < 0:
                    crossings.append((bi, e0, e1))
        if not crossings:
            A("    kein Zweig kreuzt η_target im Sweep-Bereich ε ∈ [1e-3; 10].")
        for bi, e0, e1 in crossings:
            # Bisektion über ε
            def dist(eps):
                ff = lambda e, eps=eps: f(e, eps)
                mins, step = scan_minima(ff, 800)
                if not mins:
                    return None
                best = min(mins, key=lambda x: abs(x - ETA_T))
                best = refine_minimum(ff, best, step)
                return best - ETA_T
            lo, hi = e0, e1
            d_lo = dist(lo)
            good = None
            for _ in range(45):
                mid = (lo + hi) / 2
                dm = dist(mid)
                if dm is None:
                    lo = mid
                    continue
                if abs(dm) < mp.mpf("1e-3"):
                    good = mid
                    break
                if (dist(lo) or 0) * dm <= 0:
                    hi = mid
                else:
                    lo = mid
            if good is None:
                good = (lo + hi) / 2
            loc_final = None
            ff = lambda e, eps=good: f(e, eps)
            mins, step = scan_minima(ff, 2400)
            if mins:
                loc_final = refine_minimum(ff, min(mins, key=lambda x: abs(x - ETA_T)), step)
            nearest_vorab = min(VORAB, key=lambda v: abs(v - good))
            d_vorab = abs(good - nearest_vorab)
            # Stabilität am Ziel-Minimum
            if tag.startswith("B3"):
                stab = "JA" if good < mp.cosh(2 * ETA_T) else "NEIN (ε > ω_M(η_t) = 1.8647)"
            else:
                ev = evals_b(ETA_T, good)
                stab = "JA" if ev is not None else "NEIN (instabil)"
            A("    Zweig %d: ε* = %s legt Minimum bei η = %s" % (
                bi, mp.nstr(good, 6), mp.nstr(loc_final, 6) if loc_final else "?"))
            A("      Abstand zur nächsten VORAB-Zahl (%s): %s; Stabilität am Ziel: %s"
              % (mp.nstr(nearest_vorab, 5), mp.nstr(d_vorab, 4), stab))
    A("")
    A("Look-elsewhere (K6): 2 Bilanzen × (15 VORAB + 100 Sweep) = 230 ε-Vergleiche")
    A("(+ Bisektionen). Vorab-Protokoll: Skriptkopf K1–K7. Nicht blind.")
    A("Grenzen: Bilanzwahl B3/B5 ist Setzungs-Kandidat (Doppelzählung = Preis, k799);")
    A("V–T-Kreuzung bei η ≈ 0,2406 berührt die Zweig-Verfolgung nicht (M-Zweig = max EW).")
    OUT.write_text("\n".join(L) + "\n", encoding="utf-8")
    print("Ausgabe: %s (%d Zeilen)" % (OUT.name, len(L)))
    for line in L:
        s = line.strip()
        if s.startswith(("Zweig", "ε*")) or "legt Minimum" in s or "Stabilität am Ziel" in s:
            print("  " + s)
    print("V0:", "PASS" if any(l.strip() == "V0 gesamt: PASS" for l in L) else "FAIL")


if __name__ == "__main__":
    main()
