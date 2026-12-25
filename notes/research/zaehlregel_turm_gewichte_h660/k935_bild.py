"""Bild zu H660 (k935): Lösungen β aller endlichen Kombinationen gegen β_sym und ½ ln 3. Aufruf aus diesem Ordner."""
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HIER = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HIER, "k935_daten.json")))
bsym = float(d["beta_sym"]); hl3 = 0.5493061443340548
ident = {"F4_D_M1", "F4_D_M2", "F4_F_M1", "F5_B_M1"}
farbe = {"A": "#c0392b", "B": "#e67e22", "C": "#8e44ad", "D": "#2c7fb8", "E": "#41ab5d", "F": "#7f7f7f"}
name = {"A": "Kopien 4^R − 1", "B": "okt. Kopien 3^R", "C": "Sorten (H640)", "D": "Dimension 2^n",
        "E": "|Σ_n| = 6^(n−3)", "F": "Komponenten R"}
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6), gridspec_kw={"width_ratios": [3, 2]})
formen = ["F1", "F2", "F3", "F4", "F5"]
gesehen = set()
for w in d["werte"]:
    f, s, m = w["name"].split("_")
    b = float(w["beta"])
    y = formen.index(f) + (0.15 if m == "M2" else -0.15)
    lab = name[s] if s not in gesehen else None
    gesehen.add(s)
    mk = "*" if w["name"] in ident else ("o" if m == "M1" else "s")
    for ax in (ax1, ax2):
        ax.scatter(b, y, color=farbe[s], marker=mk, s=110 if mk == "*" else 45, label=lab if ax is ax1 else None,
                   edgecolor="k", linewidth=0.4, zorder=3)
for ax in (ax1, ax2):
    ax.axvline(bsym, color="k", lw=1.0)
    ax.axvline(hl3, color="k", lw=1.0, ls="--")
    ax.axvspan(0.549074, 0.549784, color="#fde0a0", zorder=0)
    ax.set_yticks(range(5))
    ax.set_yticklabels(["F1 Gewicht", "F2 Information", "F3 Fläche", "F4 Verzweigung", "F5 Wachstum"])
    ax.grid(axis="x", alpha=0.3)
ax1.set_xlabel("β aus der Zählung")
ax1.set_title("H660: Zählregel mit Turm-Zahlen (Kreis M1, Quadrat M2, Stern = Verdopplung I1–I3)", fontsize=10)
ax1.legend(fontsize=8, loc="upper right")
ax1.set_xlim(0.30, 1.02)
ax2.set_xlim(0.540, 0.556)
ax2.set_title("Ausschnitt: Fenster A (gelb), β_sym (—), ½ ln 3 (- -)", fontsize=10)
ax2.set_xlabel("β")
fig.tight_layout()
fig.savefig(os.path.join(HIER, "k935_bild.png"), dpi=150)
print("geschrieben: k935_bild.png")
