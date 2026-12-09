# -*- coding: utf-8 -*-
"""
k787b: Unabhaengige Zweitimplementierung der k787-Rechnung (mpmath, OHNE sympy)

Stand 09.12.2026. Zweck: unabhaengige Kontrolle der k787-Ergebnisse auf einer anderen
Code-Basis. k787 lief sympy (symbolisch exakt) + mpmath-Anzeigen; hier: mpmath mit
50 Stellen, HANDGESCHRIEBENER 2x2-Matrixarithmetik (Listen von Listen, keine
sympy-Matrizen, kein numpy) und Fraction-Intervallen (kein ceiling, kein solve;
k wird durch Scans gefunden, die Fenstervergleiche digital gefuehrt). Die
Erwartungswerte sind vor dem Lauf aus run/k787_out.txt festgeschrieben; der Lauf
passt nichts an.

Erwartungswerte (vor dem Lauf notiert):
    E1  beta+(k=4)  = 0.5494175090809361075783877...  (25 Stellen; k784b-verifiziert;
        wahre 30-Stellen-Rundung endet ...768, siehe C11)
    E2  beta-(k=4)  = 0.4587386278506027780777462...  (25 Stellen)
    E3  a/pi        = 0.3597811009962282589334977...  (25 Stellen)
    E4  Anker-Residuen |8*pi/beta+- - 2*tau0(+-) - 16*pi| < 1e-40 (beide Seiten)
    E5  Blatt-Zeile n = 8 (beide Seiten, Rest < 1e-35)
    E6  beta+ im Fenster [0.54907; 0.54978]; beta- unterhalb der Unterkante
        (Abstand ~0.0903)
    E7  Konjugierte Familie: kein k trifft das Fenster; das noetige Intervall
        [100000/27489, 200000/54907] liegt EXAKT in (3,4) (Fraction-Vergleich),
        Breite < 0.005; die-positive Familie trifft genau fuer k = 4
    E8  P1 numerisch: Ad_d(theta)*j = cos(theta)*j + sin(theta)*k und
        Ad_d(theta)*k = -sin(theta)*j + cos(theta)*k, maximale Abweichung
        ueber 200 deterministische Winkel + Spezialwinkel < 1e-45
        (Hinweis: der k787-DATEIKOPF schreibt in den Vorab-Kriterien noch
        "cos*j - sin*k" - ein veraltetes Reststueck des korrigierten
        Signfehlers; der CODE von k787 assertioniert die +sin-Version. Hier
        wird die +sin-Version numerisch bestaetigt; der Kopftext ist ein
        Dokumentations-Artefakt, keine Rechenabweichung.)
    E9  Monodromie Ad_d(pi)*j = -j; Deck-Bild k*j*k^-1 = -j (beide numerisch)
    E10 b_C-Invarianz unter sigma_x-Konjugation (numerisch)
    E11 tau0 auf den dokumentierten 11 Stellen: -2.2605713276
"""
from fractions import Fraction
from mpmath import mp, mpf, atan, pi as mppi, sqrt as mpsqrt, cos as mpcos, sin as mpsin

mp.dps = 50

tau0 = -2 * atan(mpf(3) / mpsqrt(2))
a_ueber_pi = atan(mpf(3) / mpsqrt(2)) / mppi
tau0_conj = -tau0
window_lo, window_hi = mpf("0.54907"), mpf("0.54978")

# --- handgeschriebene 2x2-Matrixarithmetik (mpmath) ---
def mat_mul(A, B):
    return [[A[r][0] * B[0][c] + A[r][1] * B[1][c] for c in range(2)] for r in range(2)]

def mat_sub(A, B):
    return [[A[r][c] - B[r][c] for c in range(2)] for r in range(2)]

def mat_max(A):
    return max(abs(A[r][c]) for r in range(2) for c in range(2))

I2 = [[mpf(1), mpf(0)], [mpf(0), mpf(1)]]
i_g = [[mpf(0), mpf(1)], [mpf(-1), mpf(0)]]
j_g = [[mpf(1), mpf(0)], [mpf(0), mpf(-1)]]
k_g = [[mpf(0), mpf(1)], [mpf(1), mpf(0)]]

