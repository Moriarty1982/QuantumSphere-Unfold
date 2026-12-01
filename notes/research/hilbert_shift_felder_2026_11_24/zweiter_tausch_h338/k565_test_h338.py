"""k565 (Test H338): Gibt es im Bestand den zweiten Tausch chi -> 90 Grad - chi (rho -> 1/rho)?
Vorab: Vorab_H338_Zweiter_Tausch.md (Commit 652e6a0). Definitionen wie k562 bis k564.
Aufruf aus diesem Ordner: python k565_test_h338.py > k565_out.txt
"""
import contextlib
import importlib.util
import io
import os
from collections import Counter, defaultdict

import numpy as np
from scipy.linalg import expm

N = 16
TOL = 1e-10
HERE = os.path.dirname(os.path.abspath(__file__))


def conj(x):
    y = -x.copy(); y[0] = x[0]; return y


def mul(x, y):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])


E = np.eye(N); I16 = np.eye(N)
LB = [np.array([mul(E[i], E[k]) for k in range(N)]).T for i in range(N)]
RB = [np.array([mul(E[k], E[i]) for k in range(N)]).T for i in range(N)]
L8, R8 = LB[8], RB[8]
G = -0.5 * L8 - R8
Jop = np.linalg.inv(L8) @ R8
C = np.diag([1.0] * 8 + [-1.0] * 8)
PSI = np.eye(N)
c3, s3 = np.cos(2 * np.pi / 3), np.sin(2 * np.pi / 3)
for i in range(1, 8):
    PSI[i, i] = c3; PSI[i, 8 + i] = -s3; PSI[8 + i, i] = s3; PSI[8 + i, 8 + i] = c3
J3 = np.zeros((N, N)); J3[8, 0] = 1; J3[0, 8] = 1
P_dir = np.diag([0.0] + [1.0] * 7 + [0.0] + [1.0] * 7)
J3 = J3 + P_dir @ L8 @ C @ P_dir

HN = [0, 7, 8, 15]
COL = [i for i in range(N) if i not in HN]
V = {"V1": [1, 6, 9, 14], "V2": [2, 5, 10, 13], "V3": [3, 4, 11, 12]}
WAHL = [(1, 1), (3, 0), (3, 1), (3, 2), (5, 2)]      # (m, k): theta0 = m pi/3, X = psi^k S(theta0) C  (H322)
KD, SKD, KU, SKU = 0.7478, 0.0011, 0.8876, 0.0008


def S(t):
    return expm(t * G)


def X(m, k):
    return np.linalg.matrix_power(PSI, k) @ S(m * np.pi / 3) @ C


def nrm(M):
    return float(np.linalg.norm(M))


def proj(idx):
    P = np.zeros((N, N)); P[idx, idx] = 1; return P


def achse(M2):
    """2x2 orthogonal: Spiegelung -> Winkel der Achse mit Eigenwert +1 (Grad mod 180); Drehung -> ('Drehung', Winkel)"""
    d = np.linalg.det(M2)
    if abs(d + 1) < 1e-9:
        w, v = np.linalg.eig(M2)
        k = int(np.argmin(abs(w - 1)))
        return ("Spiegel", float(np.degrees(np.arctan2(v[1, k].real, v[0, k].real)) % 180))
    if abs(d - 1) < 1e-9:
        return ("Drehung", float(np.degrees(np.arctan2(M2[1, 0], M2[0, 0]))))
    return ("?", d)


def Kvon(kap_deg):
    c2 = np.cos(np.radians(kap_deg)) ** 2
    return np.inf if c2 < 1e-15 else 1 / 3 + 1 / (6 * c2)



rng = np.random.default_rng(565)
spec = importlib.util.spec_from_file_location("fs", os.path.join(HERE, "..", "..", "op3_family_su2_right_action_2026_11_14.py"))
fs = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(fs)
    _, _, _, _, _, _, Qs = fs.setup()
TAUSCH = [(f"X(m={m},k={k})", X(m, k)) for m, k in WAHL]





