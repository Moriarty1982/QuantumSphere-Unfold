"""k484 (Test H267): Kopienwechsel-Erzeuger G = -1/2 L(e8) - R(e8) auf Kern und Richtungen in Einheiten von L(e8); Vergleich mit dem Ladungssektor C.
Vorab: Vorab_H267_Hand_Feldgleichung.md (Commit a6fabbb). Sedenionen per Cayley-Dickson (eigenstaendig).
Aufruf aus diesem Ordner: python3 k484_test_h267.py > k484_out.txt
"""
import numpy as np
def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])
def u(th, q): return np.concatenate([np.cos(th) * q, np.sin(th) * q])
E = np.eye(16); E8 = E[8]; ONE = E[0]
L = lambda x: mul(E8, x); R = lambda x: mul(x, E8); G = lambda x: -0.5 * L(x) - R(x)
rng = np.random.default_rng(484)
def rim():
    q = rng.normal(size=8); q[0] = 0; return q
print("=" * 100); print("H267 (k484)  Hand des Flavor-i: G = -1/2 L(e8) - R(e8) auf Kern und Richtungen; Vergleich mit C"); print("=" * 100)
print("\nT1 (blind): G = c * L(e8) auf Kern bzw. Richtungen")
cK = [(G(x) @ L(x)) / (L(x) @ L(x)) for x in (ONE, E8)]
resK = max(np.abs(G(x) - cK[0] * L(x)).max() for x in (ONE, E8))
cD, resD = [], 0
for _ in range(200):
    x = u(rng.uniform(0, 2 * np.pi), rim()); c = (G(x) @ L(x)) / (L(x) @ L(x)); cD.append(c); resD = max(resD, np.abs(G(x) - c * L(x)).max())
print(f"  Kern: c_K = {cK[0]:+.6f} (Rest {resK:.1e});  Richtungen: c_R = {np.mean(cD):+.6f} (Streuung {np.ptp(cD):.1e}, Rest {resD:.1e});  Verhaeltnis c_K/c_R = {cK[0]/np.mean(cD):+.4f}")
print("\nT2 (blind): Phasen bei theta = 2 delta (H247), Flavor-i auf dem Kern = e8 (eindeutig, L = R dort)")
for nm, sgn in (("Flavor-i auf Richtungen = L(e8) (gleiche Hand)", +1), ("Flavor-i auf Richtungen = R(e8) = -L(e8) (Haendigkeitsregel)", -1)):
    kern = 2 * cK[0]; rich = 2 * np.mean(cD) * sgn
    print(f"  {nm}: Kern {kern:+.3f} delta, Richtungen {rich:+.3f} delta, Verhaeltnis {kern/rich:+.1f}")
print("\nT3 (nicht blind): Ladungssektor C(rho, delta) mit einem i")
T = np.array([[0, 0, 1], [-1, 0, 0], [0, -1, 0]], float); d = 0.7; rho = 0.9
Cm = np.eye(3) + rho / np.sqrt(2) * (np.exp(1j * d) * T + np.exp(-1j * d) * T @ T)
kern = np.angle(Cm[0, 1] * Cm[1, 2] * Cm[2, 0]); edge = [np.angle(Cm[0, 1] / abs(Cm[0, 1]) * np.sign(1)), np.angle(Cm[1, 2]), np.angle(Cm[2, 0])]
print(f"  delta = {d}: Kernphase arg(C01 C12 C20) = {kern/d:+.4f} delta;  Kantenphasen entlang 0->1->2->0 (mit Vorzeichen der T-Eintraege): {[round(np.angle(Cm[0,1]),4), round(np.angle(Cm[1,2]),4), round(np.angle(Cm[2,0]),4)]}")
ev = np.sort(np.linalg.eigvalsh(Cm))
bp = np.sort([1 + np.sqrt(2) * rho * np.cos(d + 2 * np.pi * k / 3) for k in range(3)]); bm = np.sort([1 + np.sqrt(2) * rho * np.cos(-d + 2 * np.pi * k / 3) for k in range(3)])
print(f"  Eigenwerte von C: {np.round(ev, 6).tolist()};  Brannen-Menge mit +delta: {np.round(bp, 6).tolist()};  mit -delta: {np.round(bm, 6).tolist()}")
print("  -> die Eigenwert-MENGE ist fuer +delta und -delta gleich (k <-> -k); das Vorzeichen der Brannen-Phase steckt nur in der Zuordnung Eigenvektor <-> k.")
print("  Kantenphasen: mit den T-Vorzeichen (-1, -1, +1) sind es (pi - delta, pi - delta, -delta), ohne sie je -delta; Summe -3 delta (mod 2 pi).")
print("  Lesart A (Richtungsphase = Brannen-Phase der Eigenwerte): Kern -3 delta, Richtungen +delta, Verhaeltnis -3 -> passt zu gleicher Hand.")
print("  Lesart B (Richtungsphase = Phase je Kante im Flavor-Ort, ohne T-Vorzeichen): je Kante -delta, Kern = Summe -3 delta, Verhaeltnis +3 -> passt zur Haendigkeitsregel.")
print("  Das Vorzeichen der Brannen-Phase in Lesart A haengt an der Benennung der Fourier-Moden (k <-> -k); Lesart B an der Umlaufrichtung. Keine ist erzwungen.")
print("\nUrteil nach Vorab: trägt teilweise (beide Lesarten von C treffen je eine Hand)")
print("Ende k484.")
