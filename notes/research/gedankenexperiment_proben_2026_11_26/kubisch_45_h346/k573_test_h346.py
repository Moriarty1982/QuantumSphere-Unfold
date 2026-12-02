"""k573 (Test H346): Auseinanderziehen der Mitte auf einer x^3-Bahn, Lichtachse am Ende unter 45 Grad.
Vorab: Vorab_H346_Kubisch_45.md (Commit 391d4df).
Teil A (K-a): reelle Lesart y = k t^3; Lesart R1 (Sehne 45 Grad) und R2 (Endtangente 45 Grad); Skalierung der senkrechten Achse; Winkelvergleich.
Teil B (K-b): komplexe Lesart w = z^3; Kubikwurzeln von e^{i pi/4}; Brannen-Massen am Baum; Kern-Kubus (F/sqrt2)^3 bei 45 Grad (H290).
Aufruf: python k573_test_h346.py > k573_out.txt
"""
import numpy as np
import sympy as sp

print("== Teil A (K-a): reelle Bahn y = k t^3 ==")
te = 1.0
for name, k in (("R1 Sehne 45 Grad (k te^2 = 1)", 1.0 / te**2), ("R2 Endtangente 45 Grad (3 k te^2 = 1)", 1.0 / (3 * te**2))):
    for lam in (0.5, 1.0, 2.0):
        sehne = np.degrees(np.arctan(lam * k * te**2))
        tang = np.degrees(np.arctan(lam * 3 * k * te**2))
        print(f"  {name:40s} Achsenskala lambda = {lam:3.1f}: Sehne {sehne:7.3f} Grad, Endtangente {tang:7.3f} Grad")
print("  ungerade Bahn: y(-t) = -y(t) -> ein Punkt elektrische Seite, der andere magnetische Seite (J-Paar), fuer jedes k")
B = 0.5494056
gL = (1 + B**2) / (1 - B**2)
bestand = {"45 (Kern, Licht c=1)": 45.0, "57.569 (M auf r70, arccos 1/gamma_L)": np.degrees(np.arccos(1 / gL)),
           "30": 30.0, "60": 60.0, "15 (pi/12)": 15.0, "arccos(1/3) = 70.529": np.degrees(np.arccos(1 / 3)),
           "54.736 (magischer Winkel)": np.degrees(np.arccos(1 / np.sqrt(3))), "35.264": np.degrees(np.arctan(1 / np.sqrt(2))),
           "28.81 (arctan beta_sym)": np.degrees(np.arctan(B)), "61.19": 90 - np.degrees(np.arctan(B))}
for w in (np.degrees(np.arctan(3)), np.degrees(np.arctan(1 / 3))):
    best = min(bestand.items(), key=lambda kv: abs(kv[1] - w))
    print(f"  Winkel {w:.4f} Grad: naechster Bestandswinkel {best[0]} ({best[1]:.4f}), Abstand {abs(best[1]-w):.4f} Grad")

print("\n== Teil B (K-b): komplexe Lesart w = z^3 ==")
z = sp.symbols("z")
wurzeln = sp.solve(sp.Eq(z**3, sp.exp(sp.I * sp.pi / 4)), z)
args = sorted([float(sp.N(sp.arg(r) * 180 / sp.pi)) % 360 for r in wurzeln])
print(f"  Kubikwurzeln von e^(i 45 Grad): Richtungen {[round(a, 6) for a in args]} Grad (Abstand 120)")

def brannen(delta):
    m = np.array([(1 + np.sqrt(2) * np.cos(delta + 2 * np.pi * k / 3))**2 for k in range(3)])
    return np.sort(m)
m = brannen(np.pi / 12)
K = m.sum() / np.sqrt(m).sum()**2
print(f"  Brannen bei delta = 15 Grad: m/m_max = {m/m[-1]}; K = {K:.12f}")
print(f"  m_e/m_tau = {m[0]/m[-1]:.3e};  m_mu/m_tau = {m[1]/m[-1]:.12f};  7 - 4 sqrt3 = {7-4*np.sqrt(3):.12f}")
me, mmu, mtau = 0.51099895, 105.6583755, 1776.86
sq = np.sqrt([me, mmu, mtau])
# Brannen-Phase aus den Daten: sqrt m_k = A (1 + sqrt2 cos(delta + 2 pi k/3)); Fit ueber delta
from scipy.optimize import brentq
def resid(d):
    v = np.sort(np.array([1 + np.sqrt(2) * np.cos(d + 2 * np.pi * k / 3) for k in range(3)]))
    return v[0] / v[2] - sq[0] / sq[2]
dfit = brentq(resid, 0.15, np.pi / 12)
print(f"  gemessene Lepton-Phase delta = {np.degrees(dfit):.4f} Grad; Abstand zu 15 Grad = {15-np.degrees(dfit):.4f} Grad = {np.radians(15)-dfit:.7f} rad (phi = 0.0395773)")
print(f"  m_mu/m_tau Baum gegen Daten: {m[1]/m[-1]/(mmu/mtau)-1:+.4f}")

print("  Kern-Kubus (H290): (F/sqrt2)^3 Kernteil = (cos3k - 3cosk)/(2sqrt2) + (sin3k - sin k)/(2sqrt2) e8, Richtungsteil cos2k/sqrt2")
kap = sp.symbols("kappa", real=True)
kern = (sp.cos(3 * kap) - 3 * sp.cos(kap)) / (2 * sp.sqrt(2)), (sp.sin(3 * kap) - sp.sin(kap)) / (2 * sp.sqrt(2)), sp.cos(2 * kap) / sp.sqrt(2)
for kv in (sp.pi / 4, sp.pi / 12, sp.pi / 6):
    print(f"    kappa = {sp.N(kv*180/sp.pi, 6)} Grad: {[sp.nsimplify(sp.simplify(c.subs(kap, kv))) for c in kern]}")
print("  Lesart: 45 Grad als Endrichtung der Kubus-Bewegung = Kern-Kubus -1 (H290); Anfangsrichtungen 15 + 120k = Baum (H322).")
