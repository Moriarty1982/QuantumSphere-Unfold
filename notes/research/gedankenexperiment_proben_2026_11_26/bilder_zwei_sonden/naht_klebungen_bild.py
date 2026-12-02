"""Klebungen der Naht im gebogenen Bild (Erkundung, 02.12.2026, Anschluss an sphaere_gebogen_bild.py).
Die Spitzen A und B des Rings stehen sich gegenueber; ein kleiner Hals verbindet sie. Durch den Hals laeuft die Linie auf einem Meridian,
also mit unveraendertem Drehwinkel psi um die Achse. Klebung g = Abbildung der Halsscheibe von A nach B.
Die Linie laeuft bei A unter psi_A = -arctan(3/sqrt2) ein und verlaesst B unter psi_B = +arctan(3/sqrt2) (Herleitung: Tangente an A
= 90 cos45 Ost + 135 Nord, Nord = -e2; Symmetrie der x^3-Linie = Drehung um 180 Grad um die Achse durch P: psi -> -psi).
Glatt genau dann, wenn g(psi_A) = psi_B.
Aufruf: python naht_klebungen_bild.py > naht_klebungen_out.txt"""
import os, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, FancyArrowPatch
OUT = os.path.dirname(os.path.abspath(__file__))
ROT, BLAU, GRUEN, GRAU = "#c0392b", "#1f5fa8", "#2e8b57", "#888888"
psiA = -np.degrees(np.arctan(3 / np.sqrt(2))); psiB = -psiA
# numerische Kontrolle an der Linie selbst
c = 1 / np.sqrt(2); a = np.array([0, c, c]); e1 = np.array([1.0, 0, 0]); e2 = np.cross(a, e1)
def fl(phi, lat): return np.stack([np.cos(lat) * np.cos(phi), np.cos(lat) * np.sin(phi), np.sin(lat)], -1)
dt = 1e-6; k = fl(np.radians(90) * np.array([-1, -1 + dt, 1 - dt, 1]), np.radians(45) * np.array([-1, -1 + dt, 1 - dt, 1])**3)
num = [np.degrees(np.arctan2(d @ e2, d @ e1)) for d in (k[1] - k[0], k[2] - k[3])]
print(f"psi_A = -arctan(3/sqrt2) = {psiA:.4f} Grad (numerisch {num[0]:.4f}); psi_B = {psiB:.4f} Grad (numerisch {num[1]:.4f})")
def wrap(x): return (x + 180) % 360 - 180
klebungen = [("1  direkt (g = id)", lambda p: p, "Torus"),
             ("2  Drehung um 180° (J)", lambda p: p + 180, "Torus"),
             (f"3  Drehung um {psiB - psiA:.1f}°".replace(".", ","), lambda p: p + (psiB - psiA), "Torus"),
             ("4  Spiegelung (ψ ↦ −ψ)", lambda p: -p, "Klein'sche Flasche")]
fig, axs = plt.subplots(1, 4, figsize=(21, 6.2))
for ax, (titel, g, flaeche) in zip(axs, klebungen):
    weiter = wrap(g(psiA)); knick = abs(wrap(weiter - psiB))
    print(f"{titel:28s}: Linie kommt aus dem Hals bei {weiter:8.3f} Grad, B verlangt {psiB:.3f} Grad -> Knick {knick:7.3f} Grad; Flaeche: {flaeche}")
    ax.add_patch(plt.Circle((0, 0), 1, fill=False, color=GRAU, lw=1.5, ls="--"))
    ax.plot(0, 0, "o", color="k", ms=5)
    def pfeil(ang, col, ls="-", lab=None, r=1.35):
        x, y = r * np.cos(np.radians(ang)), r * np.sin(np.radians(ang))
        ax.add_patch(FancyArrowPatch((0, 0), (x, y), arrowstyle="-|>", mutation_scale=22, color=col, lw=3, ls=ls))
        if lab: ax.text(1.62 * np.cos(np.radians(ang)), 1.62 * np.sin(np.radians(ang)), lab, color=col, ha="center", va="center", fontsize=11, weight="bold")
    pfeil(psiA, ROT, lab=f"ein bei A\n{psiA:.2f}°")
    pfeil(psiB, GRUEN, lab=f"B verlangt\n{psiB:.2f}°")
    if knick > 0.01:
        gleich = abs(wrap(weiter - psiA)) < 0.01
        pfeil(weiter, BLAU, ls="--", lab=None if gleich else f"nach Klebung\n{weiter:.2f}°", r=1.15)
        if gleich: ax.text(-1.0, -1.25, "nach Klebung\n= wie bei A", color=BLAU, ha="center", fontsize=11, weight="bold")
        lo, hi = sorted([weiter, psiB]) if abs(weiter - psiB) <= 180 else sorted([weiter, psiB])[::-1]
        ax.add_patch(Arc((0, 0), 0.9, 0.9, theta1=min(weiter, psiB) if abs(weiter - psiB) <= 180 else max(weiter, psiB),
                         theta2=max(weiter, psiB) if abs(weiter - psiB) <= 180 else min(weiter, psiB) + 360, color=BLAU, lw=2))
        ax.text(0, -1.95, f"Knick {knick:.1f}°", ha="center", fontsize=14, color=BLAU, weight="bold")
    else:
        ax.text(0, -1.95, "glatt (Knick 0°)", ha="center", fontsize=14, color=GRUEN, weight="bold")
    if "Spiegel" in titel:
        ax.plot([-1.3, 1.3], [0, 0], color="k", lw=1, ls=":"); ax.text(1.32, 0.08, "Spiegelachse", fontsize=9)
    ax.text(0, -2.3, f"Fläche: {flaeche}", ha="center", fontsize=11)
    ax.set_xlim(-2.1, 2.1); ax.set_ylim(-2.5, 2.1); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(titel, fontsize=13)
fig.suptitle("Naht des Rings, Blick entlang der Achse durch den Hals zwischen A und B: Linie läuft bei A unter −arctan(3/√2) ein, B verlangt +arctan(3/√2). "
             "Nur Drehung um 129,5° oder Spiegelung machen sie glatt; die Spiegelung für jede Streckung und Biegung (Symmetrie der x³-Linie)",
             fontsize=11.5)
fig.tight_layout(rect=(0, 0, 1, 0.92))
fig.savefig(os.path.join(OUT, "naht_klebungen_bild.png"), dpi=120)
print("Bild: naht_klebungen_bild.png")
