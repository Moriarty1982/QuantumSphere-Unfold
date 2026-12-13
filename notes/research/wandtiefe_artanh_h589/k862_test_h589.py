import math
from sympy import symbols, atanh, log, Rational, simplify

print("=== (a) artanh(1/2) - 1/2 ln 3 exakt (sympy) ===")
x = symbols('x')
val = atanh(Rational(1, 2)) - log(3) / 2
print("artanh(1/2) - ln(3)/2 =", simplify(val))
print("numerisch: artanh(0.5) =", math.atanh(0.5), "| 0.5*ln3 =", 0.5 * math.log(3))

print()
print("=== (b) dim V = 2 (Kern span{e0,e8}); Gewicht 2 aus H474 ===")
print("dim V = 2  ->  artanh(1/dim V) = artanh(1/2) =", math.atanh(0.5), "= 1/2 ln 3 =", 0.5 * math.log(3))
# Reihe: artanh(1/2) = sum_{k>=0} (1/2)^{2k+1}/(2k+1) — ungerade Potenzen der Kern-1/2
s = sum((0.5) ** (2 * k + 1) / (2 * k + 1) for k in range(40))
print("Reihe sum (1/2)^{2k+1}/(2k+1) =", s, "(Konvergenz gegen 1/2 ln 3)")

print()
print("=== (c) beta_sym vs tanh(Tiefe) ===")
beta_sym = 0.5494056410
beta_S = 0.549417509080936
half_ln3 = 0.5 * math.log(3)
eps = math.atanh(beta_sym)
print("tanh(1/2 ln 3) =", math.tanh(half_ln3), "(exakt 1/2, nicht beta_sym)")
print("beta_sym =", beta_sym, "| beta_S =", beta_S, "| 1/2 ln 3 =", half_ln3)
print("eps = artanh(beta_sym) =", eps)
print("eps - 1/2 ln 3 =", eps - half_ln3)
print("beta_sym - 1/2 ln 3 =", beta_sym - half_ln3, "| beta_S - beta_sym =", beta_S - beta_sym)
# Gibt es einen Stock-Anker fuer eps - 1/2 ln3? pruefe gegen einfache Ausdruecke
d = eps - half_ln3
cands = {"ln(9/8)/2?": 0.5 * math.log(9 / 8), "ln(3/2)/?": math.log(1.5), "pi/46?": math.pi / 46,
         "arctan(3/sqrt2)/(2pi)?": math.atan(3 / math.sqrt(2)) / (2 * math.pi),
         "1/(2*7.33)?": 1 / 14.66}
for k, v in cands.items():
    print("  eps-1/2ln3 =", d, "vs", k, v, "| diff:", abs(d - v))
