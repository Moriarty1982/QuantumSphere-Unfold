"""k505 (Test H288): Woher kommt die Eingabe 1/2 der Wandtiefe (artanh 1/2 = ln3/2)?
Vorab: Vorab_H288_Eingabe_Halb.md (Commit 6d49b0d). Wandprodukt wie k452/k504: (a,b)(c,d) = (ac + g*conj(d) b, d a + b conj(c)),
Vorzeichenfolge innen zuerst. Aufruf aus diesem Ordner: python3 k505_test_h288.py > k505_out.txt
"""
import itertools
from fractions import Fraction
import numpy as np
import mpmath as mp
from scipy.linalg import expm, null_space

np.set_printoptions(linewidth=200, suppress=True)
TOL = 1e-9
P0 = np.log(3) / 2
FENSTER = (0.549074, 0.549784)


def conj(x):
    y = -x.copy(); y[0] = x[0]
    return y


def mul(x, y, gs):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    g = gs[-1]; inner = gs[:-1]
    return np.concatenate([mul(a, c, inner) + g * mul(conj(d), b, inner), mul(d, a, inner) + mul(b, conj(c), inner)])


def LR(gs):
    dim = 2 ** len(gs)
    E = np.eye(dim)
    T = np.zeros((dim, dim, dim))
    for i in range(dim):
        for j in range(dim):
            T[i, j] = mul(E[i], E[j], gs)
    L = [np.einsum("i,ijk->kj", E[a], T) for a in range(dim)]
    R = [np.einsum("i,jik->kj", E[a], T) for a in range(dim)]
    return L, R


def comm(A, B):
    return A @ B - B @ A


def spektrum(M):
    ev = np.linalg.eigvals(M)
    out = {}
    for z in ev:
        key = (round(z.real, 6) + 0.0, round(abs(z.imag), 6))
        out[key] = out.get(key, 0) + 1
    return sorted(out.items())


def fmt_spek(sp):
    return ", ".join(f"{re:+.4f}{'' if im == 0 else f'±{im:.4f}i'} (x{m})" for (re, im), m in sp)


print("=" * 118)
print("H288 (k505)  Herkunft der Eingabe 1/2: Spin-Lift G = -L(e8)(1/2 + J), Turm, Zaehlregeln, Trefferdichte")
print("=" * 118)

# ------------------------------------------------------------------ Teil A
print("\nTeil A (nicht blind): Identitaeten in den Sedenionen (alle Waende g = -1)")
L, R = LR([-1, -1, -1, -1])
I16 = np.eye(16)
L8, R8 = L[8], R[8]
J = np.linalg.inv(L8) @ R8
G = -0.5 * L8 - R8
g = 0.5 * I16 + J
res = {
    "J^2 - 1": np.abs(J @ J - I16).max(),
    "[J, L(e8)]": np.abs(comm(J, L8)).max(),
    "G + L(e8)(1/2 + J)": np.abs(G + L8 @ g).max(),
    "J + G^2 + 5/4": np.abs(J + G @ G + 1.25 * I16).max(),
    "g - (sqrt3/2) J exp(p0 J)": np.abs(g - (np.sqrt(3) / 2) * J @ expm(P0 * J)).max(),
    "J g - (sqrt3/2) exp(p0 J)": np.abs(J @ g - (np.sqrt(3) / 2) * expm(P0 * J)).max(),
    "g^2 - (5/4 + J)": np.abs(g @ g - 1.25 * I16 - J).max(),
}
for k, v in res.items():
    print(f"  Rest {k:28s} = {v:.2e}")
C = 0.5 * (I16 + J)
print(f"  Rang C = (1+J)/2: {np.linalg.matrix_rank(C)}, Rang 1-C: {np.linalg.matrix_rank(I16 - C)};  C traegt span(1, e8): "
      f"{np.abs(C @ I16[0] - I16[0]).max() < TOL and np.abs(C @ I16[8] - I16[8]).max() < TOL}")
