"""H382 Nachtrag k610c: Am W-Punkt (eps = g, chi = sqrt2 g) ist der Triadenblock -g I + 4 g |v><v| mit v = (1,1,sqrt2)/2."""
import sympy as s
g = s.symbols('g', positive=True); r2 = s.sqrt(2)
H = s.Matrix([[0, g, r2*g], [g, 0, r2*g], [r2*g, r2*g, g]])
v = s.Matrix([1, 1, r2]) / 2
print("Nullrest H - (-g I + 4 g v v^T):", s.simplify(H - (-g*s.eye(3) + 4*g*v*v.T)))
print("Gewichte von v:", [s.simplify(x**2) for x in v])
print("Eigenwerte:", H.eigenvals())
