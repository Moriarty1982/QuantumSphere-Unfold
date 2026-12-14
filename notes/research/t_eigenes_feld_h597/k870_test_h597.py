"""H597 (k870): T als negativer Frequenzzweig von D_theta. Vorab: Vorab_H597_T_eigenes_Feld.md (Commit 6693a088).
Aufruf: python3 k870_test_h597.py > k870_out.txt
Sedenionen wie k253/k840: (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)); J_B = L8.C16, X = R8.C16, J_L = L8^-1 R8."""
import numpy as np
from scipy.linalg import null_space
nrm = np.linalg.norm; N = 16; rng = np.random.default_rng(870); I = np.eye(N)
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
JB = L8 @ C16; X = R8 @ C16; JL = np.linalg.inv(L8) @ R8; G = -0.5 * L8 - R8
def units(t):
    return [np.cos(t) * LB[i] + np.sin(t) * LB[i + 8] for i in range(1, 8)] + [L8]
THETAS = [0.0, np.pi / 12, np.pi / 6, np.pi / 4, np.pi / 3, 0.7, 2 * np.pi / 3]

print("=" * 90); print("Teil a: Antikommutation mit den acht Einheiten von D_theta"); print("=" * 90)
chk("J_B symmetrisch, J_B^2 = 1, reell", nrm(JB - JB.T) < 1e-12 and nrm(JB @ JB - I) < 1e-12)
for t in THETAS:
    Ls = units(t)
    cl = max(nrm(Ls[i] @ Ls[j] + Ls[j] @ Ls[i] + 2 * (i == j) * I) for i in range(8) for j in range(8))
    row = []
    for nm, g in (("J_B", JB), ("X", X), ("J_L", JL), ("C16", C16), ("G", G)):
        ac = max(nrm(g @ L + L @ g) for L in Ls); cm = max(nrm(g @ L - L @ g) for L in Ls)
        row.append("%s: max|{g,L}| %.1e, max|[g,L]| %.1e" % (nm, ac, cm))
    print("theta = %.4f  Clifford %.1e  ||  %s" % (t, cl, " ; ".join(row)))
# pro Einheit bei theta != 0
t = np.pi / 6; Ls = units(t)
print("theta = pi/6 je Einheit {J_B,L_j}:", [round(float(nrm(JB @ L + L @ JB)), 6) for L in Ls])
print("Einzelteile: {J_B, L(e_i)} (i=1..7):", [round(float(nrm(JB @ LB[i] + LB[i] @ JB)), 6) for i in range(1, 8)],
      "; {J_B, L(e_{i+8})} (i=1..7):", [round(float(nrm(JB @ LB[i + 8] + LB[i + 8] @ JB)), 6) for i in range(1, 8)],
      "; [J_B, L(e_{i+8})]:", [round(float(nrm(JB @ LB[i + 8] - LB[i + 8] @ JB)), 6) for i in range(1, 8)])
a0 = max(nrm(JB @ L + L @ JB) for L in units(0.0)) < 1e-12
aall = all(max(nrm(JB @ L + L @ JB) for L in units(t)) < 1e-12 for t in THETAS)
chk("a(0): J_B antikommutiert mit allen acht Einheiten bei theta = 0", a0)
print("INFO a (alle theta): %s" % aall)
# Welche theta? feines Gitter
tg = np.linspace(0, np.pi, 721); ok = [tt for tt in tg if max(nrm(JB @ L + L @ JB) for L in units(tt)) < 1e-10]
print("Antikommutation auf Gitter 0..pi (721 Punkte) erfuellt bei theta/pi =", [round(x / np.pi, 4) for x in ok])
# Ein anderes Element, das fuer alle theta antikommutiert? Suche im linearen Raum
def anti_space(t):
    Ls = units(t); M = np.vstack([np.kron(L.T, I) + np.kron(I, L) for L in Ls])  # vec(S L + L S) = (L^T x I + I x L) vec S  (column-major)
    return M
Ms = np.vstack([anti_space(t) for t in (0.0, 0.3, 1.1)])
ns = null_space(Ms); print("Dimension der Matrizen S mit {S, L_j(theta)} = 0 fuer theta = 0; 0,3; 1,1 zugleich:", ns.shape[1])
ns0 = null_space(anti_space(0.0)); print("Dimension bei theta = 0 allein:", ns0.shape[1])

from scipy.linalg import expm
print("\nNachtrag a (Spin-Lift S(theta) = exp(theta G), H247): fuer jedes theta gibt es genau ein S mit {S, L_j(theta)} = 0?")
for t in THETAS:
    d = null_space(anti_space(t)).shape[1]; St = expm(t * G); JBt = St @ JB @ St.T
    print("theta = %.4f: Dimension %d; J_B(theta) = S J_B S^T antikommutiert: %.1e; ||J_B(theta) - J_B|| = %.3f; J_B(theta) in span{1,J_B,X,J_L,C16}? Rest %.3f" % (
        t, d, max(nrm(JBt @ L + L @ JBt) for L in units(t)), nrm(JBt - JB),
        nrm(JBt - sum(c * M for c, M in zip(np.linalg.lstsq(np.array([M.ravel() for M in (I, JB, X, JL, C16)]).T, JBt.ravel(), rcond=None)[0], (I, JB, X, JL, C16))))))
