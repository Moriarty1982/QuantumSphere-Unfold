"""k551c (Nachtrag zu H324, Teil E): Ist das Umklappen von s_b (Vorzeichen in N^, H265) dasselbe wie der Zeitumkehr-Spiegel?
Aufruf aus diesem Ordner: python3 k551c_nachtrag_sb.py > k551c_out.txt
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "abhaengigkeiten_modellgroessen_k525"))
import k525_modell as km  # noqa: E402

p = dict(km.P0)
for lab, kw in (("s = +1, s_b = +1 (Register)", {}), ("s = +1, s_b = -1", dict(sb=-1)), ("s = -1, s_b = +1", dict(s=-1)), ("s = -1, s_b = -1", dict(s=-1, sb=-1))):
    f = km.full_model(p, **kw)
    print(f"{lab}: sin2 th12 = {f['s12']:.6f}, sin2 th13 = {f['s13']:.6f}, sin2 th23 = {f['s23']:.6f}, |U_e1|^2 = {f['Ue1']:.6f}, sin delta_CP = {f['sd']:+.6f}, delta_CP = {f['dcp']:.2f} Grad")
