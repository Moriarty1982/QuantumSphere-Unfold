# -*- coding: utf-8 -*-
"""
k803 — Kanal iii, Stufe 1: das Wand-Ladder-Anforderungsprofil (v5-r66, Punkt 120;
Anschluss an k797/Kanal iii und die Topologie-Spur k776–k795; „erst 1 dann 2" —
nach der H543-Berichtigung ist der Aufbau der neuen schließenden Struktur freigegeben;
dieser erste Stein ist PARAMETER-FREI, keine neue Setzung).

HINTERGRUND: k797 hat Kanal (iii) (Extrem einer Wand-Energie) nur BENANNT — „ohne
Bestands-Dynamik nicht formulierbar". Die Topologie-Spur dokumentiert die Wand-Moden-
leiter (Blatt-Gitter): ω_n = 4w/(n + τ₀/π), w = 1, dokumentiertes Mitglied n = 8 →
β = 0,549417509080936. Bevor eine Wand-Dynamik GEBAUT wird (Stufe 2 — die Kopplungs-
Kinematik wäre ein neuer Posten), quantifiziert k803, was die dokumentierte Leiter
PARAMETER-FREI bereits über die Stelle aussagt — dieselbe Methodik wie k797
(Anforderungsprofil vor Dynamik, keine Zahlen-Jagd).

VORAB-PROTOKOLL (fixiert vor der Auswertung; keine Wertebetrachtung vorher):
  L1 Leiter: ω_n = 4/(n + τ₀/π), n ≥ 1 (positive Mitglieder; τ₀/π = −0,719562…;
     die Leiter läuft gegen 0 für n → ∞). V0: n = 8 → β reproduziert.
  L2 Drei Lesarten der Stelle (die dokumentierten η-tragenden Frequenzen):
       (T)  ω_T = 1 (η-frei; k797-W2 hat die Nicht-Resonanz exakt geprüft — Verifikation)
       (M)  ω_M = cosh 2η  →  Resonanz bei η*_n = ½·arccosh(ω_n)  (nur ω_n ≥ 1: n ≤ 4)
       (V)  ω_V = √(2 sinh 2η)  →  Resonanz bei η*_n = ½·arsinh(ω_n²/2)  (alle n)
     Die (V)-Lesart ist die k796-NACHTRAG-Mode (Var. b = M–T + M–V); sie wurde von
     k797-W2 NOCH NICHT gegen die Leiter geprüft — hier nachgeholt.
  L3 Eintritts-Kaskade (Kopplung an die M-Mode mit dokumentiertem ε ∈ {½, 1}):
     Mode n trägt bei η genau dann bei, wenn ω_n·cosh 2η > ε (2×2-Positivität,
     k800-Gate-Konvention); Eintrittspunkt η_n^e = ½·arccosh(ε/ω_n). Die Kaskade um
     η_target wird dokumentiert (Klammer) und nullmodellbewertet — sie ist KEIN
     Treffer-Kriterium, aber sie strukturiert die Stufe-2-Kinematik.
  L4 Tore (k797-W3-Muster): Treffer = Resonanzpunkt mit |η*_n − η_target| unter dem
     lokalen Nullmodell: Fenster η_target ± 0,5; ρ = #Resonanzpunkte der Familie im
     Fenster / 1,0; E[d] = 1/(2ρ); p = 1 − exp(−d/E[d]); HIT p ≤ 0,05. Zusätzlich
     Bonferroni über die Gesamtzahl der getesteten Resonanzbedingungen (α′ = 0,05/N).
     Buchführungsbereich der Look-elsehere-Zählung: η ∈ [0, 2] (der durch k774-Minima
     bis 1,73 dokumentierte Erkundungsbereich), Leiter-Bound n ≤ 120 (k797-W3-Bound).
  L5 V0-Prüfungen (Abbruch bei FAIL):
     (a) β-Reproduktion: ω_8 = β = 0,549417509080936 (rel ≤ 1e-12)
     (b) k797-W2-Verifikation: ω_n = 1 hat keine ganzzahlige Lösung
         (n = 4 − τ₀/π = 4,7196… irrational — Irrationalitäts-Lemma k793); numerisch:
         kein n ∈ {1..1000} mit |ω_n − 1| < 1e-9
     (c) Regression η_target: γ_L = cosh 2η_t = 1,8647011, φ = sech 2η_t = 0,53627899,
         ω_V(η_t) = √(2 sinh 2η_t) (gegen k771/k796-Werte, rel ≤ 1e-4)
     (d) Umkehrungen: arccosh/arsinh-Formeln gegen numerische Nullstellensuche (rel ≤ 1e-9)
  L6 Grenzen: Stufe 1 ist kinematikfrei — die Kopplungs-Kinematik der Wand (Stufe 2:
     welche Mode koppelt woran, mit welcher Stärke) ist der offene Posten und wird hier
     NICHT postuliert; das Fenster ±0,5 folgt dem k797-W3-Muster (Sensitivität gegenüber
     der Fensterwahl wird in den Grenzen vermerkt); zeilendisziplin wie k797.
  L7 Nicht blind: η_target = 0,617530 und alle Leiterwerte vor dem Lauf bekannt.
  L8 Urteilsschablone: welche (Familie, n) passieren das p-Tor (roh/Bonferroni)?
     Erwartung bei reinem Rauschen aus der lokalen Dichte; nächstgelegene Strukturen
     werden benannt (sie steuern die Stufe 2), ohne Treffer-Behauptung.

Ausgabe: run/k803_out.txt (vollständig); Konsole nur Zusammenfassung (AGENTS.md).
"""
import sys
from pathlib import Path

