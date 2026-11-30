"""k526d: Grafik zu Teil 2 (Zug heutiger Daten an den Setzungen, Erkundung)."""
import json, os
import numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__))
TXT = "#191919"
inv = json.load(open(os.path.join(HERE, "k526_inverse.json")))
set_vals = {"beta": 0.5494056410, "K": 2 / 3, "lam": 2 / 3, "a0": 30.0}
lab = {"beta": "β_sym (Zählregel)", "K": "K = 2/3 (J)", "lam": "Anteil 2/3", "a0": "Lage −30°"}
pulls = [(set_vals[n] - b) / s for n, b, s in zip(inv["free"], inv["best"], inv["sigma"])]
fig, ax0 = plt.subplots(figsize=(7.5, 4.2)); ax = [ax0]
y = np.arange(len(pulls))[::-1]
ax[0].barh(y, pulls, color="#257de0", height=0.5)
ax[0].axvline(0, color="#9c9c9c", lw=1); [ax[0].axvline(v, color="#d9d9d9", lw=1, ls="--") for v in (-1, 1)]
ax[0].set_yticks(y); ax[0].set_yticklabels([lab[n] for n in inv["free"]], color=TXT)
for yy, p in zip(y, pulls): ax[0].text(p + (0.04 if p >= 0 else -0.04), yy, f"{p:+.2f}σ", va="center", ha="left" if p >= 0 else "right", color=TXT, fontsize=9)
ax[0].set_xlim(-1.6, 1.6); ax[0].set_xlabel("gesetzter Wert minus von den Daten bevorzugter Wert, in σ", color=TXT)
ax[0].set_title(f"Zug heutiger Daten an den Setzungen (Erkundung)\nχ² am Registerpunkt {inv['chi2_register']:.2f}, bestmöglich {inv['chi2_best']:.2f} (6 Daten)", loc="left", fontsize=10, color=TXT)
for s in ("top", "right"): ax[0].spines[s].set_visible(False)
fig.tight_layout(); fig.savefig(os.path.join(HERE, "k526_zug.png"), dpi=160)
print("Grafik geschrieben.")
