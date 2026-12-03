"""H390 k618 (B2): Symmetrien der Kanaele M in {J_B, X, J_L, C_B, C_L, C_X} unter U in {e^{tG}, e^{aL8}, e^{aR8}, C16, J_B, X, J_L}.
Vorab: Vorab_H390.md. Aufruf: python3 k618_test_h390.py > k618_out.txt
Konstruktion wie ../ein_kompensator_messung_h389/k617_test_h389.py (Sedenionen, L8, R8, C16, J_B = L8.C16, X = R8.C16, J_L = L8^-1 R8,
G = -L8/2 - R8; reelle 16x16-Matrizen, reelles Skalarprodukt). Klein-Gruppe K = {1, J_B, X, J_L}.
Invariant: ||U^T M U - M|| < tol. Kovariant: U^T M U liegt im reellen Span K (Projektionsrest < tol), aber nicht invariant. Sonst gebrochen."""
import numpy as np
from scipy.linalg import expm
nrm = np.linalg.norm
N = 16; KER = [0, 8]; TOL = 1e-9
def conj(x):
    y = -x.copy(); y[0] = x[0]; return y
def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])
E = np.eye(N); I = np.eye(N)
L = lambda i: np.array([mul(E[i], E[k]) for k in range(N)]).T
R = lambda i: np.array([mul(E[k], E[i]) for k in range(N)]).T
L8, R8 = L(8), R(8); L8i = np.linalg.inv(L8)
G = -0.5 * L8 - R8
C16 = np.diag([1.0] * 8 + [-1.0] * 8)
JB = L8 @ C16; X = R8 @ C16; JL = L8i @ R8
CB, CL, CX = (I + JB) / 2, (I + JL) / 2, (I + X) / 2
Kb = lambda M: M[np.ix_(KER, KER)]
print("Rechnung: reelle 16x16-Matrizen, reelles Skalarprodukt; J_B = L8.C16, X = R8.C16, J_L = L8^-1 R8, G = -L8/2 - R8.")
print("Konstruktion: ||L8^2+1|| %.1e; ||R8^2+1|| %.1e; ||J_B^2-1|| %.1e; ||X^2-1|| %.1e; ||J_L^2-1|| %.1e; ||X - J_B J_L|| %.1e; ||J_B-J_B^T|| %.1e; ||X-X^T|| %.1e; ||J_L-J_L^T|| %.1e" % (
    nrm(L8 @ L8 + I), nrm(R8 @ R8 + I), nrm(JB @ JB - I), nrm(X @ X - I), nrm(JL @ JL - I), nrm(X - JB @ JL), nrm(JB - JB.T), nrm(X - X.T), nrm(JL - JL.T)))
print("G, L8, R8 antisymmetrisch (=> e^{..} orthogonal): %.1e %.1e %.1e" % (nrm(G + G.T), nrm(L8 + L8.T), nrm(R8 + R8.T)))
print("Kernbloecke (e0,e8): J_B =", np.round(Kb(JB), 12).tolist(), "X =", np.round(Kb(X), 12).tolist(), "J_L =", np.round(Kb(JL), 12).tolist(), "G =", np.round(Kb(G), 12).tolist(), "L8 =", np.round(Kb(L8), 12).tolist(), "R8 =", np.round(Kb(R8), 12).tolist())
Pker = np.zeros((N, N)); Pker[0, 0] = Pker[8, 8] = 1
print("Kern invariant unter G, L8, R8, C16, J_B, X, J_L:", [bool(nrm(M @ Pker - Pker @ M @ Pker) < TOL) for M in (G, L8, R8, C16, JB, X, JL)])

# ---- Kommutator-Tabelle
print("\n=== Kommutator/Antikommutator (Frobenius-Norm) ===")
gens = {"G": G, "L8": L8, "R8": R8}
chs3 = {"J_B": JB, "X": X, "J_L": JL}
print(f"{'':6s}" + "".join(f"{g:>26s}" for g in gens))
for mn, M in chs3.items():
    row = f"{mn:6s}"
    for gn, A in gens.items():
        c = nrm(M @ A - A @ M); a = nrm(M @ A + A @ M)
        row += f"   [,]={c:8.3e} {{,}}={a:8.3e}"
    print(row)
for mn, M in chs3.items():
    for gn, A in gens.items():
        c = nrm(M @ A - A @ M); a = nrm(M @ A + A @ M)
        print(f"  {mn} / {gn}: " + ("VERTAUSCHT" if c < TOL else ("ANTIVERTAUSCHT" if a < TOL else "weder noch")))
# stetige Symmetrie: Kommutante in span{L8,R8} (G liegt darin)
print("Stetige Symmetrie des Kanals: Erzeuger A = a L8 + b R8 (enthaelt G), Bedingung [M, A] = 0:")
for mn, M in chs3.items():
    Cm = np.column_stack([(M @ B - B @ M).ravel() for B in (L8, R8)])
    sv = np.linalg.svd(Cm, compute_uv=False)
    _, s, Vt = np.linalg.svd(Cm)
    null = [Vt[k].round(6).tolist() for k in range(2) if s[k] < 1e-9]
    print(f"   {mn}: Singulaerwerte {np.round(sv, 6).tolist()} -> Nullraum (a,b) {null if null else 'nur 0: keine stetige Symmetrie in span{L8,R8}'}")
