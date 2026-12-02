#!/usr/bin/env python3
"""k584 / H356: Ist die zweite Zaehlregel der Hilbert-Shift des HC?
Teile A-D wie in Vorab_H356_Zaehlregel_HC_Shift.md. Aufruf: python3 k584_test_h356.py > k584_out.txt
"""
import sympy as sp
import mpmath as mp

mp.mp.dps = 30
KMAX = 400

print("k584 / H356: zweite Zaehlregel als Hilbert-Shift des HC")
print("=" * 70)

# ---------------- Teil A (nicht blind, exakt) ----------------
print("\nTeil A (nicht blind, exakt)")
x, m, k = sp.symbols('x m k', positive=True)
S_glatt = sp.summation(2 * x**(k + 1), (k, 1, sp.oo))
S_glatt_geschl = sp.simplify(2 * x**2 / (1 - x))
print("A1: Summe 2 x^(k+1), |x|<1, geschlossen:", S_glatt_geschl)
print("A1: Loesungen von 2x^2/(1-x) = 1:", sp.solve(sp.Eq(2 * x**2 / (1 - x), 1), x))
a = (1 + m) / 2
b = (1 - m) / 2
S_schief = sp.simplify(a**2 / (1 - a) + b**2 / (1 - b))
rest = sp.simplify(S_schief - (4 / (1 - m**2) - 3))
print("A2: schiefe Kette, Summe (a^(k+1)+b^(k+1)) =", sp.factor(S_schief))
print("A2: Rest gegen 4/(1-m^2) - 3:", rest)
mm = sp.symbols('mm', real=True)
print("A2: Summe = 1 fuer m in:", sp.solve(sp.Eq(4 / (1 - mm**2) - 3, 1), mm))
print("A3: Term bei x = 1/2: 2*(1/2)^(k+1) = 2^(-k); 1/dim A_k = 2^(-k):",
      [sp.Rational(2) * sp.Rational(1, 2)**(kk + 1) == sp.Rational(1, 2**kk) for kk in range(1, 7)])
# Teilsummen: Anteil je Stufe
print("A3: Terme k=1..6:", [str(sp.Rational(1, 2**kk)) for kk in range(1, 7)])
# Ueberlappkette r67.3 am Hopf-Wert
bt = sp.symbols('bt', positive=True)
print("A4: Ueberlappform r67.3: 2 b^2/(1-b^2) = 1 fuer b^2 =", sp.solve(sp.Eq(2 * bt / (1 - bt), 1), bt),
      " (Terme 2*(1/3)^k; andere Kette, gleiche Summe)")

# Qiskit: k+1 Hadamard-Schritte, alle gleich
try:
    from qiskit import QuantumCircuit
    from qiskit.quantum_info import Statevector
    print("A5 (Qiskit): Wahrscheinlichkeit 'alle k+1 Ausgaenge gleich' nach je einem Hadamard-Schritt")
    for kk in range(1, 7):
        n = kk + 1
        qc = QuantumCircuit(n)
        for q in range(n):
            qc.h(q)
        pr = Statevector.from_instruction(qc).probabilities_dict()
        p_gleich = pr.get('0' * n, 0) + pr.get('1' * n, 0)
        print("   k = %d: P = %.12f, 2^(-k) = %.12f, Differenz %.1e" % (kk, p_gleich, 2.0**(-kk), p_gleich - 2.0**(-kk)))
except Exception as e:  # pragma: no cover
    print("A5 (Qiskit) nicht ausgefuehrt:", repr(e))

# ---------------- Teil B (blind) ----------------
print("\nTeil B (blind): Casimir-Verteilung gegen Katalog von HC-Ketten")
def ck(kk):
    return mp.sqrt(mp.mpf(kk) * (kk + 2) / 3)

def summe(g):
    return mp.fsum(2 * mp.power(2, -g * ck(kk)) for kk in range(1, 3000))

gL = mp.findroot(lambda g: summe(g) - 1, mp.mpf('1.86'))
beta = mp.sqrt((gL - 1) / (gL + 1))
print("gamma_L = %s, beta_sym = %s" % (mp.nstr(gL, 13), mp.nstr(beta, 13)))
p = [2 * mp.power(2, -gL * ck(kk)) for kk in range(1, KMAX + 1)]
print("p_1..p_6:", [mp.nstr(v, 8) for v in p[:6]], " Summe bis %d: %s" % (KMAX, mp.nstr(mp.fsum(p), 15)))
print("Verhaeltnisse p_(k+1)/p_k, k=1..6:", [mp.nstr(p[i + 1] / p[i], 6) for i in range(6)],
      " Grenzwert 2^(-gamma_L/sqrt3) =", mp.nstr(mp.power(2, -gL / mp.sqrt(3)), 6))

