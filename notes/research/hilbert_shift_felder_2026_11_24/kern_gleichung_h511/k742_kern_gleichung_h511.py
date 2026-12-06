"""k742 (Test H511): Haben die Kerne K_c eine eigene Gleichung (E1), Rueckweg zu Generationsfeldern (E2), Ausintegrieren (E3)?
Rechenteil K0-K3 gemaess Vorab_H511.md, OHNE Urteil.  Aufruf aus diesem Ordner: python3 k742_kern_gleichung_h511.py > k742_out.txt 2> k742_err.txt
Bausteine per exec (relative Pfade): k741 bis K0 (und damit k740, k738, k512).
EIGENE WAHLEN (offen):
 (W1) Indizierung wie k512: K[0] = Y12, K[1] = Y02 = -Y_(2,0), K[2] = Y01; Gleichungen X_aX_b = l R X_c fuer (a,b,c) = (0,1,2),(1,2,0),(2,0,1), R = exp(6 delta 2G) (Gop aus k737).
 (W2) Ansatz (a): X_c = u(theta_c, q_c), q_c in S^6 (Im O, 16er-Vektor mit Komponenten 1..7), 24 Parameter (theta, w in R^7, q = w/|w|);
      Ansatz (b): X_c in R^16 mit |X_c| = 1 (48 Unbekannte + 3 Normgleichungen), jeweils Levenberg-Marquardt, analytische Jacobi (b) bzw. Kettenregel (a).
      'konvergiert' = |Rest| < 1e-10.  Starts: NSTART je (Ansatz, l, delta); Zufallsstarts mit fester Saat.
 (W3) Tangentialdimension: Jacobi der Gleichungen in Tangentialbasis der Nebenbedingungsmannigfaltigkeit (a: 3 x (1 + 6) = 21, b: 3 x 15 = 45); Rang mit Schwelle 1e-7 s_max;
      lokale Dimension = Tangentialdim - Rang (Annahme: konstanter Rang in der Umgebung, nur Tangentialaussage).  Symmetrie G2: 14 Ableitungen der Oktonionen, als blockdiag(D, D) auf S
      (Kontrolle: Ableitung von S); Bahndimension = Rang von {D X}.  Rest nach Symmetrie = lokale Dim - Bahndim.
 (W4) Aequivalenz zu K_c: Symmetrien = zyklische Umnummerierung (3) x Vorzeichenwechsel zweier X_c (Klein-4, laesst die Gleichungen mit gleichem l invariant) x G2 (explizit aus
      Dreier (x, y, z) -> (x', y', z') mit z = Anteil von q_2 senkrecht zu 1, x, y, xy); Abstand = min ||g X_sym - K||.  Nur fuer Loesungen im u-Ansatz mit q_c orthonormal definiert; sonst 'nicht aequivalent (Gram)'.
 (W5) E2: U_k = u(2 pi k/3 - delta, n_k), n_k orthonormale Dreier in Im O (Gram-Schmidt der 21 Parameter), Varianten (i) U_aU_b = s_c X_c, (ii) 1/2 [U_a,U_b] = s_c X_c, s = (+,-,+) fuer c = 0,1,2 (k512: K[1] = -Y_(2,0));
      NSTART2 Zufallsstarts je X, Dedup nach Abstand 1e-6 der U-Tripel; Lage: alpha = <n2, n0 n1>.
 (W6) E3: Kopplungsterm 2 g <Xfix, X(c)> mit Xfix = Xvec(J^X, c0) (J^X aus mkJt_from mit X_c als Kantenstrom, Kante (a,b) -> s_c X_c), Hesse = Teil 1 (hess_parts H1); zusaetzlich zufaelliger fester 8er-Vektor.
"""
import os, sys, math, time
import numpy as np
from scipy.optimize import least_squares
HERE = os.path.dirname(os.path.abspath(__file__))
exec_ns = None
def banner(s): print("\n" + "=" * 118 + "\n" + s + "\n" + "=" * 118, flush=True)
def pr(*a, **k): print(*a, **k, flush=True)
# ---- Bausteine aus k741 (bis K0), relative Pfade
src = open(os.path.join(HERE, "..", "strom_hintergrund_h510", "k741_strom_hintergrund_h510.py"), encoding="utf-8").read()
marker = "# ================================================================== K0"
src = src[:src.index("\n" + marker)]
ns = {"__file__": os.path.join(HERE, "..", "strom_hintergrund_h510", "k741_strom_hintergrund_h510.py"), "__name__": "k741_aufbau"}
exec(compile(src, "k741_aufbau", "exec"), ns)
mul, Gop, Ufield, LAGEN, DEL, Setup, cls, split, EDGES, thab, G0 = (ns[k] for k in ("mul", "Gop", "Ufield", "LAGEN", "DEL", "Setup", "cls", "split", "EDGES", "thab", "G0"))
mkJt_from, hess_parts, Xvec, Y, hfd_N = (ns[k] for k in ("mkJt_from", "hess_parts", "Xvec", "Y", "hfd_N"))
Rmat_expm = __import__("scipy.linalg", fromlist=["expm"]).expm
E16 = np.eye(16)
T = np.array([[mul(E16[i], E16[j]) for j in range(16)] for i in range(16)])      # T[i,j,:] = e_i e_j
def prod(x, y): return np.einsum("i,j,ijk->k", x, y, T)
def Lx(x): return np.einsum("i,ijk->kj", x, T)      # (Lx y) = x y
def Rx(y): return np.einsum("j,ijk->ki", y, T)      # (Rx x) = x y
def om(a, b):                                        # Oktonionenprodukt (8er)
    return prod(np.concatenate([a, np.zeros(8)]), np.concatenate([b, np.zeros(8)]))[:8]