# Erweitert: alle antisymmetrischen 16x16 Erzeuger A mit [M,A]=0 (Dimension der Kommutante so(16) von M)
def comm_dim_so16(M):
    idx = [(i, j) for i in range(N) for j in range(i + 1, N)]
    cols = []
    for (i, j) in idx:
        A = np.zeros((N, N)); A[i, j] = 1; A[j, i] = -1
        cols.append((M @ A - A @ M).ravel())
    s = np.linalg.svd(np.column_stack(cols), compute_uv=False)
    return int(np.sum(s < 1e-9))
print("Dimension der Kommutante in so(16) (alle antisymmetrischen A mit [M,A]=0; Kontrolle, nicht auf die Kandidaten beschraenkt):",
      {mn: comm_dim_so16(M) for mn, M in chs3.items()}, "(J_B, X: Spur 0, Eigenraeume 8+8: so(8)+so(8) = 56; J_L: Spur ", np.trace(JL), " -> Eigenraeume 2+14: so(2)+so(14) = 92)")

# ---- Symmetrien
t0, tg, al = 0.37, 1.234, 0.41
Us = [("e^{tG} t=0.37", expm(t0 * G)), ("e^{tG} t=1.234", expm(tg * G)), ("e^{aL8} a=0.41", expm(al * L8)), ("e^{aR8} a=0.41", expm(al * R8)),
      ("C16", C16), ("J_B", JB), ("X", X), ("J_L", JL)]
chans = [("J_B", JB), ("X", X), ("J_L", JL), ("C_B=(1+J_B)/2", CB), ("C_L=(1+J_L)/2", CL), ("C_X=(1+X)/2", CX)]
print("\nOrthogonalitaet der U: " + ", ".join(f"{n}: {nrm(U.T @ U - I):.1e}" for n, U in Us))
def project(M, basis):
    A = np.column_stack([B.ravel() for B in basis])
    c, *_ = np.linalg.lstsq(A, M.ravel(), rcond=None)
    return c, nrm(A @ c - M.ravel())
KL = [I, JB, X, JL]; KLk = [Kb(B) for B in KL]
Kg = np.array(["1", "J_B", "X", "J_L"])
def classify(M, U, basis, trunc):
    Mt = U.T @ M @ U if not trunc else U.T @ M @ U
    r_inv = nrm(Mt - M)
    c, r_proj = project(Mt, basis)
    if r_inv < TOL: return "invariant", r_inv, r_proj, c
    if r_proj < TOL: return "kovariant", r_inv, r_proj, c
    return "gebrochen", r_inv, r_proj, c
res = {}
for space, basis, sel in (("S (16x16)", KL, lambda M: M), ("Kern (2x2, e0,e8)", KLk, Kb)):
    print(f"\n=== Klassifikation auf {space}; Span = reeller Span der Klein-Gruppe {{1,J_B,X,J_L}} (auf dem Kern: der entsprechenden 2x2-Bloecke, dort 2-dimensional) ===")
    for cn, M in chans:
        for un, U in Us:
            Mm, Uu = sel(M), sel(U)
            cl, ri, rp, c = classify(Mm, Uu, basis, False)
            res[(space, cn, un)] = cl
            cs = "; ".join(f"{k}:{v:+.4f}" for k, v in zip(Kg, c) if abs(v) > 1e-9) if rp < TOL else "-"
            print(f"  {cn:14s} unter {un:15s}: ||U^T M U - M|| = {ri:9.3e}; Projektionsrest auf Span = {rp:9.3e}; Koeff = [{cs}]  => {cl}")
print("\n=== Tabelle C (Kanal x Symmetrie): S / Kern ===")
hdr = [u[0] for u in Us]
print(f"{'Kanal':14s}" + "".join(f"{h:>20s}" for h in hdr))
for cn, _ in chans:
    print(f"{cn:14s}" + "".join(f"{res[('S (16x16)', cn, h)][:4]}/{res[('Kern (2x2, e0,e8)', cn, h)][:4]}".rjust(20) for h in hdr))
print("(inva = invariant, kova = kovariant, gebr = gebrochen)")

# ---- Kern: Drehwinkel
print("\n=== Kern: Wirkung von e^{tG}, e^{aL8}, e^{aR8} als Drehung ===")
def ang(U2): return np.degrees(np.arctan2(U2[1, 0], U2[0, 0]))
for nm, A in (("G", G), ("L8", L8), ("R8", R8)):
    print(f"  Kernblock {nm}:", np.round(Kb(A), 12).tolist(), "Eigenwerte", np.round(np.linalg.eigvals(Kb(A)), 9).tolist())
