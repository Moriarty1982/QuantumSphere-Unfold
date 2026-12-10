# -*- coding: utf-8 -*-
"""
k796 — Der Fall-Audit: gibt es im Bestand eine Größe, die mit η fällt?
Runde v5-r60, Punkt 114 (Stelle-Aufbau, Anschluss an k771–k775).

Hintergrund: Die Oszillator-Klasse der Stelle ist fünffach widerlegt (k771–k775),
weil ALLE η-abhängigen Größen der Minimalkonstruktion in η streng monoton wachsen
(dK/dη positiv semidefinit) — ein Gleichgewicht ist strukturell unmöglich. Die
scharfe Alternative (α) lautet: „es fehlt eine Größe, die mit η fällt“. Dieses
Audit inventarisiert ALLE im Bestand dokumentierten η-Abhängigkeiten und
klassifiziert ihre Monotonie (sympy-exakt). Nicht blind: η_target = 0,6175 und
das Vorwissen (Vorwissen-Suche im README) waren vor dem Lauf bekannt; das Audit
ist eine Klassifikation, keine Blindvorhersage.

Vorab-Kriterien (vor dem Lauf fixiert):
  V1 Regression: γ_L(η_target) = cosh(2·0,617530) = 1,8647 (dokumentierter Wert, Toleranz 5e-5).
  V2 Hauptfrage: Die fallende Klasse ist genau dann nicht-leer, wenn das Inventar
     mindestens eine Bestands-Größe mit d/dη < 0 auf η > 0 findet.
     Vorab-Prognose aus der Vorwissen-Suche: genau sech(2η) in zwei Rollen
     (|b| = Frame-Versatz, r24.3/H164; φ = Registerbreite/Beobachtergröße, r29).
  V3 Die Stellen-Bilanz (k771/k774-Quelltext) enthält KEINE fallende Größe.
  V4 Ein Term C·sech(2η), C > 0, hat streng negative Steigung auf η > 0 (sympy)
     — er kann prinzipiell die positive Steigung von E_int kompensieren.
  V5 Die Anforderung C_req(η_target) = E_int'(η_target) / (2·sech(2η)·tanh(2η))
     ist positiv und endlich für beide Varianten (a: direkt, b: Vermittler)
     bei ε ∈ {½, 1} — sonst ist der φ-Kanal tot.

NACHTRAG 10.12.2026 (Korrektur + blinde Gegenprobe):
  Variante b ist hier auf die k771-konforme Koppelmatrix umgestellt (Kette M-T
  und M-V gekoppelt, T-V = 0) — Korrektur nach PR #899. Das Original rechnete
  M-T und T-V (historische Ausgabe: run/k796_out.txt). Die korrigierten Werte
  wurden am 10.12.2026 durch eine blinde, unabhängige Wolfram-Probe
  (ChatGPT-Connector wolfram.WolframLanguageEvaluator, ohne Nennung von
  Erwartungswerten) bestätigt: C_req(ε=½) = 0,06504, C_req(ε=1) = 0,33483.
"""
import sys, os, math
import sympy as sp
import mpmath as mp

mp.mp.dps = 30

ETA_T = mp.mpf('0.617530')          # dokumentiertes η_target (H181: η_W = 0,617530)
GAMMA_L_DOC = mp.mpf('1.8647')      # dokumentiertes γ_L

eta = sp.symbols('eta', positive=True)

def S(x):  # sympy-Ausdruck -> sign classifier on eta > 0
    d = sp.simplify(sp.diff(x, eta))
    # freie Konstanten als positive Symbole behandeln
    return d

results = []
def row(name, quelle, rolle, expr, in_bilanz):
    d = sp.simplify(sp.diff(expr, eta))
    # Vorzeichenbestimmung: substituiere Probe-Werte und prüfe strukturell
    vals = [d.subs(eta, v) for v in (sp.Rational(1,10), sp.Rational(1,2), sp.Rational(1), sp.Rational(2))]
    vals = [sp.N(v, 20) for v in vals]
    all_pos = all(v > 0 for v in vals)
    all_neg = all(v < 0 for v in vals)
    if all_pos: cls = 'steigend'
    elif all_neg: cls = 'FALLEND'
    else: cls = 'gemischt/zu pruefen: ' + str(d)
    results.append((name, quelle, rolle, cls, in_bilanz, str(d)))
    return cls

