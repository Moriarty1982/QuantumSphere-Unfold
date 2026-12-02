"""Skizze zu H346 (02.12.2026): x^3-Bahn bis 45 Grad, reell und als Phase; drei Startrichtungen = Baum; Vergleich mit Daten."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
GELB, ROT, BLAU, GRAU, GRUEN = "#e0a800", "#c0392b", "#2c6fbb", "#888888", "#2e8b57"
fig, ax = plt.subplots(1, 3, figsize=(20, 6.6))

# 1 reell
a = ax[0]
a.axhspan(0, 1.6, color=ROT, alpha=0.06); a.axhspan(-1.6, 0, color=BLAU, alpha=0.06)
a.axhline(0, color=GELB, lw=3, alpha=0.6, label="Lichtlinie vorher")
t = np.linspace(-1, 1, 300)
for lam, ls, lw, al in ((0.5, ":", 1.2, 0.8), (2.0, ":", 1.2, 0.8), (1.0, "-", 3, 1)):
    a.plot(t, lam * t**3, color=ROT if lam == 1 else GRAU, ls=ls, lw=lw, alpha=al)
a.plot([-1, 1], [-1, 1], color=GELB, lw=2.5, ls="--", label="Sehne unter 45° (Lichtachse am Ende)")
a.plot([-1, 1], [-1, 1], "o", ms=11, color="k")
a.plot(0, 0, "o", ms=11, mfc="white", mec="k")
tt = np.array([0.6, 1.0]); a.plot(tt, 1 + 3 * (tt - 1), color=ROT, lw=1.2)
a.text(0.42, 0.25, "Endtangente\n71,57°", color=ROT, fontsize=10)
a.text(-0.2, 1.38, "Achsenskala ×2: Sehne 63,4°", color=GRAU, fontsize=9); a.text(-0.2, 1.22, "Achsenskala ×½: Sehne 26,6°", color=GRAU, fontsize=9)
a.text(0.15, -0.55, "ungerade: ein Punkt oben,\neiner unten (J-Paar, ½ : ½)", fontsize=10)
a.set_xlim(-1.1, 1.1); a.set_ylim(-1.5, 1.5); a.set_aspect("equal"); a.set_xlabel("Zeit t"); a.set_ylabel("E/B-Dominanz")
a.legend(loc="lower right", fontsize=8.5)
a.set_title("1  Reell: y = k·t³ — 45° hängt an der Achsenskala\n(Konvention, kein Inhalt)", fontsize=12)

# 2 komplex: drei Startrichtungen, Kubus -> 45 Grad
a = ax[1]; th = np.linspace(0, 2 * np.pi, 400)
a.plot(np.cos(th), np.sin(th), color="k", lw=0.8)
cols = [ROT, GRUEN, BLAU]
for k, start in enumerate((15, 135, 255)):
    s = np.linspace(0, 1, 300); ang = np.radians(start) * (1 + 2 * s); r = 0.35 + 0.6 * s
    a.plot(r * np.cos(ang), r * np.sin(ang), color=cols[k], lw=1.8, alpha=0.8)
    a.annotate("", xy=(0.95 * np.cos(np.radians(start)), 0.95 * np.sin(np.radians(start))), xytext=(0, 0),
               arrowprops=dict(arrowstyle="->", lw=2.5, color=cols[k]))
    a.text(1.13 * np.cos(np.radians(start)), 1.13 * np.sin(np.radians(start)), f"{start}°", color=cols[k], fontsize=12, ha="center", va="center")
a.annotate("", xy=(1.3 * np.cos(np.pi / 4), 1.3 * np.sin(np.pi / 4)), xytext=(0.98 * np.cos(np.pi / 4), 0.98 * np.sin(np.pi / 4)),
           arrowprops=dict(arrowstyle="-|>", lw=3, color=GELB))
a.text(1.0, 1.05, "nach z³: alle drei\nlaufen unter 45°", fontsize=10, color="#9a7400")
a.text(0, -1.45, "drei Startrichtungen, je 120° auseinander = drei Generationen\nSpiralen: Phase wird verdreifacht (15° → 45°, 135° → 405°, 255° → 765°)", ha="center", fontsize=9.5)
a.set_xlim(-1.6, 1.8); a.set_ylim(-1.75, 1.6); a.set_aspect("equal"); a.axis("off")
a.set_title("2  Als Phase: w = z³, Ende bei 45°\n⇒ Start bei 15° + k·120°", fontsize=12)

# 3 Baum gegen Daten
a = ax[2]
def massen(d):
    return np.sort([(1 + np.sqrt(2) * np.cos(d + 2 * np.pi * k / 3))**2 for k in range(3)])
mb = massen(np.radians(15)); mb = mb / mb[-1]
md = np.array([0.51099895, 105.6583755, 1776.86]); md = md / md[-1]
x = np.arange(3); w = 0.36
a.bar(x - w / 2, np.maximum(mb, 1e-6), w, color=GELB, label="Baum (Start 15°): K = ⅔")
a.bar(x + w / 2, md, w, color=ROT, label="Daten (Phase 12,73°)")
a.set_yscale("log"); a.set_ylim(1e-6, 3)
a.set_xticks(x); a.set_xticklabels(["e", "μ", "τ"], fontsize=12)
a.text(-0.18, 2e-6, "m_e = 0", fontsize=10, rotation=90, color="#9a7400")
a.text(1, 0.2, "μ/τ: 0,0718 gegen 0,0595\n(+20,7 %)", ha="center", fontsize=10)
a.set_ylabel("Masse / m_τ (log)")
a.legend(loc="lower right", fontsize=9.5)
a.set_title("3  Ergebnis: der Baum (H290/H322)\nDaten liegen φ = 2,27° daneben, φ folgt nicht", fontsize=12)
fig.suptitle("H346: Auseinanderziehen auf einer x³-Bahn, Lichtachse am Ende unter 45°", fontsize=14)
fig.tight_layout(); fig.savefig("kubisch_45_bild.png", dpi=140)
