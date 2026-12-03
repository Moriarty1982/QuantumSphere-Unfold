"""H391 k619: Restgruppe t = k pi/3 des Flusses e^{tG} (H390) gegen Kopien-Z3 (H237/H241/H300).
Vorab: Vorab_H391.md. Aufruf aus diesem Ordner: python3 k619_test_h391.py > k619_out.txt
Konstruktion: Sedenionen, L8, R8, C16, J_B = L8.C16, X = R8.C16, J_L = L8^-1 R8, G = -L8/2 - R8 wie ../kanal_symmetrie_h390/k618_test_h390.py;
Kopien V_v = span{e0, v0 e_i + v1 e_{8+i}} wie ../sedenion_bereiche_h237/k453_test_h237.py; psi = rot(2pi/3), Automorphismus-Defekt wie ../bilder_zusammen_h300/k517_test_h300.py.
Konvention: rot(d): e_i -> cos d e_i + sin d e_{8+i} (i=1..7), Kern fest (Phase +d auf den Richtungen; e_{8+i} = R8 e_i = I e_i)."""
import numpy as np
from scipy.linalg import expm
nrm = np.linalg.norm
N = 16; TOL = 1e-9
def conj(x):
    y = -x.copy(); y[0] = x[0]; return y
def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])
E = np.eye(N); I = np.eye(N)
TT = np.array([[mul(E[i], E[j]) for j in range(N)] for i in range(N)])
L = lambda i: np.array([mul(E[i], E[k]) for k in range(N)]).T
R = lambda i: np.array([mul(E[k], E[i]) for k in range(N)]).T
L8, R8 = L(8), R(8); L8i = np.linalg.inv(L8)
G = -0.5 * L8 - R8
C16 = np.diag([1.0] * 8 + [-1.0] * 8)
JB = L8 @ C16; X = R8 @ C16; JL = L8i @ R8
KER = [0, 8]; DIR = [i for i in range(N) if i not in KER]
def aut_defect(P):
    return float(np.abs(np.einsum('kc,ijc->ijk', P, TT) - np.einsum('ai,bj,abk->ijk', P, P, TT)).max())
def rot(d):
    M = np.eye(N)
    for i in range(1, 8):
        M[i, i] = np.cos(d); M[i + 8, i + 8] = np.cos(d); M[i + 8, i] = np.sin(d); M[i, i + 8] = -np.sin(d)
    return M
def kerrot(a):
    M = np.eye(N); M[0, 0] = M[8, 8] = np.cos(a); M[8, 0] = np.sin(a); M[0, 8] = -np.sin(a); return M
PSI = rot(2 * np.pi / 3)
def kang(U):  # Kerndrehwinkel (e0 -> cos a e0 + sin a e8)
    return np.arctan2(U[8, 0], U[0, 0])
def dang(U):  # Richtungsdrehwinkel auf (e1,e9)
    return np.arctan2(U[9, 1], U[1, 1])
def wrap(a): return (a + np.pi) % (2 * np.pi) - np.pi
# Kopien
cop = {"V1 v=(1,0)": (1.0, 0.0), "V2 v=(-1/2,+sqrt3/2)": (-0.5, np.sqrt(3) / 2), "V3 v=(-1/2,-sqrt3/2)": (-0.5, -np.sqrt(3) / 2)}
CB = {k: np.array([E[0]] + [v0 * E[i] + v1 * E[8 + i] for i in range(1, 8)]) for k, (v0, v1) in cop.items()}
def subspace_dist(A, B):
    Qa = np.linalg.qr(A.T)[0]; Qb = np.linalg.qr(B.T)[0]
    return nrm(Qa @ Qa.T - Qb @ Qb.T)
def image_copy(W, tol=1e-9):
    out = []
    for k, B in CB.items():
        Bi = (W @ B.T).T
        ds = {k2: subspace_dist(Bi, B2) for k2, B2 in CB.items()}
        k2 = min(ds, key=ds.get)
        out.append((k.split()[0], k2.split()[0] if ds[k2] < tol else "keine", ds[k2]))
    return out
def perm_str(W):
    im = image_copy(W); return ", ".join(f"{a}->{b}" + ("" if b == "keine" else "") for a, b, _ in im) + "   (Reste " + ", ".join(f"{d:.1e}" for *_, d in im) + ")"
