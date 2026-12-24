"""Bild zu k926: beta-Werte aus Teil b (und d) nahe dem Fenster A. Aufruf: python3 k926_bild.py"""
import os, json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HIER = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HIER, "k926_daten.json")) as fh:
    D = json.load(fh)
b = [float(w["beta"]) for w in D["b"]["werte"] if w["beta"] is not None]
d = {k: float(v) for k, v in D["d"].items()}
bs, hl = float(D["K0"]["beta_sym"]), float(D["K0"]["halfln3"])
FA = (0.549074, 0.549784)

fig, (a1, a2) = plt.subplots(2, 1, figsize=(6, 4), dpi=200)
for ax, (lo, hi) in ((a1, (0.50, 0.60)), (a2, (0.5490, 0.5498))):
    ax.axvspan(*FA, color="0.85", label="Fenster A")
    ax.axvline(bs, color="C3", lw=1.2, label="β_sym")
    ax.axvline(hl, color="C0", lw=1.2, ls="--", label="½ ln 3")
    ax.set_xlim(lo, hi)
    ax.set_ylim(0, 1)
    ax.set_yticks([])
    ax.tick_params(labelsize=7)
a1.vlines([x for x in b if 0.50 <= x <= 0.60], 0.05, 0.40, color="k", lw=0.8)
a1.plot([x for x in d.values() if 0.50 <= x <= 0.60], [0.70] * sum(0.50 <= x <= 0.60 for x in d.values()), "D", ms=4, mfc="none", mec="C2", ls="none")
a1.set_title("Ausschnitt [0,50; 0,60]: Teil b (Striche unten), Teil d (Rauten)", fontsize=8)
n = sum(abs(x - hl) < 1e-12 for x in b)
a2.plot([hl], [0.30], "ko", ms=5, label="Teil b")
a2.plot([d["D_T_mi"], d["D_Z_0"]], [0.62, 0.62], "D", ms=5, mfc="none", mec="C2", ls="none", label="Teil d (Kontrollen)")
a2.annotate(f"{n} Kombinationen aus b\nliegen exakt auf ½ ln 3", (hl, 0.30), (0.54913, 0.25), fontsize=7,
            arrowprops=dict(arrowstyle="-", lw=0.6))
a2.set_title("Ausschnitt [0,5490; 0,5498]", fontsize=8)
a2.set_xlabel("β", fontsize=8)
a2.ticklabel_format(axis="x", useOffset=False)
h, l = a2.get_legend_handles_labels()
fig.legend(h, l, loc="lower center", ncol=5, fontsize=7, frameon=False)
fig.tight_layout(rect=(0, 0.06, 1, 1))
fig.savefig(os.path.join(HIER, "k926_bild.png"))
