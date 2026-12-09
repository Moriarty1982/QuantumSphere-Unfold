# -*- coding: utf-8 -*-
"""
k784c: Forensik zum k784b-C11-Rundungsartefakt (Frage: rettet 'bankers rounding'?)

Stand 09.12.2026. Anlass: Nutzerfrage, ob das C11-Artefakt (sympy N(,30) druckte
beta ...4769 statt ...4768) an der Rundungsregel liegen koennte - 'bankers
rounding' (half-to-even) unterscheidet sich von half-up naemlich genau am
exakten Tie. Das wird hier gemessen, nicht behauptet.

Methode: sympy N(,30) liefert einen exakten Binaer-Float; dessen exakter
Dezimalwert (Fraction aus Rational(Float)) wird am Rundungspunkt analysiert
(Tie oder Rauschen?) und allen Rundungsregeln unterworfen. Plus Sweep
n = 18..35 ueber vier Projektkonstanten (beta, d, tau0, a/pi).

Vorab-Erwartungen (aus der Tie-Hypothese und der Vorlauf-Messung, vor dem
endgueltigen Lauf notiert):
    F1  Artefakt reproduziert: N(beta,30) endet ...4769
    F2  Wahrheit zweifach gestuetzt: mpmath dps300 und sympy N(,80) deckungsgleich
    F3  Gespeicherter Float KEIN exakter Tie: wahre Ziffer 31 = 4 (...4908),
        gespeichert ...5020... - Binaerquantisierung schob den Rest UEBER den Tie
    F4  Alle Nearest-Regeln (half_up, half_even=bankers, half_down) drucken
        ...4769; nur Abschneiden (down) gaebe ...4768
    F4b Mit Schutzstellen (N(,31..33)) erscheint die korrekt gerundete Wahrheit
        (n=31 endet ...47685 - korrekt, weil die wahre Ziffer 32 = 9 aufrundet)
    F5  Sweep 72 Faelle: 2 Abweichungen (beta n=30; a/pi n=21 - zweiter Fund),
        bankers haette 0 davon gerettet
    F6  numpy: np.round ist bereits half-even; float64/longdouble tragen nur
        ~16/~19 Stellen - 30 Stellen dort unerreichbar, regelunabhaengig

Umgebung: sympy 1.14.0, mpmath 1.3.0, numpy 2.5.2, Python unter Windows.
"""
from fractions import Fraction
import mpmath
from mpmath import mp, mpf, atan, pi as mppi, sqrt as mpsqrt, log as mplog
import sympy
from sympy import N, Rational, S, pi, atan, sqrt, log

OUT = []
def P(s):
    OUT.append(s)
    print(s)

TEN = Fraction(10)

def leading_exp(x):
    # e mit 10^e <= |x| < 10^(e+1)
    ax = abs(x)
    k = len(str(ax.numerator)) - len(str(ax.denominator)) + 1
    while TEN**(k - 1) > ax:
        k -= 1
    while TEN**k <= ax:
        k += 1
    return k - 1

def sig_round(x, n, mode):
    # rundet Fraction x exakt auf n signifikante Dezimalstellen
    # mode: down | half_down | half_even (bankers) | half_up
    sgn = 1
    if x < 0:
        sgn = -1
        x = -x
    e = leading_exp(x)
    step = TEN**(e - n + 1)
    y = x / step
    I = y.numerator // y.denominator
    frac = y - I
    if mode == 'down':
        R = I
    elif mode == 'half_down':
        R = I + 1 if frac > Fraction(1, 2) else I
    elif mode == 'half_even':
        if frac > Fraction(1, 2):
            R = I + 1
        elif frac < Fraction(1, 2):
            R = I
        else:
            R = I + 1 if I % 2 == 1 else I
    else:  # half_up
        R = I + 1 if frac >= Fraction(1, 2) else I
    if R >= TEN**n:
        e += 1
    digs = str(R).zfill(n)
    lead = e + 1
    if lead >= n:
        s = digs + '0' * (lead - n)
    elif lead <= 0:
        s = '0.' + '0' * (-lead) + digs
    else:
        s = digs[:lead] + '.' + digs[lead:]
    if sgn < 0:
        s = '-' + s
    return s, frac, e

