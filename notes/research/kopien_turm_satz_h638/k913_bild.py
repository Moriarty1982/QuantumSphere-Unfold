"""k913 (Test H638): Bild zu den Kopien auf den Stufen HS(n) des Cayley-Dickson-Turms.

Die Zahlen je Stufe kommen aus C(R, r)*3^r (R = 2^(n-4)), die Bahnen der Stufe 6 aus k913c_out.txt
im eigenen Ordner. Schreibt k913_kopien_turm.png dorthin. Aufruf: python k913_bild.py
"""
import ast
import math
import pathlib
import re

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ft2font import FT2Font
from matplotlib.font_manager import findfont

ORDNER = pathlib.Path(__file__).resolve().parent

BLAU = "#0072B2"
GRAU_BAHN = "#B0B0B0"
DUNKEL = "#222222"


def stil():
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 11, "axes.titlesize": 11, "axes.labelsize": 11,
        "legend.fontsize": 10, "xtick.labelsize": 9, "ytick.labelsize": 9,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.titlelocation": "left", "axes.titleweight": "regular",
        "legend.frameon": False, "xtick.direction": "out", "ytick.direction": "out",
        "savefig.dpi": 200, "savefig.bbox": "tight", "figure.dpi": 100,
    })


def kopien_je_r(n):
    gross_r = 2 ** (n - 4)
    zahlen = {r: math.comb(gross_r, r) * 3 ** r for r in range(1, gross_r + 1)}
    assert sum(zahlen.values()) == 4 ** gross_r - 1
    return zahlen


def bahnen_stufe6():
    text = (ORDNER / "k913c_out.txt").read_text(encoding="utf-8")
    treffer = re.search(r"^k913c_n6_bahnen_r_und_laenge\s*=\s*(\[.*\])\s*$", text, re.M)
    bahnen = ast.literal_eval(treffer.group(1))
    assert sum(laenge for _, laenge in bahnen) == 255
    assert (4, 27) in bahnen
    return bahnen


def zahl(v):
    return format(v, ",").replace(",", "\u202f")


def sedenionen_name():
    schrift = FT2Font(findfont("DejaVu Sans"))
    if ord("\U0001D54A") in schrift.get_charmap():
        return "HS(4) = \U0001D54A"
    return "HS(4), Sedenionen"


def zeichne():
    stil()
    fig = plt.figure(figsize=(11.5, 4.6))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.25, 1.0], wspace=0.56,
                          left=0.08, right=0.99, top=0.84, bottom=0.27)
    ax_a = fig.add_subplot(gs[0, 0])
    ax_b = fig.add_subplot(gs[0, 1])

    # ---------- a: Anteile je Stufe ----------
    ax = ax_a
    stufen = [4, 5, 6, 7]
    namen = [sedenionen_name(), "HS(5)", "HS(6)", "HS(7)"]
    for y, n in enumerate(stufen):
        zahlen = kopien_je_r(n)
        gross_r = 2 ** (n - 4)
        gesamt = sum(zahlen.values())
        links = 0.0
        for r in range(gross_r, 0, -1):
            anteil = 100 * zahlen[r] / gesamt
            if r == gross_r:
                farbe = BLAU
            else:
                t = 0.0 if gross_r <= 2 else (gross_r - 1 - r) / (gross_r - 2)
                wert = round(0x8C + t * (0xD9 - 0x8C))
                farbe = "#%02X%02X%02X" % (wert, wert, wert)
            ax.barh(y, anteil, 0.62, left=links, color=farbe, edgecolor="white", linewidth=0.7)
            mitte = links + anteil / 2
            if r == gross_r:
                ax.text(mitte, y, str(zahlen[r]), ha="center", va="center", color="white",
                        fontweight="bold", fontsize=10)
            elif anteil >= 9:
                ax.text(mitte, y, zahl(zahlen[r]), ha="center", va="center", color="#111111", fontsize=10)
            links += anteil
        ax.text(102, y, "%s Kopien,\n%d %% oktonionisch" % (zahl(gesamt), round(100 * zahlen[gross_r] / gesamt)),
                ha="left", va="center", fontsize=10, color="#333333")
    ax.set_yticks(range(len(stufen)))
    ax.set_yticklabels(namen, fontsize=10)
    ax.tick_params(axis="y", length=0)
    ax.spines["left"].set_visible(False)
    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.set_xticklabels(["0 %", "25 %", "50 %", "75 %", "100 %"])
    ax.set_xlabel("Anteil der Kopien")
    ax.set_title("Der Anteil der oktonionischen Kopien fällt mit jeder Stufe", pad=10)
    griffe = [
        plt.Rectangle((0, 0), 1, 1, color=BLAU, label="oktonionisch (alle R Komponenten belegt)"),
        plt.Rectangle((0, 0), 1, 1, color="#ACACAC",
                      label="nicht alternativ (r < R Komponenten belegt, heller = kleineres r)"),
    ]
    ax.legend(handles=griffe, loc="upper left", bbox_to_anchor=(-0.1, -0.18), ncols=1, handlelength=1.4)

    # ---------- b: Bahnen der Stufe 6 ----------
    ax = ax_b
    bahnen = bahnen_stufe6()
    x = np.arange(len(bahnen))
    for xi, (r, laenge) in zip(x, bahnen):
        standard = (r, laenge) == (4, 27)
        ax.bar(xi, laenge, 0.66, color=BLAU if r == 4 else GRAU_BAHN,
               edgecolor=DUNKEL if standard else "none", linewidth=2.0 if standard else 0, zorder=3)
        ax.text(xi, laenge + 2, str(laenge), ha="center", va="bottom", fontsize=10, color="#333333")
    ax.set_xticks(x)
    ax.set_xticklabels(["r = %d" % r for r, _ in bahnen])
    ax.set_xlabel("Bahnen der 255 Kopien (r = Zahl der belegten Komponenten)")
    ax.set_ylabel("Kopien je Bahn")
    ax.set_ylim(0, 142)
    ax.set_yticks(range(0, 121, 20))
    ax.set_xlim(-0.6, len(bahnen) - 0.4)
    i_std = bahnen.index((4, 27))
    ax.annotate("enthält die Standard-Kopie", xy=(i_std, 40), xytext=(len(bahnen) - 0.45, 136),
                ha="right", va="center", fontsize=10, color=DUNKEL,
                arrowprops=dict(arrowstyle="-", color=DUNKEL, lw=0.8, shrinkA=2, shrinkB=1))
    ax.set_title("Stufe 6 (Nachtrag): nur 27 der 81 oktonionischen Kopien\nliegen in der Bahn der Standard-Kopie",
                 pad=10)
    return fig


if __name__ == "__main__":
    bild = zeichne()
    ziel = ORDNER / "k913_kopien_turm.png"
    bild.savefig(ziel)
    print("geschrieben:", ziel.name)
