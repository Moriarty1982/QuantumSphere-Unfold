"""k924, Hauptrechnung zu Test H649: Turm der Kopien auf Stufe 5 gegen Bit B4.

Aufruf (aus diesem Ordner): python3 -B k924_turm_gegen_b4.py | tee k924_out.txt
Vorab-Notiz: Vorab_H649_Turm_gegen_B4.md. Teile A, B, C1-C4, e. Kriterium d nicht hier.

Teile A, B, C1, C2: exakte Arithmetik aus k915 (Zahlen (p + q sqrt 3)/N, ganze Zahlen), Import.
Teil C3: float64 (Raenge ueber SVD mit ausgegebener Luecke).
Teil C4/e: Funktionen aus k325 (H142) und stable_part aus k326 (H143), unveraendert per exec, float64.
Gitter: (a, b) mit v = f_a (x) f_b wie in k325 (a = erster Tensorfaktor = Blockbit der Stufe 5,
b = zweiter = Blockbit der Stufe 4). Zeile = a fest, Spalte = b fest.
"""
import io
import itertools
import contextlib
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


KRIT = {}
n, N = 5, 32
S = k915.vorzeichen(n)

# ====================================================================== A
pr("# k924, H649, Stufe n = 5")
pr("# --- A. Erzeuger, Kopien, Gitter")
namen = ["psi_4", "eps_4", "psi_5", "eps_5"]
gbild = {nm: k915.generator_bilder(nm.split("_")[0], int(nm.split("_")[1]), N) for nm in namen}
verl = {nm: k915.verletzungen(gbild[nm], S, N) for nm in namen}
for nm in namen:
    out(f"a_verletzungen_{nm}", verl[nm])
mats = {nm: k915.matrix(gbild[nm], N) for nm in namen}


def reduziert(G):
    G0, G1, d = G
    while d % 2 == 0 and not np.any(G0 % 2) and not np.any(G1 % 2):
        G0, G1, d = G0 // 2, G1 // 2, d // 2
    return G0, G1, d


def key(G):
    return (G[2], G[0].tobytes(), G[1].tobytes())


eins = (np.eye(N, dtype=np.int64), np.zeros((N, N), dtype=np.int64), 1)
gens = {nm: reduziert((mats[nm][0], mats[nm][1], 2)) for nm in namen}


def ordnung(G):
    X, k = G, 1
    while key(X) != key(eins):
        X = reduziert(k915.komp(G, X))
        k += 1
        assert k < 100
    return k


for nm in namen:
    out(f"a_ordnung_{nm}", ordnung(gens[nm]))

T = k915.alle_tupel(2)                      # Spalten: z_(sigma=+1), z_(sigma=-1); 0,1,2,3 = 0,1,w,wbar
P, Q = k915.idempotente(n, T)
K = T.shape[0]
out("a_kopien", K)
out("a_abschluss_verletzt", k915.abschluss_verletzt(n, S, P, Q))
U = (P + math.sqrt(3) * Q) / 4.0            # Richtung u (Idempotent), m = 4
traeger = (T != 0).sum(axis=1)
voll = [c for c in range(K) if traeger[c] == 2]
traeger1 = [c for c in range(K) if traeger[c] == 1]
out("a_kopien_oktonionisch", len(voll))
out("a_kopien_traeger1", len(traeger1))

# Wirkung in der Algebra
perms = dict(zip(namen, k915.wirkung(n, [(nm, mats[nm]) for nm in namen], P, Q)))
out("a_bilder_keine_kopie", sum(int((p < 0).sum()) for p in perms.values()))


def raum(c):
    """orthonormale Basis (8 x 32) von O_v."""
    u = U[c] / np.linalg.norm(U[c])
    B = np.zeros((8, N))
    B[0, 0] = 1
    for i in range(1, 8):
        for a in range(4):
            B[i, 8 * a + i] = u[a]
    return B


RAUM = [raum(c) for c in range(K)]
gfl = {nm: (mats[nm][0] + math.sqrt(3) * mats[nm][1]) / 2.0 for nm in namen}
maxrest = 0.0
for nm in namen:
    for c in range(K):
        Bild = RAUM[c] @ gfl[nm].T
        Z = RAUM[perms[nm][c]]
        maxrest = max(maxrest, float(np.abs(Bild - Bild @ Z.T @ Z).max()))