def festraum(Xm, idx, sign=+1):
    Xv = Xm[np.ix_(idx, idx)]
    w, vec = np.linalg.eigh((Xv + Xv.T) / 2)
    out = []
    for c in vec[:, (w * sign) > 0.5].T:
        v = np.zeros(N); v[idx] = c; out.append(v)
    return out


def Jc_full(idx, ext=False):
    Jr = (6 * (Qs[np.ix_(idx, idx)] - 0.5 * np.eye(4)) / 1j).real
    Jf = np.eye(N) if ext else np.zeros((N, N))
    Jf[np.ix_(idx, idx)] = Jr
    return Jf


KERN = [0, 8]
DIR = [i for i in range(N) if i not in KERN]
LEP_DIR = [7, 15]
Phn = proj(HN)


def rho(p):
    k2 = float(p[KERN] @ p[KERN]); d2 = float(p[DIR] @ p[DIR])
    return np.inf if k2 < 1e-20 else d2 / k2


def im_raum(v):
    """Name des Raums (Hn, V1, V2, V3), in dem v ganz liegt, sonst None"""
    n = np.linalg.norm(v)
    if n < 1e-9:
        return None
    for name, idx in [("Hn", HN)] + list(V.items()):
        if np.linalg.norm(v[idx]) > (1 - 1e-9) * n:
            return name
    return None


def klass(paare):
    """paare: Liste (rho, rho'); Klassen: tausch (rho' = 1/rho), gleich, sonst"""
    r = np.array([x for x, _ in paare]); rp = np.array([y for _, y in paare])
    ok = np.isfinite(r) & np.isfinite(rp) & (r > 1e-9) & (rp > 1e-9)
    if ok.sum() < len(r) - 1:
        return "entartet"
    if np.allclose(rp[ok] * r[ok], 1, rtol=1e-7):
        return "tausch"
    if np.allclose(rp[ok], r[ok], rtol=1e-7):
        return "gleich"
    return "sonst"


# ------------------------------------------------------------------------------------- Liste
JL = None
Qh = Qs[np.ix_(HN, HN)]
L1 = []
for i in range(1, 16):
    L1.append((f"L(e{i})", LB[i])); L1.append((f"R(e{i})", RB[i]))
L1 += [("J", Jop), ("C", C), ("psi", PSI), ("psi^2", PSI @ PSI)]
L1 += [(f"S({m}pi/3)", S(m * np.pi / 3)) for m in range(1, 6)]
L1 += [("J3", J3)] + TAUSCH
JCsum = np.zeros((N, N)); SIGsum = np.zeros((N, N))
for vn, idx in V.items():
    Jf = Jc_full(idx); JCsum += Jf
    P = proj(idx); SIGsum += -2 * (G @ P) @ Jf
JC_EXT = JCsum + Phn          # Jc auf jedem V_c, Identitaet auf dem Leptonblock
SIG_EXT = SIGsum + Phn
L1 += [("Jc", JC_EXT), ("sigma", SIG_EXT)]

print("=== Vorbereitung: Q_* auf dem Leptonblock ===")
wq = np.linalg.eigvals(Qh)
print("  Eigenwerte von Q_* auf Hn:", np.round(np.sort(wq.real), 9), " Imaginaerteile max", f"{np.max(np.abs(wq.imag)):.1e}")
Qc = Qh - np.trace(Qh) / 4 * np.eye(4)
Jl_try = (Qc / 1j)
print(f"  Q_* - Spur/4 rein imaginaer: Realteil {nrm(Qc.real):.1e}; (Q_* - Spur/4)^2 proportional 1: ", end="")
q2 = Qc @ Qc
lam = np.trace(q2).real / 4
print(f"Rest {nrm(q2 - lam * np.eye(4)):.1e}, Faktor {lam:.6f}")
print("  Q_* auf Hn in der Basis (1, e7, e8, e15):"); print(np.round(Qh, 6))
if nrm(q2 - lam * np.eye(4)) < 1e-9 and lam > 1e-9 and nrm(Qc.real) < 1e-9:
    Jl4 = (Qc / (1j * np.sqrt(lam))).real
    JL = np.eye(N); JL[np.ix_(HN, HN)] = Jl4
    L1.append(("Jl", JL))
    kd = nrm(Jl4[np.ix_([0, 2], [0, 2])]) + nrm(Jl4[np.ix_([1, 3], [1, 3])])
    print(f"  Jl = komplexe Struktur der Ladung auf Hn (Jl^2 = -1: Rest {nrm(Jl4 @ Jl4 + np.eye(4)):.1e}); Anteil innerhalb Kern-Ebene und Richtungs-Ebene: {kd:.3f} (0 = vertauscht die Ebenen)")
