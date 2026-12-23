#!/usr/bin/env python3
"""Bild zu H643 (k918/k918c): Wilmots 49 Dimensionen und was davon die Sedenionen-Tafel festlässt."""
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.2), gridspec_kw={"width_ratios": [1, 1.25]})
a.barh([0], [14], color="#1f6f8b", label="Derivationen (g₂): 14")
a.barh([0], [35], left=[14], color="#c8c8c8", edgecolor="#555555", hatch="//", label="keine Derivationen: 35")
a.set_xlim(0, 49)
a.set_yticks([])
a.set_xticks([0, 14, 49])
a.set_xlabel("Dimensionen in so(7) ⊕ so(8)")
a.set_title("Wilmots 49 Dimensionen", loc="left")
a.legend(loc="upper center", bbox_to_anchor=(0.5, -0.28), frameon=False, ncol=1)
for s in ("top", "right", "left"):
    a.spines[s].set_visible(False)
x = ["0", "8", "16"]
y = [21, 42, 105]
bars = b.bar(x, y, color=["#1f6f8b", "#c8c8c8", "#c8c8c8"], edgecolor="#555555")
for r, h in zip(bars[1:], ("//", "//")):
    r.set_hatch(h)
for r, v in zip(bars, y):
    b.text(r.get_x() + r.get_width() / 2, v + 2, str(v), ha="center")
b.set_xlabel("umgedrehte Vorzeichen unter den 35 Tripeln\nnach der Vierfach-90°-Drehung")
b.set_ylabel("Zahl der Elemente (von 168)")
b.set_title("Nur 21 Drehungen lassen die Tafel fest", loc="left")
b.set_ylim(0, 120)
for s in ("top", "right"):
    b.spines[s].set_visible(False)
fig.tight_layout()
fig.savefig(pathlib.Path(__file__).with_name("k918_wilmot.png"), dpi=200)
