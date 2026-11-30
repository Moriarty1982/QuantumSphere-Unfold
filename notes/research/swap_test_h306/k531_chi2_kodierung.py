"""k531 (H307, Erkundung, nicht blind): Kodierung in Einheiten der Messfehler; das Prüf-Qubit liest ein chi^2 aus.

Jede Messgröße wird ein Gauß-Paket psi(x) ~ exp(-(x-mu)^2/(4 sigma^2)) auf 2^n Gitterpunkten (n Qubits).
Messung: mu = Messwert; Hypothese: mu = Registerwert, gleiche Breite. Dann |<psi_M|psi_H>|^2 = exp(-chi^2/4), chi^2 = -4 ln F.

Aufruf: python k531_chi2_kodierung.py > k531_out.txt   (Vorab-Notiz Vorab_H307_Chi2_Kodierung.md)
"""
import math

import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

DATA = dict(s12=(0.3036, 0.0064, "JUNO 2026"), s13=(0.02248, 0.00056, "NuFIT 6.1"),
            s23=(0.470, 0.017, "NuFIT 6.1"), d=(212.0, 34.0, "NuFIT 6.x, wie k447"))
REG = {"δ = 258,5° (mit H125)": dict(s12=0.30405, s13=0.02180, s23=0.49449, d=258.5),
       "δ = 101,5°": dict(s12=0.30405, s13=0.02180, s23=0.49449, d=101.5)}


def delta(k, pred):
    """Abstand Vorhersage - Messung; delta_CP als Winkel mit kürzestem Weg."""
    dx = pred - DATA[k][0]
    if k == "d":
        dx = (dx + 180.0) % 360.0 - 180.0
    return dx


def packets(dx, sigma, n, pad=6.0):
    """Gauß-Pakete (Messung bei 0, Hypothese bei dx) auf 2^n Punkten über [min - 6 sigma, max + 6 sigma]."""
    lo, hi = min(0.0, dx) - pad * sigma, max(0.0, dx) + pad * sigma
    x = np.linspace(lo, hi, 2 ** n)
    m = np.exp(-x ** 2 / (4 * sigma ** 2))
    h = np.exp(-(x - dx) ** 2 / (4 * sigma ** 2))
    return m / np.linalg.norm(m), h / np.linalg.norm(h)


def swap_p0(a, b, n):
    qc = QuantumCircuit(1 + 2 * n)
    qc.initialize(a.astype(complex), list(range(1, n + 1)))
    qc.initialize(b.astype(complex), list(range(n + 1, 2 * n + 1)))
    qc.h(0)
    for k in range(n):
        qc.cswap(0, 1 + k, 1 + n + k)
    qc.h(0)
    return float(Statevector(qc).probabilities([0])[0])


def chi2_p(chi2, dof):
    """p-Wert der chi^2-Verteilung für gerade Freiheitsgrade (geschlossen)."""
    x = chi2 / 2.0
    return math.exp(-x) * sum(x ** j / math.factorial(j) for j in range(dof // 2))


print("k531 (H307): Prüf-Qubit liest chi^2 aus (Kodierung in Einheiten der Messfehler)")
print("=" * 100)
N1 = 6
worst = 0.0
results = {}
for label, reg in REG.items():
    print(f"\nRegister v5.7.0, {label}")
    print(f"  {'Größe':6s} {'Vorhersage':>11s} {'Messung':>16s} {'Δ/σ':>7s} {'χ² direkt':>10s} {'F (SWAP)':>12s} {'−4 ln F':>10s} {'Abw.':>9s}")
    tot_direct, tot_swap, Fprod = 0.0, 0.0, 1.0
    for k in ("s12", "s13", "s23", "d"):
        dx, s = delta(k, reg[k]), DATA[k][1]
        a, b = packets(dx, s, N1)
        F = 2 * swap_p0(a, b, N1) - 1
        c_direct, c_swap = (dx / s) ** 2, -4 * math.log(F)
        worst = max(worst, abs(c_swap - c_direct))
        tot_direct += c_direct; tot_swap += c_swap; Fprod *= F
        print(f"  {k:6s} {reg[k]:11.5f} {DATA[k][0]:9.5f}±{s:<6g} {dx / s:+7.3f} {c_direct:10.6f} {F:12.9f} {c_swap:10.6f} {c_swap - c_direct:9.1e}")
    p = chi2_p(tot_swap, 4)
    results[label] = (tot_direct, tot_swap, Fprod, p)
    print(f"  Summe: χ² direkt {tot_direct:.10f}, aus den Prüf-Qubits {tot_swap:.10f}; F gesamt {Fprod:.6f} (1 − F = {1 - Fprod:.4f},"
          f" χ²/4 = {tot_swap / 4:.4f}); p (4 FG) = {p:.4f} -> {'verträglich' if p >= 0.0027 else 'Spannung'}")
print(f"\nKriterium H307a (je Größe |−4 ln F − χ²| <= 1e-6, n = {N1}): größte Abweichung {worst:.1e} -> "
      f"{'erfüllt' if worst <= 1e-6 else 'VERFEHLT'}")

# gemeinsamer Test zweier Größen in einem Register (Produktzustand), n = 4 je Größe -> 8 + 8 + 1 = 17 Qubits
N2 = 4
reg = REG["δ = 258,5° (mit H125)"]
pa = [packets(delta(k, reg[k]), DATA[k][1], N2) for k in ("s13", "s23")]
M = np.kron(pa[1][0], pa[0][0]); H = np.kron(pa[1][1], pa[0][1])        # Qiskit: niedrige Qubits = erster Faktor rechts
Fj = 2 * swap_p0(M, H, 2 * N2) - 1
Fs = [2 * swap_p0(m, h, N2) - 1 for m, h in pa]
rel = abs(Fj / (Fs[0] * Fs[1]) - 1)
cj = -4 * math.log(Fj); cd = sum((delta(k, reg[k]) / DATA[k][1]) ** 2 for k in ("s13", "s23"))
print(f"Gemeinsamer Test θ₁₃ und θ₂₃ in einem Register ({2 * N2} Qubits je Register, {4 * N2 + 1} gesamt): F = {Fj:.9f},"
      f" Produkt der Einzel-F = {Fs[0] * Fs[1]:.9f}, relative Abweichung {rel:.1e} -> {'erfüllt' if rel <= 1e-6 else 'VERFEHLT'};"
      f" −4 ln F = {cj:.6f} gegen χ² = {cd:.6f} (n = {N2}: Abw. {cj - cd:.1e})")

# Gitterfeinheit
print("\nGitterfeinheit (θ₂₃, Δ/σ = +1,44): Abweichung −4 ln F − χ² je Zahl der Qubits n")
dx, s = delta("s23", reg["s23"]), DATA["s23"][1]
for n in (2, 3, 4, 5, 6, 7, 8):
    a, b = packets(dx, s, n)
    F = float(abs(np.dot(a, b)) ** 2)
    print(f"  n = {n}: {-4 * math.log(F) - (dx / s) ** 2:+.2e}")

# Schussrauschen
print("\nSchussrauschen: σ(χ²) aus N Schüssen des Prüf-Qubits, σ_χ² = 4 σ_F / F, σ_F = 2 sqrt(P0 (1 − P0) / N)")
for label, (cd, cs, F, p) in results.items():
    P0 = 0.5 + 0.5 * F
    for N in (1_000, 10_000, 100_000):
        sF = 2 * math.sqrt(P0 * (1 - P0) / N)
        print(f"  {label:22s} χ² = {cs:6.3f}, N = {N:>7,d}: σ_χ² = {4 * sF / F:.3f}")