print(f"  g auf C: {np.unique(np.round(np.linalg.eigvals(g @ C).real, 9))}   g auf 1-C: {np.unique(np.round(np.linalg.eigvals(g @ (I16 - C)).real, 9))}")
print("  => Portgewichte von g: 3/2 (Kern, J = +1) und -1/2 (Richtungen, J = -1); Betragsverhaeltnis 3 : 1 = e^(2 p0)")
print(f"  1-Anteil : J-Anteil von g = 1/2 = tanh(p0): {np.tanh(P0):.15f};  Norm von g in (1,J): 1/4 - 1 = -3/4, Betrag sqrt(3)/2 = {np.sqrt(3)/2:.12f}")
print(f"  Spektrum G: {fmt_spek(spektrum(G))}")
print("  Hinweis zur Vorab-Notiz: 'psi(s) = exp(sJ) 1' ist in der Algebra R[J] gemeint (1 = Einheit der Ebene (1,J)), nicht als Vektor 1 in S;")
print(f"  als Vektor liegt 1 im Kern (J 1 = 1: Rest {np.abs(J @ I16[0] - I16[0]).max():.1e}), dort ist exp(sJ) nur der Faktor e^s.")
print("  Kontrollen aus dem Bestand:")
b = 0.3
for _ in range(8):
    b = 2 * b * b - 2 * b + 1
print(f"   k395 Schleife L3 b' = 2b^2 - 2b + 1 aus b = 0,3 nach 8 Runden: b = {b:.12f}; dort x = (1-b)/(1+b) = {(1-b)/(1+b):.12f}, alpha = arctan sqrt(x) = {np.degrees(np.arctan(np.sqrt((1-b)/(1+b)))):.6f} Grad")
print(f"   Winkel: gd(p0) = arcsin(tanh p0) = {np.degrees(np.arcsin(np.tanh(P0))):.9f} Grad (pi/6); tan(pi/12) - tanh(p0/2) = {np.tan(np.pi/12) - np.tanh(P0/2):.2e}")
print(f"   cosh 2p0 = {np.cosh(2*P0):.12f} (5/3), sinh 2p0 = {np.sinh(2*P0):.12f} (4/3), sech p0 = {1/np.cosh(P0):.12f} (sqrt3/2), e^(-p0) = {np.exp(-P0):.12f} (1/sqrt3)")

# ------------------------------------------------------------------ Teil B
print("\nTeil B (blind): Spin-Lift im Turm.  Gesucht G mit [G, L(e_i)] = L(e_i'), [G, L(e)] = 0  (e aeussere Einheit, e_i' = (0, e_i))")
print("  Spalten: Muster (innen zuerst) | e^2 | Rest allgemein | dim Kommutant | (a, b) in span{L(e), R(e)} | Rest | zweite Ordnung [G,L(e_i')] = s L(e_i) | Spektrum von G_ab")


def teil_b(gs):
    dim = 2 ** len(gs); h = dim // 2
    L, R = LR(gs)
    I = np.eye(dim)
    gens = [L[i] for i in range(1, h)] + [L[h]]
    dg = [L[h + i] for i in range(1, h)] + [np.zeros((dim, dim))]
    # allgemeine Loesung
    M = np.vstack([np.kron(a.T, I) - np.kron(I, a) for a in gens])
    rhs = np.concatenate([d.flatten(order="F") for d in dg])
    x, *_ = np.linalg.lstsq(M, rhs, rcond=None)
    rest_allg = np.abs(M @ x - rhs).max()
    sv = np.linalg.svd(M, compute_uv=False)
    dim_komm = int((sv < 1e-8 * sv.max()).sum()) + max(0, dim * dim - len(sv))
    # Ansatz a L(e) + b R(e)
    A = np.stack([np.concatenate([comm(L[h], a).flatten() for a in gens]), np.concatenate([comm(R[h], a).flatten() for a in gens])], axis=1)
    bb = np.concatenate([d.flatten() for d in dg])
    ab, *_ = np.linalg.lstsq(A, bb, rcond=None)
    rest_ab = np.abs(A @ ab - bb).max()
    rk = np.linalg.matrix_rank(A, tol=1e-9)
    Gab = ab[0] * L[h] + ab[1] * R[h]
    # zweite Ordnung
    sig = []
    for i in range(1, h):
        c2 = comm(Gab, L[h + i])
        num = np.vdot(L[i], c2) / np.vdot(L[i], L[i])
        sig.append((round(float(num), 6), np.abs(c2 - num * L[i]).max()))
    sset = sorted(set(s for s, _ in sig)); srest = max(r for _, r in sig)
    e2 = mul(I[h], I[h], gs)[0]
    return dict(dim=dim, e2=e2, rest_allg=rest_allg, dim_komm=dim_komm, ab=ab, rk=rk, rest_ab=rest_ab, sset=sset, srest=srest, spek=spektrum(Gab), Gab=Gab, L=L, R=R)


