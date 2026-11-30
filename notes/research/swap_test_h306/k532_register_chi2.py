"""k532 (H308, Erkundung, nicht blind): das ganze Register v5.7.0 im chi^2-Prüf-Qubit (Kodierung H307),
Zählpostulat gegen 1/2 ln 3 im selben Test.

Aufruf: python k532_register_chi2.py > k532_out.txt   (Vorab-Notiz Vorab_H308_Register_Chi2.md)
Modellzeilen aus k525_modell.py (Import, keine Kopie).  Register unverändert.
"""
import math
import os
import sys

import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "abhaengigkeiten_modellgroessen_k525"))
from k525_modell import P0, REGISTER, rows  # noqa: E402

B_COUNT, B_RAP = 0.5494056410, 0.5 * math.log(3)
NQ = 5

# Messungen: Name -> (Registerzeile, Messwert, sigma, Quelle)
dm21, s21, dm31, s31 = 7.537e-5, 0.097e-5, 2.511e-3, 0.0205e-3
R_DATA = dm21 / dm31
R_SIG = R_DATA * math.hypot(s21 / dm21, s31 / dm31)
MEAS = {
    "m_W [GeV]": ("H15 m_W [GeV]", 80.3625, math.hypot(0.0077, 0.0018), "PDG 2026 (+ m_Z wie k527)"),
    "Ω_m (DESI)": ("H96 Ω_m", 0.2975, 0.0086, "DESI DR2 BAO"),
    "Ω_m (Planck)": ("H96 Ω_m", 0.315, 0.007, "Planck 2018"),
    "m_τ Koide [MeV]": ("H227 m_τ Koide [MeV]", 1776.93, 0.09, "PDG"),
    "m_τ H102 [MeV]": ("H102 m_τ [MeV]", 1776.93, 0.09, "PDG"),
    "R = Δm²21/Δm²31": ("H100 R (A)", R_DATA, R_SIG, "NuFIT 6.1"),
    "sin²θ12 voll": ("Voll sin²θ₁₂", 0.3036, 0.0064, "JUNO 2026"),
    "sin²θ12 H9": ("H9 sin²θ₁₂", 0.3036, 0.0064, "JUNO 2026"),
    "sin²θ13": ("Voll sin²θ₁₃", 0.02248, 0.00056, "NuFIT 6.1"),
    "sin²θ23": ("Voll sin²θ₂₃", 0.470, 0.017, "NuFIT 6.1"),
    "δ_CP (H125)": ("Voll δ_CP [Grad]", 212.0, 34.0, "NuFIT 6.x, wie k447"),
    "δ_CP (101,5°)": ("Voll δ_CP [Grad]", 212.0, 34.0, "NuFIT 6.x, wie k447"),
}
CORE = ["m_W [GeV]", "Ω_m (DESI)", "m_τ Koide [MeV]", "R = Δm²21/Δm²31", "sin²θ12 voll", "sin²θ13", "sin²θ23", "δ_CP (H125)"]
VARIANTS = {
    "Kernsatz": CORE,
    "H102 statt Koide": [m if m != "m_τ Koide [MeV]" else "m_τ H102 [MeV]" for m in CORE],
    "Planck statt DESI": [m if m != "Ω_m (DESI)" else "Ω_m (Planck)" for m in CORE],
    "δ 101,5° statt H125": [m if m != "δ_CP (H125)" else "δ_CP (101,5°)" for m in CORE],
    "H9 statt volles θ12": [m if m != "sin²θ12 voll" else "sin²θ12 H9" for m in CORE],
}


def prediction(name, r):
    v = r[MEAS[name][0]]
    if name == "δ_CP (H125)":
        v = 360.0 - v                     # Spiegelsetzung S1 (H125): sin δ < 0, 258,5°
    return v


def pull(name, pred):
    _, mu, sig, _ = MEAS[name]
    dx = pred - mu
    if name.startswith("δ_CP"):
        dx = (dx + 180.0) % 360.0 - 180.0
    return dx / sig


def packets(z, n=NQ, pad=6.0):
    """Gauß-Pakete in Einheiten des Messfehlers (Messung bei 0, Hypothese bei z)."""
    x = np.linspace(min(0.0, z) - pad, max(0.0, z) + pad, 2 ** n)
    m, h = np.exp(-x ** 2 / 4), np.exp(-(x - z) ** 2 / 4)
    return m / np.linalg.norm(m), h / np.linalg.norm(h)


def swap_F(z, n=NQ):
    a, b = packets(z, n)
    qc = QuantumCircuit(1 + 2 * n)
    qc.initialize(a.astype(complex), list(range(1, n + 1)))
    qc.initialize(b.astype(complex), list(range(n + 1, 2 * n + 1)))
    qc.h(0)
    for k in range(n):
        qc.cswap(0, 1 + k, 1 + n + k)
    qc.h(0)
    return 2 * float(Statevector(qc).probabilities([0])[0]) - 1


