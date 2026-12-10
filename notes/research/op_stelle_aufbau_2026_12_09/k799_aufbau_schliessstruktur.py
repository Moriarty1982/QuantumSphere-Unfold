# -*- coding: utf-8 -*-
r"""
k799 — Aufbau der schließenden Struktur (v5-r63, Punkt 117; Anschluss an k796–k798, H543)

AUFRAG (Anschluss an "vielleicht doch weiter aufbauen", 10.12.2026): Die k798-Inventur hat
keinen Bestands-Posten für C_req bzw. T_U gefunden. Diese Runde baut weiter:
  TEIL 1 (Stabilitäts-Audit der H543-Schlusslogik): H543 sagt "trifft ein Posten, legt die
    Stelle η fest und OP1 kann geschlossen werden" — ungeprüft blieb, OB die durch
    C·sech(2η) mit C = C_req erzeugte Extremstelle ein MINIMUM ist (ein Maximum würde
    nicht schließen) und ob sie eindeutig ist. Hier gerechnet für alle 4 Fälle
    (Var. a/b × ε = ½/1).
  TEIL 2 (Zweig-Bilanzen — der strukturelle Aufbau): k771 zählte stets die Gesamtsumme
    der Nullpunkt Energien. In der exakten 2×2-Struktur zerfällt die Wechselwirkungs-
    energie in Zweig-Anteile, von denen der M-Zweig-Anteil E₊ = ½(√λ₊ − ω_M) mit
    wachsendem η FÄLLT (der zweite-Ordnungs-Shift ~ ε²/sinh²(2η) → 0). Eine Bilanz, die
    den Kondensat-tragenden Zweig zusätzlich zählt, enthält damit ein fallendes Stück
    OHNE freien Parameter — der I4-Kondensat-Kanal mit Struktur statt gestimmtem C.

VORAB-PROTOKOLL (fixiert vor der Auswertung; keine Wertebetrachtung vorher):
  A1 Konstanten: η_target = 0,617530; Ziele C_req (dokumentiert, k796/k797): Var b
     0,06504 (ε=½) / 0,33483 (ε=1); Var a 0,0379 (ε=½) / 0,1814 (ε=1). Formel
     C_req = E_int′(η_target)/(2·sech(2η)·tanh(2η)) (k796 V5). ε ∈ {½, 1} vorab
     (die registrierten Werte); KEIN weiterer freier Parameter.
  A2 Konstruktion (k771-konform, ω_T = 1): Var a: K = [[cosh²2η, ε],[ε, 1]],
     E_int = ½(√λ₊+√λ₋) − ½(ω_M+ω_T), λ± geschlossen. Var b: K = [[cosh²2η, ε, ε],
     [ε, 1, 0], [ε, 0, 2 sinh 2η]] (Kopplung M–T und M–V, die k796-NACHTRAG-
     Konvention, die C_req = 0,06504/0,33483 liefert). mpmath dps 30.
  A3 V0 Selbsttest vor der Auswertung: (i) eigsy gegen die geschlossene 2×2-Form,
     (ii) C_req-Regression gegen die 4 dokumentierten Werte (Toleranz 1e-3 — die
     dokumentierten Werte sind auf 4-5 Stellen gerundet). PASS ist Bedingung fürs
     Weiterrechnen; bei FAIL Abbruch.
  A4 Teil 1: E_ges(η) = E_int(η) + C·sech(2η) mit C = C_req (aus DIESER Implementierung
     grid-exakt; die Extremstelle am Ziel ist damit konstruiert — geprüft wird nur
     Typ, Eindeutigkeit, Globalität). Kriterien: (T1a) liegt eine Extremstelle bei
     η_target (±1e-3)? (T1b) ist sie ein MINIMUM (E″ > 0)? (T1c) gibt es WEITERE
     innere Extremstellen in [0,01; 2,5]? (T1d) ist das Ziel-Minimum das globale
     Minimum von E_ges auf dem Gitter?
  A5 Teil 2 — vorab-fixierte Bilanzliste (KEIN Tuning; jede Bilanz ohne freien
     Parameter; ε ∈ {½, 1}):
       B1 Var a: E₊ = ½(√λ₊ − ω_M)                      (M-Zweig-Anteil allein)
       B2 Var a: E₋ = ½(√λ₋ − ω_T)                      (T-Zweig-Anteil allein)
       B3 Var a: E_int + E₊   ("Kondensat auf dem M-Zweig zählt zusätzlich" —
            Setzungs-Lesart: der Kondensat-Freiheitsgrad geht als eigener Posten in
            die Bilanz; die Doppelzählung ist der PREIS der Struktur, dokumentiert)
       B4 Var b: E_M-Zweig = ½(√λ_tracked − ω_M)         (Moden-Tracking: Zuordnung
            je η durch größten Überlapp des Eigenvektors mit e_M; Caveat an den
            Resonanzen η ≈ 0,2406/0,4407 dokumentiert)
       B5 Var b: E_int + E_M-Zweig                      (wie B3)
       B6 Referenz: E_int (Var a und b) — bekannt monoton (k771), nur Kontrolle.
     Kriterium je Bilanz: innere Extremstellen (Lage, Typ); ein AUFBAU-KANDIDAT ist
     eine Bilanz mit innerem MINIMUM; dessen Abstand zu η_target wird berichtet
     (nicht blind — Verträglichkeitsprüfung, keine Blindvorhersage).
  A6 Numerik: Gitter η ∈ [0,01; 2,5] mit 4001 Punkten; E′ zentral differenziert
     (h = Gitterschritt), Extremstellen = Vorzeichenwechsel von E′, Lage per Bisektion
     auf E′ (60 Steps), Typ via Vorzeichen von E″ (Differenz von E′ über der Stelle).
     NaN-Bereiche (instabile Matrizen, k771-Konvention) werden übersprungen und
     berichtet. Var a geschlossen (schnell), Var b über eigsy.
  A7 Look-elsewhere: Teil 1: 4 Fälle; Teil 2: 8 Bilanz-Fälle (B1–B5 × ε) + 2 Referenzen;
     jede gezählt. Grenzen: die Bilanzwahl B3/B5 ist selbst Setzungs-Kandidat (der
     Preis steht im Protokoll, nicht im Ergebnis); Resonanz-Caveat B4; kein Tuning
     (kein Parameter wird an den Zielwert angepasst).
  A8 Nicht blind (η_target und alle Zielwerte bekannt). Buchführung: keine H-Nummer,
     keine Vorhersage berührt; Register v5.12.0 unverändert.

Ausgabe: run/k799_out.txt (vollständig); Konsole nur Zusammenfassung (AGENTS.md).
"""
import sys
from pathlib import Path

