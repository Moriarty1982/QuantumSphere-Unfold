"""k474c (Nachtrag H257, nachtraeglich, Erkundung): Skalierung der sigma-ungeraden (e1) und -geraden (e2) Anteile analytischer Kopplungen.
Frage nach k474: Liefert eine analytische Funktion der Massenmatrizen (A = C, B = N^) einen e1-Anteil der Ordnung x? Erwartung nach k474:
nein, der einzige sigma-ungerade Baustein ist b ~ sb*sqrt(x). Aufruf aus diesem Ordner: python3 k474c_nachtrag.py > k474c_out.txt
"""
import os, io, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "k474_test_h257.py")).read().split("# ------------------------------------------------------------------ D1")[0]
ns = {"__file__": os.path.join(HERE, "k474_test_h257.py"), "__name__": "k474_import"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, ns)
C, Nhat, ip, e1, e2, UML, rho0, D_TREE, X, j01, m = (ns[k] for k in ("C", "Nhat", "ip", "e1", "e2", "UML", "rho0", "D_TREE", "X", "j01", "m"))
mp = np.linalg.matrix_power
def proj(P):
    R = P - ip(UML, P) / ip(UML, UML) * UML
    return ip(e1, R), ip(e2, R)
CAND = {"i[A,B]": lambda A, B: 1j * (A @ B - B @ A), "i[A,B^2]": lambda A, B: 1j * (A @ B @ B - B @ B @ A),
        "i[A^2,B]": lambda A, B: 1j * (A @ A @ B - B @ A @ A), "i[A,BAB]": lambda A, B: 1j * (A @ B @ A @ B - B @ A @ B @ A),
        "{A,i[A,B]}": lambda A, B: 1j * (A @ (A @ B - B @ A) + (A @ B - B @ A) @ A)}
print("k474c: G_anti-Anteile analytischer Kopplungen K(A(x), B(x, sb)), A = C(rho0, pi/12 + 2pi/3 - x), B = N^(pi/6 - x, sb)")
print("  e1 = sigma-ungerade (Achse 0/180 Grad), e2 = sigma-gerade (Achse +-90 Grad); Exponent aus x, x/2, x/4 nach Abzug des Wertes bei x = 0")
xs = [X, X / 2, X / 4]
for nm, f in CAND.items():
    for sb in (+1, -1):
        A0, B0 = C(rho0, D_TREE), Nhat(np.pi / 6, sb); B0[0, 1] = B0[1, 0] = B0[1, 2] = B0[2, 1] = 0.0
        c0 = np.array(proj(f(A0, B0)))
        cs = [np.array(proj(f(C(rho0, D_TREE - xx), Nhat(np.pi / 6 - xx, sb)))) - c0 for xx in xs]
        ex = [np.log(abs(cs[0][i]) / abs(cs[1][i])) / np.log(2) if abs(cs[1][i]) > 1e-14 else np.nan for i in (0, 1)]
        ex2 = [np.log(abs(cs[1][i]) / abs(cs[2][i])) / np.log(2) if abs(cs[2][i]) > 1e-14 else np.nan for i in (0, 1)]
        print(f"  {nm:12s} sb={sb:+d}: bei x=0 (e1, e2) = ({c0[0]:+.2e}, {c0[1]:+.4f});  Aenderung bei x: e1 {cs[0][0]:+.4e}, e2 {cs[0][1]:+.4e};"
              f"  Exponent e1 {ex[0]:.3f}/{ex2[0]:.3f}, e2 {ex[1]:.3f}/{ex2[1]:.3f}")
# Gegenueber: F3 (Kopien-Ebene) hat e1 ~ x
print("  Kontrolle F3 = -sqrt2 sin x j01 (Kopien-Ebene, Knotenkopie):", ", ".join(f"x={xx:.5f}: e1 {proj(-np.sqrt(2)*np.sin(xx)*j01)[0]:+.5f}, e2 {proj(-np.sqrt(2)*np.sin(xx)*j01)[1]:+.5f}" for xx in xs))
print("  Datenpunkt verlangt e1 : e2 = cos(-30) : sin(-30) = +0.866 : -0.500 (bei sb = +1)")
print("Ende k474c.")
