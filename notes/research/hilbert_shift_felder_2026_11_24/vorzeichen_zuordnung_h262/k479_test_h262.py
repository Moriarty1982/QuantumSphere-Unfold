"""k479 (Erkundung H262, nicht blind): Kernphase des Ladungssektors fuer Z01/Z11 mit Anteils-Staerke (H261), exakt; Vorzeichen.
Vorab: Vorab_H262_Vorzeichen_Zuordnung.md (Commit ef467b6). Maschinerie k475 (ganzes Skript, Ausgabe unterdrueckt).
Aufruf aus diesem Ordner: python3 k479_test_h262.py > k479_out.txt
"""
import os, io, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
K475 = os.path.join(HERE, "..", "kopien_freiheitsgrad_h258", "k475_test_h258.py")
ns = {"__name__": "k475_import", "__file__": K475}
cwd = os.getcwd(); os.chdir(os.path.dirname(K475))
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(K475).read(), ns)
os.chdir(cwd)
rows, C, m, X, UML, ganti, ip, do_exact = (ns[k] for k in ("rows", "C", "m", "X", "UML", "ganti", "ip", "do_exact"))
rho0, d0, _ = m.solve(0 * UML, X); C0 = C(rho0, d0)
def kern(M): return np.angle(M[0, 1] * M[1, 2] * M[2, 0])
def dodd(d): return np.array([-np.sin(d + 2 * np.pi * k / 3) for k in range(3)])
force = 6 * np.sin(6 * (np.pi / 6 - X)) * dodd(np.pi / 6 - X) / 36
print("=" * 100); print("H262 (k479)  Erkundung: Kernphase arg(M01 M12 M20) fuer Z01/Z11 mit Anteils-Staerke (2/3), exakt"); print("=" * 100)
print(f"Vakuum: rho {rho0:.6f}, delta_e {np.degrees(d0):.4f} Grad, Kernphase {np.degrees(kern(C0)):+.6f} Grad")
print("\nE1: exakte Aenderung der Kernphase (alle Ordnungen) fuer die tatsaechlichen Stoerungen")
res = {}
for lesart, src in (("Versatz", do_exact), ("Kraft", force)):
    for nm, r in (("Z01", rows[1]), ("Z11", rows[11])):
        for lam in (+1, -1):
            P = lam * (2 / 3) * r["toP"](src); a, kap = ganti(P)[:2]; a = np.degrees(a)
            uml = ip(UML, P)
            dk = np.degrees(kern(C0 + P) - kern(C0)); dk = (dk + 180) % 360 - 180
            res[(lesart, nm, lam)] = (a, kap, dk)
            print(f"  {lesart:7} {nm} lambda {lam:+d}: Lage {a:+9.4f} Grad, kappa {kap:.6f}, Umlauf-Anteil {abs(uml):.1e}, Delta Kernphase {dk:+.8f} Grad, sin3a {np.sin(np.radians(3*a)):+.8f}")
print("\n  Vergleich Z01 gegen Z11 (gleiches Vorzeichen, gleiche Lesart):")
for lesart in ("Versatz", "Kraft"):
    for lam in (+1, -1):
        A, B = res[(lesart, "Z01", lam)], res[(lesart, "Z11", lam)]
        print(f"    {lesart:7} lambda {lam:+d}: Lagen-Summe {A[0]+B[0]:+.6f} (Spiegel um -30: -60 bzw. +300), Delta kappa {A[1]-B[1]:+.1e}, Delta Kernphase Z01-Z11 {A[2]-B[2]:+.2e} Grad")
print("  Vorzeichen (gleiche Zuordnung, lambda +1 gegen -1): Delta Kernphase")
for lesart in ("Versatz", "Kraft"):
    for nm in ("Z01", "Z11"):
        print(f"    {lesart:7} {nm}: {res[(lesart, nm, 1)][2]:+.8f} gegen {res[(lesart, nm, -1)][2]:+.8f} Grad")
print("\nE3: volles Modell (aus k478_out.txt, H261): Z01 Versatz th12 +0,07s, Z11 Versatz +0,22s, Z01 Kraft +0,02s, Z11 Kraft +0,32s; nur die Daten trennen.")
print("Ende k479.")
