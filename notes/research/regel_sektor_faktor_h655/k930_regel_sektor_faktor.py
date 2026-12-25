"""k930, Hauptrechnung zu Test H655: Regel Sektor zu Faktor auf Stufe 5 (Bit B4).

Aufruf (aus diesem Ordner): python3 -B k930_regel_sektor_faktor.py | tee k930_out.txt
Vorab-Notiz: Vorab_H655_Regel_Sektor_Faktor.md (Commit 319e083, vor der Rechnung). Teile B, C, D; Teil A (Bestandssuche)
steht in k930a_bestandssuche.py.

Grundlage: Vorzeichentafel und Erzeuger aus k915 (H640), wie in k924 (H649). Basisprodukte exakt in ganzen Zahlen,
Gruppenelemente als float64 (Eintraege (p + q sqrt 3)/2, Abweichungen werden ausgegeben).
Gitter (a, b): u = f_a (x) f_b, u[2*alpha + beta] = f_a[alpha] f_b[beta], alpha = Bit 16 (Stufe 5), beta = Bit 8 (Stufe 4).
Klassen: R Zeilen (a fest), S Spalten (b fest), D (b - a fest), A (a + b fest).
"""
import itertools
import json
import math
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
HIER = Path(__file__).resolve().parent
FORSCH = HIER.parent
sys.path.insert(0, str(FORSCH / "kopien_turm_sorten_h640"))
import k915_kopien_turm_sorten as k915  # noqa: E402
import numpy as np  # noqa: E402

T0 = time.time()
DATEN = {}


def pr(s=""):
    print(s, flush=True)


def out(name, value):
    pr(f"{name} = {value}")
    DATEN[name] = value


N = 32
S = k915.vorzeichen(5)
R3 = math.sqrt(3)


def mul(u, v):
    """Produkt zweier Vektoren in A5 (Laenge 32), exakt fuer ganze Zahlen."""
    w = np.zeros(N, dtype=u.dtype)
    for x in np.nonzero(u)[0]:
        for y in np.nonzero(v)[0]:
            w[x ^ y] += u[x] * v[y] * S[x, y]
    return w


def e(k):
    v = np.zeros(N, dtype=np.int64)
    v[k] = 1
    return v


def konj(v):
    w = -v.copy()
    w[0] = v[0]
    return w


# ---------------------------------------------------------------- Kopien und Gruppe
f = [np.array([1.0, 0.0]), np.array([-0.5, R3 / 2]), np.array([-0.5, -R3 / 2])]
PKT = [(a, b) for a in range(3) for b in range(3)]
U = {ab: np.kron(f[ab[0]], f[ab[1]]) for ab in PKT}


def raum(u):
    B = np.zeros((8, N))
    B[0, 0] = 1
    for i in range(1, 8):
        for k in range(4):
            B[i, 8 * k + i] = u[k]
    return B


RAUM = {ab: raum(U[ab]) for ab in PKT}
PROJ = {ab: RAUM[ab].T @ RAUM[ab] for ab in PKT}

namen = ["psi_4", "eps_4", "psi_5", "eps_5"]
gb = {nm: k915.generator_bilder(nm.split("_")[0], int(nm.split("_")[1]), N) for nm in namen}
out("kontrolle_verletzungen_erzeuger", sum(k915.verletzungen(gb[nm], S, N) for nm in namen))
GEN = {}
for nm in namen:
    G0, G1 = k915.matrix(gb[nm], N)
    GEN[nm] = (G0 + R3 * G1) / 2.0


def schluessel(M):
    return (np.round(M, 9) + 0.0).tobytes()


GRUPPE = {schluessel(np.eye(N)): np.eye(N)}
front = [np.eye(N)]
while front:
    X = front.pop()
    for nm in namen:
        Y = GEN[nm] @ X
        k = schluessel(Y)
        if k not in GRUPPE:
            GRUPPE[k] = Y
            front.append(Y)
            assert len(GRUPPE) <= 200
GR = list(GRUPPE.values())
out("kontrolle_ordnung_sigma5", len(GR))


