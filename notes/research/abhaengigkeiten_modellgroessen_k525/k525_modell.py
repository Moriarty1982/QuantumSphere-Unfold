"""k525 (Erkundung, kein Test): Rechenmodell aller zahlenmäßigen Zeilen des Vorhersage-Registers v5.7.0 als Funktion der Eingaben.

Jede Zeile ist hier eine eigenständige Funktion der Eingaben (keine exec-Kette).  Die Formeln folgen den Quellskripten:
  H227 (Massen):            qam/recipes/h227_masses.py (k441), Brannen-Wurzeln r_k = 1 + w cos(delta + 2 pi k/3), w^2 = 6K - 2
  H100 (R, Kandidat A):     notes/research/predictions/k222_test_h100.py
  H102, Koide-tau:          notes/research/predictions/k224_test_h102.py
  H9, H96, H15:             notes/research/op1_herkunft_beta_sym_h165/k358_empfindlichkeit.py
  Mischung (H176, H207, K2-min, volles Modell H261/H263, Bit H272): Maschinerie k370/k371/k463/k466
    (notes/research/hilbert_shift_felder_2026_11_24/mischung_h174, mischung_h175, theta12_z3_h246, mischung_spinor_h249),
    hier nachgebaut; die Kontrolle in k525_elastizitaeten.py vergleicht mit dem Register.
Der Parameter K (Postulat J, K = 2/3) ist zusätzlich als stetige Zahl eingeführt, um seine Wirkung zu zeigen (w = sqrt(6K - 2)).
Keine festen absoluten Pfade.  Import: from k525_modell import P0, INPUTS, rows
"""
import math
import numpy as np
from scipy.optimize import least_squares, brentq

R2, R3 = math.sqrt(2.0), math.sqrt(3.0)
K3 = np.arange(3)

# --------------------------------------------------------------------------------------------- Eingaben
# name: (Wert, Klasse, 1-sigma oder None, Kurzbeschreibung, Quelle)
INPUTS = {
    "beta":  (0.5494056410, "Postulat", None, "β_sym aus der Zählregel (γ_L = (1+β²)/(1−β²))", "r67"),
    "K":     (2.0 / 3.0, "Postulat", None, "Koide-Wert K = 2/3 (Gleichberechtigung J, Brannen-Gewicht √2)", "r63.7"),
    "phi":   (0.0395773407, "Messzahl", 0.00000078, "gemeinsamer Versatz φ (aus m_e/m_μ unter J)", "H158d, H168"),
    "me":    (0.51099895, "Messung", 0.00000000015, "Polmasse m_e [MeV]", "PDG"),
    "mmu":   (105.6583755, "Messung", 0.0000023, "Polmasse m_μ [MeV]", "PDG"),
    "mtau":  (1776.93, "Messung", 0.09, "Polmasse m_τ [MeV]", "PDG"),
    "dm31":  (2.511e-3, "Messung", 2.05e-5, "Δm²₃₁ [eV²], normale Ordnung", "H227"),
    "f12":   (1.0, "Messung", 0.0064 / 0.3036, "Faktor auf die Mischungsdaten sin²θ₁₂ (m_β, m_ββ)", "JUNO 2026"),
    "f13":   (1.0, "Messung", 0.00056 / 0.02248, "Faktor auf die Mischungsdaten sin²θ₁₃ (H9, m_β, m_ββ, Pin K2-min)", "NuFIT 6.1"),
    "mZ":    (91.1880, "Messung", 0.0020, "m_Z [GeV]", "PDG"),
    "lam":   (2.0 / 3.0, "Setzung", None, "Anteil 2/3: Ströme sehen c_k = (2/3) o_k", "H261"),
    "a0":    (30.0, "Setzung", None, "Lage der θ₁₂-Störung a = −a0 − x/2 [Grad] (Wörterbuch Kopie↔Kante)", "H263"),
    "xH176": (0.04478, "angepasst", 0.00091, "Ein-Zahl-Kandidat x (Versatz und Stärke tan x)", "H176"),
}
P0 = {k: v[0] for k, v in INPUTS.items()}

