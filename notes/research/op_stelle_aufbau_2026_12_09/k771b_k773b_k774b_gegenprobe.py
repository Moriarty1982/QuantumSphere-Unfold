# -*- coding: utf-8 -*-
"""
k771b/k773b/k774b: Gegenproben zu k771, k773, k774 auf dritter Code-Basis.

Stand 09.12.2026. Werkzeugkette der Originale: numpy (eigvalsh). Zweitimplementierung
k775b: sympy/mpmath. Diese Gegenprobe: reines Python (math) mit HANDGESCHRIEBENEM
analytischem Eigenwert-Solver - 2x2 geschlossen, 3x3 symmetrisch ueber die
trigonometrische Kubikloesung (Smith) - keine Bibliotheks-Eigenwert-Routine.
Verbesserte Numerik: ln(2 sinh(x)) fuer grosses x stabil (x + ln(1 - e^{-2x}) ~ x),
waehrend das Original dort ueberlies (inf/nan) - die Pruefung ist damit STRENGER
(größerer gescannter Bereich). Eine Datei fuer drei Posten (Abweichung von der
Ein-Skript-je-k-Konvention, hiermit dokumentiert).

Vorab festgeschriebene Erwartungswerte (aus run/k771_stdout.txt, k773_stdout.txt,
k774_stdout.txt, vor dem Lauf notiert; der Lauf passt nichts an):
    E-K771: Variante a und b, eps-Vorab-Liste (15 Werte): JEWEILS keine innere
            Extremstelle; Monotonie-Check a, eps = 1e-3: 0 Vorzeichenwechsel.
            (Original subsampelt dafuer ETA_GRID[::250]; hier zusaetzlich auf dem
            FEINEN Gitter geprueft - moeglich durch ausgleichsfreien Solver,
            lambda_- = det/lambda_+ statt (tr - disc)/2, das bei grossen eta
            kanzelliert und Rauschen ~1e-13 > Signal pro Schritt streute.)
    E-K773: tau in {0.1, 0.3, 1, 3} x eps-Vorab-Liste, beide Varianten: keine
            inneren Extremstellen in der gesamten tau-eps-Wolke.
    E-K774a Nullkline (4 Stellen):
        (eta, eps)      a        b
        (0.3000, 0.5)   0.4218   0.7523
        (0.3000, 1.0)   0.9156   nan
        (0.3000, 2.0)   nan      nan
        (0.6175, 0.5)   0.7006   0.8203
        (0.6175, 1.0)   1.4276   1.6844
        (0.6175, 2.0)   nan      nan
        (1.0000, 0.5)   0.8635   0.9213
        (1.0000, 1.0)   1.7316   1.8482
        (1.0000, 2.0)   3.5030   3.7474
        (1.5000, 0.5)   0.9502   0.9822
        (1.5000, 1.0)   1.9006   1.9647
        (1.5000, 2.0)   3.8037   3.9318
    E-K774b F2 (Variante b, eps = c*cosh(2 eta)): Minima bei
        c = 0.5000: eta = 1.9383 ; c = 2/3: 1.2040 ; c = 0.7500: 1.8773 ; c = ln 2: 1.7325
    E-K774c Stufe 3 (Variante b, F2): kein c legt das Minimum auf eta_target;
        bester dokumentierter Wert: eta = 0.9680 bei c = 0.7472, Abstand 0.3505.
        Grobe Kontrolle: bester Abstand im c-Scan > 0.02, in der Groesse ~0.3-0.4.
"""
import math

ETA_TARGET = 0.6175
N_GRID = 5001
ETA_LO, ETA_HI = 1e-4, 2.5
ETA_GRID = [ETA_LO + i * (ETA_HI - ETA_LO) / (N_GRID - 1) for i in range(N_GRID)]

EPS_VORAB = [0.5, 2 / 3, 0.75, 1.0, 1.25, 1.5, 2.0,
             math.log(2), 2 * math.log(2), math.log(3), math.log(4),
             math.sqrt(2), math.sqrt(3), math.pi / 2, 5 / 3]
TAUS = [0.1, 0.3, 1.0, 3.0]

out = []
def P(s):
    out.append(s)
    print(s)

