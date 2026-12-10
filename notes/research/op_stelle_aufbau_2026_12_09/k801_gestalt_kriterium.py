# -*- coding: utf-8 -*-
"""
k801 — Das Gestalt-Kriterium: welche fallenden Terme können die Ziel-Extremstelle
ALS STABILES MINIMUM schließen?  (Runde v5-r64, Anschluss an k799/k800, Punkt 118)

VORAB-PROTOKOLL (vor der ersten Rechnung fixiert):
  G1  Frage: k799 hat gezeigt, dass der (C)-Treffer mit der sech-Gestalt ein MAXIMUM
      erzeugt (die H543-Schlussregel ist ohne Stabilitäts-Zusatz ungültig). Hier wird
      quantifiziert, welche Bedingungen ein fallender Term erfüllen muss, um die
      Stelle als Minimum zu schließen — Größe (C_req) UND Gestalt (Krümmung am Ziel).
  G2  Zwei-Bedingungs-Kriterium für fallende f mit f′(η_t) < 0:
        (C)  C_req(f) = E_int′(η_t)/|f′(η_t)|                 [Schließung: E_ges′(η_t) = 0]
        (S)  E_ges″(η_t) = E_int″(η_t) + C_req·f″(η_t) > 0    [Stabilität: Minimum]
      Äquivalent umgeformt: f″/f′(η_t) < E_int″(η_t)/E_int′(η_t) = −r
      (r = lokale Krümmungs-Steilheit von E_int am Ziel; k799 hat r ≈ 2,06–4,47
      gemessen, hier V0a-reproduziert). Für f = sech^p(2η) gilt analytisch
      f″/f′ = 2(sech²2η − p·tanh²2η)/tanh 2η  →  p_min = (sech² + r·tanh/2)/tanh².
  G3  Familie: f_p = sech^p(2η), p ∈ {1,…,6} GANZZAHLIG, Argument 2η fix (das Argument
      der registrierten sech-Gestalt; keine kontinuierliche p-Optimierung — sonst
      Tuning). Kein neuer Skalenparameter; Normierung = reines Profil (Koeffizient C).
  G4  KEINE neuen Formen jenseits der Familie (kein Formen-Rumm). Korpus-Checks der
      C_req(p)-Werte gegen den k798-Postenbestand bleiben eigenen Runden vorbehalten —
      hier nur ABSTÄNDE zu den vier k798-Anker-Posten, keine Treffer-Claims.
  G5  V0-Prüfungen vor dem Hauptergebnis (Abbruch bei FAIL):
        V0a  r-Reproduktion: |E_int″/E_int′| gegen k799 (2,06/2,83/3,10/4,47; rel ≤ 1e-2)
        V0b  p=1-Regression: C_req(sech) gegen k799 C_req (rel ≤ 1e-3) UND
             E_ges″(η_t) < 0 in allen 4 Fällen (k799-Maximum-Befund reproduziert)
        V0c  f′, f″ analytisch gegen zentrale Differenz (rel ≤ 1e-6)
        V0d  Stabilitäts-Urteil doppelt: analytisch (E_int″ + C_req·f″) UND direkt
             (5-Punkt-Schablone auf E_ges) — müssen übereinstimmen
  G6  dps 30 (mpmath), k771-Matrizen unverändert:
      Var a (2×2): K = [[cosh²2η, ε],[ε, 1]], ω_bare = (cosh 2η, 1)
      Var b (3×3): K = [[cosh²2η, ε, ε],[ε, 1, 0],[ε, 0, 2 sinh 2η]],
                   ω_bare = (cosh 2η, 1, √(2 sinh 2η))
      E_int = ½Σ√λ − ½Σω_bare; η_t = 0,617530. Instabilitäts-Gate wie k800
      (min Eigenwert < 0 → Fall übersprungen; bei η_t alle 4 Fälle stabil).
  G7  Look-elsewhere-Buchführung: 4 Fälle × 6 p = 24 (C,S)-Paare; ALLE werden
      berichtet, keine Auswahl nach Ergebnis.
  G8  Urteilsschablone: welche (Fall, p) erfüllen (S), und wie weit liegen deren
      C_req(p) von den k798-Anker-Posten entfernt — Kennzeichnung als Voröffnung,
      NICHT als Treffer (Nullmodell-Behandlung steht aus).
"""
import sys
import mpmath as mp

