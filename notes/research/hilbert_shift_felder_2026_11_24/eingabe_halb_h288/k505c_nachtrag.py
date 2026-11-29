"""k505c (Nachtrag zu H288, nachtraeglich, nach dem ersten Lauf von k505 formuliert): -G^2 = 2C + 1/4 und die Hand-getauschte Form.
Aufruf: python3 k505c_nachtrag.py > k505c_out.txt"""
import itertools
import numpy as np
from k505_test_h288 import LR  # noqa: E402  (fuehrt k505 beim Import aus; Ausgabe wird unten abgetrennt)

print("\n" + "#" * 100)
print("k505c Nachtrag (nachtraeglich): -G^2 = 2C + 1/4 mit C = (1+J)/2, je Muster ab 3 Waenden; Dirac-Form (j+1/2)^2 = j(j+1) + 1/4")
worst = 0.0; n = 0
for nw in (3, 4):
    for gs in itertools.product([-1, 1], repeat=nw):
        L, R = LR(list(gs)); dim = 2 ** nw; h = dim // 2; I = np.eye(dim)
        e2 = L[h][0, h]
        J = np.linalg.inv(L[h]) @ R[h]
        G = -0.5 * L[h] - R[h]
        C = 0.5 * (I + J)
        # G^2 = L(e)^2 (1/2 + J)^2 = e^2 (5/4 + J)
        r1 = np.abs(G @ G - e2 * (2 * C + 0.25 * I)).max()
        r2 = np.abs(-(L[h] + 0.5 * R[h]) + L[h] @ J @ (0.5 * I + J)).max()
        worst = max(worst, r1, r2); n += 1
print(f"  Muster geprueft: {n}; groesster Rest von G^2 = e^2 (2C + 1/4) und -(L + R/2) = -L(e) J (1/2 + J): {worst:.1e}")
print("  Lesart: |G| = j + 1/2 mit j(j+1) = 2C, also j = 1 auf dem Kern (Ladung 3/2) und j = 0 auf den Richtungen (Ladung 1/2).")
print("  Die glatte Flaeche j + 1/2 und die Casimir-Flaeche sqrt(j(j+1)) unterscheiden sich um dasselbe 1/4 = (1/2)^2 unter der Wurzel.")