zaehl = {"gesamt": 0, "halb_eins": 0, "nichtassoz": 0, "nichtassoz_halb_eins": 0}
ausnahmen = []
for n in (2, 3, 4):
    print(f"\n  --- {n} Waende, Dimension {2**n} ---")
    for gs in itertools.product([-1, 1], repeat=n):
        r = teil_b(list(gs))
        a, bq = r["ab"]
        ok = r["rk"] == 2 and r["rest_ab"] < 1e-9 and abs(abs(a) - 0.5) < 1e-9 and abs(abs(bq) - 1) < 1e-9
        zaehl["gesamt"] += 1; zaehl["halb_eins"] += ok
        if n >= 3:
            zaehl["nichtassoz"] += 1; zaehl["nichtassoz_halb_eins"] += ok
            if not ok:
                ausnahmen.append((gs, a, bq, r["rk"], r["rest_ab"]))
        mus = "(" + ",".join("+" if s > 0 else "-" for s in gs) + ")"
        print(f"  {mus:11s} | {r['e2']:+.0f} | {r['rest_allg']:.1e} | {r['dim_komm']:4d} | a = {a:+.4f}, b = {bq:+.4f} (Rang {r['rk']}) | {r['rest_ab']:.1e} | s = {r['sset']} (Rest {r['srest']:.1e}) | {fmt_spek(r['spek'])}")
print("\n  --- 5 Waende, Dimension 32 (innere Vorzeichen alle - bzw. alle +, aeusseres +/-) ---")
for gs in ([-1] * 4 + [-1], [-1] * 4 + [1], [1] * 4 + [-1], [1] * 4 + [1]):
    r = teil_b(gs)
    a, bq = r["ab"]
    ok = r["rk"] == 2 and r["rest_ab"] < 1e-9 and abs(abs(a) - 0.5) < 1e-9 and abs(abs(bq) - 1) < 1e-9
    zaehl["gesamt"] += 1; zaehl["halb_eins"] += ok; zaehl["nichtassoz"] += 1; zaehl["nichtassoz_halb_eins"] += ok
    if not ok:
        ausnahmen.append((tuple(gs), a, bq, r["rk"], r["rest_ab"]))
    mus = "(" + ",".join("+" if s > 0 else "-" for s in gs) + ")"
    print(f"  {mus:11s} | {r['e2']:+.0f} | {r['rest_allg']:.1e} | {r['dim_komm']:4d} | a = {a:+.4f}, b = {bq:+.4f} (Rang {r['rk']}) | {r['rest_ab']:.1e} | s = {r['sset']} (Rest {r['srest']:.1e}) | {fmt_spek(r['spek'])}")
print(f"\n  Auszaehlung: Muster gesamt {zaehl['gesamt']}, davon eindeutig |a| = 1/2, |b| = 1: {zaehl['halb_eins']};"
      f" nicht assoziativ (>= 3 Waende) {zaehl['nichtassoz']}, davon {zaehl['nichtassoz_halb_eins']}")
print(f"  Ausnahmen (>= 3 Waende): {ausnahmen if ausnahmen else 'keine'}")