# Datenwerte der Quellskripte (werden mit f12/f13 skaliert)
S12_MIX, S13_MIX = 0.307, 0.0220      # H227 (k441) für m_beta, m_betabeta
S13_H9 = 0.02215                      # H9 (k358, NuFIT 6.0)
S13_PIN = 0.02248                     # K2-min, kappa an theta13 gepinnt (k370 S13)


# --------------------------------------------------------------------------------------------- Bausteine
def weight(K):
    return math.sqrt(6.0 * K - 2.0)


def brannen(delta, K):
    w = weight(K)
    return np.array([1.0 + w * math.cos(delta + 2 * math.pi * k / 3) for k in range(3)])


def gamma_L(beta):
    return (1 + beta * beta) / (1 - beta * beta)


def gamma_M(beta):
    return gamma_L(beta) * math.log(2) / (math.pi * R3)


def ratios_k224(r2, th):
    s = 1 + 2 * np.sqrt(r2) * np.cos(th + 2 * np.pi * K3 / 3)
    m = np.sort(s ** 2)
    return m / m[1]


def phi_from_masses(me, mmu, K):
    """φ = π/12 − θ_e mit θ_e aus m_e/m_μ bei festem K (Lesart H158d unter J)."""
    r2 = (3 * K - 1) / 2
    th = brentq(lambda t: ratios_k224(r2, t)[0] - me / mmu, 0.15, 0.26, xtol=1e-15)
    return math.pi / 12 - th


# Mischungs-Maschinerie (wie k370/k371/k466)
T = np.array([[0, 0, 1], [-1, 0, 0], [0, -1, 0]], float)
T2 = T @ T


def E(i, j):
    M = np.zeros((3, 3), complex); M[i, j] = 1; return M


K1 = 1j * (E(0, 2) - E(2, 0))
K2 = 1j * (-E(0, 1) + E(1, 0) + E(1, 2) - E(2, 1)) / R2
E1 = K2 / R2                                                            # Einheitsrichtung K_2 in G_anti
E2 = 1j * (E(0, 1) - E(1, 0) + E(1, 2) - E(2, 1)) / (2 * R3) - 1j * (E(0, 2) - E(2, 0)) / R3


def Cmat(rho, d):
    return np.eye(3) + rho / R2 * (np.exp(1j * d) * T + np.exp(-1j * d) * T2)


def Nhat(dnu, sb, K):
    l = brannen(dnu, K)
    l = l[np.argsort(abs(l))]
    c = l[0] - 1
    b2 = ((l[1] - l[2]) ** 2 - c ** 2) / 8
    b = sb * math.sqrt(max(b2, 0.0))
    return np.array([[1, b, c], [b, 1, -b], [c, -b, 1]], float)


def eig_sorted(M):
    v, U = np.linalg.eigh(M)
    o = np.argsort(abs(v))
    return v[o], U[:, o]


def solve_charged(P, masses, start_delta):
    sq = np.sqrt(np.array(masses)); tgt = sq / sq[2]
    f = lambda q: np.sort(abs(np.linalg.eigvalsh(Cmat(q[0], q[1]) + P)))
    res = lambda q: (f(q)[:2] / f(q)[2] - tgt[:2]) / tgt[:2]
    r = least_squares(res, [1.0, start_delta], xtol=1e-15, ftol=1e-15, gtol=1e-15)
    if np.max(abs(r.fun)) > 1e-9:
        raise RuntimeError("Massenfit der geladenen Leptonen gescheitert")
    return r.x[0], eig_sorted(Cmat(r.x[0], r.x[1]) + P)[1]


