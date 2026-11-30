"""k517 (Test H300): Die zwei Bilder der Generationen zusammenfuehren (drei Richtungen H293, ein Feld mit drei Kopien H247).
Vorab: Vorab_H300_Bilder_Zusammen.md (Commit c78bb07). Sedenionen wie k515/k516.
Aufruf aus diesem Ordner: python3 k517_test_h300.py > k517_out.txt
"""
import itertools
import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize

def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
def basis(i): v = np.zeros(16); v[i] = 1.0; return v
e = [basis(i) for i in range(16)]
TT = np.array([[mul_rek(e[i], e[j]) for j in range(16)] for i in range(16)])
def mul(x, y): return np.tensordot(x, TT, 1).T @ y
def Lm(x): return np.tensordot(x, TT, 1).T
def Rm(x): return np.einsum('ijk,j->ki', TT, x)
def u(th, q): return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])
def cross(a, b): return 0.5 * (mul(a, b) - mul(b, a))
def unit(v): return v / np.linalg.norm(v)
def phi3(a, b, c): return float(np.dot(cross(a, b), c))
def idx(v): k = int(np.argmax(np.abs(v))); return k, int(np.sign(v[k]))
def o8(a, b): return mul(np.concatenate([a, np.zeros(8)]), np.concatenate([b, np.zeros(8)]))[:8]
PHI = 0.0395773407; DI = np.pi / 12; DS = DI - PHI
k12, s12 = idx(mul(e[1], e[2]))
N3 = (e[1], e[2], e[4]); G3 = (e[1], e[2], s12 * e[k12])
EDGES = [(0, 1), (1, 2), (0, 2)]
def fields(delta, trip): return [u(2 * np.pi * k / 3 - delta, trip[k]) for k in range(3)]
def currents(U): return [cross(U[a], U[b]) for (a, b) in EDGES]
def aut_defect(P16): return float(np.abs(np.einsum('kc,ijc->ijk', P16, TT) - np.einsum('ai,bj,abk->ijk', P16, P16, TT)).max())
def both(P8): P = np.zeros((16, 16)); P[:8, :8] = P8; P[8:, 8:] = P8; return P
def rot(d):
    """Phase e^{I d} auf den Richtungen: u(th, q) -> u(th + d, q); Kern fest."""
    M = np.eye(16)
    for i in range(1, 8):
        M[i, i] = np.cos(d); M[i + 8, i + 8] = np.cos(d); M[i + 8, i] = np.sin(d); M[i, i + 8] = -np.sin(d)
    return M
Imat = rot(np.pi / 2) - np.diag([1.0 if i in (0, 8) else 0.0 for i in range(16)])
Gm = -0.5 * Lm(e[8]) - Rm(e[8])
PSI = rot(2 * np.pi / 3)
def frame(n0, n1, m):
    q = o8(n0, n1); return np.array([e[0][:8], n0, n1, q, m, o8(n0, m), o8(n1, m), o8(q, m)])
def autom(src, dst):
    """Oktonion-Automorphismus, der das Erzeuger-Tripel src auf dst abbildet (beide: orthonormal, drittes senkrecht auf dem Produkt)."""
    return frame(*dst).T @ frame(*src)
rng = np.random.default_rng(517)
print("=" * 110); print("H300 (k517)  Die zwei Bilder der Generationen zusammenfuehren"); print("=" * 110)

# ---------------------------------------------------------------- T1
print("\nT1 (nicht blind): psi, g, tau als Automorphismen; Bahn eines Feldes")
print(f"  psi = Phase 2pi/3 auf den Richtungen, Kern fest: Automorphismus-Defekt {aut_defect(PSI):.1e}; psi^3 = 1: {np.allclose(np.linalg.matrix_power(PSI, 3), np.eye(16))}")
for d in (0.3, np.pi / 3, np.pi / 2, np.pi):
    print(f"     Phase {d:.4f}: Defekt {aut_defect(rot(d)):.3f}", end="")
