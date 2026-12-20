"""I9: classical outcome entropies in nats, no new selection rule."""
import sympy as s
p=s.symbols('p',positive=True)
def H(q):
    return -sum(v*s.log(v) for v in q)
h=H([p,1-p])
h3=H([p,(1-p)/2,(1-p)/2])
for label,f,root in [('vac/exc',h,s.Rational(1,2)),('vac/arm1/arm2',h3,s.Rational(1,3))]:
    assert s.simplify(f.diff(p).subs(p,root))==0
    assert s.simplify(f.diff(p,2)+1/(p*(1-p)))==0
    print(label,'p0',root,'nats',s.simplify(f.subs(p,root)),'x',-15*s.log(root)/64)
# Equiprobable input alternatives. Each has the same no-click probability.
joint=s.Matrix([[p/2,(1-p)/2],[p/2,(1-p)/2]])
assert joint==s.Matrix([1,1])*s.Matrix([[p,1-p]])/2
print('I(arm;vac/exc)=0 for all p')
target=s.Rational(1,2)
hc=H([(1+p)/2,(1-p)/2])
for label,f in [('binary',h),('resolved',h3),('HC',hc)]:
    print(label,'bits at p0=1/2',s.N(f.subs(p,target)/s.log(2),12))
print('slope HC at target',s.simplify(hc.diff(p).subs(p,target)))
print('T exponent',s.simplify(2*s.pi*s.log(2)/(s.pi*s.sqrt(3))*s.sqrt(s.Rational(3,4))))
print('conditional x, theta, eta',15*s.log(2)/64,s.acos(s.sqrt(target))/2,s.log((1+target)/(1-target))/2)
