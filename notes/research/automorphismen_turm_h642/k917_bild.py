"""Bild zu H642 (k917): links die Zahl der Vorzeichen-Permutations-Automorphismen je Stufe, rechts die Derivationen.

Alle Zahlen werden aus k917_out.txt gelesen (Zeilen A2_anzahl_n*, A2_u_auf_*, A1_dim_n*).

Aufruf (vom Repo-Stamm): python notes/research/automorphismen_turm_h642/k917_bild.py
"""
import pathlib
import re

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.ticker import NullLocator

ORDNER = pathlib.Path(__file__).resolve().parent
BLAU, HELL, TINTE, LEISE = "#1d5fae", "#9cc3ee", "#0b0b0b", "#52514e"

text = (ORDNER / "k917_out.txt").read_text(encoding="utf-8")


def wert(name):
    treffer = re.search(rf"^{name} = (\d+)$", text, re.M)
    return int(treffer.group(1)) if treffer else None


STUFEN = [3, 4, 5, 6]
ANZAHL = {n: wert(f"A2_anzahl_n{n}") for n in STUFEN}
PLUS = {n: wert(f"A2_u_auf_plus_u_n{n}") for n in STUFEN}
MINUS = {n: wert(f"A2_u_auf_minus_u_n{n}") for n in STUFEN}
DIM = {n: wert(f"A1_dim_n{n}") for n in STUFEN}


def zahl(z):
    return f"{z:,}".replace(",", "\u202f") if z >= 10000 else str(z)


plt.rcParams.update({"font.size": 9.5, "font.family": "DejaVu Sans", "axes.edgecolor": LEISE,
                     "text.color": TINTE, "axes.labelcolor": TINTE, "xtick.color": LEISE, "ytick.color": LEISE})
fig, (li, re_) = plt.subplots(1, 2, figsize=(7.5, 4.0), gridspec_kw={"width_ratios": [1.45, 1]})
namen = ["3\n(Okt.)", "4\n(Sed.)", "5", "6"]
x = list(range(len(STUFEN)))

# links: Balkenhoehe = Gesamtzahl; ab Stufe 4 ist jeder Balken senkrecht in zwei gleich breite Haelften
# geteilt (u -> +u und u -> -u je die Haelfte). Eine Stapelung wuerde auf der logarithmischen Achse ungleich aussehen.
li.set_yscale("log", base=2)
li.set_ylim(512, 65536)
breite = 0.34
for i, n in enumerate(STUFEN):
    if PLUS[n] is None:
        li.bar(i, ANZAHL[n], width=2 * breite, color=LEISE)
    else:
        assert PLUS[n] == MINUS[n] and PLUS[n] + MINUS[n] == ANZAHL[n]
        li.bar(i - breite / 2, ANZAHL[n], width=breite, color=BLAU)
        li.bar(i + breite / 2, ANZAHL[n], width=breite, color=HELL)
    li.text(i, ANZAHL[n] * 1.08, zahl(ANZAHL[n]), ha="center", va="bottom", fontsize=9.5)
li.set_yticks([512, 1024, 2048, 4096, 8192, 16384], labels=["512", "1024", "2048", "4096", "8192", "16\u202f384"])
li.yaxis.set_minor_locator(NullLocator())
li.set_xticks(x, labels=namen, fontsize=9)
li.set_xlim(-0.55, 3.55)
li.set_xlabel("Stufe")
li.set_ylabel("Anzahl (logarithmisch)")
li.set_title("Je Stufe verdoppelt sich die Zahl", fontsize=10.5, pad=24)
li.text(0.5, 1.015, "Automorphismen als Vorzeichen-Permutationen", transform=li.transAxes,
        ha="center", va="bottom", fontsize=9, color=LEISE)
li.legend(handles=[Patch(color=BLAU, label="Hälfte mit u ↦ +u"), Patch(color=HELL, label="Hälfte mit u ↦ −u"),
                   Patch(color=LEISE, label="Oktonionen (kein u)")],
          loc="upper left", frameon=False, fontsize=9, handlelength=1.1)

# rechts
re_.axhline(14, color=BLAU, lw=1.2, zorder=1)
re_.plot(x, [DIM[n] for n in STUFEN], "o", ms=9, color=BLAU, zorder=3)
for i, n in enumerate(STUFEN):
    re_.text(i, DIM[n] + 0.9, str(DIM[n]), ha="center", va="bottom")
re_.set_ylim(0, 20)
re_.set_xlim(-0.55, 3.55)
re_.set_yticks([0, 7, 14])
re_.set_xticks(x, labels=["3", "4", "5", "6"], fontsize=9)
re_.set_xlabel("Stufe")
re_.set_ylabel("Dimension der Derivationen")
re_.set_title("Derivationen: immer 14", fontsize=10.5, pad=24)
re_.text(0.5, 1.015, "(nur die der Oktonionen)", transform=re_.transAxes,
         ha="center", va="bottom", fontsize=9, color=LEISE)

for ax in (li, re_):
    ax.spines[["top", "right"]].set_visible(False)

fig.tight_layout(w_pad=2.0)
fig.savefig(ORDNER / "k917_automorphismen.png", dpi=200)
print("geschrieben:", "k917_automorphismen.png")