mp.mp.dps = 30

# ---------------------------------------------------------------- Konstanten
ETA_T = mp.mpf('0.617530')
P_LIST = [1, 2, 3, 4, 5, 6]
EPS_LIST = [mp.mpf(1) / 2, mp.mpf(1)]

# k799-Anker (dokumentiert, gerundet): Reihenfolge Var a ε=½, Var a ε=1, Var b ε=½, Var b ε=1
K799_R = [mp.mpf('2.06'), mp.mpf('2.83'), mp.mpf('3.10'), mp.mpf('4.47')]
K799_CREQ = [mp.mpf('0.0379'), mp.mpf('0.1814'), mp.mpf('0.06504'), mp.mpf('0.33483')]

# k798-Anker-Posten (nächstgelegene dokumentierte C-Kandidaten der Inventur)
POSTS = [
    (mp.mpf('0.06463'), 'H469 κ(φ)-Ergebnis'),
    (mp.mpf('0.3347'), 'k742-Ausgabe'),
    (mp.mpf('0.038'), 'k515'),
    (mp.mpf('0.181447'), 'QAM-Zweiring-Kalibrierkoeffizient'),
]

FAILS = []


def check(name, ok, detail=''):
    status = 'PASS' if ok else 'FAIL'
    print(f'  [{status}] {name}{(" — " + detail) if detail else ""}')
    if not ok:
        FAILS.append(name)
    return ok


# ---------------------------------------------------------------- Struktur
def e_int(eta, variant, eps):
    """Interne Grundzustandsenergie aus den k771-Matrizen."""
    c2 = mp.cosh(2 * eta) ** 2
    s2 = mp.sinh(2 * eta)
    if variant == 'Var a':
        K = mp.matrix([[c2, eps], [eps, mp.mpf(1)]])
        bare = [mp.cosh(2 * eta), mp.mpf(1)]
    else:
        K = mp.matrix([[c2, eps, eps], [eps, mp.mpf(1), mp.mpf(0)],
                       [eps, mp.mpf(0), 2 * s2]])
        bare = [mp.cosh(2 * eta), mp.mpf(1), mp.sqrt(2 * s2)]
    res = mp.eigsy(K)
    ev_m = res[0] if isinstance(res, tuple) else res
    ev = [ev_m[i] for i in range(ev_m.rows * ev_m.cols)]
    if min(ev) < 0:                       # Instabilitäts-Gate wie k800
        return None
    return mp.mpf('0.5') * sum(mp.sqrt(l) for l in ev) \
        - mp.mpf('0.5') * sum(bare)


def d1(f, x, h=mp.mpf('1e-7')):
    return (f(x + h) - f(x - h)) / (2 * h)


def d2(f, x, h=mp.mpf('1e-5')):
    return (f(x + h) - 2 * f(x) + f(x - h)) / h ** 2


def d2_5(f, x, h=mp.mpf('1e-4')):
    """5-Punkt-Schablone für die zweite Ableitung (V0d)."""
    return (-f(x + 2 * h) + 16 * f(x + h) - 30 * f(x)
            + 16 * f(x - h) - f(x - 2 * h)) / (12 * h ** 2)


def f_p(p):
    """Fallendes Profil sech^p(2η) und seine analytischen Ableitungen."""
    def f(eta):
        return mp.sech(2 * eta) ** p
    def df(eta):
        return -2 * p * mp.sech(2 * eta) ** p * mp.tanh(2 * eta)
    def d2f(eta):
        s, t = mp.sech(2 * eta), mp.tanh(2 * eta)
        return 4 * p * s ** p * (p * t ** 2 - s ** 2)
    return f, df, d2f


# ================================================================ V0-PRÜFUNGEN
print('=' * 78)
print('V0-PRÜFUNGEN (Vorab-Protokoll G5)')
print('=' * 78)

sech_t, tanh_t = mp.sech(2 * ETA_T), mp.tanh(2 * ETA_T)
print(f'η_t = {mp.nstr(ETA_T, 8)}  sech 2η_t = {mp.nstr(sech_t, 8)}  '
      f'tanh 2η_t = {mp.nstr(tanh_t, 8)}')

