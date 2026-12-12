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

def close(a, b):
    return np.allclose(mul(a, b) + mul(b, a), 0, atol=TOL)

rng = np.random.default_rng(859)
H = [0, 1, 2, 3]

def sub_basis(l):
    el = E[l]
    return [E[h] for h in H] + [mul(E[h], el) for h in H]

def is_octonion(l):
    """H+H*l ist echte Oktonion-Unteralgebra: Norm x*conj(x)=|x|^2 und Alternativen fuer Samples."""
    el = E[l]
    if not np.allclose(mul(el, el), -E[0], atol=TOL):
        return False
    if not all(close(el, E[k]) for k in (1, 2, 3)):
        return False
    B = sub_basis(l)
    # Normbedingung an Basis und Zufallselementen
    for _ in range(50):
        x = sum(rng.normal() * b for b in B)
        if not np.allclose(mul(x, conj(x)), (x @ x) * E[0], atol=TOL):
            return False
    # Alternativen (x*x)*y = x*(x*y) und (y*x)*x = y*(x*x) an Zufallspaaren
    for _ in range(50):
        x = sum(rng.normal() * b for b in B)
        y = sum(rng.normal() * b for b in B)
        if not np.allclose(mul(mul(x, x), y), mul(x, mul(x, y)), atol=TOL):
            return False
        if not np.allclose(mul(mul(y, x), x), mul(y, mul(x, x)), atol=TOL):
            return False
    return True

print("=== echte Oktonion-Unteralgebren H+H*l in S (H = span{e0,e1,e2,e3}) ===")
good = [l for l in range(4, N) if is_octonion(l)]
print("Basis-l mit echter Oktonion-Struktur:", good)

# dasselbe fuer beliebige unit l im orthogonalen Komplement (Kontinuum-Test)
print()
print("=== Kontinuum: beliebige unit l in span{e4..e15} ===")
cnt = 0
for _ in range(200):
    v = rng.normal(size=12)
    v /= np.linalg.norm(v)
    l = sum(v[i] * E[4 + i] for i in range(12))
    if not np.allclose(mul(l, l), -E[0], atol=TOL):
        continue
    if not all(close(l, E[k]) for k in (1, 2, 3)):
        continue
    # echte Oktonion-Bedingung nur Norm (Alternativen sind teuer): Norm x*conj(x)
    ok = True
    B = [E[h] for h in H] + [mul(E[h], l) for h in H]
    for _ in range(10):
        x = sum(rng.normal() * b for b in B)
        if not np.allclose(mul(x, conj(x)), (x @ x) * E[0], atol=TOL):
            ok = False
            break
    if ok:
        cnt += 1
print("von 200 Zufalls-l: Norm-Bedingung erfuellt:", cnt)

print()
print("=== Struktur der guten Basis-l: {e4,e8,e12}? ===")
print("e4*e8 =", np.argmax(np.abs(mul(E[4], E[8]))), "sign", np.sign(mul(E[4], E[8])[12]))
print("e8*e4 =", np.argmax(np.abs(mul(E[8], E[4]))), "sign", np.sign(mul(E[8], E[4])[12]))
print("e4*e12 =", np.argmax(np.abs(mul(E[4], E[12]))), "sign", np.sign(mul(E[4], E[12])[8]))
print("e8*e12 =", np.argmax(np.abs(mul(E[8], E[12]))), "sign", np.sign(mul(E[8], E[12])[4]))

print()
print("=== Stufe tiefer: echte Quaternion-Unteralgebren C+C*l in O (C = span{e0,e1}) ===")
def is_quat(l):
    el = E[l]
    if not np.allclose(mul(el, el), -E[0], atol=TOL):
        return False
    if not close(el, E[1]):
        return False
    B = [E[0], E[1], el, mul(E[1], el)]
    for _ in range(50):
        x = sum(rng.normal() * b for b in B)
        if not np.allclose(mul(x, conj(x)), (x @ x) * E[0], atol=TOL):
            return False
        y = sum(rng.normal() * b for b in B)
        if not np.allclose(mul(mul(x, x), y), mul(x, mul(x, y)), atol=TOL):
            return False
    return True
print("Basis-l in {e2..e7} mit echter Quaternion-Struktur:", [l for l in range(2, 8) if is_quat(l)])
