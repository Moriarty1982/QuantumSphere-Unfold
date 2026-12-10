import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import DensityMatrix, Operator, Pauli, partial_trace

kick = QuantumCircuit(3)
kick.ry(np.pi / 3, 0)
kick.h(0)
kick.cx(0, 2)
kick.h(0)
swap = np.eye(4)[[0, 2, 1, 3]]
exchange = Operator(np.sqrt(2 / 3) * np.eye(4) + 1j * swap / np.sqrt(3))
reservoir = DensityMatrix.from_label("+")
meter = DensityMatrix.from_label("0")
for refresh in (0, 0.25, 0.5, 0.75, 1):
    pair = DensityMatrix.from_label("++")
    for step in range(160):
        joint = meter.tensor(pair).evolve(kick).evolve(exchange, qargs=[0, 1])
        retained = partial_trace(joint, [2])
        system = partial_trace(retained, [1])
        fresh = reservoir.tensor(system)
        pair = DensityMatrix((1 - refresh) * retained.data + refresh * fresh.data)
    observed = float(np.real(system.expectation_value(Pauli("X"))))
    expected = refresh * (2 - refresh + 5 * refresh**2) / (
        1 + 4 * refresh + refresh**2 + 6 * refresh**3
    )
    print(f"{refresh:.2f} {observed:.12f} {abs(observed - expected):.2e}")