pr(f"# Kontrolle g(O_v) = O_v' fuer alle 8 Basisvektoren: groesster Rest {maxrest:.1e}")
out("a_unterraum_bilder_ok", int(maxrest < 1e-12))
for nm in namen:
    pr(f"# Permutation {nm} auf den 15 Kopien: {perms[nm].tolist()}")

# Sigma_5: alle Elemente als Matrizen, mit Permutation der Kopien
elemente = {key(eins): (eins, np.arange(K))}
front = [key(eins)]
while front:
    X, px = elemente[front.pop()]
    for nm in namen:
        Y = reduziert(k915.komp(gens[nm], X))
        ky = key(Y)
        if ky not in elemente:
            elemente[ky] = (Y, perms[nm][px])
            front.append(ky)
            assert len(elemente) <= 1000
SIG = list(elemente.values())
out("a_ordnung_sigma5_matrizen", len(SIG))
out("a_ordnung_auf_kopien", len({p.tobytes() for _, p in SIG}))
assert len(SIG) == len({p.tobytes() for _, p in SIG})

# Vergleich mit den Richtungen v = a (x) b aus k325 (Definitionen per exec, ohne Ausgabe-Teil)
src325 = (FORSCH / "hilbert_shift_felder_2026_11_24/generationszahl_h138/k325_vier_kopien.py").read_text()
H = {"__name__": "k325_kopf"}
exec(src325.split('print("=== H142a ===")')[0], H)
exec(src325[src325.index("# Casimir auf V"):src325.index('print("\\n=== Kontrolle')], H)
VS = H["VS"]
zuordnung = {}
abstand = 0.0
for k in range(9):
    d = [float(np.abs(U[c] - VS[k]).max()) for c in voll]
    j = int(np.argmin(d))
    zuordnung[(k // 3, k % 3)] = voll[j]
    abstand = max(abstand, d[j])
pr(f"# |u - v_k325| (mit Vorzeichen, ohne Umorientierung): groesste Abweichung {abstand:.1e}")
out("a_richtungen_gleich_k325", int(abstand < 1e-12 and len(set(zuordnung.values())) == 9))
ORT = {c: ab for ab, c in zuordnung.items()}
for ab in sorted(zuordnung):
    c = zuordnung[ab]
    pr(f"# (a,b) = {ab}: Kopie {c}, Tupel {T[c].tolist()}, u = {np.round(U[c], 4).tolist()}")

# Handformel: Exponenten (e+, e-) = (alpha a + beta b, gamma a + delta b) mod 3
formeln = []
for al, be, ga, de in itertools.product(range(3), repeat=4):
    if all((int(T[c][0]) - 1) == (al * a + be * b) % 3 and (int(T[c][1]) - 1) == (ga * a + de * b) % 3
           for (a, b), c in zuordnung.items()):
        formeln.append((al, be, ga, de))
pr(f"# (z+, z-) = (w^(al a + be b), w^(ga a + de b)): Loesungen (al,be,ga,de) mod 3: {formeln}")
pr("# Handformel der Vorab-Notiz (w^(p+q), w^(p-q)) entspricht (1,1,1,2) mit p=a, q=b und (1,1,2,1) mit p=b, q=a")
out("a_handformel_p_gleich_a", int((1, 1, 1, 2) in formeln))
out("a_handformel_p_gleich_b", int((1, 1, 2, 1) in formeln))

# S3 x S3 getrennt
PKT = [(a, b) for a in range(3) for b in range(3)]


def auf_gitter(perm):
    """(sa, sb), falls perm (a,b) -> (sa[a], sb[b]); sonst None."""
    bild = {ab: ORT.get(int(perm[zuordnung[ab]])) for ab in PKT}
    if any(v is None for v in bild.values()):
        return None
    sa = tuple(bild[(a, 0)][0] for a in range(3))
    sb = tuple(bild[(0, b)][1] for b in range(3))
    if all(bild[(a, b)] == (sa[a], sb[b]) for a, b in PKT):
        return sa, sb
    return None


wirk = {nm: auf_gitter(perms[nm]) for nm in namen}
for nm in namen:
    pr(f"# Wirkung {nm}: a -> {wirk[nm][0]}[a], b -> {wirk[nm][1]}[b]" if wirk[nm] else f"# Wirkung {nm}: nicht getrennt")
GIT = [auf_gitter(p) for _, p in SIG]
getrennt = all(g is not None for g in GIT)
fa = {g[0] for g in GIT} if getrennt else set()
fb = {g[1] for g in GIT} if getrennt else set()
out("a_getrennt", int(getrennt))
out("a_faktor_a_ordnung", len(fa))
out("a_faktor_b_ordnung", len(fb))
out("a_paare_verschieden", len(set(GIT)) if getrennt else 0)
KRIT["a"] = (sum(verl.values()) == 0 and DATEN["a_bilder_keine_kopie"] == 0 and maxrest < 1e-12
             and DATEN["a_ordnung_auf_kopien"] == 36 and getrennt and len(fa) == 6 and len(fb) == 6
             and len(set(GIT)) == 36 and DATEN["a_richtungen_gleich_k325"] == 1)

# ====================================================================== B
pr("# --- B. Bahnen auf den 84 Tripeln (Permutationen aus der Algebra)")
TRIPEL = [frozenset(t) for t in itertools.combinations(voll, 3)]
out("b_tripel", len(TRIPEL))


def bild_menge(perm, m):
    return frozenset(int(perm[c]) for c in m)


def bahnen_mengen(gruppe, mengen):
    rest = list(mengen)
    res = []
    while rest:
        x = rest[0]
        orb = {bild_menge(p, x) for p in gruppe}
        res.append(orb)
        rest = [y for y in rest if y not in orb]
    return res


def typ(m):
    pts = [ORT[c] for c in m]
    za = sorted(len([p for p in pts if p[0] == a]) for a in range(3))
    sb = sorted(len([p for p in pts if p[1] == b]) for b in range(3))
    if za == [0, 0, 3]:
        return "Zeile"
    if sb == [0, 0, 3]:
        return "Spalte"
    if za == [1, 1, 1] and sb == [1, 1, 1]:
        return "Transversale"
    if za == [0, 1, 2] and sb == [0, 1, 2]:
        return "Ecke"
    if za == [0, 1, 2]:
        return "Paar_in_Zeile_plus_freier_Punkt"
    return "Paar_in_Spalte_plus_freier_Punkt"


GANZ = [p for _, p in SIG]
# Bahnen direkt aus den vier Erzeuger-Permutationen (Gruppe = alle 36 Elemente)
BAHNEN = bahnen_mengen(GANZ, TRIPEL)
out("b_bahnen", len(BAHNEN))
laengen = sorted(len(o) for o in BAHNEN)
out("b_laengen", " ".join(map(str, laengen)))
typen = {}
for o in BAHNEN:
    ts = {typ(m) for m in o}
    assert len(ts) == 1
    t = ts.pop()
    stab = [p for p in GANZ if bild_menge(p, next(iter(o))) == next(iter(o))]
    typen[t] = o
    out(f"b_len_{t}", len(o))
    out(f"b_stab_{t}", len(stab))
trans = sorted(typen.get("Transversale", []), key=lambda m: sorted(ORT[c] for c in m))


def tname(m):
    pts = dict(ORT[c] for c in m)
    for eps in (1, -1):
        for t in range(3):
            if all(pts[a] == (eps * a + t) % 3 for a in range(3)):
                return f"eps{'+' if eps == 1 else '-'}t{t}"


diag = []
for m in trans:
    phi = dict(ORT[c] for c in m)                     # a -> b
    stab = [p for p in GANZ if bild_menge(p, m) == m]
    gs = [auf_gitter(p) for p in stab]
    ok = (len(stab) == 6 and len({g[0] for g in gs}) == 6 and len({g[1] for g in gs}) == 6
          and all(g[1][phi[a]] == phi[g[0][a]] for g in gs for a in range(3)))
    diag.append(ok)
    pr(f"# Transversale {tname(m)}: {sorted(ORT[c] for c in m)}, Stabilisator {len(stab)}, diagonales S3: {ok}")
out("b_stabilisator_diagonal", int(all(diag) and len(diag) == 6))
T1B = bahnen_mengen(GANZ, [frozenset([c]) for c in traeger1])
out("b_traeger1_bahnen", len(T1B))
out("b_traeger1_laengen", " ".join(str(len(o)) for o in T1B))
KRIT["b"] = (laengen == [3, 3, 6, 18, 18, 36] and len(typen.get("Transversale", [])) == 6
             and DATEN.get("b_stab_Transversale") == 6 and len(typen.get("Zeile", [])) == 3
             and len(typen.get("Spalte", [])) == 3 and all(diag))

# L2: welche Linien sind eps = +/-
pr("# --- L2: Linien {(z+, z-) = (w^c, w^(eps c + t))} in (a,b)-Koordinaten")
ZEILEN = [frozenset(zuordnung[(a, b)] for b in range(3)) for a in range(3)]
SPALTEN = [frozenset(zuordnung[(a, b)] for a in range(3)) for b in range(3)]
L2NAME = {}
for eps in (1, -1):
    for t in range(3):
        m = frozenset(c for c in voll if (int(T[c][1]) - 1) == (eps * (int(T[c][0]) - 1) + t) % 3)
        lab = (f"Zeile a={ZEILEN.index(m)}" if m in ZEILEN else
               f"Spalte b={SPALTEN.index(m)}" if m in SPALTEN else "keine Linie")
        L2NAME[m] = f"eps{'+' if eps == 1 else '-'}t{t}"
        pr(f"# eps={eps:+d}, t={t}: {lab}")
LINIEN = ZEILEN + SPALTEN

# ====================================================================== C1, C2
pr("# --- C1. Untere Haelfte A4")
UG = [(X, p) for X, p in SIG if not np.any(X[0][16:, :16]) and not np.any(X[1][16:, :16])]
UGp = [p for _, p in UG]
out("c1_ordnung_stab_A4", len(UG))
pr(f"# Erzeuger in der Untergruppe: {[nm for nm in namen if any(key(gens[nm]) == key(X) for X, _ in UG)]}")
in_A4 = [c for c in range(K) if not np.any(P[c, 2:]) and not np.any(Q[c, 2:])]
out("c1_kopien_in_A4", len(in_A4))
for c in in_A4:
    pr(f"# Kopie {c} in A4: Tupel {T[c].tolist()}, Traeger {int(traeger[c])}, (a,b) = {ORT.get(c)}")
SEDK = frozenset(zuordnung[(0, b)] for b in range(3))        # k325 SED = a = f_0
out("c1_sed_kopien_in_A4", sum(c in in_A4 for c in SEDK))
out("c1_in_A4_gleich_sed", int(frozenset(in_A4) == SEDK))
out("c1_sed_ist_zeile", int(SEDK in ZEILEN))
pr(f"# Die drei Sedenion-Kopien als L2-Linie: {L2NAME[SEDK]}")
SETSTAB = [p for p in GANZ if bild_menge(p, SEDK) == SEDK]
out("c1_ordnung_stab_menge_sed", len(SETSTAB))
out("c1_stab_menge_gleich_stab_A4", int({p.tobytes() for p in SETSTAB} == {p.tobytes() for p in UGp}))


def bahnbericht(pre, gruppe):
    for nm, mengen in (("transversalen", trans), ("zeilen", ZEILEN), ("spalten", SPALTEN), ("linien", LINIEN)):
        orb = bahnen_mengen(gruppe, mengen)
        lab = tname if nm == "transversalen" else (lambda m: L2NAME[m])
        out(f"{pre}_bahnen_{nm}", len(orb))
        out(f"{pre}_laengen_{nm}", " ".join(map(str, sorted(len(o) for o in orb))))
        pr(f"#   {nm}: " + " | ".join(",".join(sorted(lab(m) for m in o)) for o in orb))


bahnbericht("c1", UGp)
if {p.tobytes() for p in SETSTAB} != {p.tobytes() for p in UGp}:
    bahnbericht("c1_menge", SETSTAB)
konj = {frozenset(bild_menge(p, SEDK)) for p in GANZ}
pr(f"# Bilder der Sedenion-Zeile unter ganz Sigma5: {len(konj)} ({sorted(L2NAME[m] for m in konj)})")
out("c1_konjugierte_der_sed_zeile", len(konj))

pr("# --- C2. Standard-Kopie als Grundpunkt")
std = int(np.where(np.all(T == 1, axis=1))[0][0])
pr(f"# Standard-Kopie {std}, (a,b) = {ORT[std]}")
STD = [p for p in GANZ if int(p[std]) == std]
out("c2_ordnung_stab_standard", len(STD))
bahnbericht("c2", STD)
durch = [m for m in trans if std in m]
out("c2_transversalen_durch_punkt", len(durch))
out("c2_bahnen_durch_punkt", len(bahnen_mengen(STD, durch)))
linien_durch = [m for m in LINIEN if std in m]
out("c2_linien_durch_punkt", len(linien_durch))
out("c2_bahnen_linien_durch_punkt", len(bahnen_mengen(STD, linien_durch)))

# ====================================================================== C3
pr("# --- C3. Groessen aus den drei Kopien (float64)")
MT = np.zeros((N, N, N))
for i in range(N):
    for j in range(N):
        MT[i, j, i ^ j] = S[i, j]


def mul(X, Y):
    """alle Produkte der Zeilen von X mit den Zeilen von Y: (len X, len Y, 32)."""
    return np.einsum("xi,yj,ijk->xyk", X, Y, MT, optimize=True)


def onb(V):
    u, s, vt = np.linalg.svd(V, full_matrices=False)
    r = int((s > 1e-9).sum())
    weg = float(s[r]) if r < len(s) else 0.0
    assert weg < 1e-10 and float(s[r - 1]) > 1e-6, (weg, s[r - 1])
    return vt[:r], float(s[r - 1]), weg


def erzeugte_algebra(V):
    B, _, _ = onb(V)
    while True:
        Pr = mul(B, B).reshape(-1, N)
        B2, _, _ = onb(np.vstack([B, Pr]))
        if len(B2) == len(B):
            return len(B)
        B = B2


def assoziator(X, Y, Z):
    XY = mul(X, Y).reshape(-1, N)
    YZ = mul(Y, Z).reshape(-1, N)
    links = mul(XY, Z).reshape(len(X), len(Y), len(Z), N)
    rechts = mul(X, YZ).reshape(len(X), len(Y), len(Z), N)
    return float(((links - rechts) ** 2).sum())


def glatt(x):
    r = round(x, 6)
    return int(r) if r == int(r) else r


def c3(m):
    cs = sorted(m, key=lambda c: ORT[c])
    R3 = [RAUM[c] for c in cs]
    dim_sum = len(onb(np.vstack(R3))[0])
    schnitte = tuple(16 - len(onb(np.vstack([R3[i], R3[j]]))[0]) for i, j in ((0, 1), (0, 2), (1, 2)))
    V = np.array([U[c] for c in cs])
    sv = np.linalg.svd(V, compute_uv=False)
    rang = int((sv > 1e-9).sum())
    rel = None
    if rang < 3:
        u_, _, _ = np.linalg.svd(V)
        k_ = u_[:, rang]
        k_ = k_ / k_[int(np.argmax(np.abs(k_) > 1e-9))]
        rel = tuple(glatt(float(v)) for v in k_)
    alg = erzeugte_algebra(np.vstack(R3))
    a1 = assoziator(*R3)
    a6 = sum(assoziator(*p) for p in itertools.permutations(R3))
    gram = tuple(glatt(float(U[cs[i]] @ U[cs[j]])) for i, j in ((0, 1), (0, 2), (1, 2)))
    return dict(dim_summe=dim_sum, schnitte=schnitte, rang=rang, relation=rel, dim_algebra=alg,
                assoz=glatt(a1), assoz6=glatt(a6), gram=gram)


C3 = {m: c3(m) for m in TRIPEL}
vertreter = [(t, sorted(o, key=lambda m: sorted(ORT[c] for c in m))[0]) for t, o in sorted(typen.items())]


def zeile3(lab, m):
    r = C3[m]
    pr(f"# {lab:34s} {sorted(ORT[c] for c in m)} dimSumme {r['dim_summe']} Schnitte {r['schnitte']} Rang {r['rang']} "
       f"Relation {r['relation']} dimAlg {r['dim_algebra']} Assoz {r['assoz']} Assoz6 {r['assoz6']} Skalarprodukte {r['gram']}")


for t, m in vertreter:
    zeile3(t, m)
    for feld in ("dim_summe", "rang", "dim_algebra", "assoz", "assoz6"):
        out(f"c3_{t}_{feld}", C3[m][feld])
    out(f"c3_{t}_schnitte", " ".join(map(str, C3[m]["schnitte"])))
for m in trans:
    zeile3("Transversale " + tname(m), m)
for m in LINIEN:
    zeile3("Linie " + L2NAME[m], m)


def inv(r):
    """von der Reihenfolge/Richtungsvorzeichen unabhaengige Groessen (Relation: Betraege)."""
    return (r["dim_summe"], r["schnitte"], r["rang"], r["dim_algebra"], r["assoz"], r["assoz6"],
            None if r["relation"] is None else tuple(sorted(abs(v) for v in r["relation"])))


konst = all(len({inv(C3[m]) for m in o}) == 1 for o in BAHNEN)
out("c3_konstant_je_bahn", int(konst))
pr("# Nachtrag nach dem ersten Lauf: 'assoz' (eine feste Reihenfolge, Kopien nach (a,b) sortiert) haengt von der Reihenfolge ab")
pr("# und ist deshalb keine Groesse des ungeordneten Tripels; ohne diesen Eintrag (assoz6 = Summe ueber alle 6 bleibt):")
out("c3_konstant_je_bahn_ohne_einzelreihenfolge",
    int(all(len({inv(C3[m])[:4] + inv(C3[m])[5:] for m in o}) == 1 for o in BAHNEN)))
for t, o in sorted(typen.items()):
    pr(f"#   {t}: assoz (eine Reihenfolge) {sorted({C3[m]['assoz'] for m in o})}, assoz6 {sorted({C3[m]['assoz6'] for m in o})}")
out("c3_werte_transversalen", len({inv(C3[m]) for m in trans}))
out("c3_werte_zeilen", len({inv(C3[m]) for m in ZEILEN}))
out("c3_werte_spalten", len({inv(C3[m]) for m in SPALTEN}))
out("c3_zeile_ungleich_spalte", int({inv(C3[m]) for m in ZEILEN} != {inv(C3[m]) for m in SPALTEN}))

# ====================================================================== C4, e
pr("# --- C4/e. Kern von (+) C_v -> C (x) A5 und Ladung (Funktionen aus k325/k326, transportierte Orientierung)")
src326 = (FORSCH / "hilbert_shift_felder_2026_11_24/generationszahl_h138/k326_fuenf_kopien.py").read_text()
exec(src326[src326.index("def stable_part"):src326.index("def R0")], H)
idx_von = {zuordnung[(a, b)]: 3 * a + b for a, b in PKT}


def brueche(werte):
    from fractions import Fraction
    res = []
    for w in werte:
        f = Fraction(float(w)).limit_denominator(24)
        res.append(str(f) if abs(float(f) - w) < 1e-5 else f"{w:.6f}")
    return " ".join(res)


def c4(m):
    idx = tuple(sorted(idx_von[c] for c in m))
    r = H["run"](idx)
    blk = lambda Ms: np.block([[Ms[a] if a == b else np.zeros((8, 8)) for b in range(3)] for a in range(3)])
    Phi = np.hstack([H["B"][k].T for k in idx])
    _, s_, vt_ = np.linalg.svd(Phi)
    Kb = vt_[int((s_ > 1e-10).sum()):]
    QV = blk([H["B"][k] @ H["Q"][k] @ H["B"][k].T for k in idx])
    Wb = H["stable_part"](Kb, QV)
    w = np.sort(np.linalg.eigvalsh(Wb.conj().T @ QV @ Wb)) if Wb.shape[1] else np.array([])
    ev = r.get("spec", ())
    return dict(dimK=int(r["dimK"]), spec=brueche(ev), leck=glatt(float(r.get("leak", 0.0))),
                dimW=int(Wb.shape[1]), specW=brueche(w),
                casimir=" ".join(str(int(v)) for v in r.get("cas", ())))


with contextlib.redirect_stdout(io.StringIO()):
    C4 = {m: c4(m) for m in TRIPEL}


def zeile4(lab, m):
    r = C4[m]
    pr(f"# {lab:34s} {sorted(ORT[c] for c in m)} dimK {r['dimK']} Spektrum [{r['spec']}] Leck {r['leck']} "
       f"stabil dimW {r['dimW']} [{r['specW']}] Casimir(Singulett,Farbe) {r['casimir']}")


for t, m in vertreter:
    zeile4(t, m)
    out(f"c4_{t}_dimK", C4[m]["dimK"])
    out(f"c4_{t}_spektrum", C4[m]["spec"])
    out(f"c4_{t}_dimW", C4[m]["dimW"])
for m in trans:
    zeile4("Transversale " + tname(m), m)
for m in LINIEN:
    zeile4("Linie " + L2NAME[m], m)


def inv4(r):
    return (r["dimK"], r["spec"], r["leck"], r["dimW"], r["specW"], r["casimir"])


out("c4_konstant_je_bahn", int(all(len({inv4(C4[m]) for m in o}) == 1 for o in BAHNEN)))
out("c4_werte_transversalen", len({inv4(C4[m]) for m in trans}))
out("c4_werte_zeilen", len({inv4(C4[m]) for m in ZEILEN}))
out("c4_werte_spalten", len({inv4(C4[m]) for m in SPALTEN}))
out("c4_zeile_ungleich_spalte", int({inv4(C4[m]) for m in ZEILEN} != {inv4(C4[m]) for m in SPALTEN}))
soll = "1/3 1/3 1/3 1/2 1/2 1/2 2/3 2/3 2/3"
out("e_kontrolle_sedenion", int(C4[SEDK]["dimK"] == 9 and C4[SEDK]["spec"] == soll))
KRIT["e"] = DATEN["e_kontrolle_sedenion"] == 1

# ====================================================================== Zusammenfassung
pr("# --- Zusammenfassung zu c")
pr(f"# L1 (6 Transversalen), Bahnen: C1 {DATEN['c1_bahnen_transversalen']}, C2 {DATEN['c2_bahnen_transversalen']}; "
   f"verschiedene Werte C3 {DATEN['c3_werte_transversalen']}, C4 {DATEN['c4_werte_transversalen']}")
pr(f"# L2 (6 Linien), Bahnen: C1 {DATEN['c1_bahnen_linien']} (Laengen {DATEN['c1_laengen_linien']}), "
   f"C2 {DATEN['c2_bahnen_linien']} (Laengen {DATEN['c2_laengen_linien']}); Zeile ungleich Spalte: "
   f"C3 {DATEN['c3_zeile_ungleich_spalte']}, C4 {DATEN['c4_zeile_ungleich_spalte']}")
l1_eins = (DATEN["c1_bahnen_transversalen"] < 1) or "1" in DATEN["c1_laengen_transversalen"].split() \
    or "1" in DATEN["c2_laengen_transversalen"].split()
l2_fix = [k for k in ("c1", "c2") if "1" in DATEN[f"{k}_laengen_linien"].split()]
pr(f"# einzelne feste Alternative: L1 {l1_eins}; L2 {l2_fix}")
pr(f"# Groesse der Wahl: C1 = eine von {len(konj)} konjugierten Zeilen/Haelften; C2 = ein Punkt von 9")

pr("# --- Urteil je Kriterium")
pr(f"Kriterium a: {'PASS' if KRIT['a'] else 'FAIL'}")
pr(f"Kriterium b: {'PASS' if KRIT['b'] else 'FAIL'}")
if l1_eins:
    pr("Kriterium c: PASS")
elif l2_fix:
    pr(f"Kriterium c: OFFEN (L1: keine Auswahl; L2: {l2_fix} laesst eine Linie fest, ob das die Wahl-Klausel "
       "erfuellt, ist Einordnung und hier nicht entschieden)")
else:
    pr("Kriterium c: FAIL")
pr("Kriterium d: nicht hier gerechnet")
pr(f"Kriterium e (Kontrolle Sedenion-Zeile): {'PASS' if KRIT['e'] else 'FAIL'}")
pr(f"# Laufzeit s: {round(time.time() - T0, 1)}")

DATEN["tripel"] = [dict(punkte=sorted(ORT[c] for c in m), typ=typ(m), c3=C3[m], c4=C4[m]) for m in TRIPEL]
DATEN["kopien"] = [dict(kopie=c, tupel=T[c].tolist(), u=U[c].tolist(), ab=ORT.get(c)) for c in range(K)]
DATEN["permutationen"] = {nm: perms[nm].tolist() for nm in namen}
DATEN["kriterien"] = {k: bool(v) for k, v in KRIT.items()}
(HIER / "k924_daten.json").write_text(json.dumps(DATEN, indent=1, ensure_ascii=False, default=int) + "\n")
