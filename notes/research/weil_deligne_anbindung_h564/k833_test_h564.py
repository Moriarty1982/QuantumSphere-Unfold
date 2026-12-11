"""k833 (Test H564): Weil-Deligne-Paar im Bestand? Vorab: Vorab_H564_Weil_Deligne_Anbindung.md (Commit df40e0e).
Aufruf aus diesem Ordner: python3 k833_test_h564.py > k833_out.txt
"""
import itertools
import numpy as np
import sympy as sp

ok_count = [0, 0]
def check(name, cond):
    ok_count[0 if cond else 1] += 1
    print(f"  [{'PASS' if cond else 'FAIL'}] {name}")

print("H564 (k833)  Weil-Deligne-Anbindung")
print("=" * 100)

# ---------------- Teil a: HC + Gewicht, exakt
print("\nTeil a (nicht blind): HC C=(1+J)/2, A=(1-J)/2, F_w = 1 + wJ, N = A X C")
w = sp.symbols("w", positive=True)
n = 4
Jm = sp.diag(1, 1, -1, -1)               # allgemeine Involution bis auf Aehnlichkeit
X = sp.Matrix(n, n, sp.symbols("x0:16"))
C = (sp.eye(n) + Jm) / 2; A = (sp.eye(n) - Jm) / 2
N = A * X * C
F = sp.eye(n) + w * Jm
q = (1 + w) / (1 - w)
check("N^2 = 0", sp.simplify(N * N) == sp.zeros(n))
check("J N J = -N", sp.simplify(Jm * N * Jm + N) == sp.zeros(n))
check("F N F^-1 = q^-1 N, q = (1+w)/(1-w)", sp.simplify(F * N * F.inv() - N / q) == sp.zeros(n))
check("q(w) = exp(2 artanh w) (exakt fuer w = 1/3, 1/2, 2/3, 4/5)", all(sp.simplify(sp.exp(2 * sp.atanh(sp.Rational(*r)).rewrite(sp.log)) - q.subs(w, sp.Rational(*r))) == 0 for r in [(1, 3), (1, 2), (2, 3), (4, 5)]))
check("1/2 + J = J (1 + J/2)", sp.simplify(sp.Rational(1, 2) * sp.eye(n) + Jm - Jm * (sp.eye(n) + Jm / 2)) == sp.zeros(n))
check("q(1/2) = 3", q.subs(w, sp.Rational(1, 2)) == 3)
# D2: sigma = J hat Ordnung 2, kommutiert mit F; F sigma F^-1 = sigma^q fuer q ungerade
sig = Jm
check("D2: F J F^-1 = J = J^3 (q = 3 ungerade)", sp.simplify(F * sig * F.inv() - sig ** 3) == sp.zeros(n))
print("  Allgemeine Inverse: w = (q-1)/(q+1). Primzahlpotenzen q = 2,3,4,5,7,8,9 <-> w =",
      [str(sp.Rational(Q - 1, Q + 1)) for Q in (2, 3, 4, 5, 7, 8, 9)])
print("  Kontrolle: N = C X A (andere Richtung) gibt q statt q^-1:",
      sp.simplify(F * (C * X * A) * F.inv() - q * C * X * A) == sp.zeros(n))

# ---------------- Teil b: Registerwerte
print("\nTeil b: q fuer die vorab feste Liste (mpmath 30 Stellen)")
import mpmath as mp
mp.mp.dps = 30
beta = mp.mpf("0.5494056")
gammaL = (1 + beta ** 2) / (1 - beta ** 2)   # gamma_L = coth(-ln beta_sym), H276/Seed-Liste
def is_pp(x, tol=mp.mpf("1e-25")):
    r = mp.nint(x)
    if abs(x - r) > tol or r < 2: return False
    f = sp.factorint(int(r)); return len(f) == 1
liste = [
    ("w = 1/2 (H288)", (1 + mp.mpf(1) / 2) / (1 - mp.mpf(1) / 2)),
    ("beta_sym als w: (1+b)/(1-b)", (1 + beta) / (1 - beta)),
    ("beta_sym als Rapiditaet: e^(2b)", mp.e ** (2 * beta)),
    ("1/2 ln 3 als Rapiditaet: e^(ln 3)", mp.e ** (mp.log(3))),
    ("K = 2/3 als w", (1 + mp.mpf(2) / 3) / (1 - mp.mpf(2) / 3)),
    ("lambda = 2/3 als w", (1 + mp.mpf(2) / 3) / (1 - mp.mpf(2) / 3)),
    ("1/gamma_L als w", (1 + 1 / gammaL) / (1 - 1 / gammaL)),
]
for name, val in liste:
    print(f"  {name:38s} q = {mp.nstr(val, 15):>20s}   Primzahlpotenz exakt: {is_pp(val)}")