import mpmath as mp

mp.mp.dps = 30

HERE = Path(__file__).resolve().parent
OUT = HERE / "run" / "k799_out.txt"
OUT.parent.mkdir(exist_ok=True)

ETA_T = mp.mpf("0.617530")
EPS_LIST = [(mp.mpf(1) / 2, "ε=½"), (mp.mpf(1), "ε=1")]
DOC_REQ = {  # dokumentierte C_req-Werte (k796 V5 / H543): (Variante, eps) -> Wert
    ("a", mp.mpf(1) / 2): mp.mpf("0.0379"),
    ("a", mp.mpf(1)): mp.mpf("0.1814"),
    ("b", mp.mpf(1) / 2): mp.mpf("0.06504"),
    ("b", mp.mpf(1)): mp.mpf("0.33483"),
}
ETA_MIN, ETA_MAX, NGRID = mp.mpf("0.01"), mp.mpf("2.5"), 4000


# ------------------------------------------------------------- Konstruktion (A2)
def w_M(eta):
    return mp.cosh(2 * eta)


def pieces_a(eta, eps):
    """Var a: geschlossene Zweigzerlegung. Rückgabe (E_int, E_plus, E_minus)."""
    wm = w_M(eta)
    a, d, b = wm ** 2, mp.mpf(1), eps
    mean, half = (a + d) / 2, (a - d) / 2
    disc = mp.sqrt(half ** 2 + b ** 2)
    lp, lm = mean + disc, mean - disc
    e_int = (mp.sqrt(lp) + mp.sqrt(lm)) / 2 - (wm + 1) / 2
    return e_int, (mp.sqrt(lp) - wm) / 2, (mp.sqrt(lm) - 1) / 2