print("\n  Komplexe Struktur I (u(th) -> u(th + pi/2)) gegen G auf den Richtungen: "
      f"|I - 2G| = {np.abs((Imat - 2 * Gm)[np.ix_([i for i in range(16) if i not in (0, 8)], [i for i in range(16) if i not in (0, 8)])]).max():.1e}, "
      f"|I + 2G| = {np.abs((Imat + 2 * Gm)[np.ix_([i for i in range(16) if i not in (0, 8)], [i for i in range(16) if i not in (0, 8)])]).max():.1e}")
gN8 = autom((e[1][:8], e[2][:8], e[4][:8]), (e[2][:8], e[4][:8], e[1][:8])); gN = both(gN8)
def describe(g16, trip, name):
    w = np.linalg.eigvals(g16[:8, :8][1:, 1:])
    mult = {lab: int(np.sum(np.abs(w - val) < 1e-8)) for lab, val in (("1", 1), ("w", np.exp(2j * np.pi / 3)), ("w*", np.exp(-2j * np.pi / 3)))}
    tau = PSI @ g16; U = fields(DS, trip)
    orb = max(np.abs(np.linalg.matrix_power(tau, k) @ U[0] - U[k]).max() for k in range(3))
    print(f"  {name}: Defekt g {aut_defect(g16):.1e}, g^3 = 1: {np.allclose(np.linalg.matrix_power(g16, 3), np.eye(16))}, g n_k = n_k+1: "
          f"{all(np.allclose(g16 @ trip[k], trip[(k + 1) % 3]) for k in range(3))}; Eigenwerte auf Im O: {mult}; "
          f"tau = psi g: Defekt {aut_defect(tau):.1e}, Ordnung 3: {np.allclose(np.linalg.matrix_power(tau, 3), np.eye(16))}; |tau^k U_0 - U_k| = {orb:.1e}")
    return mult
describe(gN, N3, "(N) g: e1 -> e2 -> e4 -> e1 (eindeutig)")
# (G): Familie; m' in H-senkrecht frei
n0, n1, n2 = (t[:8] for t in G3)
Hperp = [e[i][:8] for i in range(1, 8) if abs(np.dot(e[i][:8], n0)) + abs(np.dot(e[i][:8], n1)) + abs(np.dot(e[i][:8], n2)) < 1e-12]
m0 = Hperp[0]
def gG(c): mp = unit(sum(ci * h for ci, h in zip(c, Hperp))); return both(autom((n0, n1, m0), (n1, n2, mp)))
sols = []
for _ in range(300):
    r = minimize(lambda c: np.sum((np.linalg.matrix_power(gG(c), 3) - np.eye(16)) ** 2), rng.normal(size=4), method="BFGS", options={"gtol": 1e-12})
    if r.fun < 1e-16: sols.append(unit(r.x))
sols = np.array(sols)
cls = {}
for c in sols:
    g16 = gG(c); w = np.linalg.eigvals(g16[:8, :8][1:, 1:]); fx = int(np.sum(np.abs(w - 1) < 1e-6)); cls.setdefault(fx, []).append(c)
print(f"  (G): Suche nach g der Ordnung 3 mit e1 -> e2 -> e1e2 -> e1 (300 Starts): {len(sols)} Loesungen; nach Dimension des festen Raums in Im O: "
      + ", ".join(f"dim {k}: {len(v)} Loesungen (verschiedene: {len({tuple(np.round(x, 5)) for x in v})})" for k, v in sorted(cls.items())))
gGs = {k: gG(v[0]) for k, v in cls.items()}
for k, g16 in sorted(gGs.items()): describe(g16, G3, f"(G) g mit festem Raum der Dimension {k}")
print("  Bild aus H247 (g = 1, eine Richtung): tau = psi; |psi^k u(-delta, p) - u(2pi k/3 - delta, p)| = "
      f"{max(np.abs(np.linalg.matrix_power(PSI, k) @ u(-DS, e[1]) - u(2 * np.pi * k / 3 - DS, e[1])).max() for k in range(3)):.1e}")

