"""k912 (Test H637): Bild zu den drei Kopien, den HC-Klassen und der Zählung auf HS(6).

Liest k912_bilddaten.json (Ausgabe von k912_test_h637.py) aus dem eigenen Ordner und schreibt
k912_kopien_klassen.png dorthin. Aufruf: python k912_bild.py
"""
import json
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ORDNER = pathlib.Path(__file__).resolve().parent

FARBE = {0: "#333333", 1: "#0072B2", -1: "#D55E00"}   # Klasse 0, +, -
GRAU = "#6B6B6B"
HC = "#7A3E9D"


def stil():
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 11, "axes.titlesize": 11, "axes.labelsize": 11,
        "legend.fontsize": 10, "xtick.labelsize": 9, "ytick.labelsize": 9,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.titlelocation": "left", "axes.titleweight": "regular",
        "legend.frameon": False, "xtick.direction": "out", "ytick.direction": "out",
        "savefig.dpi": 200, "savefig.bbox": "tight", "figure.dpi": 100,
    })


def zeichne():
    stil()
    daten = json.loads((ORDNER / "k912_bilddaten.json").read_text(encoding="utf-8"))
    kopien = daten["kopien"]
    gegen = daten["gegen_kopien"]

    fig = plt.figure(figsize=(13.6, 5.3))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.0, 1.0, 1.12], wspace=0.34,
                          left=0.03, right=0.985, top=0.87, bottom=0.25)
    ax_a = fig.add_subplot(gs[0, 0])
    ax_b = fig.add_subplot(gs[0, 1])
    ax_c = fig.add_subplot(gs[0, 2])

    # ---------- a: Richtungskreis ----------
    ax = ax_a
    t = np.linspace(0, 2 * np.pi, 400)
    ax.plot(np.cos(t), np.sin(t), color="#C8C8C8", lw=0.8, zorder=1)
    for g in gegen:
        w = np.deg2rad(g["theta"])
        ax.plot([-np.cos(w), np.cos(w)], [-np.sin(w), np.sin(w)], color=GRAU, lw=1.0, ls=(0, (4, 3)), zorder=2)
    for winkel in (45.0, 135.0):
        w = np.deg2rad(winkel)
        ax.plot([-np.cos(w), np.cos(w)], [-np.sin(w), np.sin(w)], color=HC, lw=1.6, ls=(0, (1, 2)), zorder=3)
    anteile = []
    for k in kopien:
        w = np.deg2rad(k["theta"])
        p_a = 0.5 * (1 + k["Im_s"])          # Anteil auf der HC-Achse a (45 Grad)
        anteile.append((k["theta"], p_a))
        ax.plot([-np.cos(w), np.cos(w)], [-np.sin(w), np.sin(w)], color=FARBE[k["K_Im"]], lw=3.0, zorder=4,
                solid_capstyle="round")
    texte = {0.0: (1.07, 0.0, "left", "center"), 60.0: (0.56, 0.97, "left", "bottom"), 120.0: (-0.56, 0.97, "right", "bottom")}
    for (theta, p_a), k in zip(anteile, kopien):
        x, y, ha, va = texte[theta]
        ax.text(x, y, "Kopie %d°\n%d : %d" % (round(theta), round(100 * p_a), round(100 * (1 - p_a))),
                ha=ha, va=va, color=FARBE[k["K_Im"]], fontsize=10, linespacing=1.15)
    ax.text(0.80, 0.74, "HC-Achse a", ha="left", va="bottom", color=HC, fontsize=10)
    ax.text(-0.80, 0.74, "HC-Achse b", ha="right", va="bottom", color=HC, fontsize=10)
    ax.set_xlim(-1.65, 1.65)
    ax.set_ylim(-1.5, 1.8)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_title("Richtungen in den Sedenionen")
    griffe = [
        plt.Line2D([], [], color=FARBE[0], lw=3.0, label="Kopie, mit Anteil auf Achse a : b in %"),
        plt.Line2D([], [], color=GRAU, lw=1.0, ls=(0, (4, 3)), label="Gegen-Kopie (30°, 90°, 150°)"),
        plt.Line2D([], [], color=HC, lw=1.6, ls=(0, (1, 2)), label="HC-Achsen (45°, 135°)"),
    ]
    ax.legend(handles=griffe, loc="upper center", bbox_to_anchor=(0.5, 0.03), ncols=1, handlelength=2.6)

    # ---------- b: Ebene der HC-Größe s ----------
    ax = ax_b
    ax.axhspan(0, 1.35, color=FARBE[1], alpha=0.07, lw=0, zorder=0)
    ax.axhspan(-1.35, 0, color=FARBE[-1], alpha=0.07, lw=0, zorder=0)
    ax.axhline(0, color="#9A9A9A", lw=0.8, zorder=1)
    ax.axvline(0, color="#9A9A9A", lw=0.8, zorder=1)
    ax.plot(np.cos(t), np.sin(t), color="#C8C8C8", lw=0.8, zorder=1)
    ax.plot([-0.5, -0.5], [-0.866, 0.866], color=GRAU, lw=1.0, ls=(0, (4, 3)), zorder=2)
    for g in gegen:
        ax.plot(g["Re_s"], g["Im_s"], marker="o", ms=8, mfc="white", mec=GRAU, mew=1.4, ls="none", zorder=3)
    for k in kopien:
        ax.plot(k["Re_s"], k["Im_s"], marker="o", ms=11, color=FARBE[k["K_Im"]], ls="none", zorder=4)
    ax.text(1.08, 0.07, "0°", ha="left", va="bottom", color=FARBE[0], fontsize=10)
    ax.text(-0.62, 0.93, "60°", ha="right", va="bottom", color=FARBE[1], fontsize=10)
    ax.text(-0.62, -0.93, "120°", ha="right", va="top", color=FARBE[-1], fontsize=10)
    ax.text(1.3, 1.2, "Klasse +", ha="right", va="center", color=FARBE[1], fontsize=10)
    ax.text(1.3, -1.2, "Klasse −", ha="right", va="center", color=FARBE[-1], fontsize=10)
    ax.text(-0.56, 0.0, "gleiches Re s", ha="right", va="center", color=GRAU, fontsize=10, rotation=90)
    ax.set_xlim(-1.35, 1.35)
    ax.set_ylim(-1.35, 1.35)
    ax.set_aspect("equal")
    ax.set_xticks([-1, -0.5, 0, 0.5, 1])
    ax.set_yticks([-1, -0.5, 0, 0.5, 1])
    ax.set_xlabel("Re s  (Bezug Blockachse): Klassen +, −, −")
    ax.set_ylabel("Im s  (Bezug HC-Achse): Klassen 0, +, −")
    ax.set_title("Dieselben Richtungen in der HC-Größe s")
    griffe = [
        plt.Line2D([], [], marker="o", ms=9, color=FARBE[0], ls="none", label="Kopie (s³ = 1)"),
        plt.Line2D([], [], marker="o", ms=8, mfc="white", mec=GRAU, mew=1.4, ls="none", label="Gegen-Kopie (s³ = −1)"),
    ]
    ax.legend(handles=griffe, loc="upper center", bbox_to_anchor=(0.5, -0.16), ncols=2, handletextpad=0.3,
              columnspacing=1.4)

    # ---------- c: HS(6) ----------
    ax = ax_c
    n6 = daten["n6_je_r"]
    rs = [1, 2, 3, 4]
    vor = [n6[str(r)]["vorhergesagt"] for r in rs]
    alt = [n6[str(r)]["damals_H138"] for r in rs]
    neu = [n6[str(r)]["neue_suche"] for r in rs]
    b = 0.26
    x = np.arange(len(rs))
    ax.grid(axis="y", color="#E3E3E3", lw=0.7, zorder=0)
    ax.bar(x - b, vor, b, color="#4D4D4D", zorder=3, label="vorhergesagt (zusammen %d)" % sum(vor))
    ax.bar(x, alt, b, color="#8FB8D8", edgecolor="#2F6C99", lw=0.9, hatch="///", zorder=3,
           label="Suche von H138 gefunden (%d)" % sum(alt))
    ax.bar(x + b, neu, b, color="#F2C49B", edgecolor="#A85A14", lw=0.9, zorder=3,
           label="neue Suche gefunden (%d)" % sum(neu))
    for xi, v in zip(x, vor):
        ax.text(xi - b, v + 2.5, str(v), ha="center", va="bottom", fontsize=10, color="#333333")
    ax.set_xticks(x)
    ax.set_xticklabels([str(r) for r in rs])
    ax.set_xlabel("belegte Komponenten r  (r = 4: oktonionisch)")
    ax.set_ylabel("Zahl der Kopien")
    ax.set_ylim(0, 122)
    ax.set_yticks([0, 25, 50, 75, 100])
    ax.set_xlim(-0.6, 3.6)
    ax.set_title("Stufe HS(6): Vorhersage 255, kein Fund außerhalb")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.16), ncols=1, handlelength=1.6)

    for achse, buchstabe in ((ax_a, "a"), (ax_b, "b"), (ax_c, "c")):
        achse.text(0.0, 1.085, buchstabe, transform=achse.transAxes, fontsize=12, fontweight="bold",
                   ha="left", va="bottom")
        achse.title.set_position((0.075, 1.0))
    return fig


if __name__ == "__main__":
    bild = zeichne()
    ziel = ORDNER / "k912_kopien_klassen.png"
    bild.savefig(ziel)
    print("geschrieben:", ziel.name)