chk("J_B(theta) = exp(theta G) J_B exp(-theta G) ist fuer jedes theta die einzige Ladungskonjugation", all(
    null_space(anti_space(t)).shape[1] == 1 and max(nrm(expm(t * G) @ JB @ expm(t * G).T @ L + L @ expm(t * G) @ JB @ expm(t * G).T) for L in units(t)) < 1e-10 for t in THETAS))

print("\nZweige: H(k) = i sum k_j L_j (theta = 0)")
Ls = units(0.0); maxdim = 0; maxmap = 0
for _ in range(50):
    k = rng.normal(size=8); H = 1j * sum(k[j] * Ls[j] for j in range(8)); kk = nrm(k)
    w, V = np.linalg.eigh(H); Vp = V[:, w > 0]; Vm = V[:, w < 0]
    maxdim = max(maxdim, abs(Vp.shape[1] - 8) + abs(Vm.shape[1] - 8), np.abs(np.abs(w) - kk).max())
    P_m = Vm @ Vm.conj().T; maxmap = max(maxmap, nrm(P_m @ JB @ Vp - JB @ Vp))
    maxh = nrm(H - H.conj().T)
chk("H(k) hermitesch, Eigenwerte +-|k| je 8-fach (50 k)", maxdim < 1e-10 and maxh < 1e-12, "Abw %.1e" % maxdim)
chk("J_B bildet Zweig +|k| auf -|k| ab (theta = 0, 50 k)", maxmap < 1e-10, "Abw %.1e" % maxmap)

print("\n" + "=" * 90); print("Teil b: Ladungskonjugation A = K J_B (theta = 0)"); print("=" * 90)
# Ebene Welle F = exp(i(k.x - w t)) v, D_theta F = 0 <=> w v = H(k) v. Bild: J_B conj(F) = exp(-i(k.x - w t)) J_B conj(v): Impuls -k, Frequenz -w
res = 0
for _ in range(50):
    k = rng.normal(size=8); H = 1j * sum(k[j] * Ls[j] for j in range(8)); w, V = np.linalg.eigh(H); v = V[:, -1]; om = w[-1]
    vb = JB @ v.conj(); Hm = 1j * sum(-k[j] * Ls[j] for j in range(8))
    res = max(res, nrm(Hm @ vb - (-om) * vb))
chk("K J_B: Loesung (k, w) -> Loesung (-k, -w)", res < 1e-10, "Rest %.1e" % res)
chk("F = J_B conj(F) vertraeglich: (J_B K)^2 = J_B conj(J_B) = 1", nrm(JB @ JB.conj() - I) < 1e-12)
# Zaehlung freier reeller Parameter je Paar (k, -k): ohne Bedingung 2 x 16 komplexe Amplituden (je k 16 komplex = 32 reell), mit Bedingung halbiert
k = rng.normal(size=8)
Hk = 1j * sum(k[j] * Ls[j] for j in range(8)); Hmk = 1j * sum(-k[j] * Ls[j] for j in range(8))
# Bedingung koppelt a(-k) = J_B conj(a(k)): lineare reelle Abbildung, Rang
def realify(M): return np.block([[M.real, -M.imag], [M.imag, M.real]])
Kc = np.diag([1.0] * 16 + [-1.0] * 16)   # komplexe Konjugation in realisierter Form
Cond = np.hstack([realify(JB) @ Kc, -np.eye(32)])   # J_B conj(a_k) - a_{-k} = 0
print("Reelle Parameter des Paars (k,-k): ohne Bedingung 64, Rang der Bedingung %d -> mit Bedingung %d" % (np.linalg.matrix_rank(Cond), 64 - np.linalg.matrix_rank(Cond)))
# negativer Zweig bei -k festgelegt durch positiven bei k?
w, V = np.linalg.eigh(Hk); Vp = V[:, w > 0]
wm, Vmm = np.linalg.eigh(Hmk); Vneg_mk = Vmm[:, wm < 0]
img = JB @ Vp.conj(); chk("J_B conj(Zweig +|k| bei k) = Zweig -|k| bei -k (Unterraum gleich)", nrm(Vneg_mk @ Vneg_mk.conj().T @ img - img) < 1e-10)