def auf_kopien(M):
    """Permutation der 9 Kopien als dict (a,b) -> (a',b')."""
    res = {}
    for ab in PKT:
        bild = M @ PROJ[ab] @ M.T
        treffer = [cd for cd in PKT if np.abs(bild - PROJ[cd]).max() < 1e-9]
        assert len(treffer) == 1
        res[ab] = treffer[0]
    return res


WIRK = [auf_kopien(M) for M in GR]
getrennt = all(all(w[(a, b)] == (w[(a, 0)][0], w[(0, b)][1]) for a, b in PKT) for w in WIRK)
out("kontrolle_getrennt_ohne_tausch", int(getrennt))
gw = {nm: auf_kopien(GEN[nm]) for nm in namen}
for nm in namen:
    pr(f"# {nm}: a -> {[gw[nm][(a, 0)][0] for a in range(3)]}, b -> {[gw[nm][(0, b)][1] for b in range(3)]}")

# ---------------------------------------------------------------- B
pr("# --- B. Raum der Lesarten auf AG(2,3)")
KL = {"R": lambda a, b: a % 3, "S": lambda a, b: b % 3, "D": lambda a, b: (b - a) % 3, "A": lambda a, b: (a + b) % 3}
KLN = list(KL)


def klasse_bild(w, X):
    """Bild der Klasse X unter der Gitterpermutation w: Name der Klasse, deren Linien die Bilder sind."""
    for Y in KLN:
        ok = True
        for c in range(3):
            linie = [p for p in PKT if KL[X](*p) == c]
            bilder = {KL[Y](*w[p]) for p in linie}
            if len(bilder) != 1:
                ok = False
                break
        if ok:
            return Y
    raise RuntimeError


B1 = {nm: {X: klasse_bild(gw[nm], X) for X in KLN} for nm in namen}
for nm in namen:
    pr(f"# B1 {nm}: {B1[nm]}")
b1_ok = (all(B1[nm] == {X: X for X in KLN} for nm in ["psi_4", "psi_5"])
         and all(B1[nm] == {"R": "R", "S": "S", "D": "A", "A": "D"} for nm in ["eps_4", "eps_5"]))
out("b1_wie_vorhergesagt", int(b1_ok))
bild_klassen = {tuple(klasse_bild(w, X) for X in KLN) for w in WIRK}
out("b1_bild_der_gruppe_auf_klassen", len(bild_klassen))

LESARTEN = []
for xr, xi in itertools.permutations(KLN, 2):
    for Y in KLN:
        if Y in (xr, xi):
            continue
        for c in range(3):
            LESARTEN.append((xr, xi, Y, c))
out("b_lesarten", len(LESARTEN))


def lesart_bild(w, L):
    xr, xi, Y, c = L
    linie = [p for p in PKT if KL[Y](*p) == c]
    bl = [w[p] for p in linie]
    xr2, xi2, Y2 = (klasse_bild(w, X) for X in (xr, xi, Y))
    c2 = {KL[Y2](*p) for p in bl}
    assert len(c2) == 1
    return (xr2, xi2, Y2, c2.pop())


def bahnen(gruppe, menge):
    rest = list(menge)
    res = []
    while rest:
        x = rest[0]
        orb = {lesart_bild(w, x) for w in gruppe}
        res.append(orb)
        rest = [y for y in rest if y not in orb]
    return res


BA = bahnen(WIRK, LESARTEN)
out("b2_bahnen", len(BA))
out("b2_laengen", " ".join(map(str, sorted(len(o) for o in BA))))


def relativ(L):
    """relatives Element Index_Re -> Index_Im laengs der Linie als (eps, t) mit x -> eps x + t."""
    xr, xi, Y, c = L
    linie = [p for p in PKT if KL[Y](*p) == c]
    m = {KL[xr](*p): KL[xi](*p) for p in linie}
    assert len(m) == 3 and len(set(m.values())) == 3
    for ep, t in itertools.product((1, -1), range(3)):
        if all(m[x] == (ep * x + t) % 3 for x in range(3)):
            return ep, t
    raise RuntimeError


