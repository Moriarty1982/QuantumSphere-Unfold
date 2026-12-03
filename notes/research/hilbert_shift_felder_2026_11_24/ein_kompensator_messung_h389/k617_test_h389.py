"""H389 k617: Ist der Kompensator ein Objekt (J_B = L8.C16 und J_L = L8^-1 R8 als zwei Ablesungen)? Vorab: Vorab_H389.md.
Aufruf: python3 k617_test_h389.py > k617_out.txt
Konstruktion wie ../kompensator_j_lesart_h388/k616_test_h388.py: Sedenionen (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)), e8 = Einheit Nr. 8,
L8, R8, C16 = diag(1^8,-1^8) (Konjugation), J_B = L8.C16, J_L = L8^-1 R8, G = -L8/2 - R8, Kern = span{e0,e8}.
HINWEIS: J_B ist antilinear bzgl. i := L8, auf dem reellen R^16 aber eine reelle 16x16-Matrix. Alles hier ist rein reell auf R^16 gerechnet;
Gewichte <psi, M psi> mit dem REELLEN Skalarprodukt psi^T M psi. (Keine komplexe Sesquilinearform.)"""
import numpy as np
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
LB = [np.array([mul(E[i], E[k]) for k in range(N)]).T for i in range(N)]
RB = [np.array([mul(E[k], E[i]) for k in range(N)]).T for i in range(N)]
L8, R8 = LB[8], RB[8]; L8i = np.linalg.inv(L8)
G = -0.5 * L8 - R8
C16 = np.diag([1.0] * 8 + [-1.0] * 8)
JB = L8 @ C16
JL = L8i @ R8
CB, CL = (I + JB) / 2, (I + JL) / 2
Pker = np.zeros((N, N)); Pker[0, 0] = Pker[8, 8] = 1
Kb = lambda M: M[np.ix_(KER, KER)]
sx = np.array([[0, 1], [1, 0.]])
print("Rechnung: reelle 16x16-Matrizen auf R^16, reelles Skalarprodukt (J_B antilinear bzgl. i = L8, hier nur als reelle Matrix).")
print("Konstruktion: L8^2+1: %.1e; [L8,R8]: %.1e; J_B^2-1: %.1e; J_L^2-1: %.1e; J_B sym: %.1e; J_L sym: %.1e" % (
    nrm(L8 @ L8 + I), nrm(L8 @ R8 - R8 @ L8), nrm(JB @ JB - I), nrm(JL @ JL - I), nrm(JB - JB.T), nrm(JL - JL.T)))
print("Kernbloecke (e0,e8): J_B =", np.round(Kb(JB), 12).tolist(), "; J_L =", np.round(Kb(JL), 12).tolist(), "; G =", np.round(Kb(G), 12).tolist(), "; C16 =", np.round(Kb(C16), 12).tolist())
print("Kern invariant unter J_B, J_L, G, L8: ", [nrm(M @ Pker - Pker @ M @ Pker) < TOL for M in (JB, JL, G, L8)])

def eigcount(M):
    w = np.linalg.eigvals(M)
    return int(np.sum(np.abs(w - 1) < 1e-7)), int(np.sum(np.abs(w + 1) < 1e-7)), int(len(w) - np.sum(np.abs(w - 1) < 1e-7) - np.sum(np.abs(w + 1) < 1e-7))

# ================= Teil A
print("\n=== Teil A ===")
for nm, M in (("J_B", JB), ("J_L", JL)):
    print(f"{nm}: Eigenwerte (+1,-1,andere) = {eigcount(M)}; Spur = {np.trace(M):.6f}; ||[J,L8]|| = {nrm(M @ L8 - L8 @ M):.3e}; ||{{J,L8}}|| = {nrm(M @ L8 + L8 @ M):.3e} -> "
          + ("linear (bzgl. L8)" if nrm(M @ L8 - L8 @ M) < TOL else ("antilinear (bzgl. L8)" if nrm(M @ L8 + L8 @ M) < TOL else "weder noch")))

