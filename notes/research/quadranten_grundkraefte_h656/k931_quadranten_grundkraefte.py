#!/usr/bin/env python3
"""k931 (H656): vier Frames bzw. vier Quadranten der Zustandsscheibe gegen die vier Grundkraefte.

Teile A-D der Vorab-Notiz. Aufruf: python k931_quadranten_grundkraefte.py > k931_out.txt
"""
import itertools
import json
import math

import numpy as np

BETA = 0.5494056
X = BETA**2
GAMMA_L = (1 + X) / (1 - X)

# Lehrbuchwerte (aus Vorwissen, im Skript fest notiert)
KRAEFTE = {
    "em": dict(dim=1, spin=1, masselos=True, reichweite_unendlich=True, alpha=1 / 137.036),
    "schwach": dict(dim=3, spin=1, masselos=False, reichweite_unendlich=False, alpha=0.0338),
    "stark": dict(dim=8, spin=1, masselos=True, reichweite_unendlich=False, alpha=0.118),
    "gravitation": dict(dim=None, spin=2, masselos=True, reichweite_unendlich=True, alpha=5.9e-39),
}

FRAMES = {
    "R": np.array([1, 0, 0], dtype=complex),
    "M": np.array([1, 1j * BETA, 0], dtype=complex),
    "P": np.array([1, 1j, 0], dtype=complex),
    "T": np.array([BETA, 1j, 0], dtype=complex),
}
QUADRANTEN = {  # generische Punkte: z = (1, i t, c) mit E.B != 0
    "++": np.array([1.0, 0.3j, 0.2 + 0.4j]),
    "+-": np.conj(np.array([1.0, 0.3j, 0.2 + 0.4j])),
    "-+": 1j * np.conj(np.array([1.0, 0.3j, 0.2 + 0.4j])),
    "--": 1j * np.array([1.0, 0.3j, 0.2 + 0.4j]),
}


def s_inv(z):
    return complex(np.sum(z * z))


def scheibe(z):
    E, B = z.real, z.imag
    u2 = float(E @ E + B @ B)  # 2u
    s = s_inv(z)
    return s.real / u2, s.imag / u2, 2 * float(np.linalg.norm(np.cross(E, B))) / u2


def J_B(z):
    return 1j * np.conj(z)


def T_rev(z):
    return np.conj(z)


def D_map(z):
    return 1j * z


# so(3) Erzeuger
L = np.zeros((3, 3, 3))
for i, j, k in itertools.permutations(range(3)):
    L[i, j, k] = -np.linalg.det(np.eye(3)[[i, j, k]])  # (L_i)_{jk} = -eps_{ijk}


def real6(v):
    return np.concatenate([v.real, v.imag])


def stab_dim(z, mit_dual=True, nur_drehungen=False):
    cols = [real6(L[i] @ z) for i in range(3)]
    if not nur_drehungen:
        cols += [real6(1j * (L[i] @ z)) for i in range(3)]
        if mit_dual:
            cols.append(real6(1j * z))
    Mx = np.array(cols).T
    rank = np.linalg.matrix_rank(Mx, tol=1e-10)
    return len(cols) - rank


def boost(z, eta):
    """Schub quer zum Feld: Drehung um Achse 3 mit imaginaerem Winkel."""
    c, sh = math.cosh(eta), math.sinh(eta)
    Rm = np.array([[c, -1j * sh, 0], [1j * sh, c, 0], [0, 0, 1]], dtype=complex)
    return Rm @ z


def bahnen(n, kanten):
    par = list(range(n))

    def f(a):
        while par[a] != a:
            a = par[a]
        return a

    for a, b in kanten:
        par[f(a)] = f(b)
    return len({f(a) for a in range(n)})


def klasse_frame(z):
    """Strahl-Invariante unter G0: s = 0 oder arg s."""
    s = s_inv(z)
    if abs(s) < 1e-12:
        return ("null",)
    return ("arg", round(math.atan2(s.imag, s.real), 9))


out = []
P = out.append
P("# k931 (H656): vier Quadranten gegen vier Grundkraefte")
P(f"beta_sym = {BETA}")
P(f"gamma_L = {GAMMA_L:.7f}")

