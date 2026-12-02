"""k579 (Test H352): x^3-Lichtlinie auf dem Ring-Torus als Hopf-Faser; ist ihr Loch die Hopf-Luecke?
Vorab: Vorab_H352_Hopf_Ring.md (Commit 8f7982a).
Geometrie wie ../bilder_zwei_sonden/ring_klebungen_3d_bild.py (K = 4, Halsbreite 0,30 rad, Halsradius 0,17): Sphaere entlang A-B gestreckt, zum Ring
gebogen, Spitzen durch einen Hals verbunden; Klebung = Verdrehung tau des Schlauchs (wachsend von A nach B); durch den Hals laeuft die Linie mit festem
Drehwinkel psi. Kopien = dieselbe Linie um Delta um den Schlauch gedreht.
Teil A (K-a): Windungszahl, Knick am Hals, Gauss-Verschlingung zweier Kopien, Abweichung von einer exakten Hopf-Faser (psi linear im Ringwinkel).
Teil B (K-b): Liste C der festen Zahlen der Konstruktion gegen Liste Z (Hopf-Luecke), Treffer < 1e-3 relativ, Zufallskontrolle.
Aufruf: python k579_test_h352.py > k579_out.txt"""
import numpy as np

c = 1 / np.sqrt(2); a = np.array([0, c, c]); e1 = np.array([1.0, 0, 0]); e2 = np.cross(a, e1)
K, gam, rn = 4.0, 0.30, 0.17
rho = 2 * K / (2 * np.pi - gam); phiB = K / rho
psiA_ex = -np.degrees(np.arctan(3 / np.sqrt(2)))
def punkt(phi, r, psi):
    N = np.sin(phi)[..., None] * a + np.cos(phi)[..., None] * e1
    C = (rho * np.sin(phi))[..., None] * a + (rho * np.cos(phi) - rho)[..., None] * e1
    return C + r[..., None] * (np.cos(psi)[..., None] * N + np.sin(psi)[..., None] * e2)
t = np.linspace(-1, 1, 1601)
lat = np.radians(45) * t**3; lon = np.radians(90) * t
kp = np.stack([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)], -1)
ks = kp @ a; kpsi = np.unwrap(np.arctan2(kp @ e2, kp @ e1))
print("== Teil A (K-a) ==")
print(f"psi an A (numerisch, Kurvenende) = {np.degrees(kpsi[1]):.4f} Grad; exakt -arctan(3/sqrt2) = {psiA_ex:.6f} Grad")
print(f"psi an B = {np.degrees(kpsi[-2]):.4f} Grad; Drehung der Linie um den Schlauch von A nach B = {np.degrees(kpsi[-2]-kpsi[1]):.4f} Grad (exakt {-2*psiA_ex:.6f})")
print(f"s monoton von A nach B (Linie ist Graph ueber dem Ringwinkel): {bool(np.all(np.diff(ks) > 0))}")
psiA, psiB = np.radians(psiA_ex), -np.radians(psiA_ex)

def ringlinie(tau_deg, delta=0.0):
    tau = np.radians(tau_deg)
    s = ks; phi = K * s / rho
    psi = np.where(np.abs(s) < 1, kpsi, 0) + tau * (s + 1) / 2
    psi[0] = psiA; psi[-1] = psiB + tau
    r = np.sqrt(np.clip(1 - s**2, 0, None) + rn**2)
    P1 = punkt(phi, r, psi + delta)
    fh = np.linspace(phiB, 2 * np.pi - phiB, 400)[1:]
    psi_h = psiB + tau
    P2 = punkt(fh, np.full_like(fh, rn), np.full_like(fh, psi_h + delta))
    # Schluss bei A: Drehwinkel muss auf psiA + 360 w kommen; w = naechste ganze Zahl; Rest = Knick (als Bogen um den Hals)
    w = np.round((psi_h - psiA) / (2 * np.pi)); rest = psi_h - (psiA + 2 * np.pi * w)
    nb = max(2, int(abs(np.degrees(rest)) * 2))
    bo = np.linspace(psi_h, psiA + 2 * np.pi * w, nb)[1:-1]
    P3 = punkt(np.full_like(bo, 2 * np.pi - phiB), np.full_like(bo, rn), bo + delta)
    psi_ges = np.concatenate([psi, np.full(len(fh), psi_h), bo])
    phi_ges = np.concatenate([phi, fh, np.full(len(bo), 2 * np.pi - phiB)])
    return np.concatenate([P1, P2, P3]), int(w), np.degrees(rest), phi_ges, psi_ges

def gauss_link(X, Y):
    X2 = np.roll(X, -1, 0); Y2 = np.roll(Y, -1, 0)
    mx = (X + X2) / 2; my = (Y + Y2) / 2; dx = X2 - X; dy = Y2 - Y
    tot = 0.0
    for i in range(0, len(mx), 400):
        r = mx[i:i + 400, None, :] - my[None, :, :]
        cr = np.cross(dx[i:i + 400, None, :], dy[None, :, :])
        tot += np.sum(np.einsum("ijk,ijk->ij", cr, r) / np.linalg.norm(r, axis=2)**3)
    return tot / (4 * np.pi)