def pieces_b(eta, eps):
    """Var b: 3x3 über eigsy; Rückgabe (E_int, E_M-Zweig-Anteil) mit Tracking.
    NACHTRAG k800: instabile Matrizen (kleinster Eigenwert < 0) liefern None —
    k799-Original clippte den negativen Eigenwert auf 0 und erzeugte damit einen
    Rand-Artefakt-Minimumskandidaten bei η ≈ 0,3637 (ε = 1); korrigiert."""
    wm = w_M(eta)
    wv2 = 2 * mp.sinh(2 * eta)
    K = mp.matrix([[wm ** 2, eps, eps],
                   [eps, mp.mpf(1), mp.mpf(0)],
                   [eps, mp.mpf(0), wv2]])
    ev, evec = mp.eigsy(K)
    if min(ev) < 0:
        return None, None                     # instabil (k771-Konvention)
    order = sorted(range(3), key=lambda i: ev[i])
    sqrt_l = [mp.sqrt(ev[i]) for i in order]
    e_int = sum(sqrt_l) / 2 - (wm + 1 + mp.sqrt(wv2)) / 2
    # M-Zweig: groesster |<v, e_M>| ueber alle Eigenvektoren
    best_i, best_ov = None, -mp.mpf(1)
    for j in range(3):
        ov = abs(evec[0, j]) ** 2  # e_M = (1,0,0)
        if ov > best_ov:
            best_ov, best_i = ov, j
    e_m = (sqrt_l[best_i] - wm) / 2
    return e_int, e_m


def sech(eta):
    return 1 / mp.cosh(2 * eta)


def make_f(variant, eps, kind):
    """kind: 'int' | 'plus' (Var a) | 'mbranch' (Var b) | ('gesC', C)."""
    if variant == "a":
        if kind == "int":
            return lambda e: pieces_a(e, eps)[0]
        if kind == "plus":
            return lambda e: pieces_a(e, eps)[1]
        if kind == "minus":
            return lambda e: pieces_a(e, eps)[2]
    else:
        if kind == "int":
            return lambda e: pieces_b(e, eps)[0]
        if kind == "mbranch":
            return lambda e: pieces_b(e, eps)[1]
    if kind[0] == "gesC":
        C = kind[1]
        if variant == "a":
            base = lambda e: pieces_a(e, eps)[0]
        else:
            base = lambda e: pieces_b(e, eps)[0]
        return lambda e: base(e) + C * sech(e)
    raise ValueError(kind)


def d1(f, x, h=mp.mpf("1e-4")):
    r = (f(x + h) - f(x - h)) / (2 * h)
    return r


def d2(f, x, h=mp.mpf("1e-4")):
    return (f(x + h) - 2 * f(x) + f(x - h)) / h ** 2


# ------------------------------------------------------------- Extremstellensuche (A6)
def scan_extrema(f, lo=ETA_MIN, hi=ETA_MAX, n=NGRID):
    """Alle inneren Extremstellen: Vorzeichenwechsel von f', Bisektion, Typ via f''."""
    step = (hi - lo) / n
    xs = [lo + i * step for i in range(n + 1)]
    vals = []
    for x in xs:
        try:
            vals.append(d1(f, x, step / 4))
        except Exception:
            vals.append(mp.nan)
    out = []
    for i in range(len(xs) - 1):
        a, b = vals[i], vals[i + 1]
        if mp.isnan(a) or mp.isnan(b):
            continue
        if a * b < 0:
            x_lo, x_hi, f_lo, f_hi = xs[i], xs[i + 1], a, b
            for _ in range(60):
                mid = (x_lo + x_hi) / 2
                try:
                    fm = d1(f, mid, step / 4)
                except Exception:
                    break
                if fm == 0:
                    x_lo = x_hi = mid
                    break
                if f_lo * fm < 0:
                    x_hi, f_hi = mid, fm
                else:
                    x_lo, f_lo = mid, fm
            x_star = (x_lo + x_hi) / 2
            typ = "min" if d2(f, x_star, mp.mpf("1e-3")) > 0 else "max"
            out.append((x_star, typ))
    return out, vals, step


