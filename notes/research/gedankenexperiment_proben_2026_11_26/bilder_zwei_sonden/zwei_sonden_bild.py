"""Skizze zu Marcs Versuchsaufbau (02.12.2026): Zeit waagerecht, E/B-Dominanz senkrecht, Licht auf der Nullachse.
A: Marcs Fassung (Start am Lichtpunkt, Linie wird aufgezogen); B: Bestand (HC startet bei R, z -> (z +- m)/(1 +- m z), Licht = Rand);
C: Schatten z = a e^{i phi} + b e^{-i phi} je Frame mit grosser/kleiner Halbachse (H159, H344)."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
B = 0.5494056
GELB, ROT, BLAU, GRAU = "#e0a800", "#c0392b", "#2c6fbb", "#666666"
fig, ax = plt.subplots(1, 3, figsize=(17, 5.8))

# A: Marcs Fassung
a = ax[0]
a.axhspan(0, 1.1, color=ROT, alpha=0.07); a.axhspan(-1.1, 0, color=BLAU, alpha=0.07)
a.axhline(0, color=GELB, lw=4, label="Licht (E² = B²)")
a.text(-2.9, 0.75, "elektrisch dominant\n(R, M)", color=ROT, fontsize=10)
a.text(-2.9, -0.95, "magnetisch dominant\n(T)", color=BLAU, fontsize=10)
a.plot(0, 0, "o", ms=12, color="k"); a.text(0.12, 0.08, "Start: Photon, t = 0", fontsize=10)
for s in (1, -1):
    a.annotate("", xy=(0, 0.75 * s), xytext=(0, 0.05 * s), arrowprops=dict(arrowstyle="->", lw=2, color=ROT if s > 0 else BLAU))
t = np.linspace(-3, 3, 200)
a.plot(t, 0.6 * (1 - np.exp(-np.abs(t))) , color=ROT, ls="--"); a.plot(t, -0.6 * (1 - np.exp(-np.abs(t))), color=BLAU, ls="--")
a.text(0.15, 0.45, "HC zieht die\nLinie auf?", fontsize=10)
a.set_xlim(-3, 3); a.set_ylim(-1.1, 1.1); a.set_xlabel("Zeit t  (−∞ … 0 … +∞)"); a.set_ylabel("E/B-Dominanz  ~ E² − B²  ~ a − b")
a.set_title("A  Deine Fassung: Start auf der Lichtlinie", fontsize=12); a.legend(loc="lower right", fontsize=9)

# B: Bestand
b = ax[1]
b.axhline(1, color=GELB, lw=4); b.axhline(-1, color=GELB, lw=4)
b.text(0.1, 1.04, "Lichtpunkt z = +1", fontsize=10); b.text(0.1, -1.1, "Lichtpunkt z = −1", fontsize=10)
rng = np.random.default_rng(3); m = 0.35
for k in range(14):
    z = [0.0]
    for n in range(12):
        zz = z[-1]; s = 1 if rng.random() < (1 + m * zz) / 2 else -1
        z.append((zz + s * m) / (1 + s * m * zz))
    b.plot(range(len(z)), z, color=GRAU, lw=1, alpha=0.7)
b.plot(0, 0, "o", ms=12, color="k"); b.text(0.3, 0.06, "Start R: z = 0\n(stehendes Feld, keine Zeit)", fontsize=10)
b.axhline(np.tanh(np.arctanh(B)), color=ROT, ls=":"); b.text(8.5, B + 0.03, "M: z = β_sym", color=ROT, fontsize=10)
b.axhline(-B, color=BLAU, ls=":"); b.text(8.5, -B - 0.09, "Spiegelzweig", color=BLAU, fontsize=10)
b.text(4.5, 0.82, "Am Licht: (1 ± m)/(1 ± m) = 1\nHC ändert nichts mehr", fontsize=9, ha="center")
b.set_xlim(0, 12); b.set_ylim(-1.15, 1.15); b.set_xlabel("HC-Schritte (Entscheidungen, H324/H345)"); b.set_ylabel("z (Geschwindigkeit)")
b.set_title("B  Bestand: HC öffnet von R aus, Licht ist der Rand", fontsize=12)

# C: Schatten
c = ax[2]; phi = np.linspace(0, 2 * np.pi, 300)
for (name, mu, x0, col) in (("R  μ = 0", 0.0, 0, ROT), ("M  μ = β²", B**2, 2.9, ROT), ("P  μ = 1", 1.0, 7.0, GELB)):
    z = np.exp(1j * phi) + mu * np.exp(-1j * phi)
    c.plot(z.real + x0, z.imag, color=col, lw=3 if mu == 1 else 2)
    c.plot([x0 - (1 + mu), x0 + (1 + mu)], [0, 0], color="k", lw=1)
    c.plot([x0, x0], [-(1 - mu), 1 - mu], color="k", lw=1, ls="--")
    c.text(x0, -1.45, name, ha="center", fontsize=10)
c.text(7.0, 0.3, "a + b → 4m/b (ART)\na − b = 0 → 0 (Skalar)", ha="center", fontsize=9)
c.text(2.9, 1.3, "groß: a + b (ART-Arm)\nklein: a − b (Skalar-Arm)", ha="center", fontsize=9)
c.set_xlim(-1.4, 9.4); c.set_ylim(-1.7, 1.7); c.set_aspect("equal"); c.axis("off")
c.set_title("C  Schatten a·e^{iφ} + b·e^{−iφ}, b/a = μ = v²", fontsize=12)
fig.suptitle("Zwei Sonden am Mittelpunkt: deine Skizze gegen den Bestand (H159, H324, H344, H345)", fontsize=13)
fig.tight_layout(); fig.savefig("zwei_sonden_bild.png", dpi=150)