def algebra_closed(W):
    """Rest: max |W(x y) - W(x) W(y)| nur auf Basispaaren innerhalb je einer Kopie (Kopie-Einschraenkung)"""
    res = []
    for k, B in CB.items():
        d = 0.0
        for x in B:
            for y in B: d = max(d, nrm(W @ mul(x, y) - mul(W @ x, W @ y)))
        res.append(d)
    return res
def which_psi(W):
    c = {"1": I, "psi": PSI, "psi^-1": np.linalg.inv(PSI), "psi^2(=psi^-1)": PSI @ PSI, "-1_Dir(Kern fest)": rot(np.pi),
         "-1 global": -I}
    res = []
    for n, M in c.items():
        res.append((nrm(W - M), n))
    res.sort(); return res

print("=" * 110); print("H391 (k619)  Restgruppe k pi/3 des Flusses e^{tG} gegen Kopien-Z3"); print("=" * 110)
print("Konstruktion: ||L8^2+1|| %.1e, ||R8^2+1|| %.1e, ||J_B^2-1|| %.1e, ||G+G^T|| %.1e; Kopien-Basen orthonormal: %s" % (
    nrm(L8 @ L8 + I), nrm(R8 @ R8 + I), nrm(JB @ JB - I), nrm(G + G.T), all(nrm(B @ B.T - np.eye(8)) < 1e-12 for B in CB.values())))
print("psi = rot(2pi/3): Automorphismus-Defekt %.1e, psi^3 = 1: %s" % (aut_defect(PSI), np.allclose(np.linalg.matrix_power(PSI, 3), I)))
print("Teilraeume der Kopien (G-Bahn; e0 in jeder Kopie): rot(d) V1 hat Phase d: ")
for d in (2*np.pi/3, 4*np.pi/3, np.pi/3, np.pi):
    print("   rot(%.4f) auf Kopien:" % d, perm_str(rot(d)))
print("\nHinweis zur C-Struktur: auf den Richtungen ist e_{8+i} = R8 e_i = -L8 e_i; I := rot(pi/2) = -2G = R8 = -L8 auf Richtungen; auf dem Kern ist L8 = R8 = (e0->e8).")
print("  Kopien (H237, v=(cos,sin) in (e_i,e_{8+i})) und psi (H300, rot) benutzen dieselbe Struktur I = R8|Dir (= -2G|Dir = -L8|Dir). e^{aL8} dreht die Richtungen GEGENLAEUFIG zum Kern.")
print("  Kontrolle: ||(I - (-2G))|_Dir|| = %.1e ; ||(R8 - I)|_Dir|| = %.1e ; ||(L8 + I)|_Dir|| = %.1e" % (
    nrm((rot(np.pi/2) + 2*G)[np.ix_(DIR, DIR)]), nrm((R8 - rot(np.pi/2))[np.ix_(DIR, DIR)]), nrm((L8 + rot(np.pi/2))[np.ix_(DIR, DIR)])))

# ----------------------------------------------------------------- A
print("\n=== A: Spektrum von G und relative Phase ===")
ev = np.linalg.eigvals(G)
vals = {}
for z in ev: vals[round(z.imag, 9)] = vals.get(round(z.imag, 9), 0) + 1
print("Eigenwerte von G (Imaginaerteil: Vielfachheit; Realteil max %.1e): %s" % (np.abs(ev.real).max(), dict(sorted(vals.items()))))
print("Kern-Block von G:", np.round(G[np.ix_(KER, KER)], 12).tolist(), "Eigenwerte", np.round(np.linalg.eigvals(G[np.ix_(KER, KER)]), 9).tolist())
print("Richtungs-Block ||G|_Dir + (1/2) I|| = %.1e (G = -I/2 auf den Richtungen)" % nrm(G[np.ix_(DIR, DIR)] + 0.5 * rot(np.pi/2)[np.ix_(DIR, DIR)]))
print("Kern +-3i/2 (Dim 2), Richtungen +-i/2 (Dim 14): ", dict(sorted(vals.items())))
print("\n   t/pi     Kernwinkel  Richtungswinkel  relativ (Dir-Kern)   Soll -1.5t / -0.5t / +t")
for t in [np.pi/3 * k for k in range(0, 13)]:
    U = expm(t * G)
    ka, da = kang(U), dang(U)
    print("   %6.4f   %+8.4f    %+8.4f      %+8.4f (mod 2pi: %+8.4f)    %+8.4f / %+8.4f / %+8.4f" % (t/np.pi, ka, da, da - ka, wrap(da - ka), -1.5*t, -0.5*t, t))
