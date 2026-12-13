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

def assoc(x, y, z):
    return mul(mul(x, y), z) - mul(x, mul(y, z))

rng = np.random.default_rng(861)

print("=== (a) Assoziator auf V = span{e0,e8} ===")
V = [E[0], E[8]]
mx = 0.0
for i in range(2):
    for j in range(2):
        for k in range(2):
            for _ in range(20):
                x = rng.normal() * V[i] + rng.normal() * V[1 - i]
                y = rng.normal() * V[j] + rng.normal() * V[1 - j]
                z = rng.normal() * V[k] + rng.normal() * V[1 - k]
                mx = max(mx, np.linalg.norm(assoc(x, y, z)))
print("max |[x,y,z]| auf V:", mx, "-> assoziativ:", mx < TOL)

print()
print("=== (b) Assoziator auf allen Basis-Tripeln (e_i,e_j,e_k) ===")
zero = 0; nonzero = 0; examples = []
for i in range(N):
    for j in range(N):
        for k in range(N):
            n = np.linalg.norm(assoc(E[i], E[j], E[k]))
            if n < TOL:
                zero += 1
            else:
                nonzero += 1
                if len(examples) < 6:
                    examples.append((i, j, k, round(n, 3)))
print("Tripel gesamt:", N**3, "| Assoziator = 0:", zero, "| != 0:", nonzero)
print("Beispiele != 0 (i,j,k,|.|):", examples)

print()
print("=== (c) Oktonion-Unteralgebra O = span{e0..e7}: Alternativitaet ===")
O = [E[i] for i in range(8)]
mx_gen = 0.0; mx_alt = 0.0
for _ in range(300):
    x = sum(rng.normal() * b for b in O)
    y = sum(rng.normal() * b for b in O)
    z = sum(rng.normal() * b for b in O)
    mx_gen = max(mx_gen, np.linalg.norm(assoc(x, y, z)))
    mx_alt = max(mx_alt, np.linalg.norm(assoc(x, x, y)), np.linalg.norm(assoc(y, x, x)))
print("max |[x,y,z]| generic in O:", round(mx_gen, 3), "| max |[x,x,y]|,|[y,x,x]:", round(mx_alt, 12), "-> alternativity:", mx_alt < TOL)

print()
print("=== (d) assoziative Unteralgebren: H = span{e0,e1,e2,e3} (Quaternionen) und C = span{e0,e1} ===")
for name, B in [("C = span{e0,e1}", [E[0], E[1]]), ("H = span{e0..e3}", [E[i] for i in range(4)])]:
    mx = 0.0
    for _ in range(100):
        x = sum(rng.normal() * b for b in B)
        y = sum(rng.normal() * b for b in B)
        z = sum(rng.normal() * b for b in B)
        mx = max(mx, np.linalg.norm(assoc(x, y, z)))
    print(name, "max |[x,y,z]| =", round(mx, 12), "-> assoziativ:", mx < TOL)

print()
print("=== (e) Sedenionen gesamt: Assoziator und Alternativitaet ===")
mx_gen = 0.0; mx_alt = 0.0
for _ in range(300):
    x = sum(rng.normal() * E[i] for i in range(N))
    y = sum(rng.normal() * E[i] for i in range(N))
    z = sum(rng.normal() * E[i] for i in range(N))
    mx_gen = max(mx_gen, np.linalg.norm(assoc(x, y, z)))
    mx_alt = max(mx_alt, np.linalg.norm(assoc(x, x, y)), np.linalg.norm(assoc(y, x, x)))
print("S: max |[x,y,z]| generic:", round(mx_gen, 3), "| max |[x,x,y]|:", round(mx_alt, 3), "-> alternativity verletzt:", mx_alt > TOL)
