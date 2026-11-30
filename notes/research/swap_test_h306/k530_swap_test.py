"""k530 (H306, Erkundung, nicht blind): Hypothese gegen Messung mit einem Prüf-Qubit.

Teil 1  SWAP-Test-Schaltung (Qiskit Statevector) gegen 1/2 + 1/2 |<A|B>|^2   (H306a)
Teil 2  Paritätsvergleich (zwei CNOT, Marcs "XOR") gegen p_A(1-p_B)+p_B(1-p_A) (H306b)
Teil 3  Register v5.7.0 (volles Mischungsmodell) gegen JUNO 2026 / NuFIT 6.1   (H306c)
Teil 4  Diskrete Bits (Oktant, Vorzeichen sin delta, Massenordnung) mit Paritätsvergleich

Aufruf: python k530_swap_test.py > k530_out.txt   (Vorab-Notiz Vorab_H306_SWAP_Test.md)
Der Coprozessor (qam/examples/coprocessor) wird nicht benutzt und nicht verändert.
"""
import math

import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

SEED = 20261130
rng = np.random.default_rng(SEED)


# ------------------------------------------------------------------ Schaltungen
def pad(v, n):
    """Vektor auf 2^n Einträge auffüllen und normieren."""
    w = np.zeros(2 ** n, dtype=complex)
    w[: len(v)] = v
    return w / np.linalg.norm(w)


def swap_test_circuit(a, b, n):
    """Prüf-Qubit 0, Register A = Qubits 1..n, Register B = Qubits n+1..2n."""
    qc = QuantumCircuit(1 + 2 * n)
    qc.initialize(pad(a, n), list(range(1, n + 1)))
    qc.initialize(pad(b, n), list(range(n + 1, 2 * n + 1)))
    qc.h(0)
    for k in range(n):
        qc.cswap(0, 1 + k, 1 + n + k)
    qc.h(0)
    return qc


def p0_swap(a, b, n):
    return float(Statevector(swap_test_circuit(a, b, n)).probabilities([0])[0])


def parity_circuit(a, b):
    """Prüf-Qubit 0, A = Qubit 1, B = Qubit 2; c = a XOR b."""
    qc = QuantumCircuit(3)
    qc.initialize(pad(a, 1), [1])
    qc.initialize(pad(b, 1), [2])
    qc.cx(1, 0)
    qc.cx(2, 0)
    return qc


def p1_parity(a, b):
    return float(Statevector(parity_circuit(a, b)).probabilities([0])[1])


def rand_state(d):
    v = rng.normal(size=d) + 1j * rng.normal(size=d)
    return v / np.linalg.norm(v)


def overlap(a, b):
    return abs(np.vdot(a / np.linalg.norm(a), b / np.linalg.norm(b))) ** 2


print("k530 (H306): Hypothese gegen Messung mit einem Prüf-Qubit. Startwert", SEED)
print("=" * 100)

# ------------------------------------------------------------------ Teil 1
print("Teil 1 (H306a): SWAP-Test, P0 gegen 1/2 + 1/2 |<A|B>|^2, je 200 Zufallspaare")
worst_a = 0.0
for d, n in ((2, 1), (3, 2), (9, 4)):
    dev = 0.0
    for _ in range(200):
        a, b = rand_state(d), rand_state(d)
        dev = max(dev, abs(p0_swap(a, b, n) - (0.5 + 0.5 * overlap(a, b))))
    worst_a = max(worst_a, dev)
    print(f"  Dimension {d} in {n} Qubit(s) je Register, {1 + 2 * n} Qubits gesamt: größte Abweichung {dev:.2e}")
print(f"  Kriterium <= 1e-12: {'erfüllt' if worst_a <= 1e-12 else 'VERFEHLT'}")

# ------------------------------------------------------------------ Teil 2
print("\nTeil 2 (H306b): Paritätsvergleich (CNOT A->c, CNOT B->c), 200 Zufallspaare")
dev = 0.0
for _ in range(200):
    a, b = rand_state(2), rand_state(2)
    pa, pb = abs(a[1]) ** 2, abs(b[1]) ** 2
    dev = max(dev, abs(p1_parity(a, b) - (pa * (1 - pb) + pb * (1 - pa))))
print(f"  größte Abweichung von p_A(1-p_B)+p_B(1-p_A): {dev:.2e}  Kriterium <= 1e-12: {'erfüllt' if dev <= 1e-12 else 'VERFEHLT'}")
plus = np.array([1, 1]) / math.sqrt(2)
minus = np.array([1, -1]) / math.sqrt(2)
for name, a, b in (("|0>,|0>", np.array([1, 0]), np.array([1, 0])), ("|0>,|1>", np.array([1, 0]), np.array([0, 1])),
                   ("|+>,|+>", plus, plus), ("|+>,|->", plus, minus)):
    print(f"  {name:8s}  Parität P(c=1) = {p1_parity(a, b):.6f}   SWAP-Test P0 = {p0_swap(a, b, 1):.6f}  (F = {overlap(a, b):.6f})")
