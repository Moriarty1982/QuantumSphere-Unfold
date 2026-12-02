"""k581 (Erkundung, NACHTRAEGLICH gefunden, kein Test): Drehung der gekraeuselten Wand (H280) einmal um den Hopf-Ring.
Annahmen (alle gesetzt, nach Sicht der Zahl gewaehlt):
  (i) Schlauchradius des Rings = 1 Wandeinheit (1/m), Hopf-Schicht r/R = beta  =>  Ringumfang 2 pi / beta (Neck-Breite vernachlaessigt);
  (ii) Drehrate der Spiegelrichtung K = 2 rad je Einheit (H280, Setzung u^2 = 0);
  (iii) die auf einem Umlauf aufgesammelte Drehung 4 pi / beta ist gleich der Schliessdrehung der Lichtlinie (Verdrehung tau aus H352) plus n volle Drehungen.
Aus (i)-(iii): 4 pi / beta = tau + 2 pi n. Mit tau = 2 pi - 2 psi (w = 1, psi = arctan(3/sqrt2)) und n = 3:  1/beta = 2 - psi/(2 pi).
Ausgabe: alle Kombinationen n = 0..5, vier Verdrehungen; Zufallskontrolle mit zufaelligem Einlaufwinkel; Lage im m_W-Fenster.
Aufruf: python k581_erkundung_drehung_ring.py > k581_out.txt"""
import math, numpy as np
B = 0.5494056; lo, hi = 0.54907, 0.54978   # m_W-2-sigma-Fenster fuer beta (k358/H271)
psi = math.atan(3 / math.sqrt(2))
def varianten(a): return {"w=+1: 2pi-2psi": 2 * math.pi - 2 * a, "w=0: -2psi": -2 * a, "w=-1: -2pi-2psi": -2 * math.pi - 2 * a, "+2psi": 2 * a}
print("beta = 4 pi / (tau + 2 pi n), nur Werte in [0,4; 0,7]:")
for n in range(6):
    for name, tau in varianten(psi).items():
        t = tau + 2 * math.pi * n
        if t > 0 and 0.4 < 4 * math.pi / t < 0.7:
            bb = 4 * math.pi / t
            print(f"  n = {n}, {name:18s}: beta = {bb:.7f}, rel. zu beta_sym {bb/B-1:+.2e}, im m_W-Fenster: {lo < bb < hi}")
cand = 1 / (2 - psi / (2 * math.pi))
print(f"\nKandidat: 1/beta = 2 - arctan(3/sqrt2)/(2 pi) = {2 - psi/(2*math.pi):.9f} -> beta = {cand:.9f}; beta_sym = {B}; rel {cand/B-1:+.2e}; 1/2 ln 3 = {0.5*math.log(3):.9f}")
print("Die drei Varianten n=3 (w=+1), n=4 (w=0), n=5 (w=-1) sind dieselbe Gleichung (Gesamtdrehung 8 pi - 2 psi).")
rng = np.random.default_rng(581)
def treffer(a):
    for n in range(6):
        for tau in varianten(a).values():
            t = tau + 2 * math.pi * n
            if t > 0 and lo < 4 * math.pi / t < hi: return True
    return False
xs = rng.uniform(0, math.pi / 2, 200000)
print(f"Zufallskontrolle (Einlaufwinkel gleichverteilt in (0, 90 Grad), gleiche Familie): Quote mit Treffer im Fenster = {np.mean([treffer(x) for x in xs]):.4f}")
print("Grenze: Die Familie (Annahmen i-iii) wurde NACH Sicht der Zahl gewaehlt; die echte Suchbreite ist groesser als die Kontrolle zeigt.")
