import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import DensityMatrix, Operator, Pauli, partial_trace

rotation = QuantumCircuit(1)
rotation.ry(np.pi / 3, 0)
swap = np.eye(4)[[0, 2, 1, 3]]
reservoir = DensityMatrix.from_label("-")
px = np.array([[0, 1], [1, 0]], dtype=complex)
for strength in (1 / 5, 1 / 3, 0.3018465583346331):
    exchange = Operator(np.sqrt(1 - strength) * np.eye(4) - 1j * np.sqrt(strength) * swap)
    for dephase in (False, True):
        system = DensityMatrix.from_label("+")
        for _ in range(160):
            system = system.evolve(rotation)
            if dephase:
                system = DensityMatrix((system.data + px @ system.data @ px) / 2)
            system = partial_trace(reservoir.tensor(system).evolve(exchange), [1])
        vec = np.real([system.expectation_value(Pauli(axis)) for axis in "XYZ"])
        print(f"p={strength:.12f} dephase={dephase} b=({vec[0]:.10f},{vec[1]:.10f},{vec[2]:.10f}) norm={np.linalg.norm(vec):.10f}")
