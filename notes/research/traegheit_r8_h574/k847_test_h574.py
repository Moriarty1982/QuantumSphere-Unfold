"""H574 (k847, 11.12.2026): R8 allein als zahme Traegheit zum Weil-Deligne-Paar des HC. Aufruf: python3 k847_test_h574.py > k847_out.txt"""
import numpy as np
from fractions import Fraction
from scipy.linalg import expm
N = 16; TOL = 1e-9
def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])
E = np.eye(N)
L8 = np.array([mul(E[8], E[k]) for k in range(N)]).T; R8 = np.array([mul(E[k], E[8]) for k in range(N)]).T
C16 = np.diag([1.0] * 8 + [-1.0] * 8); JB = L8 @ C16; X = R8 @ C16; JL = np.linalg.inv(L8) @ R8; J = JL
A = (E - J) / 2; C = (E + J) / 2; G = -0.5 * L8 - R8
close = lambda P, Q: np.abs(P - Q).max() < TOL
PSI = -expm(2 * np.pi / 3 * G)
def sig(M, n): return expm(2 * np.pi / n * M)
def con(Aop, s=1.0):  # Aop N Aop^-1 = s N
    return np.kron(np.linalg.inv(Aop).T, Aop) - s * np.eye(N * N)
def block():          # N = A N C
    return np.kron(C.T, A) - np.eye(N * N)
def dim(cons): return N * N - np.linalg.matrix_rank(np.vstack(cons), tol=1e-8)
print("V0: J = L8^-1 R8: J^2 = 1:", close(J @ J, E), "; Spur J =", round(np.trace(J)), "; Rang C =", np.linalg.matrix_rank(C), "(Kern), Rang A =", np.linalg.matrix_rank(A))
print("    [R8, J] = 0:", close(R8 @ J, J @ R8), "; [L8, J] = 0:", close(L8 @ J, J @ L8), "; [psi, J] = 0:", close(PSI @ J, J @ PSI))
print("    Raum N = A X C: Dimension", dim([block()]))
w = 0.5; F = E + w * J; Nt = A @ np.random.default_rng(1).normal(size=(N, N)) @ C
print("    (1 + J/2) N (1 + J/2)^-1 = N/3:", close(F @ Nt @ np.linalg.inv(F), Nt / 3), "; N^2 = 0:", close(Nt @ Nt, 0 * E))
sigs = {"sigma_R = exp(120 R8)": sig(R8, 3), "sigma_L = exp(120 L8)": sig(L8, 3), "psi": PSI}
cands = {"1": E, "J_B": JB, "C16": C16, "X": X, "J_L": JL}
print("\nTeil A: Dimension von {N = A N C, sigma N sigma^-1 = N}")
for nm, s in sigs.items():
    print("  %-24s Ordnung 3: %s ; Kern-Wirkung trivial: %s ; Dimension %d" % (nm, close(np.linalg.matrix_power(s, 3), E), close(s[np.ix_([0, 8], [0, 8])], np.eye(2)), dim([block(), con(s)])))
print("\nTeil B: Frobenius-Kandidaten h; F = h (1 + wJ); F sigma F^-1 = h sigma h^-1")
res = {}
for nm, s in sigs.items():
    print("  --", nm)
    si = np.linalg.inv(s); res[nm] = set()
    for hn, h in cands.items():
        hi = np.linalg.inv(h); cJ = close(h @ J, J @ h); fix = close(h @ s @ hi, s); inv = close(h @ s @ hi, si)
        dp = dim([block(), con(s), con(h, 1.0)]); dm = dim([block(), con(s), con(h, -1.0)])
        cls = "q = 1 mod 3" if fix else ("q = 2 mod 3" if inv else "normalisiert nicht")
        print("     h = %-4s [h,J]=0: %-5s h s h^-1 = s: %-5s = s^-1: %-5s -> %-18s gemeinsames N: dim(+) = %d, dim(-) = %d" % (hn, cJ, fix, inv, cls, dp, dm))
        if cJ and (fix or inv) and (dp + dm) > 0: res[nm].add(1 if fix else 2)
    print("     Tripel moeglich fuer q mod 3 in", sorted(res[nm]), "; q = 3 (w = 1/2): %s ; q = 5 (w = 2/3): %s" % (0 in res[nm], 2 in res[nm]))
print("\nTeil C (Bericht): sigma = exp(2 pi/n R8) bzw. L8, Ordnungen n = 2..12, Gewichte aus H564")
ws = [Fraction(1, 3), Fraction(1, 2), Fraction(3, 5), Fraction(2, 3), Fraction(3, 4), Fraction(7, 9), Fraction(4, 5)]
for gen, M in (("R8", R8), ("L8", L8)):
    print("  Erzeuger", gen)
    for n in range(2, 13):
        s = sig(M, n); si = np.linalg.inv(s); d0 = dim([block(), con(s)]); cl = set()
        for hn, h in cands.items():
            hi = np.linalg.inv(h)
            if not close(h @ J, J @ h): continue
            if dim([block(), con(s), con(h, 1.0)]) + dim([block(), con(s), con(h, -1.0)]) == 0: continue
            if close(h @ s @ hi, s): cl.add(1)
            if close(h @ s @ hi, si): cl.add(n - 1)
        okq = [int((1 + x) / (1 - x)) for x in ws if int((1 + x) / (1 - x)) % n in cl]
        print("    n = %2d: dim N = %2d ; zulaessige q mod n: %s ; davon q aus {2,3,4,5,7,8,9}: %s" % (n, d0, sorted(cl), okq))
