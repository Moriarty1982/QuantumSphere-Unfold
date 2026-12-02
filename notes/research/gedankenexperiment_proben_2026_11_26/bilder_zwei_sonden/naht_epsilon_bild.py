"""Sphaere so transformieren, dass die Endpunkte der x^3-Lichtlinie bis auf epsilon aneinanderstossen (Erkundung, 02.12.2026).
Ausgang: M-Sicht wie in frames_sphaeren_bild.py (Enden bei Laenge +-90 Grad, Breite +-45 Grad; Mitte auf P, w = 1).
Transformation: Schub f_b(w) = (w - b)/(1 - b w) mit festen Punkten P (w = 1) und Gegenpunkt -P (w = -1). Der Aequator (Licht)
bleibt fest, die Abbildung ist konform (Winkel bleiben). Fuer b -> 1 laufen beide Enden zu -P; die Linie wird eine Schleife P -> -P -> P.
Rechnet: Sehnenabstand der Enden als Funktion der Rapiditaet eta = artanh b, noetiges eta fuer epsilon, Winkel der Enden am Stosspunkt.
Aufruf: python naht_epsilon_bild.py"""
import os, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.optimize import brentq
OUT = os.path.dirname(os.path.abspath(__file__))
GELB, ROT, GRUEN, GRAU = "#e0a800", "#c0392b", "#2e8b57", "#666666"
def f(b, w): return (w - b) / (1 - b * w)
def xyz(w):
    th = 2 * np.arctan(np.abs(w)); ph = np.angle(w)
    return np.array([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)])
def from_lat(phi, lat): return np.tan((np.pi / 2 - lat) / 2) * np.exp(1j * phi)
t = np.linspace(-1, 1, 2001)
curve = from_lat(np.radians(90) * t, np.radians(45) * t**3)
ends = curve[[0, -1]]
def gap(eta):
    b = np.tanh(eta); p = xyz(f(b, ends)); return np.linalg.norm(p[:, 0] - p[:, 1])
print("Sehnenabstand der Enden (Einheitssphaere):")
for eta in (0, 0.5, 1, 2, 3, 4, 5):
    print(f"  eta = {eta:3.1f} (b = {np.tanh(eta):.6f}): {gap(eta):.6e}")
sol = {}
for eps in (0.1, 0.05, 0.01):
    sol[eps] = brentq(lambda e: gap(e) - eps, 0, 20)
    print(f"  Abstand epsilon = {eps}: eta = {sol[eps]:.4f}, b = {np.tanh(sol[eps]):.6f}")
etas = np.linspace(3, 8, 6); gs = [gap(e) for e in etas]
slope = np.polyfit(etas, np.log(gs), 1)[0]
print(f"  Verhalten fuer grosses eta: Abstand ~ e^({slope:.4f} eta)  (Schub um eta wirkt am Gegenpunkt mit e^(-2 eta))")
# Richtungen am Stosspunkt: Tangente der Linie an beiden Enden, in der Tangentialebene bei -P
def end_dirs(eta):
    b = np.tanh(eta); P = xyz(f(b, curve))
    d0 = P[:, 0] - P[:, 1]; d1 = P[:, -1] - P[:, -2]   # Richtung, in der die Linie in die Enden hineinlaeuft (auswaerts)
    d0 /= np.linalg.norm(d0); d1 /= np.linalg.norm(d1)
    return np.degrees(np.arccos(np.clip(np.dot(d0, d1), -1, 1)))
for eps, e in sol.items():
    print(f"  epsilon = {eps}: Winkel zwischen den auslaufenden Richtungen der Enden = {end_dirs(e):.3f} Grad (180 = laufen genau gegeneinander, glatt)")
fig = plt.figure(figsize=(22, 6.4))
stufen = [(0.0, "1  Ausgang (Sicht von M)"), (1.0, "2  Schub η = 1"), (2.0, "3  Schub η = 2"), (sol[0.05], f"4  Abstand ε = 0,05 (η = {sol[0.05]:.2f})")]
for i, (eta, title) in enumerate(stufen):
    ax = fig.add_subplot(1, 4, i + 1, projection="3d"); b = np.tanh(eta)
    u, v = np.mgrid[0:2 * np.pi:36j, 0:np.pi:18j]
    ax.plot_wireframe(np.cos(u) * np.sin(v), np.sin(u) * np.sin(v), np.cos(v), color="#dddddd", lw=0.35)
    eq = np.exp(1j * np.linspace(0, 2 * np.pi, 300)); ax.plot(*xyz(eq), color=GELB, lw=3)  # Aequator ist unter f_b invariant
    ax.plot(*xyz(f(b, curve)), color=ROT, lw=3)
    for w, lab, c in ((1 + 0j, "P", GELB), (-1 + 0j, "−P", GRAU)):
        p = xyz(np.array([f(b, w)])); ax.scatter(*p, s=70, color=c, edgecolor="k", depthshade=False); ax.text(*(p[:, 0] * 1.18), lab, fontsize=12, weight="bold", color=c if lab == "P" else "k")
    pe = xyz(f(b, ends)); ax.scatter(*pe, s=50, color="k", depthshade=False)
    ax.text2D(0.5, 0.02, f"Abstand der Enden: {gap(eta):.3f}", transform=ax.transAxes, ha="center", fontsize=10)
    ax.view_init(elev=14, azim=150); ax.set_xlim(-1, 1); ax.set_ylim(-1, 1); ax.set_zlim(-1, 1); ax.set_box_aspect((1, 1, 1)); ax.set_axis_off()
    ax.set_title(title, fontsize=12)
fig.suptitle("Schub zum Gegenpunkt von P: die Enden der x³-Lichtlinie stoßen bei −P zusammen, das Licht (gelb) bleibt der Äquator — "
             "Abstand ≈ e^(−2η); die Linie wird eine Schleife P → −P → P und fällt dabei auf den Lichtkreis", fontsize=12)
fig.tight_layout(rect=(0, 0, 1, 0.93))
fig.savefig(os.path.join(OUT, "naht_epsilon_bild.png"), dpi=120)
# Zusatz: warum die Linie beim Zusammenstossen auf das Licht faellt
print("\nGroesste Breite der Linie nach dem Schub (Grad), eta = 0, 1, 2, 3, 4:")
tt = np.linspace(-1, 1, 4001)
for name, yy in (("x^3 (Tangente bei P waagerecht)", tt**3), ("gerade 45-Grad-Sehne", tt)):
    cc = from_lat(np.radians(90) * tt, np.radians(45) * yy)
    print(f"  {name:32s}: {[round(float(np.max(np.abs(90 - np.degrees(2 * np.arctan(np.abs(f(np.tanh(e), cc))))))), 3) for e in (0, 1, 2, 3, 4)]}")
print("  -> Der Schub vergroessert die Umgebung von P auf die ganze Sphaere. Die x^3-Linie liegt bei P waagerecht auf dem Licht (Tangente")
print("     und Kruemmung null), deshalb faellt sie beim Zusammenstossen auf den Lichtkreis (Breite ~ e^(-2 eta)); die gerade Sehne behaelt 26,6 Grad.")