else:
    print("  Q_* gibt auf Hn keine komplexe Struktur (Jl nicht in der Liste).")
XREF = X(3, 0)
L2 = [(n + " o C", M @ C) for n, M in L1] + [(n + " o X(3,0)", M @ XREF) for n, M in L1]
LISTE = L1 + L2
print(f"  Liste: {len(L1)} einfache, {len(L2)} zusammengesetzte Abbildungen")

# ------------------------------------------------------------------------------------- Teil A
print("\n=== Teil A: Wirkung auf rho = |Richtung|^2/|Kern|^2 des Quark-Produkts (rho = tan^2 chi) ===")
FAELLE = []
for vn, idx in V.items():
    Jf = Jc_full(idx)
    for tn, Xm in TAUSCH:
        fr = festraum(Xm, idx)
        w = rng.normal(size=len(fr)); a = sum(wi * f for wi, f in zip(w, fr)); a /= np.linalg.norm(a)
        FAELLE.append((vn, idx, Jf, tn, a))
PROBEN = [(rng.uniform(0.15, 1.4), rng.uniform(-2.5, 2.5)) for _ in range(8)]


def bfeld(Jf, a, chi, t):
    return expm(chi * Jf) @ S(t) @ a


chk = max(abs(rho(mul(a, bfeld(Jf, a, chi, t))) - np.tan(chi) ** 2) for vn, idx, Jf, tn, a in FAELLE for chi, t in PROBEN)
print(f"  Kontrolle rho(a b) = tan^2 chi: Rest {chk:.1e}")
ERG = defaultdict(dict)
for name, M in LISTE:
    for weise in ("b", "ab", "p"):
        kl = Counter()
        for vn, idx, Jf, tn, a in FAELLE:
            paare = []; gueltig = True
            for chi, t in PROBEN:
                b = bfeld(Jf, a, chi, t); r0 = np.tan(chi) ** 2
                if weise == "b":
                    b2 = M @ b
                    if im_raum(b2) != vn: gueltig = False; break
                    p2 = mul(a, b2)
                elif weise == "ab":
                    a2, b2 = M @ a, M @ b
                    ra, rb = im_raum(a2), im_raum(b2)
                    if ra is None or ra != rb or ra == "Hn": gueltig = False; break
                    p2 = mul(a2, b2)
                else:
                    p2 = M @ mul(a, b)
                    if im_raum(p2) != "Hn": gueltig = False; break
                paare.append((r0, rho(p2)))
            kl["raus" if not gueltig else klass(paare)] += 1
        ERG[name][weise] = kl
for weise, txt in (("b", "auf das zweite Feld"), ("ab", "auf beide Felder"), ("p", "auf das Produkt")):
    z = Counter()
    funde = []
    for name, _ in LISTE:
        kl = ERG[name][weise]
        if len(kl) == 1:
            k = next(iter(kl)); z[k] += 1
            if k == "tausch": funde.append(name)
        else:
            z["gemischt: " + ",".join(f"{k}:{v}" for k, v in sorted(kl.items()))] += 1
            if kl.get("tausch", 0): funde.append(name + f" (nur {kl['tausch']}/15)")
    print(f"  {txt}: " + "; ".join(f"{k}: {v}" for k, v in sorted(z.items())))
    print(f"    rho -> 1/rho in allen 15 Faellen (bzw. markiert): {funde}")
