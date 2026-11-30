#!/usr/bin/env python3
"""k534c: Zusatz zu H310 (nach Lauf 2, nicht blind): Gibt es Umkreise, bei denen die Uebergabe durch Drehung Daten haelt?

Aufruf: python k534c_resonanz.py > k534c_out.txt
"""
import math
import numpy as np

PHI = [0.0, 2 * math.pi / 3, 4 * math.pi / 3]
TURNS = 140
RL = np.arange(256)
print("k534c: Abtastung Umkreis x Vorschub; 256 Regeln, 1 Start (leeres Band), 140 Umlaeufe; Zeitschritt 48, 96, 192 Schritte je Umlauf (Kontrolle); Bit-Umdrehung in Umlauf 20 an 8 Schritten")
print("Spalten: R/l | Regeln mit Periode > 1 (groesste Periode) | Regeln mit Nachwirkung bis zum Ende (mind. eine der 8 Umdrehungen) | laengste endliche Nachwirkung in Umlaeufen")
gesamt = {}
for ADV, SPT in ((3, 48), (6, 48), (12, 48), (6, 96), (6, 192)):
    FLIPS = [k * SPT // 8 for k in range(8)]
    print(f"\nVorschub {ADV} Zellen je Umlauf, {SPT} Schritte je Umlauf")
    treffer = []
    for RR in np.arange(1.0, 16.01, 0.25):
        rows = int(2 * RR) + 6
        cols = ADV * TURNS + int(4 * RR) + 24
        x0 = int(RR) + 3
        win = int(2 * RR) + 10
        nb = 1 + len(FLIPS)
        tape = np.zeros((nb, 256, rows, cols), dtype=np.uint8)
        seen = [dict() for _ in range(256)]
        period = np.zeros(256, dtype=int)
        gleich_ab = np.full((len(FLIPS), 256), -1)
        for turn in range(TURNS):
            c0 = turn * ADV
            packed = np.packbits(tape[0, :, :, c0:c0 + win].reshape(256, -1), axis=1)
            for i in range(256):
                if period[i] == 0:
                    key = packed[i].tobytes()
                    if key in seen[i]:
                        period[i] = turn - seen[i][key]
                    else:
                        seen[i][key] = turn
            if turn > 20:
                same = np.all(tape[1:, :, :, c0:c0 + win] == tape[0:1, :, :, c0:c0 + win], axis=(2, 3))
                gleich_ab = np.where(same & (gleich_ab < 0), turn, np.where(same, gleich_ab, -1))
            for st in range(SPT):
                tau = turn * SPT + st
                ang = 2 * math.pi * tau / SPT + 0.011
                xc = x0 + 0.5 + ADV * tau / SPT
                pos = [(int(math.floor(RR + 2.5 + RR * math.sin(ang + PHI[k]))), int(math.floor(xc + RR * math.cos(ang + PHI[k])))) for k in range(3)]
                l1, l2, s = (tape[:, :, p[0], p[1]].astype(int) for p in pos)
                tape[:, :, pos[2][0], pos[2][1]] = (RL[None, :] >> (4 * l1 + 2 * l2 + s)) & 1
                if turn == 20 and st in FLIPS:
                    tape[1 + FLIPS.index(st), :, pos[2][0], pos[2][1]] ^= 1
        dauer = int(np.sum(np.any(gleich_ab < 0, axis=0)))
        endl = int(np.max(np.where(gleich_ab >= 0, gleich_ab - 20, 0)))
        nper = int(np.sum(period > 1))
        if dauer or nper:
            treffer.append(float(RR))
        print(f"  {RR:5.2f} | {nper} ({int(period.max())}) | {dauer} | {endl}")
    gesamt[(ADV, SPT)] = treffer
    print(f"  Umkreise mit Speicher (Nachwirkung bis zum Ende oder Periode > 1): {treffer}")
print("\nZusammenfassung:", gesamt)
