"""k526 Teil 1 und 2 (Erkundung): Netz gegen k525 prüfen, dann die inverse Frage.

Teil 1: Vorwärtslauf gegen das Register, Autograd-Jacobi-Matrix gegen die Finite-Differenzen-Elastizitäten von k525.
Teil 2 (Erkundung, nicht blind, KEINE Registeränderung): Welche Werte der gesetzten Größen (β_sym, K, Anteil λ, Lage a0) würden die
heutigen Messdaten bevorzugen?  Das ist ausdrücklich kein Nachjustieren (Vorhersage-Regel r80.1): Es zeigt nur, wie weit die Daten an
den Setzungen ziehen und welche Daten sich widersprechen.
Aufruf: python3 k526_netz_pruefen.py > k526_out.txt
"""
import json, math, os, sys, warnings
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from k526_netz import *
from scipy.optimize import least_squares

net = Netz(); x = x0()
print("=" * 100); print("k526  Abhängigkeitskarte als differenzierbares Netz (Erkundung)"); print("=" * 100)
y = net(x).detach()
print("\nTeil 1a: Vorwärtslauf gegen Register (größte relative Abweichung):",
      f"{max(abs(float(v) / M.REGISTER[k] - 1) for k, v in zip(NAMES, y)):.1e}", "(gedruckte Rundung, wie k525)")
J = torch.autograd.functional.jacobian(net, x)
E = (J * x[None, :] / y[:, None]).numpy()
ref = np.array(json.load(open(os.path.join(HERE, "..", "abhaengigkeiten_modellgroessen_k525", "k525_elastizitaeten.json")))["elasticities"])
d = abs(E - ref); i, j = np.unravel_index(d.argmax(), d.shape)
print(f"Teil 1b: Autograd-Elastizitäten gegen k525 (Finite Differenzen, auf 6 Stellen gerundet): größte Abweichung {d.max():.1e} "
      f"({NAMES[i]} nach {PAR[j]}: {E[i, j]:.6f} gegen {ref[i, j]:.6f})")
netc = Netz(phi_aus_massen=True)
Jc = torch.autograd.functional.jacobian(netc, x); yc = netc(x).detach()
Ec = (Jc * x[None, :] / yc[:, None]).numpy()
tot = np.array(json.load(open(os.path.join(HERE, "..", "abhaengigkeiten_modellgroessen_k525", "k525_elastizitaeten.json")))["elasticities_total"])
cols = [PAR.index(n) for n in ("me", "mmu", "K")]
print(f"Teil 1c: mit φ als Knoten aus m_e/m_μ und K: größte Abweichung zu den totalen Elastizitäten von k525 {abs(Ec[:, cols] - tot[:, cols]).max():.1e}")
np.save(os.path.join(HERE, "k526_jacobi_autograd.npy"), E)

# ------------------------------------------------------------------ Teil 2
print("\nTeil 2 (Erkundung, nicht blind): Zug der heutigen Daten an den gesetzten Größen; Register bleibt unverändert")
DATA = [  # (Zeile, Messwert, sigma, Quelle) -- alle im Bestand geführt (k358, k370)
    ("H15 m_W [GeV]", 80.3625, 0.0077, "PDG 2026"),
    ("H96 Ω_m", 0.2975, 0.0086, "DESI DR2 BAO"),
    ("Voll sin²θ₁₂", 0.3036, 0.0064, "JUNO 2026"),
    ("Voll sin²θ₁₃", 0.02248, 0.00056, "NuFIT 6.1"),
    ("Voll sin²θ₂₃", 0.470, 0.017, "NuFIT 6.1 (oberer Fehler, Modell liegt oberhalb)"),
    ("H227 m_τ Koide [MeV]", 1776.93, 0.09, "PDG"),
]
FREE = ["beta", "K", "lam", "a0"]
idx = [NAMES.index(r[0]) for r in DATA]; fi = [PAR.index(n) for n in FREE]
mean = t([r[1] for r in DATA]); sig = t([r[2] for r in DATA])
def full_x(z):
    xx = x.clone(); xx[fi] = z * x[fi]; return xx         # z = relative Faktoren