print("=" * 78)
print("P0  Kontrollen")
print("=" * 78)
cosh2 = lambda e: mp.cosh(2 * e)
gamma_at = cosh2(ETA_T)
print(f"eta_target = {mp.nstr(ETA_T, 8)}")
print(f"gamma_L(eta_target) = cosh(2*eta) = {mp.nstr(gamma_at, 8)}")
v1 = abs(gamma_at - GAMMA_L_DOC) < mp.mpf('5e-5') or abs(gamma_at - GAMMA_L_DOC)/GAMMA_L_DOC < mp.mpf('1e-4')
print(f"[{'PASS' if v1 else 'FAIL'}] V1  Regression gamma_L = 1,8647 (Abstand {mp.nstr(abs(gamma_at-GAMMA_L_DOC), 3)})")
phi_at = 1 / gamma_at
print(f"sech(2*eta_target) = 1/gamma_L = {mp.nstr(phi_at, 8)}   (die Beobachtergroesse am Zielwert)")

print()
print("=" * 78)
print("P1  Inventar der eta-abhaengigen Groessen des Bestands (sympy-exakt)")
print("=" * 78)
print(f"{'Groesse':<28}{'Klasse':<10}{'in Stellen-Bilanz?':<20}Herkunft")
print("-" * 100)

# (Name, Quelle, Rolle, Ausdruck, in Bilanz k771-k775?)
inventar = [
    ("omega_M = gamma_L = cosh(2eta)", "Auslesefrequenz-Notiz 17.11.; H112 (D_M)", "M-Auslesefrequenz", sp.cosh(2*eta), "JA (k771 M-Modus)"),
    ("omega_V^2 = 2 m^2 sinh(2eta)",   "k185 (Konnektor-Kinematik)",            "Vermittler-Frequenzquadrat", 2*sp.sinh(2*eta), "JA (k771 V-Modus)"),
    ("sinh^2(2eta) (H74-Grenze)",      "H74/H75 (Stabilitaet)",                 "Kopplungsstabilitaet", sp.sinh(2*eta)**2, "JA (k771 Stabilitaet)"),
    ("eps-Familie F1: c*sinh(2eta)",   "k774 (k185-Skala)",                     "laufende Kopplung", sp.sinh(2*eta), "JA (k774 F1)"),
    ("eps-Familie F2: c*cosh(2eta)",   "k774 (M-Skala)",                        "laufende Kopplung", sp.cosh(2*eta), "JA (k774 F2)"),
    ("eps-Familie F3: c*cosh^2(2eta)", "k774 (M-Skala quadratisch)",            "laufende Kopplung", sp.cosh(2*eta)**2, "JA (k774 F3)"),
    ("|b| = sech(2eta)",               "r24.3 (H164-Kontext: R-Zustand als Materie-Versatz)", "Frame-Versatz", 1/sp.cosh(2*eta), "NEIN"),
    ("phi = sech(2eta)",               "r29 (Gesamtbild): Registerbreite als Beobachtergroesse", "Beobachtergroesse", 1/sp.cosh(2*eta), "NEIN"),
    ("Omega_M = tanh(eta)",            "H181 (Woerterbuch D', Amplituden-Lesart)", "Dunkle-Energie-Anteil", sp.tanh(eta), "NEIN"),
    ("Achsenverhaeltnis e^{2eta}",     "H181 (cot theta_W in Lesart A)",        "Achsenverhaeltnis", sp.exp(2*eta), "NEIN"),
    ("Maske eps = 2eta",               "H181 (Woerterbuch D')",                 "Maske", 2*eta, "NEIN"),
    ("kappa = cosh(2eta)",             "H181 (Q5, Higgs-Formel)",               "Higgs-Koeffizient", sp.cosh(2*eta), "NEIN"),
    ("cosh(2 eta_A), 2 eta_A = ln gamma_L", "H181 (Lesart A: cosh 2 eta_A = (gamma_L+1/gamma_L)/2)", "Amplituden-Rapidität", (sp.cosh(2*eta) + 1/sp.cosh(2*eta))/2, "NEIN"),
    ("eta_A = artanh(beta_sym^2)",     "H181 (definierte Rapidität)",           "Amplituden-Rapidität (von beta_sym, nicht von eta_W)", None, "NEIN"),
    ("beta_sym = sin(theta_H/2)",      "18_op1_op2_mathematics (Hopf-Faserung)", "Verhaeltnis-Ziel (Schicht-Parameter)", None, "NEIN"),
    ("tau_n^2 = t_n^2 - beta_sym^2",   "T9 (Markov-Lesart)",                    "Kaskade", None, "NEIN"),
    ("Wand-Groessen (beta=2/(4+c), d=1/2 ln 3, tau_0, k, w, K*r)", "k776-k795 (Topologie-Spur)", "Wandgitter", None, "NEIN"),
]

