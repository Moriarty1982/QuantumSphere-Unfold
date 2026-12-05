"""H473 (k703): Sperrt die Zeit (Entropie) den Abstieg unter 3+1?
Vorab-Notiz Vorab_H473_Zeitpfeil_Dimension.md (Commit e52b107). Turm A_n aus k253, Konvention (a,b)(c,d) = (ac - d* b, d a + b c*).
Teil A: Zeitstrom, HC-Pfeil, Holonomie je Stufe. Teil B: Abstieg n -> n-1 mit S6a, S6b, S10 und Entropien. Teil C: Gegenprobe."""
import numpy as np
rng = np.random.default_rng(703)
TOL = 1e-10
M_STEP = 0.8440  # Schritt des Materie-Frames, H343
OMEGA = 1.3

def conj(x):
    y = -x.copy(); y[0] = x[0]; return y

def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])

def Lmat(u):
    N = len(u); E = np.eye(N); return np.array([mul(u, E[j]) for j in range(N)]).T

def Rmat(u):
    N = len(u); E = np.eye(N); return np.array([mul(E[j], u) for j in range(N)]).T

def Cmat(N):
    C = -np.eye(N); C[0, 0] = 1; return C

def h2(p):
    p = np.clip(p, 1e-300, 1 - 1e-16)
    q = 1 - p
    return -(p * np.log2(p) + q * np.log2(q)) if 0 < p < 1 else 0.0

def H(z):
    p = (1 + z) / 2
    if p <= 0 or p >= 1: return 0.0
    return float(-(p * np.log2(p) + (1 - p) * np.log2(1 - p)))

def zval(psi, dpsi, L):
    J = dpsi @ (L @ psi); E = 0.5 * (dpsi @ dpsi + OMEGA**2 * psi @ psi)
    return OMEGA * J / E, J, E

out = []
def pr(*a):
    s = " ".join(str(x) for x in a); print(s); out.append(s)

pr("# k703 / H473  Zeitpfeil und Turmstufe")
pr("Stufe n | Raum+Zeit | A1 Strom | A2 HC-Pfeil | A3 Holonomie | Kontrollen")
indA = {}
for n in range(0, 5):
    N = 2**n
    space = N - 1
    if n == 0:
        indA[n] = (0, 0, 0)
        pr(f"n=0 | {space}+1 | 0 (keine imaginaere Einheit) | 0 (z = 0 identisch) | 0 | -")
        continue
    u = np.zeros(N); u[1] = 1
    L = Lmat(u)
    sq = np.max(np.abs(L @ L + np.eye(N))); orth = np.max(np.abs(L.T @ L - np.eye(N)))
    # A1: Strom und Erhaltung
    maxJ = 0; maxdrift = 0
    for _ in range(200):
        p0 = rng.normal(size=N); v0 = rng.normal(size=N)
        J0 = v0 @ (L @ p0); maxJ = max(maxJ, abs(J0))
        for t in np.linspace(0, 5, 11):
            p = np.cos(OMEGA*t)*p0 + np.sin(OMEGA*t)/OMEGA*v0
            v = -OMEGA*np.sin(OMEGA*t)*p0 + np.cos(OMEGA*t)*v0
            maxdrift = max(maxdrift, abs(v @ (L @ p) - J0))
    # T-ungerade: psi' -> -psi'
    a1 = int(maxJ > TOL)
    # A2: HC-Kette auf z
    zs = np.linspace(-0.99, 0.99, 199)
    dH = []
    for z in zs:
        wp, wm = (1 + M_STEP*z)/2, (1 - M_STEP*z)/2
        zp, zm = (z + M_STEP)/(1 + M_STEP*z), (z - M_STEP)/(1 - M_STEP*z)
        dH.append(wp*H(zp) + wm*H(zm) - H(z))
    dH = np.array(dH)
    a2 = int(a1 and dH.min() < -TOL)
    # A3: Pancharatnam-Phase, Raumwinkel pi/2
    gamma = 0.0; a3 = 0; ctrl3 = "-"
    if sq < TOL and orth < TOL:
        e0 = np.zeros(N); e0[0] = 1
        # v senkrecht zur komplexen Geraden von e0
        cand = [np.eye(N)[k] for k in range(N)]
        v = None
        for c in cand:
            w = c - (c @ e0)*e0 - (c @ (L @ e0))*(L @ e0)
            if np.linalg.norm(w) > 0.5: v = w/np.linalg.norm(w); break
        if v is not None:
            hprod = lambda x, y: (x @ y) - 1j*(x @ (L @ y))
            th = np.arccos(0.75); K = 4000
            states = [np.cos(th/2)*e0 + np.sin(th/2)*(np.cos(f)*v + np.sin(f)*(L @ v)) for f in np.linspace(0, 2*np.pi, K, endpoint=False)]
            prod = 1.0 + 0j
            for k in range(K): prod *= hprod(states[k], states[(k+1) % K])
            gamma = -np.angle(prod)
            a3 = int(abs(gamma) > TOL)
            ctrl3 = f"gamma={gamma:+.10f}, -Omega/2={-np.pi/4:+.10f}, |gamma|-pi/4={abs(gamma)-np.pi/4:+.2e}"
        else:
            ctrl3 = "C-Dimension 1: Zustandsraum Punkt"
    else:
        ctrl3 = "L_u^2 != -1 oder nicht orthogonal: kein C-Raum"
    indA[n] = (a1, a2, a3)
    pr(f"n={n} | {space}+1 | {a1} (max|J| {maxJ:.3f}, Drift {maxdrift:.1e}) | {a2} (min dH {dH.min():+.4f}) | {a3} ({ctrl3}) | L^2+1 {sq:.1e}, Orth {orth:.1e}")

