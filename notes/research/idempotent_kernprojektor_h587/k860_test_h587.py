import numpy as np
N = 16; TOL = 1e-9

def conj(x):
    y = -x.copy(); y[0] = x[0]; return y

def mul_rek(x, y):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b),
                           mul_rek(d, a) + mul_rek(b, conj(c))])

E = np.eye(N)
TT = np.array([[mul_rek(E[i], E[j]) for j in range(N)] for i in range(N)])
def mul(x, y):
    return np.tensordot(x, TT, 1).T @ y

print("=== (a) w^2 = +1 in reellen Sedenionen, w != +/-e0 ? ===")
# analytisch: w = a + v (v rein imaginary): w^2 = a^2 - |v|^2 + 2 a v. = 1 erfordert 2 a v = 0.
# v != 0 -> a = 0 -> w^2 = -|v|^2 = 1 unmoeglich (reell). Also nur w = +/- e0.
# numerische Stichprobe: zufaellige w, w^2 nahe +e0?
rng = np.random.default_rng(860)
hits = 0
for _ in range(10000):
    w = rng.normal(size=N)
    if np.allclose(mul(w, w), E[0], atol=1e-6):
        hits += 1
print("Zufalls-Stichprobe (10000): w^2 = +e0 Treffer:", hits, "-> nur w = +/- e0 erwartet (analytisch)")

print()
print("=== (b) C x S: f = (1 + i*u)/2 mit u^2 = -1, z.B. u = e1 ===")
# modelliere C(x)S als Paare (a, b) = a + i b, a,b in S; i^2 = -1, i kommutiert mit S.
def cmul(z, w):
    a, b = z; c, d = w
    return (mul(a, c) - mul(b, d), mul(a, d) + mul(b, c))
def cconj(z):
    a, b = z
    return (conj(a), -conj(b))  # (a + i b)^* = conj(a) - i conj(b) ... mit i^* = -i: conj(a) + (-i)conj(b)? -> (conj(a), -(-conj(b)))? wir rechnen: (a+ib)^* = a^* - i b^* = (a^*, -b^*)
    # korrekt: a^* - i b^* -> Paar (conj(a), -conj(b))? -i b^* = i (-b^*) -> zweites = -conj(b). ok
Z = lambda i: (E[i], np.zeros(N))
I = (np.zeros(N), E[0])  # das i
def cadd(z, w): return (z[0] + w[0], z[1] + w[1])
def cscale(s, z): return (s * z[0], s * z[1])
ONE = (E[0], np.zeros(N))
u = Z(1)
f = cscale(0.5, cadd(ONE, cmul(I, u)))
print("f^2 == f:", np.allclose(cmul(f, f)[0], f[0], atol=TOL) and np.allclose(cmul(f, f)[1], f[1], atol=TOL))
# Linkswirkung L_f auf C(x)S: Bild = f * (C(x)S), Dimension ueber R?
basis = []
for i in range(N):
    basis.append(cmul(f, (E[i], np.zeros(N))))
    basis.append(cmul(f, (np.zeros(N), E[i])))
M = np.array([np.concatenate([b[0], b[1]]) for b in basis]).T
sv = np.linalg.svd(M, compute_uv=False)
rank = int((sv > 1e-8).sum())
print("Rang von L_f auf C(x)S (ueber R):", rank, "(erwarte 16 = minimales Linksideal 8 ueber C)")

print()
print("=== (c) Kernprojektor P = (1+J_B)/2 auf V = span{e0,e8} ===")
L8 = np.array([mul(E[8], E[k]) for k in range(N)]).T
C16 = np.diag([1.0] * 8 + [-1.0] * 8)
JB = L8 @ C16
V = [E[0], E[8]]
JBV = np.array([[V[i] @ JB @ V[j] for j in range(2)] for i in range(2)])
print("J_B|_V =", JBV.tolist(), "(erwarte sigma_x)")
P = (np.eye(2) + JBV) / 2
print("P = (1+J_B|_V)/2 =", P.tolist())
print("P^2 == P:", np.allclose(P @ P, P), "| Rang:", np.linalg.matrix_rank(P, tol=1e-9), "| Eigenwerte:", np.linalg.eigvalsh(P))
# Bild von P auf V: Kern-Zustand
w, Vv = np.linalg.eigh(P)
print("Eigenvektor zum Eigenwert 1:", Vv[:, 1], "-> (e0+e8)/sqrt2 Richtung:", np.allclose(np.abs(Vv[:, 1]), [1/np.sqrt(2)]*2))

print()
print("=== (d) Strukturvergleich ===")
print("Idempotent f in C(x)S braucht i*u mit (i*u)^2 = +1 -> nichttriviales w^2=+1 in C(x)S.")
print("In reellen S: w^2=+1 nur w=+/-e0 -> kein nichttrivialer reeller Idempotent (1+w)/2.")
print("Kernprojektor P=(1+J_B)/2 auf V: Rang 1, idempotent, projiziert auf Kern-Zustand (1+sigma_x)/2.")
