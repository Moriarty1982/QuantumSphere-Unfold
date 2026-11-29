"""k516 (Test H299): Paritaets-Forderung gegen Massen-Lesart (H247) und N-Hut (H173).
Vorab: Vorab_H299_Paritaet_Massen.md (Commit e503caa). Sedenionen wie k515, Mischungsmodell wie k485 (Funktionen ohne dessen Ausgabe).
Aufruf aus diesem Ordner: python3 k516_test_h299.py > k516_out.txt
"""
import os, io, contextlib, itertools
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
# ---------------------------------------------------------------- Sedenionen (wie k515)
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
def mulv(Xs, Ys): return np.einsum('ni,mj,ijk->nmk', Xs, Ys, TT).reshape(-1, 16)
def u(th, q): return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])
def kz(x): return complex(x[0], x[8])
def cross(a, b): return 0.5 * (mul(a, b) - mul(b, a))
def unit(v): return v / np.linalg.norm(v)
def phi3(a, b, c): return float(np.dot(cross(a, b), c))
def idx(v): k = int(np.argmax(np.abs(v))); return k, int(np.sign(v[k]))
PHI = 0.0395773407; DI = np.pi / 12; DR = np.pi / 6
k12, s12 = idx(mul(e[1], e[2]))
N3 = (e[1], e[2], e[4]); G3 = (e[1], e[2], s12 * e[k12])
ZW = (e[1], e[2], (s12 * e[k12] + e[4]) / np.sqrt(2))
EDGES = [(0, 1), (1, 2), (0, 2)]; OPPC = {(0, 1): 2, (1, 2): 0, (0, 2): 1}
def fields(delta, trip): return [u(2 * np.pi * k / 3 - delta, trip[k]) for k in range(3)]
def currents(U): return [cross(U[a], U[b]) for (a, b) in EDGES]
def is_aut(P8):
    lhs = np.einsum('kc,ijc->ijk', P8, TT[:8, :8, :8]); rhs = np.einsum('ai,bj,abk->ijk', P8, P8, TT[:8, :8, :8])
    return float(np.abs(lhs - rhs).max())
PAT = list(itertools.product((1, -1), repeat=3))

print("=" * 110); print("H299 (k516)  Paritaets-Forderung gegen Massen-Lesart (H247) und N-Hut (H173)"); print("=" * 110)

# ---------------------------------------------------------------- T1
print("\nT1 (nicht blind): Vorzeichenmuster als Automorphismen, je Lage")
def aut_for(trip, eps):
    """Sucht einen Oktonion-Automorphismus g (auf beiden Haelften gleich) mit g n_k = eps_k n_k.
    Erzeuger n0, n1, m (m senkrecht auf n0, n1, n0n1): g durch Vorzeichen (eps0, eps1, em) festgelegt; beide em werden versucht."""
    n0, n1, n2 = (t[:8] for t in trip)
    o = lambda a, b: mul(np.concatenate([a, np.zeros(8)]), np.concatenate([b, np.zeros(8)]))[:8]
    q = o(n0, n1)
    mm = n2 - np.dot(n2, q) * q
    if np.linalg.norm(mm) < 1e-9: mm = e[4][:8] if abs(np.dot(e[4][:8], q)) < 1e-9 else e[7][:8]
    mm = unit(mm)
    B = np.array([e[0][:8], n0, n1, q, mm, o(n0, mm), o(n1, mm), o(q, mm)])
    best = None
    for em in (1, -1):
        sg = np.array([1, eps[0], eps[1], eps[0] * eps[1], em, eps[0] * em, eps[1] * em, eps[0] * eps[1] * em], float)
        P8 = B.T @ np.diag(sg) @ B
        d = max(is_aut(P8), np.abs(P8 @ n2 - eps[2] * n2).max())
        best = d if best is None else min(best, d)
    return best
for name, trip in (("(N) e1, e2, e4", N3), ("(G) e1, e2, e1e2", G3), ("Zwischenlage 45 Grad", ZW)):
    row = []
    for eps in PAT:
        row.append(f"{''.join('+' if s > 0 else '-' for s in eps)}:{'ja' if aut_for(trip, eps) < 1e-12 else 'nein'}")
    print(f"  {name:22s} phi_3 = {phi3(*trip):+.4f}   " + "  ".join(row))
