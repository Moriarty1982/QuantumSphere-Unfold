"""k915 (Test H640): Bild zu den Sorten der Kopien im Turm.

Tafel a: Zahl der Kopien und der Sorten je Stufe n = 4 bis 8. Tafel b: Sorten der Stufe 7 je Zahl r der belegten
Plätze. Tafel c: Größe der Sorten der Stufe 7. Die Werte kommen aus k915_out.txt im eigenen Ordner und werden
gegen die vorab angesagten Zahlen der Vorab-Notiz (ANSAGE) geprüft. Schreibt k915_sorten.png in den eigenen Ordner.
Aufruf: python3 k915_bild.py
"""
import pathlib
import re

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedFormatter, FixedLocator, NullLocator

ORDNER = pathlib.Path(__file__).resolve().parent

BLAU = "#0072B2"
GRAU = "#6B6B6B"
ORANGE = "#D55E00"
DUNKEL = "#222222"

ANSAGE = {
    "sorten": {4: 1, 5: 2, 6: 7, 7: 111, 8: 561431},
    "kopien": {4: 3, 5: 15, 6: 255, 7: 65535, 8: 4294967295},
    "je_r": {1: 1, 2: 7, 3: 7, 4: 20, 5: 14, 6: 32, 7: 14, 8: 16},
    "groessen": {
        1: {24: 1},
        2: {36: 7},
        3: {216: 7},
        4: {54: 6, 108: 6, 162: 1, 648: 7},
        5: {648: 7, 1296: 7},
        6: {324: 7, 648: 22, 1296: 3},
        7: {648: 1, 1296: 13},
        8: {81: 1, 162: 4, 324: 6, 648: 4, 1296: 1},
    },
}


def lies():
    text = (ORDNER / "k915_out.txt").read_text(encoding="utf-8").replace("\r\n", "\n")
    w = {m[0]: int(m[1]) for m in re.findall(r"(?m)^(\w+) = (-?\d+)$", text)}
    sorten = {n: w[f"formel_sorten_k{n - 3}"] for n in range(4, 9)}
    je_r = {r: w[f"b3_bahnen_n7_r{r}"] for r in range(1, 9)}
    groessen = {r: {} for r in range(1, 9)}
    for name, wert in w.items():
        m = re.fullmatch(r"b4_n7_r(\d+)_len(\d+)", name)
        if m:
            groessen[int(m[1])][int(m[2])] = wert
    assert sorten == ANSAGE["sorten"], sorten
    assert [w["bahnen_n4"], w["bahnen_n5"], w["bahnen_n6"], w["b2_bahnen_n7"]] == [sorten[n] for n in range(4, 8)]
    assert w["kopien_n7"] == ANSAGE["kopien"][7]
    assert je_r == ANSAGE["je_r"], je_r
    assert groessen == ANSAGE["groessen"], groessen
    assert w["b5_gruppenordnung_n7"] == 1296
    assert w["b6_bahn_standard"] == w["b6_alternative_kopien"] == 81 and w["b6_alternative_gleich_bahn"] == 1
    kopien = {n: 4 ** (2 ** (n - 4)) - 1 for n in range(4, 9)}
    assert kopien == ANSAGE["kopien"]
    return sorten, kopien, je_r, groessen


def stil():
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 10, "axes.titlesize": 11, "axes.labelsize": 10,
        "xtick.labelsize": 9, "ytick.labelsize": 9,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.titlelocation": "left", "axes.titleweight": "regular",
        "legend.frameon": False, "xtick.direction": "out", "ytick.direction": "out",
        "savefig.dpi": 200, "savefig.bbox": "tight", "figure.dpi": 100,
    })


def tz(n):
    return f"{n:,}".replace(",", "\u202f")


def kopf(ax, buchstabe, titel, unterzeile=None):
    ax.set_title(titel, pad=36)
    ax.annotate(buchstabe, (-0.13, 1.0), xycoords="axes fraction", xytext=(0, 36), textcoords="offset points",
                fontweight="bold", fontsize=13, ha="left", va="baseline", annotation_clip=False)
    if unterzeile:
        ax.text(0.0, 1.02, unterzeile, transform=ax.transAxes, color=GRAU, fontsize=9, ha="left", va="bottom")


