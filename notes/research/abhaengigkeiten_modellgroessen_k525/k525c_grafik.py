"""k525c: Grafiken zu k525 (Abhängigkeitsgraph und Heatmap der Elastizitäten).
Liest k525_elastizitaeten.json aus diesem Ordner, schreibt k525_graph.png/.pdf und k525_heatmap.png/.pdf.
Aufruf aus diesem Ordner: python3 k525c_grafik.py
"""
import json, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, SymLogNorm
from matplotlib.patches import FancyBboxPatch

HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "k525_elastizitaeten.json")))
TXT, TXT2, GRID = "#191919", "#666666", "#d9d9d9"
CLASS_COL = {"Postulat": "#257de0", "Setzung": "#f47230", "Messung": "#00b894", "Messzahl": "#00b894", "angepasst": "#f2a600",
             "Zwischengröße": "#9c9c9c", "Ergebnis": "#efefef"}
LABEL = {"beta": "β_sym (Zählregel)", "K": "K = 2/3 (J)", "phi": "φ", "me": "m_e", "mmu": "m_μ", "mtau": "m_τ",
         "dm31": "Δm²₃₁", "f12": "sin²θ₁₂ (Daten)", "f13": "sin²θ₁₃ (Daten)", "mZ": "m_Z", "lam": "Anteil 2/3",
         "a0": "Lage −30°", "xH176": "x (H176)"}

# ------------------------------------------------------------------ Heatmap
E = np.array(D["elasticities"]); rows = D["rows"]; cols = D["inputs"]
cmap = LinearSegmentedColormap.from_list("div", ["#0f4a96", "#519ced", "#efefef", "#f07a7b", "#a31b1c"])
norm = SymLogNorm(linthresh=0.01, linscale=0.6, vmin=-25, vmax=25, base=10)
fig, ax = plt.subplots(figsize=(12.5, 11))
ax.imshow(E, cmap=cmap, norm=norm, aspect="auto")
for i in range(E.shape[0]):
    for j in range(E.shape[1]):
        v = E[i, j]
        if v == 0: continue
        s = "≈0" if abs(v) < 0.005 else (f"{v:.2f}" if abs(v) < 10 else f"{v:.1f}")
        ax.text(j, i, s, ha="center", va="center", fontsize=7.5, color="white" if abs(v) > 3 else TXT)
ax.set_xticks(range(len(cols))); ax.set_xticklabels([LABEL[c] for c in cols], rotation=40, ha="right", fontsize=9, color=TXT)
ax.set_yticks(range(len(rows))); ax.set_yticklabels(rows, fontsize=9, color=TXT)
for j, c in enumerate(cols):
    ax.add_patch(plt.Rectangle((j - 0.5, -1.15), 1, 0.45, color=CLASS_COL[D["input_class"][j]], clip_on=False))
ax.set_ylim(len(rows) - 0.5, -1.2)
ax.set_xticks(np.arange(-0.5, len(cols)), minor=True); ax.set_yticks(np.arange(-0.5, len(rows)), minor=True)
ax.grid(which="minor", color="white", linewidth=2); ax.tick_params(which="minor", length=0)
for s in ax.spines.values(): s.set_visible(False)
sm = plt.cm.ScalarMappable(cmap=cmap, norm=norm)
cb = fig.colorbar(sm, ax=ax, shrink=0.6, pad=0.02, ticks=[-10, -1, -0.1, 0, 0.1, 1, 10])
cb.set_label("Elastizität ∂ln y / ∂ln p (symlog)", color=TXT)
handles = [plt.Rectangle((0, 0), 1, 1, color=CLASS_COL[k]) for k in ("Postulat", "Setzung", "Messung", "angepasst")]
ax.legend(handles, ["Postulat", "Setzung", "Messung / Messzahl", "angepasst"], loc="upper left", bbox_to_anchor=(0, -0.13),
          ncol=4, frameon=False, fontsize=9)
ax.set_title("Registerzeilen v5.7.0: relative Änderung des Ergebnisses je relativer Änderung der Eingabe\n"
             "(partiell, übrige Eingaben fest; leer = hängt nicht davon ab)", fontsize=11, color=TXT, loc="left")