print("  Matrix-Seite: Stroeme sind bilinear, Y_ab -> eps_a eps_b Y_ab; D und -D wirken gleich:")
Y0 = currents(fields(DI - PHI, N3))
for eps in PAT:
    U = [s * f for s, f in zip(eps, fields(DI - PHI, N3))]; Y = currents(U)
    sg = [int(round(np.dot(Y[i], Y0[i]) / np.dot(Y0[i], Y0[i]))) for i in range(3)]
    print(f"     Muster {eps}: Stroeme (Y01, Y12, Y02) -> {sg};  gleiche Wirkung wie Muster {tuple(-s for s in eps)}")
print("  => Die vier Wirkungen auf die Stroeme werden schon von den geraden Mustern erzeugt; diese sind in jeder orthonormalen Lage Automorphismen.")

# ---------------------------------------------------------------- T2
print("\nT2: Massen-Lesart a_k = 1/sqrt2 + eps_k o_k, o_k = cos(delta + 2 pi k/3), delta* = pi/12 - phi")
ME, MMU, MTAU = 0.51099895, 105.6583755, 1776.93
def ok_(d): return np.array([np.cos(d + 2 * np.pi * k / 3) for k in range(3)])
o = ok_(DI - PHI)
print(f"  o = {np.round(o, 6)}; Sum o = {o.sum():.1e}; 4 o0 o1 o2 = {4 * np.prod(o):.9f} = cos 3 delta* = {np.cos(3 * (DI - PHI)):.9f}")
meas = np.array([ME / MTAU, MMU / MTAU])
for eps in PAT:
    a = 1 / np.sqrt(2) + np.array(eps) * o; mm_ = np.sort(a ** 2)
    K = np.sum(a ** 2) / np.sum(a) ** 2
    print(f"  Muster {eps}: Koide K = {K:.6f}; m1/m3 = {mm_[0] / mm_[2]:.6e}, m2/m3 = {mm_[1] / mm_[2]:.6f}   (gemessen {meas[0]:.6e}, {meas[1]:.6f})")
ap = 1 / np.sqrt(2) + ok_(np.pi / 3 - (DI - PHI))
print(f"  Bild unter gemeinsamer Paritaet = Phase pi/3 - delta*: Spektren gleich: {np.allclose(np.sort((1 / np.sqrt(2) - o) ** 2), np.sort(ap ** 2))}")
print("  Kernwoerter der drei Felder (alle Klammerungen) bis Grad 6: welche Grad-Paritaeten (d0, d1, d2 mod 2) tragen einen Kern?")
def kernclasses(trip, delta, dmax=6):
    U = fields(delta, trip)
    lev = {1: (np.array(U), np.eye(3, dtype=int))}
    for n in range(2, dmax + 1):
        Ws, Ds = [], []
        for i in range(1, n):
            A, dA = lev[i]; B, dB = lev[n - i]
            Ws.append(mulv(A, B)); Ds.append((dA[:, None, :] + dB[None, :, :]).reshape(-1, 3))
        lev[n] = (np.concatenate(Ws), np.concatenate(Ds))
    out = {}
    for n in range(1, dmax + 1):
        W, Dg = lev[n]; kk = np.hypot(W[:, 0], W[:, 8])
        for par in set(map(tuple, Dg % 2)):
            sel = np.all(Dg % 2 == par, axis=1)
            if kk[sel].max() > 1e-10: out.setdefault(par, n)
    return out, {n: len(lev[n][0]) for n in lev}
for name, trip in (("(N)", N3), ("(G)", G3), ("Zwischenlage 45 Grad", ZW)):
    cls, cnt = kernclasses(trip, DI - PHI)
    fixed = [eps for eps in PAT if all(np.prod([s ** p for s, p in zip(eps, par)]) > 0 for par in cls)]
    print(f"  {name:22s} Paritaetsklassen mit Kern (erster Grad): {dict(sorted(cls.items()))}")
    print(f"  {'':22s} Muster, die alle Kernwoerter fest lassen: {len(fixed)} von 8 => die Algebra legt {3 - int(np.log2(len(fixed)))} der 3 Vorzeichen fest")
print(f"  (Anzahl der Woerter je Grad: {cnt})")
U = fields(DI - PHI, G3); w = mul(mul(U[0], U[1]), U[2])
print(f"  (G): Kern von (U0 U1) U2 = {kz(w):.6f}; cos 3 delta* = {np.cos(3 * (DI - PHI)):.6f}, sin 3 delta* = {np.sin(3 * (DI - PHI)):.6f}")

