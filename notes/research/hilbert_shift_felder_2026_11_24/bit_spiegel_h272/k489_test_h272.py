"""k489 (Test H272): Vorzeichenbit der theta12-Stoerung. Teil A (nicht blind): Spektrum gerade in s, Spin-1-Form, |U_e1|^2, Kommutator.
Teil B (blind): B1 Spiegel der Feldgleichung auf den Sedenionen, B2 Kantenbetraege gegen Ortsphasen.
Vorab: Vorab_H272_Bit_Spiegel.md (Commit 419bb49). Modell ueber k485 (Maschinerie k475/k482), Sedenionen wie k486.
Aufruf aus diesem Ordner: python3 k489_test_h272.py > k489_out.txt
"""
import os, io, contextlib, itertools
import numpy as np
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__))
K485 = os.path.join(HERE, "..", "bit_suche_h268", "k485_test_h268.py")
ns = {"__name__": "k485_import", "__file__": K485}
cwd = os.getcwd(); os.chdir(os.path.dirname(K485))
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(K485).read(), ns)
os.chdir(cwd)
m, X, C, scaled, Wmat, PIS, Nhat, eig_sorted, angles, zf, do_exact = (ns[k] for k in
    ("m", "X", "C", "scaled", "Wmat", "PIS", "Nhat", "eig_sorted", "angles", "zf", "do_exact"))
np.set_printoptions(precision=6, suppress=True, linewidth=160)
Dg = np.diag([1.0, -1.0, 1.0])                       # Basiswechsel: T -> reine Verschiebung S
eps = np.zeros((3, 3, 3))
for a, b, c in itertools.permutations(range(3)): eps[a, b, c] = np.linalg.det(np.eye(3)[[a, b, c]])
Lk = [-1j * eps[k] for k in range(3)]                # (L_k)_ab = -i eps_kab
nh = np.ones(3) / np.sqrt(3); bh = np.array([1, 0, -1]) / np.sqrt(2); e1p = np.array([-1, 2, -1]) / np.sqrt(6); av = np.array([1, 0, 1]) / np.sqrt(2)
def window(zz): return abs(zz[0]) < 2 and abs(zz[1]) < 1 and abs(zz[2]) < 2
def report(lab, Ue, Un):
    V = Ue.conj().T @ Un; S12, S23, S13, J, dl, a21, a31 = angles(V); zz = zf(S12, S23, S13)
    print(f"  {lab:38s} s12 {S12:.5f} ({zz[1]:+6.2f}s)  s23 {S23:.5f} ({zz[2]:+6.2f}s)  s13 {S13:.5f} ({zz[0]:+7.2f}s)  dCP {np.degrees(dl):+8.2f}  "
          f"|Ue1|^2 {abs(V[0,0])**2:.5f}  passt {window(zz)}")
    return window(zz)

print("=" * 110); print("H272 (k489)  Vorzeichenbit: Spektrum, Spin-1-Form, Spiegel der Feldgleichung, Kantenbetraege gegen Ortsphasen"); print("=" * 110)

# ---------------------------------------------------------------- Teil A (nicht blind)
print("\nA1 (nicht blind, symbolisch): charakteristisches Polynom von C(rho, delta) + s (v.L), v beliebig mit v0+v1+v2 = 0")
lam, rho, dl_, s_, v0, v1 = sp.symbols("lambda rho delta s v0 v1", real=True)
S = sp.Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
Csym = sp.eye(3) + rho / sp.sqrt(2) * (sp.exp(sp.I * dl_) * S + sp.exp(-sp.I * dl_) * S.T)
Ls = [sp.Matrix(3, 3, lambda a, b: -sp.I * int(round(eps[k, a, b]))) for k in range(3)]
vv = [v0, v1, -v0 - v1]
Psym = sum((vv[k] * Ls[k] for k in range(3)), sp.zeros(3, 3))
cp = sp.expand(sp.simplify((lam * sp.eye(3) - Csym - s_ * Psym).det().rewrite(sp.cos)))
odd = sp.simplify(sp.expand((cp - cp.subs(s_, -s_)) / 2))
print(f"  ungerader Teil in s: {odd}")
print(f"  s^2-Koeffizient: {sp.factor(sp.simplify(cp.coeff(s_, 2)))}")
vf = sp.symbols("v2", real=True)
Pfull = sum(([v0, v1, vf][k] * Ls[k] for k in range(3)), sp.zeros(3, 3))
cpf = sp.expand(sp.simplify((lam * sp.eye(3) - Csym - s_ * Pfull).det().rewrite(sp.cos)))
print(f"  Kontrolle mit Umlauf-Anteil (v0+v1+v2 != 0), ungerader Teil: {sp.factor(sp.simplify(sp.expand((cpf - cpf.subs(s_, -s_)) / 2)))}")

