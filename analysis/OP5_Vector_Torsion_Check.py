from sympy import Function, Matrix, diag, diff, exp, eye, simplify, symbols, zeros

t, x, y, z = symbols("t x y z", real=True)
h = symbols("h", real=True)
a, v = Function("a")(t), Function("v")(t)
coordinates = (t, x, y, z)
indices = range(4)
g = diag(1, -a**2, -a**2, -a**2)
g_inv = g.inv()
X = Matrix([t, 0, 0, 0])

# Connection indices are ordered as output, derivative, vector.
lc = {
    (i, j, k): sum(g_inv[i, l] * (
        diff(g[l, k], coordinates[j]) + diff(g[l, j], coordinates[k])
        - diff(g[j, k], coordinates[l])
    ) / 2 for l in indices)
    for i in indices for j in indices for k in indices
}
V_cov = Matrix([v, 0, 0, 0])
V_up = g_inv * V_cov
identity = eye(4)
gamma = {
    (i, j, k): lc[i, j, k] + identity[i, j] * V_cov[k] - g[j, k] * V_up[i]
    for i, j, k in lc
}


def derivative_of_x(connection):
    return Matrix(4, 4, lambda i, j: diff(X[i], coordinates[j]) + sum(
        connection[i, j, k] * X[k] for k in indices
    ))


def ricci(connection):
    return Matrix(4, 4, lambda s, j: sum(
        diff(connection[i, j, s], coordinates[i])
        - diff(connection[i, i, s], coordinates[j])
        + sum(connection[i, i, k] * connection[k, j, s]
              - connection[i, j, k] * connection[k, i, s] for k in indices)
        for i in indices
    ))


required_v = 1/t - diff(a, t)/a
coframe_residual = (derivative_of_x(gamma) - identity).subs(v, required_v).applyfunc(simplify)
B = identity - derivative_of_x(lc)
ric_lc = ricci(lc)
ric_xx = simplify((X.T * ric_lc * X)[0])
raychaudhuri = t * diff(B.trace(), t) + B.trace() - (B * B).trace()

ric_gamma = ricci(gamma)
div_v = sum(diff(V_up[i], coordinates[i]) + sum(
    lc[i, i, k] * V_up[k] for k in indices
) for i in indices)
curvature_residual = simplify(
    (g_inv * (ric_gamma - ric_lc)).trace() + 6*div_v + 6*V_cov.dot(V_up)
)
assert coframe_residual == zeros(4)
assert simplify(ric_xx - raychaudhuri) == 0
assert curvature_residual == 0
assert simplify(required_v.subs(a, exp(h*t)).doit() - (1/t - h)) == 0
print("Reste der Koframe, Ricci-Identität und Skalarzerlegung:", coframe_residual, 0, 0)
print("Ric(X,X):", ric_xx)
print("V_t für exp(h*t):", simplify(required_v.subs(a, exp(h*t)).doit()))

boost, lapse, reaction, clock = (
    Function(name)(t) for name in ("boost", "lapse", "reaction", "clock")
)
kappa, rho = symbols("kappa rho", real=True)
boost_scalar = (g_inv * ric_gamma).trace().subs(v, boost/a - diff(a, t)/a).doit()
assert simplify(boost_scalar + 6*(diff(boost, t)/a + boost**2/a**2)) == 0

# Spatial part per comoving volume. The time constraint is independent of a and boost.
action_density = (
    -3/kappa * (a**2*diff(boost, t) + lapse*a*boost**2)
    - lapse*a**3*rho + 3*reaction*(a - boost*clock)
)


def euler_coefficient(field):
    return diff(action_density, field) - diff(diff(action_density, diff(field, t)), t)


readout = {lapse: 1, clock: t, boost: a/t}
boost_equation = euler_coefficient(boost).subs(readout).doit()
reaction_required = 2*a**2/(kappa*t) * (diff(a, t)/a - 1/t)
assert simplify(boost_equation.subs(reaction, reaction_required)) == 0
spatial_residual = simplify(
    euler_coefficient(a).subs(readout).subs(reaction, reaction_required).doit() / (3*a**2)
)
assert simplify(spatial_residual + rho + 1/(kappa*t**2)) == 0
print("Reste des Boost-Skalars und der Boost-Variation:", 0, 0)
print("Räumlicher Wirkungsrest pro 3 a(t)^2:", spatial_residual)