def uvec(th, q): return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])
CYC = [(0, 1, 2), (1, 2, 0), (2, 0, 1)]
SC = (+1, -1, +1)   # s_c: X_c = s_c * Y_(a,b)
NSTART = int(os.environ.get("NSTART", 2000)); NSTART2 = int(os.environ.get("NSTART2", 40))

# ---- G2-Ableitungen
def octonion_derivations():
    rows = []
    for i in range(8):
        for j in range(8):
            ei, ej = np.eye(8)[i], np.eye(8)[j]
            for k in range(8):
                pass
    # Unbekannte D (8x8) -> D flat (64). Gleichung D(e_i e_j) - D e_i e_j - e_i D e_j = 0
    A = []
    for i in range(8):
        for j in range(8):
            ei, ej = np.eye(8)[i], np.eye(8)[j]; eij = om(ei, ej)
            blk = np.zeros((8, 64))
            for a in range(8):
                for b in range(8):
                    # D = E_ab (D e_b = e_a)
                    D = np.zeros((8, 8)); D[a, b] = 1
                    blk[:, a * 8 + b] = D @ eij - om(D @ ei, ej) - om(ei, D @ ej)
            A.append(blk)
    A = np.vstack(A); u_, s_, vt = np.linalg.svd(A); null = vt[np.sum(s_ > 1e-10):]
    return [v.reshape(8, 8) for v in null], s_
DER8, _s = octonion_derivations()
DER16 = [np.block([[D, np.zeros((8, 8))], [np.zeros((8, 8)), D]]) for D in DER8]
rg0 = np.random.default_rng(1); dchk = 0.0
for D in DER16:
    for _ in range(5):
        x, y = rg0.normal(size=16), rg0.normal(size=16); dchk = max(dchk, np.abs(D @ prod(x, y) - prod(D @ x, y) - prod(x, D @ y)).max())

# ---- Gleichungen
def residual(X, ell, R):
    return np.concatenate([prod(X[a], X[b]) - ell * (R @ X[c]) for (a, b, c) in CYC])
def jac_X(X, ell, R):
    J = np.zeros((48, 48))
    for r, (a, b, c) in enumerate(CYC):
        J[16 * r:16 * r + 16, 16 * a:16 * a + 16] += Rx(X[b]); J[16 * r:16 * r + 16, 16 * b:16 * b + 16] += Lx(X[a]); J[16 * r:16 * r + 16, 16 * c:16 * c + 16] -= ell * R
    return J
def X_from_a(p):
    X = np.zeros((3, 16))
    for c in range(3):
        th, w = p[8 * c], p[8 * c + 1:8 * c + 8]; q = np.zeros(8); q[1:] = w / np.linalg.norm(w); X[c] = uvec(th, q)
    return X