def resid(z): return (netc(full_x(z))[idx] - mean) / sig
z0 = torch.ones(len(FREE))
r0 = resid(z0).detach().numpy()
print("  Am Registerpunkt (Setzungen wie festgeschrieben):")
for (n, v, s, q), rr in zip(DATA, r0): print(f"    {n:24s} Abstand {rr:+6.2f} σ  ({q})")
print(f"    χ² = {np.sum(r0 ** 2):.2f} bei {len(DATA)} Daten, 0 angepassten Setzungen")
sol = least_squares(lambda z: resid(t(z)).detach().numpy(), np.ones(len(FREE)),
                    jac=lambda z: torch.autograd.functional.jacobian(resid, t(z)).numpy(), xtol=1e-14, ftol=1e-14)
Jz = torch.autograd.functional.jacobian(resid, t(sol.x)).numpy()
cov = np.linalg.inv(Jz.T @ Jz)
print("  Bestanpassung der vier Setzungen an diese sechs Daten (nur zur Orientierung):")
for k, n in enumerate(FREE):
    v0 = P0[n]; v = sol.x[k] * v0; s = math.sqrt(cov[k, k]) * abs(v0)
    print(f"    {n:5s} gesetzt {v0:.10g}  bevorzugt {v:.10g} ± {s:.3g}  → Setzung liegt {(v0 - v) / s:+.2f} σ daneben")
print(f"    χ² = {np.sum(sol.fun ** 2):.2f}; Reste: " + ", ".join(f"{r[0].split()[1]} {f:+.2f}σ" for r, f in zip(DATA, sol.fun)))
corr = cov / np.sqrt(np.outer(np.diag(cov), np.diag(cov)))
print("  Korrelationen der bevorzugten Werte:\n" + "\n".join("    " + " ".join(f"{c:+.2f}" for c in row) for row in corr))
# Einzelzug: was will jede Messung allein von β bzw. K
print("  Einzelne Daten allein (jeweils eine Setzung frei):")
for n_free, rows in (("beta", ["H15 m_W [GeV]", "H96 Ω_m"]), ("K", ["H227 m_τ Koide [MeV]"])):
    k = PAR.index(n_free)
    for rname in rows:
        ii = NAMES.index(rname); dd = [d for d in DATA if d[0] == rname][0]
        def res1(z):
            xx = x.clone(); xx[k] = x[k] * z[0]; return ((netc(xx)[ii] - dd[1]) / dd[2]).reshape(1)
        s1 = least_squares(lambda z: res1(t(z)).detach().numpy(), [1.0], xtol=1e-15, ftol=1e-15)
        g = torch.autograd.functional.jacobian(res1, t(s1.x)).numpy()[0, 0]
        print(f"    {rname:24s} allein: {n_free} = {s1.x[0] * P0[n_free]:.8f} ± {abs(P0[n_free] / g):.2g}  (gesetzt {P0[n_free]:.8f})")
# H102 gegen Koide: zwei Lesarten desselben m_τ
print("  Zwei Lesarten für m_τ: H102 (über β) und Koide (über K):")
yy = netc(x).detach()
for rn in ("H102 m_τ [MeV]", "H227 m_τ Koide [MeV]"):
    print(f"    {rn:24s} {float(yy[NAMES.index(rn)]):.3f} MeV  ({(float(yy[NAMES.index(rn)]) - 1776.93) / 0.09:+.2f} σ gegen PDG)")
json.dump({"free": FREE, "best": [sol.x[k] * P0[n] for k, n in enumerate(FREE)],
           "sigma": [math.sqrt(cov[k, k]) * abs(P0[n]) for k, n in enumerate(FREE)],
           "chi2_register": float(np.sum(r0 ** 2)), "chi2_best": float(np.sum(sol.fun ** 2))},
          open(os.path.join(HERE, "k526_inverse.json"), "w"), indent=1)
print("\nEnde Teil 1/2.")