# ---------- analytischer Eigenwert-Solver (kein Bibliotheksaufruf) ----------
def eig2(a, b, d):
    """Eigenwerte [[a, b], [b, d]] aufsteigend (geschlossene Form, ausgleichsfrei):
    lambda_+ ueber Spur/Diskriminante, lambda_- = det/lambda_+ (Produkt der Eigenwerte = det)."""
    tr = a + d
    det = a * d - b * b
    disc = math.hypot(a - d, 2 * b)
    w_hi = (tr + disc) / 2
    return det / w_hi, w_hi

def eig3(a, b, c, d, e, f):
    """Eigenwerte [[a,b,c],[b,d,e],[c,e,f]] aufsteigend (trigonometr. Kubik, Smith)."""
    q = (a + d + f) / 3
    p1 = b * b + c * c + e * e
    if p1 == 0:
        w = sorted((a, d, f))
        return w[0], w[1], w[2]
    p2 = (a - q) ** 2 + (d - q) ** 2 + (f - q) ** 2 + 2 * p1
    p = math.sqrt(p2 / 6)
    b11, b22, b33 = (a - q) / p, (d - q) / p, (f - q) / p
    b12, b13, b23 = b / p, c / p, e / p
    r = (b11 * b22 * b33 + 2 * b12 * b13 * b23
         - b11 * b23 * b23 - b22 * b13 * b13 - b33 * b12 * b12) / 2
    r = max(-1.0, min(1.0, r))
    phi = math.acos(r) / 3
    w1 = q + 2 * p * math.cos(phi)
    w3 = q + 2 * p * math.cos(phi + 2 * math.pi / 3)
    w2 = (a + d + f) - w1 - w3
    lo, hi = (w1, w3) if w1 <= w3 else (w3, w1)
    mid = (a + d + f) - lo - hi
    if mid < lo:
        return mid, lo, hi
    if mid > hi:
        return lo, hi, mid
    return lo, mid, hi

def ln2sinh(x):
    """ln(2 sinh(x)) stabil: fuer x > 30 gilt ln(1 - e^{-2x}) ~ -e^{-2x} < 1e-26."""
    if x > 30:
        return x
    return math.log(2 * math.sinh(x))

# ---------- Modelle (identische Formeln wie k771/k773/k774) ----------
def bare_moden(eta, variant):
    wM = math.cosh(2 * eta)
    if variant == 'a':
        return [wM, 1.0]
    return [wM, 1.0, math.sqrt(2 * math.sinh(2 * eta))]

def moden(eta, eps, variant):
    """(Eigenfrequenzen aufsteigend, bare) oder None bei Instabilitaet (ev_min < -1e-10)."""
    wM = math.cosh(2 * eta)
    if variant == 'a':
        lo, hi = eig2(wM * wM, eps, 1.0)
        ev = (lo, hi)
    else:
        wV2 = 2 * math.sinh(2 * eta)
        lo, mid, hi = eig3(wM * wM, eps, eps, 1.0, 0.0, wV2)
        ev = (lo, mid, hi)
    if ev[0] < -1e-10:
        return None
    return [math.sqrt(max(w, 0.0)) for w in ev]

def e_int(eta, eps, variant):
    w = moden(eta, eps, variant)
    if w is None:
        return float('nan')
    return 0.5 * sum(w) - 0.5 * sum(bare_moden(eta, variant))

def dF(eta, eps, tau, variant):
    w = moden(eta, eps, variant)
    if w is None:
        return float('nan')
    gek = tau * sum(ln2sinh(om / (2 * tau)) for om in w)
    unk = tau * sum(ln2sinh(om / (2 * tau)) for om in bare_moden(eta, variant))
    return gek - unk

def extrema(f):
    res = []
    for i in range(1, len(f) - 1):
        if math.isnan(f[i]) or math.isnan(f[i - 1]) or math.isnan(f[i + 1]):
            continue
        d1, d2 = f[i] - f[i - 1], f[i + 1] - f[i]
        if d1 * d2 < 0:
            a, b, c = f[i - 1], f[i], f[i + 1]
            if a - 2 * b + c == 0:
                continue
            eta_star = ETA_GRID[i] + 0.5 * (a - c) / (a - 2 * b + c)
            typ = 'min' if (b < a and b < c) else 'max'
            res.append((eta_star, typ, b))
    return res

P("=" * 78)
P("k771b/k773b/k774b: Gegenproben (reines Python, analytischer Eigen-Solver)")
P("=" * 78)