def fun_a(p, ell, R): return residual(X_from_a(p), ell, R)
def jac_a(p, ell, R):
    X = X_from_a(p); JX = jac_X(X, ell, R); B = np.zeros((48, 24))
    for c in range(3):
        th, w = p[8 * c], p[8 * c + 1:8 * c + 8]; nw = np.linalg.norm(w); q = np.zeros(8); q[1:] = w / nw
        B[16 * c:16 * c + 8, 8 * c] = -np.sin(th) * q; B[16 * c + 8:16 * c + 16, 8 * c] = np.cos(th) * q
        P = (np.eye(7) - np.outer(w, w) / nw ** 2) / nw
        B[16 * c + 1:16 * c + 8, 8 * c + 1:8 * c + 8] = np.cos(th) * P; B[16 * c + 9:16 * c + 16, 8 * c + 1:8 * c + 8] = np.sin(th) * P
    return JX @ B
def fun_b(p, ell, R):
    X = p.reshape(3, 16); return np.concatenate([residual(X, ell, R), (X ** 2).sum(1) - 1])
def jac_b(p, ell, R):
    X = p.reshape(3, 16); Jn = np.zeros((3, 48))
    for c in range(3): Jn[c, 16 * c:16 * c + 16] = 2 * X[c]
    return np.vstack([jac_X(X, ell, R), Jn])
def tangent_dim_a(X, ell, R):
    """X (3,16) im u-Ansatz; liefert (Tangentialdim, Rang, kleinste/groesste Singulaerwerte)"""
    JX = jac_X(X, ell, R); cols = []
    for c in range(3):
        th_vec = np.zeros(48); q = X[c][:8]; qq = np.linalg.norm(q)
        # theta-Richtung: (-sin, cos) * q-Einheit; aus X: halves parallel
        q1 = X[c][:8] / max(np.linalg.norm(X[c][:8]), 1e-300) if np.linalg.norm(X[c][:8]) > 1e-9 else X[c][8:] / np.linalg.norm(X[c][8:])
        th = math.atan2(float(X[c][8:] @ q1), float(X[c][:8] @ q1)); qv = q1 * (1 if abs(math.cos(th)) > 1e-9 else 1)
        # q aus X: q = cos th X[:8] + sin th X[8:]
        qv = math.cos(th) * X[c][:8] + math.sin(th) * X[c][8:]
        v = np.zeros(48); v[16 * c:16 * c + 8] = -math.sin(th) * qv; v[16 * c + 8:16 * c + 16] = math.cos(th) * qv; cols.append(v)
        # q-Tangentialbasis in Im (Komponenten 1..7) senkrecht zu qv
        Q = np.linalg.qr(np.column_stack([qv[1:]] + [np.eye(7)[:, i] for i in range(7)]))[0][:, 1:7]
        for k in range(6):
            t = np.zeros(8); t[1:] = Q[:, k]; v = np.zeros(48); v[16 * c:16 * c + 8] = math.cos(th) * t; v[16 * c + 8:16 * c + 16] = math.sin(th) * t; cols.append(v)
    return rank_info(JX @ np.column_stack(cols), 21)
def tangent_dim_b(X, ell, R):
    Jf = jac_X(X, ell, R); cols = []
    for c in range(3):
        Q = np.linalg.qr(np.column_stack([X[c]] + [E16[:, i] for i in range(16)]))[0][:, 1:16]
        for k in range(15):
            v = np.zeros(48); v[16 * c:16 * c + 16] = Q[:, k]; cols.append(v)
    return rank_info(Jf @ np.column_stack(cols), 45)
def rank_info(M, ncol):
    s = np.linalg.svd(M, compute_uv=False); tol = 1e-7 * s[0]; rk = int(np.sum(s > tol))
    ssm = s[rk - 1] if rk > 0 else 0.0; szero = s[rk] if rk < len(s) else 0.0
    return ncol, rk, ncol - rk, ssm, szero
def orbit_dim(X):
    V = np.array([np.concatenate([D @ X[c] for c in range(3)]) for D in DER16]); return int(np.linalg.matrix_rank(V, tol=1e-7))
