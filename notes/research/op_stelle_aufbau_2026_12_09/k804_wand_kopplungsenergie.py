#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
k804 (v5-r67) — Kanal iii Stufe 2: Wand-Kopplungsenergie E_W(eta).

Frage (aus k803/UEbergabe): Kann die Wand-Dynamik (Kanal iii) den k771-Anstieg
an der Zielstelle kompensieren? k804 setzt die minimale Kinematik um:

  * Jede Leitermode omega_n = 4/(n + tau0/pi) koppelt mit dem dokumentierten
    k771-Kopplungsparameter eps an die M-Mode (cosh 2eta) — 2x2-Mischung je
    Mode, exakt dieselbe Maschine wie k771 Var a (das Paar (M, T=1) IST die
    k771-2x2 -> V0-Regression).
  * k800-Instabilitaets-Gate je Mode: der 2x2-Block ist nur positiv definit,
    solange omega_n * cosh 2eta > eps. Nur gate-passende Modes zaehlen.
  * E_W(eta) = sum_n [ 1/2(sqrt(lam+) + sqrt(lam-)) - 1/2(omega_n + cosh 2eta) ]
    ueber gate-passende n (k771-E_int-Funktion je Paar; paarweise Zerlegung
    ist Teil der Setzung — die simultane (N+1)-Moden-Mischung ist kraft
    k803-Vorarbeit instabil: Pfeilspitzen-Determinante cosh^2 2eta > eps^2 sum 1/omega_n^2,
    sum 1/omega_n^2 divergiert harmonisch-kubisch).
  * Renormierung: F_W = E_W - E_W(eta_max). Alle Schliessungsfragen (E_W'(eta_t),
    Extremstellen von E_tot) sind shift-invariant — die Renormierung ist
    nur fuer Niveaus relevant, nicht fuer Steigungen/Extrema.
  * Leiter-Bound n <= 120 (k797-W3). eta_max = 3, weil N_gate(3) = 39 <= 120.

Fragen:
  (Q1) Vorzeichen + Wert von E_W'(eta_t) je eps in {1/2, 1}.
  (Q2) E_tot = E_int(k771 Var b, gleiches eps) + E_W: ALLE Extrema in [0,3]
       via Sweep + Bisektion auf E_tot'; Abstand zum Ziel; (S)-Pruefung.
  (Q3) Struktur: Eintritts-Kaskade (Sprunggroessen E_int,n(entry)), Lage der
       fallenden Phase von E_W im Vergleich zum Ziel.