print("\nA2 (nicht blind): Spin-1-Form in der Basis D = diag(1,-1,1)")
P = scaled(Wmat(PIS["id"]), 1); rho0, d0, _ = m.solve(P, X)
kap = 2 * np.sqrt(2) / 3
Pu = Dg @ P @ Dg
print(f"  P - kappa * (Delta o . L), kappa = 2 sqrt2/3: max Rest {np.abs(Pu - kap * sum(do_exact[k] * Lk[k] for k in range(3))).max():.1e}")
Sn = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], float)
Cu = Dg @ C(rho0, d0) @ Dg
Cform = np.eye(3) + rho0 / np.sqrt(2) * (np.cos(d0) * (Sn + Sn.T) + np.sin(d0) * sum(Lk))
print(f"  C - [1 + rho/sqrt2 (cos d (S+S^T) + sin d (1,1,1).L)]: max Rest {np.abs(Cu - Cform).max():.1e};  rho = {rho0:.7f}, delta_e = {np.degrees(d0):.4f} Grad")
for s in (1, -1):
    r2, d2, _ = m.solve(s * P, X); print(f"  Massenfit s = {s:+d}: rho = {r2:.10f}, delta_e = {np.degrees(d2):.8f} Grad;  Spektrum {np.sort(np.linalg.eigvalsh(C(r2, d2) + s * P))}")
lam0, U0 = np.linalg.eigh(Cu); le = lam0[np.argmin(abs(lam0))]
others = [(l, U0[:, i]) for i, l in enumerate(lam0) if abs(l - le) > 1e-9]
B = kap * do_exact
de = sum(v * (v.conj() @ (sum(B[k] * Lk[k] for k in range(3)) @ nh)) / (le - l) for l, v in others)
Ue = eig_sorted(Cu + Pu)[1]; e = Ue[:, 0] * np.exp(-1j * np.angle(nh @ Ue[:, 0]))
print(f"  Elektron-Vektor (exakt)        : Re(b^, e1perp) = {bh @ e.real:+.5f} {e1p @ e.real:+.5f};  Im = {bh @ e.imag:+.5f} {e1p @ e.imag:+.5f}")
print(f"  Elektron-Vektor (1. Ordnung)   : Re(b^, e1perp) = {bh @ de.real:+.5f} {e1p @ de.real:+.5f};  Im = {bh @ de.imag:+.5f} {e1p @ de.imag:+.5f}")
gs = sorted([1 / (le - l) for l, _ in others]); gbar, dgap = sum(gs) / 2, (gs[1] - gs[0]) / 2
cand = {sg: -sg * dgap * B + 1j * gbar * np.cross(B, nh) for sg in (1, -1)}
sg_ok = min(cand, key=lambda sg: np.abs(cand[sg] - de).max())
print(f"  Formel de = -Dg B + i gbar (B x n^): gbar = {gbar:+.5f}, Dg = {sg_ok * dgap:+.5f}, max Rest gegen 1. Ordnung {np.abs(cand[sg_ok] - de).max():.1e}")
print(f"  reelle Kippung des Elektrons entlang -B = -kappa Delta o: (b^, e1perp)-Anteile von B: {bh @ B:+.5f} {e1p @ B:+.5f}")