def canon(X):
    """(theta mod pi in Grad, q) je c, falls im u-Ansatz; sonst None"""
    out = []
    for c in range(3):
        a, b = X[c][:8], X[c][8:]
        M = np.column_stack([a, b]); s = np.linalg.svd(M, compute_uv=False)
        if s[1] > 1e-7 or abs(a[0]) > 1e-7: return None
        n = np.linalg.norm(a)
        if n > 1e-9: q = a / n; th = math.atan2(float(b @ q), float(a @ q))
        else: q = b / np.linalg.norm(b); th = math.pi / 2
        q = math.cos(th) * a + math.sin(th) * b
        if th < 0: th += math.pi; q = -q
        if th >= math.pi: th -= math.pi; q = -q
        out.append((th, q))
    return out
def g2_map(q0, q1, q2):
    x, y = q0, q1; xy = om(x, y); a = float(q2 @ xy); z = q2 - a * xy; nz = np.linalg.norm(z)
    if nz < 1e-9:
        for i in range(1, 8):
            t = np.eye(8)[i]; t = t - (t @ x) * x - (t @ y) * y - (t @ xy) * xy; 
            if np.linalg.norm(t) > 1e-3: z = t / np.linalg.norm(t); break
    else: z = z / nz
    one = np.eye(8)[0]
    return np.column_stack([one, x, y, xy, z, om(x, z), om(y, z), om(xy, z)]), a
def assoc(a, b, c): return np.linalg.norm(om(om(a, b), c) - om(a, om(b, c)))
def equiv_to_K(Xs, Kref):
    """Minimaler Abstand ||g X_sym - K|| ueber 12 Symmetrien + G2; inf, falls q nicht orthonormal. Rueckgabe (dist, Gram-Offdiag, alpha_X, alpha_K)"""
    cx = canon(Xs); ck = canon(Kref)
    if cx is None: return (np.inf, None, None, None)
    q = [cx[c][1] for c in range(3)]; G = np.array([[q[i] @ q[j] for j in range(3)] for i in range(3)]); off = float(np.abs(G - np.eye(3)).max())
    if off > 1e-6: return (np.inf, off, None, None)
    best = np.inf; aX = aK = None
    for sh in range(3):
        perm = [(c + sh) % 3 for c in range(3)]
        for sg in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)):
            Xp = np.array([sg[c] * Xs[perm[c]] for c in range(3)])
            c_ = canon(Xp); qs = [c_[c][1] for c in range(3)]; qk = [ck[c][1] for c in range(3)]
            M1, a1 = g2_map(*qs); M2, a2 = g2_map(*qk); M = M2 @ np.linalg.inv(M1)
            Xg = np.array([np.concatenate([M @ Xp[c][:8], M @ Xp[c][8:]]) for c in range(3)])
            d = np.linalg.norm(Xg - Kref)
            if d < best: best, aX, aK = d, a1, a2
    return (best, off, aX, aK)

# ================================================================== K0
banner("K0  Kontrolle: K_c loest E1; Hubbard-Stratonovich (freies X) gibt k740-Hesse")
pr(f"  G2-Ableitungen der Oktonionen: {len(DER8)} (erwartet 14); Ableitungseigenschaft blockdiag(D,D) auf S: max Rest {dchk:.1e}")
def Kref_of(ln, dn):
    S = Setup(ln, dn); U = S.U; return S, np.array([Y(U, 1, 2), Y(U, 0, 2), Y(U, 0, 1)]), S.dv
w0 = 0.0
for ln in LAGEN:
    for dn in DEL:
        S, K, dv = Kref_of(ln, dn); R = Rmat_expm(6 * dv * 2 * Gop)
        for ell in (+1, -1):
            r = np.linalg.norm(residual(K, ell, R)); nrm = [float(np.linalg.norm(k)) for k in K]
            pr(f"    {ln}, delta {dn}, l = {ell:+d}: |Rest E1| fuer X = K_c (k512-Reihenfolge) = {r:.2e};  |K_c| = {['%.9f' % n for n in nrm]}")
            if ell == (1 if ln.startswith("(N)") else -1): w0 = max(w0, r)