print("(Winkel in rad, mod 2pi aus arctan2; relative Phase = Richtungswinkel - Kernwinkel = t exakt.)")
print("U_t Periode: ||U_{4pi/3}-1|| auf Kern %.1e ; ||U_{2pi}+1|| auf S: %.1e ; ||U_{4pi}-1||: %.1e ; U_{2pi} = -1 auf ganz S: %s" % (
    nrm((expm(4*np.pi/3*G) - I)[np.ix_(KER, KER)]), nrm(expm(2*np.pi*G) + I), nrm(expm(4*np.pi*G) - I), nrm(expm(2*np.pi*G) + I) < 1e-9))

# ----------------------------------------------------------------- B1
print("\n=== B1: Zerlegungen U_t = K_t W_t (K nur Kern) und W'_t = e^{-alpha L8} U_t (alpha: Kern fest) ===")
TS = {"pi/3": np.pi/3, "2pi/3": 2*np.pi/3, "pi": np.pi, "4pi/3": 4*np.pi/3, "5pi/3": 5*np.pi/3, "2pi": 2*np.pi}
summary = []
for nm, t in TS.items():
    U = expm(t * G)
    Kt = np.eye(N); Kt[np.ix_(KER, KER)] = U[np.ix_(KER, KER)]
    W = np.linalg.inv(Kt) @ U
    al = kang(U)
    Wp = expm(-al * L8) @ U
    print("\n-- t = %s = %.6f --" % (nm, t))
    print("  U_t: Kernwinkel %+.5f (soll %+.5f), Richtungswinkel %+.5f (soll %+.5f); orthogonal %.1e" % (kang(U), wrap(-1.5*t), dang(U), wrap(-0.5*t), nrm(U.T @ U - I)))
    for lab, WW in (("W_t  = K_t^-1 U_t (Kern fest; Richtungen e^{-t/2 I})", W), ("W'_t = e^{-alpha L8} U_t (alpha=%+.5f, Kern fest)" % al, Wp)):
        kerfix = nrm(WW[np.ix_(KER, KER)] - np.eye(2)); dr = wrap(dang(WW))
        mix = nrm(WW[np.ix_(KER, DIR)]) + nrm(WW[np.ix_(DIR, KER)])
        dir_is_rot = nrm(WW[np.ix_(DIR, DIR)] - rot(dr)[np.ix_(DIR, DIR)])
        ad = aut_defect(WW)
        wp = which_psi(WW)
        print("  %s" % lab)
        print("     Kern fest: Rest %.1e; Kern-Richtung-Mischung %.1e; Richtungsdrehung %+.5f rad = %+.4f pi (Rest zu rot: %.1e)" % (kerfix, mix, dr, dr/np.pi, dir_is_rot))
        print("     Automorphismus-Defekt %.3e -> %s" % (ad, "AUTOMORPHISMUS" if ad < TOL else "kein Automorphismus"))
        print("     naechste aus {1, psi, psi^-1, psi^2, -1_Dir, -1}: " + ", ".join(f"{n}: {d:.1e}" for d, n in wp[:3]) + " -> " + ("= " + wp[0][1] if wp[0][0] < 1e-9 else "keines"))
        print("     Kopien-Bild (als Teilraum):", perm_str(WW))
        print("     Kopien: Restriktions-Defekt (algebra, je Kopie) " + ", ".join(f"{d:.1e}" for d in algebra_closed(WW)))
        summary.append((nm, lab[:2], ad < TOL, wp[0][1] if wp[0][0] < 1e-9 else "-", perm_str(WW).split("   (")[0]))
    print("  U_t selbst:  Kopien-Bild: ", perm_str(U))