# ------------------------------------------------------------- Hauptprogramm
def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    L = []
    A = L.append
    A("=" * 78)
    A("k799 — Aufbau der schließenden Struktur (Punkt 117)")
    A("=" * 78)
    A("")

    # ---- V0 Selbsttest
    A("-" * 78)
    A("V0 SELBSTTEST")
    A("-" * 78)
    ok = True
    # (i) eigsy gegen 2x2 geschlossen
    eta_test, eps_test = mp.mpf("0.7"), mp.mpf("0.5")
    e_a, _, _ = pieces_a(eta_test, eps_test)
    wm = w_M(eta_test)
    K2 = mp.matrix([[wm ** 2, eps_test], [eps_test, mp.mpf(1)]])
    ev2 = sorted(mp.eigsy(K2)[0], key=lambda t: t)
    closed = sorted([((wm ** 2 + 1) / 2 + mp.sqrt(((wm ** 2 - 1) / 2) ** 2 + eps_test ** 2)),
                     ((wm ** 2 + 1) / 2 - mp.sqrt(((wm ** 2 - 1) / 2) ** 2 + eps_test ** 2))],
                    key=lambda t: t)
    d = max(abs(ev2[i] - closed[i]) for i in range(2))
    A("  eigsy vs. 2x2 geschlossen: max. Abstand = %s -> %s"
      % (mp.nstr(d, 3), "PASS" if d < mp.mpf("1e-25") else "FAIL"))
    ok &= d < mp.mpf("1e-25")
    # (ii) C_req-Regression
    A("  C_req-Regression (Toleranz 1e-3):")
    C_req = {}
    for variant in ("a", "b"):
        for eps, ename in EPS_LIST:
            f = make_f(variant, eps, "int")
            eip = d1(f, ETA_T)
            denom = 2 * sech(ETA_T) * mp.tanh(2 * ETA_T)
            c = eip / denom
            C_req[(variant, eps)] = c
            doc = DOC_REQ[(variant, eps)]
            dist = abs(c - doc) / doc
            stat = "PASS" if dist < mp.mpf("1e-3") else "FAIL"
            ok &= dist < mp.mpf("1e-3")
            A("    Var %s %s: C_req = %s (dokumentiert %s, rel. Abstand %s) %s"
              % (variant, ename, mp.nstr(c, 6), mp.nstr(doc, 6), mp.nstr(dist, 2), stat))
    A("  V0 gesamt: %s" % ("PASS" if ok else "FAIL — ABBRUCH"))
    A("")
    if not ok:
        OUT.write_text("\n".join(L) + "\n", encoding="utf-8")
        print("V0 FAIL — Ausgabe in %s" % OUT.name)
        return

    # ---- TEIL 1: Gesetztes C
    A("-" * 78)
    A("TEIL 1: Gesetztes C = C_req — Stabilität und Eindeutigkeit (T1a–T1d)")
    A("-" * 78)
    for variant in ("a", "b"):
        for eps, ename in EPS_LIST:
            C = C_req[(variant, eps)]
            f = make_f(variant, eps, ("gesC", C))
            ex, _, _ = scan_extrema(f)
            inner = [e for e in ex if ETA_MIN < e[0] < ETA_MAX]
            at_t = [e for e in inner if abs(e[0] - ETA_T) < mp.mpf("1e-3")]
            A("")
            A("  Var %s %s, C = %s:" % (variant, ename, mp.nstr(C, 6)))
            A("    innere Extremstellen: %d -> %s"
              % (len(inner), ", ".join("%s@%s" % (t, mp.nstr(x, 5)) for x, t in inner[:6])
                 or "keine"))
            if at_t:
                x0, t0 = at_t[0]
                A("    T1a Extremstelle am Ziel: JA (%s)" % t0)
                A("    T1b Typ: %s (E″ = %s) -> H543-schließbar: %s"
                  % (t0, mp.nstr(d2(f, ETA_T, mp.mpf("1e-3")), 4),
                     "JA" if t0 == "min" else "NEIN (Maximum!)"))
                # global?
                step = (ETA_MAX - ETA_MIN) / 400
                fvals = []
                for i in range(401):
                    xx = ETA_MIN + i * step
                    try:
                        fvals.append(f(xx))
                    except Exception:
                        pass
                A("    T1d globales Minimum auf [0,01; 2,5]: %s (f am Ziel = %s, min = %s)"
                  % ("JA" if abs(min(fvals) - f(ETA_T)) < mp.mpf("1e-12") else "NEIN",
                     mp.nstr(f(ETA_T), 6), mp.nstr(min(fvals), 6)))
            else:
                A("    T1a Extremstelle am Ziel: NEIN (Abstand des nächsten: %s)"
                  % (mp.nstr(min((abs(e[0] - ETA_T) for e in inner), default=mp.nan), 4)))
            others = [e for e in inner if abs(e[0] - ETA_T) >= mp.mpf("1e-3")]
            A("    T1c weitere innere Extremstellen: %d%s"
              % (len(others), (": " + ", ".join("%s@%s" % (t, mp.nstr(x, 4))
                                                for x, t in others[:4])) if others else ""))
    A("")

    # ---- TEIL 2: Zweig-Bilanzen
    A("-" * 78)
    A("TEIL 2: Zweig-Bilanzen (vorab-Liste A5, kein Tuning)")
    A("-" * 78)
    bilanzen = [
        ("B1", "a", "plus", "E₊ = ½(√λ₊ − ω_M) allein"),
        ("B2", "a", "minus", "E₋ = ½(√λ₋ − ω_T) allein"),
        ("B3", "a", "intplus", "E_int + E₊ (Kondensat-Zweig zählt zusätzlich)"),
        ("B1b", "b", "mbranch", "E_M-Zweig allein (tracked)"),
        ("B5", "b", "intm", "E_int + E_M-Zweig (Kondensat-Zweig zählt zusätzlich)"),
    ]
    for tag, variant, kind, desc in bilanzen:
        for eps, ename in EPS_LIST:
            if kind == "intplus":
                pa = lambda e: pieces_a(e, eps)
                f = lambda e: pa(e)[0] + pa(e)[1]
            elif kind == "intm":
                pb = lambda e: pieces_b(e, eps)
                f = lambda e: pb(e)[0] + pb(e)[1]
            else:
                f = make_f(variant, eps, kind)
            try:
                ex, _, _ = scan_extrema(f)
            except Exception as exc:
                A("  %s Var %s %s: FEHLER %s" % (tag, variant, ename, exc))
                continue
            inner = [e for e in ex if ETA_MIN < e[0] < ETA_MAX]
            mins = [e for e in inner if e[1] == "min"]
            best = min(mins, key=lambda e: abs(e[0] - ETA_T)) if mins else None
            A("  %s Var %s %s — %s" % (tag, variant, ename, desc))
            A("    innere Extremstellen: %d%s"
              % (len(inner),
                 (": " + ", ".join("%s@%s" % (t, mp.nstr(x, 5)) for x, t in inner[:5]))
                 if inner else " (monoton auf dem Gitter)"))
            if best:
                A("    AUFBAU-KANDIDAT: Minimum bei η = %s (Abstand zum Ziel %s)"
                  % (mp.nstr(best[0], 6), mp.nstr(abs(best[0] - ETA_T), 4)))
    A("")
    A("Look-elsewhere (A7): Teil 1: 4 Fälle; Teil 2: 10 Bilanz-Fälle; jede gezählt.")
    A("Vorab-Protokoll: Skriptkopf A1–A8. Nicht blind. Grenzen: Bilanzwahl B3/B5 ist")
    A("Setzungs-Kandidat (Doppelzählung = Preis); Resonanz-Caveat beim Tracking (B4).")
    OUT.write_text("\n".join(L) + "\n", encoding="utf-8")
    print("Ausgabe: %s (%d Zeilen)" % (OUT.name, len(L)))
    # Konsolen-Zusammenfassung: nur T1b-Urteile und Aufbau-Kandidaten
    for line in L:
        s = line.strip()
        if s.startswith("T1b") or s.startswith("AUFBAU-KANDIDAT"):
            print("  " + s)
    print("V0:", "PASS" if any(l.strip() == "V0 gesamt: PASS" for l in L) else "FAIL")


if __name__ == "__main__":
    main()
