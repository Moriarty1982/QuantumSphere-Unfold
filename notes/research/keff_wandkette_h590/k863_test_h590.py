import math

beta_sym = 0.5494056410
beta_S = 0.549417509080936
half_ln3 = 0.5 * math.log(3)
tau0 = -2.0 * math.atan(3.0 / math.sqrt(2.0))
sigma_beta = 6.1e-5  # k526/k527

def k_eff(beta):
    return 2.0 / beta - tau0 / (2.0 * math.pi)

print("=== (a) k_eff fuer beta_sym ===")
keff = k_eff(beta_sym)
sig_keff = (2.0 / beta_sym**2) * sigma_beta
print("tau0 =", tau0, "| tau0/2pi =", tau0 / (2 * math.pi))
print("k_eff(beta_sym) =", keff)
print("k_eff - 4 =", keff - 4)
print("sigma(k_eff) =", sig_keff, "-> (k_eff-4)/sigma =", (keff - 4) / sig_keff)

print()
print("=== (b) k_eff an den Intervall-Raendern ===")
for name, b in [("1/2 ln 3", half_ln3), ("beta_S", beta_S)]:
    ke = k_eff(b)
    print("k_eff(%s = %.10f) = %.8f | k_eff - 4 = %.3e" % (name, b, ke, ke - 4))

print()
print("=== (c) Leiter-Werte zum Vergleich ===")
for k in (3, 4, 5):
    print("beta_%d = %.10f" % (k, 2.0 / (k + tau0 / (2 * math.pi))))
print("beta_sym =", beta_sym, "| beta_S (= beta_4) =", beta_S)
print("beta_S - beta_sym =", beta_S - beta_sym, "= ", (beta_S - beta_sym) / sigma_beta, "sigma")