FUND_B = [n for n, _ in LISTE if ERG[n]["b"] == Counter({"tausch": 15})]
FUND_AB = [n for n, _ in LISTE if ERG[n]["ab"] == Counter({"tausch": 15})]
FUND_P = [n for n, _ in LISTE if ERG[n]["p"] == Counter({"tausch": 15})]
k1 = bool(FUND_B or FUND_AB or FUND_P)
print(f"K1 (Existenz): {'erfuellt' if k1 else 'nicht erfuellt'}")

# Gibt es in der Liste eine Abbildung, die V_c erhaelt und mit Jc antivertauscht (noetig fuer chi -> -chi)?
anti = []; komm = 0; erh = 0
for name, M in LISTE:
    for vn, idx in V.items():
        P = proj(idx); Jf = Jc_full(idx)
        if nrm((np.eye(N) - P) @ M @ P) > 1e-9: continue
        erh += 1
        Mv = P @ M @ P
        if nrm(Mv @ Jf + Jf @ Mv) < 1e-9: anti.append((name, vn))
        if nrm(Mv @ Jf - Jf @ Mv) < 1e-9: komm += 1
print(f"  Abbildungen der Liste, die ein V_c erhalten (Paare Abbildung, V_c): {erh}; davon vertauschen mit Jc: {komm}; antivertauschen mit Jc: {len(anti)} {anti[:6]}")

# Art der Wirkung in (chi, t/2) fuer die Funde auf dem zweiten Feld
print("\n  Art der Wirkung auf dem zweiten Feld (Koordinaten des Torus: b = exp(chi Jc) S(t) a; u = chi + t/2 auf der Haelfte sigma = +1, v = chi - t/2 auf sigma = -1):")
MAP = dict(LISTE)


def torus_koord(y, Jf, sig, a):
    out = []
    for s in (+1, -1):
        Ps = 0.5 * (np.eye(N) + s * sig) @ proj([i for i in range(N) if abs(Jf[i]).sum() > 0])
        ah = Ps @ a; yh = Ps @ y
        na = np.linalg.norm(ah)
        c = (yh @ ah) / na ** 2; sn = (yh @ (Jf @ ah)) / na ** 2
        out.append((np.arctan2(sn, c), np.hypot(c, sn)))
    return out      # [(u', r+), (v', r-)]


def wrap(x):
    return (x + np.pi) % (2 * np.pi) - np.pi


ARTEN = defaultdict(list)
SPIEGEL = []
for name in FUND_B:
    M = MAP[name]
    for vn, idx, Jf, tn, a in FAELLE:
        P = proj(idx); sig = -2 * (G @ P) @ Jf
        def koord(chi, t):
            (u, r1), (v, r2) = torus_koord(M @ bfeld(Jf, a, chi, t), Jf, sig, a)
            return u, v, r1, r2
        c0, t0, h = 0.37, 0.53, 1e-3
        u0, v0, r1, r2 = koord(c0, t0)
        uc, vc, _, _ = koord(c0 + h, t0); ut, vt, _, _ = koord(c0, t0 + 2 * h)      # t/2 um h
        dudc, dvdc = wrap(uc - u0) / h, wrap(vc - v0) / h
        dudk, dvdk = wrap(ut - u0) / h, wrap(vt - v0) / h
        # chi' = (u'+v')/2, kappa' = (u'-v')/2 mit kappa = t/2
        Jm = np.round(0.5 * np.array([[dudc + dvdc, dudk + dvdk], [dudc - dvdc, dudk - dvdk]]), 4)
        chi_off = np.degrees(wrap((u0 + v0) - (Jm[0, 0] * 2 * c0 + Jm[0, 1] * t0))) / 2
        kap_off = np.degrees(wrap((u0 - v0) - (Jm[1, 0] * 2 * c0 + Jm[1, 1] * t0))) / 2
        ARTEN[name].append((vn, tn, tuple(float(x) for x in Jm.flatten()), float(round(chi_off % 180, 3)), float(round(kap_off % 180, 3)), abs(r1 - 1) < 1e-8 and abs(r2 - 1) < 1e-8))
    arten = Counter((x[2], x[5]) for x in ARTEN[name])
    for (jm, auf), anz in arten.items():
        offs = sorted(set((x[3], x[4]) for x in ARTEN[name] if x[2] == jm))
        art = "Spiegelung in chi" if jm[0] == -1 else ("Drehung in chi" if jm[0] == 1 else "mischt chi und t/2")
        print(f"    {name}: {anz}/15 Faelle, (chi', kappa') = [[{jm[0]:+.0f}, {jm[1]:+.0f}], [{jm[2]:+.0f}, {jm[3]:+.0f}]] (chi, kappa) + Versatz; {art}; auf dem Torus: {auf}; Versatz (chi, kappa; je mod 180) in Grad: {offs[:6]}{' ...' if len(offs) > 6 else ''}")
        if jm[0] == -1 and jm[1] == 0:
            for x in ARTEN[name]:
                if x[2] == jm: SPIEGEL.append((name, x[0], x[1], x[3] / 2 % 45))