def chi2_p(chi2, dof):
    x = chi2 / 2.0
    if dof % 2 == 0:
        return math.exp(-x) * sum(x ** j / math.factorial(j) for j in range(dof // 2))
    raise ValueError


print("k532 (H308): ganzes Register v5.7.0 im χ²-Prüf-Qubit; Zählpostulat gegen ½ ln 3")
print("=" * 112)
print(f"β Zählpostulat = {B_COUNT:.10f}, ½ ln 3 = {B_RAP:.10f}; {NQ} Qubits je Größe und Register ({2 * NQ + 1} Qubits je SWAP-Test)")

# Kontrolle: Modellzeilen gegen Register (gedruckte Rundung)
pc = dict(P0); pc["beta"] = B_COUNT
rc = rows(pc)
pr = dict(P0); pr["beta"] = B_RAP
rr = rows(pr)
bad = []
for name in MEAS:
    row = MEAS[name][0]
    reg = REGISTER[row]
    digits = len(f"{reg}".split(".")[1]) if "." in f"{reg}" else 0
    if abs(round(rc[row], digits) - reg) > 1.01 * 10 ** (-digits):
        bad.append((row, rc[row], reg))
print(f"Kontrolle: Modellzeilen bei β = Zählpostulat gegen Register (gedruckte Rundung): "
      f"{'alle stimmen' if not bad else 'ABWEICHUNG ' + str(bad)}")

print(f"\n{'Größe':18s} {'Messung':>22s} {'Zählpostulat':>14s} {'z':>7s} {'χ² (Qubit)':>11s} {'½ ln 3':>14s} {'z':>7s} {'χ² (Qubit)':>11s}  Quelle")
res, worst = {}, 0.0
for name, (row, mu, sig, src) in MEAS.items():
    out = []
    for r in (rc, rr):
        v = prediction(name, r)
        z = pull(name, v)
        F = swap_F(z)
        c = -4 * math.log(F)
        worst = max(worst, abs(c - z * z))
        out.append((v, z, c))
    res[name] = out
    (v1, z1, c1), (v2, z2, c2) = out
    print(f"{name:18s} {mu:>13.6g} ± {sig:<7.2g} {v1:14.7g} {z1:+7.3f} {c1:11.6f} {v2:14.7g} {z2:+7.3f} {c2:11.6f}  {src}")
print(f"Kriterium H308a: größte Abweichung |−4 ln F − z²| = {worst:.1e} -> {'erfüllt' if worst <= 1e-6 else 'VERFEHLT'}")

print(f"\n{'Variante':22s} {'FG':>3s} {'χ² Zählp.':>10s} {'p':>8s} {'F gesamt':>10s} {'χ² ½ln3':>10s} {'p':>8s} {'Δχ² (½ln3 − Zählp.)':>21s}  Urteil")
for vname, sel in VARIANTS.items():
    c1 = sum(res[m][0][2] for m in sel)
    c2 = sum(res[m][1][2] for m in sel)
    p1, p2 = chi2_p(c1, len(sel)), chi2_p(c2, len(sel))
    d = c2 - c1
    verdict = ("verträglich" if p1 >= 0.0027 else "Spannung") + "; β " + (
        "unentschieden" if abs(d) < 1 else ("Zählpostulat bevorzugt" if d > 0 else "½ ln 3 bevorzugt"))
    print(f"{vname:22s} {len(sel):3d} {c1:10.4f} {p1:8.4f} {math.exp(-c1 / 4):10.3e} {c2:10.4f} {p2:8.4f} {d:+21.4f}  {verdict}")

print("\nBeitrag je Größe zum Kernsatz (Zählpostulat), absteigend:")
core = sorted(CORE, key=lambda m: -res[m][0][2])
tot = sum(res[m][0][2] for m in CORE)
for m in core:
    print(f"  {m:18s} χ² = {res[m][0][2]:7.4f}  ({100 * res[m][0][2] / tot:5.1f} %)")
print("\nβ-abhängig sind nur m_W, Ω_m, m_τ H102 und sin²θ12 H9 (alle anderen Zeilen ändern sich um < 1e-12 relativ):")
for name in MEAS:
    row = MEAS[name][0]
    rel = abs(rr[row] - rc[row]) / abs(rc[row])
    if rel > 1e-12:
        print(f"  {name:18s} Zählp. {rc[row]:.7g} -> ½ ln 3 {rr[row]:.7g}; Δχ² = {res[name][1][2] - res[name][0][2]:+.4f}")

print("\nSchranken (kein Gauß-Paket, nicht im χ²):")
print(f"  Σm_ν (H227) = {rc['H227 Σm_ν [meV]']:.2f} meV gegen DESI DR2 + CMB < 64,2 meV (95 %): unterhalb")
print(f"  m_β (H227) = {rc['H227 m_β [meV]']:.2f} meV, m_ββ {rc['H227 m_ββ min [meV]']:.2f}–{rc['H227 m_ββ max [meV]']:.2f} meV:"
      " weit unter den heutigen Grenzen (KATRIN, KamLAND-Zen; Werte nicht im Bestand geführt)")

print("\nFür die Gegenprobe (17 Stellen): Vorhersage Zählpostulat | ½ ln 3")
for name in MEAS:
    print(f"  {name:18s} {res[name][0][0]:.17g} | {res[name][1][0]:.17g}")
for vname, sel in VARIANTS.items():
    print(f"  χ² {vname:20s} {sum(res[m][0][1] ** 2 for m in sel):.12f} | {sum(res[m][1][1] ** 2 for m in sel):.12f}")