fig.tight_layout()
for ext in ("png", "pdf"): fig.savefig(os.path.join(HERE, f"k525_heatmap.{ext}"), dpi=170)
plt.close(fig)

# ------------------------------------------------------------------ Abhängigkeitsgraph
X_IN, X_MID, X_OUT = 0.0, 4.3, 8.9
inputs = [  # (Schlüssel, Text, Klasse, y)
    ("beta", "Zählregel → β_sym", "Postulat", 15), ("J", "Gleichberechtigung J → K = 2/3", "Postulat", 14),
    ("V1", "V1 (Flächenstufen)", "Setzung", 13), ("H99", "H99: Re ↔ Neutrinos, Im ↔ geladen", "Setzung", 12),
    ("Nr", "N̂ reell, Platzierung s_b = +1", "Setzung", 11), ("form", "Ein-Feld-Form, Ebene G_anti", "Setzung", 10),
    ("lam", "Anteil 2/3 (H261)", "Setzung", 9), ("a0", "Wörterbuch Kopie↔Kante (Z01)", "Setzung", 8),
    ("SA", "SÂ: Â = +1", "Setzung", 7), ("S1", "S1: sin δ < 0", "Setzung", 6),
    ("me", "m_e, m_μ (Polmassen)", "Messung", 5), ("mtau", "m_τ (Polmasse)", "Messung", 4),
    ("dm31", "Δm²₃₁", "Messung", 3), ("mix", "Mischungsdaten θ₁₂, θ₁₃", "Messung", 2),
    ("mZ", "m_Z", "Messung", 1), ("xH", "x = 0,04478 (H176)", "angepasst", 0)]
mids = [("gL", "γ_L = (1+β²)/(1−β²)", 14.6), ("gM", "γ_M = γ_L·ln2/(π√3)", 13.3), ("eps", "ε = artanh β (Maske)", 12.0),
        ("phi", "φ = π/12 − θ_e (Messzahl)", 9.9), ("nu", "ν-Spektrum bei π/6 − φ", 8.2), ("Nh", "Neutrino-Form N̂ (π/6 − φ)", 6.9),
        ("P", "Störung P = s·κ(φ)·e(a)", 5.6), ("C", "geladene Form C(ρ,δ)+P", 4.2)]
outs = [("o227", "H227: Σm_ν, m_i, m_β, m_ββ, Ordnung", 15), ("o100", "H100: R (A, B, C)", 14), ("oK", "Koide-m_τ (H227)", 13),
        ("o102", "H102: m_τ", 12), ("o15", "H15: m_W", 11), ("o96", "H96: Ω_m; H9: sin²θ₁₂", 10), ("o112", "H112: Gleichheit", 9),
        ("o46", "H42/H46: sin²θ₂₃", 8), ("oFull", "Volles Modell: θ₁₂, θ₁₃, θ₂₃, δ_CP", 7), ("oK2", "K2-min, H207", 6),
        ("o176", "H176: θ₁₂, θ₁₃, θ₂₃, |sin δ|", 5), ("o125", "H125: Vorzeichen sin δ", 4), ("o105", "H105: Flächenstufen", 3)]