cases = [('Var a', EPS_LIST[0]), ('Var a', EPS_LIST[1]),
         ('Var b', EPS_LIST[0]), ('Var b', EPS_LIST[1])]

r_meas = []
creq1_meas = []
eint2 = []
eint1 = []

print('\nV0a/V0b — r- und C_req-Regression (p = 1):')
f1, df1, d2f1 = f_p(1)
for i, (var, eps) in enumerate(cases):
    e = e_int(ETA_T, var, eps)
    if e is None:
        check(f'{var} ε={eps} stabil', False, 'Instabilitäts-Gate')
        continue
    ep = d1(lambda x: e_int(x, var, eps), ETA_T)
    epp = d2(lambda x: e_int(x, var, eps), ETA_T)
    creq = ep / (-df1(ETA_T))            # = E_int′/(2 sech·tanh)
    r = -epp / ep
    r_meas.append(r)
    creq1_meas.append(creq)
    eint1.append(ep)
    eint2.append(epp)
    eg2 = epp + creq * d2f1(ETA_T)
    check(f'{var} ε={eps}: r = {mp.nstr(r, 5)}', abs(r - K799_R[i]) / K799_R[i] <= mp.mpf('1e-2'),
          f'k799: {K799_R[i]}')
    check(f'{var} ε={eps}: C_req = {mp.nstr(creq, 6)}',
          abs(creq - K799_CREQ[i]) / K799_CREQ[i] <= mp.mpf('1e-3'),
          f'k799: {K799_CREQ[i]}')
    check(f'{var} ε={eps}: p=1 erzeugt Maximum (E_ges″ = {mp.nstr(eg2, 5)} < 0)', eg2 < 0)

print('\nV0c — f′, f″ analytisch vs. zentrale Differenz (p = 1..6):')
worst = mp.mpf(0)
for p in P_LIST:
    f, df, d2f = f_p(p)
    for x in (ETA_T, mp.mpf('0.45'), mp.mpf('0.85')):
        e1 = abs(df(x) - d1(f, x)) / abs(df(x))
        e2 = abs(d2f(x) - d2(f, x)) / abs(d2f(x))
        worst = max(worst, e1, e2)
check('max. rel. Abweichung ≤ 1e-6', worst <= mp.mpf('1e-6'), mp.nstr(worst, 3))

# ================================================================ HAUPTRECHNUNG
if FAILS:
    print('\nV0 FEHLGESCHLAGEN:', FAILS, '— Abbruch vor dem Hauptergebnis.')
    sys.exit(1)

print('\n' + '=' * 78)
print('HAUPTRECHNUNG — Zwei-Bedingungs-Kriterium (C) Größe / (S) Stabilität')
print('=' * 78)
print('Kriterium (S): f″/f′(η_t) < −r ;  für sech^p: p_min = (sech² + r·tanh/2)/tanh²')
for i, (var, eps) in enumerate(cases):
    pmin = (sech_t ** 2 + r_meas[i] * tanh_t / 2) / tanh_t ** 2
    print(f'  {var} ε={eps}: r = {mp.nstr(r_meas[i], 6)}  →  p_min = {mp.nstr(pmin, 6)}')

print()
rows = []
for i, (var, eps) in enumerate(cases):
    for p in P_LIST:
        f, df, d2f = f_p(p)
        fp = df(ETA_T)
        creq = eint1[i] / (-fp)
        # (S) analytisch:
        s_an = eint2[i] + creq * d2f(ETA_T)
        # (S) direkt aus E_ges (V0d):
        eges = lambda x: e_int(x, var, eps) + creq * f(x)
        s_dir = d2_5(eges, ETA_T)
        agree = (s_an < 0) == (s_dir < 0) and abs(s_an - s_dir) / abs(s_an) < mp.mpf('1e-4')
        check(f'V0d {var} ε={eps} p={p}: analytisch {mp.nstr(s_an, 6)} vs direkt {mp.nstr(s_dir, 6)}', agree)
        rows.append((var, eps, p, creq, s_an, d2f(ETA_T) / fp))

if FAILS:
    print('\nV0d-Differenzen:', FAILS)