# ------------------------------------------------------------------------------------- Teil B
print("\n=== Teil B: Leptonblock, F = rK (cos kappa + sin kappa e8) + rR (cos delta e7 + sin delta e15) ===")
LPROBEN = [(rng.uniform(0.5, 1.5), rng.uniform(0.5, 1.5), rng.uniform(-3, 3), rng.uniform(-3, 3)) for _ in range(8)]


def lfeld(rk, rr, kap, dl):
    F = np.zeros(N); F[0] = rk * np.cos(kap); F[8] = rk * np.sin(kap); F[7] = rr * np.cos(dl); F[15] = rr * np.sin(dl); return F


LKL = {}
for name, M in LISTE:
    paare = []; gueltig = True
    for rk, rr, kap, dl in LPROBEN:
        F2 = M @ lfeld(rk, rr, kap, dl)
        if im_raum(F2) != "Hn": gueltig = False; break
        paare.append((rr ** 2 / rk ** 2, rho(F2)))
    LKL[name] = "raus" if not gueltig else klass(paare)
z = Counter(LKL.values())
print("  Klassen: " + "; ".join(f"{k}: {v}" for k, v in sorted(z.items())))
FUND_L = [n for n, k in LKL.items() if k == "tausch"]
print(f"  rho -> 1/rho auf dem Leptonblock: {FUND_L}")
print("  Wirkung auf die Winkel (kappa' = Kernwinkel des Bilds, delta' = Richtungswinkel des Bilds):")
LART = {}
for name in FUND_L:
    M = MAP[name]
    def lk(kap, dl):
        F2 = M @ lfeld(1.0, 1.0, kap, dl)
        return np.arctan2(F2[8], F2[0]), np.arctan2(F2[15], F2[7])
    k0, d0, h = 0.31, 0.47, 1e-3
    a0, b0 = lk(k0, d0); a1, b1 = lk(k0 + h, d0); a2, b2 = lk(k0, d0 + h)
    Jm = np.round(np.array([[wrap(a1 - a0) / h, wrap(a2 - a0) / h], [wrap(b1 - b0) / h, wrap(b2 - b0) / h]]), 4)
    off = (float(round(np.degrees(wrap(a0 - Jm[0] @ [k0, d0])) % 360, 3)) % 360, float(round(np.degrees(wrap(b0 - Jm[1] @ [k0, d0])) % 360, 3)) % 360)
    det = int(round(np.linalg.det(M[np.ix_(HN, HN)])))
    LART[name] = (tuple(float(x) for x in Jm.flatten()), off, det)
arten = defaultdict(list)
for n, v in LART.items(): arten[v].append(n)
for (jm, off, det), namen in sorted(arten.items(), key=lambda x: -len(x[1])):
    print(f"    (kappa', delta') = [[{jm[0]:+.0f}, {jm[1]:+.0f}], [{jm[2]:+.0f}, {jm[3]:+.0f}]] (kappa, delta) + {off} Grad; det auf Hn {det:+d}; {len(namen)} Abb.: {namen[:8]}{' ...' if len(namen) > 8 else ''}")
# feste Felder der Tausch-Abbildungen auf Hn
print("  Feste Felder (Eigenwert +1 auf Hn) der Abbildungen mit rho -> 1/rho:")
fz = Counter()
for name in FUND_L:
    M4 = MAP[name][np.ix_(HN, HN)]
    w, vec = np.linalg.eig(M4)
    fz[int(np.sum(np.abs(w - 1) < 1e-8))] += 1
