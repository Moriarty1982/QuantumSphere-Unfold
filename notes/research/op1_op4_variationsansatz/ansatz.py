from math import sqrt


beta = 0.5494056  # Festgeschriebener Registerwert, nur zur Einordnung.
field_ratio = (1 + beta**2) / (1 - beta**2)
magnetic_weight = beta**2 / (1 + beta**2)
flavor_ratio = beta / sqrt(1 - beta**2)

print(f"beta (Register) = {beta}")
print(f"X = {field_ratio:.9f}")
print(f"B-Energieanteil = {magnetic_weight:.9f}")
print(f"beta^2 (H9) = {beta**2:.9f}")
print(f"Noetiges Flavour-Amplitudenverhaeltnis = {flavor_ratio:.9f}")
