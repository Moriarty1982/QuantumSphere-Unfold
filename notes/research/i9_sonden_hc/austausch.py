"""Analytische Erkundung. Vergleichsmodelle, kein vorab registrierter Test."""
import sympy as s

I = s.eye(2)
zero = s.zeros(2)
w, g, t = s.symbols('w g t', real=True)
print('k: HC-adapted sum/difference diagonal, both channel ranks')
for k in range(1, 13):
    B = s.Matrix([[0,-1],[1,0]])**k * s.diag(1,-1)
    T = s.BlockMatrix([[I,B],[I,-B]]).as_explicit()/s.sqrt(2)
    H = s.BlockMatrix([[w*I,g*B],[g*B,w*I]]).as_explicit()
    assert T*T.T == s.eye(4)
    assert (T*H*T.T).applyfunc(s.expand) == s.diag((w+g)*I,(w-g)*I)
    assert T[2:,:]*I.col_join(B) == zero
    print(k, T[:2,:].rank(), T[2:,:].rank())

# Independent amplitudes, start on probe A, grade 5, no seed at grade 1.
a = s.cos(g*t)
b = -s.I*s.sin(g*t)  # B times probe B, common phase suppressed
print('probe powers and channel powers (A,B,+,-)')
for gt in (0,s.pi/4,s.pi/2,s.pi):
    print(gt,[s.simplify(s.Abs(z.subs(g*t,gt))**2)
              for z in (a,b,(a+b)/s.sqrt(2),(a-b)/s.sqrt(2))])

# Stronger test: resonant exchange |5,empty> <-> |1,excited surface>.
# Surface excitation has energy E5-E1 by assumption. Spectators uncoupled.
X = s.Matrix([[0,1],[1,0]])
state = s.Matrix([a,b])
assert (s.I*state.diff(t)-g*X*state).applyfunc(s.simplify)==s.zeros(2,1)
print('resonant ground population:',s.simplify(s.Abs(b)**2))
# Additional irreversible, zero temperature law, one polarization per copy.
rate = s.symbols('rate', positive=True)
p5 = s.exp(-rate*t)
p1 = 1-p5
assert s.simplify(p1.diff(t)-rate*p5)==0
print('extra irreversible law, limit (p1,p5):', [s.limit(p,t,s.oo) for p in (p1,p5)])