# ---------------------------------------------------------------- T2
print("\nT2: Massen-Operator C(1, d) = 1 + (1/sqrt2)(e^{Id} g + (e^{Id} g)^-1) gegen den Zirkulanten des Modells")
def Cop(g16, d): A = rot(d) @ g16; return np.eye(16) + (A + np.linalg.inv(A)) / np.sqrt(2)
Tm = np.array([[0, 0, 1], [-1, 0, 0], [0, -1, 0]], float)
def Cmod(rho, d): return np.eye(3) + rho / np.sqrt(2) * (np.exp(1j * d) * Tm + np.exp(-1j * d) * Tm @ Tm)
DE = DS + 2 * np.pi / 3
ev_mod = np.sort(np.linalg.eigvalsh(Cmod(1.0, DE)))
def span6(trip): return np.array([x for n in trip for x in (n, np.concatenate([np.zeros(8), n[:8]]))]).T      # 16 x 6
def restricted(g16, trip, d):
    B = span6(trip); M = B.T @ Cop(g16, d) @ B
    leak = np.abs(Cop(g16, d) @ B - B @ M).max()
    return M, leak
for name, g16, trip in (("(N)", gN, N3),) + tuple((f"(G), fester Raum {k}", g, G3) for k, g in sorted(gGs.items())):
    M, leak = restricted(g16, trip, DE); ev = np.sort(np.linalg.eigvalsh((M + M.T) / 2))
    print(f"  {name}: Spann der drei Richtungen ist invariant (Rest {leak:.1e}); Eigenwerte {np.round(ev, 6)}")
print(f"  Zirkulant des Modells bei rho = 1, d = delta* + 2pi/3: {np.round(ev_mod, 6)}  (jeder Eigenwert oben doppelt: reelle Dimension 6)")
ME, MMU, MTAU = 0.51099895, 105.6583755, 1776.93
print(f"  Verhaeltnisse |l|: {abs(ev_mod[np.argsort(abs(ev_mod))][0]) / max(abs(ev_mod)):.6f}, {np.sort(abs(ev_mod))[1] / max(abs(ev_mod)):.6f}; gemessen sqrt(m_e/m_tau) = {np.sqrt(ME / MTAU):.6f}, sqrt(m_mu/m_tau) = {np.sqrt(MMU / MTAU):.6f}")
M, _ = restricted(gN, N3, DE); w, V = np.linalg.eigh((M + M.T) / 2); B = span6(N3)
vmin = B @ V[:, np.argsort(abs(w))[:2]]
F = unit(N3[0] + N3[1] + N3[2]); Fi = np.concatenate([np.zeros(8), F[:8]])
print(f"  (N): Eigenraum zum betragskleinsten Eigenwert (Elektron) = komplexe Gerade der g-festen Richtung (n0 + n1 + n2)/sqrt3: "
      f"Anteil {np.sum((vmin.T @ F) ** 2) + np.sum((vmin.T @ Fi) ** 2):.6f} von 2")
print("  Modell-Verschiebung T hat Vorzeichen: T = D S D^-1 mit D = diag(1, -1, 1), S die reine Verschiebung: "
      f"{np.allclose(Tm, np.diag([1, -1, 1]) @ np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]]) @ np.diag([1, -1, 1]))}")
print("  Verhalten unter den acht Vorzeichenmustern (Automorphismus E, falls vorhanden): Spektrum von E C E^-1 und Kommutator")
def aut_pattern(trip, eps):
    n0_, n1_, n2_ = (t[:8] for t in trip); q = o8(n0_, n1_); mm = n2_ - np.dot(n2_, q) * q
    if np.linalg.norm(mm) < 1e-9: mm = e[4][:8] if abs(np.dot(e[4][:8], q)) < 1e-9 else e[7][:8]
    mm = unit(mm); Bf = frame(n0_, n1_, mm)
    for em in (1, -1):
        sg = np.array([1, eps[0], eps[1], eps[0] * eps[1], em, eps[0] * em, eps[1] * em, eps[0] * eps[1] * em], float)
        P8 = Bf.T @ np.diag(sg) @ Bf
        if aut_defect(both(P8)) < 1e-12 and np.abs(P8 @ n2_ - eps[2] * n2_).max() < 1e-12: return both(P8)
    return None