print("\n--- Kurztabelle B1 ---")
print("t       Zerlegung  Automorphismus  =        Kopien-Permutation (Teilraumbild)")
for r in summary: print("%-7s %-9s  %-14s  %-8s %s" % (r[0], r[1], "ja" if r[2] else "nein", r[3], r[4]))
print("Hinweis Teilraumbild: Phase von V_k (v) ist nur mod pi als Teilraum bestimmt (v ~ -v): Phasen 0, 2pi/3, 4pi/3 = pi/3 mod pi; rot(d) bildet auf eine Kopie ab, wenn d in (pi/3) Z.")
print("Kontrolle: Kopien selbst als Teilraeume V1, V2, V3 verschieden: Abstaende", {f"{a[:2]}-{b[:2]}": round(subspace_dist(CB[a], CB[b]), 4) for a in CB for b in CB if a < b})

# ----------------------------------------------------------------- B2
print("\n=== B2: Restgruppe der J_B-Quartik <z,J_B z>^2 unter e^{tG} (auf S) gegen Kopien-stabilisierende Gruppe ===")
def jclass(U):
    Mt = U.T @ JB @ U
    return min(nrm(Mt - JB), nrm(Mt + JB))
def jclass_sign(U):
    Mt = U.T @ JB @ U
    if nrm(Mt - JB) < 1e-8: return "+"
    if nrm(Mt + JB) < 1e-8: return "-"
    return None
ts = np.linspace(0, 4 * np.pi, 4 * 360 * 6 + 1)
fixed_J = []; fixed_cop = []; fixed_copW = []; fixed_copWp = []
Kcache = {}
for t in ts:
    U = expm(t * G)
    s = jclass_sign(U)
    if s: fixed_J.append((t, s))
    def is_perm(W): return all(b != "keine" for _, b, _ in image_copy(W))
    if is_perm(U): fixed_cop.append(t)
    Kt = np.eye(N); Kt[np.ix_(KER, KER)] = U[np.ix_(KER, KER)]
    if is_perm(np.linalg.inv(Kt) @ U): fixed_copW.append(t)
    if is_perm(expm(-kang(U) * L8) @ U): fixed_copWp.append(t)
def clus(v):
    out = []
    for t in v:
        if not out or t - out[-1][-1] > 1e-6: out.append([t])
        else: out[-1].append(t)
    return [np.mean(c) / np.pi for c in out]
