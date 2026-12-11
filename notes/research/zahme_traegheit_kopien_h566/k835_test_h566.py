"""k835 (Test H566): Kopien-Z3 als zahme Traegheit zum Weil-Deligne-Paar aus H564.
Vorab: Vorab_H566_Kopien_als_zahme_Traegheit.md (Commit 966dbfc6). Bau wie k619 (H391).
Aufruf aus diesem Ordner: python3 k835_test_h566.py > k835_out.txt
"""
import numpy as np
import sympy as sp

N = 16; TOL = 1e-9
def conj(x):
    y = -x.copy(); y[0] = x[0]; return y
def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])
E = np.eye(N)
L = lambda i: np.array([mul(E[i], E[k]) for k in range(N)]).T
R = lambda i: np.array([mul(E[k], E[i]) for k in range(N)]).T
L8, R8 = L(8), R(8); L8i = np.linalg.inv(L8)
C16 = np.diag([1.0] * 8 + [-1.0] * 8)
JB = L8 @ C16; X = R8 @ C16; JL = L8i @ R8
J = JL                                   # J aus H288 = L8^-1 R8
def rot(d):
    M = np.eye(N)
    for i in range(1, 8):
        M[i, i] = np.cos(d); M[i + 8, i + 8] = np.cos(d); M[i + 8, i] = np.sin(d); M[i, i + 8] = -np.sin(d)
    return M
PSI = rot(2 * np.pi / 3); PSIi = np.linalg.inv(PSI)
ok = [0, 0]
def check(name, c):
    ok[0 if c else 1] += 1; print(f"  [{'PASS' if c else 'FAIL'}] {name}")
close = lambda A, B: np.abs(A - B).max() < TOL

print("H566 (k835)  Kopien-Z3 als zahme Traegheit")
print("=" * 100)
print("\nV0 (Bau)")
check("J^2 = 1, Spur J = -12", close(J @ J, E) and round(np.trace(J)) == -12)
check("psi^3 = 1, psi != 1", close(np.linalg.matrix_power(PSI, 3), E) and not close(PSI, E))
check("psi fixiert Kern e0, e8", close(PSI @ E[0], E[0]) and close(PSI @ E[8], E[8]))
dirfix = np.linalg.matrix_rank(PSI - E, tol=1e-8)
print(f"  Rang(psi - 1) = {dirfix} (14 = kein Fixvektor in den Richtungen)")

print("\nTeil a: Frobenius-Kandidaten h (mit J vertauschend?) und Wirkung auf psi")
cands = {"1": E, "J_B": JB, "C16": C16, "X": X, "J_L": JL}
allowed = {}
for name, h in cands.items():
    hi = np.linalg.inv(h)
    cJ = close(h @ J, J @ h)
    fix = close(h @ PSI @ hi, PSI); inv = close(h @ PSI @ hi, PSIi)
    cls = "q = 1 mod 3" if fix else ("q = 2 mod 3" if inv else "normalisiert <psi> nicht")
    print(f"  h = {name:4s}: [h,J]=0: {cJ}; h psi h^-1 = psi: {fix}, = psi^-1: {inv}  -> {cls}")
    if cJ and (fix or inv): allowed[name] = (h, 1 if fix else 2)

print("\nTeil b: Loesungsraum N mit J N J = -N, psi N psi^-1 = N, h N h^-1 = N (linear, exakt ueber Kronecker)")
I = np.eye(N)
def comm_constraint(Aop, s=1.0):
    # A N A^-1 = s N  <=>  (A (x) A^-T - s I) vec(N) = 0   (vec spaltenweise: vec(A N B) = (B^T (x) A) vec N)
    Ai = np.linalg.inv(Aop)
    return np.kron(Ai.T, Aop) - s * np.eye(N * N)
base = [comm_constraint(J, -1.0), comm_constraint(PSI, 1.0)]
def nullity(Ms):
    M = np.vstack(Ms)
    sv = np.linalg.svd(M, compute_uv=False)
    return int((sv < 1e-8).sum()) + (M.shape[1] - len(sv)), M
n0, _ = nullity([comm_constraint(J, -1.0)])
print(f"  nur J-ungerade: Dimension {n0} (erwartet 2*14*2 = 56)")
n1, M1 = nullity(base)
print(f"  J-ungerade und mit psi vertauschend: Dimension {n1}")
b_met = False
for name, (h, r) in allowed.items():
    nh, _ = nullity(base + [comm_constraint(h, 1.0)])
    print(f"  + h = {name}: Dimension {nh}")
    b_met |= nh > 0
check("b: Dimension J-ungerade & psi-vertauschend = 0 (Erwartung der Vorab-Notiz)", n1 == 0)
print(f"  Kriterium H566b: {'erfuellt' if (n1 > 0 and b_met) else 'nicht erfuellt'}")
b_met = n1 > 0 and b_met

print("\nBericht: lockerer gefasst (nicht Kriterium) - N mit psi N psi^-1 = N ohne J-Bedingung, und J-gerade Nilpotente")
n2, _ = nullity([comm_constraint(PSI, 1.0)])
n3, _ = nullity([comm_constraint(J, 1.0), comm_constraint(PSI, 1.0)])
print(f"  Kommutant von psi: Dimension {n2}; davon J-gerade: {n3} (Kern-Block 4 + Richtungs-Kommutant)")
# Weil-Deligne-Gewicht: Ad(1+wJ) skaliert nur J-ungerade Teile; J-gerade N haben q = 1 (kein Frobenius-Gewicht)
print("  J-gerade N werden von F = 1 + wJ nicht skaliert (q = 1): kein Weil-Deligne-Paar mit q > 1.")

print("\nTeil c: Gewichte (nur Bericht, da b entscheidet)")
for w, lab in [(sp.Rational(1, 2), "1/2 (H288)"), (sp.Rational(2, 3), "2/3 (K, lambda)")]:
    q = (1 + w) / (1 - w)
    print(f"  w = {lab}: q = {q}, q mod 3 = {q % 3}")
print("  q = 3: keine Traegheit der Ordnung 3 moeglich (psi^3 = 1, nicht psi). q = 5: Restklasse 2, verlangt h mit h psi h^-1 = psi^-1.")
print(f"  Kriterium H566c: {'auswerten' if b_met else 'entfaellt (b nicht erfuellt)'}")

print("\n" + "=" * 100)
print(f"Pruefungen: {ok[0]} PASS, {ok[1]} FAIL;  Kriterium b {'erfuellt' if b_met else 'nicht erfuellt'}")
