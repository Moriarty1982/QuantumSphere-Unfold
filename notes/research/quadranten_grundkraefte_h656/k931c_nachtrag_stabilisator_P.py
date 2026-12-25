#!/usr/bin/env python3
"""k931c (H656, Nachtrag nach der Rechnung, nicht Teil des Urteils): Typ der Stabilisator-Algebra des Lichtpunkts P."""
import itertools
import numpy as np

L = np.zeros((3, 3, 3))
for i, j, k in itertools.permutations(range(3)):
    L[i, j, k] = -np.linalg.det(np.eye(3)[[i, j, k]])
z = np.array([1, 1j, 0])
# Erzeuger als reelle 6x6-Matrizen auf (Re z, Im z): 3 Drehungen, 3 Schuebe, Dualitaet
def real(Mc):
    return np.block([[Mc.real, -Mc.imag], [Mc.imag, Mc.real]])
gens = [real(L[i].astype(complex)) for i in range(3)] + [real(1j * L[i]) for i in range(3)] + [real(1j * np.eye(3))]
v = np.concatenate([z.real, z.imag])
A = np.array([g @ v for g in gens]).T
_u, _s, _vt = np.linalg.svd(A)
N = _vt[int((_s > 1e-10).sum()):].T
stab = [sum(c * g for c, g in zip(N[:, k], gens)) for k in range(N.shape[1])]
print(f"c_stab_P_dim = {len(stab)}")
vec = lambda Mx: Mx.ravel()
B = np.array([vec(s) for s in stab]).T
comm = [stab[a] @ stab[b] - stab[b] @ stab[a] for a in range(len(stab)) for b in range(a + 1, len(stab))]
C = np.array([vec(c) for c in comm]).T
print(f"c_abgeschlossen_rest = {np.linalg.norm(C - B @ np.linalg.lstsq(B, C, rcond=None)[0]):.2e}")
d1 = np.linalg.matrix_rank(C, tol=1e-10)
print(f"c_abgeleitete_algebra_dim = {d1}")
# zweite abgeleitete Algebra
if d1:
    U, S, _ = np.linalg.svd(C, full_matrices=False)
    basis = [U[:, k].reshape(6, 6) for k in range(d1)]
    comm2 = [basis[a] @ basis[b] - basis[b] @ basis[a] for a in range(d1) for b in range(a + 1, d1)]
    d2 = np.linalg.matrix_rank(np.array([vec(c) for c in comm2]).T, tol=1e-10) if comm2 else 0
else:
    d2 = 0
print(f"c_zweite_abgeleitete_dim = {d2}")
# Killing-Form
co = np.linalg.lstsq(B, C, rcond=None)[0]
n = len(stab)
f = np.zeros((n, n, n)); idx = 0
for a in range(n):
    for b in range(a + 1, n):
        f[a, b] = co[:, idx]; f[b, a] = -co[:, idx]; idx += 1
ad = [f[a].T for a in range(n)]
K = np.array([[np.trace(ad[a] @ ad[b]) for b in range(n)] for a in range(n)])
print(f"c_killing_rang = {np.linalg.matrix_rank(K, tol=1e-10)}")
print("c_killing_eigenwerte = " + ", ".join(f"{e:.4f}" for e in sorted(np.linalg.eigvalsh(K))))
print("# su(2) haette abgeleitete Dimension 3 und Killing-Rang 3 (negativ definit).")