# Verflechtung der ganzen Familie und Spiegelwand im Detail
print("\n  Verflechtung der ganzen Familie durch exp(tG) (t = 0,37) und Ebene (1, J) je Muster mit 3 Waenden:")
for gs in itertools.product([-1, 1], repeat=3):
    r = teil_b(list(gs)); L, R = r["L"], r["R"]; dim = 8; h = 4; t = 0.37
    S = expm(t * r["Gab"]); Si = np.linalg.inv(S)
    e2 = r["e2"]; s2 = r["sset"]
    worst = 0.0
    for i in range(1, h):
        sg = r["sset"][0] if len(r["sset"]) == 1 else None
        c2 = comm(r["Gab"], L[h + i]); num = float(np.vdot(L[i], c2) / np.vdot(L[i], L[i]))
        if num < 0:
            fam = np.cos(t) * L[i] + np.sin(t) * L[h + i]
        else:
            fam = np.cosh(t) * L[i] + np.sinh(t) * L[h + i]
        worst = max(worst, np.abs(S @ L[i] @ Si - fam).max())
    Jm = np.linalg.inv(L[h]) @ R[h]
    a, bq = r["ab"]
    gg = a * np.eye(dim) + bq * Jm
    j2 = np.abs(Jm @ Jm - np.eye(dim)).max()
    rkC = np.linalg.matrix_rank(0.5 * (np.eye(dim) + Jm))
    mus = "(" + ",".join("+" if s > 0 else "-" for s in gs) + ")"
    print(f"  {mus} e^2 = {e2:+.0f}: Rest Familie {worst:.1e}; J^2 - 1 = {j2:.1e}; Rang (1+J)/2 = {rkC}; G = L(e)(a + bJ), a/b = {a/bq:+.4f}; Eigenwerte von a + bJ: {np.unique(np.round(np.linalg.eigvals(gg).real, 6))}")

# ------------------------------------------------------------------ Teil C
print("\nTeil C (blind): Zaehlgleichung  sum_k w 2^(-gamma a_k) = 1  fuer feste Flaechenlisten")
mp.mp.dps = 30


def loese(f, start=1.5):
    try:
        return mp.findroot(f, start)
    except Exception:
        for s0 in (0.6, 1.0, 2.0, 3.0, 0.3):
            try:
                return mp.findroot(f, s0)
            except Exception:
                pass
    return None


faelle = [
    ("Casimir sqrt(k(k+2)/3), k>=1", lambda gm, w: mp.nsum(lambda k: w * 2 ** (-gm * mp.sqrt(k * (k + 2) / 3)), [1, mp.inf]) - 1),
    ("glatt (k+1)/2, k>=1 (Flaeche j+1/2)", lambda gm, w: mp.nsum(lambda k: w * 2 ** (-gm * (k + 1) / 2), [1, mp.inf]) - 1),
    ("linear k, k>=1", lambda gm, w: mp.nsum(lambda k: w * 2 ** (-gm * k), [1, mp.inf]) - 1),
    ("Dirac-Kreis 2n+1, n>=0", lambda gm, w: mp.nsum(lambda k: w * 2 ** (-gm * (2 * k + 1)), [0, mp.inf]) - 1),
    ("G-Ladungen {1 (x7), 3 (x1)}", lambda gm, w: w * (7 * 2 ** (-gm) + 2 ** (-3 * gm)) - 1),
    ("G-Ladungen {1, 3} einfach", lambda gm, w: w * (2 ** (-gm) + 2 ** (-3 * gm)) - 1),
]
for dq in (Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(1, 1)):
    dd = mp.mpf(dq.numerator) / dq.denominator
    faelle.append((f"aequidistant 1+(k-1)*{dq}", (lambda dd: lambda gm, w: mp.nsum(lambda k: w * 2 ** (-gm * (1 + (k - 1) * dd)), [1, mp.inf]) - 1)(dd)))
