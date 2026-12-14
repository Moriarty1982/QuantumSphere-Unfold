"""H598 (k871): Ist T in der Zeit des Bestands (S6) ein eigenes Feld? Vorab: Vorab_H598_T_eigenes_Feld_S6.md (Commit 257b224b).
Aufruf: python3 k871_test_h598.py > k871_out.txt
Sedenionen wie k253/k840/k870: (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)); J_B = L8.C16, X = R8.C16, J_L = L8^-1 R8,
G = -L8/2 - R8 (H247), I = R(e8) (S6, c > 0), H_S = I.G (Bestandsenergie, H404)."""
import numpy as np
from scipy.linalg import null_space
nrm = np.linalg.norm; N = 16; rng = np.random.default_rng(871); Id = np.eye(N)
PASS = [0, 0]
def chk(lab, ok, info=""):
    PASS[0 if ok else 1] += 1; print(("PASS " if ok else "FAIL ") + lab + (" | " + info if info else ""))
def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])
E = np.eye(N)
LB = [np.array([mul(E[i], E[k]) for k in range(N)]).T for i in range(N)]
RB = [np.array([mul(E[k], E[i]) for k in range(N)]).T for i in range(N)]
L8, R8 = LB[8], RB[8]; C16 = np.diag([1.0] * 8 + [-1.0] * 8)
JB = L8 @ C16; X = R8 @ C16; JL = np.linalg.inv(L8) @ R8; G = -0.5 * L8 - R8; I = R8
def units(t):
    return [np.cos(t) * LB[i] + np.sin(t) * LB[i + 8] for i in range(1, 8)] + [L8]
THETAS = [0.0, np.pi / 12, np.pi / 6, np.pi / 4, np.pi / 3, 0.7, 2 * np.pi / 3]
ac = lambda A, B: nrm(A @ B + B @ A); cm = lambda A, B: nrm(A @ B - B @ A)

print("=" * 90); print("Vorbereitung"); print("=" * 90)
chk("I = R8: I^2 = -1, antisymmetrisch", nrm(I @ I + Id) < 1e-12 and nrm(I + I.T) < 1e-12)
chk("Klein-Gruppe: R8 = L8 J_L", nrm(R8 - L8 @ JL) < 1e-12)
chk("[J_B, J_L] = 0 und {J_B, L8} = 0", cm(JB, JL) < 1e-12 and ac(JB, L8) < 1e-12)

print("\n" + "=" * 90); print("Teil a: D_theta mit innerer Einheit I = R8"); print("=" * 90)
for t in THETAS:
    Ls = units(t)
    print("theta = %.4f: max|[R8, L_j]| = %.3f ; je Einheit: %s" % (t, max(cm(R8, L) for L in Ls), [round(float(cm(R8, L)), 3) for L in Ls]))
tg = np.linspace(0, 2 * np.pi, 721)
okg = [tt for tt in tg if max(cm(R8, L) for L in units(tt)) < 1e-10]
print("Gitter 721 Punkte in [0, 2pi]: [R8, L_j(theta)] = 0 fuer alle j bei theta/pi =", [round(x / np.pi, 4) for x in okg])
a_all = len(okg) == 0 and False
print("Einzelteile: [R8, L(e_i)] i=1..7:", [round(float(cm(R8, LB[i])), 3) for i in range(1, 8)],
      "; [R8, L(e_{i+8})]:", [round(float(cm(R8, LB[i + 8])), 3) for i in range(1, 8)], "; [R8, L8]:", round(float(cm(R8, L8)), 3))
# Gibt es irgendeine komplexe Struktur K (K^2 = -1) mit [K, L_j(theta)] = 0 fuer alle j? Kommutant-Dimension
def comm_space(Ls):
    return np.vstack([np.kron(L.T, Id) - np.kron(Id, L) for L in Ls])
