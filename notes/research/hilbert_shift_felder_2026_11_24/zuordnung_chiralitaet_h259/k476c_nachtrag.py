"""k476c (Nachtrag H259, nachtraeglich): dritte Ordnung der Kernphase, nach der Wolfram-Reihe (Term ~ eps^3 k^3 sin 3a).
Aufruf aus diesem Ordner: python3 k476c_nachtrag.py > k476c_out.txt"""
import os, io, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "k476_test_h259.py")).read().split('print("=" * 100)')[0]
ns = {"__file__": os.path.join(HERE, "k476_test_h259.py"), "__name__": "k476_import"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, ns)
C0, kern = ns["C0"], ns["kern"]; e1, e2 = ns["ns"]["e1"], ns["ns"]["e2"]
print("k476c: Kernphasen-Aenderung (ungerader Anteil in der Stoerung = dritte Ordnung) bei kappa* (Regel iv)")
for a_deg in (-30, -31.134, -28.866, 150, 148.866, 151.134, 30, 90, -90):
    a = np.radians(a_deg); P = np.cos(a) * e1 + np.sin(a) * e2
    ks = 0.0631
    odd = 0.5 * (kern(C0 + ks * P) - kern(C0 - ks * P))
    print(f"  a = {a_deg:+9.3f} Grad: ungerader Anteil {np.degrees(odd):+.6f} Grad;  sin 3a = {np.sin(3*a):+.4f}")
print("  Feld unter L(e8): +3x > 0. Gleicher Sinn verlangt sin 3a > 0, also +30, +150, -90 Grad (Datenfenster: -30 Grad, sin 3a = -1).")
print("Ende k476c.")