print("  Lesart: XOR vergleicht nur die Gewichte von |1>; gleiche Überlagerungen sehen aus wie Zufall (1/2). Der SWAP-Test sieht F.")

# ------------------------------------------------------------------ Teil 3
print("\nTeil 3 (H306c, nicht blind): Register v5.7.0 gegen Daten, Zeilen der PMNS-Matrix als Zustände")
REG = dict(s12=0.30405, s13=0.02180, s23=0.49449, d=101.5)          # Full-s12/s13/s23/delta (r80); 258.5 gibt dieselben Beträge
DATA = dict(s12=(0.3036, 0.0064, "JUNO 2026"), s13=(0.02248, 0.00056, "NuFIT 6.1"),
            s23=(0.470, 0.017, "NuFIT 6.1"), d=(212.0, 34.0, "NuFIT 6.x, wie k447"))


def pmns_abs2(s12, s13, s23, d):
    """|U_alpha i|^2 in Standardparametrisierung (Majorana-Phasen fallen heraus)."""
    c12, c13, c23 = math.sqrt(1 - s12), math.sqrt(1 - s13), math.sqrt(1 - s23)
    r12, r13, r23 = math.sqrt(s12), math.sqrt(s13), math.sqrt(s23)
    e = np.exp(1j * math.radians(d))
    U = np.array([
        [c12 * c13, r12 * c13, r13 / e],
        [-r12 * c23 - c12 * r23 * r13 * e, c12 * c23 - r12 * r23 * r13 * e, r23 * c13],
        [r12 * r23 - c12 * c23 * r13 * e, -c12 * r23 - r12 * c23 * r13 * e, c23 * c13]])
    return np.abs(U) ** 2



def theta12_state(s12):
    return np.array([math.sqrt(1 - s12), math.sqrt(s12)])


Preg = pmns_abs2(**REG)
Preg_m = pmns_abs2(REG["s12"], REG["s13"], REG["s23"], 360 - 101.5)
print(f"  Beträge sind blind für das Vorzeichen von δ: max |P(101,5°) − P(258,5°)| = {np.abs(Preg - Preg_m).max():.1e}")
Pdat = pmns_abs2(*(DATA[k][0] for k in ("s12", "s13", "s23", "d")))
print("  |U|² Register:", np.array2string(Preg, precision=5).replace("\n", ""))
print("  |U|² Daten   :", np.array2string(Pdat, precision=5).replace("\n", ""))

N = 200_000
draw = {k: rng.normal(DATA[k][0], DATA[k][1], N) for k in DATA}
for k in ("s12", "s13", "s23"):
    draw[k] = np.clip(draw[k], 1e-6, 1 - 1e-6)


def F_rows(P, Q):
    f = {a: float(np.sum(np.sqrt(P[k] * Q[k])) ** 2) for k, a in enumerate("eμτ")}
    f["Matrix"] = float((np.sum(np.sqrt(P * Q)) / 3) ** 2)
    return f


Freg = F_rows(Preg, Pdat)
Freg["θ12 allein"] = overlap(theta12_state(REG["s12"]), theta12_state(DATA["s12"][0]))
scatter = {k: np.empty(N) for k in Freg}
for i in range(N):
    Pi = pmns_abs2(draw["s12"][i], draw["s13"][i], draw["s23"][i], draw["d"][i])
    fi = F_rows(Pi, Pdat)
    for k in fi:
        scatter[k][i] = 1 - fi[k]
    scatter["θ12 allein"][i] = 1 - overlap(theta12_state(draw["s12"][i]), theta12_state(DATA["s12"][0]))