print("    Dimension des Festraums -> Anzahl Abbildungen: ", dict(sorted(fz.items())))

# ------------------------------------------------------------------------------------- Teil C
print("\n=== Teil C: Verhalten gegen die Feldgleichung D_theta (Symbole L(u_theta(e_i)), L(e8)) ===")
LSTACK = np.array([m.flatten() for m in LB])     # L(e_0) = 1


def zerlege(A):
    c = LSTACK @ A.flatten() / 16.0
    return c, nrm(A - np.tensordot(c, np.array(LB), axes=1))


def uvec(t, i):
    v = np.zeros(N); v[i] = np.cos(t); v[i + 8] = np.sin(t); return v


def Lvec(v):
    return sum(v[i] * LB[i] for i in range(N))


def dtheta_test(M):
    """Rueckgabe: (Symbole bleiben Symbole?, Bild von L8, Winkelregel, Rest)"""
    if abs(np.linalg.det(M)) < 1e-9:
        return ("nicht umkehrbar",)
    Mi = np.linalg.inv(M)
    c8, r8 = zerlege(M @ L8 @ Mi)
    if r8 > 1e-8:
        return ("nein (L8-Bild kein L(x))",)
    b8 = "+L8" if np.allclose(c8, E[8]) else ("-L8" if np.allclose(c8, -E[8]) else "anderes L(x): " + str(np.round(c8[np.abs(c8) > 1e-9], 3)))
    regeln = set(); kern_anteil = 0.0
    for th in (0.0, 0.2, 0.9):
        for i in range(1, 8):
            c, r = zerlege(M @ Lvec(uvec(th, i)) @ Mi)
            if r > 1e-8:
                return ("nein (Richtungs-Symbol kein L(x))",)
            kern_anteil = max(kern_anteil, abs(c[0]), abs(c[8]))
            j = int(np.argmax(c[1:8] ** 2 + c[9:16] ** 2)) + 1
            if abs(c[j] ** 2 + c[j + 8] ** 2 - 1) > 1e-8:
                regeln.add("gemischt"); continue
            regeln.add((round(th, 1), round(np.degrees(np.arctan2(c[j + 8], c[j])) % 360, 3)))
    if kern_anteil > 1e-8:
        return ("nein (Richtungs-Symbol bekommt Kern-Anteil)", b8)
    if "gemischt" in regeln:
        return ("Symbole bleiben L(x), aber keine Gleichung D_theta'", b8)
    # Regel theta' = eps theta + c?
    d = defaultdict(set)
    for th, tp in regeln: d[th].add(tp)
    def passt(eps):
        cs = set()
        for th, tps in d.items():
            for tp in tps: cs.add(round((tp - eps * np.degrees(th)) % 180, 1))
        return cs
    for eps in (+1, -1):
        cs = passt(eps)
        if len(cs) == 1:
            return ("ja", b8, f"theta' = {'+' if eps > 0 else '-'}theta + {cs.pop()} Grad (mod 180)")
    return ("Symbole bleiben, Winkelregel nicht einheitlich", b8)


geprueft = sorted(set(FUND_B + FUND_AB + FUND_P + FUND_L))
dz = defaultdict(list)
for name in geprueft:
    dz[dtheta_test(MAP[name])].append(name)
for k, namen in sorted(dz.items(), key=lambda x: -len(x[1])):
    print(f"  {k}: {len(namen)} Abb.: {namen[:10]}{' ...' if len(namen) > 10 else ''}")
print("  Vergleich, erster Tausch X(3,0):", dtheta_test(XREF), "; C:", dtheta_test(C), "; psi:", dtheta_test(PSI))
SYM = [n for n in geprueft if dtheta_test(MAP[n])[0] == "ja"]
print(f"  Funde, die D_theta auf eine Gleichung D_theta' abbilden: {SYM}")