for t in (0.1, 0.37, 1.0, np.pi / 3, 2 * np.pi / 3):
    U2 = Kb(expm(t * G)); print(f"  t = {t:.6f}: Drehwinkel e^{{tG}} auf Kern = {ang(U2):+.6f} Grad = {np.radians(ang(U2)):+.6f} rad; Verhaeltnis zu t = {np.radians(ang(U2))/t:+.6f}; det = {np.linalg.det(U2):.6f}; orthogonal {nrm(U2.T@U2-np.eye(2)):.1e}")
for a in (0.1, 0.41, 1.0):
    for nm, A in (("L8", L8), ("R8", R8)):
        U2 = Kb(expm(a * A)); print(f"  a = {a}: Drehwinkel e^{{a{nm}}} auf Kern = {np.radians(ang(U2)):+.6f} rad (Verhaeltnis zu a = {np.radians(ang(U2))/a:+.6f})")
print("\nKern: <z,M z> entlang z(t) = e^{tG} z0, z0 = (cos 45, sin 45) (e0,e8-Koordinaten); Quartik-Gewicht <z,J_B z>^2")
z0 = np.array([1.0, 1.0]) / np.sqrt(2)
ts = np.linspace(0, 2 * np.pi / 3 * 1.0, 9)
print("   t          theta(t)[Grad]   <J_B>        <J_B>^2      <X>         <J_L>       <C_B>   (analytisch: <J_B> = sin 2theta, theta(t) = 45 Grad - 1.5 t rad)")
vals = []
for t in list(ts):
    z = Kb(expm(t * G)) @ z0
    th = np.degrees(np.arctan2(z[1], z[0]))
    jb, xx, jl, cb = z @ Kb(JB) @ z, z @ Kb(X) @ z, z @ Kb(JL) @ z, z @ Kb(CB) @ z
    vals.append(jb ** 2)
    print(f"   {t:8.5f}  {th:+10.4f}      {jb:+.6f}   {jb**2:.6f}   {xx:+.6f}   {jl:+.6f}   {cb:.6f}")
tt = np.linspace(0, 10, 2001)
q = np.array([(lambda z: (z @ Kb(JB) @ z) ** 2)(Kb(expm(t * G)) @ z0) for t in tt]); lj = np.array([(lambda z: z @ Kb(JL) @ z)(Kb(expm(t * G)) @ z0) for t in tt])
print(f"   t in [0,10] (2001 Punkte): <J_B>^2 min {q.min():.6f}, max {q.max():.6f} -> {'konstant' if q.max()-q.min() < 1e-9 else 'OSZILLIEREND'}; <J_L> min {lj.min():.6f}, max {lj.max():.6f} -> {'konstant' if lj.max()-lj.min() < 1e-9 else 'oszillierend'}")
print(f"   Vergleich mit cos^2(3t) (analytisch, falls Rate 3/2 und Start 45): max Abweichung {np.abs(q - np.cos(3*tt)**2).max():.2e}")
q2 = np.array([(lambda z: (z @ Kb(JB) @ z) ** 2)(Kb(expm(a * L8)) @ z0) for a in tt])
print(f"   e^{{aL8}} z0: <J_B>^2 min {q2.min():.6f}, max {q2.max():.6f} -> {'konstant' if q2.max()-q2.min() < 1e-9 else 'OSZILLIEREND'}; Abweichung von cos^2(2a) (theta -> theta + a): {np.abs(q2 - np.cos(2*tt)**2).max():.2e}")
q3 = np.array([(lambda z: (z @ Kb(JB) @ z) ** 2)(Kb(expm(a * R8)) @ z0) for a in tt])
print(f"   e^{{aR8}} z0: <J_B>^2 min {q3.min():.6f}, max {q3.max():.6f} -> {'konstant' if q3.max()-q3.min() < 1e-9 else 'OSZILLIEREND'}")
# Periode: <J_B>^2 = cos^2(3t) -> Periode pi/3; vollstaendige Drehung 2pi/3
print(f"   Periode von <J_B>^2 unter e^{{tG}}: pi/3 = {np.pi/3:.6f} (cos^2(3t)); Kern-Drehung e^{{tG}} ist periodisch mit 2pi/3 = {2*np.pi/3:.6f}: Kern-Block bei t=2pi/3 = {np.round(Kb(expm(2*np.pi/3*G)),9).tolist()}")
# Auf S: Fluss von G auf ganz S: ist e^{tG} periodisch?
for t in (2 * np.pi / 3, 4 * np.pi / 3, 2 * np.pi):
    print(f"   Auf S: ||e^{{tG}} - 1|| bei t = {t:.5f}: {nrm(expm(t*G) - I):.3e}")
# Quartik Ableitung: V_B(theta) = -<z,J_B z>^2 entlang Fluss; Hesse in theta bei 45 grad ist +8; unter e^{tG} verschiebt sich das Minimum
print("   Kern-Quartik V_B(theta) = -sin^2(2 theta): Minimum bei 45 Grad; e^{tG} dreht theta -> theta - 1.5 t (rad), also <J_B>^2 = cos^2(3t): die Quartik des J_B-Kanals ist NICHT invariant; invariant nur unter der diskreten Untergruppe t = k*pi/3 (Periode von sin^2 2theta).")
print("\nFERTIG")