b_met = is_pp((1 + beta) / (1 - beta)) or is_pp(mp.e ** (2 * beta))
print(f"  Kriterium H564b (Registerwert Z1 gibt exakt Primzahlpotenz): {'erfuellt' if b_met else 'nicht erfuellt'}")
print(f"  Abstand e^(2 beta_sym) - 3 = {mp.nstr(mp.e ** (2 * beta) - 3, 6)}")

# ---------------- Teil c: Stelle H559
print("\nTeil c: Stelle (H559), Wandalgebra i^2=-1, j^2=k^2=+1, k = j i")
i_ = sp.Matrix([[0, 1], [-1, 0]]); j_ = sp.Matrix([[1, 0], [0, -1]]); k_ = j_ * i_
check("Algebra: i^2=-1, j^2=k^2=1", i_**2 == -sp.eye(2) and j_**2 == sp.eye(2) and k_**2 == sp.eye(2))
uD = j_ + i_
check("u_D = j + i nilpotent, Rang 1", uD**2 == sp.zeros(2) and uD.rank() == 1)
a, b, c = sp.symbols("a b c"); lam = sp.symbols("lam")
m = a * i_ + b * j_ + c * k_
sol = sp.solve(list(m * uD - uD * m - lam * uD), [a, b, c, lam], dict=True)
print("  Loesungen [m, u_D] = lam u_D:", sol)
mk = k_
check("[k, u_D] = -2 u_D  (Eigenachse = symmetrische Kopplung k, H560)", sp.simplify(mk * uD - uD * mk + 2 * uD) == sp.zeros(2))
s = sp.symbols("s", real=True)
Fk = sp.cosh(s) * sp.eye(2) + sp.sinh(s) * k_
check("exp(s k) u_D exp(-s k) = e^(-2s) u_D", (Fk * uD * Fk.inv() - sp.exp(-2 * s) * uD).applyfunc(lambda e: sp.simplify(e.rewrite(sp.exp))) == sp.zeros(2))
check("Ad(k) u_D = -u_D (Blattwechsel = Vorzeichen, D2 mit Ordnung 2)", k_ * uD * k_ == -uD)
# Stellenpunkte: q = e^(2 eta) = cosh 2eta + sinh 2eta
pts = [("Ziel eta_t: cosh 2eta = gamma_L", gammaL),
       ("c1: cosh 2eta = sqrt 3", mp.sqrt(3)),
       ("c2: cosh^2 2eta = 5 + 4 sqrt 2", mp.sqrt(5 + 4 * mp.sqrt(2)))]
c_met = False
for name, ch in pts:
    qv = ch + mp.sqrt(ch ** 2 - 1)
    pp = is_pp(qv); c_met |= pp
    print(f"  {name:36s} q = e^(2 eta) = {mp.nstr(qv, 15):>18s}   Primzahlpotenz exakt: {pp}")
print("  q = 3 an der Stelle verlangte cosh 2eta = 5/3, beta = 4/5 (gegen beta_sym 0,5494)")
print(f"  Kriterium H564c: {'erfuellt' if c_met else 'nicht erfuellt'}")

# ---------------- Teil d: Sedenionen, Leck-Scherungen (Bau wie k505/k506)
print("\nTeil d (blind): 336 Leck-Scherungen M = L_x L_y gegen J = L(e8)^-1 R(e8)")
def conj(x):
    y = -x.copy(); y[0] = x[0]; return y
def mul(x, y, gs):
    nn = len(x)
    if nn == 1: return x * y
    h = nn // 2; a_, b_, c_, d_ = x[:h], x[h:], y[:h], y[h:]
    g = gs[-1]; inner = gs[:-1]
    return np.concatenate([mul(a_, c_, inner) + g * mul(conj(d_), b_, inner), mul(d_, a_, inner) + mul(b_, conj(c_), inner)])
