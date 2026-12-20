"""I9: free collimated null flux, normalized transverse fluence.
Physical pulse time is integrated out. epsilon is the dimensionless H512 window.
"""
import sympy as s
r,w,R,mu,N,h,eps=s.symbols('r w R mu N h eps', positive=True)
profiles=[('Gaussian',2*s.exp(-2*r**2/w**2)/(s.pi*w**2)),('rational',1/(s.pi*w**2*(1+r**2/w**2)**2))]
for name,f in profiles:
    disk=s.simplify(s.integrate(2*s.pi*r*f,(r,0,R)))
    hemi=s.simplify(s.integrate(2*s.pi*R**2*mu*f.subs(r,R*s.sqrt(1-mu**2)),(mu,0,1)))
    assert s.simplify(disk-hemi)==0 and s.limit(disk,R,s.oo)==1
    half=s.solve(f.subs(r,R)-f.subs(r,0)/2,R)[0]
    print(name,'one hemisphere fraction',disk,'full signed',hemi-hemi)
    print('half maximum radius squared',s.simplify(half**2),'enclosed fraction',s.simplify(disk.subs(R,half)))
    print('peak times half maximum area / total',s.simplify(s.pi*half**2*f.subs(r,0)))
    assert s.diff(N*h*disk,N)==h*disk
target=15*s.log(2)/64
print('required energy multiplier vs direct 1/16',16*target,s.N(16*target))
assert 16*target>1
print('largest exponent for passive single crossing and direct amplitude',s.Rational(64,15)/16)
print('target mean squared core amplitude distance',s.simplify(2*s.Rational(64,15)*target))