pr(f"  (a) E1 fuer K_c mit dem zur Lage gehoerigen l (N: +1, G: -1): max Rest {w0:.1e} (Schwelle 1e-12)")
# HS
rng = np.random.default_rng(742); wmax = 0.0; wval = 0.0
for ln, dn in [(l, d) for l in LAGEN for d in DEL][:4]:
    S = Setup(ln, dn); tabs = [thab(a, b, S.dv) for (a, b) in EDGES]
    for _ in range(5):
        th = rng.uniform(0, 2 * math.pi); c = rng.normal(size=3) + 1j * rng.normal(size=3); g = rng.normal() ** 2 + 0.1; Jt = S.J(th)
        def Wfun(Xv, cb, cc):                       # W(X,c) = -sum X^2/g + 2 sum X X(c)   (komplex fortgesetzt)
            j = -1j * np.einsum("a,mab,b->m", cb, Jt, cc); return -np.sum(Xv * Xv) / g + 2 * np.sum(Xv * j)
        def Wstat(cb, cc):                          # X stationaer: dW/dX = 0 -> X = g X(c)  (loest 8x8 linear)
            j = -1j * np.einsum("a,mab,b->m", cb, Jt, cc); Xs = np.linalg.solve(-2 / g * np.eye(8), -2 * j); return Wfun(Xs, cb, cc), Xs, j
        cb0 = np.conj(c); val, Xs, j = Wstat(cb0, c); wval = max(wval, abs(val - g * np.sum(j * j)), np.abs(Xs - g * j).max())
        Hm = np.zeros((3, 3), complex); h = 1.0
        for a in range(3):
            for b in range(3):
                ea, eb = np.eye(3)[a], np.eye(3)[b]
                Hm[a, b] = (Wstat(cb0 + h * ea, c + h * eb)[0] - Wstat(cb0 + h * ea, c - h * eb)[0] - Wstat(cb0 - h * ea, c + h * eb)[0] + Wstat(cb0 - h * ea, c - h * eb)[0]) / (4 * h * h)
        H1, H2 = hess_parts(Jt, c, g); wmax = max(wmax, np.abs(Hm - (H1 + H2)).max() / max(1, np.abs(H1 + H2).max()))
pr(f"  (b) HS: stationaeres X = g X(c): max |W_stat - g|X|^2|, |X - gX(c)| {wval:.1e}; Hesse (Wirtinger, c-bar/c unabhaengig) der eliminierten Wirkung gegen k740-Hesse Teil1 + Teil2: max rel. Abweichung {wmax:.1e}  (Schwelle 1e-12)")

# ================================================================== K1
banner("K1  E1: X_aX_b = l exp(6 delta 2G) X_c (zyklisch), |X_c| = 1; Ansatz (a) u(theta_c, q_c), (b) allgemein; lokale Dimension, Klassifikation")
pr(f"  NSTART = {NSTART} je (Ansatz, l, delta); Konvergenz |Rest| < 1e-10")
SOLS = {}
t0 = time.time()
for ln_ref in ("(N) e1,e2,e4",):
    pass