# ================= Teil B1
print("\n=== Teil B1 ===")
Com = JB @ JL - JL @ JB
X = JB @ JL; Y = JL @ JB
print(f"||[J_B,J_L]|| = {nrm(Com):.6e}; ||J_B J_L - J_L J_B||_max = {np.abs(Com).max():.3e}")
print(f"X = J_B.J_L: ||X^2-1|| = {nrm(X @ X - I):.3e}; X^2 = 1: {nrm(X @ X - I) < TOL}; X symmetrisch: {nrm(X - X.T) < TOL}; X orthogonal: {nrm(X @ X.T - I) < TOL}; Spur X = {np.trace(X):.6f}")
print(f"Eigenwerte X (+1,-1,andere) = {eigcount(X)}; Spektrum gerundet: {sorted(set(np.round(np.linalg.eigvals(X), 6).tolist()), key=lambda c:(c.real,c.imag))}")
print(f"||[X,L8]|| = {nrm(X @ L8 - L8 @ X):.3e}; ||{{X,L8}}|| = {nrm(X @ L8 + L8 @ X):.3e}")
print(f"Y = J_L.J_B: ||X - Y|| = {nrm(X - Y):.3e}; ||Y - X^-1|| = {nrm(Y - np.linalg.inv(X)):.3e}; ||Y - X^T|| = {nrm(Y - X.T):.3e}; ||Y + X|| = {nrm(Y + X):.3e}")
G23 = 2 * G / 3
cand = {"1": I, "C16": C16, "L8": L8, "L8^-1": L8i, "R8": R8, "R8^-1": np.linalg.inv(R8), "L8.R8": L8 @ R8, "R8.L8": R8 @ L8, "L8^-1.R8 (=J_L)": JL,
        "L8.R8^-1": L8 @ np.linalg.inv(R8), "R8.C16": R8 @ C16, "C16.R8": C16 @ R8, "L8^-1.C16 (=-J_B)": L8i @ C16, "L8.C16 (=J_B)": JB, "C16.L8": C16 @ L8,
        "R8^-1.C16": np.linalg.inv(R8) @ C16, "C16.L8^-1.R8 ": C16 @ JL, "J_L.C16": JL @ C16, "2G/3": G23, "(2G/3)^-1": np.linalg.inv(G23), "(2G/3)^2": G23 @ G23,
        "G.C16": G23 @ C16, "C16.(2G/3)": C16 @ G23, "L8.G": L8 @ G23, "Pker": Pker, "2Pker-1": 2 * Pker - I, "J_B.Pker": JB @ Pker, "L8.Pker": L8 @ Pker}
res = []
for nm, M in cand.items():
    res.append((min(nrm(X - M), nrm(X + M)), nm, 1 if nrm(X - M) <= nrm(X + M) else -1))
res.sort()
print("Vergleich X mit Bestandsoperationen (Rest = min ||X -+ M||, sortiert):")
for r, nm, s in res[:10]: print(f"   {nm:22s} Vorzeichen {s:+d}  Rest {r:.3e}")
ident = [(nm, s, r) for r, nm, s in res if r < TOL]
print("Identitaet X = +-Bestandsoperation (Rest < 1e-9):", ident if ident else "KEINE")
# nichttriviale Struktur von X
print(f"X auf Kern: {np.round(Kb(X), 12).tolist()}; X = J_B J_L; J_B(Kern)=sx, J_L(Kern)=1 -> X|Kern = sx")
print(f"||X - J_B Pker - J_B(1-Pker)J_L(1-Pker)|| und X auf Richtungen: Block Rang(X - (J_B Pker + (1-Pker) X (1-Pker))) = {np.linalg.matrix_rank(X - (JB @ Pker + (I - Pker) @ X @ (I - Pker)), tol=1e-9)}")
# Gruppe
def gen_group(gens, limit=5000):
    key = lambda M: tuple(np.round(M, 6).ravel().tolist())
    els = {key(I): I.copy()}; frontier = [I.copy()]
    while frontier:
        new = []
        for A in frontier:
            for g in gens:
                B = A @ g; k = key(B)
                if k not in els:
                    els[k] = B; new.append(B)
                    if len(els) > limit: return None
        frontier = new
    return list(els.values())
def order(M, lim=100):
    P = M.copy()
    for k in range(1, lim + 1):
        if nrm(P - I) < TOL: return k
        P = P @ M
    return None
grp = gen_group([JB, JL])
print(f"Ordnung von J_B.J_L = {order(X)}; Ordnung J_B = {order(JB)}, J_L = {order(JL)}; Ordnung J_L.J_B = {order(Y)}")
print(f"Ordnung der von J_B, J_L erzeugten Gruppe: {len(grp) if grp else '> 5000'}")
if grp:
    print("   abelsch:", all(nrm(A @ B - B @ A) < TOL for A in grp for B in grp), "; Zentrum enthaelt -1:", any(nrm(A + I) < TOL for A in grp))
    print("   Elementordnungen:", sorted({order(A) for A in grp}))