# ------------------------------------------------------------------------------------- Vergleich Leptonen / Quarks
print("\n=== Vergleich Leptonen / Quarks (K2) ===")
nur_q = sorted(set(FUND_B + FUND_AB + FUND_P) - set(FUND_L)); nur_l = sorted(set(FUND_L) - set(FUND_B + FUND_AB + FUND_P)); beide = sorted(set(FUND_L) & set(FUND_B + FUND_AB + FUND_P))
print(f"  Tausch nur auf Quark-Produkten: {len(nur_q)}; nur auf dem Leptonblock: {len(nur_l)}; auf beiden: {len(beide)}")
print(f"    auf beiden: {beide}")
print(f"    nur Quark: {nur_q}")
print(f"    nur Lepton: {nur_l}")
print(f"  Auf dem zweiten Feld: Spiegelungen in chi: {sorted(set(x[0] for x in SPIEGEL))}")
dreh = sorted(n for n in FUND_B if all(x[2][0] == 1 for x in ARTEN[n]))
print(f"  Auf dem zweiten Feld: Drehungen in chi (kein festes chi): {dreh}")

# ------------------------------------------------------------------------------------- Teil D
print("\n=== Teil D: Zahl und Ladung ===")
print("  Produkt in Winkeln: Kernwinkel kappa_p und Richtungswinkel delta_p des Produkts a b (Grad) bei chi = 0,6:")
d0s = Counter()
for vn, idx, Jf, tn, a in FAELLE:
    zeile = []
    for t in (0.0, 0.8, -1.3):
        p = mul(a, bfeld(Jf, a, 0.6, t))
        kp = np.degrees(np.arctan2(p[8], p[0])) % 360; dp = np.degrees(np.arctan2(p[15], p[7])) % 360
        zeile.append((kp + np.degrees(t) / 2) % 360); zeile.append((dp - np.degrees(t) / 2) % 360)
    assert max(abs(wrap(np.radians(z - zeile[0]))) for z in zeile[0::2]) < 1e-9 and max(abs(wrap(np.radians(z - zeile[1]))) for z in zeile[1::2]) < 1e-9
    d0s[(float(round(zeile[0], 3)), float(round(zeile[1], 3) % 180))] += 1
print(f"    kappa_p = 180 - t/2 und delta_p = delta_0 + t/2 exakt (Rest < 1e-9) in allen 15 Faellen; (kappa_p + t/2, delta_0 mod 180): {dict(d0s)}")
print("    Der Fluss dreht also Kern UND Richtung des Produkts, gegenlaeufig um t/2; kappa_p + delta_p ist laengs des Flusses fest.")

achsen = sorted(set(round(x[3], 3) for x in SPIEGEL))
print(f"  Spiegelungen in chi auf dem zweiten Feld: {achsen if achsen else 'keine'}")
print("  Spiegelungen auf dem Produkt (Abbildungen mit rho -> 1/rho und M p = +-p loesbar): feste Produkte in der Familie (chi, t)")
werte = set()
tgrid = np.linspace(0, 4 * np.pi, 1441)[:-1]      # Schritt 0,5 Grad in t, 0,25 Grad in t/2
PT = {}
for vn, idx, Jf, tn, a in FAELLE:
    Ga = G @ a      # auf dem farbigen Block G^2 = -1/4: S(t) a = cos(t/2) a + 2 sin(t/2) G a
    assert np.linalg.norm(S(0.7) @ a - (np.cos(0.35) * a + 2 * np.sin(0.35) * Ga)) < 1e-12
    for chi in (np.pi / 4, 3 * np.pi / 4):
        PT[(vn, tn, chi)] = [mul(a, (np.cos(chi) * np.eye(N) + np.sin(chi) * Jf) @ (np.cos(t / 2) * a + 2 * np.sin(t / 2) * Ga)) for t in tgrid]