# ---------------------------------------------------------------- Mischungsmodell (k485 ohne Ausgabe)
K485 = os.path.join(HERE, "..", "bit_suche_h268", "k485_test_h268.py")
src = open(K485).read().split('print("=" * 110)')[0]
ns = {"__name__": "k485_import", "__file__": K485}
cwd = os.getcwd(); os.chdir(os.path.dirname(K485))
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, ns)
os.chdir(cwd)
X, C, msolve, Nhat, eig_sorted, angles, zf, scaled, Wmat, PIS = (ns[k] for k in ("X", "C", "m", "Nhat", "eig_sorted", "angles", "zf", "scaled", "Wmat", "PIS"))
msolve = msolve.solve
ocopies = ns["ns"]["ocopies"]; toP = ns["toP"]; Dd = ns["D"]
DM21, S21, DM31, S31 = 7.537e-5, 0.097e-5, 2.511e-3, 0.0205e-3
ROBS = DM21 / DM31; SR = ROBS * np.hypot(S21 / DM21, S31 / DM31)

# ---------------------------------------------------------------- T3
print("\nT3: N-Hut in den Amplituden und sein Bild unter P")
on = ok_(DR - X); l = 1 + np.sqrt(2) * on
N = Nhat(DR - X, 1); j = int(np.argmin(abs(l))); rest = [k for k in range(3) if k != j]
print(f"  o(delta_nu) = {np.round(on, 6)}, l = {np.round(l, 6)}; betragskleinster Eigenwert bei Kopie {j}")
print(f"  c = {N[0, 2]:.9f}, sqrt2 o_j = {np.sqrt(2) * on[j]:.9f};  b^2 = {N[0, 1] ** 2:.9f}, -o_i o_k = {-on[rest[0]] * on[rest[1]]:.9f}")
print(f"  Dreieck N01 N12 N20 = {N[0, 1] * N[1, 2] * N[2, 0]:.9f}; -b^2 c = sqrt2 o0 o1 o2 = {np.sqrt(2) * np.prod(on):.9f} = (sqrt2/4) cos 3 delta_nu = {np.sqrt(2) / 4 * np.cos(3 * (DR - X)):.9f}")
lp = 2 - l; jp = int(np.argmin(abs(lp))); rp = [k for k in range(3) if k != jp]
b2p = ((lp[rp[0]] - lp[rp[1]]) ** 2 - (lp[jp] - 1) ** 2) / 8
print(f"  Bild unter P: l' = 2 - l = {np.round(lp, 6)}; Regel 'c zum betragskleinsten Eigenwert' gibt Kopie {jp}, b^2 = {b2p:.6f}  (reelle Form: {b2p >= 0})")
Np = 2 * np.eye(3) - N
vN, UN = np.linalg.eigh(N); vP, UP = np.linalg.eigh(Np)
print(f"  2 - N-Hut (das ist N-Hut mit b -> -b, c -> -c): Eigenwerte {np.round(np.sort(vP), 6)}; gleiche Eigenvektoren wie N-Hut: "
      f"{np.allclose(abs(UN.T @ UP[:, ::-1]), np.eye(3), atol=1e-9)}")
def Rof(lv): m4 = np.sort(np.asarray(lv) ** 4); return (m4[1] - m4[0]) / (m4[2] - m4[0])
print(f"  R = Dm21/Dm31 (m ~ l^2): Urbild bei x = phi: {Rof(l):.5f}; Bild unter P: {Rof(lp):.5f}; gemessen {ROBS:.5f} +- {SR:.5f}"
      f"  => Bild {abs(Rof(lp) - ROBS) / SR:.1f} sigma entfernt (Urbild {abs(Rof(l) - ROBS) / SR:.1f} sigma; Urbild-Abstand ist der bekannte Versatz x_R gegen x, H227)")
print(f"  Reihenfolge der Massen im Bild: l'^2 = {np.round(lp ** 2, 5)} (Kopie mit kleinster Masse: {int(np.argmin(lp ** 2))}; im Urbild: {int(np.argmin(l ** 2))})")

