"""k527 (Erkundung, kein Test, Register unverändert): β_sym als einzige freie Größe, die gemessenen Werte als gesuchte Ausgabe.

Alle anderen Eingaben bleiben wie im Register.  Über das Netz (k526) wird jede β-abhängige Registerzeile gegen ihre Messung gestellt:
  m_W (H15), Ω_m (H96; DESI und Planck getrennt), sin²θ₁₂ (H9-Lesart; JUNO, NuFIT 6.1), m_τ (H102 über γ_M).
Ausgabe: bester β je Messung, gemeinsamer Wert mit Fehler, χ²-Profil, Vergleich mit Zählpostulat und ½ ln 3.
Aufruf: python3 k527_beta_gesucht.py > k527_out.txt
"""
import math, os, sys, warnings
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from k526_netz import *
from scipy.optimize import brentq
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt

net = Netz(); X0 = x0(); ib = PAR.index("beta")
S13_DATA = 0.02248
DATA = [  # (Label, Zeile, Messwert, sigma, Umrechnung Modellzeile -> Messgröße)
    ("m_W (PDG 2026)", "H15 m_W [GeV]", 80.3625, math.hypot(0.0077, 0.0018), None),
    ("Ω_m (DESI DR2 BAO)", "H96 Ω_m", 0.2975, 0.0086, None),
    ("Ω_m (Planck 2018)", "H96 Ω_m", 0.315, 0.007, None),
    ("sin²θ₁₂ (JUNO 2026), Lesart H9", "H96 Ω_m", 0.3036, 0.0064, lambda om: om / (1 - S13_DATA)),
    ("sin²θ₁₂ (NuFIT 6.1), Lesart H9", "H96 Ω_m", 0.3088, 0.0067, lambda om: om / (1 - S13_DATA)),
    ("m_τ (PDG), Lesart H102", "H102 m_τ [MeV]", 1776.93, 0.09, None),
]
def model(beta, row, conv):
    x = X0.clone(); x[ib] = beta
    v = float(net(x)[NAMES.index(row)])
    return conv(v) if conv else v
B_COUNT, B_RAP = 0.5494056410, 0.5 * math.log(3)
print("=" * 100); print("k527  β_sym gesucht: Messwerte als Zielausgabe (Erkundung)"); print("=" * 100)
print(f"Vergleichswerte: Zählpostulat β = {B_COUNT:.10f};  Rapiditätslesart ½ ln 3 = artanh ½ = {B_RAP:.10f}\n")
res = []
for lab, row, val, sig, conv in DATA:
    f = lambda b: model(b, row, conv) - val
    b = brentq(f, 0.50, 0.60, xtol=1e-14)
    h = 1e-6; d = (model(b + h, row, conv) - model(b - h, row, conv)) / (2 * h)
    sb = sig / abs(d)
    res.append((lab, b, sb))
    print(f"  {lab:34s} β = {b:.6f} ± {sb:.6f}   Zählpostulat {(B_COUNT - b) / sb:+6.2f}σ,  ½ ln 3 {(B_RAP - b) / sb:+6.2f}σ")
def combine(sel):
    w = np.array([1 / s ** 2 for _, _, s in sel]); bs = np.array([b for _, b, _ in sel])
    bm = (w * bs).sum() / w.sum(); sm = w.sum() ** -0.5
    chi = (w * (bs - bm) ** 2).sum(); return bm, sm, chi, len(sel) - 1
print()
sets = {"alle sechs": res, "ohne Planck (Ω_m nur DESI)": [r for r in res if "Planck" not in r[0]],
        "ohne H102 (m_τ)": [r for r in res if "m_τ" not in r[0]],
        "ohne Planck und H102": [r for r in res if "Planck" not in r[0] and "m_τ" not in r[0]]}
for name, sel in sets.items():
    bm, sm, chi, dof = combine(sel)
    print(f"  gemeinsam, {name:28s}: β = {bm:.6f} ± {sm:.6f}, χ²/FG = {chi:.2f}/{dof}; Zählpostulat {(B_COUNT - bm) / sm:+.2f}σ, ½ ln 3 {(B_RAP - bm) / sm:+.2f}σ")
# Profil
bb = np.linspace(0.5485, 0.5502, 171)
prof = {lab: np.array([((model(b, row, conv) - val) / sig) ** 2 for b in bb]) for lab, row, val, sig, conv in DATA}
tot = sum(prof[l] for l in prof if "Planck" not in l)
print(f"\n  χ²-Profil (ohne Planck) Minimum bei β = {bb[np.argmin(tot)]:.5f}, χ²_min = {tot.min():.2f}")
fig, ax = plt.subplots(figsize=(8, 4.5))
cols = ["#257de0", "#f47230", "#9c9c9c", "#00b894", "#f2a600", "#ee7fac"]
for (lab, *_), c in zip(DATA, cols):
    ax.plot(bb, prof[lab], color=c, lw=2, ls="--" if "Planck" in lab else "-", label=lab)
ax.plot(bb, tot, color="#191919", lw=2.5, label="Summe (ohne Planck)")
ax.axvline(B_COUNT, color="#6a4ce2", lw=1.2); ax.text(B_COUNT, 23, " Zählpostulat", color="#6a4ce2", fontsize=8, rotation=90, va="top")
ax.axvline(B_RAP, color="#008a17", lw=1.2); ax.text(B_RAP, 23, " ½ ln 3", color="#008a17", fontsize=8, rotation=90, va="top")
ax.set_ylim(0, 25); ax.set_xlim(bb[0], bb[-1]); ax.set_xlabel("β_sym"); ax.set_ylabel("χ² (Abstand zur Messung)²")
ax.set_title("β_sym gesucht: χ²-Profil je Messung (Erkundung k527)", loc="left", fontsize=10)
ax.legend(fontsize=7.5, frameon=False, loc="upper left", bbox_to_anchor=(1.0, 1.0))
for s in ("top", "right"): ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig(os.path.join(HERE, "k527_profil.png"), dpi=160)
print("Ende k527.")