pos = {k: (X_IN, y) for k, _, _, y in inputs}; pos.update({k: (X_MID, y) for k, _, y in mids}); pos.update({k: (X_OUT, y) for k, _, y in outs})
# (von, nach, Art) Art: h = hergeleitet (Formel), s = gesetzte Verbindung / Lesart, m = Messung geht ein
edges = [("beta", "gL", "h"), ("gL", "gM", "h"), ("beta", "eps", "h"), ("beta", "o96", "s"), ("gL", "o15", "s"), ("mZ", "o15", "m"),
         ("gM", "o102", "s"), ("me", "o102", "m"), ("eps", "o46", "s"), ("o96", "o112", "h"), ("mix", "o96", "m"),
         ("me", "phi", "m"), ("J", "phi", "s"), ("phi", "nu", "h"), ("J", "nu", "s"), ("H99", "nu", "s"), ("Nr", "nu", "s"),
         ("nu", "o227", "h"), ("dm31", "o227", "m"), ("mix", "o227", "m"), ("me", "oK", "m"), ("J", "oK", "s"),
         ("me", "o100", "m"), ("mtau", "o100", "m"), ("J", "o100", "s"), ("H99", "o100", "s"),
         ("phi", "Nh", "h"), ("Nr", "Nh", "s"), ("form", "P", "s"), ("lam", "P", "s"), ("a0", "P", "s"), ("SA", "P", "s"), ("phi", "P", "h"),
         ("P", "C", "h"), ("me", "C", "m"), ("mtau", "C", "m"), ("C", "oFull", "h"), ("Nh", "oFull", "h"), ("Nh", "oK2", "h"),
         ("C", "oK2", "h"), ("mix", "oK2", "m"), ("xH", "o176", "m"), ("C", "o176", "h"), ("S1", "o125", "s"), ("S1", "oFull", "s"),
         ("V1", "o105", "s")]
STY = {"h": dict(color="#555555", ls="-", lw=1.3), "s": dict(color="#f47230", ls="--", lw=1.3), "m": dict(color="#00a888", ls=":", lw=1.6)}
fig, ax = plt.subplots(figsize=(15, 10.5)); ax.axis("off")
W = {X_IN: 3.3, X_MID: 3.1, X_OUT: 3.6}
for a, b, kind in edges:
    (x1, y1), (x2, y2) = pos[a], pos[b]
    if x1 == x2:   # gleiche Spalte (o96 -> o112)
        ax.annotate("", xy=(x2 + W[x2] - 0.1, y2), xytext=(x1 + W[x1] - 0.1, y1),
                    arrowprops=dict(arrowstyle="-|>", connectionstyle="arc3,rad=-0.5", shrinkA=4, shrinkB=4, **STY[kind]))
        continue
    ax.annotate("", xy=(x2, y2), xytext=(x1 + W[x1], y1),
                arrowprops=dict(arrowstyle="-|>", shrinkA=2, shrinkB=2, mutation_scale=11, alpha=0.85, **STY[kind]))
def box(x, y, text, col, w):
    ax.add_patch(FancyBboxPatch((x, y - 0.33), w, 0.66, boxstyle="round,pad=0.02,rounding_size=0.12", fc=col, ec="#bdbdbd", lw=0.8, zorder=3))
    ax.text(x + 0.12, y, text, va="center", ha="left", fontsize=8.6, color=TXT, zorder=4)
for k, t, c, y in inputs: box(X_IN, y, t, CLASS_COL[c] + "55", W[X_IN])
for k, t, y in mids: box(X_MID, y, t, "#e6e6e6", W[X_MID])
for k, t, y in outs: box(X_OUT, y, t, "#ffffff", W[X_OUT])
for x, t in ((X_IN, "Eingaben"), (X_MID, "Zwischengrößen"), (X_OUT, "Registerzeilen v5.7.0")):
    ax.text(x, 16.1, t, fontsize=11, fontweight="bold", color=TXT)
from matplotlib.lines import Line2D
leg = [Line2D([0], [0], **STY["h"]), Line2D([0], [0], **STY["s"]), Line2D([0], [0], **STY["m"])] + \
      [plt.Rectangle((0, 0), 1, 1, color=CLASS_COL[k] + "55") for k in ("Postulat", "Setzung", "Messung", "angepasst")]
ax.legend(leg, ["hergeleitet (Formel)", "gesetzt (Lesart, Zuordnung, Postulat)", "Messwert geht ein",
                "Postulat", "Setzung", "Messung / Messzahl", "angepasst"], loc="lower right", ncol=2, frameon=False, fontsize=9)
ax.set_xlim(-0.2, 12.7); ax.set_ylim(-0.8, 16.6)
ax.set_title("Wie die Registerzeilen von den Eingaben abhängen (k525, Stand v5.7.0)", fontsize=13, color=TXT, loc="left")
fig.tight_layout()
for ext in ("png", "pdf"): fig.savefig(os.path.join(HERE, f"k525_graph.{ext}"), dpi=150)
print("Grafiken geschrieben.")