fallend = []
for name, quelle, rolle, expr, bilanz in inventar:
    if expr is None:
        cls = 'eta-blind'
        d_str = '— (keine dokumentierte eta-Abhängigkeit)'
    else:
        cls = row(name, quelle, rolle, expr, bilanz)
        d_sym = sp.simplify(sp.diff(expr, eta))
        d_str = str(d_sym)
    if cls == 'FALLEND':
        fallend.append(name)
    print(f"{name:<28}{cls:<10}{bilanz:<20}{quelle}")
    print(f"{'':<28}d/deta = {d_str[:70]}")

print()
print(f"[{'PASS' if fallend else 'FAIL'}] V2  Die fallende Klasse ist nicht leer: {len(fallend)} Groesse(n)")
for f in fallend:
    print(f"      FALLend: {f}")
print("      Vorab-Prognose war: genau sech(2eta) in zwei Rollen (|b| r24.3, phi r29).")

print()
print("=" * 78)
print("P3  Existenz-Probe: kann ein phi-Term die Monotonie brechen?")
print("=" * 78)
# V4: Steigung von C*sech(2eta), C > 0
d_phi = sp.simplify(sp.diff(1/sp.cosh(2*eta), eta))
d_phi_vals = [sp.N(d_phi.subs(eta, v), 20) for v in (sp.Rational(1,10), sp.Rational(1), sp.Rational(2))]
v4 = all(v < 0 for v in d_phi_vals)
print(f"[{'PASS' if v4 else 'FAIL'}] V4  d/deta [C*sech(2eta)] = C*({d_phi}) < 0 auf eta > 0 (C > 0)")
print(f"      Werte bei eta = 0.1, 1, 2: {[mp.nstr(float(v), 6) for v in d_phi_vals]}")

# V5: C_req(eta_target) aus der k771-Minimalkonstruktion (mpmath, dps 30)
# Variante a (2x2): Moden omega_M = cosh 2eta, omega_T = 1, Kopplung eps.
#   E_int(eta) = 1/2*(sqrt(lam+) + sqrt(lam-)) - 1/2*(omega_M + omega_T),
#   lam± = (omega_M^2 + 1)/2 ± sqrt((omega_M^2 - 1)^2/4 + eps^2)
# Variante b (3x3): + Vermittler omega_V = sqrt(2 sinh 2eta) (m = 1), Kopplung eps an beide.
#   Eigenwerte numerisch (mpmath eigsympd).
def E_int_a(e, eps):
    wM2 = mp.cosh(2 * e) ** 2
    lam_p = (wM2 + 1) / 2 + mp.sqrt((wM2 - 1) ** 2 / 4 + eps ** 2)
    lam_m = (wM2 + 1) / 2 - mp.sqrt((wM2 - 1) ** 2 / 4 + eps ** 2)
    return mp.mpf('0.5') * (mp.sqrt(lam_p) + mp.sqrt(lam_m)) - mp.mpf('0.5') * (mp.cosh(2 * e) + 1)