for tau in (-2 * np.degrees(np.arctan(3 / np.sqrt(2))), 360 - 2 * np.degrees(np.arctan(3 / np.sqrt(2))), -360 - 2 * np.degrees(np.arctan(3 / np.sqrt(2))), 180.0):
    L0, w, rest, phg, psg = ringlinie(tau)
    zeile = f"tau = {tau:9.3f} Grad: Windung w = {w:+d}, Knick am Hals {abs(rest):7.3f} Grad"
    for dl in (90.0, 180.0):
        L1, *_ = ringlinie(tau, np.radians(dl))
        zeile += f"; Verschlingung (Versatz {dl:.0f}) = {gauss_link(L0, L1):+.4f}"
    # Abweichung von exakter Hopf-Faser: psi gegen linear im Ringwinkel (ueber die ganze Runde)
    ph_u = np.unwrap(phg); lin = psg[0] + (psg[-1] - psg[0]) * (ph_u - ph_u[0]) / (ph_u[-1] - ph_u[0])
    zeile += f"; max |psi - linear| = {np.degrees(np.max(np.abs(psg - lin))):.2f} Grad"
    print(zeile)
print("Kontrolle Gauss-Integral an zwei Hopf-Fasern (exakte (1,1)-Kurven auf einem Standardtorus R = 2, r = 1):")
u = np.linspace(0, 2 * np.pi, 1200, endpoint=False)
def torus_kurve(p, q, d): return np.stack([(2 + np.cos(q * u + d)) * np.cos(p * u), (2 + np.cos(q * u + d)) * np.sin(p * u), np.sin(q * u + d)], -1)
for (p, q) in ((1, 1), (1, -1), (1, 0), (1, 2)):
    print(f"  ({p},{q}): Verschlingung zweier Kopien = {gauss_link(torus_kurve(p, q, 0), torus_kurve(p, q, np.pi)):+.4f} (erwartet p*q = {p*q})")
print("Klein'sche Flasche (Spiegelklebung): nicht orientierbar, nicht in S^3 einbettbar (Satz: geschlossene Flaechen in S^3 sind orientierbar) -> keine Hopf-Schicht.")

print("\n== Teil B (K-b): feste Zahlen der Konstruktion gegen die Hopf-Luecke ==")
psi = np.arctan(3 / np.sqrt(2))
C = {"psi_A [rad]": psi, "psi_A/pi": psi / np.pi, "2psi_A/2pi": 2 * psi / (2 * np.pi), "1 - 2psi_A/2pi": 1 - psi / np.pi,
     "Rest zu J (180-2psi)/360": (np.pi - 2 * psi) / (2 * np.pi), "cos^2 psi = 2/11": 2 / 11, "sin^2 psi = 9/11": 9 / 11, "tan psi = 3/sqrt2": 3 / np.sqrt(2),
     "cos psi": np.cos(psi), "sin psi": np.sin(psi), "tau_Hopf/360": 1 - psi / np.pi}
B = 0.5494056; gL = (1 + B**2) / (1 - B**2); h = 1 / np.sqrt(3)
Z = {"beta_sym": B, "beta^2": B**2, "1/sqrt3": h, "gamma_L": gL, "gamma_L/2": gL / 2, "1/gamma_L": 1 / gL, "beta*sqrt3": B * np.sqrt(3),
     "1 - beta*sqrt3": 1 - B * np.sqrt(3), "2 - gamma_L": 2 - gL, "artanh beta": np.arctanh(B), "artanh(1/sqrt3)": np.arctanh(h),
     "artanh beta/artanh(1/sqrt3)": np.arctanh(B) / np.arctanh(h), "1/4": 0.25}
treffer = []; best = []
for cn, cv in C.items():
    rel = {zn: abs(cv / zv - 1) for zn, zv in Z.items()}
    zn = min(rel, key=rel.get); best.append((rel[zn], cn, zn))
    for zn2, r in rel.items():
        if r < 1e-3: treffer.append((cn, zn2, r))
print(f"  {len(C)} Zahlen x {len(Z)} Ziele = {len(C)*len(Z)} Vergleiche; Treffer (< 1e-3): {len(treffer)}")
for tr in treffer: print("   TREFFER", tr)
print("  naechste Paare:")
for r, cn, zn in sorted(best)[:5]: print(f"    {cn:26s} = {C[cn]:.6f}  ~ {zn:28s} = {Z[zn]:.6f}  rel. {r:.4f}")
rng = np.random.default_rng(579)
zv = np.array(list(Z.values())); xs = np.exp(rng.uniform(np.log(0.1), np.log(2.5), 200000))
quote = np.mean(np.any(np.abs(xs[:, None] / zv[None, :] - 1) < 1e-3, axis=1))
print(f"  Zufallskontrolle (log-gleichverteilt in [0,1; 2,5]): Trefferquote je Zahl {quote:.4f} -> erwartet {quote*len(C):.3f} Zufallstreffer bei {len(C)} Zahlen")
print("  Bestand: Hopf-Luecke = Flaechenzaehlung sqrt(j(j+1)) gegen j + 1/2 (k245, H288, H303), dimensionslos; das Loch der Konstruktion ist der Spalt eps,")
print("  eine freie Laenge. Kernkarte r32/r33: bewachter Kern B_eps(K) ist ausdruecklich KEIN Hopf-Defekt.")