print("\nA3 (nicht blind): |U_e1|^2 und Fenster fuer die vier Vorzeichenpaare (pi = id, ohne K)")
for s, sb in itertools.product((1, -1), repeat=2):
    Ue = eig_sorted(C(rho0, d0) + s * P)[1]; Un = eig_sorted(Nhat(np.pi / 6 - X, sb))[1]
    report(f"s = {s:+d}, s_b = {sb:+d}", Ue, Un)
Un = eig_sorted(Nhat(np.pi / 6 - X, 1))[1]
report("ohne Stoerung (s = 0)", eig_sorted(C(1.0, m.DE if hasattr(m, 'DE') else d0))[1], Un)
print("  TM1-Wert |U_e1|^2 = 2/3 = 0.66667")

print("\nA4 (nicht blind): sektoruebergreifende Groessen")
N = Nhat(np.pi / 6 - X, 1); com = lambda A, B_: A @ B_ - B_ @ A
for s in (1, 0, -1):
    M = C(rho0, d0) + s * P
    print(f"  s = {s:+d}: ||[M_e, N]||^2 = {np.linalg.norm(com(M, N))**2:.6f};  Im det[M_e, N] = {np.linalg.det(com(M, N)).imag:+.6f};  tr(M_e^2 N) = {np.trace(M @ M @ N).real:.6f}")

# ---------------------------------------------------------------- Teil B1 (blind)
print("\nB1 (blind): Spiegel der Feldgleichung auf den Sedenionen")
def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])
E = np.eye(16)
def Lm(x): return np.array([mul(x, E[k]) for k in range(16)]).T
def Rm(x): return np.array([mul(E[k], x) for k in range(16)]).T
LE = [Lm(E[i]) for i in range(16)]
G = -0.5 * LE[8] - Rm(E[8])
def uth(th, i): return np.cos(th) * E[i] + np.sin(th) * E[8 + i]
cl = max(np.abs(Lm(uth(0.37, i)) @ Lm(uth(0.37, j)) + Lm(uth(0.37, j)) @ Lm(uth(0.37, i)) + 2 * (i == j) * np.eye(16)).max()
         for i in range(1, 8) for j in range(1, 8))
cl8 = max(np.abs(Lm(uth(0.37, i)) @ LE[8] + LE[8] @ Lm(uth(0.37, i))).max() for i in range(1, 8))
print(f"  Kontrolle Clifford bei theta = 0,37: max Rest {cl:.1e} (untereinander), {cl8:.1e} (gegen L(e8))")
def mirror(epsv, both=True):
    """Loesungsraum von Theta Gamma = eps Gamma Theta fuer Gamma = L(e_i) (und L(e_{8+i})), L(e8) mit +1."""
    rows = []
    gens = [(LE[8], 1.0)]
    for i in range(1, 8):
        gens.append((LE[i], epsv[i - 1]))
        if both: gens.append((LE[8 + i], epsv[i - 1]))
    for Gm_, e_ in gens:                               # vec(Theta Gm - e Gm Theta) = (Gm^T kron I - e I kron Gm) vec(Theta)
        rows.append(np.kron(Gm_.T, np.eye(16)) - e_ * np.kron(np.eye(16), Gm_))
    A = np.vstack(rows); sv = np.linalg.svd(A, compute_uv=False)
    _, s_, Vt = np.linalg.svd(A, full_matrices=True)
    null = Vt[np.r_[s_, np.zeros(256 - len(s_))] < 1e-9]
    return [n.reshape(16, 16, order="F") for n in null]
def describe(lab, epsv, both=True):
    sols = mirror(epsv, both)
    out = f"  {lab:46s} Dimension {len(sols)}"
    if len(sols) >= 1:
        Th = sols[0] / np.sqrt(np.trace(sols[0] @ sols[0].T) / 16)
        orth = np.abs(Th @ Th.T - np.eye(16)).max()
        cg = min(np.abs(Th @ G - sg * G @ Th).max() for sg in (1, -1)); sgG = min((1, -1), key=lambda sg: np.abs(Th @ G - sg * G @ Th).max())
        ker = max(np.linalg.norm(np.delete(Th @ E[k], [0, 8])) for k in (0, 8))
        out += f";  orthogonal: Rest {orth:.1e};  Theta G = {sgG:+d} G Theta: Rest {cg:.1e};  Kern -> Kern: Rest {ker:.1e}"
        return out, Th
    return out, None
