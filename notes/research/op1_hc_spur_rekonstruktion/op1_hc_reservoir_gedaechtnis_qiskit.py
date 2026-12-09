import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import DensityMatrix, Operator, Pauli, partial_trace

circuit = QuantumCircuit(3)
circuit.ry(np.pi / 3, 0)
circuit.h(0)
circuit.cx(0, 2)
circuit.h(0)
swap = Operator.from_label("II").data[[0, 2, 1, 3]]
partial_swap = Operator(np.sqrt(2 / 3) * np.eye(4) + 1j * swap / np.sqrt(3))
reservoir = DensityMatrix.from_label("+")
for fresh in (False, True):
    pair = DensityMatrix.from_label("++")
    for step in range(1, 101):
        state = DensityMatrix.from_label("0").tensor(pair).evolve(circuit)
        pair = partial_trace(state.evolve(partial_swap, qargs=[0, 1]), [2])
        system = partial_trace(pair, [1])
        if fresh:
            pair = reservoir.tensor(system)
        if step in (1, 10, 100):
            bx = float(np.real(system.expectation_value(Pauli("X"))))
            print(f"fresh={fresh} step={step} system_x={bx:.12f}")
