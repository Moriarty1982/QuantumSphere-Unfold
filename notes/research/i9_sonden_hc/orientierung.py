"""Erkundung: reelle Fouriermoden in der absoluten Sondenphase t."""
import sympy as s

t, delta = s.symbols("t delta", real=True)
a = s.Matrix([s.cos(t), s.sin(t)])
b = s.Matrix([s.sin(t), s.cos(t)])
dot = s.trigsimp(a.dot(b))
area = s.trigsimp(a.row_join(b).det())
print("dot, det:", dot, area)
assert s.trigsimp(dot - s.sin(2*t)) == 0
assert s.trigsimp(area - s.cos(2*t)) == 0
print("relative phase for independent angles:", s.trigsimp(s.expand_complex(s.exp(-s.I*t)*s.exp(s.I*(t+delta)))))
z = s.symbols("z", nonzero=True)
# z = exp(i*t), relative = i/z**2
relative = s.I/z**2
det = (z**2 + z**-2)/2
print("n | relative Fourier index | signed area power indices | harmonic dimension on plane")
u,v = s.symbols("u v")
for n in range(1,9):
    indices = sorted(term.as_powers_dict().get(z,0) for term in s.Add.make_args(s.expand(det**n)))
    poly = sum(s.Symbol(f"c{r}")*u**r*v**(n-r) for r in range(n+1))
    lap = s.Poly(s.diff(poly,u,2)+s.diff(poly,v,2),u,v)
    matrix = s.Matrix(lap.coeffs()).jacobian(sorted(poly.free_symbols-{u,v},key=str))
    print(n,(relative**n).as_powers_dict()[z],indices,n+1-matrix.rank())
