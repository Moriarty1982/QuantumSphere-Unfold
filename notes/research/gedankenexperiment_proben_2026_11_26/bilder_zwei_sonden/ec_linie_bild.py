"""Skizze (02.12.2026, schematisch, nicht massstabsgetreu): Linie als Quelle in Einstein-Cartan.
1 Draufsicht: Keil (Energie je Laenge mu) -> zwei Strahlen, Doppelbild. 2 Schraube (Spin je Laenge J, Torsion) -> Zeitsprung um die Linie.
3 Ankunftszeiten der zwei Arme."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
GELB, ROT, BLAU, GRAU, GRUEN = "#e0a800", "#c0392b", "#2c6fbb", "#999999", "#2e8b57"
fig = plt.figure(figsize=(20, 6.8))

# 1 Draufsicht
a = fig.add_subplot(1, 3, 1)
S, O = np.array([-3.0, 0.0]), np.array([3.0, 0.0])
d = 0.22  # halber Knickwinkel (uebertrieben)
a.fill([0, 3.4, 3.4], [0, 3.4 * np.tan(d), -3.4 * np.tan(d)], color=GRAU, alpha=0.25)
a.text(1.6, -1.55, "fehlender Keil  Δ = 8πGμ/c²", fontsize=10, va="center", ha="center")
a.plot(0, 0, "o", ms=14, color="k"); a.text(0, -0.45, "Linie\n(von oben)", ha="center", fontsize=10)
for sg, col in ((1, ROT), (-1, BLAU)):
    P = np.array([0.0, sg * 0.9])
    a.plot([S[0], P[0]], [S[1], P[1]], color=col, lw=2.5)
    a.plot([P[0], O[0]], [P[1], O[1]], color=col, lw=2.5)
    v = (O - P) / np.linalg.norm(O - P); img = O - v * 6.6
    a.plot([O[0], img[0]], [O[1], img[1]], color=col, lw=1, ls="--")
    a.plot(img[0], img[1], "*", ms=16, color=col)
    a.text(img[0], img[1] + sg * 0.3, "Bild " + ("links" if sg > 0 else "rechts"), color=col, ha="center", fontsize=10)
a.plot(*S, "*", ms=18, color=GELB, mec="k"); a.text(S[0], S[1] - 0.45, "Quelle", ha="center", fontsize=10)
a.plot(*O, "o", ms=12, color="k"); a.text(O[0] + 0.1, O[1] + 0.25, "Beobachter", fontsize=10)
a.set_xlim(-4, 4); a.set_ylim(-2.2, 2.2); a.axis("off")
a.set_title("1  Energie je Länge (Krümmung): Keil\nzwei Arme, ein Objekt doppelt", fontsize=12)

# 2 Schraube
b = fig.add_subplot(1, 3, 2, projection="3d")
z = np.linspace(-1.2, 1.2, 10); b.plot([0] * 10, [0] * 10, z, color="k", lw=4)
ph = np.linspace(0, 2 * np.pi, 300); pitch = 0.5
b.plot(np.cos(ph), np.sin(ph), -0.4 + pitch * ph / (2 * np.pi), color=GRUEN, lw=3)
b.plot(np.cos(ph), np.sin(ph), -0.4 + 0 * ph, color=GRAU, lw=1, ls=":")
b.scatter([1], [0], [-0.4], s=60, color="k"); b.scatter([1], [0], [-0.4 + pitch], s=60, color=GRUEN)
b.plot([1, 1], [0, 0], [-0.4, -0.4 + pitch], color=GRUEN, lw=1.5, ls="--")
b.text(1.15, 0, -0.15, "Zeitsprung\nΔt ≈ 8πGJ/c⁴", color=GRUEN, fontsize=10)
b.text(-0.2, 0, 1.3, "Linie (Spin J je Länge)", fontsize=10)
b.set_xlabel("x"); b.set_ylabel("y"); b.set_zlabel("Zeit t")
b.set_xticks([]); b.set_yticks([]); b.set_zticks([]); b.view_init(elev=18, azim=-60)
b.set_title("2  Spin je Länge (Torsion): Schraube\neinmal herum = Zeitsprung", fontsize=12)

# 3 Ankunftszeiten
c = fig.add_subplot(1, 3, 3)
c.axhline(0, color="k", lw=1)
c.plot([0, 0], [0, 1], color=ROT, lw=4); c.text(0, 1.08, "Arm links", color=ROT, ha="center", fontsize=11)
c.plot([1.6, 1.6], [0, 1], color=BLAU, lw=4); c.text(1.6, 1.08, "Arm rechts", color=BLAU, ha="center", fontsize=11)
c.annotate("", xy=(1.6, 0.5), xytext=(0, 0.5), arrowprops=dict(arrowstyle="<->", lw=2, color=GRUEN))
c.text(0.8, 0.56, "Δt ~ Spin J", color=GRUEN, ha="center", fontsize=11)
c.text(0.8, -0.35, "Ankunftszeit beim Beobachter →", ha="center", fontsize=10)
c.text(-0.6, -0.75, "• reine Lichtlinie (a = b): Licht erzeugt in Einstein–Cartan keine Torsion\n   ⇒ nur Keil, Δt = 0, beide Arme gleichzeitig\n"
       "• Linie mit Fermion-Spin (a ≠ b, Weyl-Zustände aus W1): Keil und Zeitsprung\n• offen: Ist die Ganghöhe der Schraube die der gekräuselten Wand (H280/H283)?", fontsize=9.5, va="top")
c.set_xlim(-0.8, 2.6); c.set_ylim(-1.6, 1.3); c.axis("off")
c.set_title("3  Zwei Arme, gleicher Ursprung, zwei Zeiten", fontsize=12)
fig.suptitle("Die Linie als Quelle in Einstein–Cartan (schematisch, Formeln aus dem Gedächtnis, nicht nachgerechnet)", fontsize=14)
fig.tight_layout(rect=(0, 0, 1, 0.94)); fig.savefig("ec_linie_bild.png", dpi=140)
