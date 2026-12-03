"""H410 (k638): Vorzeichenbit der Ladungsachse unter S6 (CT-003-Rest).  Vorab: Vorab_H410.md.  Teile A, C (B, D = Katalog k638_katalog.md).  OHNE Urteil.
Aufruf aus diesem Ordner: python3 k638_test_h410.py > k638_out.txt   (numpy; Pfade relativ zum Skript).
Bausteine (Kopie aus ../ladungserhaltung_ct003_h409/k637_test_h409.py): Cayley-Dickson-Produkt, L, R, G, Bestandsladungen Q^L_u, Q^R_u, P0, P3, P3bar, psi, su(3)_c.
I = sign(c) R(e8); E+ = {v in C (x) S : I v = i v} (Projektor P_E = (1 - iI)/2).
Lesarten auf E+:  (2) Q mit aeusserem i, auf E+ eingeschraenkt (Kompression Eb^dagger Q Eb);
                  (1) Q_I = Re(Q) + I Im(Q) = 1/2 + I A mit A = Im Q (reell antisymmetrisch, N3: Re Q = 1/2), auf E+ eingeschraenkt.
Wenn [Q, I] = 0, dann [A, I] = 0 und beide Lesarten stimmen auf E+ ueberein (I = i dort); sonst werden beide getrennt gezeigt (mit Leck)."""
import importlib.util, io, contextlib, itertools, os
import numpy as np
np.set_printoptions(linewidth=200, suppress=True)
HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.abspath(os.path.join(HERE, "..", ".."))
def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
N = 16; E = np.eye(N); I16 = np.eye(N)
TT = np.array([[mul_rek(E[i], E[j]) for j in range(N)] for i in range(N)])
def mul(x, y): return np.tensordot(x, TT, 1).T @ y
def Lop(x): return np.array([mul(x, E[i]) for i in range(N)]).T
def Rop(x): return np.array([mul(E[i], x) for i in range(N)]).T
def nrm(M): return float(np.linalg.norm(M))
def comm(A, B): return A @ B - B @ A
L8 = Lop(E[8]); R8 = Rop(E[8]); G = -0.5 * L8 - R8
K = np.diag([1.0] + [-1.0] * 15); KGK = K @ G @ K
with contextlib.redirect_stdout(io.StringIO()):
    _spec = importlib.util.spec_from_file_location("fs", os.path.join(RES, "op3_family_su2_right_action_2026_11_14.py"))
    fs = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(fs)
    PSI, SU3, P0, Pc, P3, P3b, Qstar_fs = fs.setup()
assert nrm(np.imag(PSI)) < 1e-14; PSI = np.real(PSI)
def QL(u): return P0 @ (0.5 * I16 - 0.5j * Lop(u)) @ P0 + (2 / 3) * P3 + (1 / 3) * P3b
def QR(u): return P0 @ (0.5 * I16 - 0.5j * Rop(u)) @ P0 + (2 / 3) * P3 + (1 / 3) * P3b
REF = {"Q^L_{+e8}": QL(E[8]), "Q^L_{-e8}": QL(-E[8]), "Q^R_{+e8}": QR(E[8]), "Q^R_{-e8}": QR(-E[8])}
SPECSET = [0.0, 1 / 3, 2 / 3, 1.0]; SPEC_MULT = {0.0: 2, 1 / 3: 6, 2 / 3: 6, 1.0: 2}

omega = np.exp(2j * np.pi / 3)
def lab_psi(z):
    for nm, v in (("1", 1.0), ("w", omega), ("wbar", np.conj(omega))):
        if abs(z - v) < 1e-6: return nm
    return f"{z:.3f}"
def lab_g(x): return f"{x:+.3f}"
Pk = np.zeros((N, N)); Pk[0, 0] = Pk[8, 8] = 1
Pd = np.zeros((N, N)); Pd[7, 7] = Pd[15, 15] = 1
Pcol = I16 - P0
print("=" * 112); print("H410 (k638): Vorzeichenbit der Ladungsachse unter S6.  Python (numpy), Sedenionen 16-dim"); print("=" * 112)
print(f"Bausteine: R(e8)^2 = -1: {nrm(R8 @ R8 + I16):.1e}; R(e8) antisymmetrisch {nrm(R8 + R8.T):.1e}; [G, R8] = {nrm(comm(G, R8)):.3f}; [L8, R8] = {nrm(comm(L8, R8)):.3f}; "
      f"[psi, R8] = {nrm(comm(PSI, R8)):.1e}; [P0, R8] = {nrm(comm(P0, R8)):.1e}; [Pk, R8] = {nrm(comm(Pk, R8)):.1e}; [Pd, R8] = {nrm(comm(Pd, R8)):.1e}; "
      f"[P3, R8] = {nrm(comm(P3, R8)):.1e}; [P3b, R8] = {nrm(comm(P3b, R8)):.1e}; [su3, R8] max = {max(nrm(comm(s, R8)) for s in SU3):.1e}")
