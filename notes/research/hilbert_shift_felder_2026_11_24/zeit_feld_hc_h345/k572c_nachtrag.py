"""k572c: Nachtrag zu k572 (H345), nach der Hauptrechnung. Zwei Kontrollen fuer die Ergebnis-Notiz (nachtraeglich, nicht blind).
Aufruf: python k572c_nachtrag.py > k572c_out.txt
"""
import math

BETA = 0.5494056
mu = 2 * math.atanh(BETA); eta_b = -math.log(BETA); m = 2 * BETA / (1 + BETA ** 2)
print("1. Abgleich der zwei Frame-Leitern (hier: R bei Tiefe 0, eta = mu fuer M; H276: P bei 0, M bei eta_b = -ln beta_sym)")
print(f"   1/cosh(mu) = {1 / math.cosh(mu):.12f}; tanh(eta_b) = {math.tanh(eta_b):.12f}; sqrt(1 - m^2) = {math.sqrt(1 - m * m):.12f}; 1/gamma_L (H276) = 0.536279")
print(f"   sinh(mu) sinh(eta_b) = {math.sinh(mu) * math.sinh(eta_b):.12f} (H275 A3: sinh 2 eps * sinh eta_b = 1)")
print("2. Drehsinn der Mehrheit abseits der Wand (c sigma > 0): eta_Kern = +3 c sigma, eta_Richtung = -c sigma")
for name, H, T8 in (("Kern", 1.5, +1), ("Richtungen", 0.5, -1)):
    sgn_z = T8                      # Vorzeichen von z auf der Seite c sigma > 0
    rate_I = -H * sgn_z             # Phasenrate der Mehrheit bezueglich I = R(e8), in Einheiten von c
    rate_L = rate_I * T8            # bezueglich L(e8) = T8 I
    print(f"   {name}: Phasenrate der Mehrheit bezueglich R(e8): {rate_I:+.1f} c; bezueglich L(e8): {rate_L:+.1f} c")
print("   also: abseits der Wand laufen Kern und Richtungen bezueglich L(e8) gleichsinnig (-3/2, -1/2), bezueglich R(e8) gegensinnig.")