res = {}
for i in range(1, 8):
    ev = np.ones(7); ev[i - 1] = -1
    out, Th = describe(f"Spiegelung nur Richtung {i} (alle theta)", ev); print(out); res[i] = Th
ev = -np.ones(7); out, ThAll = describe("Spiegelung aller sieben Richtungen (alle theta)", ev); print(out)
ev = np.ones(7); out, ThId = describe("Kontrolle: keine Spiegelung (Kommutant)", ev); print(out)
ev = np.ones(7); ev[2] = -1; out, Th0 = describe("nur Richtung 3, nur theta = 0 (ohne L(e_{8+i}))", ev, both=False); print(out)
ev = np.ones(7); ev[0] = ev[1] = -1; out, Th12 = describe("Richtungen 1 und 2 (gerade, Drehung um pi)", ev); print(out)
mirror_exists = res[3] is not None
if mirror_exists:
    Th = res[3]
    print("  Wirkung von Theta_3 auf die Basis (Bild von e_k als +-e_j):")
    print("   ", ", ".join(f"e{k}->{'+' if (Th @ E[k])[np.argmax(abs(Th @ E[k]))] > 0 else '-'}e{np.argmax(abs(Th @ E[k]))}" for k in range(16)))
    isaut = max(np.abs(Th @ mul(E[a], E[b]) - mul(Th @ E[a], Th @ E[b])).max() for a in range(16) for b in range(16))
    isanti = max(np.abs(Th @ mul(E[a], E[b]) - mul(Th @ E[b], Th @ E[a])).max() for a in range(16) for b in range(16))
    print(f"    Theta_3 Automorphismus: Rest {isaut:.1e};  Anti-Automorphismus: Rest {isanti:.1e}")
print("  Zusatz (nicht blind): Ebenen-Spiegelung Pi_3 = -1 auf span{e3, e11}")
Pi3 = np.eye(16); Pi3[3, 3] = Pi3[11, 11] = -1
print(f"    [Pi_3, G]: {np.abs(Pi3 @ G - G @ Pi3).max():.1e};  [Pi_3, L(e8)]: {np.abs(Pi3 @ LE[8] - LE[8] @ Pi3).max():.1e};  [Pi_3, R(e8)]: {np.abs(Pi3 @ Rm(E[8]) - Rm(E[8]) @ Pi3).max():.1e}")
print(f"    Pi_3 L(e_i) Pi_3 = +-L(e_i) fuer alle i: {all(min(np.abs(Pi3 @ LE[i] @ Pi3 - sg * LE[i]).max() for sg in (1, -1)) < 1e-12 for i in range(1, 8))}")
e12 = mul(E[1], E[2]); print(f"    e1 e2 = {'+' if e12[3] > 0 else '-'}e3;  Pi_3(e1) Pi_3(e2) = e1 e2, Pi_3(e3) = -e3: Tripel (e1, e2, e3) -> (e1, e2, -e3), tau -> -tau")

# ---------------------------------------------------------------- Teil B2 (blind)
print("\nB2 (blind): C + P = Omega [1 + H(r, Phi)] Omega^+ ; nur Betraege (M) gegen nur Ortsphasen (Omega); s = +1, s_b = +1")
Mu = Cu + Pu
Z = np.array([Mu[(k + 1) % 3, (k + 2) % 3] for k in range(3)]); Zc = np.array([Cu[(k + 1) % 3, (k + 2) % 3] for k in range(3)])
ph = np.angle(Zc) + np.angle(Z / Zc); r = abs(Z); phb = ph.mean()
alpha = np.array([0.0, -(ph[2] - phb), ph[1] - phb]); Om = np.diag(np.exp(1j * alpha))
def Hmat(zs):
    Hm = np.eye(3, dtype=complex)
    for k, zk in enumerate(zs): Hm[(k + 1) % 3, (k + 2) % 3] = zk; Hm[(k + 2) % 3, (k + 1) % 3] = np.conj(zk)
    return Hm