GS = (-1, -1, -1, -1)
E = np.eye(16)
T = np.array([[mul(E[p], E[r], GS) for r in range(16)] for p in range(16)])  # T[p,r] = e_p e_r
def Lm(x): return np.einsum("p,prk->kr", x, T)
def Rm(x): return np.einsum("r,prk->kp", x, T)
L8, R8 = Lm(E[8]), Rm(E[8])
J = np.linalg.inv(L8) @ R8
TOL = 1e-9
check("J^2 = 1", np.abs(J @ J - E).max() < TOL)
kern_ok = np.allclose(J @ E[0], E[0]) and np.allclose(J @ E[8], E[8])
print(f"  J = +1 auf span{{1,e8}}: {kern_ok}; Spur J = {np.trace(J):+.0f}")
zd = [(p, r, sg) for p in range(1, 16) for r in range(p + 1, 16) for sg in (1, -1)]
vec = {t: (E[t[0]] + t[2] * E[t[1]]) / np.sqrt(2) for t in zd}
Lz = {t: Lm(vec[t]) for t in zd}
nz = [t for t in zd if np.linalg.matrix_rank(Lz[t], tol=1e-8) < 16]
paare = [(p, r) for p in nz for r in nz if np.abs(Lz[p] @ vec[r]).max() < TOL]
print(f"  Basis-Nullteiler {len(nz)}, Paare x y = 0: {len(paare)}")
odd_frac, pure_odd, pure_even, nil = [], 0, 0, 0
for p, r in paare:
    M = Lz[p] @ Lz[r]
    if np.abs(np.linalg.matrix_power(M, 3)).max() < TOL: nil += 1
    Mo = (M - J @ M @ J) / 2
    fr = np.linalg.norm(Mo) ** 2 / np.linalg.norm(M) ** 2
    odd_frac.append(fr)
    if np.abs(J @ M @ J + M).max() < TOL: pure_odd += 1
    if np.abs(J @ M @ J - M).max() < TOL: pure_even += 1
odd_frac = np.array(odd_frac)
print(f"  nilpotent (M^3 = 0): {nil}/{len(paare)}")
print(f"  J-ungerader Anteil |M_odd|^2/|M|^2: min {odd_frac.min():.6f}, max {odd_frac.max():.6f}, Mittel {odd_frac.mean():.6f}")
print(f"  rein J-ungerade: {pure_odd}; rein J-gerade: {pure_even}")
# Weil-Deligne-Test direkt: F = 1 + J/2
F2 = E + 0.5 * J
wd = sum(1 for p, r in paare if np.abs(F2 @ (Lz[p] @ Lz[r]) @ np.linalg.inv(F2) - (Lz[p] @ Lz[r]) / 3).max() < TOL
         or np.abs(F2 @ (Lz[p] @ Lz[r]) @ np.linalg.inv(F2) - 3 * (Lz[p] @ Lz[r])).max() < TOL)
print(f"  Paare mit (1 + J/2) M (1 + J/2)^-1 = 3^(+-1) M: {wd}")
d_met = pure_odd > 0
print(f"  Kriterium H564d: {'erfuellt' if d_met else 'nicht erfuellt'}")
# Zusatz (nachtraeglich markiert): J-ungerade Teile der Leck-Scherungen selbst nilpotent?
nil_odd = sum(1 for p, r in paare if np.abs(np.linalg.matrix_power(((Lz[p] @ Lz[r]) - J @ (Lz[p] @ Lz[r]) @ J) / 2, 2)).max() < TOL)
print(f"  (Bericht) J-ungerade Teile M_odd mit M_odd^2 = 0: {nil_odd}/{len(paare)}")

# ---------------- Bericht: Sphaera-Kaskade als Filtration
print("\nBericht: Sphaera-Kaskade S_0 c S_1 c S_2 (Dim 1,2,3), Graduierung F = diag(1, Q, Q^2), N = Absenkung")
Q = sp.symbols("Q", positive=True)
Fg = sp.diag(1, Q, Q**2); Ng = sp.Matrix([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
check("F N F^-1 = Q^-1 N fuer jedes Q (keine Auswahl)", sp.simplify(Fg * Ng * Fg.inv() - Ng / Q) == sp.zeros(3))

print("\n" + "=" * 100)
print(f"Pruefungen: {ok_count[0]} PASS, {ok_count[1]} FAIL")
print(f"Kriterien: a {'erfuellt' if ok_count[1] == 0 else 'pruefen'}, b {'erfuellt' if b_met else 'nicht erfuellt'}, "
      f"c {'erfuellt' if c_met else 'nicht erfuellt'}, d {'erfuellt' if d_met else 'nicht erfuellt'}")
