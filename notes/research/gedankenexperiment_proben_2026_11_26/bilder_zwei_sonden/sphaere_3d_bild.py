"""Sphaere des Zwei-Sonden-Bilds in 3D (Stand 02.12.2026, H344-H348). Schematisch.
Hoehenlinie r70/H285: t = tan(theta/2); R t=0 (Nordpol), M t=beta_sym, P t=1 (Aequator = Licht), T t=1/beta_sym, Suedpol t=inf.
J: t -> -1/t = Drehung um 180 Grad (M <-> T; H349). Grosskreis um chi = arccos(1/gamma_L) = 57,57 Grad geneigt -> von oben Ellipse 1 : 1/gamma_L.
Drei Kubikwurzel-Richtungen 15 + 120k Grad (H346, Baum) auf dem Aequator."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
GELB, ROT, BLAU, GRAU, GRUEN, LILA = "#e0a800", "#c0392b", "#2c6fbb", "#666666", "#2e8b57", "#7d3c98"
B = 0.5494056; gL = (1 + B**2) / (1 - B**2); chi = np.arccos(1 / gL)
th = lambda t: 2 * np.arctan(t)
pts = {"R  (t = 0)": (th(0), BLAU), "M  (t = β)": (th(B), ROT), "P  (t = 1, Licht)": (th(1), GELB), "T  (t = 1/β)": (th(1 / B), LILA)}
def xyz(theta, phi=0.0):
    return np.sin(theta) * np.cos(phi), np.sin(theta) * np.sin(phi), np.cos(theta)
s = np.linspace(0, 2 * np.pi, 400)
fig = plt.figure(figsize=(19, 7.6))
# 1 schraeg
ax = fig.add_subplot(1, 3, 1, projection="3d")
u, v = np.mgrid[0:2 * np.pi:40j, 0:np.pi:20j]
ax.plot_wireframe(np.cos(u) * np.sin(v), np.sin(u) * np.sin(v), np.cos(v), color="#cccccc", lw=0.4)
ax.plot(np.cos(s), np.sin(s), 0 * s, color=GELB, lw=3, label="Äquator = Licht (Nullachse)")
tm = np.linspace(0, np.pi, 200); ax.plot(np.sin(tm), 0 * tm, np.cos(tm), color=GRAU, lw=1.5, ls="--", label="Höhenlinie r70 (Meridian)")
# geneigter Grosskreis (um x-Achse gekippt)
gx, gy, gz = np.cos(s), np.sin(s) * np.cos(chi), np.sin(s) * np.sin(chi)
ax.plot(gx, gy, gz, color=ROT, lw=1.8, label=f"Großkreis {np.degrees(chi):.2f}° geneigt (Lage von M)")
for name, (t_, c) in pts.items():
    ax.scatter(*xyz(t_), s=70, color=c, edgecolor="k", zorder=5); ax.text(*np.add(xyz(t_), (0.08, 0, 0.06)), name.split()[0], color=c, fontsize=11, weight="bold")
ax.scatter(0, 0, -1, s=70, color="k"); ax.text(0.08, 0, -1.15, "t = ∞", fontsize=10)
for k in range(3):
    p = np.radians(15 + 120 * k); ax.scatter(np.cos(p), np.sin(p), 0, s=50, color=GRUEN, marker="D", zorder=6)
ax.plot([0, 0], [0, 0], [-1.25, 1.25], color="k", lw=0.8)
ax.view_init(elev=18, azim=-60); ax.set_xlim(-1, 1); ax.set_ylim(-1, 1); ax.set_zlim(-1, 1); ax.set_box_aspect((1, 1, 1)); ax.set_axis_off()
ax.legend(loc="upper center", fontsize=9, frameon=False, bbox_to_anchor=(0.5, 0.06), ncol=1)
ax.set_title("1  Sphäre schräg: Pole = die zwei Enden,\nÄquator = Licht, Frames auf einem Meridian", fontsize=12)
# 2 Seitenansicht (x-z)
b = fig.add_subplot(1, 3, 2)
b.plot(np.cos(s), np.sin(s), color="#bbbbbb", lw=1); b.axhline(0, color=GELB, lw=3)
b.text(-1.02, 0.04, "Licht P (Äquator)", color=GELB, fontsize=10, weight="bold", va="bottom")
for name, (t_, c) in pts.items():
    x, _, zz = xyz(t_); b.plot([0, x], [0, zz], color=c, lw=1); b.plot(x, zz, "o", ms=10, color=c, mec="k"); b.text(x + 0.06, zz + 0.03, name, color=c, fontsize=10)
b.plot(0, -1, "ko"); b.text(0.06, -1.08, "t = ∞", fontsize=10)
xm, _, zm = xyz(th(B)); xt, _, zt = xyz(th(1 / B))
b.annotate("", xy=(xt, zt), xytext=(xm, zm), arrowprops=dict(arrowstyle="<->", color=GRUEN, lw=1.5, ls="--"))
b.text(xm + 0.02, 0.22, "J: t ↦ −1/t\ndreht um 180° (H349)\n(M ↔ T, R ↔ ∞)", color=GRUEN, fontsize=9.5)
ang = np.linspace(np.pi / 2, np.pi / 2 - th(B), 50); b.plot(0.3 * np.cos(ang), 0.3 * np.sin(ang), color=ROT)
b.text(0.12, 0.36, f"{np.degrees(th(B)):.2f}°", color=ROT, fontsize=10)
b.text(0, -1.38, f"Polwinkel von M: 2·arctan β = arccos(1/γ_L) = {np.degrees(th(B)):.2f}°", ha="center", fontsize=9.5)
b.set_aspect("equal"); b.set_xlim(-1.3, 1.6); b.set_ylim(-1.5, 1.3); b.axis("off")
b.set_title("2  Seitenansicht: Höhenlinie t = tan(θ/2)", fontsize=12)
# 3 von oben
c = fig.add_subplot(1, 3, 3)
c.plot(np.cos(s), np.sin(s), color=GELB, lw=3)
c.plot(gx, gy, color=ROT, lw=2); c.fill(gx, gy, color=ROT, alpha=0.08)
for k in range(3):
    p = np.radians(15 + 120 * k); c.plot([0, np.cos(p)], [0, np.sin(p)], color=GRUEN, lw=1.2); c.plot(np.cos(p), np.sin(p), "D", color=GRUEN, ms=7)
    c.text(1.12 * np.cos(p), 1.12 * np.sin(p), f"{15+120*k}°", color=GRUEN, ha="center", va="center", fontsize=10)
c.plot(0, 0, "o", color=BLAU, mec="k", ms=9); c.text(0.06, -0.14, "R oben,\nt = ∞ unten", fontsize=9, color=BLAU)
c.annotate("", xy=(0, np.cos(chi)), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color=ROT))
c.text(0.06, 0.62, f"kleine Halbachse\n1/γ_L = {np.cos(chi):.3f}", color=ROT, fontsize=9.5)
c.text(0, -1.38, "geneigter Kreis von oben = Ellipse 1 : 1/γ_L (Lesart μ = β², r70.3/4)\n◆ Kubikwurzeln von e^{i·45°} = drei Generationen am Baum (H346)", ha="center", fontsize=9.5)
c.set_aspect("equal"); c.set_xlim(-1.4, 1.4); c.set_ylim(-1.55, 1.3); c.axis("off")
c.set_title("3  Von oben: Ellipse und drei Richtungen", fontsize=12)
fig.suptitle("Geometrie der Sphäre im Zwei-Sonden-Bild, Stand 02.12.2026 (schematisch; R, M, P, T nach r70/H285, Achse nach H297)", fontsize=13)
fig.tight_layout(rect=(0, 0, 1, 0.94))
fig.savefig("sphaere_3d_bild.png", dpi=130)