Xr = X
print(f"X vs -1 und andere: ||X + 1|| = {nrm(X + I):.3e}, ||X - 1|| = {nrm(X - I):.3e}")

# ================= Teil B2
print("\n=== Teil B2 (reelles Skalarprodukt, ||psi|| = 1) ===")
rng = np.random.default_rng(617)
def unit(v): return v / nrm(v)
def stat(psi):
    psi = unit(psi); d = nrm(CB @ psi - CL @ psi); w = abs(psi @ CB @ psi - psi @ CL @ psi); return d, w, psi @ CB @ psi, psi @ CL @ psi
rowsB2 = []
def cls(name, states, show_each=False):
    S = [stat(p) for p in states]
    dm = max(s[0] for s in S); wm = max(s[1] for s in S)
    rowsB2.append((name, len(S), dm, wm))
    print(f"{name:42s} n={len(S):4d}  max||C_B psi - C_L psi|| = {dm:.6e}   max|<C_B>-<C_L>| = {wm:.6e}" + ("   => " + ("gleich" if dm < TOL and wm < TOL else "verschieden")))
    if show_each:
        for p, s in zip(states, S): print(f"      <psi,C_B psi> = {s[2]:.6f}; <psi,C_L psi> = {s[3]:.6f}")
e = lambda *idx: sum(E[i] * c for i, c in idx)
s2 = 1 / np.sqrt(2)
cls("Kern 45 (e0+e8)/sqrt2", [e((0, s2), (8, s2))], True)
cls("Kern -45 (e0-e8)/sqrt2", [e((0, s2), (8, -s2))], True)
cls("e0", [E[0]], True); cls("e8", [E[8]], True)
print("G auf Kern:", np.round(Kb(G), 12).tolist(), "; G^2 auf Kern:", np.round(Kb(G @ G), 12).tolist(), "; Eigenwerte G|Kern:", np.round(np.linalg.eigvals(Kb(G)), 9).tolist(),
      "-> G wirkt als Drehung (1.5 * 90 Grad), KEINE reellen Eigenvektoren; G^2 = -2.25 * 1 auf Kern, jeder Vektor Eigenvektor von G^2")
w, V = np.linalg.eig(Kb(G)); gst = []
for k in range(2):
    v = V[:, k]; re, im = v.real, v.imag
    for u in (re, im):
        if nrm(u) > 1e-9: gst.append(np.array([u[0], 0, 0, 0, 0, 0, 0, 0, u[1]] + [0] * 7))
print("   Real-/Imaginaerteile der komplexen G-Eigenvektoren (Kern, e0/e8-Koordinaten):", [np.round(g[[0, 8]], 6).tolist() for g in gst])
cls("Kern: Re/Im der komplexen G-Eigenvektoren", gst)
# T-feste reelle
Tst = []
for _ in range(200):
    p = np.zeros(16); p[:8] = rng.normal(size=8); Tst.append(p)
cls("T-fest (C16 psi = psi), 200 Stichproben", Tst)
print("   Kontrolle C16 psi = psi:", max(nrm(C16 @ unit(p) - unit(p)) for p in Tst) < TOL)
dirs = [i for i in range(16) if i not in KER]
cls("Richtungen e1..e7, e9..e15", [E[i] for i in dirs])
cls("   davon e1..e7 (T-fest)", [E[i] for i in range(1, 8)]); cls("   davon e9..e15 (T-anti-fest)", [E[i] for i in range(9, 16)])
cls("Zufall auf S (Kontrolle), 500", [rng.normal(size=16) for _ in range(500)])
print("Frame-Zustaende R, M, T, P auf dem Doublet: J_L dort nicht definiert (H388, nur Kern-Einschraenkung = Einheit als Fortsetzung); nicht gerechnet, ausgewiesen.")
p45 = unit(e((0, 1), (8, 1)))
print(f"Kern-45: Gewicht <psi,C_B psi> = {p45 @ CB @ p45:.12f}; <psi,C_L psi> = {p45 @ CL @ p45:.12f}; <psi,J_B psi> = {p45 @ JB @ p45:.12f}; <psi,J_L psi> = {p45 @ JL @ p45:.12f}; "
      f"C_B psi = psi: {nrm(CB @ p45 - p45) < TOL}; C_L psi = psi: {nrm(CL @ p45 - p45) < TOL}")
pm45 = unit(e((0, 1), (8, -1)))
print(f"Kern-(-45): <psi,C_B psi> = {pm45 @ CB @ pm45:.12f}; <psi,C_L psi> = {pm45 @ CL @ pm45:.12f}; C_B psi = {np.round((CB @ pm45)[KER], 9).tolist()}, C_L psi = {np.round((CL @ pm45)[KER], 9).tolist()}")