for dn in DEL:
    S, Kn, dv = Kref_of("(N) e1,e2,e4", dn); R = Rmat_expm(6 * dv * 2 * Gop)
    _, Kg, _ = Kref_of("(G+) n2=+n0n1", dn)
    for ell in (+1, -1):
        for ans in ("a", "b"):
            rs = np.random.default_rng(1000 + (7 if ans == "b" else 3) + 10 * ell + (0 if dn == "pi/12" else 100)); sols = []; nconv = 0
            for it in range(NSTART):
                if ans == "a":
                    p0 = np.concatenate([[rs.uniform(0, math.pi)] + list(rs.normal(size=7)) for _ in range(3)])
                    r = least_squares(fun_a, p0, jac=jac_a, args=(ell, R), method="lm", xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=400)
                    X = X_from_a(r.x); res = np.linalg.norm(residual(X, ell, R))
                else:
                    p0 = rs.normal(size=48).reshape(3, 16); p0 /= np.linalg.norm(p0, axis=1)[:, None]
                    r = least_squares(fun_b, p0.ravel(), jac=jac_b, args=(ell, R), method="lm", xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=400)
                    X = r.x.reshape(3, 16); res = np.linalg.norm(fun_b(r.x, ell, R))
                if res < 1e-10: nconv += 1; sols.append(X)
            SOLS[(dn, ell, ans)] = sols
            pr(f"\n--- delta {dn}, l = {ell:+d}, Ansatz ({ans}): {nconv} von {NSTART} konvergiert (Zeit {time.time() - t0:.0f} s) ---")
            if not sols: continue
            # Dimension an bis zu 30 Loesungen
            dims = []; orbs = []; sm = []
            for X in sols[:30]:
                if ans == "a":
                    tdim, rk, ld, s1, s0 = tangent_dim_a(X, ell, R)
                else:
                    tdim, rk, ld, s1, s0 = tangent_dim_b(X, ell, R)
                od = orbit_dim(X); dims.append(ld); orbs.append(od); sm.append((s1, s0))
            pr(f"    Tangentialdim {tdim}: lokale Loesungsdimension (Tangente) je Loesung (30 Stichproben): Haeufigkeit {dict(zip(*np.unique(dims, return_counts=True)))}; G2-Bahndim {dict(zip(*np.unique(orbs, return_counts=True)))}; "
               f"Rest nach Symmetrie {sorted(set(d - o for d, o in zip(dims, orbs)))}; kleinster 'nichtnull' Singulaerwert/groesster 'null': {min(s[0] for s in sm):.2e} / {max(s[1] for s in sm):.2e}")
            # Klassifikation
            cl = {}; nonu = 0
            for X in sols:
                c_ = canon(X)
                if c_ is None: nonu += 1; continue
                ths = tuple(round(math.degrees(c_[c][0]), 3) for c in range(3)); key = ths
                cl.setdefault(key, []).append(X)
            pr(f"    nicht im u-Ansatz (Kopien-Feld-Form): {nonu}; im u-Ansatz: {len(sols) - nonu}")
            Kref = Kn
            ddist = []; infinf = 0; alphas = {}
            for X in sols:
                d, off, aX, aK = equiv_to_K(X, Kn) if ell == (+1) else equiv_to_K(X, Kg)
                if not np.isfinite(d):
                    infinf += 1
                else: ddist.append(d); alphas[round(abs(aX), 6)] = alphas.get(round(abs(aX), 6), 0) + 1
            if (ell == +1): Kr = Kn; Kr_name = "K_c der Lage (N)"
            else: Kr = Kg; Kr_name = "K_c der Lage (G+)"
            if ddist:
                ddist = np.array(ddist); pr(f"    Aequivalenz zu {Kr_name} (12 Symm. x G2): {len(ddist)} Loesungen mit orthonormalem q-Dreier; min/max Abstand {ddist.min():.2e} / {ddist.max():.2e}; Abstand < 1e-9: {int(np.sum(ddist < 1e-9))}; "
                   f"alpha = |<q_2, q_0 q_1>| der Loesungen {alphas}; ohne orthonormalen q-Dreier: {infinf}")
            else: pr(f"    Aequivalenz zu {Kr_name}: keine Loesung mit orthonormalem q-Dreier ({infinf} ohne)")
            for key in sorted(cl, key=lambda k: -len(cl[k]))[:6]:
                X = cl[key][0]; c_ = canon(X); q = [c_[c][1] for c in range(3)]; G = np.array([[q[i] @ q[j] for j in range(3)] for i in range(3)])
                pr(f"      theta_c (mod 180, Grad) {key}: {len(cl[key])} Loesungen; Gram-Offdiag max {np.abs(G - np.eye(3)).max():.3f}; "
                   f"<q_a q_b, q_c>: {[round(float(om(q[a], q[b]) @ q[c]), 6) for (a, b, c) in CYC]}; Assoziator |(q0q1)q2 - q0(q1q2)| {assoc(*q):.6f}")
            thK = [round(math.degrees(canon(Kr)[c][0]), 3) for c in range(3)]
            if ans == "a":
                tK = tangent_dim_a(Kr, ell, R); qK = [canon(Kr)[c][1] for c in range(3)]
                pr(f"    Referenz K_c: Tangentialdim {tK[0]}, Rang {tK[1]}, lokale Dim {tK[2]}, G2-Bahndim {orbit_dim(Kr)}; alpha_K = <q_a q_b, q_c> {[round(float(om(qK[a], qK[b]) @ qK[c]), 6) for (a, b, c) in CYC]}, Gram-Offdiag {max(abs(qK[i] @ qK[j]) for i in range(3) for j in range(i)):.1e}")
            if cl:
                sums = sorted(set(round((sum(k) % 180), 3) for k in cl)); pr(f"    Summe theta_0 + theta_1 + theta_2 (Grad, mod 180) ueber die u-Loesungen: {sums[:8]}{' ...' if len(sums) > 8 else ''}  (Referenz K_c: {sum(thK) % 180:.3f})")
            pr(f"    Referenz K_c ({Kr_name}): theta_c (mod 180) = {thK}")
            nth = len(cl); allK = set(round(t, 3) for k in cl for t in k)
            pr(f"    verschiedene theta-Tripel (u-Ansatz): {nth}; verschiedene theta-Werte insgesamt: {sorted(allK)[:12]}")
            if ans == "b":
                # Strukturmasse fuer allgemeine Loesungen: Halbenanteile
                st = []
                for X in sols[:200]:
                    st.append([float(np.linalg.norm(X[c][:8])) for c in range(3)] + [float(abs(X[c][0])) for c in range(3)] + [float(abs(X[c][8])) for c in range(3)])
                st = np.array(st); pr(f"    (b) Struktur ueber 200 Loesungen: |obere Haelfte| min/max {st[:, :3].min():.3f}/{st[:, :3].max():.3f}; |Realteil X_c[0]| max {st[:, 3:6].max():.3f}; |X_c[8]| max {st[:, 6:].max():.3f}")
