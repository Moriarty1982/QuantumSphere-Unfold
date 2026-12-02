"""Geometrie der Sphaere selbst aendern, so dass die Enden der x^3-Lichtlinie bis auf epsilon aneinanderstossen (Erkundung, 02.12.2026).
Anders als naht_epsilon_bild.py (Schub = konforme Drehung der runden Sphaere, Linie faellt auf den Aequator) wird hier die Flaeche
verformt: (1) entlang der Achse durch die beiden Enden A, B (sie liegen auf der runden Sphaere genau gegenueber) um den Faktor K gestreckt,
(2) die gestreckte Achse zu einem Kreisbogen gebogen, bis die Spitzen A und B im umgebenden Raum nur noch epsilon auseinander liegen.
P (Mitte der Linie) liegt aussen am Ring. Die Linie laeuft dann von A ueber P fast ganz um den Ring zurueck zu B.
Rechnet: Spalt im Raum gegen Laenge der Linie auf der Flaeche; Winkel, unter dem die Linie in die Spitzen laeuft; Abstand der Enden auf der Flaeche.
Aufruf: python sphaere_gebogen_bild.py > sphaere_gebogen_out.txt"""
import os, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.optimize import brentq
OUT = os.path.dirname(os.path.abspath(__file__))
GELB, ROT, GRAU = "#e0a800", "#c0392b", "#666666"
c = 1 / np.sqrt(2)
a = np.array([0, c, c]); e1 = np.array([1.0, 0, 0]); e2 = np.cross(a, e1)   # Achse A-B, P-Richtung, dritte Richtung
def from_lat(phi, lat):
    return np.stack([np.cos(lat) * np.cos(phi), np.cos(lat) * np.sin(phi), np.sin(lat)], axis=-1)
t = np.linspace(-1, 1, 4001)
kurve = from_lat(np.radians(90) * t, np.radians(45) * t**3)          # Sicht von M wie frames_sphaeren_bild.py
print("Enden auf der runden Sphaere:", np.round(kurve[0], 6), np.round(kurve[-1], 6), "-> genau gegenueber (A = -B)")
print("Mitte der Linie:", np.round(kurve[2000], 6), "= P")

def verformt(p, K, alpha):
    """p: (...,3) Punkte der Einheitssphaere. Streckung K entlang a, dann Biegung der Achse auf Bogen mit Gesamtwinkel alpha."""
    s = p @ a; u = p @ e1; v = p @ e2
    sig = K * s
    if alpha < 1e-9:
        X, Y = sig, u
    else:
        rho = 2 * K / alpha; ph = sig / rho
        X = rho * np.sin(ph) + u * np.sin(ph)
        Y = rho * np.cos(ph) - rho + u * np.cos(ph)
    return X[..., None] * a + Y[..., None] * e1 + v[..., None] * e2

def spalt(K, alpha):
    q = verformt(kurve[[0, -1]], K, alpha); return np.linalg.norm(q[0] - q[1])
def laenge(q): return np.sum(np.linalg.norm(np.diff(q, axis=0), axis=1))

K = 4.0
print(f"\nStreckung K = {K} (Ringradius der Achse bei voller Biegung 2K/2pi = {2*K/(2*np.pi):.3f} > 1, keine Selbstdurchdringung)")
loes = {}
for eps in (0.5, 0.1, 0.05, 0.01):
    al = brentq(lambda x: spalt(K, x) - eps, 1e-6, 2 * np.pi - 1e-9); loes[eps] = al
    q = verformt(kurve, K, al)
    d0 = q[0] - q[1]; d1 = q[-1] - q[-2]
    win = np.degrees(np.arccos(np.clip(d0 @ d1 / np.linalg.norm(d0) / np.linalg.norm(d1), -1, 1)))
    print(f"  Spalt epsilon = {eps:5.2f}: Biegewinkel {np.degrees(al):8.3f} Grad; Laenge der Linie auf der Flaeche {laenge(q):7.4f};"
          f" Verhaeltnis Laenge/Spalt {laenge(q)/eps:9.1f}; Winkel der auslaufenden Richtungen {win:7.3f} Grad")