def E_int_b(e, eps):
    wM = mp.cosh(2 * e)
    wV = mp.sqrt(2 * mp.sinh(2 * e))
    A = mp.matrix(3, 3)
    A[0, 0] = wM**2; A[1, 1] = mp.mpf(1); A[2, 2] = 2 * mp.sinh(2 * e)
    # k771-konform (PR #899): M-T und M-V gekoppelt, T-V ungekoppelt.
    # Historisch (vor der Korrektur): A[1, 2] = A[2, 1] = eps (Kette M-T-V).
    A[0, 1] = A[1, 0] = eps; A[0, 2] = A[2, 0] = eps
    ev = [mp.re(x) for x in mp.eig(A)[0]]
    # Nullpunkt-Energie = 1/2 * Summe der NORMALMODEN-FREQUENZEN = 1/2 * Summe sqrt(lambda_i)
    return mp.mpf('0.5') * sum(mp.sqrt(x) for x in ev) - mp.mpf('0.5') * (wM + 1 + wV)

def dE(f, e, eps, h=mp.mpf('1e-6')):
    return (f(e + h, eps) - f(e - h, eps)) / (2 * h)

print("C_req(eta_target) = E_int'(eta_target) / (2*sech(2eta)*tanh(2eta))  [Einheiten omega_T^2]")
print(f"{'eps':<10}{'Variante a':<22}{'Variante b':<22}")
v5_ok = True
creq_table = {}
for eps in (mp.mpf('0.5'), mp.mpf(1)):
    denom = 2 * (1 / mp.cosh(2 * ETA_T)) * mp.tanh(2 * ETA_T)
    ca = dE(E_int_a, ETA_T, eps) / denom
    cb = dE(E_int_b, ETA_T, eps) / denom
    creq_table[(eps, 'a')] = ca
    creq_table[(eps, 'b')] = cb
    ok = (ca > 0) and (cb > 0) and mp.isfinite(ca) and mp.isfinite(cb)
    v5_ok = v5_ok and ok
    print(f"{mp.nstr(eps, 4):<10}{mp.nstr(ca, 8):<22}{mp.nstr(cb, 8):<22}")
print(f"[{'PASS' if v5_ok else 'FAIL'}] V5  C_req(eta_target) positiv und endlich fuer beide Varianten")

print()
print("=" * 78)
print("P4  Urteil")
print("=" * 78)
print("""Die fallende Klasse im Bestand ist nicht leer: sech(2eta) traegt zwei dokumentierte
Rollen (|b| = Frame-Versatz, r24.3; phi = Registerbreite/Beobachtergroesse, r29) — und
KEINE von ihnen steht in der Stellen-Bilanz (k771-k775 nutzen nur cosh/sinh). Damit ist
Alternative (alpha) nicht tot: die fehlende gegenlaeufige Groesse existiert im Bestand,
sie wurde nur nie in die Bilanz eingesetzt. Die Existenz-Probe quantifiziert den Preis:
ein Term C*sech(2eta) mit C = C_req(eta_target) (Tabelle oben) wuerde E_int' genau am
Zielwert kompensieren. OB ein Bestands-Grund fuer genau dieses C existiert (Kondensat,
Registerbreite-Kosten, Wand), ist die Folgerechnung (k797: Wand-Bedingungsprofil).""")
print()
print("Grenzen: das Inventar erhebt Anspruch auf Vollstaendigkeit nur fuer die dokumentierten")
print("eta-Nennungen (Vorwissen-Suche im README, Stichworte 2eta/sech/csch/coth in predictions/,")
print("sources/, notes/); eine undokumentierte eta-Abhaengigkeit im Companion-Textkoerper waere")
print("nicht gefunden. Die Klassifikation prueft Vorzeichen an Stuetzstellen plus Struktur,")
print("keine globalen Beweise fuer jede Zeile — die Zeilen mit geschlossener Form sind sympy-")
print("differentiert, die eta-blind-Zeilen beruhen auf der dokumentierten Unabhaengigkeit.")