print("Raster t in [0,4pi] Schritt pi/1080:")
print("  U_t^T J_B U_t = +-J_B bei t/pi = ", np.round(clus([t for t, s in fixed_J]), 5).tolist(), " Vorzeichen ", [s for t, s in fixed_J][::max(1, len(fixed_J)//30)][:12])
print("     (dabei +: %s, -: %s)" % (np.round(clus([t for t, s in fixed_J if s == '+']), 4).tolist(), np.round(clus([t for t, s in fixed_J if s == '-']), 4).tolist()))
print("  U_t permutiert die drei Kopien (als Menge) bei t/pi = ", np.round(clus(fixed_cop), 5).tolist())
print("  W_t (Kern-Zerlegung) permutiert die Kopien bei t/pi = ", np.round(clus(fixed_copW), 5).tolist())
print("  W'_t (L8-Zerlegung) permutiert die Kopien bei t/pi = ", np.round(clus(fixed_copWp), 5).tolist())
# Gruppe: Z6 (t mod 2pi) -> U_t mod: U_{2pi} = -1.
print("Vergleich (t mod 2pi): Quartik-Restgruppe = {k pi/3}: ", [round(x % 2, 4) for x in clus([t for t, s in fixed_J if t < 2*np.pi - 1e-9])])
print("  Quartik-Restgruppe t/pi in [0,2): ", np.round(clus([t for t, s in fixed_J if t < 2*np.pi - 1e-9]), 4).tolist())
print("  Kopien-Menge-Gruppe U_t (t/pi in [0,2)): ", np.round(clus([t for t in fixed_cop if t < 2*np.pi - 1e-9]), 4).tolist())
print("  Kopien-Menge-Gruppe W'_t (t/pi in [0,2)): ", np.round(clus([t for t in fixed_copWp if t < 2*np.pi - 1e-9]), 4).tolist())
print("  Kopien-Menge-Gruppe W_t  (t/pi in [0,2)): ", np.round(clus([t for t in fixed_copW if t < 2*np.pi - 1e-9]), 4).tolist())
# Kern/Richtungs-Test fuer J_B: auf Kern- und Richtungsteil einzeln
print("\nJ_B auf Kern und Richtungen getrennt: Kernblock J_B", np.round(JB[np.ix_(KER, KER)], 9).tolist(), "; Richtungsblock: J_B|_Dir^2 = 1: %.1e; [J_B, I]|_Dir = %.1e, {J_B, I}|_Dir = %.1e" % (
    nrm((JB @ JB - I)[np.ix_(DIR, DIR)]), nrm((JB @ rot(np.pi/2) - rot(np.pi/2) @ JB)[np.ix_(DIR, DIR)]), nrm((JB @ rot(np.pi/2) + rot(np.pi/2) @ JB)[np.ix_(DIR, DIR)])))
print("J_B U_t J_B^-1 vs U_{-t}, U_t (J_B vertauscht mit G?): [J_B,G] %.3e, {J_B,G} %.3e, [C16,G] %.3e, {C16,G} %.3e, [X,G] %.3e, {X,G} %.3e" % (
    nrm(JB @ G - G @ JB), nrm(JB @ G + G @ JB), nrm(C16 @ G - G @ C16), nrm(C16 @ G + G @ C16), nrm(X @ G - G @ X), nrm(X @ G + G @ X)))
print("\nRolle C16, J_B, X, J_L, -1 bei kleinen Schritten:")
Ucands = {"-1": -I, "C16": C16, "J_B": JB, "X": X, "J_L": JL, "-C16": -C16, "-J_B": -JB, "-X": -X, "-J_L": -JL, "1": I}
for nm in ("pi/3", "2pi/3", "pi", "2pi"):
    U = expm(TS[nm] * G)
    print("  U_{%s}: " % nm + "; ".join(f"|U-{c}|={nrm(U - M):.2f}" for c, M in Ucands.items()))
    # U = (psi^a) * S ?
    best = []
    for a in (-1, 0, 1):
        Pa = np.linalg.matrix_power(PSI, a % 3)
        for c, M in Ucands.items():
            best.append((nrm(U - Pa @ M), f"psi^{a} . {c}"))
            best.append((nrm(U - M @ Pa), f"{c} . psi^{a}"))
    best.sort(); print("     naechste Produkte (Kopienschritt psi^a) x (Klein/-1): ", ", ".join(f"{n}: {d:.1e}" for d, n in best[:4]))
# Kern- und Richtungsteil einzeln: U_t|Kern, U_t|Dir gegen die Kandidaten
for nm in ("pi/3", "2pi/3", "pi", "2pi"):
    U = expm(TS[nm] * G)
    kk = U[np.ix_(KER, KER)]; dd = U[np.ix_(DIR, DIR)]
    print("  U_{%s}: Kernblock %s ; Richtungsblock = rot(%+.4f pi)|Dir (Rest %.1e), = %s" % (nm, np.round(kk, 6).tolist(), wrap(dang(U))/np.pi, nrm(dd - rot(dang(U))[np.ix_(DIR, DIR)]),
         "C16|Dir=+1? Rest %.1e; J_B|Dir Rest %.1e; X|Dir Rest %.1e" % (nrm(dd - C16[np.ix_(DIR, DIR)]), nrm(dd - JB[np.ix_(DIR, DIR)]), nrm(dd - X[np.ix_(DIR, DIR)]))))
print("Identitaeten: U_{pi/3}^2 = U_{2pi/3}: %.1e; U_{pi/3}^3 = U_pi: %.1e; U_pi^2 = U_{2pi} = -1: %.1e; U_{pi/3}^6 = -1: %.1e; U_{pi/3}^12 = 1: %.1e" % (
    nrm(expm(np.pi/3*G)@expm(np.pi/3*G) - expm(2*np.pi/3*G)), nrm(np.linalg.matrix_power(expm(np.pi/3*G), 3) - expm(np.pi*G)),
    nrm(expm(np.pi*G)@expm(np.pi*G) + I), nrm(np.linalg.matrix_power(expm(np.pi/3*G), 6) + I), nrm(np.linalg.matrix_power(expm(np.pi/3*G), 12) - I)))
print("U_pi vs -1: |U_pi + 1| = %.3f ; U_pi^2 = -1 -> U_pi ist komplexe Struktur (Ordnung 4)" % nrm(expm(np.pi*G) + I))
print("W'_t, Reihe t=k pi/3: Richtungsdrehung (pi): " + ", ".join("%+.4f" % (wrap(dang(expm(-kang(expm(k*np.pi/3*G))*L8) @ expm(k*np.pi/3*G)))/np.pi) for k in range(1, 7)) + "  (analytisch -2t = -2k pi/3 mod 2pi)")
print("W_t,  Reihe t=k pi/3: Richtungsdrehung (pi): " + ", ".join("%+.4f" % (wrap(-k*np.pi/6)/np.pi) for k in range(1, 7)) + "  (analytisch -t/2)")

print("\n=== Nachtrag B2: Kern gegen Richtungen getrennt, Diedergruppe, Exakte Identitaeten ===")
def clus2(v):
    return np.round(clus(v), 5).tolist()
tk = [t for t in ts if t < 2*np.pi + 1e-9]
kerJ = []; dirJ = []
for t in tk:
    U = expm(t * G); Uk = U[np.ix_(KER, KER)]; Jk = JB[np.ix_(KER, KER)]
    if min(nrm(Uk.T @ Jk @ Uk - Jk), nrm(Uk.T @ Jk @ Uk + Jk)) < 1e-8: kerJ.append(t)
    Ud = U[np.ix_(DIR, DIR)]; Jd = JB[np.ix_(DIR, DIR)]
    if min(nrm(Ud.T @ Jd @ Ud - Jd), nrm(Ud.T @ Jd @ Ud + Jd)) < 1e-8: dirJ.append(t)
print("U^T J_B U = +-J_B nur auf dem Kern (2x2-Block) bei t/pi in [0,2]: ", clus2(kerJ), " (= H390: k pi/3)")
print("U^T J_B U = +-J_B nur auf den Richtungen (14x14-Block) bei t/pi in [0,2]: ", clus2(dirJ))
print("auf ganz S (Schnitt): t/pi in [0,2]: ", clus2([t for t, s in fixed_J if t < 2*np.pi + 1e-9]))
print("Analytisch: {J_B,G} = 0 => U_t^T J_B U_t = J_B U_{2t}; = +-J_B <=> U_{2t} = +-1 auf S (Richtungen: t in pi Z; Kern: 3t in pi Z) => auf S: t in pi Z.")
print("Diedergruppe: C16 psi C16 = psi^-1: %.1e ; J_B psi J_B^-1 = psi^-1: %.1e ; X psi X^-1 = psi^-1: %.1e ; J_L psi J_L^-1 = psi: %.1e" % (
    nrm(C16 @ PSI @ C16 - np.linalg.inv(PSI)), nrm(JB @ PSI @ np.linalg.inv(JB) - np.linalg.inv(PSI)), nrm(X @ PSI @ np.linalg.inv(X) - np.linalg.inv(PSI)), nrm(JL @ PSI @ np.linalg.inv(JL) - PSI)))
print("C16 U_t C16 = U_{-t}: %.1e ; J_B U_t J_B^-1 = U_{-t}: %.1e (t=0.77); [psi, G] = %.1e" % (nrm(C16 @ expm(0.77*G) @ C16 - expm(-0.77*G)), nrm(JB @ expm(0.77*G) @ np.linalg.inv(JB) - expm(-0.77*G)), nrm(PSI @ G - G @ PSI)))
print("Exakte Identitaeten: U_{2pi/3} = -psi: %.1e ; U_{4pi/3} = psi^-1: %.1e ; U_{2pi} = -1: %.1e ; U_{pi/3}^2 = -psi: %.1e" % (
    nrm(expm(2*np.pi/3*G) + PSI), nrm(expm(4*np.pi/3*G) - np.linalg.inv(PSI)), nrm(expm(2*np.pi*G) + I), nrm(expm(np.pi/3*G)@expm(np.pi/3*G) + PSI)))
print("Ordnung von U_{2pi/3} (kleinstes n mit U^n=1): ", next(n for n in range(1, 30) if nrm(np.linalg.matrix_power(expm(2*np.pi/3*G), n) - I) < 1e-8), " (Gruppe {1,-psi,psi^-1,-1,psi,-psi^-1} = Z3 x Z2(-1))")
print("Ordnung von U_{pi/3}: ", next(n for n in range(1, 40) if nrm(np.linalg.matrix_power(expm(np.pi/3*G), n) - I) < 1e-8), "; U_{pi/3} auf Kern: Drehung -pi/2 (kein +-1): Kern verlaesst die Kopien.")
print("\nFERTIG")
