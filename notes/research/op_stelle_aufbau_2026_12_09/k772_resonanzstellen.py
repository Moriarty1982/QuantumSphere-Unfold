# k772 — Resonanzstellen des k185-Vermittlers gegen M und T
# Erkundung, NICHT BLIND (Zielwert eta = 0.6175 bekannt).
#
# Nach k771 (kein Extremum der Kopplungsenergie in eta) bleibt die Frage,
# ob die Stelle wenigstens eine Resonanzbedingung liefert, die eta festlegt,
# wenn der Vermittler seine eigene Skala m mitbringt (Anforderung A5).
#
# k185-Kinematik: omega_V^2 = 2 m^2 sinh(2 eta).  Einheiten omega_T = 1.
#   Resonanz mit T:  omega_V = omega_T  ->  2 m^2 sinh(2 eta) = 1
#   Resonanz mit M:  omega_V = omega_M  ->  2 m^2 sinh(2 eta) = cosh^2(2 eta)
#
# Fragen:
#   1. m = omega_T = 1: Wo liegen die Resonanzen in eta?  (gamma_L dort?)
#   2. m frei: Welches m legt die Resonanz auf eta_target = 0.6175?
#      Nahe Which natural value liegt m dann?

import numpy as np

ETA_TARGET = 0.6175


def gamma_L(eta):
    return np.cosh(2 * eta)


print("k772 - Resonanzstellen des k185-Vermittlers (omega_V^2 = 2 m^2 sinh(2 eta))")
print()

# Fall 1: m = 1 (Vermittler-Masse = T-Auslesefrequenz)
# Resonanz mit T: 2 sinh(2 eta) = 1
eta_T = 0.5 * np.arcsinh(0.5)
# Resonanz mit M: 2 sinh(2 eta) = cosh^2(2 eta) = 1 + sinh^2(2 eta)
#   -> s^2 - 2 s + 1 = 0 -> s = 1  (Doppelpol bei s = 1)
eta_M = 0.5 * np.arcsinh(1.0)
print("Fall 1: m = omega_T = 1")
print(f"  Resonanz mit T: eta = {eta_T:.6f}, gamma_L = {gamma_L(eta_T):.6f}")
print(f"  Resonanz mit M: eta = {eta_M:.6f}, gamma_L = {gamma_L(eta_M):.6f}"
      f"   (exakt cosh(2*0.5*arsinh 1) = sqrt(2) = {np.sqrt(2):.6f})")
print(f"  Abstand zu eta_target: {abs(eta_T - ETA_TARGET):.4f} bzw. "
      f"{abs(eta_M - ETA_TARGET):.4f}")
print()

# Fall 2: m frei, Resonanz bei eta_target
s_t = np.sinh(2 * ETA_TARGET)
c_t = np.cosh(2 * ETA_TARGET)
m_T = np.sqrt(1.0 / (2 * s_t))          # Resonanz mit T
m_M = np.sqrt(c_t**2 / (2 * s_t))       # Resonanz mit M
print("Fall 2: m frei, Resonanz auf eta_target = 0.6175 gelegt")
print(f"  Resonanz mit T verlangt m = {m_T:.6f} * omega_T")
print(f"  Resonanz mit M verlangt m = {m_M:.6f} * omega_T")
print()
print("  Vorab festgelegte Vergleichsliste fuer m/omega_T (README, vor Auswertung):")
vorab = [0.5, 1/np.sqrt(2), 2/3, 0.75, 1.0, 1.25, 1.5,
         np.log(2), np.log(3), np.sqrt(2), np.sqrt(3), np.pi/2, 5/4, 4/3]
for v in vorab:
    mark = "  <== naechster Kandidat" if abs(v - m_M) == min(abs(x - m_M) for x in vorab) else ""
    print(f"    m = {v:.6f}   Abstand zu m_M: {abs(v - m_M):.4f}{mark}")