# --- Kontrollen
eta = math.atanh(BETA)
zRb = boost(FRAMES["R"], eta)
P(f"kontrolle_schub_s_rest = {abs(s_inv(zRb) - s_inv(FRAMES['R'])):.3e}")
bM = scheibe(FRAMES["M"])
bRb = scheibe(zRb)
P(f"kontrolle_schub_R_nach_M_scheibe_rest = {max(abs(a - b) for a, b in zip(bM, bRb)):.3e}")
bJ = scheibe(J_B(FRAMES["M"]))
bT = scheibe(FRAMES["T"])
P(f"kontrolle_JB_M_gleich_T_rest = {max(abs(a - b) for a, b in zip(bJ, bT)):.3e}")
P(f"kontrolle_stab_R_in_so3_reell = {stab_dim(FRAMES['R'], nur_drehungen=True)}")
P("kontrolle_dim_so3C_reell = 6")

# --- Scheibenkoordinaten
for n, z in FRAMES.items():
    b = scheibe(z)
    P(f"scheibe_{n}: b_S = {b[0]:.6f}, b_C = {b[1]:.6f}, b_3 = {b[2]:.6f}")

# --- Teil A: Bahnen
names = list(FRAMES)
kl = [klasse_frame(FRAMES[n]) for n in names]
k0 = [(i, j) for i in range(4) for j in range(4) if kl[i] == kl[j]]
a_L1_G0 = bahnen(4, k0)
# G1: zusaetzlich J_B, T, D (auf Strahlen: Klasse des Bildes vergleichen)
k1 = list(k0)
for i, n in enumerate(names):
    for g in (J_B, T_rev, D_map):
        kg = klasse_frame(g(FRAMES[n]))
        for j in range(4):
            if kl[j] == kg:
                k1.append((i, j))
a_L1_G1 = bahnen(4, k1)
# G2: volle Dualitaetsdrehung: arg s beliebig -> Klasse nur null / nicht null
k2 = [(i, j) for i in range(4) for j in range(4) if (kl[i][0] == kl[j][0])]
a_L1_G2 = bahnen(4, k2)
P(f"a_L1_bahnen_G0 = {a_L1_G0}")
P(f"a_L1_bahnen_G1 = {a_L1_G1}")
P(f"a_L1_bahnen_G2 = {a_L1_G2}")

qn = list(QUADRANTEN)


def quad(z):
    b = scheibe(z)
    return ("+" if b[0] > 0 else "-") + ("+" if b[1] > 0 else "-")


assert all(quad(QUADRANTEN[q]) == q for q in qn)
# G0: s invariant, also Quadrant invariant
a_L2_G0 = 4
kq = []
for i, q in enumerate(qn):
    for g in (J_B, T_rev, D_map):
        kq.append((i, qn.index(quad(g(QUADRANTEN[q])))))
a_L2_G1 = bahnen(4, kq)
a_L2_G2 = a_L2_G1
P(f"a_L2_bahnen_G0 = {a_L2_G0}")
P(f"a_L2_bahnen_G1 = {a_L2_G1}")
P(f"a_L2_bahnen_G2 = {a_L2_G2}")
# Probe G0 an L2: zufaellige Lorentz-Elemente erhalten s
rng = np.random.default_rng(931)
mx = 0.0
for _ in range(200):
    A = sum((rng.normal() + 1j * rng.normal()) * L[i] for i in range(3))
    # exp(A) in SO(3,C)
    w, V = np.linalg.eig(A)
    g = (V * np.exp(w)) @ np.linalg.inv(V)
    for q in qn:
        z = QUADRANTEN[q]
        mx = max(mx, abs(s_inv(g @ z) - s_inv(z)) / abs(s_inv(z)))
P(f"a_L2_lorentz_s_rest_max = {mx:.3e}")

# --- Teil B: Stabilisatoren
stab = {}
for n, z in FRAMES.items():
    stab[n] = stab_dim(z)
    P(f"b_stab_{n} = {stab[n]}")
    P(f"b_stab_ohne_dual_{n} = {stab_dim(z, mit_dual=False)}")
stq = {}
for q, z in QUADRANTEN.items():
    stq[q] = stab_dim(z)
    P(f"b_stab_quadrant_{q} = {stq[q]}")
