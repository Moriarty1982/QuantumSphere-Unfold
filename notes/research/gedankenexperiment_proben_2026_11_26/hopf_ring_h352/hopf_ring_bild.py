"""Bild zu H352: Kopien der x^3-Lichtlinie auf dem Ring-Torus. Links Verdrehung -129,5 Grad (w = 0, Kopien unverschlungen),
rechts 230,5 Grad (w = 1, (1,1)-Kurven, paarweise einmal verschlungen = eine Schicht der Hopf-Faserung, topologisch).
Geometrie wie k579_test_h352.py. Aufruf: python hopf_ring_bild.py"""
import os, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
OUT = os.path.dirname(os.path.abspath(__file__))
c = 1 / np.sqrt(2); a = np.array([0, c, c]); e1 = np.array([1.0, 0, 0]); e2 = np.cross(a, e1)
K, gam, rn = 4.0, 0.30, 0.17
rho = 2 * K / (2 * np.pi - gam); phiB = K / rho
psiA = -np.arctan(3 / np.sqrt(2)); psiB = -psiA
def punkt(phi, r, psi):
    N = np.sin(phi)[..., None] * a + np.cos(phi)[..., None] * e1
    C = (rho * np.sin(phi))[..., None] * a + (rho * np.cos(phi) - rho)[..., None] * e1
    return C + r[..., None] * (np.cos(psi)[..., None] * N + np.sin(psi)[..., None] * e2)
t = np.linspace(-1, 1, 1601); lat = np.radians(45) * t**3; lon = np.radians(90) * t
kp = np.stack([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)], -1)
ks = kp @ a; kpsi = np.unwrap(np.arctan2(kp @ e2, kp @ e1)); kpsi[0], kpsi[-1] = psiA, psiB
def linie(tau, d):
    s = ks; r = np.sqrt(np.clip(1 - s**2, 0, None) + rn**2)
    P1 = punkt(K * s / rho, r, kpsi + tau * (s + 1) / 2 + d)
    fh = np.linspace(phiB, 2 * np.pi - phiB, 200)
    return np.concatenate([P1, punkt(fh, np.full_like(fh, rn), np.full_like(fh, psiB + tau + d))])
fig = plt.figure(figsize=(17, 8.2))
farben = plt.cm.viridis(np.linspace(0, 0.9, 6))
for j, (tau_deg, titel) in enumerate(((-np.degrees(2 * np.arctan(3 / np.sqrt(2))), "Verdrehung −129,5°: Windung 0, Kopien nicht verschlungen"),
                                      (360 - np.degrees(2 * np.arctan(3 / np.sqrt(2))), "Verdrehung 230,5°: (1,1)-Kurven, je zwei einmal verschlungen\n= eine Schicht der Hopf-Faserung (topologisch)"))):
    ax = fig.add_subplot(1, 2, j + 1, projection="3d"); tau = np.radians(tau_deg)
    S, P = np.meshgrid(np.linspace(-1, 1, 60), np.linspace(0, 2 * np.pi, 24))
    W = punkt(K * S / rho, np.sqrt(np.clip(1 - S**2, 0, None) + rn**2), P + tau * (S + 1) / 2)
    ax.plot_wireframe(W[..., 0], W[..., 1], W[..., 2], color="#dddddd", lw=0.3, rasterized=True)
    for k in range(6):
        L = linie(tau, 2 * np.pi * k / 6); ax.plot(*L.T, color="#c0392b" if k == 0 else farben[k], lw=3 if k == 0 else 1.8)
    z0 = -rho * e1; m = rho + 0.6
    ax.set_xlim(z0[0] - m, z0[0] + m); ax.set_ylim(z0[1] - m, z0[1] + m); ax.set_zlim(z0[2] - m, z0[2] + m)
    ax.view_init(elev=-25, azim=75); ax.set_box_aspect((1, 1, 1)); ax.set_axis_off(); ax.set_title(titel, fontsize=13)
fig.suptitle("H352: sechs um den Schlauch gedrehte Kopien der x³-Lichtlinie (rot = Original) auf dem Ring; jede läuft durch den Hals (Spalt ε)", fontsize=13)
fig.tight_layout(rect=(0, 0, 1, 0.94)); fig.savefig(os.path.join(OUT, "hopf_ring_bild.png"), dpi=110)
print("Bild: hopf_ring_bild.png")
