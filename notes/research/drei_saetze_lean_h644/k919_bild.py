"""k919 (Test H644): Bild dazu, was von den drei Sätzen jetzt in Lean steht und was nicht.

Tafel a: Zahl der vorab festgeschriebenen und bewiesenen Aussagen je Block, gezählt als Zeilen mit
`theorem` am Anfang in den Gerüstdateien (geruest/). Dass alle gezählten Aussagen bewiesen sind,
steht in der Ergebnis-Notiz (Wortlautvergleich 48 von 48); das Skript prüft keine Beweise.
Tafel b: „in Lean“ gegen „nicht in Lean“ nach Ergebnis_H644_Drei_Saetze_in_Lean.md (Abschnitte
„Was jetzt in Lean steht“ und „Von vornherein nicht in Lean“).
Schreibt k919_abdeckung.png in den eigenen Ordner. Aufruf: python k919_bild.py
"""
import pathlib
import re

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ORDNER = pathlib.Path(__file__).resolve().parent
BLAU = "#0072B2"
DUNKEL = "#222222"

BLOECKE = [
    ("M: Moreno", "Moreno"),
    ("A: automorphisms", "Automorphismen"),
    ("S: kinds of copies", "Sorten"),
    ("E: satisfiable", "Erfuellbar"),
]
zahlen = []
for _, datei in BLOECKE:
    text = (ORDNER / "geruest" / f"{datei}.lean").read_text(encoding="utf-8")
    zahlen.append(len(re.findall(r"(?m)^theorem\b", text)))
assert zahlen == [7, 22, 18, 1], zahlen

IN_LEAN = [
    "Moreno's theorem, (A) and (B), n ≥ 3",
    "Full automorphism group, n ≥ 3",
    "Automorphisms of the tower, product\nrule and inversion",
    "Orbits of copies under all\nautomorphisms = orbits under Σ",
    "Σ acts on the tuples as S₃ᵏ, faithfully",
    "Same kind ⇔ tuples in one orbit",
    "1, 2, 7 kinds for n = 4, 5, 6",
    "Over every formally real field of\ncharacteristic 0 (with h; w for ψ)",
]
NICHT = [
    "p ⊗ v formula for arbitrary v",
    "Group Γₖ and Σₙ ≅ Γₖ",
    "Criterion with supports and\naffine functions",
    "General counting formula;\n111 kinds for n = 7",
    "Kind of the standard copy = copies\nmade of alternative elements",
    "The real numbers ℝ themselves",
    "Σ as a generated group",
    "Corollary v5-r158.9; Lemmas\nv5-r159.9 and v5-r159.10",
]

plt.rcParams.update({"font.size": 8, "text.color": DUNKEL, "axes.labelcolor": DUNKEL,
                     "xtick.color": DUNKEL, "ytick.color": DUNKEL})
fig = plt.figure(figsize=(7.2, 6.0))
fig.suptitle("H644: pre-registered Lean statements per block, and what is in Lean",
             fontsize=10, y=0.975)

ax = fig.add_axes([0.22, 0.685, 0.72, 0.21])
y = range(len(BLOECKE))
ax.barh(list(y), zahlen, color=BLAU, height=0.65)
ax.set_yticks(list(y), [name for name, _ in BLOECKE])
ax.invert_yaxis()
ax.set_xlim(0, 27)
for i, n in enumerate(zahlen):
    ax.text(n + 0.4, i, f"{n} of {n} proven", va="center", fontsize=8)
ax.set_xlabel("number of statements (48 in total)")
for seite in ("top", "right"):
    ax.spines[seite].set_visible(False)
fig.text(0.02, 0.915, "a", fontsize=11, fontweight="bold")


def liste(x, titel, eintraege, zeichen):
    fig.text(x, 0.555, titel, fontsize=9, fontweight="bold")
    yy = 0.515
    for e in eintraege:
        fig.text(x, yy, zeichen, fontsize=8, va="top")
        fig.text(x + 0.022, yy, e, fontsize=8, va="top", linespacing=1.25)
        yy -= 0.040 + 0.024 * e.count("\n")


fig.text(0.02, 0.555, "b", fontsize=11, fontweight="bold")
liste(0.06, "In Lean now", IN_LEAN, "✓")
liste(0.55, "Not in Lean", NICHT, "–")

fig.savefig(ORDNER / "k919_abdeckung.png", dpi=400)
