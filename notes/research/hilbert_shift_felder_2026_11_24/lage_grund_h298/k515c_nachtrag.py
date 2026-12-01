# k515c (H298), nachtraeglich (nach dem ersten Lauf von k515 gestellt): Summenfeld mal Summenstrom, Z_3-Verschiebung der Generationen.
# Aufruf: python3 k515c_nachtrag.py > k515c_out.txt
import itertools
import numpy as np
def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
def basis(i): v = np.zeros(16); v[i] = 1.0; return v
TT = np.array([[mul_rek(basis(i), basis(j)) for j in range(16)] for i in range(16)])
def mul(x, y): return np.tensordot(x, TT, 1).T @ y
e = [basis(i) for i in range(16)]
def u(th, q): return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])
def fields(delta, trip): return [u(2 * np.pi * k / 3 - delta, trip[k]) for k in range(3)]
def comm(x, y): return 0.5 * (mul(x, y) - mul(y, x))
PHI = 0.0395773; D = np.pi / 12
N3 = (e[1], e[2], e[4]); G3 = (e[1], e[2], e[3])
def zw(chi): return (e[1], e[2], np.cos(np.radians(chi)) * e[3] + np.sin(np.radians(chi)) * e[4])
def kern(x): return np.hypot(x[0], x[8])

print("N1 (nachtraeglich): Summenfeld F = U0 + U1 + U2 mal zyklischer Summenstrom J = Y01 + Y12 + Y20")
for name, trip in (("(N)", N3), ("(G)", G3)):
    for dl in (0.0, D, D - PHI, 0.7):
        U = fields(dl, trip); F = sum(U); Jc = comm(U[0], U[1]) + comm(U[1], U[2]) + comm(U[2], U[0])
        p, q = mul(F, Jc), mul(Jc, F)
        print(f"  {name} delta = {np.degrees(dl):7.3f} Grad: |F J| = {np.linalg.norm(p):.3e} (Kernanteil {kern(p):.3f}, Kernwinkel {np.degrees(np.arctan2(p[8], p[0])):+8.2f}), |J F| = {np.linalg.norm(q):.3e}")
print("  alle Vorzeichen: |(a0 U0 + a1 U1 + a2 U2)(b0 Y12 + b1 Y20 + b2 Y01)| = 0 genau fuer (am Baum):")
for name, trip in (("(N)", N3), ("(G)", G3)):
    U = fields(D, trip); Y = [comm(U[1], U[2]), comm(U[2], U[0]), comm(U[0], U[1])]; hits = []
    for a in itertools.product((1, -1), repeat=3):
        if a[0] < 0: continue
        for b in itertools.product((1, -1), repeat=3):
            if b[0] < 0: continue
            if np.linalg.norm(mul(sum(x * y for x, y in zip(a, U)), sum(x * y for x, y in zip(b, Y)))) < 1e-12: hits.append((a, b))
    print(f"     {name}: {len(hits)} von 16 Paaren: {hits}")
print("  Zwischenlagen am Baum: |F J| ueber chi (0 = Gerade, 90 = keine Gerade):")
print("     " + ", ".join(f"{chi}: {np.linalg.norm(mul(sum(fields(D, zw(chi))), comm(fields(D, zw(chi))[0], fields(D, zw(chi))[1]) + comm(fields(D, zw(chi))[1], fields(D, zw(chi))[2]) + comm(fields(D, zw(chi))[2], fields(D, zw(chi))[0]))):.4f}" for chi in (0, 15, 30, 45, 60, 75, 85, 90)))

print("\nN2 (nachtraeglich, Erwartung: fuer beide Lagen vorhanden): Automorphismus, der die Generationen zyklisch verschiebt (U_k -> U_k+1)")
def aut_from_triple(img):
    """lineare Abbildung von O mit e1, e2, e4 -> img; Fortsetzung multiplikativ ueber e3 = e1e2, e5 = e1e4, e6 = e2e4, e7 = e3e4."""
    src = {1: e[1], 2: e[2], 4: e[4]}; dst = {1: img[0], 2: img[1], 4: img[2]}
    for (a, b) in ((1, 2), (1, 4), (2, 4), (3, 4)):
        s = mul(src[a], src[b]); k = int(np.argmax(np.abs(s))); sg = np.sign(s[k]); src[k] = sg * s; dst[k] = sg * mul(dst[a], dst[b])
    P = np.zeros((8, 8)); P[0, 0] = 1
    for k in range(1, 8): P[:, k] = dst[k][:8]
    return P
def W3():                                                # Phase 2 pi/3 auf C^7, Kern fest (H241)
    M = np.eye(16); c, s = np.cos(2 * np.pi / 3), np.sin(2 * np.pi / 3)
    for i in range(1, 8): M[i, i] = c; M[i + 8, i + 8] = c; M[i + 8, i] = s; M[i, i + 8] = -s
    return M
def defect(P):
    return float(np.abs(np.einsum('kc,ijc->ijk', P, TT) - np.einsum('ai,bj,abk->ijk', P, P, TT)).max())
for name, trip, img in (("(N)", N3, (e[2], e[4], e[1])), ("(G)", G3, (e[2], e[3], e[4]))):
    P8 = aut_from_triple(img); P = np.zeros((16, 16)); P[:8, :8] = P8; P[8:, 8:] = P8; A = W3() @ P
    U = fields(D - PHI, trip)
    print(f"  {name}: Defekt der Abbildung in G2: {defect(P):.1e}; mit der Phase 2 pi/3: {defect(A):.1e}; groesster Fehler von A U_k = U_(k+1): {max(np.abs(A @ U[k] - U[(k + 1) % 3]).max() for k in range(3)):.1e}")
print("\nFertig.")