# ---------------------------------------------------------------- T4
print("\nT4 (blind): volles Mischungsmodell unter P_nu, P_e und beiden")
def full(s=1, Pnu=False, Pe=False, xnu=None):
    xn = X if xnu is None else xnu
    do = ocopies(np.pi / 6 - xn) - ocopies(np.pi / 6)
    W = Wmat(PIS["id"]); nrm = np.linalg.norm(toP(W, Dd[:, 0])); P = s * (2 / 3) * (2 / nrm) * toP(W, do)
    sol = msolve(P, X)
    if sol is None: return None
    rho, d, Ue = sol
    Nn = Nhat(np.pi / 6 - xn, 1)
    if Pnu: Nn = 2 * np.eye(3) - Nn
    Un = eig_sorted(Nn)[1]
    Me = C(rho, d) + P
    if Pe:
        Me = 2 * np.eye(3) - C(rho, d) + P; Ue = eig_sorted(Me)[1]
    ev = np.sort(abs(np.linalg.eigvalsh(Me)))
    V = Ue.conj().T @ Un
    S12, S23, S13, J, dl, a21, a31 = angles(V); zz = zf(S12, S23, S13)
    return dict(S=(S12, S23, S13), z=zz, dcp=np.degrees(dl), mr=(ev[0] / ev[2], ev[1] / ev[2]))
def show(lab, r):
    if r is None: print(f"  {lab:44s} kein Massenfit"); return
    print(f"  {lab:44s} s12 {r['S'][0]:.5f} ({r['z'][1]:+8.2f}s)  s23 {r['S'][1]:.5f} ({r['z'][2]:+8.2f}s)  s13 {r['S'][2]:.5f} ({r['z'][0]:+8.2f}s)  "
          f"dCP {r['dcp']:+8.2f}   sqrt-Massen e/tau {r['mr'][0]:.5f}, mu/tau {r['mr'][1]:.5f}")
print(f"  gemessen: sqrt(m_e/m_tau) = {np.sqrt(ME / MTAU):.5f}, sqrt(m_mu/m_tau) = {np.sqrt(MMU / MTAU):.5f}")
show("Register (Grund)", full())
show("nur s -> -s (H268)", full(s=-1))
show("N-Hut -> 2 - N-Hut (ohne s)", full(Pnu=True))
show("P_nu: 2 - N-Hut und s -> -s", full(s=-1, Pnu=True))
show("P_e: C - 1 -> -(C - 1)", full(Pe=True))
show("P_nu und P_e", full(s=-1, Pnu=True, Pe=True))
show("P_e und nur 2 - N-Hut", full(Pnu=True, Pe=True))

# ---------------------------------------------------------------- T5
print("\nT5: Kernanteil von V_c * Y_ab (Re-Feld mal Kantenstrom der Im-Felder), drei Platzierungen der Re-Felder")
def t5(trip, dI, dR, lab):
    U = fields(dI, trip); Y = currents(U)
    n = trip
    fourth = unit(mul(mul(n[0], n[1]), n[2])) if abs(phi3(*n)) < 0.5 else None
    placements = {"(i) auf den Richtungen der Im-Felder": [n[0], n[1], n[2]],
                  "(ii) auf der Strom-Geraden gegenueber": [unit(cross(n[1], n[2])), unit(cross(n[2], n[0])), unit(cross(n[0], n[1]))]}
    if fourth is not None: placements["(iii) auf der vierten Richtung"] = [fourth] * 3
    print(f"  {lab}: |Y_ab| = {np.round([np.linalg.norm(y) for y in Y], 6)}")
    res = {}
    for pl, ms in placements.items():
        V = [u(2 * np.pi * c / 3 - dR, ms[c]) for c in range(3)]
        Mx = np.array([[kz(mul(V[c], Y[i])) for i in range(3)] for c in range(3)])
        res[pl] = Mx
        nz = [(c, EDGES[i]) for c in range(3) for i in range(3) if abs(Mx[c, i]) > 1e-12]
        dic = all(OPPC[ed] == c for c, ed in nz) and len(nz) == 3
        vals = [Mx[OPPC[ed], i] for i, ed in enumerate(EDGES)]
        print(f"     {pl:40s} von null verschieden: {nz if nz else 'nichts'}; Woerterbuch 'Kopie c <-> Kante gegenueber c': {dic}")
        if dic: print(f"     {'':40s} Kernzahlen (Kanten 01, 12, 02): " + ", ".join(f"{v.real:+.6f}{v.imag:+.6f}i" for v in vals))
    return res
for trip, nm in ((N3, "(N)"), (G3, "(G)")):
    t5(trip, DI, DR, f"{nm} am Baum (pi/12, pi/6)")
    r = t5(trip, DI - PHI, DR - PHI, f"{nm} am Registerpunkt (pi/12 - phi, pi/6 - phi)")
