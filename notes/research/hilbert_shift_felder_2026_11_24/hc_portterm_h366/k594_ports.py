"""H366. Projective readout and the rotation of v4.9.0-r27 on one HC doublet."""
import numpy as np
import sympy as sp
from qiskit import QuantumCircuit
from qiskit.quantum_info import DensityMatrix, Kraus


def exact_readout():
    p = sp.ones(2) / 2
    q = sp.eye(2) - p
    k, offset, gap, x = sp.symbols("k offset gap x", real=True)
    base = k * (k + 2) + offset
    h = base * sp.eye(2) + gap * p
    assert h * p == p * h
    assert sp.simplify(h.charpoly(x).as_expr().subs("x", x)
                       - (x - base) * (x - base - gap)) == 0
    print("Port energies for every k:", base, "and", base + gap)
    for degree in (1, 2, 5):
        print("k, target pair, doubled-gap control:", degree,
              [base.subs({k: degree, offset: 0}) + i for i in (0, 1)],
              [base.subs({k: degree, offset: 0}) + i for i in (0, 2)])
    angle = sp.symbols("angle", real=True)
    u = sp.Matrix([[sp.cos(angle), -sp.sin(angle)],
                   [sp.sin(angle), sp.cos(angle)]])
    crossing = sp.simplify(sp.trace(p * u * q * u.T))
    assert sp.trigsimp(crossing - sp.sin(angle)**2) == 0
    print("P given initial Q after kick + ideal HC:", crossing)


def circuit_check():
    # HC has x-basis ports. Start at its negative port.
    initial = DensityMatrix.from_label("-")
    p = np.ones((2, 2)) / 2
    q = np.eye(2) - p
    meter = Kraus([p, q])
    for angle in (0, np.pi / 6, np.pi / 4):
        kick = QuantumCircuit(1)
        kick.ry(2 * angle, 0)
        state = initial.evolve(kick)
        # Ignore the measurement record. Independently change the relative phase.
        for phase in (0, 0.41, 1.7):
            free = q + np.exp(-1j * phase) * p
            measured = state.evolve(free).evolve(meter)
            prob = np.trace(p @ measured.data).real
            assert abs(prob - np.sin(angle)**2) < 1e-12
            assert np.linalg.norm(p @ measured.data @ q) < 1e-12
        print(f"Qiskit angle={angle:.8f}, measured P={prob:.8f} (3 phases)")


if __name__ == "__main__":
    exact_readout()
    circuit_check()