print("  Laenge der Linie auf der runden Sphaere:", round(laenge(kurve), 4), "; gestreckt, ungebogen:", round(laenge(verformt(kurve, K, 0)), 4))
print("  Die Laenge auf der Flaeche waechst mit der Streckung und mit der Biegung (P liegt aussen, dort dehnt die Biegung um den Faktor 1 + u/rho);")
print("  sie bleibt endlich, waehrend der Spalt im Raum beliebig klein gewaehlt werden kann: Spalt und Laenge sind zwei unabhaengige Zahlen.")
for K2 in (2.0, 4.0, 8.0):
    al = brentq(lambda x: spalt(K2, x) - 0.05, 1e-6, 2 * np.pi - 1e-9)
    print(f"  K = {K2}: Spalt 0,05 bei Biegewinkel {np.degrees(al):.3f} Grad; Laenge auf der Flaeche {laenge(verformt(kurve, K2, al)):.4f}"
          + ("  (Ringradius < 1: Innenseite durchdringt sich)" if 2 * K2 / al < 1 else ""))

fig = plt.figure(figsize=(22, 6.8))
stufen = [(1.0, 0.0, "1  runde Sphäre (Sicht von M)"), (K, 0.0, f"2  entlang A–B gestreckt (K = {K:g})"),
          (K, np.pi, "3  Achse halb gebogen"), (K, loes[0.05], "4  Ring: Spalt ε = 0,05 zwischen A und B")]
uu, vv = np.mgrid[0:2 * np.pi:48j, 0:np.pi:40j]
sph = np.stack([np.cos(uu) * np.sin(vv), np.sin(uu) * np.sin(vv), np.cos(vv)], axis=-1)
aeq = from_lat(np.linspace(0, 2 * np.pi, 400), np.zeros(400))
for i, (Ki, al, titel) in enumerate(stufen):
    ax = fig.add_subplot(1, 4, i + 1, projection="3d")
    S = verformt(sph, Ki, al)
    ax.plot_wireframe(S[..., 0], S[..., 1], S[..., 2], color="#d8d8d8", lw=0.3)
    E = verformt(aeq, Ki, al); ax.plot(E[:, 0], E[:, 1], E[:, 2], color=GELB, lw=2.5)
    Q = verformt(kurve, Ki, al); ax.plot(Q[:, 0], Q[:, 1], Q[:, 2], color=ROT, lw=3)
    for idx, lab in ((0, "A"), (-1, "B"), (2000, "P")):
        p = Q[idx]; ax.scatter(*p, s=55, color=GELB if lab == "P" else "k", edgecolor="k", depthshade=False)
        ax.text(*(p + 0.25 * (e1 if lab == "P" else np.array([0, 0, 1]))), lab, fontsize=12, weight="bold")
    m = np.max(np.abs(S)) * 1.02
    ax.set_xlim(-m, m); ax.set_ylim(-m, m); ax.set_zlim(-m, m); ax.set_box_aspect((1, 1, 1)); ax.set_axis_off()
    ax.view_init(elev=22, azim=20) if i < 2 else ax.view_init(elev=-25, azim=75)   # 3, 4: Blick fast senkrecht auf die Ringebene (Normale e2)
    ax.set_title(titel, fontsize=12)
    ax.text2D(0.5, 0.02, f"Spalt A–B im Raum: {spalt(Ki, al):.3f}", transform=ax.transAxes, ha="center", fontsize=10)
fig.suptitle("Geometrie geändert statt Schub: Sphäre entlang der Enden gestreckt und zum Ring gebogen — die x³-Lichtlinie (rot) läuft von A über P "
             "um den Ring nach B, A und B stehen sich mit Spalt ε gegenüber; Licht (gelb) bleibt ein geschlossener Kreis um den Schlauch", fontsize=12)
fig.tight_layout(rect=(0, 0, 1, 0.93))
fig.savefig(os.path.join(OUT, "sphaere_gebogen_bild.png"), dpi=120)
print("\nBild: sphaere_gebogen_bild.png")
