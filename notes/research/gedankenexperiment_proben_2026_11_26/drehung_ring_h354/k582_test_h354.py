"""k582 (Test H354): Haelt die Drehregel aus k581 auf der echten Lichtlinie?
Vorab: Vorab_H354_Drehung_um_den_Ring.md (Commit fcc0992).
Regel R: Torus r = 1, R = 1/beta; Spiegelrichtung dreht mit K = 2 je Laengeneinheit laengs der Bogenlaenge der Lichtlinie;
aufgesammelte Drehung = tau0 + 2 pi k, tau0 = -2 arctan(3/sqrt2); kleinstes k mit Loesung beta <= 1/sqrt2.
Lichtlinie wie H352/H353: psi(phi) aus der x^3-Kurve, phi proportional zu s (Hals vernachlaessigt), Verdrehung w = 1 (230,48 Grad) linear in s.
T1 (blind), T2 (nicht blind: Selbstkonsistenz mit Wandtiefe 1/2 ln 3 bei freiem K), T3 (Zufallskontrolle).
Aufruf: python k582_test_h354.py > k582_out.txt"""
import math, numpy as np
from scipy.optimize import brentq

B_SYM = 0.5494056410; LO, HI = 0.54907, 0.54978; KLO, KHI = 1.99579, 2.00862; MZ = 91.1880
HALF_LN3 = 0.5 * math.log(3)
def mW(b): g = (1 + b * b) / (1 - b * b); return MZ * g / math.sqrt(1 + g * g)

c = 1 / math.sqrt(2); a = np.array([0, c, c]); e1 = np.array([1.0, 0, 0]); e2 = np.cross(a, e1)
N = 400001
t = np.linspace(-1, 1, N)[1:-1]

def linie(psi_ein_deg=None):
    """phi(t), psi(t) der Lichtlinie auf dem Torus. Ohne Argument die x^3-Linie; sonst eine Ersatzlinie mit gegebenem Einlaufwinkel (T3)."""
    lat = np.radians(45) * t**3; lon = np.radians(90) * t
    kp = np.stack([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)], -1)
    s = kp @ a; psi = np.unwrap(np.arctan2(kp @ e2, kp @ e1))
    if psi_ein_deg is not None:
        # Ersatz: gleiche Form, Drehwinkel so skaliert, dass der Einlaufwinkel psi_ein ist (psi ungerade in s)
        psi = psi * (np.radians(psi_ein_deg) / abs(psi[0]))
    psiA = psi[0]; psiB = psi[-1]
    tau = 2 * math.pi + (psiA - psiB)            # w = 1: psiB + tau = psiA + 2 pi
    phi = math.pi * (s + 1)                       # Ringwinkel 0 .. 2 pi
    return phi, psi + tau * (s + 1) / 2, psiA - psiB

def bogen(phi, psi, beta):
    R = 1 / beta
    dphi = np.diff(phi); dpsi = np.diff(psi); pm = 0.5 * (psi[1:] + psi[:-1])
    return float(np.sum(np.sqrt(((R + np.cos(pm)) * dphi) ** 2 + dpsi ** 2)))

def loese(phi, psi, tau0, K=2.0):
    """kleinstes k mit Loesung beta <= 1/sqrt2 von K * L(beta) = tau0 + 2 pi k"""
    f = lambda b, k: K * bogen(phi, psi, b) - (tau0 + 2 * math.pi * k)
    for k in range(1, 40):
        lo, hi = 0.05, 1 / math.sqrt(2)
        if f(lo, k) * f(hi, k) < 0:
            return k, brentq(lambda b: f(b, k), lo, hi, xtol=1e-13)
    return None, None

phi, psi, tau0 = linie()
print("== T1 (blind): Regel auf der Bogenlaenge der Lichtlinie ==")
print(f"tau0 = psi_A - psi_B = {math.degrees(tau0):.6f} Grad (exakt -2 arctan(3/sqrt2) = {-2*math.degrees(math.atan(3/math.sqrt(2))):.6f})")
print(f"Kontrolle Schluss: psi_Ende - psi_Anfang = {math.degrees(psi[-1]-psi[0]):.4f} Grad (soll 360)")
for b in (0.5, B_SYM, 0.7):
    print(f"  beta = {b:.6f}: Bogenlaenge L = {bogen(phi, psi, b):.6f}, Seele 2 pi R = {2*math.pi/b:.6f}, Ueberschuss {bogen(phi, psi, b) - 2*math.pi/b:.6f}")
k1, b1 = loese(phi, psi, tau0)
print(f"Loesung: k = {k1}, beta_T1 = {b1:.7f}; rel. zu beta_sym {b1/B_SYM-1:+.3e}; rel. zu 1/2 ln 3 {b1/HALF_LN3-1:+.3e}; im m_W-Fenster: {LO < b1 < HI}; m_W = {mW(b1):.4f} GeV")
# alle k zur Uebersicht
f2 = lambda b, k: 2 * bogen(phi, psi, b) - (tau0 + 2 * math.pi * k)
for k in range(1, 7):
    try:
        bb = brentq(lambda b: f2(b, k), 0.05, 0.999, xtol=1e-12); print(f"  k = {k}: beta = {bb:.7f}")
    except ValueError:
        print(f"  k = {k}: keine Loesung in (0,05; 0,999)")
seele = 1 / (2 - math.atan(3 / math.sqrt(2)) / (2 * math.pi))
print(f"Vergleich k581 (Seele): beta = {seele:.7f}")

print("\n== T2 (nicht blind): Selbstkonsistenz Seele + Wand bei freiem K, Tiefe 1/2 ln 3 ==")
def lesart(K, d=HALF_LN3):
    q2 = 1 - K * K / 4
    if abs(q2) < 1e-14: return d
    if q2 > 0: q = math.sqrt(q2); return math.tanh(q * d) / q
    q = math.sqrt(-q2); return math.tan(q * d) / q
psi0 = math.atan(3 / math.sqrt(2))
g = lambda K: K * 2 * math.pi / lesart(K) - (8 * math.pi - 2 * psi0)
Ksc = brentq(g, 1.9, 2.1, xtol=1e-14); bsc = lesart(Ksc)
print(f"K_sc = {Ksc:.7f} (im W-Fenster: {KLO < Ksc < KHI}); beta_sc = {bsc:.7f} (im m_W-Fenster: {LO < bsc < HI}); m_W = {mW(bsc):.4f} GeV")
print(f"Zum Vergleich m_W: Zaehlpostulat {mW(B_SYM):.4f}, 1/2 ln 3 {mW(HALF_LN3):.4f}, Kandidat k581 {mW(seele):.4f} GeV")

print("\n== T3: Zufallskontrolle fuer T1 (Einlaufwinkel gleichverteilt in (0, 90 Grad), gleiche Regel) ==")
rng = np.random.default_rng(582)
# Rechenzeit: grobere Linie fuer die Kontrolle
t = np.linspace(-1, 1, 20001)[1:-1]
phiG, psiG, tauG = linie(); kG, bG = loese(phiG, psiG, tauG)
print(f"Kontrolle grobes Gitter: beta = {bG:.7f} (fein {b1:.7f})")
treffer = 0; n = 400; werte = []
for x in rng.uniform(0.5, 89.5, n):
    ph, ps, ta = linie(x); kk, bb = loese(ph, ps, ta)
    if bb is not None:
        werte.append(bb); treffer += LO < bb < HI
print(f"Treffer im m_W-Fenster: {treffer}/{n} = {treffer/n:.4f}; Spannweite der Loesungen {min(werte):.3f} .. {max(werte):.3f}")