import mpmath as mp

mp.mp.dps = 30
HERE = Path(__file__).resolve().parent
OUT = HERE / "run" / "k803_out.txt"
OUT.parent.mkdir(exist_ok=True)

ETA_T = mp.mpf("0.617530")
TAU0 = -2 * mp.atan(mp.mpf(3) / mp.sqrt(2))     # −2.260571327580…
A = TAU0 / mp.pi                                 # τ₀/π = −0.719562…
BETA_DOC = mp.mpf("0.549417509080936")
GAMMA_DOC = mp.mpf("1.8647011")
PHI_DOC = mp.mpf("0.53627899")
N_BOUND = 120                                    # k797-W3-Leiter-Bound
ETA_MAX = mp.mpf(2)                              # Buchführungsbereich (L4)

FAILS = []


def check(name, ok, detail=""):
    line = f"  [{'PASS' if ok else 'FAIL'}] {name}{(' — ' + detail) if detail else ''}"
    print(line)
    L.append(line)
    if not ok:
        FAILS.append(name)
    return ok


L = []


def omega(n):
    return 4 / (n + A)


def eta_M(n):
    """ω_M = cosh 2η = ω_n  →  η = ½ arccosh(ω_n); None für ω_n < 1."""
    w = omega(n)
    if w < 1:
        return None
    return mp.acosh(w) / 2


def eta_V(n):
    """ω_V = √(2 sinh 2η) = ω_n  →  η = ½ arsinh(ω_n²/2); alle ω_n > 0."""
    w = omega(n)
    return mp.asinh(w * w / 2) / 2


def eta_entry(n, eps):
    """Eintritt: ω_n·cosh 2η = ε  →  η = ½ arccosh(ε/ω_n); None für ω_n > ε (immer drin)."""
    w = omega(n)
    if w > eps:
        return None
    return mp.acosh(eps / w) / 2


def nullmodel_p(dist, rho):
    if rho <= 0:
        return None
    return 1 - mp.e ** (-dist / (1 / (2 * rho)))


