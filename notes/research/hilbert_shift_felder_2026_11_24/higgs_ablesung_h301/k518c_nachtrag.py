#!/usr/bin/env python3
"""k518c (Nachtrag zu H301/k518, nach der Hauptrechnung, kein Kriterium): Welche "Masse" sqrt(E^2 - k^2) wuerde man
fuer die schwere Mode des rotierenden Kondensats rekonstruieren, wenn es in der Raumzeit laege (m_gap = m_H, c_s = beta_sym)?
Aufruf ohne Argumente; schreibt k518c_out.txt neben das Skript."""
import os
import mpmath as mp

mp.mp.dps = 30
gL = mp.findroot(lambda g: mp.nsum(lambda k: 2 ** (1 - g * mp.sqrt(k * (k + 2) / 3)), [1, mp.inf]) - 1, 1.86)
beta = mp.sqrt((gL - 1) / (gL + 1))
mH = mp.mpf("125.20")
om = mH / (2 / mp.sqrt(1 - beta ** 2))  # omega in GeV
A = 2 * om ** 2 / (1 - beta ** 2)
lines = ["k518c: rekonstruierte Masse sqrt(E^2 - k^2) der schweren Mode im Ruhesystem des Kondensats (omega = %s GeV)" % mp.nstr(om, 7)]
for k in (10, 50, 100, 300, 1000):
    E = mp.sqrt(k ** 2 + A + mp.sqrt(A ** 2 + 4 * om ** 2 * k ** 2))
    lines.append("  k = %5d GeV: E = %s GeV, sqrt(E^2 - k^2) = %s GeV (statt %s)" % (k, mp.nstr(E, 8), mp.nstr(mp.sqrt(E ** 2 - k ** 2), 7), mH))
lines.append("  Grenzfall grosser k: E^2 - k^2 -> 2 omega k, waechst ohne Schranke.")
out = "\n".join(lines)
print(out)
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "k518c_out.txt"), "w").write(out + "\n")
