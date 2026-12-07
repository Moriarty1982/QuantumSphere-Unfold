"""k755 (H523): Selbstkonsistenz 'Verhaeltnis der zwei SdS-Horizonte = gamma_L(beta)' mit Massen aus dem Bestand."""
from mpmath import mp, mpf, sqrt, cos, acos, pi, findroot, log
mp.dps = 40
bR = mpf('0.5494056'); win = mpf('3.6e-4'); c = 3 * sqrt(3) / 2
def hor(mu):
    a = acos(-mu); return 2 / sqrt(3) * cos((a + 4 * pi) / 3), 2 / sqrt(3) * cos(a / 3)
def T(mu):
    M = mu / (3 * sqrt(3)); rb, rc = hor(mu)
    return abs(2 * M / rb**2 - 2 * rb) / abs(2 * M / rc**2 - 2 * rc)
def A(mu):
    rb, rc = hor(mu); return (rc / rb)**2
def mu3(b):   # M = b rc^3 / (2(1-b)), mu = 3 sqrt3 M, selbstkonsistent
    g = lambda m: m - 3 * sqrt(3) * b * hor(m)[1]**3 / (2 * (1 - b))
    lo, hi = mpf('1e-9'), 1 - mpf('1e-9')
    if g(lo) * g(hi) > 0: return None
    return findroot(g, (lo, hi), solver='anderson')
masses = {"M1": lambda b: c * b, "M2": lambda b: c * b * sqrt(1 - b), "M3": mu3, "M4": lambda b: c * b / (1 + b)}
reads = {"L_T": T, "L_u": lambda m: T(m)**4, "L_A": A}
gam = lambda b: (1 + b) / (1 - b)
print("Am Registerwert beta = 0.5494056 (b = %s):" % mp.nstr(bR**2, 7))
for n, f in masses.items():
    m = f(bR**2)
    print(f"  {n}: mu = {mp.nstr(m, 8)}   T_b/T_c = {mp.nstr(T(m), 8)}  (T_b/T_c)^4 = {mp.nstr(T(m)**4, 8)}  A_c/A_b = {mp.nstr(A(m), 8)}   gamma_L = {mp.nstr(gam(bR**2), 8)}")
print("\nK1 Fixpunkte (alle Vorzeichenwechsel auf b in (0, 1), Gitter 4000):")
nhit = 0
for n, f in masses.items():
    for l, r in reads.items():
        def h(b):
            m = f(b)
            if m is None or not (0 < m < 1): return None
            return r(m) - gam(b)
        sols = []; prev = None; pb = None
        for i in range(1, 4000):
            b = mpf(i) / 4000; v = h(b)
            if v is not None and prev is not None and v * prev < 0:
                sols.append(findroot(h, (pb, b), solver='anderson'))
            prev, pb = v, b
        if not sols: print(f"  {n} x {l}: keine Loesung"); continue
        for s in sols:
            be = sqrt(s); hit = abs(be - bR) <= win; nhit += hit
            print(f"  {n} x {l}: beta* = {mp.nstr(be, 9)}  mu = {mp.nstr(f(s), 7)}  gamma_L* = {mp.nstr(gam(s), 7)}  Abstand zum Register = {mp.nstr(be - bR, 4)}  ({mp.nstr((be - bR) / mpf('1.81e-4'), 4)} sigma m_W)  Treffer: {bool(hit)}")
print("Treffer K1:", nhit, "von 12 Paaren")