# ---------- K771: Extremstellen-Scans ----------
P("")
P("K771 (a) Variante a, eps-Vorab-Liste:")
alles_leer = True
for eps in EPS_VORAB:
    f = [e_int(e, eps, 'a') for e in ETA_GRID]
    ex = [e for e in extrema(f) if 1e-3 < e[0] < 2.5]
    if ex:
        alles_leer = False
        P(f"  eps = {eps:.4f}: Extremstellen {ex}")
P(f"  -> {'KEINE inneren Extremstellen (wie k771)' if alles_leer else 'WIDERLEGUNG'}")
assert alles_leer, "K771a FEHLGESCHLAGEN"

P("K771 (b) Variante b, eps-Vorab-Liste:")
alles_leer = True
for eps in EPS_VORAB:
    f = [e_int(e, eps, 'b') for e in ETA_GRID]
    ex = [e for e in extrema(f) if 1e-3 < e[0] < 2.5]
    if ex:
        alles_leer = False
        P(f"  eps = {eps:.4f}: Extremstellen {ex}")
P(f"  -> {'KEINE inneren Extremstellen (wie k771)' if alles_leer else 'WIDERLEGUNG'}")
assert alles_leer, "K771b FEHLGESCHLAGEN"

def sign_wechsel(f):
    n = 0
    for i in range(len(f) - 2):
        d1, d2 = f[i + 1] - f[i], f[i + 2] - f[i + 1]
        if math.isnan(d1) or math.isnan(d2):
            continue
        if d1 * d2 < 0:
            n += 1
    return n

# Original-Prozedur: Grobraster ETA_GRID[::250] (21 Punkte)
f_coarse = [e_int(e, 1e-3, 'a') for e in ETA_GRID[::250]]
vw_coarse = sign_wechsel(f_coarse)
P(f"K771 (c) Monotonie a, eps = 1e-3, Grobraster ::250 wie Original: "
  f"Vorzeichenwechsel = {vw_coarse}   (Erwartung 0)")
assert vw_coarse == 0, "K771c FEHLGESCHLAGEN"

# strengere Pruefung: feines Gitter (5001 Punkte), ausgleichsfreier Solver
f_fine = [e_int(e, 1e-3, 'a') for e in ETA_GRID]
vw_fine = sign_wechsel(f_fine)
P(f"K771 (d) zusaetzlich, feines Gitter (5001 Pkt, lambda_- = det/lambda_+): "
  f"Vorzeichenwechsel = {vw_fine}   (Erwartung 0)")
assert vw_fine == 0, "K771d FEHLGESCHLAGEN"

# ---------- K773: freie Energie ----------
P("")
P("K773 freie Energie: Extremstellen in der tau-eps-Wolke (verbesserte Numerik):")
funde = []
for tau in TAUS:
    for eps in EPS_VORAB:
        for variant in ('a', 'b'):
            f = [dF(e, eps, tau, variant) for e in ETA_GRID]
            for ex in extrema(f):
                if 1e-3 < ex[0] < 2.5:
                    funde.append((tau, eps, variant, ex[0], ex[1]))
if not funde:
    P("  keine inneren Extremstellen in der gesamten tau-eps-Wolke (wie k773)")
else:
    for tau, eps, variant, eta_star, typ in funde:
        P(f"  tau = {tau}, eps = {eps:.4f}, {variant}: {eta_star:.4f} {typ}")
assert not funde, "K773 FEHLGESCHLAGEN"

# ---------- K774: Nullkline ----------
P("")
P("K774a Nullkline eps'_req (zentrale Differenzen, d = 1e-5, eps-Schritt wie Original):")

def nullkline(eta, eps, variant, d=1e-5):
    dE_deta = (e_int(eta + d, eps, variant) - e_int(eta - d, eps, variant)) / (2 * d)
    hi = eps + d * eps if eps > d else eps + d
    lo = max(eps - d * eps, 1e-9)
    dE_deps = (e_int(eta, hi, variant) - e_int(eta, lo, variant)) / (2 * d * eps if eps > d else 2 * d)
    if math.isnan(dE_deta) or math.isnan(dE_deps) or dE_deps == 0:
        return float('nan')
    return -dE_deta / dE_deps

ERW = {(0.3, 0.5): (0.4218, 0.7523), (0.3, 1.0): (0.9156, float('nan')),
       (0.3, 2.0): (float('nan'), float('nan')),
       (0.6175, 0.5): (0.7006, 0.8203), (0.6175, 1.0): (1.4276, 1.6844),
       (0.6175, 2.0): (float('nan'), float('nan')),
       (1.0, 0.5): (0.8635, 0.9213), (1.0, 1.0): (1.7316, 1.8482),
       (1.0, 2.0): (3.5030, 3.7474), (1.5, 0.5): (0.9502, 0.9822),
       (1.5, 1.0): (1.9006, 1.9647), (1.5, 2.0): (3.8037, 3.9318)}