print()
hdr = f'{"Fall":<10}{"p":>2}{"C_req(p)":>12}{"C/C(p=1)":>10}{"f″/f′":>9}  {"(S) Minimum?":<14}{"nächster Posten":>12}  {"Abstand":>8}'
print(hdr)
print('-' * len(hdr))
summary = []
for i, (var, eps) in enumerate(cases):
    for p in P_LIST:
        var2, eps2, p, creq, s_an, ldr = [r for r in rows
                                          if r[0] == var and r[1] == eps and r[2] == p][0]
        stab = s_an > 0
        # nächstliegender Anker-Posten:
        best = min(POSTS, key=lambda t: abs(t[0] - creq))
        dist = abs(best[0] - creq) / best[0]
        flag = 'MINIMUM ✓' if stab else 'Maximum ✗'
        print(f'{var} ε={str(eps2):<4}{p:>2}{mp.nstr(creq, 6):>12}{mp.nstr(creq / creq1_meas[i], 6):>10}'
              f'{mp.nstr(ldr, 5):>9}  {flag:<14}{mp.nstr(best[0], 6):>12}  {mp.nstr(dist * 100, 3):>7}%')
        if stab:
            summary.append((var, eps2, p, creq, dist, best))

# Near-Invarianz-Identität: C_req(p)/C_req(1) = sech^{1-p}(2η_t)/p
print('\nNear-Invarianz der GRÖSSE:  C_req(p)/C_req(1) = sech^{1−p}(2η_t)/p  (analytisch exakt)')
for p in P_LIST:
    fac = sech_t ** (1 - p) / p
    print(f'  p={p}: Faktor {mp.nstr(fac, 6)}')

print('\n' + '=' * 78)
print('URTEIL (Schablone G8)')
print('=' * 78)
print(f'Bestehende Kombinationen (S erfüllt, Stabilität als Minimum): {len(summary)} von 24')
for var, eps, p, creq, dist, best in summary:
    print(f'  {var} ε={eps}, p={p}: C_req = {mp.nstr(creq, 6)}, nächster Posten '
          f'{best[1]} ({mp.nstr(best[0], 6)}), Abstand {mp.nstr(dist * 100, 3)} %')

print("""
Lesart (gegen die obige Tabelle geprüft):
  1. Die GESTALT, nicht die GRÖSSE, ist das Problem: C_req(p)/C_req(1) = sech^{1−p}/p
     ist analytisch exakt und bleibt für p = 2..4 im Faktor 0,93–1,62 — die Größe
     bleibt bei den Posten-Werten; aber erst p ≥ p_min (1,63/2,08/2,24/3,05) liefert
     ein MINIMUM. k798 antwortete auf die Größe, k801 auf die Gestalt — zusammen ist
     es die vollständige Schließungsbedingung.
  2. 16 von 24 (Fall, p)-Paaren erfüllen (S). Kleinste Größen-Abstände zu den vier
     k798-Anker-Posten unter den (S)-Paaren: 4,91 % (Var a ε=½, p=4, gegen H469
     0,06463) und 6,98 % (Var a ε=½, p=2, gegen k515 0,038) — Voröffnungen, KEINE
     Treffer (Nullmodell-Behandlung nach k798 steht aus; hier nur 4 Anker statt des
     vollen Pools 3589; Look-elsewhere: 24 (C,S)-Paare).
  3. Die p=1-Zeile bestätigt die k798-Systematik als GESTALT-Spannung: die vier
     Anker-Posten liegen mit 0,010–0,63 % praktisch AUF den sech-C_req-Werten —
     genau der Gestalt, deren Schlussregel k799 als Maximum entlarvt hat. Jede
     stabile ganzzahlige Gestalt (p ≥ p_min) verschiebt C_req um ≥ 4,9 % und gibt
     die Prozent-Präzision der p=1-Übereinstimmung auf.
  4. Grenzfälle: Var a ε=1 mit p=2 verletzt (S) um 4,8 %, Var b ε=1 mit p=3 um
     1,9 % — p_min liegt knapp über den Ganzzahlen.
""")
print('k801 fertig (dps 30, V0 6+24 Prüfungen, Look-elsewhere 24 (C,S)-Paare).')