for name, g16, trip in (("(N)", gN, N3), ("(G)", gGs[max(gGs)], G3)):
    C0 = Cop(g16, DE); ev0 = np.sort(np.linalg.eigvalsh((C0 + C0.T) / 2)); row = []
    for eps in itertools.product((1, -1), repeat=3):
        E = aut_pattern(trip, eps)
        if E is None: row.append(f"{''.join('+' if s > 0 else '-' for s in eps)}: kein Automorphismus"); continue
        C1 = E @ C0 @ E.T; same = np.allclose(np.sort(np.linalg.eigvalsh((C1 + C1.T) / 2)), ev0)
        row.append(f"{''.join('+' if s > 0 else '-' for s in eps)}: Spektrum gleich {same}, vertauscht {np.allclose(C1, C0)}")
    print(f"  {name}: " + "; ".join(row))

# ---------------------------------------------------------------- T3
print("\nT3 (blind): Erzeugt der Umlauf-Strom J = Y01 + Y12 + Y20 die Verschiebung der Felder?")
def t3(trip, g16, name):
    U = fields(DS, trip); Y = currents(U); J = Y[0] + Y[1] - Y[2]; nJ = np.linalg.norm(J)
    print(f"  {name}: |J| = {nJ:.6f}; tau J = J: {np.allclose(PSI @ g16 @ J, J)}; g J = J: {np.allclose(g16 @ J, J)}")
    Ua = np.array(U)
    targets = {"U_k -> U_k+1 (tau)": np.array([U[(k + 1) % 3] for k in range(3)]), "U_k -> g U_k (ohne Phase)": np.array([g16 @ U[k] for k in range(3)]),
               "U_k -> U_k-1": np.array([U[(k - 1) % 3] for k in range(3)])}
    for opn, A in (("L(J)", Lm(J)), ("R(J)", Rm(J)), ("ad J", Lm(J) - Rm(J))):
        A = A / nJ
        ev = np.linalg.eigvals(A); fr = sorted({round(abs(x.imag), 6) for x in ev}); re = np.abs(ev.real).max()
        ts = np.linspace(0, 8 * np.pi, 8001)[1:]
        w, Vv = np.linalg.eig(A); Vi = np.linalg.inv(Vv)
        best = {k: (9.0, 0.0) for k in targets}; bestph = (9.0, 0.0, 0.0)
        coef = Vi @ Ua.T                                         # 16 x 3
        for t in ts:
            X = np.real(Vv @ (np.exp(w * t)[:, None] * coef)).T  # 3 x 16
            for k, Tg in targets.items():
                r = np.linalg.norm(X - Tg) / np.sqrt(3)
                if r < best[k][0]: best[k] = (r, t)
            # Verschiebung bis auf eine gemeinsame Phase alpha: min ueber alpha von |X - rot(alpha) g U|
            Gu = targets["U_k -> g U_k (ohne Phase)"]; IGu = (Imat @ Gu.T).T
            a_ = np.sum(X * Gu); b_ = np.sum(X * IGu); al = np.arctan2(b_, a_)
            r = np.linalg.norm(X - (np.cos(al) * Gu + np.sin(al) * IGu)) / np.sqrt(3)
            if r < bestph[0]: bestph = (r, t, al)
        print(f"     {opn:5s}: Eigenwerte i*{fr} (groesster Realteil {re:.1e}); kleinster Rest: "
              + "; ".join(f"{k}: {v[0]:.4f} bei t = {v[1]:.3f}" for k, v in best.items())
              + f"; Verschiebung mit freier Phase: {bestph[0]:.4f} bei t = {bestph[1]:.3f}, Phase {np.degrees(bestph[2]):.2f} Grad")
        # Wirkung auf die Felder: bleibt exp(tA) U_k im komplexen Spann der drei Richtungen?
        B = span6(trip); X = np.real(Vv @ (np.exp(w * 1.0)[:, None] * coef)).T
        print(f"            Anteil von exp(A) U_k ausserhalb des Spanns der drei Richtungen: {np.linalg.norm(X.T - B @ (B.T @ X.T)) / np.sqrt(3):.4f}")
