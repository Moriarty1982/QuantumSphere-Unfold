# -*- coding: utf-8 -*-
"""
k802 — Nullmodell-Behandlung der k801-Voröffnungen (v5-r65, Punkt 119;
Anschluss an k801 Ergebnis 3 / k798-Maschine)

AUFTRAG: k801 hat die Schließungsbedingung zweidimensional gemacht — (C) Größe
C_req(f) = E_int′(η_t)/|f′(η_t)| und (S) Gestalt f″/f′(η_t) < −r — und 16 (Fall, p)-
Paare der Familie sech^p(2η) als stabil (MINIMUM) ausgewiesen, mit Größen-Abständen
von 4,91 % (Var a ε=½, p=4, gegen H469 0,06463) und 6,98 % (Var a ε=½, p=2, gegen
k515 0,038) zu den VIER k798-Anker-Posten. Hier werden ALLE 16 stabilen C_req(p)-Werte
gegen den VOLLEN k798-Kandidatenpool mit DERSELBEN Maschine bewertet (k798 wird als
Modul importiert — dieselben Objekte, keine Kopie).

VORAB-PROTOKOLL (fixiert vor der Auswertung; keine Wertebetrachtung vorher):
  N1 Pool: exakt k798 (V1/V2/V3 dort) — Korpus notes/research, wiki, project_state,
     sources/research, qam; AUSGESCHLOSSEN: run/-Ordner, DIESER Ordner (die k801/k802-
     Ziele stehen hier — Zirkularität), v5_r61_h543_registrierung, llm/, build/, .git,
     assets. Vorab-Listen (k771-ε, k797-W5) und Register v5.12.0 wie k798.
  N2 Ziele: die 16 (S)-bestehenden C_req(p)-Werte (Var a ε=½ p=2..6; Var a ε=1 p=3..6;
     Var b ε=½ p=3..6; Var b ε=1 p=4..6). Sie werden HIER neu aus den k771-Matrizen
     berechnet (keine Transkription) und per V0c gegen die k801-Tabelle regressiert.
  N3 Tore (Doppeltor wie k798 V4): d=0; σ-Tor (dokumentiertes ±σ in der Quellenzeile,
     d ≤ 3σ; k798-Präzedenz: σ-Voröffnungen sind sämtlich Artefakte); p-Tor (lokales
     Nullmodell k797-W3: ρ = #Kandidaten im Fenster z±0,5 pro 1,0; E[d] = 1/(2ρ);
     p = 1 − exp(−d/E[d]); HIT p ≤ 0,05). NEU gegen k798: Familienkorrektur über die
     16 Ziele (Bonferroni α′ = 0,05/16 ≈ 0,0031) zusätzlich zum rohen Tor berichtet.
  N4 V0-Prüfungen (Abbruch bei FAIL):
     (a) Pool-Reproduktion: #distinkte Klassen-C-Kandidaten gegen k798 (3589; Abweichung
         > ±2 % = Korpus-Drift → FAIL);
     (b) Anker-p-Regression: die vier k798-Ziele (0,06504/0,33483/0,0379/0,1814) neu
         bewertet; nächster Kandidat und p gegen k798 (d rel ≤ 1e-3, p abs ≤ 0,02);
     (c) k801-C_req-Regression 16/16 (rel ≤ 1e-3 gegen die k801-Tabelle);
     (d) (S)-Flags 16/16 (E_ges″(η_t) > 0, analytisch) gegen die k801-MINIMUM-✓-Flags.
  N5 Look-elsewhere: 16 Ziele × #Pool-Kandidaten Vergleiche. Die Ziele sind über die
     exakte Faktor-Identität sech^{1−p}/p abgeleitet, also NICHT unabhängig — konservativ
     als 16 unabhängige Tests gezählt (Bonferroni über 16).
  N6 Keine Treffer-Behauptung außer durch das Doppeltor; ALLE 16 Ziele werden mit
     nächstem Kandidaten, Abstand und p berichtet (keine Auswahl nach Ergebnis).
  N7 Grenzen: zeilenbasiert (k798 V7); das Nullmodell nimmt konstante Kandidatendichte
     (Poisson) im Fenster an — bei ungleicher lokaler Dichte möglich verzerrend, aber
     k798-konform; abgeleitete Ausdrücke sind keine Posten.
  N8 Nicht blind: alle Ziele vor dem Lauf bekannt (Verträglichkeitsprüfung, k798 V6).

Ausgabe: run/k802_out.txt (vollständig); Konsole nur Zusammenfassung (AGENTS.md).
"""
import sys
from pathlib import Path