print("  Vergleich am Registerpunkt, Lage (N), Platzierung (ii): Kernzahl gegen o_c(delta_nu) und Delta o_c")
U = fields(DI - PHI, N3); Y = currents(U)
ms = [unit(cross(N3[1], N3[2])), unit(cross(N3[2], N3[0])), unit(cross(N3[0], N3[1]))]
onu = ok_(DR - PHI); dnu = ocopies(np.pi / 6 - PHI) - ocopies(np.pi / 6)
for c in range(3):
    i = [k for k, ed in enumerate(EDGES) if OPPC[ed] == c][0]
    V = u(2 * np.pi * c / 3 - (DR - PHI), ms[c]); zc = kz(mul(V, Y[i]))
    print(f"     Kopie {c}, Kante {EDGES[i]}: Kern = {zc.real:+.6f}{zc.imag:+.6f}i, Betrag {abs(zc):.6f}, Phase {np.degrees(np.angle(zc)):+.4f} Grad;  o_c = {onu[c]:+.6f}, Delta o_c = {dnu[c]:+.6f}")

# ---------------------------------------------------------------- T6
print("\nT6 (blind): starke Fassung 'Re-Felder sind die Im-Stroeme'")
def phase_on(y, mdir):
    a = np.dot(y[:8], mdir[:8]); b = np.dot(y[8:], mdir[:8]); return np.arctan2(b, a), np.hypot(a, b)
for dI, lab in ((DI, "Baum"), (DI - PHI, "Registerpunkt")):
    U = fields(dI, N3); Y = currents(U); out = []
    for c in range(3):
        i = [k for k, ed in enumerate(EDGES) if OPPC[ed] == c][0]
        th, amp = phase_on(Y[i], ms[c]); out.append((c, EDGES[i], th, amp))
    print(f"  {lab}: Phase des Stroms gegenueber Kopie c auf seiner Geraden: " + "; ".join(f"c={c} {ed}: {np.degrees(th):+.4f} Grad" for c, ed, th, amp in out))
    # V_c = u(2 pi c/3 - d_nu, +-m_c): d_nu = 2 pi c/3 - theta (mod pi wegen Vorzeichen der Richtung)
    dn = [((2 * np.pi * c / 3 - th) % np.pi) for c, ed, th, amp in out]
    print(f"     daraus delta_nu (mod pi) je Kopie: {np.round(np.degrees(dn), 4)} Grad")
    cand = sorted({round(float(np.degrees((d_ + k * np.pi / 3) % np.pi)), 4) for d_ in dn for k in range(3)})
    print(f"     (mit Umnummerierung der Kopien, d. h. modulo pi/3: {sorted({round(float(np.degrees(d_ % (np.pi / 3))), 4) for d_ in dn})} Grad)")
dn_reg = None
U = fields(DI - PHI, N3); Y = currents(U)
ths = []
for c in range(3):
    i = [k for k, ed in enumerate(EDGES) if OPPC[ed] == c][0]; ths.append(phase_on(Y[i], ms[c])[0])
base = [((2 * np.pi * c / 3 - th) % (np.pi / 3)) for c, th in enumerate(ths)]
print(f"  Registerpunkt: delta_nu modulo pi/3 je Kopie = {np.round(np.degrees(base), 5)} Grad; einheitlich: {np.ptp(base) < 1e-9}")
for dcand in sorted({round(b, 12) for b in base} | {round(np.pi / 3 - b, 12) for b in base}):
    xnu = DR - dcand
    ln = 1 + np.sqrt(2) * ok_(dcand)
    r = full(xnu=xnu)
    print(f"  Kandidat delta_nu = {np.degrees(dcand):.5f} Grad (x_nu = pi/6 - delta_nu = {xnu:+.7f}; phi = {PHI:.7f}, 2 phi = {2 * PHI:.7f}): R = {Rof(ln):.5f} ({(Rof(ln) - ROBS) / SR:+.1f} sigma)")
    show(f"     Mischung mit x_nu = {xnu:+.6f}", r)
print(f"  Zum Vergleich: R bei x_nu = phi: {Rof(1 + np.sqrt(2) * ok_(DR - PHI)):.5f}; bei x_R = 0.043359: {Rof(1 + np.sqrt(2) * ok_(DR - 0.043359)):.5f}; gemessen {ROBS:.5f} +- {SR:.5f}")
print("\nFertig.")