ziel = {1, 3, 8}
b_L1 = len(set(stab.values())) == 4 and ziel <= set(stab.values())
b_L2 = len(set(stq.values())) == 4 and ziel <= set(stq.values())
P(f"b_L1_erfuellt = {int(b_L1)}")
P(f"b_L2_erfuellt = {int(b_L2)}")

# --- Teil C: Kopplungen
q_frame = {}
for n, z in FRAMES.items():
    bS, bC, b3 = scheibe(z)
    E2, B2 = float(z.real @ z.real), float(z.imag @ z.imag)
    r = math.sqrt(min(E2, B2) / max(E2, B2))
    q_frame[n] = dict(q1=abs(bS), q2=b3, q3=E2 / (E2 + B2), q4=r)
    P(f"c_groessen_{n}: q1 = {abs(bS):.6f}, q2 = {b3:.6f}, q3 = {E2 / (E2 + B2):.6f}, q4 = {r:.6f}")
kn = list(KRAEFTE)
best = (math.inf, None)
best_frei = (math.inf, None)
n_komb = 0
for qk in ("q1", "q2", "q3", "q4"):
    for nexp in (1, 2):
        for perm in itertools.permutations(kn):
            n_komb += 1
            logs = []
            for fr, kr in zip(names, perm):
                v = q_frame[fr][qk] ** nexp
                logs.append(math.inf if v < 1e-300 else math.log(v / KRAEFTE[kr]["alpha"]))
            if any(math.isinf(t) for t in logs):
                dev = dev_frei = math.inf
            else:
                dev = max(abs(t) for t in logs)
                dev_frei = (max(logs) - min(logs)) / 2
            if dev < best[0]:
                best = (dev, (qk, nexp, perm))
            if dev_frei < best_frei[0]:
                best_frei = (dev_frei, (qk, nexp, perm))
P(f"c_kombinationen = {n_komb}")
P(f"c_beste_abweichung_ln = {best[0]:.4f}")
P(f"c_beste = {best[1]}")
P(f"c_beste_abweichung_ln_mit_vorfaktor = {best_frei[0]:.4f}")
P(f"c_beste_mit_vorfaktor = {best_frei[1]}")
P(f"c_schranke_ln2 = {math.log(2):.4f}")
c_L1 = best[0] <= math.log(2)
P(f"c_L1_erfuellt = {int(c_L1)}")
al = [KRAEFTE[k]["alpha"] for k in kn]
P(f"c_spanne_kopplungen_ln = {math.log(max(al) / min(al)):.3f}")
qpos = [v for f in q_frame.values() for v in f.values() if v > 0]
P(f"c_spanne_groessen_ln_max = {math.log(max(qpos) / min(qpos)) * 2:.3f}")

# --- Teil D
n_null = sum(1 for z in FRAMES.values() if abs(s_inv(z)) < 1e-12)
n_masselos = sum(1 for k in KRAEFTE.values() if k["masselos"])
n_reich = sum(1 for k in KRAEFTE.values() if k["reichweite_unendlich"])
P(f"d_L1_lichtartig = {n_null}")
P("d_L2_lichtartig = 0")
P(f"d_kraefte_masselos = {n_masselos}")
P(f"d_kraefte_unendliche_reichweite = {n_reich}")
d_L1 = n_null in (n_masselos, n_reich)
P(f"d_L1_erfuellt = {int(d_L1)}")
P("d_L2_erfuellt = 0")

# --- Urteil nach Vorab-Regel
def urteil(a, b, c, d):
    if not a:
        return "widerlegt"
    if b and (c or d):
        return "traegt"
    if b or c or d:
        return "traegt teilweise"
    return "nur umbenannt"


aL1 = a_L1_G1 == 4
aL2 = a_L2_G1 == 4
P(f"a_L1_erfuellt = {int(aL1)}")
P(f"a_L2_erfuellt = {int(aL2)}")
P(f"urteil_L1 = {urteil(aL1, b_L1, c_L1, d_L1)}")
P(f"urteil_L2 = {urteil(aL2, b_L2, False, False)}")
print("\n".join(out))
json.dump(dict(stab=stab, stab_quadranten=stq, q_frame=q_frame, beste=str(best), beste_frei=str(best_frei)),
          open(__file__.replace("_quadranten_grundkraefte.py", "_daten.json"), "w"), indent=1, default=float)