print(f"Zerlegung G^2: Kern (e0,e8) -9/4: {nrm((G@G)[np.ix_([0,8],[0,8])] + 9/4*np.eye(2)):.1e}; Richtungen -1/4: {nrm(np.delete(np.delete(G@G,[0,8],0),[0,8],1) + np.eye(14)/4):.1e}")

def split(W, X, tol=1e-7):
    """W: orthonormale Spalten (Unterraum). X hermitesch. Rueckgabe: Liste (Eigenwert, W_neu), Leck ||(1-WW^+) X W||."""
    leak = nrm(X @ W - W @ (W.conj().T @ X @ W))
    if W.shape[1] == 0: return [], 0.0
    w, V = np.linalg.eigh((W.conj().T @ X @ W + (W.conj().T @ X @ W).conj().T) / 2)
    groups = []
    for k in range(len(w)):
        for g in groups:
            if abs(w[g[0]] - w[k]) < tol: g.append(k); break
        else: groups.append([k])
    out = []
    for g in groups:
        Wg = W @ V[:, g]; Qm, _ = np.linalg.qr(Wg); out.append((float(w[g[0]]), Qm))
    return out, leak
def qlabel(q):
    for v, s in ((0, "0"), (1/3, "1/3"), (2/3, "2/3"), (1, "1")):
        if abs(q - v) < 1e-6: return s
    return f"{q:.4f}"
GEN = {("neutral", "0"): 1, ("neutral", "1"): 1, ("3", "2/3"): 3, ("3bar", "1/3"): 3}

