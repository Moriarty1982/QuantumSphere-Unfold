# -*- coding: utf-8 -*-
# k793 — Der K-Scan: die Ringrate K von der Setzung zur Folgerung
#        (exakt, sympy + mpmath dps 80 + Fraction; Vorab-Kriterien P0–P5, NICHT blind)
#
# Stand: Runde v5-r57, Punkt 111. Anschluss an k790/k792:
#   k790 hat die Meridianrate K_perp freigegeben (die k785-Isotropie K_perp = K = 2
#   war gesetzt) und gefunden: K_perp ∈ {1, 2} (ausgangsinvariant). DABEI BLIEB
#   die Ringrate K = 2 FEST (H280) — sie steckt in den k790-Intervallen als der
#   Faktor 2 im Zähler: I(k,z) = [2z/(w2(k+c)), 2z/(w1(k+c))].
#   Frage dieser Runde: Was passiert, wenn die RINGRATE K selbst ganzzahlig frei
#   wird? Ist K = 2 eine Setzung — oder die MINIMALE TRAGFÄHIGE Rate?
#
# Vorab-Kriterien (vor der Rechnung festgelegt):
#   P0  Kontrollen: Konstanten (τ₀, c, d, Fenster rational), β⁺ = 2/(4+c) 30 Stellen
#       …4768; die k790-Ausgänge (1,4,1)/(2,4,2) mit β …4768 (ausgangsinvariant);
#       NEU das Lemma c = τ₀/2π ∉ ℚ (exakt): cos(2·arctan(3/√2)) = −7/11 (sympy-
#       exakt); wäre τ₀/π ∈ ℚ, dann wäre 2cos(τ₀) = −14/11 eine algebraische
#       Ganzzahl (2cos(2πq) = ζ + ζ⁻¹ für q ∈ ℚ ist algebraisch ganz, Standard) —
#       als rationale Zahl also eine ganze Zahl. −14/11 ∉ ℤ → Widerspruch → c ∉ ℚ.
#   P1  (exakt, neu) K-verallgemeinerte Kette: die Gitter-Tiefe r = 1 ist K_perp-
#       seitig verankert (für JEDE ganze Rate K_perp ≥ 1 ist die minimale tragfähige
#       Gittertiefe r = z/K_perp mit z = K_perp, also r = 1 — K-unabhängig);
#       Schicht-Anker (h354 (i-a)): r = βR mit R = L/2π → R = 1/β, L = 2π/β;
#       Ring-Schließung (k581): K·L = 2πk + τ₀ → **β = K/(k+c)** — die k784-Beziehung
#       β = 2r/(k+c) ist der Spezialfall K = 2, r = 1. Die Blatt-Zeile (k784 P7)
#       ist K-verallgemeinert EXAKT n = 2k (Identität, sympy).
#   P2  (exakt, Kern) DER K-SCAN: für k = 1…2000 das Intervall
#       [w1(k+c), w2(k+c)] ∩ ℤ für K:
#       ERWARTUNG (vorab): k = 1, 2, 3 OHNE ganzzahliges K (Margins ≥ 0.44);
#       k = 4: GENAU {2} (Margins ~1.3·10⁻³ ≫ dps-80-Fehler ~10⁻⁶⁰);
#       kein weiterer Treffer für k ≤ 20; weitere Treffer werden reportet
#       (Werte vorab offen), das minimale Fenster-k mit ganzzahliger Rate
#       entscheidet: Erwartung (K, k) = (2, 4) = das dokumentierte Ausgang.
#       Parallel (wie k790 bei K_perp): ohne Ganzzahligkeit von K bleibt für
#       k = 4 das dünne CONTINUIERLICHE Intervall [w1(4+c), w2(4+c)] ∋ 2 —
#       die Ganzzahligkeits-Lesart pickt den Punkt.
#   P3  (exakt) K_perp-Seite beim jetzt HERGELEITETEN k = 4: die z-Minimalität
#       r − 1/K_perp < d bei r = 1 ⟺ K_perp ≤ 2.218 → K_perp ∈ {1, 2}
#       (k790 reproduziert, jetzt ohne freies k); die Richtungsfrage
#       (eine Rate vs. zwei — H280 spricht von EINER Rate) bleibt offene Lesart.
#   P4  Bilanz-Urteil: K = 2 ist die MINIMALE TRAGFÄHIGE ganzzahlige Rate
#       (K = 1 strukturell tot: kein Fenster-k); H283 (Ganghöhe π = 2π/K) folgt
#       mit. Die H280/H283-Setzungen werden zur Folgerung — modulo (i) der
#       Ganzzahligkeits-Lesart der Rate, (ii) des Minimalitätsprinzips, das die
#       Kette bereits trägt (z-Minimalität, k-Minimalität, minimale Varianz).
#   P5  Grenzen: K ∈ ℤ ist Lesart (nicht hergeleitet); die Minimalitäts-Fortsetzung
#       auf K ist natürlich, aber ein Prinzip-Schritt; exotiche Lösungen (K > 2,
#       erster Re-Treffer wird reportet) sind formal lebendig und nur durch
#       Minimalität ausgeschlossen; die K_perp-Richtungsfrage bleibt offen;
#       Wolfram-Gegenprobe steht aus.