print("\n" + "=" * 90); print("Teil c: Energieformen"); print("=" * 90)
# Mode F+(t,x) = exp(i(k.x - w t)) v, w = +|k|. E1 = <F, H F> (Dichte, je Volumen), Q = <F,F>, E2 = 1/2(|dF/dt|^2 + |grad F|^2) (8 Raumrichtungen)
mx = [0, 0, 0]
for _ in range(50):
    k = rng.normal(size=8); H = 1j * sum(k[j] * Ls[j] for j in range(8)); w, V = np.linalg.eigh(H); v = V[:, -1]; om = w[-1]
    # J_B-Bild mit Zeitumkehr: G(t,x) = J_B F(-t,x) = exp(i(k.x + w t)) J_B v -> Frequenz -w, Impuls k
    u = JB @ v
    E1p = np.real(v.conj() @ H @ v); E1m = np.real(u.conj() @ H @ u)
    Qp = np.real(v.conj() @ v); Qm = np.real(u.conj() @ u)
    E2p = 0.5 * (om ** 2 + nrm(k) ** 2) * Qp; E2m = 0.5 * (om ** 2 + nrm(k) ** 2) * Qm
    mx[0] = max(mx[0], abs(E1p + E1m)); mx[1] = max(mx[1], abs(Qp - Qm)); mx[2] = max(mx[2], abs(E2p - E2m))
    resG = nrm(H @ u - (-om) * u)
chk("J_B-Bild (t -> -t) ist Loesung mit Frequenz -|k|", resG < 1e-10)
chk("E1 kehrt das Vorzeichen (E1(Bild) = -E1)", mx[0] < 1e-10, "%.1e" % mx[0])
chk("Q = <F,F> bleibt", mx[1] < 1e-12)
chk("E2 (zweite Ordnung) bleibt", mx[2] < 1e-10)
# Mit Bedingung F = J_B conj F: Feld aus a(k) v_+ e^{i(kx-wt)} + Bild -> E1 gesamt
tot = []
for _ in range(20):
    k = rng.normal(size=8); H = 1j * sum(k[j] * Ls[j] for j in range(8)); w, V = np.linalg.eigh(H)
    a = rng.normal(size=8) + 1j * rng.normal(size=8); vp = V[:, w > 0] @ a; vm = V[:, w < 0] @ (rng.normal(size=8) + 1j * rng.normal(size=8))
    # a(k) = vp + vm (beide Zweige bei k); a(-k) = J_B conj(a(k)). E1 = <a_k,H_k a_k> + <a_-k,H_-k a_-k>
    ak = vp + vm; amk = JB @ ak.conj(); Hm = 1j * sum(-k[j] * Ls[j] for j in range(8))
    e_pair = np.real(ak.conj() @ H @ ak + amk.conj() @ Hm @ amk)
    tot.append((e_pair, 2 * np.real(vp.conj() @ H @ vp), 2 * np.real(vm.conj() @ H @ vm)))
mxd = max(abs(e - (p + m)) for e, p, m in tot)
print("Mit Bedingung: Beispiele (E1 des Paars, 2 E1(+Zweig bei k), 2 E1(-Zweig bei k)):", [tuple(round(float(x), 3) for x in tt) for tt in tot[:3]])
# Erste Fassung dieser Pruefung erwartete E1 indefinit (Erwartung im Skript, nicht in der Vorab-Notiz); Lauf 1 zeigte E1 = 0. Jetzt Bericht:
chk("Mit Bedingung F = J_B conj F ist E1 identisch null (Paar k,-k)", max(abs(e) for e, _, _ in tot) < 1e-9, "max|E1| %.1e" % max(abs(e) for e, _, _ in tot))

print("\n" + "=" * 90); print("Teil e: Deckel (Kopplung Mode - J_B-Bild)"); print("=" * 90)
# Zwei-Moden-Modell: Basis (v, J_B v), H0 = diag(w, -w); Kopplung V = g [[0,1],[1,0]] (hermitesch) bzw. V = g [[0,1],[-1,0]] (J-selbstadjungiert, eta = diag(1,-1))
import itertools
jh = 0; jk = None
for w0 in (0.5, 1.0, 2.0):
    for g in np.linspace(0.01, 3, 300):
        Hh = np.array([[w0, g], [g, -w0]]); ev = np.linalg.eigvals(Hh); jh = max(jh, abs(np.imag(ev)).max())
        Hk2 = np.array([[w0, g], [-g, -w0]]); ev2 = np.linalg.eigvals(Hk2)
        if jk is None and abs(np.imag(ev2)).max() > 1e-9: jk = (w0, g)
chk("(i) hermitesche Kopplung: Eigenwerte stets reell, kein Jordan-Punkt", jh < 1e-12)
print("(ii) Krein-Kopplung [[w,g],[-g,-w]]: Eigenwerte +-sqrt(w^2 - g^2), Jordan bei g = w; erster komplexer Wert bei (w,g) =", jk)
# Ist eine hermitesche Kopplung auf ganzem S J_B-vertraeglich? Massenterm m*L(e8)? D_theta + m: pruefe ob Massenterm i m Gamma hermitesch
Hm = 1j * sum(k[j] * Ls[j] for j in range(8))
for nm, Mt in (("m*C16", C16), ("m*X", X), ("m*J_L", JL), ("m*J_B", JB)):
    w_ = np.linalg.eigvals(Hm + 0.7 * Mt)
    print("Massenartiger Term %-6s: hermitesch %s, max|Im Eigenwert| %.1e" % (nm, nrm((Hm + 0.7 * Mt) - (Hm + 0.7 * Mt).conj().T) < 1e-12, abs(np.imag(w_)).max()))

print("\nSUMME: %d PASS, %d FAIL" % tuple(PASS))
