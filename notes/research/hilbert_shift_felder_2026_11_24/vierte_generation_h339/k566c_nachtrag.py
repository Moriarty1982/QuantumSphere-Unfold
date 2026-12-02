# k566c (H339, Nachtrag, nicht in der Vorab-Notiz): Koide-Kette nach oben (schwere vierte Generation als naechstes Koide-Tripel)
# Aufruf: python3 k566c_nachtrag.py > k566c_out.txt
import numpy as np
def kx(r1, r2):   # (s + r1 + r2)^2 = 3/2 (s^2 + r1^2 + r2^2), s vorzeichenbehaftete Wurzel
    return sorted(np.roots([1, -4 * (r1 + r2), -2 * (r1 + r2) ** 2 + 3 * (r1 ** 2 + r2 ** 2)]).real)
me, mmu, mtau = 0.51099895, 105.6583755, 1776.93
print("Geladene Leptonen, Tripel (mu, tau, x):")
for s in kx(np.sqrt(mmu), np.sqrt(mtau)): print(f"  sqrt x = {s:+.6f} MeV^1/2 -> x = {s*s/1e3:.4f} GeV")
rn = (-0.1958, 0.9440, 2.2518); mu2 = 50.11 / rn[2] ** 2
print("Neutrinos H227, Tripel (nu2, nu3, x):")
for s in kx(rn[1], rn[2]): print(f"  Wurzel {s:+.5f} -> x = {s*s*mu2:.4f} meV")
print("Grenzen: geladenes schweres Lepton < m_Z/2 = 45,6 GeV wuerde die Z-Breite aendern; LEP: > ~100 GeV.")
print("         viertes aktives Neutrino mit 1,66 eV: N_nu = 4 (Z-Breite) und Sigma m_nu >> 64,2 meV.")
