def basis(i):
    return tuple(int(j == i) for j in range(16))


def conjugate(x):
    return (x[0], *(-a for a in x[1:]))


def multiply(x, y):
    if len(x) == 1:
        return (x[0] * y[0],)
    h = len(x) // 2
    a, b = x[:h], x[h:]
    c, d = y[:h], y[h:]
    return tuple(u-v for u, v in zip(multiply(a, c), multiply(conjugate(d), b))) + tuple(
        u+v for u, v in zip(multiply(d, a), multiply(b, conjugate(c)))
    )


def left(i, x):
    return multiply(basis(i), x)


def twice_g(x):
    return tuple(-u-2*v for u, v in zip(left(8, x), multiply(x, basis(8))))


def jb(x):
    return left(8, tuple(a if i < 8 else -a for i, a in enumerate(x)))


def block(operator, columns):
    matrix = tuple(tuple(sum(u*v for u, v in zip(x, operator(y))) for y in columns) for x in columns)
    for j, y in enumerate(columns):
        assert operator(y) == tuple(sum(matrix[i][j]*x[k] for i, x in enumerate(columns)) for k in range(16))
    return matrix


core = (basis(0), basis(8))
channels = [tuple(left(a, x) for x in core) for a in range(1, 8)]
g_blocks = [block(twice_g, cols) for cols in channels]
jb_blocks = [block(jb, cols) for cols in channels]
assert len(set(g_blocks)) == len(set(jb_blocks)) == 1
print("2G, in allen sieben Kanalbasen:", g_blocks[0])
print("J_B, in allen sieben Kanalbasen:", jb_blocks[0])


def k(x):
    return tuple(1j*a for a in left(1, left(2, x)))


for sign in (1, -1):
    for u, v in zip(*channels[:2]):
        w = tuple(a + sign*1j*b for a, b in zip(u, v))
        assert k(w) == tuple(sign*a for a in w)
print("i L(e1) L(e2): Eigenwert +1 auf W+, -1 auf W-")
print("Alle exakten Prüfungen bestanden.")