b2_ok = len(BA) == 12 and all(len(o) == 6 for o in BA)
b3_ok = True
PAARZEILEN = []
for xr, xi in itertools.permutations(KLN, 2):
    alts = [L for L in LESARTEN if L[:2] == (xr, xi)]
    stab = [w for w in WIRK if klasse_bild(w, xr) == xr and klasse_bild(w, xi) == xi]
    ob = bahnen(stab, alts)
    rel = [relativ(L) for L in alts]
    bij = len(set(rel)) == 6
    b3_ok &= bij
    lae = sorted(len(o) for o in ob)
    soll = [6] if {xr, xi} == {"R", "S"} else [3, 3]
    b2_ok &= (lae == soll)
    getrennt_nach_Y = all(len({L[2] for L in o}) == 1 for o in ob)
    eps_je_Y = {Y: sorted({relativ(L)[0] for L in alts if L[2] == Y}) for Y in {L[2] for L in alts}}
    zeile = f"({xr},{xi}): Stab {len(stab)}, Bahnen {lae}, getrennt nach Y {int(getrennt_nach_Y)}, eps je Y {eps_je_Y}, bijektiv {int(bij)}"
    PAARZEILEN.append(zeile)
    pr("# " + zeile)
    DATEN[f"b2_paar_{xr}{xi}_bahnen"] = " ".join(map(str, lae))
    DATEN[f"b2_paar_{xr}{xi}_stab"] = len(stab)
out("b2_wie_vorhergesagt", int(b2_ok))
out("b3_bijektiv_alle_paare", int(b3_ok))
# Satz B: Verschiebungen halten Klassen und wirken transitiv auf den Linien jeder Klasse
trans_ok = True
TRANS = [w for w in WIRK if all(klasse_bild(w, X) == X for X in KLN)]
out("b_satz_untergruppe_klassenfest", len(TRANS))
for X in KLN:
    bilder = {KL[X](*w[p]) for w in TRANS for p in PKT if KL[X](*p) == 0}
    trans_ok &= (bilder == {0, 1, 2})
out("b_satz_transitiv_auf_linien_jeder_klasse", int(trans_ok))
KRIT_a = b1_ok and b2_ok and b3_ok and trans_ok and len(BA) == 12

# ---------------------------------------------------------------- C
pr("# --- C. Zeilen- und Spalten-Algebren")
ZEILE0 = list(range(16))
SPALTE0 = [k for k in range(N) if not (k & 8)]
out("c_spalte0_indizes", " ".join(map(str, SPALTE0)))
iota = {i: (i if i < 8 else i + 8) for i in range(16)}   # A4 -> Spalte b = 0


def abgeschlossen(idx):
    s = set(idx)
    return all((x ^ y) in s for x in idx for y in idx)


out("c1_spalte0_abgeschlossen", int(abgeschlossen(SPALTE0)))
verl = sum(1 for x in range(16) for y in range(16) if S[iota[x], iota[y]] != S[x, y] or iota[x ^ y] != (iota[x] ^ iota[y]))
out("c1_isomorphismus_A4_spalte0_verletzungen", verl)


def erzeugte_dim(raeume):
    B = np.vstack(raeume)
    uu, ss, _ = np.linalg.svd(B.T, full_matrices=False)
    Q = uu[:, :int((ss > 1e-9).sum())]
    while True:
        neu = [mul(Q[:, i], Q[:, j]) for i in range(Q.shape[1]) for j in range(Q.shape[1])]
        M = np.hstack([Q, np.array(neu).T])
        r = np.linalg.matrix_rank(M, 1e-8)
        if r == Q.shape[1]:
            return r
        uu, ss, _ = np.linalg.svd(M, full_matrices=False)
        Q = uu[:, :r]


for b in range(3):
    out(f"c1_spalte{b}_erzeugte_dim", erzeugte_dim([RAUM[(a, b)] for a in range(3)]))
for a in range(3):
    out(f"c1_zeile{a}_erzeugte_dim", erzeugte_dim([RAUM[(a, b)] for b in range(3)]))
# Spalten 1, 2 als Bilder der Spalte 0 unter Sigma_5
bild_sp = set()
for w in WIRK:
    bild_sp.add(tuple(sorted({w[(a, 0)][1] for a in range(3)})))
out("c1_spalten_bilder_von_spalte0", " ".join(str(s) for s in sorted(bild_sp)))