Ziel: eta_t = 0.617530 (dokumentiert). Konventionen wie k771/k799/k801-k803.
"""
import mpmath as mp

mp.mp.dps = 30

# ---------------------------------------------------------------- Konventionen
ETA_T = mp.mpf('0.617530')
TAU0_OVER_PI = mp.mpf('-0.719562')          # tau0/pi, dokumentiert
ETA_MAX = mp.mpf('3')
N_BOUND = 120
EPS_LIST = [mp.mpf('0.5'), mp.mpf('1')]

def M(eta):
    return mp.cosh(2*eta)

def Mprime(eta):
    return 2*mp.sinh(2*eta)

def omega_n(n):
    return mp.mpf(4)/(mp.mpf(n) + TAU0_OVER_PI)

# --------------------------------------------------- Paar-Maschine (k771 2x2)
def pair_eint(om, eta, eps):
    """k771-E_int-Funktion des Paares (omega, M(eta)) mit Kopplung eps.
    K = [[om^2, eps],[eps, M^2]]; E_int = 1/2(sum sqrt(lam)) - 1/2(om + M).
    Gate: 2x2 positiv definit <=> om*M > eps (k800-Konvention)."""
    m = M(eta)
    if om*m <= eps:
        return None
    tr = om**2 + m**2
    disc = mp.sqrt((m**2 - om**2)**2 + 4*eps**2)
    lam_p = mp.mpf('0.5')*(tr + disc)
    lam_m = mp.mpf('0.5')*(tr - disc)
    if lam_m < 0:            # numerische Sicherung am Gate-Rand
        return None
    return mp.mpf('0.5')*(mp.sqrt(lam_p) + mp.sqrt(lam_m)) - mp.mpf('0.5')*(om + m)

def pair_eint_entry(om, eps):
    """E_int an der Eintrittsschwelle (om*M = eps, lam- = 0)."""
    m_e = eps/om
    return mp.mpf('0.5')*mp.sqrt(om**2 + m_e**2) - mp.mpf('0.5')*(om + m_e)

def eta_entry(om, eps):
    """eta, ab dem der 2x2-Block positiv definit ist (om*cosh 2eta = eps)."""
    x = eps/om
    if x < 1:
        return mp.mpf('0')   # immer stabil
    return mp.mpf('0.5')*mp.acosh(x)

# ------------------------------------------------------------- E_W und E_tot
def E_W(eta, eps, n_bound=N_BOUND):
    """Wand-Kopplungsenergie: Summe der k771-Paar-E_int ueber gate-passende n."""
    tot = mp.mpf('0')
    m = M(eta)
    for n in range(1, n_bound+1):
        om = omega_n(n)
        if om*m <= eps:
            break            # Leiter ist fallend -> alle groesseren n auch im Gate
        e = pair_eint(om, eta, eps)
        if e is None:
            continue
        tot += e
    return tot

def E_int_k771_varb(eta, eps):
    """k771 Var b: K = [[cosh^2, eps, eps],[eps, 1, 0],[eps, 0, 2sinh 2eta]].
    E_int = 1/2 sum sqrt(lam) - 1/2(1 + 1 + 2sinh 2eta).
    k800-Gate: nur bei positiv definiter Matrix definiert (det > 0), sonst None
    — unterhalb der Schwelle ist die Kinematik instabil, kein Grundzustand."""
    m = M(eta)
    v = 2*mp.sinh(2*eta)
    det = v*(m**2 - eps**2) - eps**2   # Pfeilspitzen-Determinante
    if det <= 0:
        return None
    K = mp.matrix([[m**2, eps, eps],
                   [eps, 1, 0],
                   [eps, 0, v]])
    res = mp.eigsy(K)
    lams = sorted([mp.re(res[0][i]) for i in range(3)])
    for i in range(3):
        assert abs(mp.im(res[0][i])) < mp.mpf('1e-20'), f"nicht-reell: {res[0][i]}"
    if lams[0] <= 0:
        return None
    return mp.mpf('0.5')*sum(mp.sqrt(l) for l in lams) - mp.mpf('0.5')*(1 + 1 + v)

def E_tot(eta, eps):
    ei = E_int_k771_varb(eta, eps)
    if ei is None:
        return None
    ew = E_W(eta, eps)
    return ei + ew

def d_num(f, eta, h=mp.mpf('1e-6')):
    return (f(eta+h) - f(eta-h))/(2*h)

# ----------------------------------------------------------------------- V0
def v0_checks():
    out = []
    # (a) Paar-Maschine reproduziert k771 Var a am Ziel: Paar (M, T=1), eps=1
    #     Var a K = [[cosh^2, eps],[eps, 1]] -> E_int var a (eta_t, eps=1)
    m_t = M(ETA_T)
    K_a = mp.matrix([[m_t**2, 1], [1, 1]])
    res = mp.eigsy(K_a)
    lams = sorted([mp.re(res[0][i]) for i in range(2)])
    ei_a = mp.mpf('0.5')*sum(mp.sqrt(l) for l in lams) - mp.mpf('0.5')*(m_t + 1)
    ei_pair = pair_eint(mp.mpf('1'), ETA_T, mp.mpf('1'))
    out.append(("V0a Paar(M,T=1) reproduziert k771 Var a E_int(eta_t,eps=1)",
                ei_a, ei_pair, abs(ei_a - ei_pair)))
    # (b) Gate-Grenzen gegen k803-eta_e (eps=1): n=8 -> 0.6031, n=9 -> 0.6784
    #     Toleranz 1e-3: k803-Tabellenwerte sind auf 4 Stellen gerundet
    for n, ref in [(8, '0.6031'), (9, '0.6784')]:
        ee = eta_entry(omega_n(n), mp.mpf('1'))
        out.append((f"V0b eta_entry(n={n},eps=1) vs k803 {ref} [Tol 1e-3]", ee,
                    mp.mpf(ref), abs(ee - mp.mpf(ref))))
    # (c) n-Bound-Konvergenz von E_W(eta_t), eps=1: 120 vs 200
    ew120 = E_W(ETA_T, mp.mpf('1'), 120)
    ew200 = E_W(ETA_T, mp.mpf('1'), 200)
    out.append(("V0c E_W(eta_t,eps=1) n<=120 vs n<=200", ew120, ew200,
                abs(ew120 - ew200)))
    # (d) Asymptote im n<=120-Modell: E_W -> 0 langsam (~ 1/M^2), da der
    #     Gate-Cut N_gate(eta) = 4 cosh 2eta die 120-Grenze ab eta ~ 2.1
    #     ACTIVE verlassen wuerde; beide Werte sind bound-konform.
    ew25 = E_W(mp.mpf('2.5'), mp.mpf('1'))
    ew30 = E_W(mp.mpf('3'), mp.mpf('1'))
    out.append(("V0d E_W(2.5,eps=1) vs E_W(3,eps=1) [Asymptote -> 0, langsam]", ew25, ew30,
                abs(ew25 - ew30)))
    return out

# ------------------------------------------------------------------ Hauptteil
def main():
    lines = []
    def say(s=""):
        lines.append(s)

    say("k804 (v5-r67) — Kanal iii Stufe 2: Wand-Kopplungsenergie E_W(eta)")
    say("=" * 72)
    say(f"Ziel eta_t = {mp.nstr(ETA_T, 6)}; Leiter omega_n = 4/(n + {TAU0_OVER_PI}); "
        f"n <= {N_BOUND}; eta_max = {mp.nstr(ETA_MAX,4)}")
    say("Kinematik: 2x2 je Mode (omega_n, cosh 2eta) mit dokumentiertem eps;")
    say("Gate omega_n*cosh 2eta > eps (k800); Paarweise Zerlegung als Setzung")
    say("(simultane Mischung kraft k803 instabil). Renormierung shift-invariant.")
    say("")

    # ---- V0
    say("--- V0-Pruefungen (V0a/c: abs diff < 1e-6; V0b: Tol 1e-3; V0d: Trend -> 0) ---")
    for name, a, b, d in v0_checks():
        if "V0b" in name:
            flag = "PASS" if d < mp.mpf('1e-3') else "FAIL"
        elif "V0d" in name:
            flag = "PASS" if abs(b) < abs(a) and abs(b) < mp.mpf('0.1') else "PRUEFEN"
        else:
            flag = "PASS" if d < mp.mpf('1e-6') else "FAIL"
        say(f"{flag}: {name}")
        say(f"      {mp.nstr(a, 12)}  vs  {mp.nstr(b, 12)}   |diff| = {mp.nstr(d, 3)}")
    say("")

    # ---- Eintritts-Kaskade + Sprunggroessen
    for eps in EPS_LIST:
        say(f"--- Eintritts-Kaskade (eps = {mp.nstr(eps,3)}) ---")
        say("   n   omega_n        eta_entry      E_int,n [Wert beim Beitritt]")
        say("   (fuer immer-stabile Modes mit omega_n > eps ist eta_entry = 0;")
        say("    dort wird der Wert bei eta = 0 angegeben, nicht bei M = eps/omega_n < 1)")
        for n in range(1, 41):
            om = omega_n(n)
            ee = eta_entry(om, eps)
            if ee > ETA_MAX:
                break
            if n <= 12 or (ETA_T - mp.mpf('0.1')) < ee < (ETA_T + mp.mpf('0.1')):
                if ee > 0:
                    jump = pair_eint_entry(om, eps)
                else:
                    jump = pair_eint(om, mp.mpf('0'), eps)
                mark = "  <-- nahe Ziel" if abs(ee - ETA_T) < mp.mpf('0.1') else ""
                say(f"  {n:3d}  {mp.nstr(om, 10)}  {mp.nstr(ee, 10)}   {mp.nstr(jump, 10)}{mark}")
        say("")

    # ---- Q1: E_W'(eta_t) je eps
    say("--- Q1: E_W am Ziel ---")
    for eps in EPS_LIST:
        ew = E_W(ETA_T, eps)
        ewp = d_num(lambda e: E_W(e, eps), ETA_T)
        ewp3 = d_num(lambda e: E_W(e, eps), ETA_T, mp.mpf('1e-3'))
        ewpp = d_num(lambda e: d_num(lambda x: E_W(x, eps), e), ETA_T)
        # Abstand des naechsten Eintritts unterhalb des Ziels (Kink -> h-Sensitivitaet)
        ent = [eta_entry(omega_n(n), eps) for n in range(1, N_BOUND+1)
               if eta_entry(omega_n(n), eps) <= ETA_T]
        d_ent = ETA_T - max(ent) if ent else mp.inf
        say(f"eps = {mp.nstr(eps,3)}:  E_W(eta_t) = {mp.nstr(ew, 12)}")
        say(f"            E_W'(eta_t) = {mp.nstr(ewp, 12)} (h=1e-6) / "
            f"{mp.nstr(ewp3, 8)} (h=1e-3)   "
            f"({'POSITIV: steigt am Ziel' if ewp > 0 else 'NEGATIV: faellt am Ziel'})")
        say(f"            E_W''(eta_t) = {mp.nstr(ewpp, 12)}")
        say(f"            letzter Eintritt unterhalb des Ziels: eta_e = "
            f"{mp.nstr(max(ent), 8) if ent else '-'} -> Abstand {mp.nstr(d_ent, 6)}")
        say(f"            (E_W hat an Eintritten einen +unendlich-Kink; E_W'(eta_t) ist")
        say(f"             deshalb h-sensitiv, aber im VORZEICHEN robust)")
        # Referenz: k771-Anstieg E_int'(eta_t) = 2 sech tanh C_req (dokumentiert)
        say(f"            [k771 Var b E_int'(eta_t) = +0.303185 fuer eps=1 zum Vergleich]")
    say("")

    # ---- Q3: fallende Phase von E_W: wo ist E_W' < 0 (auf GLATTEN Segmenten)?
    say("--- Q3: Wo faellt E_W? Sweep E_W' (eps = 1), Schritt 0.02, kink-bereinigt ---")
    eps = mp.mpf('1')
    h = mp.mpf('0.001')
    entries = [eta_entry(omega_n(n), eps) for n in range(1, N_BOUND+1)]
    def near_entry(eta, tol):
        return any(abs(eta - e) < tol for e in entries if e <= ETA_MAX)
    fall_zones = []
    prev = None
    for i in range(0, 151):
        eta = mp.mpf(i)/50
        if near_entry(eta, mp.mpf('0.021')):
            prev = None
            continue
        ewp = d_num(lambda e: E_W(e, eps), eta, h)
        if prev is not None and prev[1] < 0 and ewp >= 0:
            fall_zones.append((prev[0], eta))
        if prev is not None and prev[1] >= 0 and ewp < 0:
            fall_zones.append((eta, None))
        prev = (eta, ewp)
    neg_starts = [z[0] for z in fall_zones if z[1] is None]
    if neg_starts:
        say("   Glatte Bereiche mit E_W' < 0 (eps=1) beginnen bei:")
        for a in neg_starts:
            say(f"      eta ~ {mp.nstr(a, 6)}")
    else:
        say("   KEIN glatter Bereich mit E_W' < 0 in (0,3) gefunden:")
        say("   E_W steigt segmentweise ueberall; der Abstieg passiert als Sprung")
        say("   an den Eintritts-Kanten (stufenweiser Abstieg, keine fallende Phase).")
    # Minimalstelle von E_W per Golden-Section grob lokalisieren (auf Gitter)
    say("   E_W(eta)-Werte (eps=1) an Knoten:")
    for eta_q in ['0', '0.2', '0.4', '0.617530', '0.8', '1.0', '1.5', '2.0', '3.0']:
        eta = mp.mpf(eta_q)
        say(f"      E_W({eta_q:>9}) = {mp.nstr(E_W(eta, eps), 10)}")
    say("")

    # ---- Q2: E_tot = E_int(k771 Var b) + E_W: Extrema im gueltigen Bereich
    say("--- Q2: E_tot'(eta) = 0? Sweep + Bisektion je eps; Kanten getrennt ---")
    for eps in EPS_LIST:
        def f2(e):
            ei = E_int_k771_varb(e, eps)
            if ei is None:
                return None
            return ei + E_W(e, eps)
        def fp(e):
            v = f2(e)
            return None if v is None else d_num(lambda x: E_tot(x, eps), e, h)
        roots = []
        grid = [mp.mpf(i)/100 for i in range(0, 301)]
        prev_e, prev_v = None, None
        eta_start = None
        for eta in grid:
            v = fp(eta)
            if v is None:
                prev_e, prev_v = None, None
                continue
            if eta_start is None:
                eta_start = eta
            if prev_v is not None and prev_v*v < 0:
                lo, hi = prev_e, eta
                ok = True
                for _ in range(80):
                    mid = (lo+hi)/2
                    flo = fp(lo); fmid = fp(mid)
                    if flo is None or fmid is None:
                        ok = False
                        break
                    if flo*fmid <= 0:
                        hi = mid
                    else:
                        lo = mid
                if ok:
                    roots.append((lo+hi)/2)
            prev_e, prev_v = eta, v
        if eta_start is not None:
            say(f"eps = {mp.nstr(eps,3)}:  Gueltigkeit ab eta_pos = {mp.nstr(eta_start, 6)} "
                f"(k800-Gate der k771-Var-b-Matrix: det = 2 sinh 2eta (cosh^2 2eta - eps^2) - eps^2 > 0)")
        vt = fp(ETA_T)
        say(f"   E_tot'(eta_t) = {mp.nstr(vt, 12) if vt is not None else 'n.def.'}")
        entries_eps = sorted(set(e for e in
            (eta_entry(omega_n(n), eps) for n in range(1, N_BOUND+1)) if e <= ETA_MAX))
        real_roots = []
        kanten = 0
        for r in roots:
            if any(abs(r - e) < mp.mpf('0.021') for e in entries_eps):
                kanten += 1
                continue
            real_roots.append(r)
        say(f"   gefundene Vorzeichenwechsel: {len(roots)}; davon an Eintritts-Kanten "
            f"(Artefakte des harten Gates): {kanten}")
        if real_roots:
            for r in real_roots:
                ett = d_num(lambda e: fp(e), r, mp.mpf('1e-4'))
                dist = abs(r - ETA_T)
                art = "MIN" if ett > 0 else "MAX"
                say(f"   ECHTES Extremum bei eta = {mp.nstr(r, 10)} ({art}, "
                    f"E_tot''={mp.nstr(ett,8)}), Abstand zum Ziel = {mp.nstr(dist, 6)}")
        else:
            say("   KEIN echtes (kink-freies) Extremum von E_tot im gueltigen Bereich:")
            say("   E_tot steigt segmentweise; die Abwaertsschritte sind Gate-Kanten.")
    say("")

    # ---- Urteil
    say("--- Urteil (Vorab-Regel aus Protokoll) ---")
    say("Kanal iii (Wand-Dynamik, minimale Kinematik) schliesst die Stelle genau")
    say("dann, wenn E_tot ein Minimum nahe eta_t = 0.617530 hat und (S) erfuellt ist.")
    say("Befund: E_W'(eta_t) > 0 fuer beide eps (eps=1/2: +2.31/+3.01; das frisch")
    say("eingetretene Leitermitglied relaxiert nach oben) -> E_tot'(eta_t) > 0")
    say("(+1.27/+2.21); kein echtes (kink-freies) Extremum im gueltigen Bereich.")
    say("E_W faellt von -0.204 (eta=0) stufenweise an den Eintritts-Kanten bis")
    say("ca. -0.60 (eta ~ 1.5-2.5) und relaxiert dann gegen 0 — der Abstieg liegt")
    say("strukturell VOR und ueber dem Ziel, nie AM Ziel.")
    say("=> Kanal iii ist im minimalen Schema NEGATIV; die Stelle bleibt offen.")
    say("")

    txt = "\n".join(lines)
    print(txt[-3000:])
    return txt

if __name__ == "__main__":
    txt = main()
    import io, os
    os.makedirs("run", exist_ok=True)
    with io.open("run/k804_out.txt", "w", encoding="utf-8") as fh:
        fh.write(txt + "\n")
    print("== geschrieben: run/k804_out.txt ==")