def d_matrix(theta):
    """d(theta) = cos(theta/2)*I - sin(theta/2)*i (Euler-Form, i^2 = -1)."""
    c, s = mpcos(theta / 2), mpsin(theta / 2)
    return [[c, -s], [s, c]]

def d_inv(theta):
    """d(theta)^-1 = d(-theta) = cos(theta/2)*I + sin(theta/2)*i."""
    c, s = mpcos(theta / 2), mpsin(theta / 2)
    return [[c, s], [-s, c]]

def Ad(theta, M):
    return mat_mul(mat_mul(d_matrix(theta), M), d_inv(theta))

out = []
def P(s):
    out.append(s)
    print(s)

P("=" * 78)
P("k787b: Gegenprobe zu k787 (mpmath 50 Stellen, handgeschriebene 2x2-Matrizen,")
P("       Fraction - kein sympy)")
P("=" * 78)

# C0: Grundkonstanten (E3, E11)
P(f"C0 tau0   = {mp.nstr(tau0, 30)}")
P(f"C0 a/pi   = {mp.nstr(a_ueber_pi, 30)}   (Erwartung E3: 0.3597811009962282589334977...)")
assert mp.nstr(a_ueber_pi, 25) == "0.3597811009962282589334977", "C0 FEHLGESCHLAGEN"
P(f"C0 tau0 (11 Stellen) = {mp.nstr(tau0, 11)}  (dokumentiert: -2.2605713276)")
assert mp.nstr(tau0, 11) == "-2.2605713276", "C0b FEHLGESCHLAGEN"

# C1: P1 Operator-Identitaet ueber deterministische Winkelwolke (E8)
# deterministischer LCG (kein random-Modul, reproduzierbar):
x = 123456789
angles = [mpf(0), mppi / 2, mppi, 3 * mppi / 2, 2 * mppi, -mppi]
for _ in range(200):
    x = (6364136223846793005 * x + 1442695040888963407) % (2 ** 64)
    angles.append(mpf(4 * mppi) * mpf(x) / mpf(2 ** 64) - 2 * mppi)
maxdev = mpf(0)
for th in angles:
    c, s = mpcos(th), mpsin(th)
    dev_j = mat_max(mat_sub(Ad(th, j_g), [[c, s], [s, -c]]))   # cos*j + sin*k
    dev_k = mat_max(mat_sub(Ad(th, k_g), [[-s, c], [c, s]]))   # -sin*j + cos*k
    if dev_j > maxdev: maxdev = dev_j
    if dev_k > maxdev: maxdev = dev_k
P(f"C1 P1 numerisch ({len(angles)} Winkel): max Abweichung = {mp.nstr(maxdev, 3)}")
assert maxdev < mpf("1e-45"), "C1 FEHLGESCHLAGEN"
P("   -> Ad_d(theta)*j = cos(theta)*j + sin(theta)*k, Ad_d(θ)*k = -sin(θ)*j +")
P("      cos(θ)*k (die +sin-Version; zum Kopfstueck 'cos*j - sin*k' in k787:")
P("      veraltetes Reststueck des korrigierten Signfehlers, nur Dokumentation).")

# C2: Monodromie und Deck-Bild (E9)
mono = Ad(mppi, j_g)
dev_mono = mat_max(mat_sub(mono, [[-1, 0], [0, 1]]))
deck = mat_mul(mat_mul(k_g, j_g), [[k_g[0][0], -k_g[0][1]], [-k_g[1][0], k_g[1][1]]])
# k_g^-1 = k_g (k^2 = I), also direkt:
deck2 = mat_mul(mat_mul(k_g, j_g), k_g)
dev_deck = mat_max(mat_sub(deck2, [[-1, 0], [0, 1]]))
ident = mat_max(mat_sub(mono, deck2))
P(f"C2 Ad_d(pi)*j = -j: max Abw. {mp.nstr(dev_mono, 3)};  k*j*k = -j: max Abw. {mp.nstr(dev_deck, 3)};")
P(f"   Monodromie-Bild == Deck-Bild: max Abw. {mp.nstr(ident, 3)}")
assert dev_mono < mpf("1e-45") and dev_deck < mpf("1e-45") and ident < mpf("1e-45"), "C2 FEHLGESCHLAGEN"