def derivationen(idx):
    """dim Der der Teilalgebra mit Basis e_idx (Basisprodukte e_x e_y = +- e_(x^y))."""
    n = len(idx)
    pos = {k: i for i, k in enumerate(idx)}
    # Unbekannte D[i, j] (Bild von e_idx[i] hat Koeffizient j); Gleichung fuer (x, y, Komponente)
    zeilen = []
    for xi, x in enumerate(idx):
        for yi, y in enumerate(idx):
            z = pos[x ^ y]
            s = S[x, y]
            for k in range(n):
                row = np.zeros(n * n)
                row[z * n + k] += s                       # D(e_x e_y) = s D(e_z)
                # D(e_x) e_y: sum_j D[x, j] e_j e_y -> Komponente k: j = k ^ y
                j = pos.get(idx[k] ^ y)
                if j is not None:
                    row[xi * n + j] -= S[idx[j], y]
                j = pos.get(idx[k] ^ x)
                if j is not None:
                    row[yi * n + j] -= S[x, idx[j]]
                zeilen.append(row)
    M = np.array(zeilen)
    sv = np.linalg.svd(M, compute_uv=False)
    r = int((sv > 1e-9).sum())
    luecke = (sv[r - 1], sv[r] if r < len(sv) else 0.0)
    return n * n - r, luecke


dz, lz = derivationen(ZEILE0)
ds, ls_ = derivationen(SPALTE0)
pr(f"# Singulaerwerte an der Rangkante: Zeile {lz[0]:.3e} / {lz[1]:.1e}, Spalte {ls_[0]:.3e} / {ls_[1]:.1e}")
out("c2_der_zeile0", dz)
out("c2_der_spalte0", ds)
d3, _ = derivationen(list(range(8)))
out("c2_kontrolle_der_oktonionen", d3)


def cd_verletzungen(idx, ell):
    """Zahl der Basispaare ((x,y),(z,w)) von CD(B) mit Phi(p q) != Phi(p) Phi(q); Phi(x, y) = x + y ell."""
    basis = [e(k) for k in idx]
    elemente = [(b, np.zeros(N, dtype=np.int64)) for b in basis] + [(np.zeros(N, dtype=np.int64), b) for b in basis]

    def phi(p):
        return p[0] + mul(p[1], ell)

    v = 0
    for p in elemente:
        for q in elemente:
            x, y = p
            z, w = q
            prod = (mul(x, z) - mul(konj(w), y), mul(w, x) + mul(y, konj(z)))
            if np.any(phi(prod) != mul(phi(p), phi(q))):
                v += 1
    return v


out("c3_kontrolle_zeile0_ell_e16", cd_verletzungen(ZEILE0, e(16)))
KOMPL = [k for k in range(N) if k & 8]
c3 = {}
for k in KOMPL:
    for sg in (1, -1):
        c3[(k, sg)] = cd_verletzungen(SPALTE0, sg * e(k))
out("c3_kandidaten", len(c3))
out("c3_kandidaten_ohne_verletzung", sum(1 for v in c3.values() if v == 0))
out("c3_kleinste_verletzungszahl", min(c3.values()))
out("c3_groesste_verletzungszahl", max(c3.values()))
pr("# c3 je Kandidat (k: +, -): " + ", ".join(f"{k}: {c3[(k, 1)]}/{c3[(k, -1)]}" for k in KOMPL))
KRIT_b = (DATEN["c1_spalte0_abgeschlossen"] == 1 and verl == 0 and all(DATEN[f"c1_spalte{b}_erzeugte_dim"] == 16 for b in range(3))
          and dz == 14 and ds == 14 and DATEN["c3_kontrolle_zeile0_ell_e16"] == 0 and DATEN["c3_kandidaten_ohne_verletzung"] == 0)

# ---------------------------------------------------------------- D
pr("# --- D. Haelften-Lesarten L3 (Bit 16) und L3' (Bit 8)")


def etikett(v2):
    """Index c mit v2 parallel zu f_c (bis aufs Vorzeichen), None bei Null, -1 wenn keine."""
    n = np.linalg.norm(v2)
    if n < 1e-12:
        return None
    for c in range(3):
        if abs(abs(v2 @ f[c]) - n) < 1e-12:
            return c
    return -1