Mmod = Hmat(r * np.exp(1j * phb))
print(f"  Kantenbetraege r_k = {r}, ungestoert {abs(Zc[0]):.6f};  relative Aenderung {(r / abs(Zc[0]) - 1)}")
print(f"  Kantenphasen (Grad) = {np.degrees(ph)}, ungestoert {np.degrees(np.angle(Zc[0])):.4f};  Fluss Phi = {np.degrees(ph.sum()):.5f}, ungestoert {np.degrees(3 * np.angle(Zc[0])):.5f}")
print(f"  Ortsphasen alpha (Grad) = {np.degrees(alpha)};  Rekonstruktion: max Rest {np.abs(Om @ Mmod @ Om.conj().T - Mu).max():.1e}")
print(f"  Verhaeltnisse: Delta r_k / (kappa sin(d) Delta o_k) = {(r - abs(Zc[0])) / (kap * np.sin(d0) * do_exact)}")
Unu = Dg @ eig_sorted(Nhat(np.pi / 6 - X, 1))[1]
ok_full = report("voll (Kontrolle)", eig_sorted(Mu)[1], Unu)
ok_M = report("Variante M (nur Betraege)", eig_sorted(Mmod)[1], Unu)
ok_O = report("Variante Omega (nur Ortsphasen)", eig_sorted(Om @ Cu @ Om.conj().T)[1], Unu)
print(f"  Spektren: voll {np.sort(abs(np.linalg.eigvalsh(Mu)))}, M {np.sort(abs(np.linalg.eigvalsh(Mmod)))}, Omega {np.sort(abs(np.linalg.eigvalsh(Cu)))}")
print("  Bericht: dieselben Varianten fuer s = -1")
Mu_ = Cu - Pu; Z_ = np.array([Mu_[(k + 1) % 3, (k + 2) % 3] for k in range(3)]); ph_ = np.angle(Zc) + np.angle(Z_ / Zc); pb_ = ph_.mean()
al_ = np.array([0.0, -(ph_[2] - pb_), ph_[1] - pb_]); Om_ = np.diag(np.exp(1j * al_))
report("s = -1: Variante M", eig_sorted(Hmat(abs(Z_) * np.exp(1j * pb_)))[1], Unu)
report("s = -1: Variante Omega", eig_sorted(Om_ @ Cu @ Om_.conj().T)[1], Unu)
report("gemischt: Betraege s=+1, Phasen s=-1", eig_sorted(Om_ @ Mmod @ Om_.conj().T)[1], Unu)
report("gemischt: Betraege s=-1, Phasen s=+1", eig_sorted(Om @ Hmat(abs(Z_) * np.exp(1j * pb_)) @ Om.conj().T)[1], Unu)

b2 = "trägt" if (ok_M != ok_O) else "trägt nicht"
print(f"\nB2: {b2} (M im Fenster: {ok_M}, Omega im Fenster: {ok_O})")
a1 = (odd == 0)
if not mirror_exists: verdict = "kein Spiegel: trägt teilweise (Folgetest noetig)"
else:
    Th = res[3]; cG = min(np.abs(Th @ G - sg * G @ Th).max() for sg in (1, -1)) < 1e-9
    kerok = max(np.linalg.norm(np.delete(Th @ E[k], [0, 8])) for k in (0, 8)) < 1e-9
    verdict = "widerlegt (weder G noch sqrt(m) >= 0 legen das Bit fest)" if (a1 and cG and kerok) else "Spiegel vorhanden, aber Kern oder G nicht erhalten: im Ergebnis zu bewerten"
    if b2 == "trägt" and verdict.startswith("widerlegt"): verdict += "; B2 trägt"
print(f"Urteil nach Vorab: {verdict}")
print("Ende k489.")
