from sympy import I, Matrix, Rational, simplify, sqrt, symbols, trace

sigma_y = Matrix([[0, -I], [I, 0]])
sigma_z = Matrix([[1, 0], [0, -1]])
probe = Matrix([2, -1 + I]) / sqrt(6)
selector = sigma_z / 4
hamiltonian = sigma_y + 2*sigma_z
initial_time = Rational(1, 2)
velocity = -I * hamiltonian * probe
time_derivative_f = symbols("time_derivative_f", real=True)
acceleration = I*time_derivative_f*selector*probe - hamiltonian**2*probe

cross = simplify((probe.H * selector * probe)[0])
cross_dt = simplify((velocity.H * selector * probe + probe.H * selector * velocity)[0])
cross_dtt = simplify((
    acceleration.H * selector * probe
    + 2 * velocity.H * selector * velocity
    + probe.H * selector * acceleration
)[0])
hubble = (cross_dt / cross - 1/initial_time) / 3
scale_acceleration = (
    cross_dtt / cross - (cross_dt / cross)**2 + 1/initial_time**2
) / 3 + hubble**2
assert (cross, cross_dt, cross_dtt) == (Rational(1, 12), Rational(1, 3), 1)
assert (hubble, scale_acceleration) == (Rational(2, 3), Rational(4, 9))
print("Kreuzbilineare mit Volumenfaktor und ihre Ableitungen:", cross, cross_dt, cross_dtt)
print("H und a''/a bei t=1/2:", hubble, scale_acceleration)

time, kappa = symbols("t kappa", positive=True)
rho, energy, expansion = symbols("rho energy H", real=True)
source = -rho/time - 1/(kappa*time**3)
lapse_reaction = 3/(kappa*time**2) + rho + energy
lapse_reaction_dt = (
    -6/(kappa*time**3) + source*(1 + 3*expansion*time) - 3*expansion*energy
)
f_reconstructed = (
    3*expansion*lapse_reaction + lapse_reaction_dt - 6*(expansion - 1/time)/(kappa*time**2)
)
reaction_residual = simplify(f_reconstructed - source)
assert reaction_residual == 0
print("Rückeinsetzen der Zeit- und Raumreaktionen:", reaction_residual)

real_parts = symbols("x:4", real=True)
imag_parts = symbols("y:4", real=True)
matrix = Matrix(2, 2, [re + I*im for re, im in zip(real_parts, imag_parts)])
gram_trace_residual = simplify(trace((matrix*matrix.H)**2) - trace((matrix.H*matrix)**2))
assert gram_trace_residual == 0
print("Rest der Frobenius-Identität für die zwei Gram-Matrizen:", gram_trace_residual)