def tv(q):
    return mp.fsum(abs(pi - qi) for pi, qi in zip(p, q)) / 2

mlist = [("0", mp.mpf(0)), ("beta_sym", beta), ("2b/(1+b^2)", 2 * beta / (1 + beta**2)),
         ("1/sqrt3", 1 / mp.sqrt(3)), ("1/2", mp.mpf(1) / 2), ("1/3", mp.mpf(1) / 3)]
erg = []
for name, mv in mlist:
    aa = (1 + mv) / 2
    bb = (1 - mv) / 2
    qa = [aa**(kk + 1) + bb**(kk + 1) for kk in range(1, KMAX + 1)]
    N = mp.fsum(qa)
    qa = [v / N for v in qa]
    qb = [(aa * bb**(kk - 1) + bb * aa**(kk - 1)) / 2 for kk in range(1, KMAX + 1)]
    qc_ = [aa**(kk - 1) * bb for kk in range(1, KMAX + 1)]
    qd = [bb**(kk - 1) * aa for kk in range(1, KMAX + 1)]
    for lab, q in (("a alle gleich", qa), ("b erster Treffer gemischt", qb), ("c geom a^(k-1) b", qc_), ("d geom b^(k-1) a", qd)):
        erg.append((tv(q), "m = %-10s %s" % (name, lab), q[0]))
for name, qv in (("beta_sym^2", beta**2), ("1/3", mp.mpf(1) / 3)):
    q = [(1 - qv) * qv**(kk - 1) for kk in range(1, KMAX + 1)]
    erg.append((tv(q), "e Ueberlapp q = %s" % name, q[0]))
erg.sort(key=lambda t: t[0])
for t, lab, q1 in erg:
    print("   TV = %-12s q_1 = %-10s %s" % (mp.nstr(t, 6), mp.nstr(q1, 6), lab))
print("Kleinste TV:", mp.nstr(erg[0][0], 6), "(", erg[0][1].strip(), ");  Schwelle 1e-3 ->",
      "ERFUELLT" if erg[0][0] <= mp.mpf('1e-3') else "NICHT erfuellt")
# Massstab: beste freie geometrische Anpassung
def tvgeo(qv):
    return tv([(1 - qv) * qv**(kk - 1) for kk in range(1, KMAX + 1)])
best = min(((tvgeo(mp.mpf(i) / 10000), mp.mpf(i) / 10000) for i in range(4000, 5200)), key=lambda t: t[0])
print("Massstab (zaehlt nicht): beste freie geometrische Kette q = %s, TV = %s" % (mp.nstr(best[1], 5), mp.nstr(best[0], 6)))

# ---------------- Teil C (blind, eine Zahl) ----------------
print("\nTeil C (blind): Zaehlung ueber das |G|-Spektrum, 7x + x^3 = 1")
xs = mp.findroot(lambda t: 7 * t + t**3 - 1, mp.mpf('0.14'))
gC = -2 * mp.log(xs, 2)
bC = mp.sqrt((gC - 1) / (gC + 1))
print("x = %s, gamma = %s, beta = %s" % (mp.nstr(xs, 12), mp.nstr(gC, 12), mp.nstr(bC, 12)))
print("Fenster [0.549074; 0.549784]:", "IM Fenster" if mp.mpf('0.549074') <= bC <= mp.mpf('0.549784') else "AUSSERHALB")

# ---------------- Teil D (nachtraeglich) ----------------
print("\nTeil D (nachtraeglich, Einordnung)")
g = sp.Integer(2)
print("glattes Paket: gamma = 2, 1/gamma =", 1 / g, ", gamma + 1 =", g + 1)
print("HC-Gewichte (H345) 1/2 + T8, T8 = +-1:", sp.Rational(1, 2) + 1, sp.Rational(1, 2) - 1,
      "= 1/gamma +- 1; Verhaeltnis der Betraege", (sp.Rational(1, 2) + 1) / sp.Rational(1, 2), "= gamma + 1")
print("tanh der Wandtiefe (1/2) ln 3:", sp.nsimplify(sp.tanh(sp.log(3) / 2)), "= 1/gamma")