def mpf_to_frac(x):
    # exakte dyadische Rationalzahl eines mpmath-Floats
    sign, man, exp, bc = x._mpf_
    if man == 0:
        return Fraction(0)
    if exp >= 0:
        f = Fraction(man * (2 ** exp))
    else:
        f = Fraction(man, 2 ** (-exp))
    return -f if sign else f

# ---------- exakte symbolische Werte (wie k784/k790) ----------
tau0_s = -2 * atan(S(3) / sqrt(2))
beta_s = 2 / (4 + tau0_s / (2 * pi))
d_s = log(3) / 2
a_over_pi_s = -tau0_s / (2 * pi)

# ---------- F1: Artefakt reproduzieren ----------
s30 = str(N(beta_s, 30))
P('F1  N(beta,30) = ' + s30)
P('    endet ...4769 (Artefakt reproduziert): ' + str(s30.endswith('4769')))
assert s30.endswith('4769'), 'F1 FEHLGESCHLAGEN: Artefakt nicht reproduziert'
P('')

# ---------- F2: wahre Stellen, zwei unabhaengige Quellen ----------
mp.dps = 300
tau0m = -2 * atan(mpf(3) / mpsqrt(2))
betam = mpf(2) / (4 + tau0m / (2 * mppi))
truthv = mpf_to_frac(betam)
true40 = mp.nstr(betam, 40)
s80 = str(N(beta_s, 80))
P('F2  mpmath dps300, 40 Stellen: ' + true40)
P('    sympy N(,80) deckungsgleich (erste 36 Zeichen): ' + str(s80[:36] == true40[:36]))
assert s80[:36] == true40[:36], 'F2 FEHLGESCHLAGEN: Quellen widersprechen sich'
P('')

# ---------- F3: exakter Wert des gespeicherten N(,30)-Floats ----------
f30 = N(beta_s, 30)
rat = Rational(f30)
fr = Fraction(int(rat.p), int(rat.q))
P('F3  gespeicherter Float hinter N(,30):')
P('    _prec (bits) = ' + str(f30._prec) + '   _mpf_ = ' + str(f30._mpf_))
dig, _, _ = sig_round(fr, 45, 'down')
P('    exakter Dezimalwert, 45 Ziffern: ' + dig)
P('    Ziffern 26-34: ' + dig[27:35] + '   (wahr: 047684908, Ziffer 31 = 4)')
err = (fr - truthv) * TEN**31
P('    Abweichung von der Wahrheit, in Einheiten von 1e-31: ' + str(float(err)))
k30 = leading_exp(fr)
y = fr / TEN**(k30 - 30 + 1)
I = y.numerator // y.denominator
frac = y - I
P('    Abstand zum exakten Tie (frac - 1/2), in Einheiten von 1e-31: '
  + str(float((frac - Fraction(1, 2)) * TEN**31)))
P('    exakter Tie (frac == 1/2)? ' + str(frac == Fraction(1, 2)))
assert frac != Fraction(1, 2), 'F3 FEHLGESCHLAGEN: doch ein Tie-Fall'
assert frac > Fraction(1, 2), 'F3 FEHLGESCHLAGEN: Rest liegt unter dem Tie'
assert dig[32] == '5', 'F3 FEHLGESCHLAGEN: gespeicherte Ziffer 31 anders als erwartet'
P('')

# ---------- F4: Rundungsregeln am gespeicherten Wert ----------
P('F4  30 signifikante Stellen des GESPEICHERTEN Werts unter verschiedenen Regeln:')
res = {}
for mode in ('down', 'half_down', 'half_even', 'half_up'):
    s, _, _ = sig_round(fr, 30, mode)
    res[mode] = s
    P('    {0:10s} -> ...{1}'.format(mode, s[-6:]))
