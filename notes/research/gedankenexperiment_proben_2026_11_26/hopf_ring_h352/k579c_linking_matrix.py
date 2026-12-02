"""k579c (Nachtrag zu H352, nachtraeglich): Linking-Matrix der sechs Kopien wie im Companion-Test
'Finite Hopf-Linking Readout Test' (sources/research/parts/v470/32_atlas_and_op_promotion.tex, sec:finite-hopf-linking-readout-test):
Paar Hopf-stabil, wenn ||L_ij| - 1| <= tau_L = 0,180. Nutzt Geometrie und Gauss-Schaetzer aus k579_test_h352.py.
Aufruf: python k579c_linking_matrix.py > k579c_out.txt"""
import importlib.util, io, contextlib, os, numpy as np
spec = importlib.util.spec_from_file_location("k579", os.path.join(os.path.dirname(os.path.abspath(__file__)), "k579_test_h352.py"))
m = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(m)
psi2 = 2 * np.degrees(np.arctan(3 / np.sqrt(2)))
for tau in (360 - psi2, -psi2):
    Ls = [m.ringlinie(tau, 2 * np.pi * k / 6)[0] for k in range(6)]
    L = np.array([[0.0 if i == j else m.gauss_link(Ls[i], Ls[j]) for j in range(6)] for i in range(6)])
    dev = [abs(abs(L[i, j]) - 1) for i in range(6) for j in range(i + 1, 6)]
    print(f"tau = {tau:8.3f} Grad: Linking-Matrix (gerundet)\n{np.round(L, 4)}")
    print(f"  Hopf-stabile Paare (tau_L = 0,180): {sum(d <= 0.18 for d in dev)} von {len(dev)}; groesste Abweichung von |L| = 1: {max(dev):.5f}\n")