zus = Counter()
for name in FUND_P:
    M = MAP[name]
    M4 = M[np.ix_(HN, HN)]
    if not np.allclose(M4 @ M4, np.eye(4)):
        zus["keine Involution auf Hn (M^2 = -1), kein festes Produkt"] += 1; continue
    art = Counter()
    for vn, idx, Jf, tn, a in FAELLE:
        for chi in (np.pi / 4, 3 * np.pi / 4):
            for sgn in (+1, -1):
                res = np.array([np.linalg.norm(M @ p - sgn * p) for p in PT[(vn, tn, chi)]])
                if res.max() < 1e-9:
                    art["fest fuer jedes t"] += 1
                elif res.min() < 1e-9:
                    for t in tgrid[res < 1e-9]:
                        k2 = float(round(np.degrees(t) / 2 % 180, 3))
                        c2 = np.cos(t / 2) ** 2
                        art[f"fest bei t/2 = {k2}"] += 1
                        if c2 > 1e-12: werte.add(round(1 / 3 + 1 / (6 * c2), 6))
                else:
                    art["nie fest"] += 1
    print(f"    {name}: " + "; ".join(f"{k}: {v}" for k, v in sorted(art.items())))
for k, v in zus.items(): print(f"    {k}: {v} Abb.")
werte.add(round(2 / 3, 6))      # fest fuer jedes t: zusammen mit dem ersten Tausch (t/2 = 45 Grad) K_q = 2/3
werte = sorted(float(w) for w in werte)
print(f"  K_q an den festen Produkten (chi = 45 Grad, K_q = 1/3 + 1/(6 cos^2(t/2)); dazu 2/3 aus erstem und zweitem Tausch zusammen): {werte}")


def treffer(kd, ku):
    return [(w, "d") for w in werte if abs(w - kd) <= 3 * SKD] + [(w, "u") for w in werte if abs(w - ku) <= 3 * SKU]


tr = treffer(KD, KU)
shifts = [s * n for n in range(1, 7) for s in (0.01, -0.01)] + [0.07]
ctr = [(round(s, 2), treffer(KD + s, KU + s)) for s in shifts]
ng = sum(1 for s, t in ctr if t)
print(f"  Treffer innerhalb 3 sigma an (K_d, K_u) = ({KD}, {KU}): {tr}; Kontrolle, 13 verschobene Zielpaare: getroffen {ng}")
for w in werte:
    print(f"    Wert {w:.6f}: Abstand zu K_d {(w - KD)/SKD:+.1f} sigma, zu K_u {(w - KU)/SKU:+.1f} sigma")
k3 = len(tr) > 0 and ng <= 1
print(f"K3: {'erfuellt' if k3 else 'nicht erfuellt'}")
k4 = False
print("  Ladung: rho -> 1/rho ist gerade in chi; die Funde auf dem zweiten Feld vertauschen mit Jc oder sind Jc selbst; kein Wert haengt am Vorzeichen von chi oder sigma.")
print(f"K4: {'erfuellt' if k4 else 'nicht erfuellt'}")

# ------------------------------------------------------------------------------------- Urteil
print("\n=== Urteil nach Vorab-Regel ===")
gleich_lq = set(FUND_P) == set(FUND_L)
print(f"  Abbildungen mit rho -> 1/rho auf dem Produkt und auf dem Leptonblock sind dieselbe Menge: {gleich_lq} (das Produkt ist ein Element des Leptonblocks)")
u1 = False
u2 = gleich_lq and len(FUND_P) > 0
u3 = len(SPIEGEL) == 0
k2 = not u2
print(f"  K2 (Unterschied Leptonen/Quark-Produkte): {'erfuellt' if k2 else 'nicht erfuellt'}")
print(f"  U1 (nicht aus der Liste): {u1}; U2 (gleiche Wirkung, fester Punkt rho = 1 auf beiden Seiten): {u2}; U3 (auf den Quarkfeldern nur Drehungen in chi, kein festes chi): {u3}")
print(f"  Symmetrie der Feldgleichung unter den Funden: {len(SYM)} von {len(geprueft)}")
if k1 and k2 and k3 and k4 and not (u1 or u2):
    u = "traegt"
elif k1 and k2 and not (u2 or u3):
    u = "traegt teilweise"
else:
    u = "widerlegt (nur Umbenennung)" if k1 else "widerlegt (kein zweiter Tausch)"
print(f"K1 {k1}, K2 {k2}, K3 {k3}, K4 {k4}; U2 {u2}, U3 {u3} -> {u}")