pr(f"\n  Zeit K1: {time.time() - t0:.0f} s")

# ================================================================== K2
banner("K2  E2: Generationsfelder U_k = u(2 pi k/3 - delta, n_k), n_k orthonormal, mit U_aU_b = s_c X_c (i) bzw. 1/2[U_a,U_b] = s_c X_c (ii)")
def gs(w):
    n = []; 
    for k in range(3):
        v = w[7 * k:7 * k + 7].copy()
        for m in n: v -= (v @ m) * m
        n.append(v / np.linalg.norm(v))
    return n
def U_from(n, dv):
    return [uvec(2 * math.pi * k / 3 - dv, np.concatenate([[0.0], n[k]])) for k in range(3)]
def fun_u(w, X, dv, var):
    U = U_from(gs(w), dv); out = []
    for (a, b, c) in CYC:
        P = prod(U[a], U[b]) if var == "i" else 0.5 * (prod(U[a], U[b]) - prod(U[b], U[a])) * 1.0
        out.append(P - SC[c] * X[c])
    return np.concatenate(out)
def run_E2(X, dv, var, nstart, seed):
    rs = np.random.default_rng(seed); sols = []
    for _ in range(nstart):
        r = least_squares(fun_u, rs.normal(size=21), args=(X, dv, var), method="lm", xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=300)
        if np.linalg.norm(r.fun) < 1e-10:
            n = gs(r.x); key = np.concatenate(n)
            if not any(np.linalg.norm(key - s[0]) < 1e-6 for s in sols): sols.append((key, r.x))
    return sols
def lage(n):
    a = float(np.concatenate([[0.0], n[2]]) @ np.concatenate([[0.0], np.zeros(7)])) if False else None
    nn = [np.concatenate([[0.0], v]) for v in n]; al = float(om(nn[0], nn[1]) @ nn[2]); return al
t1 = time.time()
reps = []
for dn in DEL:
    S, Kn, dv = Kref_of("(N) e1,e2,e4", dn); _, Kg, _ = Kref_of("(G+) n2=+n0n1", dn)
    reps.append((f"K_c (N), delta {dn}, l=+1", Kn, dv, +1)); reps.append((f"K_c (G+), delta {dn}, l=-1", Kg, dv, -1))
# zusaetzlich: bis zu 3 nicht-K Loesungen aus K1 (Ansatz a, falls vorhanden und nicht aequivalent) und (b)
for dn in DEL:
    S, Kn, dv = Kref_of("(N) e1,e2,e4", dn); _, Kg, _ = Kref_of("(G+) n2=+n0n1", dn)
    for ell in (+1, -1):
        for ans in ("a", "b"):
            sols = SOLS.get((dn, ell, ans), [])
            picks = [X for X in sols[:400] if not (equiv_to_K(X, Kn if ell == 1 else Kg)[0] < 1e-9)][:1]
            for i, X in enumerate(picks): reps.append((f"E1-Loesung ({ans}), delta {dn}, l={ell:+d}, Nr. {i}", X, dv, ell))