t3(N3, gN, "(N)")
t3(G3, gGs[max(gGs)], "(G)")

# ---------------------------------------------------------------- T4
print("\nT4 (blind): Spektrum von C(1, delta* + 2pi/3) auf allen 14 Richtungen")
dirs = [i for i in range(16) if i not in (0, 8)]
def spec(g16, name, trip):
    C0 = Cop(g16, DE)[np.ix_(dirs, dirs)]; ev = np.linalg.eigvalsh((C0 + C0.T) / 2)
    vals = sorted({round(float(x), 6) for x in ev}); mult = {v: int(np.sum(np.abs(ev - v) < 1e-5)) for v in vals}
    print(f"  {name}: Eigenwerte mit Vielfachheit (reell gezaehlt): {mult}")
    sv = np.linalg.svd(g16[1:8, 1:8] - np.eye(7), compute_uv=False); r = int(np.sum(sv < 1e-8))
    print(f"     g-fester Raum in Im O: Dimension {r}")
    return mult
spec(gN, "(N)", N3)
for k, g16 in sorted(gGs.items()): spec(g16, f"(G), fester Raum {k}", G3)
print(f"  Vergleich: 1 + sqrt2 cos(d + 2pi k/3) bei d = delta* + 2pi/3: {np.round(np.sort(1 + np.sqrt(2) * np.cos(DE + 2 * np.pi * np.arange(3) / 3)), 6)}")
_, sv, Vt = np.linalg.svd(gN8[1:, 1:] - np.eye(7)); Q = Vt[sv < 1e-8].T
cand = {"(e1 + e2 + e4)/sqrt3 (Summe der Feld-Richtungen)": unit(e[1] + e[2] + e[4])[1:8], "Summe der Strom-Richtungen": None, "e7 (vierte Richtung)": e[7][1:8]}
ms = [unit(cross(N3[1], N3[2])), unit(cross(N3[2], N3[0])), unit(cross(N3[0], N3[1]))]
cand["Summe der Strom-Richtungen"] = unit(ms[0] + ms[1] + ms[2])[1:8]
print("  (N): g-fester Raum enthaelt " + "; ".join(f"{k}: {np.linalg.norm(Q.T @ v) ** 2:.3f}" for k, v in cand.items()))

# ---------------------------------------------------------------- T5
print("\nT5 (blind): Waehlt die Zusammenfuehrung eine Lage?")
def jab(a, b): M = np.zeros((3, 3), complex); M[a, b] = 1j; M[b, a] = -1j; return M
Jm = [jab(*ed) for ed in EDGES]; CF = {}
for x in range(3):
    for y in range(3):
        if x == y: continue
        Cm = Jm[x] @ Jm[y] - Jm[y] @ Jm[x]
        CF[(x, y)] = [np.real(np.trace((1j * Jm[g_]).conj().T @ Cm)) / 2.0 for g_ in range(3)]
def resid_Y(Y, sigma):
    Ls, Rs = [], []
    for (x, y), coef in CF.items():
        Ls.append(mul(Y[x], Y[y]) - mul(Y[y], Y[x])); Rs.append(sigma * sum(c * 2 * (Gm @ Y[g_]) for g_, c in enumerate(coef)))
    Ls, Rs = np.array(Ls), np.array(Rs); nL = np.sum(Ls ** 2)
    if nL < 1e-20 or np.sum(Rs ** 2) < 1e-20: return 1.0, 0.0
    lam = np.sum(Ls * Rs) / np.sum(Rs * Rs)
    return float(np.sqrt(np.sum((Ls - lam * Rs) ** 2) / nL)), float(lam)
