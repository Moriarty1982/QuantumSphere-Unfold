"""k578 (Test H351): Schwingungen von M in einem Planck-Spalt. Vorab: Vorab_H351_Schwingungen_im_Spalt.md (Commit a32132c).
Aufruf: python k578_test_h351.py > k578_out.txt"""
import numpy as np
B = 0.5494056; gL = (1 + B**2) / (1 - B**2)
hbarc = 1.973269804e-16  # GeV m
MPl = 1.220890e19; lP = 1.616255e-35
mgap_per_omega = 2 * np.cosh(np.arctanh(B)); m0_per_omega = np.sqrt(2 - gL)
print(f"m_gap/omega = {mgap_per_omega:.6f}, m0/omega = {m0_per_omega:.6f}")
massen = {"m_H 125,20 (Bestandslesart H301)": 125.20, "m_W 80,3692": 80.3692, "m_Z 91,1876": 91.1876, "v 246,21965": 246.21965}
spalte = {"l_M": 1.0, "l_T (L1, sqrt gamma_L)": np.sqrt(gL), "l_T (L2, 1/sqrt gamma_L)": 1 / np.sqrt(gL)}
print("\n== K-1: omega * eps mit eps = Planck-Laenge des Frames ==")
werte = []
for mn, mv in massen.items():
    om = mv / mgap_per_omega
    for sn, f in spalte.items():
        x = om * f / MPl   # eps = f * l_P  <->  f / M_Pl in natuerlichen Einheiten
        werte.append(x)
        print(f"  m_gap = {mn:34s} -> omega = {om:8.3f} GeV; eps = {sn:24s}: omega*eps = {x:.3e}; g^2(m0) = {np.exp(-2*m0_per_omega*x):.15f}")
print(f"  groesster Wert: {max(werte):.3e}  (< 1e-10: {max(werte) < 1e-10})")
print("\n== K-2: noetige Spaltlaenge fuer omega = 52,31 GeV (m_gap = m_H) ==")
om = 125.20 / mgap_per_omega
schw = {"Cassini, m0": 13.9862, "r50, m0": 81.5835, "Cassini, m_gap": 2.14929, "r50, m_gap": 12.5371}
for k, x in schw.items():
    eps = x * hbarc / om
    print(f"  {k:15s}: omega*eps >= {x:8.4f} -> eps >= {eps:.3e} m = {eps/lP:.3e} l_P")
print(f"  zum Vergleich: hbar c / m_W = {hbarc/80.3692:.3e} m, hbar c / m_H = {hbarc/125.20:.3e} m, hbar c / m_e = {hbarc/0.51099895e-3:.3e} m")
print("\n== K-3: noetiges omega bei eps = l_P ==")
for k, x in schw.items():
    print(f"  {k:15s}: omega >= {x*MPl:.3e} GeV = {x:.3f} M_Pl")
