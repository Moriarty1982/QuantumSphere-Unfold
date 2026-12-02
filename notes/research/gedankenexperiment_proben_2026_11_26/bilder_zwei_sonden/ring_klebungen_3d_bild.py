"""Die vier Klebungen der Naht als 3D-Ring wie in sphaere_gebogen_bild.py (Erkundung, 02.12.2026).
Ring: Sphaere entlang A-B um K gestreckt, zum Kreis gebogen; die Spitzen sind durch einen schmalen Hals (Radius rn) verbunden.
Klebung als Verdrehung tau des Schlauchs zwischen A und B (Drehung um die Achse, wachsend von A nach B); durch den Hals laeuft die Linie
mit festem Drehwinkel. Glatt, wenn psi_B + tau = psi_A (tau = -129,5 Grad). Spiegelklebung: in der Mitte des Halses psi -> -psi
(in 3D nicht ohne Selbstdurchdringung einzubetten; als Sprung an der Spiegelstelle gezeichnet, beide Enden des Sprungs sind derselbe Punkt).
Aufruf: python ring_klebungen_3d_bild.py            (Arbeitsbild mit Ueberschrift, PNG)
        python ring_klebungen_3d_bild.py --paper    (Paperfassungen ohne Ueberschrift: ring_klebungen_3d_{de,en}.pdf, Gitter mit 300 dpi gerastert)"""
import sys
import os, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
OUT = os.path.dirname(os.path.abspath(__file__))
GELB, ROT, BLAU, GRUEN = "#e0a800", "#c0392b", "#1f5fa8", "#2e8b57"
c = 1 / np.sqrt(2); a = np.array([0, c, c]); e1 = np.array([1.0, 0, 0]); e2 = np.cross(a, e1)
K, gam, rn = 4.0, 0.30, 0.17
rho = 2 * K / (2 * np.pi - gam); phiB = K / rho              # B bei phi = +phiB, A bei phi = -phiB (= 2 pi - phiB)
psiA = -np.degrees(np.arctan(3 / np.sqrt(2))); psiB = -psiA
def punkt(phi, r, psi):
    N = np.sin(phi)[..., None] * a + np.cos(phi)[..., None] * e1
    C = (rho * np.sin(phi))[..., None] * a + (rho * np.cos(phi) - rho)[..., None] * e1
    return C + r[..., None] * (np.cos(psi)[..., None] * N + np.sin(psi)[..., None] * e2)
def wurst(s, psi, tau):
    return punkt(K * s / rho, np.sqrt(np.clip(1 - s**2, 0, None) + rn**2), psi + np.radians(tau) * (s + 1) / 2)
t = np.linspace(-1, 1, 3001)
lat = np.radians(45) * t**3; lon = np.radians(90) * t
kp = np.stack([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)], -1)
ks, kpsi = kp @ a, np.arctan2(kp @ e2, kp @ e1)
TXT = {"de": dict(t=["(a) direkt", "(b) J: Drehung um 180°", "(c) Drehung um 129,5° (Torus)", "(d) Spiegelung (Klein'sche Flasche)"],
                  knick="Knick", glatt="glatt", spiegel="  (gestrichelt: Spiegelstelle;\nEnden der punktierten Linie = derselbe Punkt)", nah="Nahaufnahme Hals (blau = Knick)"),
       "en": dict(t=["(a) direct", "(b) J: rotation by 180°", "(c) rotation by 129.5° (torus)", "(d) reflection (Klein bottle)"],
                  knick="kink", glatt="smooth", spiegel="  (dashed: mirror circle;\nends of the dotted line = same point)", nah="close-up of the neck (blue = kink)")}