pr("")
pr("## Teil B: Abstieg n -> n-1, u = e1")
forb = {k: set() for k in ["S6a", "S6b", "S10", "E_B faellt", "E_B steigt", "E_H faellt", "E_H steigt", "E_D faellt", "E_D steigt"]}
for n in range(1, 5):
    N = 2**n; h = N // 2
    u = np.zeros(N); u[1] = 1; L = Lmat(u)
    if n == 1:
        # u ist die neue Einheit; nach dem Abstieg A_0 = R: kein Fluss
        forb["S6a"].add(n); forb["S10"].add(n); forb["S6b"].add(n)
        dEH = []; dED = []
        for _ in range(2000):
            p = rng.normal(size=N); v = rng.normal(size=N)
            z, J, E = zval(p, v, L)
            Ea = 0.5*(v[0]**2 + OMEGA**2*p[0]**2); Eb = 0.5*(v[1]**2 + OMEGA**2*p[1]**2)
            wa = Ea/(Ea+Eb)
            dEH.append(1.0 - H(z)); dED.append(h2(wa))
        dEB = -1.0
        res6b = np.nan; res10 = np.nan
        pr(f"n=1->0: Block-Rest S6b n/a (u = neue Einheit), S10: z nach Abstieg 0, z vorher bis {max(abs(zval(rng.normal(size=2), rng.normal(size=2), L)[0]) for _ in range(50)):.3f}")
    else:
        uL = np.zeros(h); uL[1] = 1
        Llow = Lmat(uL); Rlow = Rmat(uL); C = Cmat(h)
        off = max(np.max(np.abs(L[:h, h:])), np.max(np.abs(L[h:, :h])))
        Ba = L[:h, :h]; Bb = L[h:, h:]
        rA = np.max(np.abs(Ba - Llow))
        rI = np.max(np.abs(Bb - Llow)); rII = np.max(np.abs(C @ Bb @ C - Llow)); rIIm = np.max(np.abs(C @ Bb @ C + Llow))
        rR = np.max(np.abs(Bb - Rlow))
        res6b = min(rI, rII)
        if res6b > TOL: forb["S6b"].add(n)
        # S10
        r10 = {"I": 0.0, "II": 0.0}
        dEH = []; dED = []
        for _ in range(2000):
            p = rng.normal(size=N); v = rng.normal(size=N)
            z, J, E = zval(p, v, L)
            a, b, da, db = p[:h], p[h:], v[:h], v[h:]
            Ea = 0.5*(da @ da + OMEGA**2 * a @ a); Eb = 0.5*(db @ db + OMEGA**2 * b @ b)
            za = OMEGA*(da @ (Llow @ a))/Ea
            for ident, (bb, dbb) in {"I": (b, db), "II": (C @ b, C @ db)}.items():
                zb = OMEGA*(dbb @ (Llow @ bb))/Eb
                mean = (Ea*za + Eb*zb)/E
                r10[ident] = max(r10[ident], abs(mean - z))
            # Entropie mit dem wahren Erzeuger des b-Blocks
            zb_true = OMEGA*(db @ (Bb @ b))/Eb
            wa = Ea/E
            dEH.append(wa*H(za) + (1-wa)*H(zb_true) - H(z)); dED.append(h2(wa))
        res10 = min(r10.values())
        if res10 > TOL: forb["S10"].add(n)
        dEB = -1.0
        pr(f"n={n}->{n-1}: Nebenblock {off:.1e}; a-Block - L_u {rA:.1e}; b-Block: -L_u (I) {rI:.3e}, -R_u {rR:.1e}, (II) C B C - L_u {rII:.3e}, C B C + L_u {rIIm:.1e}")
        pr(f"   S6b Rest (min I, II) {res6b:.3e}; S10 Rest I {r10['I']:.3e}, II {r10['II']:.3e}")
    dEH = np.mean(dEH); dED = np.mean(dED)
    pr(f"   Entropie: dE_B {dEB:+.3f} Bit, mittleres dE_H {dEH:+.4f}, mittleres dE_D {dED:+.4f}")
    for name, d in [("E_B", dEB), ("E_H", dEH), ("E_D", dED)]:
        if d > TOL: forb[name + " faellt"].add(n)   # Pfeil: Entropie faellt laengs der Zeit, Anstieg verboten
        if d < -TOL: forb[name + " steigt"].add(n)  # zweiter Hauptsatz: Abfall verboten

pr("")
pr("## Teil C: Gegenprobe (verbotene Abstiege n->n-1; Aufstiege n-1->n als Zeitumkehr)")
pr("Kriterium | verbotene Abstiege | verbotene Aufstiege | K2 (2->1 gesperrt) | K3 (nur 2->1 [+1->0], Aufstiege 1->2, 2->3 frei)")
anyK = False
for k, s in forb.items():
    # Aufstieg: S6a/S6b/S10 symmetrisch (gleiche Identifikationsfrage), Entropie mit umgekehrtem Vorzeichen
    if k.startswith("E_"):
        base, lese = k.split()
        other = base + (" steigt" if lese == "faellt" else " faellt")
        up = forb[other]
    else:
        up = s
    k2 = 2 in s
    k3 = k2 and not (3 in s or 4 in s) and not (2 in up or 3 in up)
    anyK = anyK or k3
    pr(f"{k} | {sorted(f'{n}->{n-1}' for n in s)} | {sorted(f'{n-1}->{n}' for n in up)} | {k2} | {k3}")
pr("")
pr(f"K1 (A1, A2 erst ab n=2): {indA[1][0] == 0 and indA[1][1] == 0 and indA[2][0] == 1}")
pr(f"Kriterium des Bestands mit K2 und K3: {anyK}")
open("k703_out.txt", "w").write("\n".join(out) + "\n")
