"""H349: x^3-Lichtlinie als Band, an den aeusseren Punkten verklebt (schematisch)."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
GELB, ROT, BLAU, GRAU, GRUEN, LILA = "#e0a800", "#c0392b", "#2c6fbb", "#666666", "#2e8b57", "#7d3c98"
fig = plt.figure(figsize=(21, 7.4))
# 1 Kurve und Naht
a = fig.add_subplot(1, 3, 1)
t = np.linspace(-1, 1, 300)
a.axhspan(0, 1.6, color=ROT, alpha=0.05); a.axhspan(-1.6, 0, color=BLAU, alpha=0.05)
a.axhline(0, color=GELB, lw=2, alpha=0.6); a.plot(t, t**3, color=ROT, lw=3)
a.plot([-1, 1], [-1, 1], color=GELB, ls="--", lw=2)
for te in (-1, 1):
    d = np.array([1, 3]) / np.sqrt(10) * 0.45
    a.annotate("", xy=(te + d[0], te**3 + d[1]), xytext=(te, te**3), arrowprops=dict(arrowstyle="->", color="k", lw=2))
    a.plot(te, te**3, "o", color="k", ms=11)
a.text(1.2, 1.05, "gleiche Richtung\n71,57°", fontsize=10); a.text(-1.35, -0.4, "gleiche Richtung\n71,57°", fontsize=10)
a.annotate("", xy=(-1, -1), xytext=(1, 1), arrowprops=dict(arrowstyle="<->", color=GRUEN, lw=1.6, ls=":", connectionstyle="arc3,rad=-0.55"))
a.text(0.35, -0.95, "Naht: beide Enden\nsind ein Punkt", color=GRUEN, fontsize=10.5)
a.text(0.62, 0.3, "Krümmung +0,19", color=ROT, fontsize=9.5); a.text(-0.95, -1.35, "Krümmung −0,19", color=ROT, fontsize=9.5)
a.text(-1.3, 1.45, "E-dominant", color=ROT, fontsize=10); a.text(-1.3, -1.55, "B-dominant", color=BLAU, fontsize=10)
a.set_xlim(-1.4, 1.7); a.set_ylim(-1.65, 1.65); a.set_xlabel("Zeit t"); a.set_ylabel("E/B-Dominanz")
a.set_title("1  Die x³-Linie schließt glatt (C¹),\naber mit Krümmungssprung an der Naht", fontsize=12)
# 2 drei Klebungen als Baender
def band(ax, twist_per_loop, loops, z0, col, label):
    s = np.linspace(0, 2 * np.pi * loops, 600 * loops)
    R = 1.0 + 0.0 * s
    rr = R
    ang = twist_per_loop * s / (2 * np.pi)
    w = 0.22
    for sgn in (-1, 1):
        pass
    X1 = (rr + w * np.cos(ang)) * np.cos(s); Y1 = (rr + w * np.cos(ang)) * np.sin(s); zz = z0 - (0.38 * s / (2 * np.pi) if loops > 1 else 0); Z1 = zz + w * np.sin(ang)
    X2 = (rr - w * np.cos(ang)) * np.cos(s); Y2 = (rr - w * np.cos(ang)) * np.sin(s); Z2 = zz - w * np.sin(ang)
    for i in range(0, len(s) - 1, 3):
        ax.plot([X1[i], X2[i]], [Y1[i], Y2[i]], [Z1[i], Z2[i]], color=col, lw=0.6, alpha=0.55)
    ax.plot(X1, Y1, Z1, color=col, lw=1.3); ax.plot(X2, Y2, Z2, color="k", lw=1.0)
    ax.text(1.45, 0, z0, label, color=col, fontsize=10)
b = fig.add_subplot(1, 3, 2, projection="3d")
band(b, 0.0, 1, 1.5, GRAU, "Verschiebung: Ring\n(1 Umlauf, kein Vorzeichen)")
band(b, np.pi, 1, 0.3, LILA, "Spiegelung E↔B: Möbius\n(½ Drehung je Umlauf, nicht orientierbar)")
band(b, np.pi / 2, 4, -0.55, GRUEN, "Dualitätsdrehung J: Spinorband\n(¼ Drehung je Umlauf, gezeichnet\nals 4 Umläufe übereinander:\nnach 2 Umläufen −1, nach 4 zu)")
b.set_xlim(-1.3, 1.3); b.set_ylim(-1.3, 1.3); b.set_zlim(-2.2, 1.9); b.set_box_aspect((1, 1, 1.25)); b.set_axis_off(); b.view_init(elev=22, azim=-70)
b.set_title("2  Drei Arten, das Band an der Naht zu kleben", fontsize=12)
# 3 E/B-Ebene
c = fig.add_subplot(1, 3, 3)
c.plot(np.cos(np.linspace(0, 2*np.pi, 200)), np.sin(np.linspace(0, 2*np.pi, 200)), color="#bbbbbb")
c.plot([-1.25, 1.25], [-1.25, 1.25], color=GELB, lw=2.5); c.plot([-1.25, 1.25], [1.25, -1.25], color=GELB, lw=2.5)
c.text(0.78, 0.92, "Licht 45°", color=GELB, fontsize=10, weight="bold"); c.text(-1.12, 0.92, "Licht 135°", color=GELB, fontsize=10, weight="bold")
labs = ["E", "B", "−E", "−B"]
for k in range(4):
    p = np.radians(90 * k)
    c.annotate("", xy=(np.cos(p), np.sin(p)), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color=[ROT, BLAU, ROT, BLAU][k], lw=2))
    c.text(1.15 * np.cos(p), 1.15 * np.sin(p), f"{labs[k]}\n(Umlauf {k})", ha="center", va="center", fontsize=10, color=[ROT, BLAU, ROT, BLAU][k])
arc = np.linspace(0.15, np.pi / 2 - 0.15, 40); c.plot(0.55 * np.cos(arc), 0.55 * np.sin(arc), color=GRUEN, lw=2)
c.annotate("", xy=(0.55 * np.cos(arc[-1]), 0.55 * np.sin(arc[-1])), xytext=(0.55 * np.cos(arc[-3]), 0.55 * np.sin(arc[-3])), arrowprops=dict(arrowstyle="->", color=GRUEN))
c.text(0.18, 0.2, "J: ¼ Drehung\nje Umlauf", color=GRUEN, fontsize=10)
c.text(0, -1.85, "Auf der Zustandskugel zählt jeder Winkel doppelt:\n¼ Drehung hier = ½ Drehung dort (M ↔ T).\nNach 2 Umläufen ist die Kugel wieder gleich, das Feld aber −1:\ngegen die Kugel ist (E, B) ein Spinor.", ha="center", fontsize=10)
c.set_aspect("equal"); c.set_xlim(-1.5, 1.5); c.set_ylim(-2.3, 1.45); c.axis("off")
c.set_title("3  Klebung mit J: E → B → −E → −B → E", fontsize=12)
fig.suptitle("H349: Die gebogene Lichtlinie als Band, an den äußeren Punkten verklebt (Rechnung k576/k576b; K = 2 folgt nicht)", fontsize=13)
fig.tight_layout(rect=(0, 0, 1, 0.94))
fig.savefig("/mnt/project-files/zwei-sonden-bild/spinorband_bild.png", dpi=125)