def haelften(ab, bit):
    u = U[ab]
    if bit == 16:      # alpha: u[2*alpha + beta]; erste Haelfte alpha = 0
        return u[[0, 1]], u[[2, 3]]
    return u[[0, 2]], u[[1, 3]]   # beta = 0 bzw. 1


D1 = {}
for bit, name, soll in ((16, "L3", 1), (8, "L3s", 0)):
    ok = True
    for ab in PKT:
        h0, h1 = haelften(ab, bit)
        l0, l1 = etikett(h0), etikett(h1)
        D1[(name, ab)] = (l0, l1)
        erwartet_null = (ab[0] == 0) if bit == 16 else (ab[1] == 0)
        ok &= (l0 == ab[soll]) and ((l1 is None) if erwartet_null else (l1 == ab[soll]))
    out(f"d1_{name}_beide_haelften_gleicher_faktor", int(ok))
    pr(f"# {name}: " + ", ".join(f"{ab}->{D1[(name, ab)]}" for ab in PKT))

R8 = np.zeros((N, N), dtype=np.int64)
for x in range(N):
    R8[x ^ 8, x] = S[x, 8]
out("d2_R8_quadrat_plus_eins_max", int(np.abs(R8 @ R8 + np.eye(N, dtype=np.int64)).max()))
bilder8 = []
for M in GR:
    v = M @ e(8).astype(float)
    if not any(np.abs(v - w).max() < 1e-9 or np.abs(v + w).max() < 1e-9 for w in bilder8):
        bilder8.append(v)
out("d2_bilder_von_e8_bis_vorzeichen", len(bilder8))
stab8 = [i for i, M in enumerate(GR) if min(np.abs(M @ e(8) - e(8)).max(), np.abs(M @ e(8) + e(8)).max()) < 1e-9]
out("d2_stabilisator_von_pm_R8", len(stab8))
for i in stab8:
    w = WIRK[i]
    pr(f"# Stab(R8)-Element: a -> {[w[(a, 0)][0] for a in range(3)]}, b -> {[w[(0, b)][1] for b in range(3)]}")


def zulaessig(trip, name):
    l0 = [D1[(name, p)][0] for p in trip]
    l1 = [D1[(name, p)][1] for p in trip]
    return None not in l1 and len(set(l0)) == 3 and len(set(l1)) == 3


def bahnen_tripel(gruppe, mengen):
    rest = list(mengen)
    res = []
    while rest:
        x = rest[0]
        orb = {frozenset(w[p] for p in x) for w in gruppe}
        res.append(orb)
        rest = [y for y in rest if y not in orb]
    return res


for name in ("L3", "L3s"):
    zul = [frozenset(t) for t in itertools.combinations(PKT, 3) if zulaessig(t, name)]
    out(f"d3_{name}_zulaessige_tripel", len(zul))
    rel = set()
    for t in zul:
        m = {D1[(name, p)][0]: D1[(name, p)][1] for p in t}
        rel.add(tuple(m[x] for x in range(3)))
    out(f"d3_{name}_relative_elemente", " ".join(str(r) for r in sorted(rel)))
    # Bahnen unter Sigma_5 auf der Menge der zulaessigen Tripel (bleibt sie invariant?)
    inv = all(frozenset(w[p] for p in t) in set(zul) for w in WIRK for t in zul)
    out(f"d3_{name}_menge_sigma5_invariant", int(inv))
    st = [WIRK[i] for i in stab8]
    inv8 = all(frozenset(w[p] for p in t) in set(zul) for w in st for t in zul)
    out(f"d3_{name}_menge_stab_R8_invariant", int(inv8))
    if inv8:
        out(f"d3_{name}_bahnen_stab_R8", " ".join(map(str, sorted(len(o) for o in bahnen_tripel(st, zul)))))

# ---------------------------------------------------------------- Ende
pr("# --- Kriterien a und b (c, d in der Ergebnis-Notiz)")
out("krit_a", int(KRIT_a))
out("krit_b", int(KRIT_b))
pr(f"# Laufzeit {time.time() - T0:.1f} s")
(HIER / "k930_daten.json").write_text(json.dumps(DATEN, indent=1, ensure_ascii=False, default=str) + "\n")