treffer_c = []
print(f"  {'Flaechen':36s} {'w':>2s} {'gamma':>14s} {'b = 1/gamma':>14s} {'x':>10s} {'beta=sqrt x':>12s} {'artanh b':>12s} {'im Fenster':>10s}")
for name, f in faelle:
    for w in (1, 2):
        gm = loese(lambda z: f(z, w))
        if gm is None or gm <= 0:
            print(f"  {name:36s} {w:2d}   keine Loesung"); continue
        bq = 1 / gm
        x = (gm - 1) / (gm + 1)
        beta = mp.sqrt(x) if x >= 0 else mp.nan
        at = mp.atanh(bq) if abs(bq) < 1 else mp.nan
        imf = (not mp.isnan(at)) and FENSTER[0] <= at <= FENSTER[1]
        if abs(bq - mp.mpf(1) / 2) < mp.mpf("1e-12"):
            treffer_c.append((name, w))
        print(f"  {name:36s} {w:2d} {mp.nstr(gm, 10):>14s} {mp.nstr(bq, 10):>14s} {mp.nstr(x, 7):>10s} {mp.nstr(beta, 8):>12s} {mp.nstr(at, 8):>12s} {'ja' if imf else 'nein':>10s}")
print(f"  b = 1/2 exakt bei: {treffer_c}")

# ------------------------------------------------------------------ Teil D
print("\nTeil D (blind in der Auszaehlung): Trefferdichte fuer 1/2, 1/3, 3 aus Verhaeltnissen des Bestands")
quellen = [("Gewicht 2 je Spin", 2.0), ("Raenge 14 : 2", 7.0), ("Vielfachheiten 7 : 1", 7.0), ("drei Kopien", 3.0), ("G^2-Eigenwerte 9/4 : 1/4", 9.0),
           ("J = -G^2 - 5/4", 1.25), ("Leck 42", 42.0), ("Leck 168", 168.0), ("Holonomie-Ordnung 2", 2.0), ("Ordnung 3", 3.0), ("Ordnung 6", 6.0), ("Casimir 3/4", 0.75)]
abb = [("r", lambda r: r), ("1/r", lambda r: 1 / r), ("sqrt r", np.sqrt), ("1/sqrt r", lambda r: 1 / np.sqrt(r)), ("(r-1)/(r+1)", lambda r: (r - 1) / (r + 1)), ("(1-r)/(1+r)", lambda r: (1 - r) / (1 + r))]
ziele = [0.5, 1 / 3, 3.0]
nq = 0; paare = 0
for name, r in quellen:
    hits = [an for an, f in abb if any(abs(f(r) - z) < 1e-12 for z in ziele)]
    paare += len(hits); nq += bool(hits)
    print(f"  {name:28s} r = {r:8.4f}: {hits if hits else '-'}")
print(f"  Quellen mit mindestens einem Treffer: {nq} von {len(quellen)}; Treffer-Paare: {paare} von {len(quellen) * len(abb)}")

# ------------------------------------------------------------------ Pruefgroessen
print("\nPruefgroessen")
k1 = max(res.values()) < 1e-12
print(f"  K1 (Quelle, Operator-Identitaeten Rest < 1e-12): {'erfuellt' if k1 else 'nicht erfuellt'} (groesster Rest {max(res.values()):.1e})")
k2 = zaehl["nichtassoz"] == zaehl["nichtassoz_halb_eins"]
print(f"  K2 (Robustheit, alle nicht assoziativen Muster eindeutig 1/2 : 1): {'erfuellt' if k2 else 'nicht erfuellt'} ({zaehl['nichtassoz_halb_eins']} von {zaehl['nichtassoz']})")
gl = loese(lambda z: faelle[0][1](z, 2), 1.86)
print(f"  K3 (Anbindung an M): Zaehlpostulat (Casimir, w = 2) gibt 1/gamma_L = {mp.nstr(1/gl, 10)}, nicht 1/2; Abstand {mp.nstr(1/gl - mp.mpf(1)/2, 6)};")
print(f"      Fenster der Spiegel-Lesart [0.499826; 0.500358] (H276) enthaelt 1/2 nur fuer die glatte Flaeche. Bewertung in der Ergebnis-Notiz (Teil E).")