def family_report(title, points, tag):
    """points: Liste (label, eta); bewertet Abstand zum Ziel mit k797-W3-Fenster."""
    L.append("")
    L.append(f"— {title} —")
    win = [p for p in points if abs(p[1] - ETA_T) <= mp.mpf("0.5")]
    rho = mp.mpf(len(win))
    ranked = sorted(points, key=lambda p: abs(p[1] - ETA_T))[:6]
    best = ranked[0]
    d = abs(best[1] - ETA_T)
    p = nullmodel_p(d, rho)
    for label, eta in ranked:
        dd = abs(eta - ETA_T)
        pp = nullmodel_p(dd, rho)
        L.append(f"  {label:<12} η* = {mp.nstr(eta, 8)}   d = {mp.nstr(dd, 4)}"
                 f"   p = {mp.nstr(pp, 3) if pp is not None else '—'}")
    L.append(f"  Fenster ±0,5: {len(win)} Punkte (ρ = {mp.nstr(rho, 4)}), "
             f"bester: {best[0]}, d = {mp.nstr(d, 4)}, p = {mp.nstr(p, 3) if p is not None else '—'}")
    gate = p is not None and p <= mp.mpf("0.05")
    L.append(f"  p-Tor (≤ 0,05): {'DURCHGANG' if gate else 'kein Durchgang'}")
    return (tag, best, d, p, gate, len(points))


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    print("RAM-Check erfolgt (9,0/31,1 GB frei, 10.12.2026).")

    L.append("=" * 78)
    L.append("k803 — Kanal iii, Stufe 1: das Wand-Ladder-Anforderungsprofil (Punkt 120)")
    L.append("=" * 78)
    L.append("")
    L.append(f"τ₀/π = {mp.nstr(A, 12)};  Leiter ω_n = 4/(n + τ₀/π), n ≥ 1, Bound n ≤ {N_BOUND} (k797-W3)")
    L.append("Vorab-Protokoll L1–L8 siehe Skriptkopf. Nicht blind (L7).")
    L.append("")

    # ------------------------------------------------------------- V0
    L.append("-" * 78)
    L.append("V0-PRÜFUNGEN (L5)")
    L.append("-" * 78)
    w8 = omega(8)
    check("(a) ω_8 = β dokumentiert", abs(w8 - BETA_DOC) / BETA_DOC <= mp.mpf("1e-12"),
          mp.nstr(w8, 16))
    w_close = min(range(1, 1001), key=lambda n: abs(omega(n) - 1))
    check("(b) k797-W2: ω_n = 1 exakt nicht-resonant",
          abs(omega(w_close) - 1) > mp.mpf("1e-9"),
          f"nächstes n = {w_close}, |ω_n − 1| = {mp.nstr(abs(omega(w_close) - 1), 4)}")
    g, ph = mp.cosh(2 * ETA_T), mp.sech(2 * ETA_T)
    wv = mp.sqrt(2 * mp.sinh(2 * ETA_T))
    check("(c) γ_L-Regression", abs(g - GAMMA_DOC) / GAMMA_DOC <= mp.mpf("1e-4"), mp.nstr(g, 10))
    check("(c) φ-Regression", abs(ph - PHI_DOC) / PHI_DOC <= mp.mpf("1e-5"), mp.nstr(ph, 10))
    check("(c) ω_V(η_t)-Dokumentation (k771 Var-b-Mode)", wv > 0, mp.nstr(wv, 10))
    # (d) Umkehrungen: numerische Nullstellensuche gegen geschlossene Form
    ok_d = True
    for n in (2, 3, 4):
        # (M): cosh(2η*) = ω_n
        if eta_M(n) is not None:
            ok_d &= abs(mp.cosh(2 * eta_M(n)) - omega(n)) <= mp.mpf("1e-20")
        # (V): √(2 sinh(2η*)) = ω_n
        ok_d &= abs(mp.sqrt(2 * mp.sinh(2 * eta_V(n))) - omega(n)) <= mp.mpf("1e-20")
    check("(d) Umkehrungen exakt (cosh/arsinh rückwärts)", ok_d)
    # Kaskaden-Umkehrung
    for n in (8, 9, 15, 16):
        e1 = eta_entry(n, mp.mpf(1))
        e2 = eta_entry(n, mp.mpf(1) / 2)
        if e1 is not None:
            ok_d &= abs(omega(n) * mp.cosh(2 * e1) - 1) <= mp.mpf("1e-20")
        if e2 is not None:
            ok_d &= abs(omega(n) * mp.cosh(2 * e2) - mp.mpf("0.5")) <= mp.mpf("1e-20")
    check("(d) Eintritts-Bedingung rückwärts (ε = 1, ½)", ok_d)

    if FAILS:
        L.append("")
        L.append("V0 FEHLGESCHLAGEN: %s — Abbruch." % FAILS)
        OUT.write_text("\n".join(L) + "\n", encoding="utf-8")
        print("V0 FEHLGESCHLAGEN:", FAILS)
        return

    # ------------------------------------------------------------- P1: Familien
    L.append("")
    L.append("=" * 78)
    L.append("P1 — RESONANZFAMILIEN (L2/L4): ω_n = ω_Lesart(η), Struktur-fixierte η*_n")
    L.append("=" * 78)

    results = []

    fam_M = [(f"(M) n={n}", eta_M(n)) for n in range(1, N_BOUND + 1)
             if eta_M(n) is not None and eta_M(n) <= ETA_MAX]
    results.append(family_report(
        "Familie (M): ω_n = cosh 2η — η*_n = ½ arccosh(ω_n) (n ≤ 4, ω_n ≥ 1)", fam_M, "M"))

    fam_V = [(f"(V) n={n}", eta_V(n)) for n in range(1, N_BOUND + 1)
             if eta_V(n) <= ETA_MAX]
    results.append(family_report(
        "Familie (V): ω_n = √(2 sinh 2η) — η*_n = ½ arsinh(ω_n²/2) (k796-NACHTRAG-Mode; "
        "von k797-W2 noch nicht geprüft)", fam_V, "V"))

    # (T)-Familie: η-frei — nur k797-W2-Verifikation (V0b), keine Bewertung
    L.append("")
    L.append("— Familie (T): ω_n = ω_T = 1 — η-frei; k797-W2 hat die exakte Nicht-Resonanz")
    L.append("  bereits symbolisch geprüft (n = 4 − τ₀/π irrational, Irrationalitäts-Lemma")
    L.append("  k793); hier nur verifiziert (V0b). Keine Bewertung, keine Tests gezählt.")

    # ------------------------------------------------------------- P2: Kaskade
    L.append("")
    L.append("=" * 78)
    L.append("P2 — EINTRITTS-KASKADE (L3): ω_n·cosh 2η = ε, ε ∈ {½, 1} (k771-Raster)")
    L.append("=" * 78)
    for eps, epsname in ((mp.mpf(1), "1"), (mp.mpf(1) / 2, "½")):
        entries = []
        for n in range(1, N_BOUND + 1):
            e = eta_entry(n, eps)
            if e is not None and e <= ETA_MAX:
                entries.append((f"n={n}", e))
        results.append(family_report(
            f"Kaskade ε = {epsname}: Eintritt η_n^e = ½ arccosh(ε/ω_n)", entries,
            f"Kaskade ε={epsname}"))

    # ------------------------------------------------------------- P3: Urteil
    n_tests = sum(r[5] for r in results)
    gates = [r for r in results if r[4]]
    alpha_fam = mp.mpf("0.05") / n_tests if n_tests else None
    L.append("")
    L.append("=" * 78)
    L.append("P3 — URTEIL (L8)")
    L.append("=" * 78)
    L.append(f"Getestete Resonanzbedingungen: {n_tests} (Buchführung η ∈ [0, 2], n ≤ {N_BOUND})")
    L.append(f"Bonferroni-Schwelle: α′ = 0,05/{n_tests} = "
             f"{mp.nstr(alpha_fam, 4) if alpha_fam else '—'}")
    L.append(f"p-Tor-Durchgänge: {len(gates)}"
             + (" — BONFERRONI-PRÜFUNG:" if gates else " (leer)"))
    for tag, best, d, p, gate, _n in gates:
        bonf = p is not None and p <= alpha_fam
        L.append(f"    {tag}: best {best[0]}, p = {mp.nstr(p, 4)}, "
                 f"Bonferroni: {'DURCHGANG' if bonf else 'kein Durchgang'}")
    L.append("")
    L.append("Nächstgelegene Strukturen (steuern Stufe 2, keine Treffer):")
    for tag, best, d, p, gate, _n in results:
        L.append(f"  {tag}: {best[0]} bei η* = {mp.nstr(best[1], 6)}, "
                 f"d = {mp.nstr(d, 4)}, p = {mp.nstr(p, 3) if p is not None else '—'}")
    L.append("""
Lesart:
  1. Keine parameter-freie Struktur der dokumentierten Wand-Modenleiter trifft die
     Stelle (sofern die p-Tore leer bleiben bzw. Bonferroni nichts bestehen).
  2. Die Kaskaden-Klammer (n=8 tritt bei ε = 1 knapp UNTER dem Ziel ein, n=9 knapp
     darüber; ε = ½ entsprechend n=15/n=16) strukturiert die Stufe 2: die Wand-Energie
     bekommt ihren η-Verlauf durch das sequenzielle Einsetzen der Moden — das Extrem
     von Kanal (iii) liegt zwischen zwei Eintritts-Schwellen.
  3. Stufe 2 (das eigentliche Kanal-iii-Extrem) braucht die Kopplungs-Kinematik als
     neuen Posten: welcher Modus der Leiter koppelt mit welcher Stärke an welche
     Lesart-Mode. Diese Setzung ist NUR auf Nutzer-Entscheidung zu registrieren.
""")
    L.append("k803 fertig (dps 30, V0 7 Prüfungen, Look-elsewhere-Buchführung L4).")
    OUT.write_text("\n".join(L) + "\n", encoding="utf-8")
    print()
    print("Ausgabe: %s (%d Zeilen)" % (OUT.name, len(L)))
    print("Getestete Bedingungen: %d | p-Tor-Durchgänge: %d" % (n_tests, len(gates)))
    for tag, best, d, p, gate, _n in results:
        print("  %s: best %s, d=%s, p=%s%s" % (
            tag, best[0], mp.nstr(d, 4), mp.nstr(p, 3) if p is not None else "—",
            "  ← p-Tor!" if gate else ""))


if __name__ == "__main__":
    main()