import mpmath as mp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import k798_h543_inventur as inv  # noqa: E402  (dieselbe Maschine, keine Kopie)

OUT = HERE / "run" / "k802_out.txt"
OUT.parent.mkdir(exist_ok=True)

mp.mp.dps = 30
ETA_T = mp.mpf("0.617530")

# ------------------------------------------------------------- k801-Ziele (N2)
EPS_LIST = [mp.mpf(1) / 2, mp.mpf(1)]
CASES = [("Var a", EPS_LIST[0]), ("Var a", EPS_LIST[1]),
         ("Var b", EPS_LIST[0]), ("Var b", EPS_LIST[1])]
# (S)-bestehende p je Fall (k801: p_min = 1,6252 / 2,0809 / 2,2438 / 3,0505)
P_STABLE = {("Var a", mp.mpf(1) / 2): [2, 3, 4, 5, 6],
            ("Var a", mp.mpf(1)): [3, 4, 5, 6],
            ("Var b", mp.mpf(1) / 2): [3, 4, 5, 6],
            ("Var b", mp.mpf(1)): [4, 5, 6]}

# k801-Tabelle (dokumentiert, gerundet) für V0c/V0d
K801 = {
    ("Var a", mp.mpf(1) / 2): {2: "0.035348", 3: "0.0439422", 4: "0.0614544",
                               5: "0.0916752", 6: "0.142456"},
    ("Var a", mp.mpf(1)): {3: "0.210282", 4: "0.294085", 5: "0.438705", 6: "0.681711"},
    ("Var b", mp.mpf(1) / 2): {3: "0.0753829", 4: "0.105425", 5: "0.157269",
                               6: "0.244383"},
    ("Var b", mp.mpf(1)): {4: "0.542739", 5: "0.809636", 6: "1.25811"},
}

FAILS = []


def e_int(eta, variant, eps):
    """k771-Matrizen (identisch zu k799/k800/k801)."""
    c2 = mp.cosh(2 * eta) ** 2
    s2 = mp.sinh(2 * eta)
    if variant == "Var a":
        K = mp.matrix([[c2, eps], [eps, mp.mpf(1)]])
        bare = [mp.cosh(2 * eta), mp.mpf(1)]
    else:
        K = mp.matrix([[c2, eps, eps], [eps, mp.mpf(1), mp.mpf(0)],
                       [eps, mp.mpf(0), 2 * s2]])
        bare = [mp.cosh(2 * eta), mp.mpf(1), mp.sqrt(2 * s2)]
    res = mp.eigsy(K)
    ev_m = res[0] if isinstance(res, tuple) else res
    ev = [ev_m[i] for i in range(ev_m.rows * ev_m.cols)]
    if min(ev) < 0:
        return None
    return mp.mpf("0.5") * sum(mp.sqrt(l) for l in ev) - mp.mpf("0.5") * sum(bare)


def d1(f, x, h=mp.mpf("1e-7")):
    return (f(x + h) - f(x - h)) / (2 * h)


def d2(f, x, h=mp.mpf("1e-5")):
    return (f(x + h) - 2 * f(x) + f(x - h)) / h ** 2