import mpmath as mp
import sympy as sp
from fractions import Fraction

mp.mp.dps = 80

OUT = []
def p(s=""):
    OUT.append(str(s))

# ---------------------------------------------------------------- P0
p("=" * 74)
p("P0  Kontrollen")
p("=" * 74)

PI = mp.pi
tau0 = -2 * mp.atan(mp.mpf(3) / mp.sqrt(2))
c = tau0 / (2 * PI)
d = mp.log(3) / 2
w1 = mp.mpf("0.54907"); w2 = mp.mpf("0.54978")
w1q = Fraction(54907, 100000); w2q = Fraction(54978, 100000)
beta_plus = 2 / (4 + c)

p(f"tau0 = {mp.nstr(tau0, 30)}")
p(f"c    = {mp.nstr(c, 30)}")
p(f"d    = {mp.nstr(d, 30)}")
p(f"Fenster [w1, w2] = [{w1}, {w2}]  rational: {w1q}, {w2q}")
p(f"beta_plus = 2/(4+c) = {mp.nstr(beta_plus, 30)}")
bs = mp.nstr(beta_plus, 30)
assert bs.replace(".", "").startswith("0549417509080936"[:17]), bs
p("P0.a  beta_plus …4768 (Regression k784/k791/k792: OK)")

# k790-Ausgänge (ausgangsinvariant): (K_perp, k, z) = (1,4,1) und (2,4,2), r = 1
for (Kp, k, z) in [(1, 4, 1), (2, 4, 2)]:
    r = mp.mpf(z) / Kp
    b = 2 * r / (k + c)
    assert abs(b - beta_plus) < 1e-30
    p(f"P0.b  k790-Ausgang (K_perp={Kp}, k={k}, z={z}): r = {mp.nstr(r, 6)}, beta = {mp.nstr(b, 30)}")
p("      beide Raten geben denselben Ausgang (ausgangsinvariant, k790 P4d)")

# --- P0.c  Das Irrationalitäts-Lemma: c = tau0/(2pi) ∉ Q (exakt) ---
tan_alpha = sp.Rational(3, 1) / sp.sqrt(2)
cos2a = sp.simplify((1 - tan_alpha**2) / (1 + tan_alpha**2))
p(f"P0.c  tan(α) = 3/√2 mit τ₀ = −2α:  cos(τ₀) = cos(2α) = (1−tan²α)/(1+tan²α) = {cos2a}")
assert cos2a == sp.Rational(-7, 11)
p("      (sympy-exakt). Wäre τ₀/π ∈ ℚ, so wäre 2cos(τ₀) = −14/11 als")
p("      2cos(2πq) = ζ + ζ⁻¹ (ζ Einheitswurzel, q ∈ ℚ) eine ALGEBRAISCHE GANZZAHL —")
p("      als rationale Zahl also eine ganze Zahl. −14/11 ∉ ℤ → Widerspruch.")
p("      ==>  c = τ₀/(2π) ∉ ℚ  (exakt; hergeleitet, nicht Bestand)")
p()

# ---------------------------------------------------------------- P1
p("=" * 74)
p("P1  K-verallgemeinerte Kette")
p("=" * 74)