def angles(V):
    P2 = abs(V) ** 2; s13 = P2[0, 2]; s12 = P2[0, 1] / (1 - s13); s23 = P2[1, 2] / (1 - s13)
    J = np.imag(V[0, 0] * V[1, 1] * np.conj(V[0, 1]) * np.conj(V[1, 0]))
    c12, c23 = math.sqrt(1 - s12), math.sqrt(1 - s23)
    cosd = (P2[1, 0] - s12 * c23 ** 2 - c12 ** 2 * s23 * s13) / (2 * math.sqrt(s12 * c12 ** 2 * s23 * c23 ** 2 * s13))
    sind = J / (math.sqrt(s12 * (1 - s12) * s23 * (1 - s23) * s13) * (1 - s13))
    return dict(s12=s12, s23=s23, s13=s13, sd=sind, dcp=math.degrees(math.atan2(sind, cosd)) % 360, Ue1=P2[0, 0])


START_D = math.pi / 12 - 0.0395773407 + 2 * math.pi / 3                 # Startwert wie k371 (DE)


def mixing(P, x_nu, masses, K, sb=1):
    _, Ue = solve_charged(P, masses, START_D)
    Un = eig_sorted(Nhat(math.pi / 6 - x_nu, sb, K))[1]
    return angles(Ue.conj().T @ Un)


def full_model(p, s=1, sb=1, edge=-1, plane=True):
    """Volles Mischungsmodell (H261 V1, H263 Z01, Bit SÂ: s = +1; edge = +1 gibt Z11, plane=False K_2 allein)."""
    x = p["phi"]
    kap = p["lam"] * 6 * math.sqrt(2 / 3) * math.sin(x / 2)            # = 4 sqrt(2/3) sin(x/2) bei lam = 2/3
    a = math.radians(-p["a0"]) + edge * x / 2 if plane else 0.0
    P = s * kap * (math.cos(a) * E1 + math.sin(a) * E2)
    return mixing(P, x, (p["me"], p["mmu"], p["mtau"]), p["K"], sb)


# --------------------------------------------------------------------------------------------- Zeilen
def h227(p, branch_sign=-1, sector_swap=False):
    d_nu = (math.pi / 12 if sector_swap else math.pi / 6) + branch_sign * p["phi"]
    r = sorted(brannen(d_nu, p["K"]), key=lambda v: v * v)
    q = np.array([v * v for v in r])
    M = math.sqrt(p["dm31"] / (q[2] ** 2 - q[0] ** 2))
    m = M * q * 1e3                                                     # meV
    s12, s13 = S12_MIX * p["f12"], S13_MIX * p["f13"]
    u2 = np.array([(1 - s12) * (1 - s13), s12 * (1 - s13), s13])
    t = u2 * m
    return dict(sum=m.sum(), m1=m[0], m2=m[1], m3=m[2], mbeta=math.sqrt((u2 * m * m).sum()),
                mbb_min=max(0.0, 2 * t.max() - t.sum()), mbb_max=t.sum(),
                mbb_sign=abs(sum(math.copysign(1, ri) * ti for ri, ti in zip(r, t))),
                R=(q[1] ** 2 - q[0] ** 2) / (q[2] ** 2 - q[0] ** 2),
                ordering="normal" if m[1] ** 2 - m[0] ** 2 < m[2] ** 2 - m[1] ** 2 else "inverted")


def phase_theta(m):
    v = np.sqrt(m); xx = v / v.mean() - 1
    A = np.sqrt(2 * (xx ** 2).sum() / 3)
    return np.arccos(np.clip(4 * np.prod(xx) / A ** 3, -1, 1)) / 3


def h100_A(p):
    te = phase_theta(np.array([p["me"], p["mmu"], p["mtau"]]))
    q = np.sort(brannen(te + math.pi / 12, p["K"]) ** 2)
    return (q[1] ** 2 - q[0] ** 2) / (q[2] ** 2 - q[0] ** 2)


def h102(p):
    th = (math.pi / 4 - gamma_M(p["beta"]) / 2) / 3
    r2 = brentq(lambda r: ratios_k224(r, th)[0] - p["me"] / p["mmu"], 0.45, 0.55, xtol=1e-16)
    return ratios_k224(r2, th)[2] * p["mmu"]


def koide_tau(p):
    r2 = (3 * p["K"] - 1) / 2
    th = brentq(lambda t: ratios_k224(r2, t)[0] - p["me"] / p["mmu"], 0.15, 0.26, xtol=1e-16)
    return ratios_k224(r2, th)[2] * p["mmu"]


