"""I9. Compare conditional flights in a fixed detector basis and test sign flips in Qiskit."""
import contextlib
import io
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, partial_trace
from scipy.linalg import expm
from i9_full_detector import halves, array, K, B, L, G
with contextlib.redirect_stdout(io.StringIO()):
    from i9_hc_switch import m0, m1


def pair_flight():
    # Additional assumption: the second branch sees the actively transformed
    # H512 on both arms. Detectors and preparation are fixed. No wall after contact.
    markers = [array(K * m * K.T) for m in (m0, m1)]
    transforms = [np.eye(16), array(B), array(L), expm(np.pi/2 * array(G)) @ array(B)]
    print("contact pair, conditional H512, r for I, B, L, centered B")
    for eps in (0.00625, 0.003125):
        for t, u, v in halves(eps, [0.25, 0.5, 1.]):
            x = u @ markers[0] @ v.T
            row = []
            for p in transforms:
                y = (p @ u @ p.T) @ markers[1] @ (p @ v @ p.T).T
                assert max(abs(np.linalg.norm(z)-1) for z in (x,y)) < 1e-8
                row.append(abs(np.vdot(y,x)))
            print(eps, t, np.round(row, 9))
            assert abs(row[0]-.5) < 1e-8


def check_pulses():
    # Model A only. q0 controls opposite real rotations of the two pointers.
    def pulse(qc, j, sign):
        qc.ry(sign * np.pi/4, j)
        qc.cry(-sign * np.pi/2, 0, j)

    def read(qc):
        rho = partial_trace(Statevector.from_instruction(qc), [1,2])
        return 2 * abs(rho.data[0,1])

    start = QuantumCircuit(3)
    start.h(0)
    for j in (1,2):
        pulse(start,j,1)
    assert abs(read(start)-.5) < 1e-12
    print("model A, midpoint r =", round(read(start),12))
    for option, target in [("double flip",0.),("normal only",1.),("stop",.5),("common",.5)]:
        qc = start.copy()
        for j in (1,2):
            if option == "double flip":
                qc.z(j)
                pulse(qc,j,-1)
                qc.z(j)
            if option == "normal only":
                pulse(qc,j,-1)
            if option == "common":
                qc.ry(np.pi/4, j)
        r = read(qc)
        print(option, "r =", round(r,12))
        assert abs(r-target) < 1e-12


if __name__ == "__main__":
    check_pulses()
    pair_flight()
    print("PASS")
