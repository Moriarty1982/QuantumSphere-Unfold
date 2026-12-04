#!/usr/bin/env python3
"""k643c / H415: K1 als Schaltung. k+1 Qubits (Ausgaenge); Qubit j wird mit einer Ry-Drehung gedreht, deren Winkel vom
bisherigen Verlauf (Netto-Strom z_j = tanh(mu (n+ - n-))) abhaengt: P(+) = (1 + m z_j)/2 (S10). Vergleich P(alle gleich) mit
a^(k+1) + b^(k+1) (Gemisch H345) und mit H356 bei m = 0 (2^-k), k = 1..6. Aufruf: python3 k643c_qiskit.py > k643c_out.txt"""
import itertools
import math
import numpy as np
from qiskit import QuantumCircuit
from qiskit.circuit.library import UCRYGate
from qiskit.quantum_info import Statevector

BETA = 0.5494056
MM = 2 * BETA / (1 + BETA**2)

def circuit(mv, n):
    qc = QuantumCircuit(n)
    for j in range(n):
        angles = []
        # Steuerzustaende der Qubits 0..j-1 in Qiskit-Reihenfolge (Index = Summe 2^i x_i), x_i = 1 heisst Ausgang '-'
        for idx in range(2 ** j):
            bits = [(idx >> i) & 1 for i in range(j)]
            net = sum(1 if bt == 0 else -1 for bt in bits)
            z = math.tanh(net * math.atanh(mv)) if mv != 0 else 0.0
            pplus = (1 + mv * z) / 2
            angles.append(2 * math.acos(math.sqrt(pplus)))   # P(|0>) = cos^2(theta/2) = P(+)
        if j == 0:
            qc.ry(angles[0], 0)
        else:
            qc.append(UCRYGate(angles), [j] + list(range(j)))
    return qc

print("k643c / H415: S10-Kette als Schaltung (zustandsabhaengige Ry-Drehungen, UCRY)")
for nm, mv in (("m = 0", 0.0), ("m = beta_sym", BETA), ("m = m_M", MM)):
    print(f"\n{nm}  (m = {mv:.7f}); Ausgang + = Qubit |0>")
    for k in range(1, 7):
        n = k + 1
        pr = Statevector.from_instruction(circuit(mv, n)).probabilities_dict()
        p_same = pr.get('0' * n, 0.0) + pr.get('1' * n, 0.0)
        a, b = (1 + mv) / 2, (1 - mv) / 2
        mix = a**n + b**n
        # Verlaufswahrscheinlichkeit gegen Gemisch fuer alle Verlaeufe
        worst = 0.0
        for seq, p in ((s, pr.get(''.join('0' if x == 1 else '1' for x in reversed(s)), 0.0)) for s in itertools.product((1, -1), repeat=n)):
            u = sum(1 for x in seq if x == 1); d = n - u
            worst = max(worst, abs(p - 0.5 * (a**u * b**d + b**u * a**d)))
        extra = f", 2^(-k) = {2.0**(-k):.12f}" if mv == 0 else ""
        print(f"   k = {k}: P(alle {n} gleich) = {p_same:.12f}, Gemisch a^(k+1)+b^(k+1) = {mix:.12f}, Differenz {p_same - mix:+.1e}{extra}; groesste Abweichung aller {2**n} Verlaeufe vom Gemisch {worst:.1e}")