def h176(p):
    x = p["xH176"]
    P = math.tan(x) * (K1 + K2) / R2
    return mixing(P, x, (p["me"], p["mmu"], p["mtau"]), p["K"])


def h207(p):
    x = p["phi"]
    return mixing(math.tan(x) * R2 * E1, x, (p["me"], p["mmu"], p["mtau"]), p["K"])


def k2_pinned(p):
    x = p["phi"]; target = S13_PIN * p["f13"]; ms = (p["me"], p["mmu"], p["mtau"])
    g = lambda k: mixing(k * E1, x, ms, p["K"])["s13"] - target
    k = brentq(g, 0.03, 0.1, xtol=1e-14)
    o = mixing(k * E1, x, ms, p["K"]); o["kappa"] = k
    return o


def rows(p):
    """Alle zahlenmäßigen Registerzeilen (Name -> Wert); Einheiten wie im Register."""
    h = h227(p); f = full_model(p); a = h176(p); b = h207(p); c = k2_pinned(p)
    beta = p["beta"]; gl = gamma_L(beta)
    out = {
        "H227 Σm_ν [meV]": h["sum"],
        "H227 m₁ [meV]": h["m1"], "H227 m₂ [meV]": h["m2"], "H227 m₃ [meV]": h["m3"],
        "H227 m_β [meV]": h["mbeta"],
        "H227 m_ββ min [meV]": h["mbb_min"], "H227 m_ββ max [meV]": h["mbb_max"],
        "H100 R (A)": h100_A(p),
        "H9 sin²θ₁₂": beta ** 2 / (1 - S13_H9 * p["f13"]),
        "H176 sin²θ₁₂": a["s12"], "H176 sin²θ₂₃": a["s23"], "H176 sin²θ₁₃": a["s13"], "H176 |sin δ|": abs(a["sd"]),
        "K2-min sin²θ₁₂ (gepinnt)": c["s12"], "K2-min sin²θ₁₂ (tan φ)": b["s12"],
        "H207 sin²θ₂₃": b["s23"], "H207 sin²θ₁₃": b["s13"],
        "Voll sin²θ₁₂": f["s12"], "Voll sin²θ₂₃": f["s23"], "Voll sin²θ₁₃": f["s13"], "Voll δ_CP [Grad]": f["dcp"],
        "H96 Ω_m": beta ** 2,
        "H15 m_W [GeV]": p["mZ"] * gl / math.sqrt(1 + gl * gl),
        "H102 m_τ [MeV]": h102(p),
        "H227 m_τ Koide [MeV]": koide_tau(p),
    }
    return out


# Registerwerte zum Vergleich (register_v5_7_0.json, gedruckte Rundung)
REGISTER = {
    "H227 Σm_ν [meV]": 59.30, "H227 m₁ [meV]": 0.379, "H227 m₂ [meV]": 8.808, "H227 m₃ [meV]": 50.11,
    "H227 m_β [meV]": 8.87, "H227 m_ββ min [meV]": 1.29, "H227 m_ββ max [meV]": 4.00,
    "H100 R (A)": 0.030839, "H9 sin²θ₁₂": 0.30862,
    "H176 sin²θ₁₂": 0.3019, "H176 sin²θ₂₃": 0.4954, "H176 sin²θ₁₃": 0.0223, "H176 |sin δ|": 0.977,
    "K2-min sin²θ₁₂ (gepinnt)": 0.3195, "K2-min sin²θ₁₂ (tan φ)": 0.3198,
    "H207 sin²θ₂₃": 0.49445, "H207 sin²θ₁₃": 0.02164,
    "Voll sin²θ₁₂": 0.30405, "Voll sin²θ₂₃": 0.49449, "Voll sin²θ₁₃": 0.02180, "Voll δ_CP [Grad]": 101.5,
    "H96 Ω_m": 0.30185, "H15 m_W [GeV]": 80.3615, "H102 m_τ [MeV]": 1777.134, "H227 m_τ Koide [MeV]": 1776.969,
}