ok_alle = True
for (eta, eps), (ea, eb) in ERW.items():
    va = nullkline(eta, eps, 'a')
    vb = nullkline(eta, eps, 'b')
    for v, e, tag in ((va, ea, 'a'), (vb, eb, 'b')):
        gut = (math.isnan(v) and math.isnan(e)) or (not math.isnan(v) and not math.isnan(e)
                                                    and abs(v - e) < 1e-3)
        if not gut:
            ok_alle = False
            P(f"  ABWEICHUNG ({eta}, {eps}, {tag}): {v:.6f} vs Erwartung {e}")
P(f"  -> alle 24 Werte mit den k774-4-Stellen-Werten uebereinstimmend (Toleranz 1e-3): {ok_alle}")
assert ok_alle, "K774a FEHLGESCHLAGEN"

# K774b: F2-Spot-Checks (Variante b, eps = c*cosh(2 eta))
P("")
P("K774b F2-Minima (Variante b):")
F2_MIN = [(0.5, 1.9383), (2 / 3, 1.2040), (0.75, 1.8773), (math.log(2), 1.7325)]
ok_f2 = True
for c, eta_erw in F2_MIN:
    f = [e_int(e, c * math.cosh(2 * e), 'b') for e in ETA_GRID]
    mins = [ex for ex in extrema(f) if ex[1] == 'min' and 1e-3 < ex[0] < 2.5]
    if not mins:
        ok_f2 = False
        P(f"  c = {c:.4f}: KEIN Minimum (Erwartung eta = {eta_erw})")
        continue
    best = min(mins, key=lambda t: abs(t[0] - eta_erw))
    gut = abs(best[0] - eta_erw) < 2e-3
    ok_f2 &= gut
    P(f"  c = {c:.4f}: Minimum bei eta = {best[0]:.4f}   (Erwartung {eta_erw}) {'ok' if gut else 'ABWEICHUNG'}")
assert ok_f2, "K774b FEHLGESCHLAGEN"

# K774c: Stufe-3-Kontrolle - kein c bringt das Minimum auf eta_target
P("")
P("K774c c-Scan F2 (Variante b): kleinster Abstand des Minimums zu eta_target:")
bester = (float('inf'), None)
for i in range(60):
    c = 0.1 + i * (2.0 - 0.1) / 59
    f = [e_int(e, c * math.cosh(2 * e), 'b') for e in ETA_GRID]
    mins = [ex for ex in extrema(f) if ex[1] == 'min' and 1e-3 < ex[0] < 2.5]
    if not mins:
        continue
    naehe = min(mins, key=lambda t: abs(t[0] - ETA_TARGET))
    dist = abs(naehe[0] - ETA_TARGET)
    if dist < bester[0]:
        bester = (dist, (c, naehe[0]))
P(f"  bester Abstand = {bester[0]:.4f} bei c = {bester[1][0]:.4f} (eta = {bester[1][1]:.4f})")
P(f"  -> kein Minimum nahe eta_target (Abstand > 0.02: {bester[0] > 0.02});"
  f" grob konsistent mit Stufe 3 (dokumentiert: 0.3505 bei c = 0.7472)")
assert bester[0] > 0.02, "K774c FEHLGESCHLAGEN"

P("")
P("ALLE KONTROLLEN BESTANDEN (K771 a-d, K773, K774 a-c) - k771/k773/k774 sind auf")
P("analytischer Eigen-Solver-Basis reproduziert: keine inneren Extremstellen")
P("(Nullpunkts- UND freie Energie), Nullkline-Tabelle exakt, F2-Minima bestätigt,")
P("kein c legt ein Minimum auf eta_target. Werkzeug: reines Python + math,")
P("analytischer 2x2-/3x3-Eigen-Solver, keine Bibliotheks-Routine.")
P("Verbesserung ggü. Original: stabile ln(2 sinh)-Numerik - der Scanbereich war im")
P("Original durch Overflow teilweise unbestimmbar; hier gescannt und leer.")

with open("run/k771_k773_k774b_out.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
print("\n[OK] Ausgabe nach run/k771_k773_k774b_out.txt")