def zeichne():
    sorten, kopien, je_r, groessen = lies()
    stil()
    fig, (ax, bx, cx) = plt.subplots(1, 3, figsize=(13.4, 4.8), gridspec_kw={"width_ratios": [1.0, 1.0, 1.25]})
    fig.subplots_adjust(left=0.06, right=0.99, top=0.82, bottom=0.12, wspace=0.28)

    # ---------- a ----------
    stufen = list(range(4, 9))
    ax.set_yscale("log")
    ax.plot(stufen, [kopien[n] for n in stufen], "-s", color=GRAU, ms=6)
    ax.plot(stufen, [sorten[n] for n in stufen], "-", color=BLAU)
    ax.plot(stufen[:4], [sorten[n] for n in stufen[:4]], "o", color=BLAU, ms=7)
    ax.plot([8], [sorten[8]], "o", color=BLAU, mfc="white", mew=1.8, ms=7)
    for n in stufen:
        ax.annotate(tz(sorten[n]), (n, sorten[n]), xytext=(5, -5), textcoords="offset points",
                    ha="left", va="top", color=BLAU, fontsize=9)
    ax.annotate("Kopien", (8, kopien[8]), xytext=(9, 0), textcoords="offset points", va="center", color=GRAU)
    ax.annotate("Sorten", (8, sorten[8]), xytext=(9, 0), textcoords="offset points", va="center", color=BLAU)
    ax.set_xlim(3.7, 9.0)
    ax.set_ylim(0.2, 2e10)
    ax.set_xticks(stufen)
    ax.yaxis.set_major_locator(FixedLocator([1, 10, 100, 1e3, 1e4, 1e5, 1e6, 1e7, 1e8, 1e9, 1e10]))
    ax.yaxis.set_major_formatter(FixedFormatter(
        ["1", "10", "100", "1 Tsd.", "10 Tsd.", "100 Tsd.", "1 Mio.", "10 Mio.", "100 Mio.", "1 Mrd.", "10 Mrd."]))
    ax.yaxis.set_minor_locator(NullLocator())
    ax.set_xlabel("Stufe n")
    kopf(ax, "a", "Sorten je Stufe: 1, 2, 7, 111, 561\u202f431",
         "gefüllt: direkt in der Algebra gerechnet\noffen: nur aus der Formel")

    # ---------- b ----------
    rs = list(range(1, 9))
    bx.bar(rs, [je_r[r] for r in rs], color=BLAU, width=0.66)
    bx.plot(rs, [ANSAGE["je_r"][r] for r in rs], "D", mfc="none", mec="black", mew=1.2, ms=7)
    for r in rs:
        bx.annotate(str(je_r[r]), (r, je_r[r]), xytext=(0, 7), textcoords="offset points",
                    ha="center", va="bottom", fontsize=9, color=DUNKEL)
    bx.set_xticks(rs)
    bx.set_ylim(0, 36)
    bx.set_xlabel("r (Zahl der belegten Plätze)")
    bx.set_ylabel("Zahl der Sorten")
    kopf(bx, "b", "Stufe 7: 111 Sorten, verteilt wie angesagt", "Balken: nachgerechnet, Raute: vorab angesagt")

    # ---------- c ----------
    cx.set_yscale("log")
    cx.axhline(1296, color=GRAU, ls="--", lw=1, zorder=1)
    for r in rs:
        for groesse, anzahl in groessen[r].items():
            farbe = ORANGE if (r, groesse) == (8, 81) else BLAU
            flaeche = 22 + 11 * anzahl
            cx.scatter([r], [groesse], s=flaeche, color=farbe, zorder=3)
            cx.annotate(str(anzahl), (r, groesse), xytext=(flaeche ** 0.5 / 2 + 2.5, 0),
                        textcoords="offset points", va="center", ha="left", fontsize=9, color=DUNKEL,
                        bbox=dict(boxstyle="square,pad=0.12", fc="white", ec="none"), zorder=4)
    ticks = [24, 36, 54, 81, 108, 162, 216, 324, 648, 1296]
    cx.yaxis.set_major_locator(FixedLocator(ticks))
    cx.yaxis.set_major_formatter(FixedFormatter([str(t) for t in ticks]))
    cx.yaxis.set_minor_locator(NullLocator())
    cx.set_xlim(0.5, 8.75)
    cx.set_ylim(17, 2100)
    cx.set_xticks(rs)
    cx.text(0.6, 1420, "Ordnung der Gruppe: 1296", color=GRAU, fontsize=9, ha="left", va="bottom")
    cx.annotate("Sorte der Standard-Kopie: 81 Kopien,\ngenau die aus alternativen Elementen",
                (8, 81), xytext=(6.9, 24), textcoords="data", ha="right", va="center", fontsize=9, color=ORANGE,
                arrowprops=dict(arrowstyle="-", color=ORANGE, lw=0.8, shrinkA=2, shrinkB=7))
    cx.set_xlabel("r (Zahl der belegten Plätze)")
    cx.set_ylabel("Kopien in einer Sorte")
    kopf(cx, "c", "Stufe 7: Größe der Sorten", "Zahl am Kreis: Sorten dieser Größe")

    fig.savefig(ORDNER / "k915_sorten.png")


if __name__ == "__main__":
    zeichne()