def loes(Y): return [sg for sg in (1, -1) if resid_Y(Y, sg)[0] < 1e-9 and resid_Y(Y, sg)[1] > 0]
for name, g16, trip in (("(N)", gN, N3), ("(G)", gGs[max(gGs)], G3)):
    tau = PSI @ g16
    Ub = [np.linalg.matrix_power(tau, k) @ u(-DI, trip[0]) for k in range(3)]
    Ur = [np.linalg.matrix_power(tau, k) @ u(-DS, trip[0]) for k in range(3)]
    fixdim = int(np.sum(np.abs(np.linalg.eigvals(tau) - 1) < 1e-8))
    Fsum = sum(Ur); Y = currents(Ur); J = Y[0] + Y[1] - Y[2]
    print(f"  {name}: Bahn am Baum: loesende sigma {loes(currents(Ub))}; am Registerpunkt: Rest {min(resid_Y(currents(Ur), s)[0] for s in (1, -1)):.4f} (sin 6 phi = {np.sin(6 * PHI):.4f}); "
          f"tau-fester Raum in S: Dimension {fixdim}; tau F = F: {np.allclose(tau @ Fsum, Fsum)}; tau J = J: {np.allclose(tau @ J, J)}; |F J| = {np.linalg.norm(mul(Fsum, J)):.4f}")
print("  Bahnen mit gedrehter Zuordnung (g durch g^-1 ersetzt, also U_k = (psi g^-1)^k U_0: Phasen und Richtungen gegenlaeufig):")
for name, g16, trip in (("(N)", gN, N3), ("(G)", gGs[max(gGs)], G3)):
    tau = PSI @ np.linalg.inv(g16); Ub = [np.linalg.matrix_power(tau, k) @ u(-DI, trip[0]) for k in range(3)]
    print(f"     {name}: loesende sigma {loes(currents(Ub))}")

# ---------------------------------------------------------------- T6
print("\nT6: Kandidat 'Im ohne Gerade, Re auf der Geraden': die Stroeme der Im-Felder in (N) als zweites Tripel")
for dI, lab in ((DI, "Baum"), (DS, "Registerpunkt")):
    U = fields(dI, N3); Y = currents(U); W = [Y[1], -Y[2], Y[0]]          # W_c = Strom gegenueber c, zyklisch orientiert: Y12, Y20, Y01
    d3 = [unit(w[:8] if np.linalg.norm(w[:8]) > 1e-9 else w[8:]) for w in W]
    p3 = abs(float(np.dot(o8(d3[0], d3[1]), d3[2])))
    Z = currents(W)
    Bw = np.array([x for w in W for x in (w, Imat @ w)]).T; Qw = np.linalg.qr(Bw)[0][:, :np.linalg.matrix_rank(Bw, tol=1e-9)]
    out = np.sqrt(sum(np.sum((z - Qw @ (Qw.T @ z)) ** 2) for z in Z) / sum(np.sum(z ** 2) for z in Z))
    print(f"  {lab}: Richtungen der Stroeme: |phi_3| = {p3:.4f} (1 = Gerade); Stroeme der Stroeme liegen im komplexen Spann der Stroeme: Anteil ausserhalb {out:.1e}; "
          f"Pruefgleichung fuer das Strom-Tripel: loesende sigma {loes(Z)}, Reste {resid_Y(Z, 1)[0]:.4f} / {resid_Y(Z, -1)[0]:.4f}")
    tauN = PSI @ gN
    print(f"     Strom-Tripel ist eine tau-Bahn: |tau W_c - W_c+1| = {max(np.abs(tauN @ W[c] - W[(c + 1) % 3]).max() for c in range(3)):.1e}")
print("\nFertig.")