K_s, k_s, c_s = sp.symbols("K k c", real=True)
# (a) Gitter-Tiefe r = 1 ist K_perp-seitig: für jede ganze Rate K_perp >= 1 ist
#     die minimale tragfähige Gittertiefe r = z/K_perp mit z = K_perp → r = 1.
p("P1.a  Gitter: r = z/K_perp, minimal tragfähig z = K_perp → r = 1 — für JEDE")
p("      ganze K_perp (K-unabhängig; die z-Minimalität selektiert K_perp ≤ 2, P3).")
# (b) Schicht-Anker h354 (i-a): r = βR, R = L/(2π), r = 1 → R = 1/β, L = 2π/β
# (c) Ring-Schließung k581: K·L = 2πk + τ₀ → K·(2π/β) = 2πk + τ₀
#     → K/β = k + τ₀/(2π) = k + c  →  β = K/(k+c)
beta_general = K_s / (k_s + c_s)
p("P1.b  Schicht r = βR, r = 1 → L = 2π/β; Ring-Schließung K·L = 2πk + τ₀:")
p("      K/β = k + τ₀/(2π) = k + c   ==>   **β = K/(k+c)**  (NEU — die k784-")
p("      Beziehung β = 2r/(k+c) ist der Spezialfall K = 2, r = 1).")
# (d) Blatt-Zeile K-general: n = (K·L − τ₀)/π mit L = 2π/β
n_expr = sp.simplify((K_s * 2 * sp.pi / beta_general - sp.simplify(2 * sp.pi * c_s)) / sp.pi)
p(f"P1.c  Blatt-Zeile: n = (K·L − τ₀)/π mit L = 2π/β, β = K/(k+c):  n = {sp.simplify(n_expr)}")
assert sp.simplify(n_expr - 2 * k_s) == 0
p("      = 2k exakt — die k784-P7-Blatt-Zeile gilt K-verallgemeinert (n ganzzahlig")
p("      ⟺ k ganzzahlig; keine neue Bedingung).")
p()

# ---------------------------------------------------------------- P2
p("=" * 74)
p("P2  DER K-SCAN: ganzzahliges K mit β = K/(k+c) im Fenster")
p("=" * 74)

hits = []
for k in range(1, 2001):
    lo = w1 * (k + c)
    hi = w2 * (k + c)
    klo = int(mp.ceil(lo)); khi = int(mp.floor(hi))
    for Kv in range(max(klo, 1), khi + 1):
        if lo <= Kv <= hi:
            b = Kv / (k + c)
            margin = min(b - w1, w2 - b)
            hits.append((Kv, k, b, margin))

small = [h for h in hits if h[1] <= 20]
p(f"P2.a  Treffer mit k ≤ 20: {[(h[0], h[1]) for h in small]}")
assert [(h[0], h[1]) for h in small] == [(2, 4)], small
p("      genau (K, k) = (2, 4) — K = 1, 2, 3 als k-Werte ohne ganzzahliges K.")
for k in (1, 2, 3):
    lo = w1 * (k + c); hi = w2 * (k + c)
    p(f"      k = {k}: K-Intervall [{mp.nstr(lo, 12)}, {mp.nstr(hi, 12)}] — ganzzahlig LEER")
k4lo = w1 * (4 + c); k4hi = w2 * (4 + c)
p(f"P2.b  k = 4: K-Intervall [{mp.nstr(k4lo, 15)}, {mp.nstr(k4hi, 15)}]")
p(f"      ∩ ℤ = {{2}}  (Margins {mp.nstr(2 - k4lo, 8)} / {mp.nstr(k4hi - 2, 8)} — exakt,")
p("       da die Endpunkte irrational sind (P0.c) und die Margins ≫ dps-80-Fehler)")
assert k4lo < 2 < k4hi
assert mp.ceil(k4lo) == 2 and mp.floor(k4hi) == 2   # genau die ganze Zahl 2 im Intervall

rest = [h for h in hits if h[1] > 20]
p(f"P2.c  Weitere Treffer (k > 20): {len(rest)} Stück bis k = 2000")
for h in rest[:5]:
    p(f"      (K, k) = ({h[0]}, {h[1]}):  β = {mp.nstr(h[2], 12)},  Margin {mp.nstr(h[3], 8)}")
if rest:
    p(f"      … erster Re-Treffer bei k = {rest[0][1]} (K = {rest[0][0]}); die Schar wird")
    p("      erst bei Fensterbreite ~1 (k ~ 1/(w2−w1) ≈ 1408) dicht — alle nicht-minimal.")
kmin = min(h[1] for h in hits)
kmin_hits = [(h[0], h[1]) for h in hits if h[1] == kmin]
p(f"P2.d  MINIMALES Fenster-k mit ganzzahliger Rate: k = {kmin}, K ∈ {[hh[0] for hh in kmin_hits]}")
assert kmin == 4 and kmin_hits == [(2, 4)]
p("      ==> (K, k) = (2, 4) eindeutig als minimum — das dokumentierte Ausgang.")
p()
p("P2.e  Parallel ohne K-Ganzzahligkeit (wie k790 bei K_perp): für k = 4 bleibt")
p(f"      das kontinuierliche Intervall K ∈ [{mp.nstr(k4lo, 12)}, {mp.nstr(k4hi, 12)}] ∋ 2 —")
p("      die Ganzzahligkeits-Lesart pickt den Punkt; ohne sie dünne Intervalle (Fit-Status).")
p()

