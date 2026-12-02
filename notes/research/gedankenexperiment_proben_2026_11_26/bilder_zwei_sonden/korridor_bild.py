"""Skizze (02.12.2026): Korridor um die Lichtachse verengen. Boost (konform, Moebius/Aberration) gegen HC-Stauchung (quasikonform, mu)."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
GELB, ROT, BLAU, GRAU = "#e0a800", "#c0392b", "#2c6fbb", "#999999"
B = 0.5494056
fig, ax = plt.subplots(1, 4, figsize=(21, 6))
lat = np.radians(np.arange(-75, 90, 15)); band = np.radians(15)
phi = np.linspace(0, 2 * np.pi, 400)

def kugel(a, breiten, stauch=1.0, titel="", band_lo=None, band_hi=None, farbe=ROT):
    a.plot(np.cos(phi), stauch * np.sin(phi), color="k", lw=1.2)
    for th in breiten:
        a.plot([-np.cos(th), np.cos(th)], [stauch * np.sin(th)] * 2, color=GRAU, lw=0.8)
    if band_lo is not None:
        x1, x2 = np.cos(band_lo), np.cos(band_hi)
        ys = np.linspace(stauch * np.sin(band_lo), stauch * np.sin(band_hi), 50)
        xs = np.sqrt(np.clip(1 - (ys / stauch)**2, 0, 1))
        a.fill_betweenx(ys, -xs, xs, color=farbe, alpha=0.25)
    a.plot([-1, 1], [0, 0], color=GELB, lw=3)
    a.set_xlim(-1.25, 1.25); a.set_ylim(-1.25, 1.25); a.set_aspect("equal"); a.axis("off"); a.set_title(titel, fontsize=12)

kugel(ax[0], lat, 1.0, "1  Ausgangslage (R, μ = 0)\nKorridor ±15° um die Lichtachse", -band, band)
# Boost: Aberration der Breite (Breite = 90 Grad - Polwinkel), Boost entlang Polachse
def ab(th, beta):
    c = np.sin(th)  # cos des Polwinkels
    return np.arcsin((c + beta) / (1 + beta * c))
kugel(ax[1], ab(lat, B), 1.0, f"2  Boost β = β_sym (konform)\nBand wandert zum Pol, wird unsymmetrisch", ab(-band, B), ab(band, B), BLAU)
lo, hi = np.degrees(ab(-band, B)), np.degrees(ab(band, B))
ax[1].text(0, -1.2, f"Band jetzt {lo:.1f}° … {hi:.1f}° (Breite {hi-lo:.1f}° statt 30°)", ha="center", fontsize=10)
for i, (mu, name) in enumerate(((B**2, "M: μ = β_sym², K = γ_L = 1,86"), (0.9, "μ = 0,9, K = 19 (Richtung Lichtpunkt)"))):
    s = (1 - mu) / (1 + mu)
    kugel(ax[2 + i], lat, s, f"{3+i}  HC-Stauchung (quasikonform)\n{name}", -band, band)
    ax[2 + i].text(0, -1.2, f"Polachse × {s:.3f}: Korridor symmetrisch auf {s:.2f} verengt", ha="center", fontsize=10)
fig.suptitle("Korridor um die Lichtachse verengen: Boost (konform) gegen HC (quasikonform, thm:hc-quasiconformal)", fontsize=14)
fig.tight_layout(rect=(0, 0, 1, 0.93)); fig.savefig("korridor_bild.png", dpi=140)
