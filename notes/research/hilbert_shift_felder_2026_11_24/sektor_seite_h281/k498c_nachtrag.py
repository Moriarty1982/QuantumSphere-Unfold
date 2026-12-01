"""k498c: Nachtrag zu H281 (nach dem ersten Lauf, nicht Teil des Urteils). Fluss von G_j in der Einbettung E1 (Sektoren = Seiten):
c_Im -> -c_Im - conj(c_Im)/2, c_Re -> +c_Re + conj(c_Re)/2. Aufruf ohne Argumente; Ausgabe nach stdout (k498c_out.txt)."""
import numpy as np
from scipy.linalg import expm

X, XNU = np.pi / 12 - 0.2222220470731, 0.04336
# reelle Koordinaten (Re c_Im, Im c_Im, Re c_Re, Im c_Re)
GJ = np.diag([-1.5, -0.5, 1.5, 0.5])


def angles(v):
    ci, cr = complex(v[0], v[1]), complex(v[2], v[3])
    return -(np.angle(ci) + np.pi / 2) / 2, -(np.angle(-cr)) / 2, abs(ci), abs(cr)


def fam(pi_, pr_):
    ci, cr = -1j * np.exp(-2j * pi_), -np.exp(-2j * pr_)
    return np.array([ci.real, ci.imag, cr.real, cr.imag])


print("Fluss exp(t G_j) in E1, Start am Fixpunkt des Sektortauschs phi = pi/8 (beide Sektoren):")
for t in (0.0, 0.5, 1.0, 2.0, 2.5340, 4.0, 6.0):
    pi_, pr_, ai, ar = angles(expm(t * GJ) @ fam(np.pi / 8, np.pi / 8))
    print(f"  t = {t:6.4f}: phi_Im = {pi_:.7f}, phi_Re = {pr_:.7f}, tan 2phi_Im = {np.tan(2*pi_):.6f} (e^-t = {np.exp(-t):.6f}), |c_Im| = {ai:.5f}, |c_Re| = {ar:.5f}, |c_Re|/|c_Im| = {ar/ai:.3f}")
tx = -np.log(np.tan(2 * X))
print(f"tan 2x = {np.tan(2*X):.7f}; von pi/8 aus erreicht bei t = -ln tan 2x = {tx:.5f} (e^(2t) = {np.exp(2*tx):.1f})")
pi_, pr_, ai, ar = angles(expm(tx * GJ) @ fam(np.pi / 8, np.pi / 8))
print(f"  genau: phi_Im = {pi_:.7f}, phi_Re = {pr_:.7f}, |c_Re|/|c_Im| = {ar/ai:.2f}")
print("Erhaltung: tan 2phi_Im / tan 2phi_Re bleibt fest. Start (x, x_nu):")
for t in (0.0, 1.0, 3.0):
    pi_, pr_, ai, ar = angles(expm(t * GJ) @ fam(X, XNU))
    print(f"  t = {t:3.1f}: phi_Im = {pi_:.7f}, phi_Re = {pr_:.7f}, Verhaeltnis der Tangenten = {np.tan(2*pi_)/np.tan(2*pr_):.7f}")
print("Fuer t < 0 laufen beide Winkel stattdessen nach pi/4 (Tauschpartner von 0).")
print("Vergleichswerte fuer t aus H278: 4,75 / 5,47 (Fenster), 6,3197 (Zaehlpostulat), 2 pi. Keiner ist", f"{tx:.4f}.")