# ================= Teil B3
print("\n=== Teil B3: ||P C_B P - P C_L P|| ===")
P45 = np.outer(p45, p45); Pm45 = np.outer(pm45, pm45)
# span{psi45, L8 psi45}
Q = np.column_stack([p45, L8 @ p45]); Qo, _ = np.linalg.qr(Q); Pcx = Qo @ Qo.T
print(f"   span{{psi45, L8 psi45}}: Rang = {np.linalg.matrix_rank(Q, tol=1e-9)}; Projektor gleich Pker: {nrm(Pcx - Pker) < TOL}")
PHC_ker = Pker @ (I + JB) @ Pker / 2      # (1+j)/2 mit j = J_B|Kern = sigma_x, 0 ausserhalb des Kerns eingebettet
PHC_ker_m = Pker @ (I - JB) @ Pker / 2
print(f"   HC-Projektor (j := J_B|Kern = sigma_x auf dem Kern): P_HC = Pker (1+J_B)/2 Pker = Strahl-45 Projektor: {nrm(PHC_ker - P45) < TOL}; Rang {np.linalg.matrix_rank(PHC_ker, tol=1e-9)}  (j wird mit J_B|Kern identifiziert, Annahme)")
Plist = [("Pker", Pker), ("C_B", CB), ("C_L", CL), ("Port (1+C16)/2", (I + C16) / 2), ("Port (1-C16)/2", (I - C16) / 2), ("A_B = (1-J_B)/2", (I - JB) / 2), ("A_L = (1-J_L)/2", (I - JL) / 2),
         ("P45 (Strahl (e0+e8)/sqrt2)", P45), ("P-45 (Strahl (e0-e8)/sqrt2)", Pm45), ("span{psi45,L8 psi45} (= Kern)", Pcx), ("HC (1+j)/2, j=sx auf Kern", PHC_ker), ("HC (1-j)/2, j=sx auf Kern", PHC_ker_m)]
B3 = []
for nm, P in Plist:
    d = nrm(P @ CB @ P - P @ CL @ P); B3.append((nm, d))
    print(f"   P = {nm:34s} Rang {np.linalg.matrix_rank(P, tol=1e-9):2d}: ||P C_B P - P C_L P|| = {d:.6e} -> {'gleich' if d < TOL else 'verschieden'}")
print("   Zusatz: P C_B P und P C_L P auf Kern (Pker): C_B|Kern =", np.round(Kb(CB), 9).tolist(), "; C_L|Kern =", np.round(Kb(CL), 9).tolist())
print(f"   Zusatz: (P45 C_B P45 = {p45 @ CB @ p45:.9f} P45; P45 C_L P45 = {p45 @ CL @ p45:.9f} P45)")

# ================= Teil C
print("\n=== Teil C: induzierte Quartiken auf dem Kern, z = r(cos t, sin t), r = 1, V_M(t) = -g <z,M z>^2 (rohe M, g = 1; HS-normiert: Faktor 1/||M_Kern||_HS^2) ===")
t0 = np.pi / 4; h = 1e-4
def zq(M, t):
    z = np.array([np.cos(t), np.sin(t)]); return z @ M @ z
chan = [("{J_B}", Kb(JB)), ("{J_L}", Kb(JL)), ("{C_B}", Kb(CB)), ("{C_L}", Kb(CL))]
for nm, M in chan:
    V = lambda t, M=M: -zq(M, t) ** 2
    v0 = V(t0); d1 = (V(t0 + h) - V(t0 - h)) / (2 * h); d2 = (V(t0 + h) - 2 * v0 + V(t0 - h)) / h ** 2
    hs = np.sum(M * M)
    print(f"   Kanal {nm:6s}: V(45) = {v0:+.9f}; V' = {d1:+.3e}; V'' = {d2:+.6f} (Differenzen h=1e-4);  ||M_Kern||_HS^2 = {hs:.3f}: V/HS = {v0/hs:+.6f}, V''/HS = {d2/hs:+.6f}")
print("   analytisch: <z,J_B z> = sin 2t -> V_B = -sin^2 2t: V(45) = -1, V' = 0, V'' = +8 (Minimum bei 45 Grad); <z,J_L z> = 1 -> V_L = -1 flach; <C_B> = (1+sin 2t)/2 -> V = -(1+sin 2t)^2/4, V'' = +4; <C_L> = 1 -> flach")
print("\nFERTIG")