def zeichne(sprache, paper):
  T = TXT[sprache]
  faelle = [(T["t"][0], 0.0, "id"), (T["t"][1], 180.0, "id"), (T["t"][2], psiA - psiB, "id"), (T["t"][3], 0.0, "spiegel")]
  fig = plt.figure(figsize=(22, 11.5) if not paper else (16, 8.6))
  for i, (titel, tau, art) in enumerate(faelle):
      for zeile in (0, 1):
          ax = fig.add_subplot(2, 4, 1 + i + 4 * zeile, projection="3d")
          S, P = np.meshgrid(np.linspace(-1, 1, 70), np.linspace(0, 2 * np.pi, 28))
          W = wurst(S, P, tau); ax.plot_wireframe(W[..., 0], W[..., 1], W[..., 2], color="#d6d6d6", lw=0.3, rasterized=True)
          F, P2 = np.meshgrid(np.linspace(phiB, 2 * np.pi - phiB, 6), np.linspace(0, 2 * np.pi, 28))
          H = punkt(F, np.full_like(F, rn), P2); ax.plot_wireframe(H[..., 0], H[..., 1], H[..., 2], color="#bbbbbb", lw=0.4, rasterized=True)
          # Licht (Aequator der runden Sphaere)
          q = np.linspace(0, 2 * np.pi, 400); eq = np.stack([np.cos(q), np.sin(q), 0 * q], -1)
          E = wurst(eq @ a, np.arctan2(eq @ e2, eq @ e1), tau); ax.plot(*E.T, color=GELB, lw=2)
          L = wurst(ks, kpsi, tau); ax.plot(*L.T, color=ROT, lw=3)
          # Hals: Linie verlaesst B unter psiB + tau, laeuft mit festem Winkel zur Mitte bzw. bis A
          psi_aus = np.radians(psiB + tau)
          f1 = np.linspace(phiB, np.pi, 60); f2 = np.linspace(np.pi, 2 * np.pi - phiB, 60)
          ax.plot(*punkt(f1, np.full_like(f1, rn), np.full_like(f1, psi_aus)).T, color=ROT, lw=3)
          if art == "spiegel":
              psi_w = -psi_aus
              p1 = punkt(np.array(np.pi), np.array(rn), np.array(psi_aus)); p2 = punkt(np.array(np.pi), np.array(rn), np.array(psi_w))
              ax.plot(*np.stack([p1, p2]).T, color="k", lw=1.2, ls=":")
              mr = np.linspace(0, 2 * np.pi, 60); M = punkt(np.full_like(mr, np.pi), np.full_like(mr, rn), mr); ax.plot(*M.T, color="k", lw=1.2, ls="--")
          else:
              psi_w = psi_aus
          ax.plot(*punkt(f2, np.full_like(f2, rn), np.full_like(f2, psi_w)).T, color=ROT, lw=3)
          # Ankunft bei A: Linie verlangt psiA; Fehlbetrag als blauer Bogen um den Hals
          d = (np.degrees(psi_w) - psiA + 180) % 360 - 180
          if abs(d) > 0.01:
              bo = np.radians(psiA + np.linspace(0, d, 60))
              ax.plot(*punkt(np.full_like(bo, 2 * np.pi - phiB), np.full_like(bo, rn), bo).T, color=BLAU, lw=4)
          for s0, lab in ((-1, "A"), (1, "B")):
              p = wurst(np.array(s0), np.array(0.0), tau) * 0 + punkt(np.array(K * s0 / rho), np.array(0.0), np.array(0.0))
              ax.text(*(p + 0.12 * np.array([0, 0, 1]) + (0.1 * e2)), lab, fontsize=12, weight="bold")
          if zeile == 0:
              z0 = -rho * e1; m = rho + 0.75; ax.set_xlim(z0[0] - m, z0[0] + m); ax.set_ylim(z0[1] - m, z0[1] + m); ax.set_zlim(z0[2] - m, z0[2] + m)
              ax.set_title(titel, fontsize=13, pad=28)
              txt = (f"{T['knick']} {abs(d):.1f}°".replace(".", "," if sprache == "de" else ".")) if abs(d) > 0.01 else T["glatt"]
              ax.text2D(0.5, 0.97, txt + (T["spiegel"] if art == "spiegel" else ""),
                        transform=ax.transAxes, ha="center", fontsize=10.5, color=BLAU if abs(d) > 0.01 else GRUEN, weight="bold")
              ax.view_init(elev=-25, azim=75)
          else:
              z = -2 * rho * e1; w = 0.7
              ax.set_xlim(z[0] - w, z[0] + w); ax.set_ylim(z[1] - w, z[1] + w); ax.set_zlim(z[2] - w, z[2] + w)
              ax.set_title(T["nah"], fontsize=11)
              ax.view_init(elev=35, azim=40)
          ax.set_box_aspect((1, 1, 1)); ax.set_axis_off()
  if paper:
    fig.tight_layout()
    for ext in ("pdf",):
      fig.savefig(os.path.join(OUT, f"ring_klebungen_3d_{sprache}.{ext}"), dpi=300)
    print(f"Paperfassung: ring_klebungen_3d_{sprache}.pdf")
  else:
    fig.suptitle("Die vier Klebungen der Naht am Ring: oben ganzer Ring, unten der Hals zwischen B und A. Die rote Lichtlinie läuft durch den Hals mit festem Drehwinkel; "
                 "blau = Fehlbetrag zur Richtung, die A verlangt (Knick).\nDrehung um 129,5° und Spiegelung schließen glatt. Die Ecke am Übergang Wurst → Hals kommt nur vom gezeichneten Hals, nicht von der Klebung", fontsize=12.5)
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(os.path.join(OUT, "ring_klebungen_3d_bild.png"), dpi=110)
    print("Bild: ring_klebungen_3d_bild.png")
  plt.close(fig)

if "--paper" in sys.argv:
  for sp in ("de", "en"): zeichne(sp, True)
else:
  zeichne("de", False)