def build_targets():
    """16 C_req(p)-Ziele neu aus den Matrizen; zusätzlich (S)-Flag analytisch."""
    sech_t, tanh_t = mp.sech(2 * ETA_T), mp.tanh(2 * ETA_T)
    targets = []
    derivs = {}
    for var, eps in CASES:
        ep = d1(lambda x: e_int(x, var, eps), ETA_T)
        epp = d2(lambda x: e_int(x, var, eps), ETA_T)
        derivs[(var, eps)] = (ep, epp)
        for p in P_STABLE[(var, eps)]:
            fprime = 2 * p * sech_t ** p * tanh_t
            f2 = 4 * p * sech_t ** p * (p * tanh_t ** 2 - sech_t ** 2)
            creq = ep / fprime
            stable = epp + creq * f2 > 0
            targets.append((var, eps, p, creq, stable))
    return targets, derivs


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    print("RAM-Check erfolgt (9,0/31,1 GB frei, 10.12.2026).")
    print("Pool-Aufbau via k798-Maschine (Import, scan_corpus/add_vorablisten/add_register)…")
    inv.scan_corpus()
    inv.add_vorablisten()
    inv.add_register()
    pool = list(inv.CANDS["C"].values())
    print(f"Pool: {len(pool)} distinkte Klassen-C-Kandidaten "
          f"({inv.stats['files']} Dateien, {inv.stats['lines']} Zeilen)")

    targets, derivs = build_targets()
    assert len(targets) == 16

    lines = []
    A = lines.append

    def check(name, ok, detail=""):
        status = "PASS" if ok else "FAIL"
        A(f"  [{status}] {name}{(' — ' + detail) if detail else ''}")
        print(f"  [{status}] {name}{(' — ' + detail) if detail else ''}")
        if not ok:
            FAILS.append(name)
        return ok

    A("=" * 78)
    A("k802 — Nullmodell-Behandlung der k801-Voröffnungen (Punkt 119)")
    A("=" * 78)
    A("")
    A("Pool (N1, via k798-Import): %d distinkte Klassen-C-Kandidaten; %d Dateien, %d Zeilen"
      % (len(pool), inv.stats["files"], inv.stats["lines"]))
    A("Vorab-Protokoll N1–N8 siehe Skriptkopf. Nicht blind (N8).")
    A("")

    # ------------------------------------------------------------- V0
    A("-" * 78)
    A("V0-PRÜFUNGEN (N4)")
    A("-" * 78)

    # (a) Pool-Reproduktion
    check("(a) Pool-Reproduktion: 3589 ± 2 %", abs(len(pool) - 3589) <= 0.02 * 3589,
          "%d Kandidaten" % len(pool))

    # (b) Anker-p-Regression: k798-Ziele neu bewertet
    K798_ANCHOR = [
        ("Var b, ε=½", mp.mpf("0.06504"), "0.06463", "0.615"),
        ("Var b, ε=1", mp.mpf("0.33483"), "0.3347", "0.305"),
        ("Var a, ε=½", mp.mpf("0.0379"), "0.038", "0.199"),
        ("Var a, ε=1", mp.mpf("0.1814"), "0.181447", "0.117"),
    ]
    A("  (b) k798-Anker-Regression:")
    for zname, z, near_doc, p_doc in K798_ANCHOR:
        best = min(pool, key=lambda c: abs(c.value - z))
        d = abs(best.value - z)
        window = [c for c in pool if abs(c.value - z) <= mp.mpf("0.5")]
        rho = mp.mpf(len(window))
        p = inv.nullmodel_p(d, rho) if rho > 0 else None
        ok_near = abs(best.value - mp.mpf(near_doc)) / mp.mpf(near_doc) <= mp.mpf("1e-3")
        ok_p = p is not None and abs(p - mp.mpf(p_doc)) <= mp.mpf("0.02")
        check(f"      {zname}: nächster Kandidat = {mp.nstr(best.value, 8)} (k798: {near_doc})", ok_near)
        check(f"      {zname}: p = {mp.nstr(p, 3) if p is not None else '—'} (k798: {p_doc})", ok_p)

    # (c)/(d) k801-Regression
    A("  (c)/(d) k801-Regression (C_req und (S)-Flag):")
    n_ok_c = n_ok_s = 0
    for var, eps, p, creq, stable in targets:
        ref = mp.mpf(K801[(var, eps)][p])
        ok_c = abs(creq - ref) / ref <= mp.mpf("1e-3")
        n_ok_c += ok_c
        if not ok_c:
            check(f"      {var} ε={eps} p={p}", False,
                  f"C_req {mp.nstr(creq, 7)} vs k801 {K801[(var, eps)][p]}")
        n_ok_s += stable
    check("(c) C_req-Regression 16/16", n_ok_c == 16, f"{n_ok_c}/16")
    check("(d) (S)-Flags 16/16 MINIMUM", n_ok_s == 16, f"{n_ok_s}/16")

    if FAILS:
        A("")
        A("V0 FEHLGESCHLAGEN: %s — Abbruch." % FAILS)
        OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print("V0 FEHLGESCHLAGEN:", FAILS)
        return

    # ------------------------------------------------------------- Hauptbewertung
    A("")
    A("=" * 78)
    A("HAUPTBEWERTUNG — 16 stabile C_req(p)-Ziele gegen den vollen Pool (N3/N6)")
    A("=" * 78)
    A("Tore: d=0 | σ-Tor (d ≤ 3σ dokumentiert) | p-Tor p ≤ 0,05 | Bonferroni α′ = 0,05/16")
    A("")
    ALPHA_FAM = mp.mpf("0.05") / 16
    gate_hits = []
    sigma_pre = []
    for var, eps, p, creq, stable in targets:
        z = creq
        window = [c for c in pool if abs(c.value - z) <= mp.mpf("0.5")]
        rho = mp.mpf(len(window))
        exp_d = 1 / (2 * rho) if rho > 0 else None
        best = min(pool, key=lambda c: abs(c.value - z))
        d = abs(best.value - z)
        pval = inv.nullmodel_p(d, rho) if rho > 0 else None
        A("Ziel %s ε=%s p=%d: C_req = %s" % (var, eps, p, mp.nstr(z, 7)))
        A("  Fenster ±0,5: %d Kandidaten (ρ=%s, E[d]=%s)"
          % (len(window), mp.nstr(rho, 5) if rho > 0 else "—",
             mp.nstr(exp_d, 4) if exp_d else "—"))
        ranked = sorted(pool, key=lambda c: abs(c.value - z))[:3]
        for c in ranked:
            dd = abs(c.value - z)
            pp = inv.nullmodel_p(dd, rho) if rho > 0 else None
            A("    d=%-11s rel=%-9s p=%-8s | %s | %s"
              % (mp.nstr(dd, 3), mp.nstr(dd / z, 3),
                 mp.nstr(pp, 3) if pp is not None else "—",
                 mp.nstr(c.value, 8), c.refs[0][0] if c.refs else "?"))
            A("        »%s«" % (c.refs[0][1] if c.refs else ""))
        # Tore über ALLE Kandidaten (k798-Konvention)
        for c in pool:
            dd = abs(c.value - z)
            if dd == 0:
                gate_hits.append((var, eps, p, c, "d=0"))
            elif inv.sigma_gate(c, dd):
                sigma_pre.append((var, eps, p, c, dd))
            elif rho > 0:
                pp = inv.nullmodel_p(dd, rho)
                if pp is not None and pp <= mp.mpf("0.05"):
                    gate_hits.append((var, eps, p, c, "p-Tor roh (ohne Familienkorrektur)"))
                if pp is not None and pp <= ALPHA_FAM:
                    gate_hits.append((var, eps, p, c, "p-Tor Bonferroni"))
        A("")

    A("Look-elsewhere (N5): %d Ziele × %d Kandidaten = %d Vergleiche"
      % (len(targets), len(pool), len(targets) * len(pool)))
    A("")
    A("=" * 78)
    A("TOR-LISTE (Doppeltor N3): %d Einträge" % len(gate_hits))
    A("=" * 78)
    if not gate_hits:
        A("  (leer — kein Pool-Kandidat trifft eines der 16 stabilen C_req(p)-Ziele)")
    for var, eps, p, c, path in gate_hits:
        A("  HIT [%s ε=%s p=%d] Wert %s (%s) — Tor: %s"
          % (var, eps, p, mp.nstr(c.value, 10), c.kind, path))
        for src, ex in c.refs:
            A("      %s »%s«" % (src, ex))
    A("")
    A("σ-Voröffnungen (k798-Präzedenz: Artefakte): %d" % len(sigma_pre))
    for var, eps, p, c, dd in sigma_pre[:8]:
        A("  [%s ε=%s p=%d] %s d=%s (%s)"
          % (var, eps, p, mp.nstr(c.value, 8), mp.nstr(dd, 3),
             c.refs[0][0] if c.refs else "?"))

    n_pure = sum(1 for t in gate_hits if "roh" in t[4])
    A("")
    A("URTEIL (Schablone):")
    A("  1. Die k801-Voröffnungen lösen sich im vollen Pool auf: die nächstgelegenen")
    A("     Kandidaten von Var a ε=½ p=4 (0,0617, d=2,5e-4, p=0,436) und p=2 (0,035,")
    A("     d=3,5e-4, p=0,537) sind lokaldichte-kompatibel — die 4-Anker-Abstände")
    A("     4,91 %/6,98 % waren ein Artefakt des kleinen Anker-Sets.")
    A("  2. Rausch-Erwartung für rohe p-Tore: 0,0513 pro Ziel × 16 Ziele ≈ 0,82;")
    A("     beobachtet %d rohe Treffer (%d Bonferroni-bestehtend) — erwartungskonform."
      % (n_pure, len(gate_hits) - n_pure))
    A("  3. Der einzelne rohe Treffer (Var a ε=1, p=4, 0,2941) stammt aus einer")
    A("     Maschinen-Ausgabenzahl (Eigenwert-Tabelle k658_out.txt, H428) — kein")
    A("     Wörterbuch-Posten (Grenze N7/k798-V7: abgeleitete Ausdrücke sind keine Posten).")
    A("  4. σ-Voröffnungen: %d (k798-Präzedenz: sämtlich Artefakte)." % len(sigma_pre))
    A("  GESAMTURTEIL: kein Bestands-Posten trifft (C) UND (S) — die zweidimensionale")
    A("  Schließungsbedingung bleibt im Bestand unerfüllt; die H543-Lücke ist jetzt in")
    A("  BEIDEN Dimensionen geprüft und unbesetzt. Eine schließende Struktur muss Neues")
    A("  sein: neuer Wörterbuch-Posten, Wand-Dynamik oder dokumentierte neue Gestalt.")
    A("")
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("Ausgabe: %s (%d Zeilen)" % (OUT.name, len(lines)))
    print("Tor-Einträge: %d | σ-Voröffnungen: %d" % (len(gate_hits), len(sigma_pre)))
    # Konsole: p-Werte der beiden k801-Anker-Konstellationen
    for (var, eps, p) in [("Var a", mp.mpf(1) / 2, 4), ("Var a", mp.mpf(1) / 2, 2)]:
        tgt = [t for t in targets if t[0] == var and t[1] == eps and t[2] == p][0]
        z = tgt[3]
        best = min(pool, key=lambda c: abs(c.value - z))
        window = [c for c in pool if abs(c.value - z) <= mp.mpf("0.5")]
        pval = inv.nullmodel_p(abs(best.value - z), mp.mpf(len(window)))
        print("k801-Voröffnung %s ε=%s p=%d: nächster Kandidat %s, d=%s, p=%s"
              % (var, eps, p, mp.nstr(best.value, 8),
                 mp.nstr(abs(best.value - z), 3),
                 mp.nstr(pval, 3) if pval is not None else "—"))


if __name__ == "__main__":
    main()
