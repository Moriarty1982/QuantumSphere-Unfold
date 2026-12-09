import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator

gamma = 1.8646997646093726
ratio = (gamma - 1) / (gamma + 1)
meter_vectors = {
    "reference": np.array([1.0, 0.0]),
    "equal": np.ones(2) / np.sqrt(2),
    "matched_ratio": np.array([1.0, ratio]) / np.sqrt(1 + ratio**2),
}
for controlled in (False, True):
    circuit = QuantumCircuit(2)
    if controlled:
        circuit.cx(0, 1)
    columns = Operator(circuit).data[:, :2]
    for name, meter in meter_vectors.items():
        kraus = np.column_stack(
            [meter.conj() @ column.reshape(2, 2) for column in columns.T]
        )
        print(f"{controlled} {name} {np.linalg.svd(kraus, compute_uv=False)}")
