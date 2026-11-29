#!/usr/bin/env python3
"""k507c (H290), Nachtrag, NACHTRAEGLICH (nach dem ersten Lauf gestellt, zaehlt nicht fuer die Trefferregel):
1. Warum ist die Kandidatenmenge aus Teil C leer? Koeffizienten c_p der Richtungen als komplexe Zahlen, die nur vom Kern abhaengen.
2. Bleibt das bei Grad 6 und 7 so?
3. Was aendert ein Kern, der nicht bei 45 Grad steht (Kernwinkel kappa allgemein)?
Aufruf: python3 k507c_nachtrag.py > k507c_out.txt
"""
import math
from collections import Counter
import numpy as np
import importlib.util, os, sys, io, contextlib
hier = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("k507", os.path.join(hier, "k507_test_h290.py"))
k = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(k)
P, E, u, unit7, woerter = k.P, k.E, k.u, k.unit7, k.woerter
X = 0.0395773; ENG = 1.56e-6
NS = 32; phis = np.arange(NS) * 2 * math.pi / NS

def analyse(z, grad, titel):
    dI = math.pi / 12 - phis; dR = math.pi / 6 - phis
    FI = np.array([z + u(d, unit7(1)) for d in dI]); FR = np.array([z + u(d, unit7(2)) for d in dR])
    ws = woerter({"I": FI, "R": FR}, grad)
    # Richtung e1 traegt e^{i dI}, e2 e^{i dR}, e3 e^{-i(dI+dR)}: Koeffizient c = (Komponente) * e^{-i Phase}
    phase = {1: dI, 2: dR, 3: -(dI + dR)}
    args = Counter(); maxvar = 0.0; maxand = 0.0; kernvar = 0.0; nw = 0
    for n in range(2, grad + 1):
        for name, v in ws[n]:
            nw += 1
            kernvar = max(kernvar, np.abs(v[:, [0, 8]] - v[0, [0, 8]]).max())
            maxand = max(maxand, np.abs(v[:, [4, 5, 6, 7, 12, 13, 14, 15]]).max())
            for p in (1, 2, 3):
                c = (v[:, p] + 1j * v[:, p + 8]) * np.exp(-1j * phase[p])
                maxvar = max(maxvar, np.abs(c - c[0]).max())
                if abs(c[0]) > 1e-9:
                    args[(p, round(math.degrees(math.atan2(c[0].imag, c[0].real)) % 180, 6))] += 1
    print(f"{titel}: {nw} Woerter bis Grad {grad}")
    print(f"    Kernanteil haengt von phi ab: {kernvar:.1e}; Anteil ausserhalb e1, e2, e3: {maxand:.1e};"
          f" Koeffizienten c_1, c_2, c_3 haengen von phi ab: {maxvar:.1e}")
    for p in (1, 2, 3):
        a = sorted(w for (q, w) in args if q == p)
        print(f"    Richtung e{p}: arg c (mod 180 Grad) nimmt {len(a)} Werte an: {a[:16]}{' ...' if len(a) > 16 else ''}")
    # Kandidaten: Komponente Re/Im von c e^{i Phase}; Nullstellen/Extrema <=> Phase + arg c = k*90 Grad
    kand = set()
    for (p, a) in args:
        for kk in range(-8, 9):
            ziel = math.radians(kk * 90 - a)                 # Phase(phi) = ziel
            if p == 1: phi = math.pi / 12 - ziel
            elif p == 2: phi = math.pi / 6 - ziel
            else: phi = (math.pi / 4 + ziel) / 2
            for sh in range(-6, 7):
                q = phi + sh * (math.pi if p < 3 else math.pi / 2)
                if 1e-9 < q < math.pi / 12 - 1e-9: kand.add(round(q, 9))
    kand = sorted(kand)
    print(f"    Kandidaten in (0, pi/12): {len(kand)}" + (f"; naechster an x: {min(kand, key=lambda q: abs(q - X)):.9f}"
          f" (Abstand {min(abs(q - X) for q in kand):.2e}); im engen Fenster: {sum(abs(q - X) <= ENG for q in kand)};"
          f" lambda = {len(kand) * 2 * ENG / (math.pi / 12):.4f}" if kand else ""))
    return kand

print("k507c (H290), Nachtrag, NACHTRAEGLICH")
print("1./2. Kern bei 45 Grad (Variante V+), Grad bis 5 und bis 7")
analyse((E[0] + E[8]) / math.sqrt(2), 5, "V+ Grad 5")
analyse((E[0] + E[8]) / math.sqrt(2), 7, "V+ Grad 7")
analyse((E[0] - E[8]) / math.sqrt(2), 7, "V- Grad 7")
print("3. Kern nicht bei 45 Grad (Kernwinkel kappa; nur zur Einordnung, H247 verlangt 45 Grad)")
for kap in (30, 60, 40):
    analyse(math.cos(math.radians(kap)) * E[0] + math.sin(math.radians(kap)) * E[8], 5, f"kappa = {kap} Grad, Grad 5")