pr(f"  {len(reps)} repraesentative X; NSTART2 = {NSTART2} je Variante")
for name, X, dv, ell in reps:
    if time.time() - t1 > 150: pr("  (Zeitbudget E2 erreicht, restliche X ausgelassen)"); break
    for var in ("i", "ii"):
        sol = run_E2(X, dv, var, NSTART2, 5)
        als = sorted(set(round(abs(lage(gs(s[1]))), 6) for s in sol))
        pr(f"  {name}, Variante ({var}): {len(sol)} verschiedene U-Tripel (aus {NSTART2} Starts); |alpha| = |<n2, n0 n1>| der Loesungen {als}  [alpha = 0: Lage (N)-Typ, |alpha| = 1: (G)-Typ]")
pr(f"  Zeit K2: {time.time() - t1:.0f} s")

# ================================================================== K3
banner("K3  E3: X aus E1 festgehalten; Hesse nach c des Kopplungsterms 2 g <Xfix, X(c)> (= Teil 1) und was Teil 2 betrifft")
pr("  E1 enthaelt keine Amplituden c (Gleichungen nur in X_c, R): die E1-Loesung haengt per Konstruktion nicht von c ab.")
dnn = "pi/12"
for ln in ("(N) e1,e2,e4",):
    S, Kn, dv = Kref_of(ln, dnn); tabs = [thab(a, b, dv) for (a, b) in EDGES]; th = tabs[0]
    cases = [("K_c (N)", Kn)]
    for ans in ("a", "b"):
        sols = SOLS.get((dnn, +1, ans), [])
        picks = [X for X in sols[:400] if not (equiv_to_K(X, Kn)[0] < 1e-9)][:2]
        for i, X in enumerate(picks): cases.append((f"E1-Loesung ({ans}) Nr. {i}", X))
    for nm, X in cases:
        sgn = {(0, 1): (2, +1), (1, 2): (0, +1), (2, 0): (1, -1)}
        JX = mkJt_from(S, th, lambda a, b: sgn[(a, b)][1] * X[sgn[(a, b)][0]])
        for lab in ("b", "c"):
            c = cls(lab, S, s=1); Xf = Xvec(JX, c)
            H1, H2 = hess_parts(JX, c, G0); s1 = split(H1); s2 = split(H2)
            f = lambda s: "H = 0" if s is None else f"n2 {s['n2']:.3e}: S {s['S']:.4f}, T {s['T']:.2e}, C {s['C']:.2e}, U~ {s['U']:.4f}"
            # Kopplungsterm mit festem Xfix (reell, c-unabhaengig): Hesse = 2 g sum Xfix_mu (-i J^mu)
            Hc = 2 * G0 * np.einsum("m,mab->ab", Xf, -1j * JX); sc = split(Hc)
            pr(f"  {nm}, Klasse ({lab}+): |J^X| {np.linalg.norm(JX):.4f}, |Xfix| {np.linalg.norm(Xf):.4f}; Kopplungs-Hesse (X fest = X(c0)): {f(sc)}; Teil 2 (nur falls |X(c)|^2 mitvariiert): {f(s2)}")
        rr = np.random.default_rng(3); Xr = rr.normal(size=8); Hr = 2 * G0 * np.einsum("m,mab->ab", Xr, -1j * JX); sr = split(Hr)
        pr(f"    {nm}: zufaelliger fester 8er-Vektor Xfix (nicht aus c): Kopplungs-Hesse {('H = 0' if sr is None else 'n2 %.3e: S %.4f, T %.2e, C %.2e, U~ %.4f' % (sr['n2'], sr['S'], sr['T'], sr['C'], sr['U']))}")
        # Stationaritaet: X(E1) = g X(c)? (HS-Gleichung X = g X(c))
        c = cls("b", S, s=1); pr(f"    {nm}: Stationaritaetsabstand |Xfix(c0) - g X(c0)| = 0 per Konstruktion bei c0; Abhaengigkeit von c: Xvec(J^X, c) variiert mit c (Beispiel c_b vs c_c Klasse): |X(b+)| {np.linalg.norm(Xvec(JX, cls('b', S, s=1))):.4f}, |X(c+)| {np.linalg.norm(Xvec(JX, cls('c', S, s=1))):.4f}")
banner("Eigene Wahlen und Grenzen")
pr("  W1-W6 siehe Kopf. Lokale Dimension nur aus der Tangente (Rang) an gefundenen Loesungen; Zufallsstarts decken nur die Komponenten ab, die LM erreicht. Fertig.")