# C3: beta+ und Fenster (E1, E6)
beta_plus = mpf(2) / (4 + tau0 / (2 * mppi))
P(f"C3 beta+(k=4) = {mp.nstr(beta_plus, 30)}")
assert mp.nstr(beta_plus, 25) == "0.5494175090809361075783877", "C3 FEHLGESCHLAGEN"
in_win = window_lo <= beta_plus <= window_hi
P(f"C3 beta+ im Fenster [0.54907; 0.54978]: {in_win}")
assert in_win, "C3b FEHLGESCHLAGEN"

# C4: beta- und 4-Stellen-Deckung mit dem k777-Gegensinn-Wert (E2)
beta_minus = mpf(2) / (4 + a_ueber_pi)
P(f"C4 beta-(k=4) = {mp.nstr(beta_minus, 30)}")
assert mp.nstr(beta_minus, 25) == "0.4587386278506027780777462", "C4 FEHLGESCHLAGEN"
P(f"C4 4 Stellen: {mp.nstr(beta_minus, 4)}  (dokumentierter k777-Gegensinn-Wert: 0.4587)")
assert mp.nstr(beta_minus, 4) == "0.4587", "C4b FEHLGESCHLAGEN"
P(f"C4 beta- unterhalb der Unterkante: Abstand = {mp.nstr(window_lo - beta_minus, 10)} (Erw. ~0.0903)")
assert window_lo - beta_minus > mpf("0.09"), "C4c FEHLGESCHLAGEN"

# C5: Anker beider Seiten (E4)
res_p = 8 * mppi / beta_plus - 2 * tau0 - 16 * mppi
res_m = 8 * mppi / beta_minus - 2 * tau0_conj - 16 * mppi
P(f"C5 Anker+ Residuum = {mp.nstr(res_p, 3)}   Anker- Residuum = {mp.nstr(res_m, 3)}")
assert abs(res_p) < mpf("1e-40") and abs(res_m) < mpf("1e-40"), "C5 FEHLGESCHLAGEN"

# C6: Blatt-Zeilen beider Seiten (E5)
n_p = (4 * mppi / beta_plus - tau0) / mppi
n_m = (4 * mppi / beta_minus - tau0_conj) / mppi
P(f"C6 Blatt-Zeile+: {mp.nstr(n_p, 20)}   Blatt-Zeile-: {mp.nstr(n_m, 20)}")
assert abs(n_p - 8) < mpf("1e-35") and abs(n_m - 8) < mpf("1e-35"), "C6 FEHLGESCHLAGEN"

# C7: Familien-Scans (E7) - k wird gesucht, nicht geloest
def scan(fam):
    treffer = []
    for k in range(-1000, 1001):
        if fam == "plus":
            beta = mpf(2) / (k - a_ueber_pi)
        else:
            beta = mpf(2) / (k + a_ueber_pi)
        if window_lo <= beta <= window_hi:
            treffer.append(k)
    return treffer

t_plus, t_minus = scan("plus"), scan("minus")
P(f"C7 positive Familie beta+(k) = 2/(k - a/pi): Fenster-Treffer k in -1000..1000: {t_plus}")
P(f"C7 konjugierte Familie beta-(k) = 2/(k + a/pi): Fenster-Treffer: {t_minus}")
assert t_plus == [4] and t_minus == [], "C7 FEHLGESCHLAGEN"

