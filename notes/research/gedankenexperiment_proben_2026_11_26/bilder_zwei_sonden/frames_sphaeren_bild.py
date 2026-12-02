"""Die gebogene Lichtlinie (x^3-Bahn, H346/H349) auf der Sphaere aus Sicht der Frames R, M, T und P (schematisch).
Annahme (Autor 02.12.2026): Das Bild der x^3-Linie ist die Sicht des Materie-Frames M.
Sphaere: stereographische Koordinate w = tan(theta/2) e^{i phi}; Hoehenlinie r70/H285 = Meridian phi = 0.
Frame-Wechsel = Schub als Moebius-Abbildung f_b(w) = (w - b)/(1 - b w) (H285); f_b laesst den Aequator |w| = 1 (Licht) fest
und die Punkte w = +-1 (Lichtpunkt P und Gegenpunkt) - Licht ist in jedem Frame Licht (H319).
Lage in der Sicht von M: M am Nordpol (w = 0), P bei w = 1, R bei w = -beta, T bei w = inf (Suedpol).
Die x^3-Linie in M-Sicht: Laenge phi = 90 Grad * t, Breite 45 Grad * t^3, t in [-1, 1]; ihre Mitte liegt auf P.
Andere Frames: R-Sicht w_R = f_{-beta}(w_M) (R nach oben); T-Sicht = M-Sicht nach J (w -> -1/w, Drehung um 180 Grad, M <-> T);
P-Sicht: Grenzfall b -> 1 (alles ausser P drueckt sich in den Gegenpunkt).
Aufruf: python frames_sphaeren_bild.py  (schreibt frames_sphaeren_bild.png und je Frame frames_sphaere_<X>.png)"""
import os, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
OUT = os.path.dirname(os.path.abspath(__file__))
GELB, ROT, BLAU, GRAU, GRUEN, LILA = "#e0a800", "#c0392b", "#2c6fbb", "#666666", "#2e8b57", "#7d3c98"
B = 0.5494056
def f(b, w):
    w = np.asarray(w, dtype=complex)
    with np.errstate(all="ignore"):
        r = (w - b) / (1 - b * w)
    return r
def to_xyz(w):
    w = np.asarray(w, dtype=complex)
    with np.errstate(all="ignore"):
        th = 2 * np.arctan(np.abs(w)); ph = np.angle(w)
    th = np.where(np.isinf(np.abs(w)), np.pi, th)
    return np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)
def from_lat(phi, lat):
    th = np.pi / 2 - lat
    return np.tan(th / 2) * np.exp(1j * phi)
t = np.linspace(-1, 1, 400)
curve_M = from_lat(np.radians(90) * t, np.radians(45) * t**3)
chord_M = from_lat(np.radians(90) * t, np.radians(45) * t)
equator = np.exp(1j * np.linspace(0, 2 * np.pi, 400))
frames_M = {"R": -B + 0j, "M": 0j, "P": 1 + 0j, "T": np.inf + 0j}
COL = {"R": BLAU, "M": ROT, "P": GELB, "T": LILA}
def Jt(w):
    w = np.asarray(w, dtype=complex)
    with np.errstate(all="ignore"):
        r = -1 / w
    r = np.where(np.isinf(np.abs(w)), 0, r)
    return np.where(np.abs(w) == 0, np.inf + 0j, r)
def view(name):
    """Abbildung M-Sicht -> Sicht des Frames name, plus Flip (Suedpol nach oben) fuer T."""
    if name == "M":
        return (lambda w: w), False
    if name == "R":
        return (lambda w: f(-B, w)), False
    if name == "T":
        return Jt, False      # J: t -> -1/t, Drehung der Sphaere um 180 Grad (M <-> T, P -> Gegenpunkt)
    if name == "P":
        return (lambda w: f(0.9, f(-B, w)) if True else w), False   # Grenzfall: starker Schub in Richtung P
TEXT = {"R": "Sicht von R (Ruheframe, reines E):\nM 57,57° unter dem Pol, Linie zu P hin gedrückt",
        "M": "Sicht von M (Materie-Frame): das gezeichnete Bild.\nT genau gegenüber, die Linie kreuzt das Licht bei P",
        "T": "Sicht von T (Dual-Frame) = Sicht von M nach J (t ↦ −1/t):\nSphäre um 180° gedreht, E ↔ B, P auf der Gegenseite",
        "P": "Sicht von P (Lichtpunkt), Grenzfall:\nalles außer P rückt in den Gegenpunkt"}
def draw(ax, name):
    g, flip = view(name)
    s = -1 if flip else 1
    u, v = np.mgrid[0:2 * np.pi:36j, 0:np.pi:18j]
    ax.plot_wireframe(np.cos(u) * np.sin(v), np.sin(u) * np.sin(v), np.cos(v), color="#dddddd", lw=0.35)
    x, y, z = to_xyz(g(equator)); ax.plot(x, y, s * z, color=GELB, lw=3)
    x, y, z = to_xyz(g(chord_M)); ax.plot(x, y, s * z, color=GELB, lw=1.4, ls="--")
    x, y, z = to_xyz(g(curve_M)); ax.plot(x, y, s * z, color=BLAU if name == "T" else ROT, lw=3)
    for k, w in frames_M.items():
        x, y, z = to_xyz(g(np.array([w])))
        ax.scatter(x, y, s * z, s=80, color=COL[k], edgecolor="k", zorder=6, depthshade=False)
        ax.text(x[0] * 1.15, y[0] * 1.15, s * z[0] * 1.15 + 0.05, k, color=COL[k], fontsize=13, weight="bold")
    ax.text(0, 0, 1.45, "Beobachter oben", ha="center", fontsize=9, color=GRAU)
    ax.view_init(elev=16, azim=-35); ax.set_xlim(-1, 1); ax.set_ylim(-1, 1); ax.set_zlim(-1, 1)
    ax.set_box_aspect((1, 1, 1)); ax.set_axis_off()
    ax.set_title(TEXT[name], fontsize=11)
order = ["R", "M", "T", "P"]
fig = plt.figure(figsize=(22, 6.2))
for i, n in enumerate(order):
    draw(fig.add_subplot(1, 4, i + 1, projection="3d"), n)
fig.suptitle("Die gebogene Lichtlinie (x³) auf der Sphäre aus Sicht der Frames — gelb: Licht (bleibt in jedem Frame der Äquator), "
             "rot/blau: x³-Linie, gestrichelt: 45°-Sehne (schematisch, Schub als Möbius-Abbildung nach H285)", fontsize=12)
fig.tight_layout(rect=(0, 0, 1, 0.93))
fig.savefig(os.path.join(OUT, "frames_sphaeren_bild.png"), dpi=120)
for n in order:
    f1 = plt.figure(figsize=(6.5, 6.5)); draw(f1.add_subplot(1, 1, 1, projection="3d"), n)
    f1.tight_layout(); f1.savefig(os.path.join(OUT, f"frames_sphaere_{n}.png"), dpi=120); plt.close(f1)
# Kontrollen
for b in (B, -B, 0.9):
    assert np.allclose(np.abs(f(b, equator)), 1), "Licht bleibt Licht"
print("Kontrolle: Aequator unter allen Schueben fest; R in M-Sicht bei", f(B, 0), "-> M-Sicht von R:", f(-B, 0))
