"""k558c: Nachtrag zu k558 (Test H331), NACH der Hauptrechnung. (1) Warum der Lichtfall T1 keine einzige Loesung hat: groesstes m3/m2 auf den
Geraden E = +-B. (2) Alle Loesungen fuer Up und die Loesungen fuer Down in derselben Kopplerfassung, zum Nachlesen.
Aufruf aus diesem Ordner: python k558c_nachtrag.py > k558c_out.txt   (fuehrt k558 noch einmal still aus)
"""
import contextlib
import io
import math

import numpy as np

with contextlib.redirect_stdout(io.StringIO()):
    import k558_test_h331 as m

print("=== (1) Lichtfall: groesstes m3/m2 auf E = sigma B, |B| <= 3, Schritt 0.0005 ===")
b1 = np.round(np.arange(-3.0, 3.0 + 1e-9, 0.0005), 6)
gmax = 0.0
for fass in m.FASS:
    for tl, th in m.THETAS.items():
        vals = []
        for sg in (1, -1):
            L1, L2, w = m.logverh(fass, th, sg * b1, b1)
            f = np.isfinite(L2)
            vals.append((float(np.exp(np.max(L2[f]))), float(b1[f][np.argmax(L2[f])])))
        gmax = max(gmax, vals[0][0], vals[1][0])
        print(f"  X = {fass[0]}, Psi = {fass[1]}, theta = {tl}: sigma = +1: m3/m2 hoechstens {vals[0][0]:.2f} (B = {vals[0][1]:+.4f}); sigma = -1: {vals[1][0]:.2f} (B = {vals[1][1]:+.4f})")
print(f"groesster Wert ueberhaupt: {gmax:.2f}; kleinstes Ziel m3/m2: {min(t[1] for t in m.ZIEL.values()):.2f} (Down PDG). Im Lichtfall wird kein grosses Verhaeltnis erreicht.")

print("\n=== (2) Loesungen mit zwei freien Zahlen ===")
for fass in m.FASS:
    for tl, th in m.THETAS.items():
        for nm in m.ZIEL:
            sols = m.SOL[(fass, tl, nm)]
            if not sols:
                continue
            show = sorted(sols, key=lambda x: (abs(x[0]), x[1], x[0]))[:4]
            for x in show:
                a, b, w = m.logverh(fass, th, [x[0]], [x[1]])
                print(f"  {nm}, X = {fass[0]}, Psi = {fass[1]}, theta = {tl}: E = {x[0]:+.6f}, B = {x[1]:+.6f}; m2/m1 = {math.exp(a[0]):.3f}, m3/m2 = {math.exp(b[0]):.3f}; "
                      f"E^2 - B^2 = {x[0] ** 2 - x[1] ** 2:+.4f}, |E/B| = {abs(x[0] / x[1]):.4f}")
print("  (je Fassung und Ziel nur die vier Loesungen mit dem kleinsten |E|)")
alle = [x for sols in m.SOL.values() for x in sols]
ratio = np.array([abs(x[0] / x[1]) for x in alle]); inv = np.array([x[0] ** 2 - x[1] ** 2 for x in alle])
print(f"alle {len(alle)} Loesungen: |E/B| zwischen {ratio.min():.4f} und {ratio.max():.4f}, Median {np.median(ratio):.4f}; E^2 - B^2 < 0 bei {int(np.sum(inv < 0))} von {len(alle)}")