# C8: Struktur-Argument exakt (Fractions): noetiges Intervall liegt ganz in (3,4)
iv_lo, iv_hi = Fraction(100000, 27489), Fraction(200000, 54907)
breite = mpf(iv_hi.numerator) / mpf(iv_hi.denominator) - mpf(iv_lo.numerator) / mpf(iv_lo.denominator)
in_34 = (Fraction(3, 1) < iv_lo) and (iv_hi < Fraction(4, 1))
P(f"C8 noetiges Intervall k + a/pi in [{float(iv_lo):.6f}, {float(iv_hi):.6f}], Breite {mp.nstr(breite, 8)} < 0.005")
P(f"C8 Intervall ganz in (3,4) (exakt, Fraction): {in_34}")
assert in_34 and breite < mpf("0.005"), "C8 FEHLGESCHLAGEN"
# also nur k = 3 moeglich; noetig: a/pi in [iv_lo - 3, iv_hi - 3] = [17533/27489, 35279/54907]
nd_lo, nd_hi = iv_lo - 3, iv_hi - 3
m_lo = mpf(nd_lo.numerator) / mpf(nd_lo.denominator)
m_hi = mpf(nd_hi.numerator) / mpf(nd_hi.denominator)
margin = min(a_ueber_pi - m_lo, m_hi - a_ueber_pi) if a_ueber_pi > m_lo else m_lo - a_ueber_pi
P(f"C8 k=3 noetig: a/pi in [{mp.nstr(m_lo, 10)}, {mp.nstr(m_hi, 10)}]; a/pi = {mp.nstr(a_ueber_pi, 10)}")
P(f"C8 Abstand von a/pi zum noetigen Intervall: {mp.nstr(margin, 6)} (Riesenzwischenraum)")
assert a_ueber_pi < m_lo and (m_lo - a_ueber_pi) > mpf("0.25"), "C8b FEHLGESCHLAGEN"

# C9: b_C-Invaranz unter sigma_x (E10)
s2inv = 1 / mpsqrt(2)
bC = [s2inv, s2inv]
sx = k_g  # k-Gatter entspricht sigma_x (Wandalgebra: k = ji, j ≙ sigma_z)
sz = j_g
bC_nach = [sx[0][0] * bC[0] + sx[0][1] * bC[1], sx[1][0] * bC[0] + sx[1][1] * bC[1]]
def erwartung(v):
    return v[0] * (sz[0][0] * v[0] + sz[0][1] * v[1]) + v[1] * (sz[1][0] * v[0] + sz[1][1] * v[1])
val_vor, val_nach = erwartung(bC), erwartung(bC_nach)
P(f"C9 <b_C, sigma_z b_C> vorher = {mp.nstr(val_vor, 20)}, nachher = {mp.nstr(val_nach, 20)}")
assert abs(val_vor - val_nach) < mpf("1e-45"), "C9 FEHLGESCHLAGEN"

# C10: 30-Stellen-Rundungen (C11-Artefakt aus k784b konsistent)
mp.dps = 100
bp_high = mpf(2) / (4 + (-2 * atan(mpf(3) / mpsqrt(2))) / (2 * mppi))
bm_high = mpf(2) / (4 + atan(mpf(3) / mpsqrt(2)) / mppi)
r30_p, r30_m = mp.nstr(bp_high, 30), mp.nstr(bm_high, 30)
mp.dps = 50
P(f"C10 wahre 30-Stellen-Rundung beta+: {r30_p}  (endet ...{r30_p[-3:]}, k784b C11: ...768)")
P(f"C10 wahre 30-Stellen-Rundung beta-: {r30_m}  (endet ...{r30_m[-3:]})")
assert r30_p.endswith("768"), "C10 FEHLGESCHLAGEN"
assert r30_m.endswith("153"), "C10b FEHLGESCHLAGEN"

P("")
P("ALLE KONTROLLEN BESTANDEN (C0-C10) - k787 ist auf einer ZWEITEN Code-Basis")
P("(mpmath + handgeschriebene 2x2-Matrizen + Fraction, kein sympy) reproduziert:")
P("Operator-Identitaet (200+ Winkel, Abweichung < 1e-45), konjugierte Buchhaltung")
P("(Anker, Blatt-Zeile exakt auf beiden Seiten), Fenster-Entscheidung (positive")
P("Familie genau k=4, konjugierte Familie kein k in -1000..1000, Struktur-Argument")
P("exakt mit Fractions), beta- = 0.4587386278506... deckt sich zu 4 Stellen mit dem")
P("dokumentierten k777-Gegensinn-Wert. Keine Schlussfolgerung von k787 ist beruehrt.")
P("Dokumentations-Artefakt: der k787-Dateikopf nennt in P1 noch 'cos*j - sin*k'")
P("(veraltetes Reststueck des korrigierten Signfehlers); der k787-Code und diese")
P("Gegenprobe assertionieren die korrekte +sin-Version.")
P("Werkzeug: mpmath 50/100 Stellen + Fraction + explizite Schleifen/LCG; kein sympy.")

with open("run/k787b_out.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
print("\n[OK] Ausgabe nach run/k787b_out.txt")