for t in (0.0, np.pi / 6, 0.7):
    ns = null_space(comm_space(units(t))); print("theta = %.4f: Dimension des Kommutanten der acht Einheiten = %d" % (t, ns.shape[1]))
    # enthaelt der Kommutant R8? G? Projektion
    B = ns
    for nm, M in (("R8", R8), ("G", G), ("L8", L8)):
        v = M.ravel(order="F"); r = nrm(v - B @ (B.T @ v)) / nrm(v); print("   Anteil von %s ausserhalb des Kommutanten: %.3f" % (nm, r))
ns0 = null_space(comm_space(units(0.0)))
# Komplexe Strukturen im Kommutanten bei theta = 0: Kommutant ist Algebra; Elemente mit K^2 = -1 suchen (Basis-Kombinationen)
Ks = [ns0[:, i].reshape(N, N, order="F") for i in range(ns0.shape[1])]
cand = []
for K in Ks:
    s = np.sqrt(abs(np.trace(K @ K)) / N) if abs(np.trace(K @ K)) > 1e-9 else 0
    if s > 0:
        Kn = K / s
        if nrm(Kn @ Kn + Id) < 1e-8: cand.append(Kn)
print("theta = 0: Basiselemente des Kommutanten mit K^2 = -1 (nach Normierung):", len(cand))
# Zweige von H_K(k) = K sum k_j L_j fuer eine komplexe Struktur K im Kommutanten (falls vorhanden)
if cand:
    K = cand[0]; Ls = units(0.0); mx = 0; jbmap = []
    for _ in range(30):
        k = rng.normal(size=8); H = K @ sum(k[j] * Ls[j] for j in range(8)); w = np.linalg.eigvalsh((H + H.T) / 2)
        mx = max(mx, nrm(H - H.T), np.abs(np.abs(w) - nrm(k)).max())
    print("H_K(k) = K sum k L: symmetrisch und Eigenwerte +-|k|: Abw %.1e" % mx)
    print("  K-Linearitaet von J_B: |[J_B,K]| = %.3f, |{J_B,K}| = %.3f" % (cm(JB, K), ac(JB, K)))
    print("  Bezug von K zu R8, L8, G: |K - R8| %.3f, |K + R8| %.3f, |K - L8| %.3f, |K + L8| %.3f" % (nrm(K - R8), nrm(K + R8), nrm(K - L8), nrm(K + L8)))
    print("  [K, G] = %.3f" % cm(K, G))
a_holds = len(okg) > 0
chk("Bericht a: [R8, L_j(theta)] = 0 gilt NICHT fuer alle Einheiten (D_theta nicht I-linear)", not a_holds,
    "Treffer im Gitter: %d" % len(okg))

print("\n" + "=" * 90); print("Teil b: Paritaet der Bestandsenergie H_S = I G"); print("=" * 90)
HS = I @ G
print("H_S symmetrisch: %.1e ; Eigenwerte: %s" % (nrm(HS - HS.T), np.round(np.linalg.eigvalsh((HS + HS.T) / 2), 6)))
chk("H_S symmetrisch und positiv definit (Eigenwerte 3/2 x 2, 1/2 x 14)",
    nrm(HS - HS.T) < 1e-12 and np.allclose(sorted(np.linalg.eigvalsh(HS)), sorted([1.5] * 2 + [0.5] * 14)))
chk("{J_B, R8} = 0 (J_B I-antilinear)", ac(JB, R8) < 1e-12)
chk("{J_B, G} = 0", ac(JB, G) < 1e-12)
chk("J_B H_S J_B = H_S (Bestandsenergie J_B-gerade)", nrm(JB @ HS @ JB - HS) < 1e-12)
for nm, g in (("J_B", JB), ("X", X), ("J_L", JL), ("C16", C16), ("L8", L8)):
    gi = np.linalg.inv(g)
    print("%-4s: [g,I] %.3f {g,I} %.3f | [g,G] %.3f {g,G} %.3f | g H_S g^-1 = H_S: %.1e ; = -H_S: %.1e" % (
        nm, cm(g, I), ac(g, I), cm(g, G), ac(g, G), nrm(g @ HS @ gi - HS), nrm(g @ HS @ gi + HS)))

