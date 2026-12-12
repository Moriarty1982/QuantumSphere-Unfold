import numpy as np
N = 16; TOL = 1e-10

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

def close(a, b):  # anticommutator zero?
    return np.allclose(mul(a, b) + mul(b, a), 0, atol=TOL)

def subalgebra_closed(basis_idx):
    """Pruefe, ob span(E[i] for i in basis_idx) unter mul abgeschlossen ist."""
    B = [E[i] for i in basis_idx]
    for x in B:
        for y in B:
            p = mul(x, y)
            # p muss im Span liegen: Projektion auf Komplement ~ 0
            M = np.array(B).T
            coef, res, *_ = np.linalg.lstsq(M, p, rcond=None)
            if np.linalg.norm(p - M @ coef) > TOL:
                return False
    return True

print("=== (a) Oktonion-Unteralgebren von S mit festem H = span{e0,e1,e2,e3} ===")
H = [0, 1, 2, 3]
ok_l = []
for l in range(4, N):
    el = E[l]
    if not np.allclose(mul(el, el), -E[0], atol=TOL):
        continue
    if not all(close(el, E[k]) for k in (1, 2, 3)):
        continue
    # H + H*l = span(E[h] und mul(E[h], el))
    Hl = [mul(E[h], el) for h in H]
    basis = [E[h] for h in H] + Hl
    idxs = []
    ok = True
    # Basis als Indexmenge: finde fuer jedes Produkt einen Index
    M = np.array(basis).T
    span_ok = True
    for x in basis:
        for y in basis:
            p = mul(x, y)
            coef, *_ = np.linalg.lstsq(M, p, rcond=None)
            if np.linalg.norm(p - M @ coef) > TOL:
                span_ok = False
                break
        if not span_ok:
            break
    if span_ok:
        ok_l.append(l)
print("l mit l^2=-1, antikommutierend mit e1,e2,e3, H+H*l abgeschlossen:", ok_l)

print()
print("=== (b) Quaternion-Unteralgebren von O = span{e0..e7} mit festem C = span{e0,e1} ===")
ok_q = []
for l in range(2, 8):
    el = E[l]
    if not np.allclose(mul(el, el), -E[0], atol=TOL):
        continue
    if not close(el, E[1]):
        continue
    basis = [E[0], E[1], el, mul(E[1], el)]
    M = np.array(basis).T
    span_ok = True
    for x in basis:
        for y in basis:
            p = mul(x, y)
            coef, *_ = np.linalg.lstsq(M, p, rcond=None)
            if np.linalg.norm(p - M @ coef) > TOL:
                span_ok = False
                break
        if not span_ok:
            break
    if span_ok:
        ok_q.append(l)
print("l in {e2..e7}: C+C*l abgeschlossen (Quaternion):", ok_q)

print()
print("=== (c) H477-Bedingung: Kopien bei der Verdopplung ===")
# Drei Kopien heisst: l = e4, e8, e12 (d.h. e4 * (e8)^j). Pruefe e12 = e4*e8?
print("e4*e8 =", np.argmax(np.abs(mul(E[4], E[8]))), "(erwarte 12)")
print("e8*e4 =", np.argmax(np.abs(mul(E[8], E[4]))), "(Vorzeichen pruefen)")
print("e4*e12 =", np.argmax(np.abs(mul(E[4], E[12]))))
print("e8*e12 =", np.argmax(np.abs(mul(E[8], E[12]))))
# alle l mit H+H*l abgeschlossen nochmal gegen {4,8,12} vergleichen
print("Menge (a) == {4,8,12}:", set(ok_l) == {4, 8, 12})
print("Menge (b):", ok_q)