results = {}
for sc in (+1, -1):
    I = sc * R8
    PE = (I16 - 1j * I) / 2
    wE, VE = np.linalg.eigh((PE + PE.conj().T) / 2); Eb = VE[:, wE > 0.5]
    print("\n" + "#" * 112); print(f"##### TEIL A/C fuer sign(c) = {sc:+d}:  I = {sc:+d}*R(e8);  dim E+ = {Eb.shape[1]} (komplex); Spur P_E = {np.trace(PE).real:.3f}; P_E Projektor: {nrm(PE@PE-PE):.1e}, hermitesch {nrm(PE-PE.conj().T):.1e}")
    print(f"  Kontrolle I v = i v auf E+: {nrm(I @ Eb - 1j * Eb):.1e}; dim E+ cap C(x)H_n = {int(round(np.trace(PE@P0).real))}: Kern (e0,e8) {int(round(np.trace(PE@Pk).real))}, Richtungen (e7,e15) {int(round(np.trace(PE@Pd).real))}, farbig {int(round(np.trace(PE@Pcol).real))}")
    print(f"  Block-Projektoren vertauschen mit P_E: Pk {nrm(comm(Pk,PE)):.1e}, Pd {nrm(comm(Pd,PE)):.1e}, Pcol {nrm(comm(Pcol,PE)):.1e}, P3 {nrm(comm(P3,PE)):.1e}, P3b {nrm(comm(P3b,PE)):.1e}; psi {nrm(comm(PSI,PE)):.1e}; G {nrm(comm(G,PE)):.1e}")
    for nm, Q in REF.items():
        A = (Q - Q.conj()) / (2j)                      # Im Q (reell antisymmetrisch)
        Re = (Q + Q.conj()) / 2
        QI = 0.5 * I16 + I @ A.real                    # Lesart (1)
        print("\n  " + "-" * 100); print(f"  {nm}, sign(c) = {sc:+d}")
        print(f"    Re Q = 1/2: {nrm(Re - 0.5*I16):.1e}; A = Im Q reell {nrm(np.imag(A)):.1e}, antisymmetrisch {nrm(A.real + A.real.T):.1e}")
        print(f"    ||[Q, I]|| = {nrm(comm(Q, I)):.4f};  ||[A, I]|| = {nrm(comm(A.real, I)):.4f};  ||[Q_I, I]|| = {nrm(comm(QI, I)):.4f}")
        print(f"    Q_I = 1/2 + I A: hermitesch {nrm(QI - QI.conj().T):.1e}; reell {nrm(np.imag(QI)):.1e}; Q_I - Q auf E+ (||(Q_I - Q) P_E||) = {nrm((QI - Q) @ PE):.4f}")
        for lesart, Qx in (("Lesart (2): Q mit aeusserem i auf E+", Q), ("Lesart (1): Q_I = 1/2 + I A auf E+", QI)):
            leakQ = nrm(Qx @ Eb - Eb @ (Eb.conj().T @ Qx @ Eb))
            Qr = Eb.conj().T @ Qx @ Eb; Qr = (Qr + Qr.conj().T) / 2
            ev = np.round(np.sort(np.linalg.eigvalsh(Qr)), 6)
            print(f"    {lesart}: Leck ||(1-P_E) Q P_E|| = {leakQ:.1e}; Spektrum auf E+ (8): {ev}")
            # Zerlegung: Block -> Farbe -> q -> (G, psi)
            Pq_all = lambda q: None
            rows = []
            for bname, Pb in (("Kern(e0,e8)", Pk), ("Richt.(e7,e15)", Pd), ("farbig", Pcol)):
                Wb, _ = np.linalg.qr(PE @ Pb @ np.linalg.pinv(np.eye(N)) )  if False else (None, None)
                # Unterraum E+ cap Block: Eigenraum zum Eigenwert 1 von Eb^+ Pb Eb
                Mb = Eb.conj().T @ Pb @ Eb; wb, Vb = np.linalg.eigh((Mb + Mb.conj().T) / 2)
                Wb = Eb @ Vb[:, wb > 0.5]
                if Wb.shape[1] == 0: continue
                for cname, Pc_ in (("neutral", P0), ("3", P3), ("3bar", P3b)):
                    sub, lk = split(Wb, Pc_)
                    for val, Wc in sub:
                        if abs(val - 1) > 1e-6: continue
                        for q, Wq in split(Wc, Qx)[0]:
                            for g, Wg in split(Wq, -1j * G)[0]:
                                Mp = Wg.conj().T @ PSI @ Wg; pe = np.linalg.eigvals(Mp)
                                rows.append((bname, cname, qlabel(q), g, Wg.shape[1], sorted(lab_psi(z) for z in pe), nrm(PSI @ Wg - Wg @ Mp), nrm(G @ Wg - Wg @ (Wg.conj().T @ G @ Wg))))
            tot = sum(r[4] for r in rows)
            print(f"      Zerlegung (Block, Farbe, q, G/i, psi): Summe der Dimensionen {tot}")
            for r in rows:
                print(f"        {r[0]:15s} Farbe {r[1]:8s} q = {r[2]:>4s}  G/i = {lab_g(r[3])} (|G| = {abs(r[3]):.3f})  Dim {r[4]}  psi: {r[5]}  (Leck psi {r[6]:.0e}, G {r[7]:.0e})")
            cnt = {}
            for r in rows: cnt[(r[1], r[2])] = cnt.get((r[1], r[2]), 0) + r[4]
            ok = (cnt == GEN)
            print(f"      Teilcheninhalt (Farbe, q) -> Zahl: {dict(sorted(cnt.items()))}; = eine Generation (nu 1, e+ 1, u 3 mit 2/3 im 3, dbar 3 mit 1/3 im 3bar): {ok}")
            # Kern N = ker Q (ganz C(x)S) und N cap E+
            for lbl, Qn in (("ker Q (aeusseres i)", Q), ("ker Q_I", QI)):
                wq, Vq = np.linalg.eigh((Qn + Qn.conj().T) / 2); Nv = Vq[:, np.abs(wq) < 1e-8]
                PN = Nv @ Nv.conj().T
                # Schnitt N cap E+: Eigenraum 1 von P_N P_E P_N
                M2 = Nv.conj().T @ PE @ Nv; w2, V2 = np.linalg.eigh((M2 + M2.conj().T) / 2); W2 = Nv @ V2[:, w2 > 1 - 1e-8]
                dimcap = W2.shape[1]
                if dimcap:
                    Mp = W2.conj().T @ PSI @ W2; pe = np.linalg.eigvals(Mp); lk = nrm(PSI @ W2 - W2 @ Mp)
                    gk = nrm(G @ W2 - W2 @ (W2.conj().T @ G @ W2)); ge = np.linalg.eigvals(W2.conj().T @ G @ W2) / 1j
                    print(f"      {lbl} ({Nv.shape[1]}-dim): N cap E+ Dimension {dimcap}; psi auf N cap E+: {[lab_psi(z) for z in pe]} (Leck {lk:.0e}); G/i: {np.round(ge.real,3)} (Leck {gk:.0e})")
                else:
                    print(f"      {lbl} ({Nv.shape[1]}-dim): N cap E+ Dimension 0")
            results[(sc, nm, lesart[:10])] = (cnt, ok, leakQ)

print("\n##### TABELLE D (Python): Inhalt je (Ladung, sign(c), Lesart) #####")
for (sc, nm, ls), (cnt, ok, lk) in results.items():
    print(f"  sign(c) = {sc:+d}  {nm:10s} {ls}  Leck {lk:.0e}  Inhalt = Generation: {ok}  {dict(sorted(cnt.items()))}")
print("Ende k638.")
