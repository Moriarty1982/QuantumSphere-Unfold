"""Skizze v2 (02.12.2026): Marcs Abfolge Punkt -> Teilung an die Enden -> Enden = ein Punkt (Kreis) -> Linie oeffnet zur Ellipse,
darunter der Bestand (HC ab R, Licht als Rand) und der Schatten (H159, H285, H319, H324, H344)."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
B = 0.5494056
GELB, ROT, BLAU, GRAU, GRUEN = "#e0a800", "#c0392b", "#2c6fbb", "#666666", "#2e8b57"
fig = plt.figure(figsize=(20, 10.5))
fig.set_size_inches(25, 10.5)
gs = fig.add_gridspec(2, 10, height_ratios=[1, 1.05])
A = [fig.add_subplot(gs[0, 2*k:2*k+2]) for k in range(5)]

# 1 Punkt
a = A[0]
a.axhline(0, color=GELB, lw=4); a.plot(0, 0, "o", ms=16, color="k")
a.text(0, 0.35, "Anfang: nur ein Punkt\n(Photon, t = 0)", ha="center", fontsize=11)
a.set_xlim(-3, 3); a.set_ylim(-1, 1); a.set_yticks([]); a.set_xlabel("t")
a.set_title("1  Ein Punkt auf der Lichtlinie", fontsize=12)

# 2 Linie aufgezogen (Zwischenschritt)
a = A[1]
a.axhspan(0, 1.1, color=ROT, alpha=0.07); a.axhspan(-1.1, 0, color=BLAU, alpha=0.07)
a.axhline(0, color=GELB, lw=4)
a.text(-2.9, 0.78, "elektrisch dominant (R, M)", color=ROT, fontsize=10)
a.text(-2.9, -0.95, "magnetisch dominant (T)", color=BLAU, fontsize=10)
a.plot(0, 0, "o", ms=12, color="k")
for sg in (1, -1):
    a.annotate("", xy=(0, 0.7 * sg), xytext=(0, 0.06 * sg), arrowprops=dict(arrowstyle="->", lw=2, color=ROT if sg > 0 else BLAU))
tt = np.linspace(-3, 3, 200)
a.plot(tt, 0.6 * (1 - np.exp(-np.abs(tt))), color=ROT, ls="--"); a.plot(tt, -0.6 * (1 - np.exp(-np.abs(tt))), color=BLAU, ls="--")
a.set_xlim(-3, 3); a.set_ylim(-1.1, 1.1); a.set_xlabel("Zeit t"); a.set_ylabel("E/B-Dominanz")
a.set_title("2  Die Linie wird aufgezogen\n(Zwischenschritt)", fontsize=12)

# 3 Teilung an die Enden (Tausch J: t -> -1/t)
a = A[2]
a.axhline(0, color=GELB, lw=4)
a.plot(0, 0, "o", ms=14, mfc="white", mec="k")
for s in (1, -1):
    a.annotate("", xy=(2.75 * s, 0), xytext=(0.25 * s, 0), arrowprops=dict(arrowstyle="->", lw=2.5, color=GRUEN))
    a.plot(2.85 * s, 0, "o", ms=14, color="k")
a.text(0, 0.45, "Tausch J:  t ↦ −1/t\nMitte 0 → Enden ±∞", ha="center", fontsize=11, color=GRUEN)
a.text(0, -0.55, "rechts und links: derselbe Punkt (+∞ = −∞)", ha="center", fontsize=10)
a.set_xlim(-3.2, 3.2); a.set_ylim(-1, 1); a.set_yticks([]); a.set_xticks([-2.85, 0, 2.85]); a.set_xticklabels(["−∞", "0", "+∞"])
a.set_title("3  HC = ½(1 + J): Mitte und Enden", fontsize=12)

# 4 Sphaere: der eine Punkt als die zwei Pole; ein geneigter Kreis erscheint als Ellipse
a = A[3]
th = np.linspace(0, 2 * np.pi, 400)
a.plot(np.cos(th), np.sin(th), color="k", lw=1.2)
a.plot(np.cos(th), 0.18 * np.sin(th), color=GRAU, lw=0.8, ls=":")
a.plot(0, 1, "o", ms=13, color="k"); a.plot(0, -1, "o", ms=13, color="k")
a.text(0.12, 1.08, "Pol: t = 0", fontsize=10); a.text(0.12, -1.18, "Pol: t = ±∞", fontsize=10)
a.annotate("", xy=(0.0, -0.9), xytext=(0.0, 0.9), arrowprops=dict(arrowstyle="<->", lw=1.5, color=GRUEN))
a.text(0.06, 0.35, "J tauscht\ndie Pole", fontsize=9, color=GRUEN)
chi = np.arccos((1 - B**2) / (1 + B**2))
a.plot(np.cos(th), np.cos(chi) * np.sin(th), color=ROT, lw=2.5)
a.text(0, -1.55, f"Kreis um {np.degrees(chi):.2f}° geneigt\n→ von oben gesehen Ellipse, Achsen 1 : {np.cos(chi):.3f} = 1 : 1/γ_L", ha="center", fontsize=9.5)
a.set_xlim(-1.5, 1.5); a.set_ylim(-1.9, 1.4); a.set_aspect("equal"); a.axis("off")
a.set_title("4  Ein Punkt = zwei Pole einer Sphäre", fontsize=12)

# 5 Linie oeffnet zur Ellipse
a = A[4]; phi = np.linspace(0, 2 * np.pi, 300)
for mu, col, lw, lab in ((1.0, GELB, 4, "a = b: Strecke (Licht)"), (0.75, "#d98c00", 1.5, None), (0.5, "#c86a1e", 1.5, None), (B**2, ROT, 2.5, "μ = β_sym²: M")):
    z = np.exp(1j * phi) + mu * np.exp(-1j * phi)
    a.plot(z.real, z.imag, color=col, lw=lw, label=lab)
a.plot([-2, 2], [0, 0], "o", ms=10, color="k")
a.text(0, 0.95, "Endpunkte ±2a: derselbe Umlauf\nbei φ = 0 und φ = π", ha="center", fontsize=10)
a.annotate("", xy=(0, 0.68), xytext=(0, 0.12), arrowprops=dict(arrowstyle="->", lw=2, color=ROT))
a.annotate("", xy=(0, -0.68), xytext=(0, -0.12), arrowprops=dict(arrowstyle="->", lw=2, color=ROT))
a.text(0.08, -0.45, "a ≠ b: öffnet", fontsize=10, color=ROT)
a.set_xlim(-2.4, 2.4); a.set_ylim(-1.5, 1.5); a.set_aspect("equal"); a.axis("off"); a.legend(loc="lower center", fontsize=9, ncol=2, bbox_to_anchor=(0.5, -0.1))
a.set_title("5  Schatten: Linie wird Ellipse\n(wie weit: offen, OP1)", fontsize=12)

# unten: Bestand B und Schatten C
b = fig.add_subplot(gs[1, 0:5])
b.axhline(1, color=GELB, lw=4); b.axhline(-1, color=GELB, lw=4)
b.text(0.1, 1.04, "Lichtpunkt z = +1", fontsize=10); b.text(0.1, -1.1, "Lichtpunkt z = −1", fontsize=10)
rng = np.random.default_rng(3); m = 0.35
for k in range(14):
    z = [0.0]
    for n in range(12):
        zz = z[-1]; s = 1 if rng.random() < (1 + m * zz) / 2 else -1
        z.append((zz + s * m) / (1 + s * m * zz))
    b.plot(range(len(z)), z, color=GRAU, lw=1, alpha=0.7)
b.plot(0, 0, "o", ms=12, color="k"); b.text(0.3, 0.06, "Start R: z = 0 (stehendes Feld, keine Zeit)", fontsize=10)
b.axhline(B, color=ROT, ls=":"); b.text(9.3, B + 0.03, "M: z = β_sym", color=ROT, fontsize=10)
b.axhline(-B, color=BLAU, ls=":"); b.text(9.3, -B - 0.09, "Spiegelzweig", color=BLAU, fontsize=10)
b.text(5, 0.8, "Am Licht: (1 ± m)/(1 ± m) = 1, der HC ändert nichts mehr", fontsize=9, ha="center")
b.set_xlim(0, 12); b.set_ylim(-1.15, 1.15); b.set_xlabel("HC-Entscheidungen (H324/H345)"); b.set_ylabel("z (Geschwindigkeit)")
b.set_title("Zum Vergleich, Bestand: HC-Entscheidungen öffnen von R aus, Licht ist der Rand", fontsize=12)

c = fig.add_subplot(gs[1, 5:10])
for (name, mu, x0, col) in (("R  μ = 0", 0.0, 0, ROT), ("M  μ = β²", B**2, 2.9, ROT), ("P  μ = 1", 1.0, 7.0, GELB)):
    z = np.exp(1j * phi) + mu * np.exp(-1j * phi)
    c.plot(z.real + x0, z.imag, color=col, lw=3 if mu == 1 else 2)
    c.plot([x0 - (1 + mu), x0 + (1 + mu)], [0, 0], color="k", lw=1)
    c.plot([x0, x0], [-(1 - mu), 1 - mu], color="k", lw=1, ls="--")
    c.text(x0, -1.45, name, ha="center", fontsize=11)
c.text(7.0, 0.35, "a + b → 4m/b (ART-Arm)\na − b = 0 → 0 (Skalar-Arm)", ha="center", fontsize=10)
c.text(2.9, 1.3, "durchgezogen: große Halbachse a + b\ngestrichelt: kleine Halbachse a − b", ha="center", fontsize=10)
c.set_xlim(-1.4, 9.4); c.set_ylim(-1.7, 1.75); c.set_aspect("equal"); c.axis("off")
c.set_title("Schatten a·e^{iφ} + b·e^{−iφ}, b/a = μ = v² (H159, H344)", fontsize=12)
fig.suptitle("Zwei Sonden am Mittelpunkt: deine Abfolge (oben) und der Bestand (unten)", fontsize=14)
fig.tight_layout(); fig.savefig("zwei_sonden_bild_v3.png", dpi=140)