print("\n" + "=" * 90); print("Teil c: Zerlegung V / J_B V mit entgegengesetztem H_S-Vorzeichen"); print("=" * 90)
found = 0; minrat = np.inf
for trial in range(2000):
    d = rng.integers(1, 5); A = rng.normal(size=(N, d)); V = np.hstack([A, I @ A])  # I-invariant
    Q, _ = np.linalg.qr(V); Q = Q[:, :np.linalg.matrix_rank(V)]
    W = JB @ Q; hV = np.linalg.eigvalsh(Q.T @ HS @ Q); hW = np.linalg.eigvalsh(W.T @ HS @ W)
    minrat = min(minrat, hV.min(), hW.min())
    if (hV.max() < 0 and hW.min() > 0) or (hV.min() > 0 and hW.max() < 0): found += 1
print("2000 zufaellige I-invariante V: Zerlegungen mit entgegengesetztem Vorzeichen: %d ; kleinster Eigenwert von H_S auf V bzw. J_B V: %.4f" % (found, minrat))
chk("Exakt: H_S positiv definit => keine Zerlegung moeglich; Zufallssuche 0 von 2000", found == 0 and np.linalg.eigvalsh(HS).min() > 0)
# Kontrolle: mit einer indefiniten Energie (Krein-Form H_S C16) gaebe es eine
HK = (HS @ C16 + C16 @ HS) / 2
print("Kontrolle: indefinite Form (H_S C16 symmetrisiert): Signatur (+%d, -%d), J_B HK J_B = -HK: %.1e" % (
    (np.linalg.eigvalsh(HK) > 1e-9).sum(), (np.linalg.eigvalsh(HK) < -1e-9).sum(), nrm(JB @ HK @ JB + HK)))

print("\n" + "=" * 90); print("Teil d: D_theta-Zweige gegen Bestandszeit"); print("=" * 90)
# Da a nicht gilt, H_I(k) = I sum k L ist nicht symmetrisch. Bericht: Spektrum, Nicht-Normalitaet; und Zweige in aeusserem C (H597) unter I
Ls = units(0.0); dev = 0; nonsym = 0
for _ in range(30):
    k = rng.normal(size=8); H = I @ sum(k[j] * Ls[j] for j in range(8))
    nonsym = max(nonsym, nrm(H - H.T) / nrm(H)); ev = np.linalg.eigvals(H); dev = max(dev, np.abs(ev.imag).max() / nrm(k))
print("H_I(k) = R8 sum k L (theta = 0): relativer antisymmetrischer Anteil max %.3f ; max |Im Eigenwert|/|k| %.3f" % (nonsym, dev))
k = rng.normal(size=8); H = I @ sum(k[j] * Ls[j] for j in range(8)); print("  Beispiel-Eigenwerte / |k|:", np.round(np.sort_complex(np.linalg.eigvals(H) / nrm(k)), 4))
# Aeusseres C (H597): Zweig +|k| von i sum k L. Bestandsenergie H_S auf beiden Zweigen (als hermitesche Form) und unter J_B (mit K)
mxd = 0; vals = []
for _ in range(30):
    k = rng.normal(size=8); Hc = 1j * sum(k[j] * Ls[j] for j in range(8)); w, V = np.linalg.eigh(Hc)
    Vp = V[:, w > 0]; Vm = V[:, w < 0]
    ep = np.linalg.eigvalsh(Vp.conj().T @ HS @ Vp); em = np.linalg.eigvalsh(Vm.conj().T @ HS @ Vm)
    vals.append((ep.min(), em.min())); mxd = max(mxd, nrm(Vm.conj().T @ JB @ Vp.conj() @ (Vp.T @ Vp.conj()) ) )
print("H_S (hermitesch fortgesetzt) auf Zweig +|k| min %.3f, auf Zweig -|k| min %.3f (30 k): beide positiv" % (min(v[0] for v in vals), min(v[1] for v in vals)))
chk("Bestandsenergie H_S auf beiden D_theta-Zweigen positiv (kein negativer Zweig in der Bestandsenergie)", min(min(v) for v in vals) > 0)
print("\nErgebnis: %d PASS, %d FAIL" % tuple(PASS))