P('    sympy druckte:           ...' + s30[-6:])
assert res['half_up'].endswith('4769') and res['half_even'].endswith('4769') \
    and res['half_down'].endswith('4769'), 'F4 FEHLGESCHLAGEN'
assert res['half_even'] == s30, 'F4 FEHLGESCHLAGEN: bankers druckte anders als sympy'
assert res['down'].endswith('4768'), 'F4 FEHLGESCHLAGEN: down anders als erwartet'
P('')

# ---------- F4b: mit Schutzstellen erscheinen die wahren Ziffern ----------
P('F4b  N(beta,n) fuer n = 31, 32, 33 (Schutzstellen heilen das Artefakt):')
for m in (31, 32, 33):
    sm = str(N(beta_s, m))
    t, _, _ = sig_round(truthv, m, 'half_even')
    P('    n={0:2d}: {1}   korrekt gerundet: {2}   gleich: {3}'.format(m, sm, t, str(sm == t)))
    assert sm == t, 'F4b FEHLGESCHLAGEN bei n=' + str(m)
P('')

# ---------- F5: Sweep n=18..35, vier Konstanten ----------
P('F5  Sweep: weicht N(,n) ab, und haette half-even (bankers) es gerettet?')
consts = [
    ('beta', beta_s, betam),
    ('d', d_s, mplog(3) / 2),
    ('tau0', tau0_s, tau0m),
    ('a/pi', a_over_pi_s, -tau0m / (2 * mppi)),
]
n_mismatch = 0
n_bankers_rettet = 0
for name, expr, mval in consts:
    truth_c = mpf_to_frac(mval)
    for n in range(18, 36):
        got = str(N(expr, n))
        t, _, _ = sig_round(truth_c, n, 'half_even')
        if got != t:
            n_mismatch += 1
            f = N(expr, n)
            ratn = Rational(f)
            frn = Fraction(int(ratn.p), int(ratn.q))
            s_he, _, _ = sig_round(frn, n, 'half_even')
            if s_he == t:
                n_bankers_rettet += 1
            P('    {0:5s} n={1:2d}: N druckt {2}  wahr {3}  bankers rettet: {4}'.format(
                name, n, got, t, str(s_he == t)))
P('    Summe: {0} Abweichungen von der Wahrheit; bankers haette {1} gerettet'.format(
    n_mismatch, n_bankers_rettet))
assert n_mismatch == 2, 'F5 FEHLGESCHLAGEN: Abweichungszahl anders (sympy-Version?)'
assert n_bankers_rettet == 0, 'F5 FEHLGESCHLAGEN: bankers haette doch gerettet'
P('')

# ---------- F6: numpy-Kontext ----------
import numpy as np
b64 = np.float64('0.5494175090809361075783877047684908')
P('F6  numpy: np.round ist standardmaessig half-even (bankers):')
P('    kuerzeste exakte Darstellung von float64(beta): '
  + np.format_float_positional(b64, unique=True, trim='0'))
P('    np.round(b64, 30) == b64: ' + str(np.round(b64, 30) == b64))
bld = np.longdouble('0.5494175090809361075783877047684908')
P('    longdouble auf 22 Dezimalstellen erzwungen: '
  + np.format_float_positional(bld, precision=22, unique=False, fractional=True, trim='k'))
assert np.round(b64, 30) == b64, 'F6 FEHLGESCHLAGEN'
P('')
P('ALLE KONTROLLEN BESTANDEN - C11-Artefakt erklaert: kein Tie-Fall, sondern')
P('Binaerquantisierung des 103-Bit-Speicherwerts knapp UEBER dem Tie (+0,002')
P('Stellenwerte); bankers (half-even) rettet 0 von 2 Faellen. Hebel: Schutzstellen')
P('(N(,60), mpmath hohe dps, Fraction), nicht die Rundungsregel.')

with open('run/k784c_out.txt', 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('\n'.join(OUT) + '\n')