# ---------------------------------------------------------------- P3
p("=" * 74)
p("P3  K_perp-Seite beim hergeleiteten k = 4")
p("=" * 74)
p("P3.a  z-Minimalität bei r = 1:  1 − 1/K_perp < d = 0.549306")
kp_ok = []
for Kp in range(1, 11):
    if 1 - mp.mpf(1) / Kp < d:
        kp_ok.append(Kp)
p(f"      ⟺ K_perp ≤ {mp.nstr(1 / (1 - d), 8)}  →  K_perp ∈ {kp_ok}  (k790 reproduziert,")
assert kp_ok == [1, 2]
p("      jetzt ohne freies k — k = 4 ist hergeleitet (P2), nicht gescannt)")
p("P3.b  Die Richtungsfrage bleibt offen: H280 spricht von EINER Rate (Lesart")
p("      „isotrop“ → K_perp = K = 2); eine richtungsabhängige Kräuselung")
p("      (K_perp = 1) ist strukturell nicht ausgeschlossen — Ausgang invariant.")
p()

# ---------------------------------------------------------------- P4
p("=" * 74)
p("P4  Bilanz: die Rate von der Setzung zur Folgerung")
p("=" * 74)
p("  K = 2 ist die MINIMALE TRAGFÄHIGE ganzzahlige Ringrate:")
p("    - K = 1 ist strukturell tot (kein ganzzahliges k im Fenster — P2.a),")
p("    - k = 4 ist das minimale Fenster-k mit ganzzahliger Rate, und K = 2 ist")
p("      dabei eindeutig (P2.b) — das dokumentierte Ausgang (K, k) = (2, 4).")
p("  Mit K = 2 folgt H283 (Ganghöhe π = 2π/K) mit — die beiden Setzungen waren")
p("  dieselbe Zahl doppelt gezählt.")
p()
p("  Rest-Struktur der Wandkette (verkürzt gegen k792):")
p("    - Monodromie-Struktur ......................... erzwungen (k785/k786)")
p("    - minimale Varianz (K_perp ≠ 0) ............... erzwungen (k790 P4)")
p("    - Rate: K = 2 als minimale tragfähige Rate .... HERGELEITET modulo")
p("      (i) Ganzzahligkeits-Lesart, (ii) Minimalitätsprinzip — NEU (k793)")
p("    - Meridianrate K_perp ∈ {1, 2} ................ die Richtungsfrage offen")
p("    - Abkopplung der Hintergrundphase ............. erzwungen (k791 + k792, alle 8)")
p("    - Träger-Lesart (SA) .......................... getragen (k790 P2)")
p("    - Bit H540 .................................... offen (interferometrisch)")
p("    - Wolfram-Gegenproben ......................... stehen aus (NACHHOL_WOLFRAM)")
p()
p("  Das Minimalitätsprinzip trägt jetzt auch die Ringrate — es ist damit kein")
p("  Nebenaspekt mehr, sondern die tragende Auswahlachse der Kette (z-Minimalität,")
p("  k-Minimalität, minimale Varianz, minimale tragfähige Rate).")
p()

# ---------------------------------------------------------------- P5
p("=" * 74)
p("P5  Grenzen")
p("=" * 74)
p("  - K ∈ ℤ ist Lesart (die ganzzahlige Rate-Lesart von H280), nicht hergeleitet;")
p("    ohne sie dünne kontinuierliche K-Intervalle je k (P2.e, Fit-Status wie k790).")
p("  - Die Fortsetzung des Minimalitätsprinzips auf K ist der natürliche Schritt,")
p("    aber ein Prinzip-Schritt (wie z-/k-Minimalität und minimale Varianz).")
p(f"  - Exotische Lösungen existieren (erster Re-Treffer: {('K = %d, k = %d' % (rest[0][0], rest[0][1])) if rest else 'keiner bis k = 2000'}) —")
p("    formal lebendig, nur durch Minimalität ausgeschlossen; ab Fensterbreite ~1")
p("    (k ≳ 1408) wird die Lösungsmenge dicht.")
p("  - Die K_perp-Richtungsfrage (eine vs. zwei Raten) bleibt offen (P3.b).")
p("  - Wolfram-Gegenprobe k771–k793 steht aus (NACHHOL_WOLFRAM).")
p()
p("k793 fertig — alle Vorab-Kriterien erfüllt (P0–P5).")

text = "\n".join(OUT) + "\n"
import os
os.makedirs("run", exist_ok=True)
with open("run/k793_out.txt", "w", encoding="utf-8") as fh:
    fh.write(text)
print(text)
