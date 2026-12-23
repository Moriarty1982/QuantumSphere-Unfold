"""Bild zu H641 (k916): links der Bereich von rho je Stufe, rechts das Spurargument zu Satz B.

Alle Zahlen stehen fest im Skript; Quelle ist k916_out.txt (Zeilen c_A1_summe, A2_min_*, A2_max_*, A2_basispaare_*).
Die Spurzahlen rechts (4 gegen 2^n) stehen im Beweis (beweis_v5_r158.tex, Lemma v5-r158.6 und Beweis von B).

Aufruf (vom Repo-Stamm): python notes/research/moreno_satz_h641/k916_bild.py
"""
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib.ticker import NullLocator

ORDNER = pathlib.Path(__file__).resolve().parent
BLAU, GRAU, ORANGE, TINTE, LEISE = "#2a78d6", "#8a8984", "#eb6834", "#0b0b0b", "#52514e"

# Quelle: k916_out.txt
BEREICH = {3: (16, 16), 4: (16, 80), 5: (8, 336)}          # Minimum, Maximum von rho
BASISPAARE = {4: (16, 48), 5: (16, 48, 80, 112)}           # Werte auf Paaren von Basiselementen

plt.rcParams.update({"font.size": 8.5, "font.family": "DejaVu Sans", "axes.edgecolor": LEISE,
                     "text.color": TINTE, "axes.labelcolor": TINTE, "xtick.color": LEISE, "ytick.color": LEISE})
fig, (li, re) = plt.subplots(1, 2, figsize=(7.2, 3.4), gridspec_kw={"width_ratios": [1, 1.05]})

# links: Bereich von rho (logarithmisch)
li.set_yscale("log")
li.set_ylim(5.5, 560)
li.set_xlim(2.5, 5.68)
for n, (lo, hi) in BEREICH.items():
    if lo == hi:
        li.plot([n], [lo], "o", ms=8, color=BLAU, zorder=3)
    else:
        li.bar(n, hi - lo, bottom=lo, width=0.3, color=BLAU, zorder=2)
for n, werte in BASISPAARE.items():
    li.plot([n + 0.27] * len(werte), werte, "_", ms=9, mew=2, color=GRAU, zorder=3)
for n, werte in BASISPAARE.items():
    for w in werte:
        li.text(n + 0.36, w, f"{w}", ha="left", va="center", fontsize=8, color=LEISE)
li.text(3, 19, "16", ha="center", va="bottom")
for n in (4, 5):
    lo, hi = BEREICH[n]
    li.text(n, hi * 1.08, f"{hi}", ha="center", va="bottom")
    li.text(n, lo / 1.08, f"{lo}", ha="center", va="top")
li.set_yticks([8, 16, 80, 336], labels=["8", "16", "80", "336"])
li.yaxis.set_minor_locator(NullLocator())
li.set_xticks([3, 4, 5], labels=["3\n(Oktonionen)", "4\n(Sedenionen)", "5"])
li.set_xlabel("Stufe n")
li.set_ylabel("ρ = ‖S‖² / (|a|²|b|² − ⟨a,b⟩²)")
li.grid(axis="y", color="#e4e3df", lw=0.6, zorder=0)
li.set_axisbelow(True)
li.set_title("ρ ist nie null (Satz B)", fontsize=10, pad=8)
li.legend(handles=[Patch(color=BLAU, label="Minimum bis Maximum"),
                   Line2D([], [], color=GRAU, marker="_", ls="", ms=9, mew=2, label="Basispaare")],
          loc="upper left", frameon=False, fontsize=8, handlelength=1.2)

# rechts: Spurargument
stufen = [2, 3, 4, 5]
x = range(len(stufen))
b = 0.34
re.bar([i - b / 2 - 0.02 for i in x], [4] * 4, width=b, color=BLAU, label="L_a liefert: 4 (auf 1, a, au, u)")
re.bar([i + b / 2 + 0.02 for i in x], [2 ** n for n in stufen], width=b, color=ORANGE, label="verlangt: 2ⁿ (Spur)")
for i, n in zip(x, stufen):
    re.text(i - b / 2 - 0.02, 4.7, "4", ha="center", va="bottom")
    re.text(i + b / 2 + 0.02, 2 ** n + 0.7, f"{2 ** n}", ha="center", va="bottom")
re.text(0, 11.5, "nur hier\ngleich:\nkein\nWiderspruch", ha="center", va="bottom", fontsize=8, color=LEISE)
re.annotate("", xy=(0, 7.4), xytext=(0, 11.3), arrowprops={"arrowstyle": "->", "color": LEISE, "lw": 0.9})
re.set_xticks(list(x), labels=[f"n = {n}" for n in stufen])
re.set_xlabel("Stufe n\n(Satz B gilt für n ≥ 3)")
re.set_ylabel("Spur von L_aᵀL_a bei |a| = 1")
re.set_yticks([0, 4, 8, 16, 32])
re.set_ylim(0, 40)
re.set_title("Der Widerspruch: 4 gegen 2ⁿ", fontsize=10, pad=8)
re.legend(loc="upper left", frameon=False, fontsize=8, handlelength=1.2)

for ax in (li, re):
    ax.spines[["top", "right"]].set_visible(False)

fig.tight_layout(w_pad=2.0)
fig.savefig(ORDNER / "k916_rho.png", dpi=200)
print("geschrieben:", "k916_rho.png")
