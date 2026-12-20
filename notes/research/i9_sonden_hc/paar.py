import sympy as s
t, x, g, w, u, v = s.symbols("t x g w u v", real=True)
a = s.Matrix([s.cos(t), s.sin(t)])
b = s.Matrix([s.sin(t), s.cos(t)])
print("oriented area", s.trigsimp(a.row_join(b).det()))
print("k, harmonic dimension, HC ranks, coupled characteristic polynomial")
for k in range(1, 10):
    angle = k * s.pi / 2
    J = s.Matrix([[s.cos(angle), s.sin(angle)], [s.sin(angle), -s.cos(angle)]])
    L = s.zeros(max(k-1, 0), k+1)
    for r in range(k+1):
        p = u**r * v**(k-r)
        lap = s.Poly(s.diff(p,u,2) + s.diff(p,v,2),u,v)
        for i in range(k-1):
            L[i,r] = lap.coeff_monomial(u**i * v**(k-2-i))
    I = s.eye(2)
    H = s.BlockMatrix([[w*I,g*J],[g*J,w*I]]).as_explicit()
    print(k,k+1-L.rank(),(I+J).rank(),(I-J).rank(),s.factor((x*s.eye(4)-H).det()))
    if k==1:
        first = J
    if k==5:
        print("same detector matrix as k=1:", J==first)