print(f"\n  Abstand D = 1 − F (Register gegen Datenmittel) und Lage in der Datenstreuung ({N} Ziehungen):")
print(f"  {'Zustand':12s} {'F':>14s} {'D':>10s} {'Median D_Streu':>15s} {'q':>8s}  {'Urteil':10s} {'Qiskit-F − F':>13s}  {'N für σ_D ≤ D/3':>16s}")
worst_q, worst_c = 0.0, 0.0
qiskit_dims = {"e": (3, 2), "μ": (3, 2), "τ": (3, 2), "Matrix": (9, 4), "θ12 allein": (2, 1)}
for k in ("e", "μ", "τ", "Matrix", "θ12 allein"):
    D = 1 - Freg[k]
    q = float(np.mean(scatter[k] <= D))
    if k == "θ12 allein":
        a, b = theta12_state(DATA["s12"][0]), theta12_state(REG["s12"])
    elif k == "Matrix":
        a, b = np.sqrt(Pdat).reshape(9) / math.sqrt(3), np.sqrt(Preg).reshape(9) / math.sqrt(3)
    else:
        r = "eμτ".index(k)
        a, b = np.sqrt(Pdat[r]), np.sqrt(Preg[r])
    Fq = 2 * p0_swap(a, b, qiskit_dims[k][1]) - 1
    worst_c = max(worst_c, abs(Fq - Freg[k]))
    worst_q = max(worst_q, q)
    Nshots = math.ceil(18 / D) if D > 0 else float("inf")      # sigma_D ~ sqrt(2 D / N) <= D/3
    print(f"  {k:12s} {Freg[k]:14.10f} {D:10.2e} {np.median(scatter[k]):15.2e} {q:8.4f}  "
          f"{'verträglich' if q <= 0.9973 else 'Spannung':10s} {Fq - Freg[k]:13.1e}  {Nshots:16,d}")
print(f"  Kriterium H306c (alle q <= 0,9973): {'erfüllt' if worst_q <= 0.9973 else 'VERFEHLT'};"
      f" Kontrolle Qiskit gegen direkte Rechnung {worst_c:.1e} (<= 1e-12: {'erfüllt' if worst_c <= 1e-12 else 'VERFEHLT'})")

print("\n  Zum Vergleich die Einzelabstände der Registerzeilen (wie r80/k526):")
for k in ("s12", "s13", "s23"):
    print(f"    sin²{k[1:]}: Register {REG[k]:.5f}, Daten {DATA[k][0]} ± {DATA[k][1]} ({DATA[k][2]}): {(REG[k] - DATA[k][0]) / DATA[k][1]:+.2f} σ")
print(f"    δ_CP: Register 258,5° (mit H125) bzw. 101,5°, Daten 212° ± 34°: {(258.5 - 212) / 34:+.2f} σ bzw. {(101.5 - 212) / 34:+.2f} σ")

# Stichprobe: Messung des Prüf-Qubits mit endlicher Schusszahl
print("\n  Stichprobe des Prüf-Qubits (Zeile e und Matrix), N = 10^6 Schüsse, Startwert fest:")
for k, (a, b, n) in {"e": (np.sqrt(Pdat[0]), np.sqrt(Preg[0]), 2),
                     "Matrix": (np.sqrt(Pdat).reshape(9) / math.sqrt(3), np.sqrt(Preg).reshape(9) / math.sqrt(3), 4)}.items():
    sv = Statevector(swap_test_circuit(a, b, n))
    sv.seed(SEED)
    counts = sv.sample_counts(1_000_000, qargs=[0])
    P0 = counts.get("0", 0) / 1_000_000
    P0t = 0.5 + 0.5 * Freg[k]
    sig = math.sqrt(P0t * (1 - P0t) / 1_000_000)
    Dest = 1 - (2 * P0 - 1)
    print(f"    {k:7s} P0 gemessen {P0:.6f}, erwartet {P0t:.6f}, Abstand {(P0 - P0t) / sig:+.2f} σ_Schuss; "
          f"geschätztes D = {Dest:.2e} ± {2 * sig:.1e} (wahr {1 - Freg[k]:.2e})")

# ------------------------------------------------------------------ Teil 4
print("\nTeil 4: diskrete Bits mit dem Paritätsvergleich (Bit 1 = 'ja'); Hypothese scharf, Messung als Wahrscheinlichkeit")


def ncdf(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


bits = [
    ("θ₂₃ im oberen Oktanten", 0.0, 1 - ncdf((0.5 - 0.470) / 0.017), "Register 0,49449 < ½ (unten); Daten Gauß-Näherung"),
    ("sin δ < 0 (H125)", 1.0, ncdf((212 - 180) / 34) - ncdf((212 - 360) / 34), "H125: ja; Daten 212° ± 34° auf (180°, 360°)"),
]
for name, hyp, pm, note in bits:
    a = np.array([math.sqrt(1 - pm), math.sqrt(pm)])
    b = np.array([math.sqrt(1 - hyp), math.sqrt(hyp)])
    print(f"  {name:26s} P(Messung = 1) = {pm:.4f}, Hypothese = {int(hyp)} -> Parität P(c=1) = {p1_parity(a, b):.4f}"
          f"  (SWAP-Test F = {overlap(a, b):.4f}); {note}")
print("  Massenordnung (H227 NO): Messgröße ist eine Präferenz (Δχ²), kein Zustand; ohne festgelegte Umrechnung nicht kodiert.")
print("  Lesart: bei scharfer Hypothese gilt P(c=1) = 1 − F; dann sagen Parität und SWAP-Test dasselbe.")
