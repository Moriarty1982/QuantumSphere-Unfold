"""H608 Nachtrag k881c (nachtraeglich, ohne Vorab-Kriterium): Instabilitaetsfenster der gemeinsamen Strafe J_B + C16 in lambda."""
import numpy as np
exec(open("k881_test_h608.py").read().split("names27 =")[0].split('"""', 2)[2])
def mr(th, n, lam): return maxre(Om @ (S0(th, n) + pen(JB, lam) + pen(C16, lam)))
for th in (0.0, 0.3, np.pi/6, np.pi/4, np.pi/2):
    for dn, n in (("e1", ax), ("z00", dirs[0])):
        lams = np.linspace(0.01, 1.2, 239); u = [l for l in lams if mr(th, n, l) > 1e-6]
        def bis(a, b, f):
            for _ in range(50):
                m = 0.5*(a+b)
                if f(m) > 1e-6: b = m
                else: a = m
            return b
        if u:
            lo = bis(u[0]-0.005, u[0], lambda l: mr(th, n, l))
            hi_f = lambda l: -1 if mr(th, n, l) > 1e-6 else 1
            a, b = u[-1], u[-1]+0.005
            for _ in range(50):
                m = 0.5*(a+b)
                if mr(th, n, m) > 1e-6: a = m
                else: b = m
            print("theta %.4f %s: instabil fuer lam in (%.9f, %.9f), max Re bei 1/4 %.4f" % (th, dn, lo, a, mr(th, n, 0.25)))
        else: print("theta %.4f %s: stabil fuer alle lam" % (th, dn))
print("Kandidaten: (sqrt2-1)/2=%.9f, 1/(2(1+sqrt2))=%.9f, (sqrt2+1)/4=%.9f, 1/(2 sqrt2)=%.9f, 1/(4-2sqrt2)=%.9f" % ((2**.5-1)/2, 1/(2*(1+2**.5)), (2**.5+1)/4, 1/(2*2**.5), 1/(4-2*2**.5)))
