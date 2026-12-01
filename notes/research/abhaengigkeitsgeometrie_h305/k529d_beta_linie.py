"""k529d (Nachtrag zu H305c, nicht blind): Linienelement längs β gegen die drei Möbius-Gruppen aus H285.
Teil 6 von k529_geometrie.py scheiterte an der Klammer der Nullstellensuche für H102 (ρ² in [0,05; 0,999] ohne Vorzeichenwechsel
am Rand des β-Bereichs).  Hier: die drei geschlossen angebbaren Zeilen (Ω_m, H9, m_W) über den ganzen Bereich, H102 dort, wo die
Lesart eine Lösung hat (Klammer durch Abtasten gesucht).  Kriterium wie in der Vorab-Notiz (Schwankung ≤ 10 % über β in [0,3; 0,8]).
Zusätzlich Nebenrechnung Metrik C mit mehr Stellen.  Aufruf: python3 k529d_beta_linie.py > k529d_out.txt
"""
import math, os, sys
import numpy as np
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "abhaengigkeiten_modellgroessen_k525"))
import k525_modell as M

P = M.P0


def closed(b):
    gl = M.gamma_L(b)
    return np.log(np.array([b * b, b * b / (1 - M.S13_H9), P["mZ"] * gl / math.sqrt(1 + gl * gl)]))


def h102(b):
    th = (math.pi / 4 - M.gamma_M(b) / 2) / 3
    g = lambda r: M.ratios_k224(r, th)[0] - P["me"] / P["mmu"]
    rs = np.linspace(0.30, 0.70, 401); v = np.array([g(r) for r in rs])
    k = np.where(np.sign(v[:-1]) != np.sign(v[1:]))[0]
    k = k[np.argmin(abs(rs[k] - 0.5))]                      # Lösung, die an die Registerlösung (ρ² ≈ 0,5) anschließt
    r2 = brentq(g, rs[k], rs[k + 1], xtol=1e-16)
    return math.log(M.ratios_k224(r2, th)[2] * P["mmu"])


def dnum(f, b, h=1e-5): return (f(b + h) - f(b - h)) / (2 * h)


betas = np.linspace(0.3, 0.8, 11)
print("k529d  H305c (nicht blind): ds/dβ längs β und Invarianz unter Schub, Drehung, Dehnung (H285)")
s3 = np.array([np.linalg.norm(dnum(closed, b)) for b in betas])
ok = []
for b in betas:
    try: ok.append(dnum(h102, b))
    except Exception: ok.append(np.nan)
ok = np.array(ok)
print("  β:                      " + " ".join(f"{b:6.2f}" for b in betas))
print("  ds/dβ (Ω_m, H9, m_W):   " + " ".join(f"{v:6.3f}" for v in s3))
print("  d ln m_τ(H102)/dβ:      " + " ".join(f"{v:6.3f}" for v in ok))
s4 = np.sqrt(s3 ** 2 + ok ** 2)
print("  ds/dβ (vier Zeilen):    " + " ".join(f"{v:6.3f}" for v in s4))
for label, s in (("drei Zeilen (Ω_m, H9, m_W)", s3), ("vier Zeilen (mit H102)", s4)):
    m = np.isfinite(s)
    print(f"  {label}; Bereich β = {betas[m].min():.2f} … {betas[m].max():.2f}:")
    for nm, w in (("Schub   ds ∝ dβ/(1−β²)", 1 - betas ** 2), ("Drehung ds ∝ dβ/(1+β²)", 1 + betas ** 2), ("Dehnung ds ∝ dβ/β", betas)):
        r = (s * w)[m]; sw = (r.max() - r.min()) / r.mean()
        print(f"     {nm:24s}: Verhältnis {r.min():.3f} … {r.max():.3f}, Schwankung {sw * 100:5.1f} % → {'invariant (≤ 10 %)' if sw <= 0.1 else 'nicht invariant'}")
print("  Am Registerpunkt β = 0,5494: Anteile an (ds/dβ)²: "
      + ", ".join(f"{n} {v:.3f}" for n, v in zip(("Ω_m", "H9", "m_W", "H102"), list(dnum(closed, P['beta']) ** 2) + [dnum(h102, P['beta']) ** 2])))

# Nebenrechnung Metrik C (oberste zwei Richtungen K und β): die zwei Richtungen wirken auf getrennte Zeilen
names = list(M.REGISTER)
def yC(dk, db):
    p = dict(P); p["K"] *= math.exp(dk); p["beta"] *= math.exp(db); p["phi"] = M.phi_from_masses(p["me"], p["mmu"], p["K"])
    r = M.rows(p); return np.log(np.array([r[n] for n in ("H15 m_W [GeV]", "H96 Ω_m", "Voll sin²θ₁₂", "Voll sin²θ₁₃", "Voll sin²θ₂₃", "H227 m_τ Koide [MeV]")]))
h = 1e-4
mixed = (yC(h, h) - yC(h, -h) - yC(-h, h) + yC(-h, -h)) / (4 * h * h)
jK = (yC(h, 0) - yC(-h, 0)) / (2 * h); jb = (yC(0, h) - yC(0, -h)) / (2 * h)
print("\n  Nebenrechnung Metrik C: Ableitungen der sechs Messzeilen (m_W, Ω_m, θ₁₂, θ₁₃, θ₂₃, m_τ Koide)")
print("     nach ln K : " + " ".join(f"{v:+.4f}" for v in jK))
print("     nach ln β : " + " ".join(f"{v:+.4f}" for v in jb))
print(f"     gemischte zweite Ableitungen: größter Betrag {abs(mixed).max():.1e}  (K und β wirken auf getrennte Zeilen → Produkt zweier Linien, flach)")
