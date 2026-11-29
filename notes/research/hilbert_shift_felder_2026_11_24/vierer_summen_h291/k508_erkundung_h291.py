#!/usr/bin/env python3
"""k508 (H291): Vierer-Summen der Phasen. Gitter der im Kern messbaren Phasen-Kombinationen (Teil A) und Mischung (Teil B).
Vorab: Vorab_H291_Vierer_Summen.md (Commit d7c2cd8).
Hinweis zur Blindheit: Beim Aufsetzen dieses Skripts (nach der Vorab-Notiz, vor dem ersten Lauf) zeigte sich auf Papier, dass A6
nicht gelten kann (Sechser-Summe 2(a1+a2+a4) fuer ein Tripel, das keine Gerade ist). Die Rechnung prueft das.
Aufruf: python3 k508_erkundung_h291.py > k508_out.txt
"""
import itertools, math, random
from collections import Counter, defaultdict
from fractions import Fraction
import numpy as np

random.seed(508); rng = np.random.default_rng(508)

# ---------------- Sedenionen (Wandprodukt wie k506/k507) ----------------
def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul(x, y, n=16):
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c, h) - mul(conj(d), b, h), mul(d, a, h) + mul(b, conj(c), h)])
E = np.eye(16)
T = np.array([[mul(E[i], E[j]) for j in range(16)] for i in range(16)])
def P(x, y):
    x = np.atleast_2d(x); y = np.atleast_2d(y)
    xT = (x @ T.reshape(16, 256)).reshape(-1, 16, 16)
    return np.einsum("gj,gjk->gk", np.broadcast_to(y, (xT.shape[0], 16)), xT)
def ufield(alpha, a):
    """u_alpha(e_a), alpha Feld von Winkeln (g,), a in 1..7 -> (g,16)."""
    alpha = np.atleast_1d(alpha); x = np.zeros((len(alpha), 16)); x[:, a] = np.cos(alpha); x[:, a + 8] = np.sin(alpha); return x

# Fano-Ebene aus dem Produkt: Geraden = {a, b, a^b}
LINES = sorted({tuple(sorted((a, b, a ^ b))) for a in range(1, 8) for b in range(1, 8) if a != b})
assert len(LINES) == 7 and all(abs(P(E[a], E[b])[0, a ^ b]) == 1 for a in range(1, 8) for b in range(1, 8) if a != b)

# ---------------- ganzzahlige Gitter ----------------
def hnf(rows, n):
    """Zeilen-Hermite-Form (Liste von Zeilen, ohne Nullzeilen)."""
    M = [list(map(int, r)) for r in rows if any(r)]
    piv = 0
    for c in range(n):
        rs = [r for r in range(piv, len(M)) if M[r][c] != 0]
        if not rs: continue
        while True:
            rs = [r for r in range(piv, len(M)) if M[r][c] != 0]
            if len(rs) == 1: break
            r0 = min(rs, key=lambda r: abs(M[r][c]))
            for r in rs:
                if r != r0:
                    q = M[r][c] // M[r0][c]; M[r] = [x - q * y for x, y in zip(M[r], M[r0])]
        r0 = rs[0]; M[piv], M[r0] = M[r0], M[piv]
        if M[piv][c] < 0: M[piv] = [-x for x in M[piv]]
        for r in range(piv):
            q = M[r][c] // M[piv][c]; M[r] = [x - q * y for x, y in zip(M[r], M[piv])]
        piv += 1
    return [r for r in M if any(r)]
def reduce_mod(v, H, n):
    v = list(map(int, v))
    for row in H:
        c = next(i for i in range(n) if row[i] != 0)
        q = v[c] // row[c]; v = [x - q * y for x, y in zip(v, row)]
    return tuple(v)
def contains(H, v, n):
    # v im Gitter? (HNF-Reduktion muss 0 geben; HNF-Pivots sind positiv, Reduktion ist exakt)
    v = list(map(int, v))
    for row in H:
        c = next(i for i in range(n) if row[i] != 0)
        if v[c] % row[c] != 0:
            if all(x == 0 for x in v[:c + 1]): continue
            return False
        q = v[c] // row[c]; v = [x - q * y for x, y in zip(v, row)]
    return not any(v)
def same_lattice(A, B, n):
    HA, HB = hnf(A, n), hnf(B, n)
    return all(contains(HB, r, n) for r in HA) and all(contains(HA, r, n) for r in HB)
def smith(rows, n):
    """Invariantenteiler (Elementarteiler) der Zeilenmatrix."""
    M = [list(map(int, r)) for r in rows]
    if not M: return []
    res = []; R, Cn = len(M), n; t = 0
    while t < min(R, Cn):
        ent = [(abs(M[i][j]), i, j) for i in range(t, R) for j in range(t, Cn) if M[i][j] != 0]
        if not ent: break
        _, i, j = min(ent); M[t], M[i] = M[i], M[t]
        for r in M: r[t], r[j] = r[j], r[t]
        done = False
        while not done:
            done = True
            for i in range(t + 1, R):
                q = M[i][t] // M[t][t]; M[i] = [x - q * y for x, y in zip(M[i], M[t])]
                if M[i][t] != 0: M[t], M[i] = M[i], M[t]; done = False
            for j in range(t + 1, Cn):
                q = M[t][j] // M[t][t]
                for r in M: r[j] -= q * r[t]
                if M[t][j] != 0:
                    for r in M: r[t], r[j] = r[j], r[t]
                    done = False
            if done:
                for i in range(t + 1, R):
                    for j in range(t + 1, Cn):
                        if M[i][j] % M[t][t] != 0:
                            M[t] = [x + y for x, y in zip(M[t], M[i])]; done = False; break
                    if not done: break
        res.append(abs(M[t][t])); t += 1
    return res
def vec(d):
    v = [0] * 7
    for a, c in d.items(): v[a - 1] = c
    return tuple(v)
def chi(L): return vec({a: 1 for a in L})
def txt(v):
    s = ""
    for a in range(7):
        c = v[a]
        if c == 0: continue
        s += (" + " if c > 0 else " - ") + ("" if abs(c) == 1 else str(abs(c))) + f"a{a+1}"
    return s.strip().lstrip("+ ").strip() or "0"

print("k508 (H291): Vierer-Summen der Phasen")
print("=" * 78)
print("TEIL A: das Gitter der messbaren Phasen")
print(f"Geraden der Fano-Ebene (aus dem Produkt, a, b, a XOR b): {LINES}")
LAM = [chi(L) for L in LINES]
# A2: Vierer = Differenz zweier Geraden durch einen gemeinsamen Punkt
vierer = {}
for L1, L2 in itertools.combinations(LINES, 2):
    c = (set(L1) & set(L2)).pop()
    d = tuple(x - y for x, y in zip(chi(L1), chi(L2)))
    Q = tuple(sorted(set(L1) ^ set(L2)))
    vierer[(Q, c)] = d
Qs = sorted({q for q, _ in vierer})
compl = all(tuple(sorted(set(range(1, 8)) - set(q))) in LINES for q in Qs)
print(f"A2  Vierer-Summen chi_L - chi_L': {len(vierer)}; Vierer-Mengen: {len(Qs)}, jede das Komplement einer Geraden: {compl};"
      f" je Menge {Counter(q for q, _ in vierer).most_common(1)[0][1]} Paarungen, eine je Punkt der Komplement-Geraden")
print(f"    Beispiel Menge {Qs[-1]}: " + "; ".join(f"Austausch von e{c}: {txt(v)}" for (q, c), v in vierer.items() if q == Qs[-1]))
print(f"A3  Ladung (Summe der Koeffizienten): Geraden {sorted({sum(v) for v in LAM})}, Vierer {sorted({sum(v) for v in vierer.values()})}")
# A5 Smith
sn = smith(LAM, 7)
print(f"A5  (blind) Z^7 / Lambda: Elementarteiler {sn}, Ordnung {math.prod(sn)}  (Erwartung 1,1,1,1,2,2,6; Ordnung 24)")
L0 = list(vierer.values())
# Sigma m = 0 hat Basis e_a - e_7; Koordinaten der Vierer darin
sn0 = smith([v[:6] for v in L0], 6)
print(f"    (Summe m = 0) / Lambda_0 (Vierer allein): Elementarteiler {sn0}, Ordnung {math.prod(sn0)}  (Erwartung (Z2)^3)")
print(f"    Vierer erzeugen genau den Teil von Lambda mit Ladung 0: {same_lattice(L0, [tuple(x - y for x, y in zip(LAM[i], LAM[0])) for i in range(1, 7)], 7)}")
A5 = sn == [1, 1, 1, 1, 2, 2, 6] and sn0 == [1, 1, 1, 2, 2, 2]
# A4: diagonale Umeichungen, die Lambda fest lassen = diagonale Automorphismen
def diag_auto(psi):
    M = np.zeros((16, 16)); M[0, 0] = M[8, 8] = 1
    for a in range(1, 8):
        c, s = math.cos(psi[a - 1]), math.sin(psi[a - 1]); M[a, a] = c; M[a + 8, a] = s; M[a, a + 8] = -s; M[a + 8, a + 8] = c
    lhs = np.einsum("ijk,lk->ijl", T, M); rhs = np.einsum("ai,bj,abk->ijk", M, M, T)
    return np.abs(lhs - rhs).max()
gauge = []
for k in range(3):
    for sg in itertools.product((0, 1), repeat=7):
        psi = [2 * math.pi * k / 3 + math.pi * s for s in sg]
        if all(abs(math.remainder(sum(psi[a - 1] for a in L), 2 * math.pi)) < 1e-9 for L in LINES): gauge.append(psi)
aut_ok = max(diag_auto(p) for p in gauge)
n_aut = 0
for _ in range(2000):
    psi = [random.choice([0, 1, 2, 3, 4, 5]) * math.pi / 3 for _ in range(7)]
    is_g = all(abs(math.remainder(sum(psi[a - 1] for a in L), 2 * math.pi)) < 1e-9 for L in LINES)
    is_a = diag_auto(psi) < 1e-9
    assert is_g == is_a; n_aut += is_a
print(f"A4  Umeichungen alpha_a -> alpha_a + psi_a mit festem Lambda (psi in Vielfachen von pi/3): {len(gauge)};"
      f" alle sind Automorphismen von S (max Abweichung {aut_ok:.1e});")
print(f"    Gegenprobe mit 2000 zufaelligen psi (Vielfache von pi/3): keine davon laesst Lambda fest, keine ist Automorphismus ({n_aut} Treffer)")

# ---------------- A6: sichtbares Gitter je Teilmenge, exakt fuer alle Grade ----------------
def K_exakt(S):
    """Sichtbares Kerngitter K_S fuer Felder w_a = u_{alpha_a}(e_a), a in S, ueber alle Grade.
    Jede erreichbare Richtung c traegt eine Nebenklasse r_c + K; K wird von r_a + r_b + r_{a^b} erzeugt."""
    r = {a: vec({a: 1}) for a in S}; grad = {a: 1 for a in S}
    changed = True
    while changed:
        changed = False
        for a, b in itertools.combinations(sorted(r), 2):
            c = a ^ b
            if c not in r or grad[a] + grad[b] < grad[c]:
                r[c] = tuple(-(x + y) for x, y in zip(r[a], r[b])); grad[c] = grad[a] + grad[b]; changed = True
    gens = {}
    for a, b in itertools.combinations(sorted(r), 2):
        c = a ^ b
        g = tuple(x + y + z for x, y, z in zip(r[a], r[b], r[c]))
        if any(g): gens[g] = min(gens.get(g, 99), grad[a] + grad[b] + grad[c])
    return r, grad, gens
def Lam_S(S):
    g = [chi(L) for L in LINES if set(L) <= set(S)]
    g += [v for (q, c), v in vierer.items() if set(q) <= set(S)]
    return g
def bfs(S, gmax):
    """Aufzaehlung nach genauem Grad: Zustaende (typ, m), typ 0 = Kern, 1..7 = Richtung. Liefert Kern-Moden je Grad."""
    D = {1: {(a, vec({a: 1})) for a in S}}
    for n in range(2, gmax + 1):
        new = set()
        for k in range(1, n):
            for (t1, m1) in D[k]:
                for (t2, m2) in D[n - k]:
                    if t1 and t2:
                        if t1 != t2: new.add((t1 ^ t2, tuple(-(x + y) for x, y in zip(m1, m2))))
                        else: new.add((0, tuple(y - x for x, y in zip(m1, m2))))
                    elif t1 == 0 and t2: new.add((t2, tuple(y - x for x, y in zip(m1, m2))))
                    elif t1 and t2 == 0: new.add((t1, tuple(x + y for x, y in zip(m1, m2))))
                    else: new.add((0, tuple(x + y for x, y in zip(m1, m2))))
        D[n] = new
    return D
VERTRETER = [("1 Feld", (1,), 8), ("2 Felder", (1, 2), 8), ("3 auf einer Geraden", (1, 2, 3), 8), ("3 nicht auf einer Geraden", (1, 2, 4), 8),
             ("4 = Komplement einer Geraden", (1, 2, 4, 7), 7), ("4 mit einer Geraden", (1, 2, 3, 4), 7), ("5 Felder", (1, 2, 3, 4, 5), 6),
             ("6 Felder", (1, 2, 3, 4, 5, 6), 5), ("7 Felder", (1, 2, 3, 4, 5, 6, 7), 5)]
print()
print("A6  (blind laut Vorab; vor dem Lauf auf Papier als falsch erkannt) Sichtbares Gitter K_S je Teilmenge S")
print("    K_S exakt ueber alle Grade (Nebenklassen-Rechnung), Vergleich mit der Vermutung Lambda_S (Geraden und Vierer in S)")
A6 = True; KS = {}
for name, S, gmax in VERTRETER:
    r, grad, gens = K_exakt(S)
    H = hnf(list(gens), 7); KS[S] = H
    LS = Lam_S(S)
    eq = same_lattice(list(gens), LS, 7) if (gens or LS) else True
    A6 &= eq
    D = bfs(S, gmax)
    seen = [m for n in D for (t, m) in D[n] if t == 0 and any(m)]
    inK = all(contains(H, m, 7) for m in seen)
    # Grad, ab dem die aufgezaehlten Moden K_S erzeugen
    sat = None
    for n in range(2, gmax + 1):
        sofar = [m for k in range(2, n + 1) for (t, m) in D[k] if t == 0 and any(m)]
        if sofar and same_lattice(sofar, H, 7): sat = n; break
        if not H and not sofar: sat = 0
    rank = len(H)
    el = smith([[row[a - 1] for a in S] for row in H], len(S)) if H else []
    ch = sorted({abs(sum(row)) for row in H})
    gcdch = math.gcd(*[sum(row) for row in H]) if H else 0
    print(f"  {name}, S = {S}: Rang {rank}; Basis (Hermite): {[txt(row) for row in H] if H else 'leer'}")
    print(f"      Elementarteiler von Z^S / K_S (freier Teil Rang {len(S) - rank}): {el}; ggT der Ladungen: {gcdch}"
          f" -> sieht vom Kopien-Kreis {'nichts' if gcdch == 0 else 'Z_' + str(gcdch)}")
    print(f"      gleich Lambda_S (Geraden und Vierer in S): {eq};  Aufzaehlung bis Grad {gmax}: alle {len(set(seen))} Kern-Moden in K_S: {inK};"
          f" erzeugt K_S ab Grad {sat}")
    if not eq:
        extra = [g for g in gens if not contains(hnf(LS, 7), g, 7)] if LS else list(gens)
        ex = min(extra, key=lambda g: (gens[g], sum(map(abs, g))))
        print(f"      NICHT in Lambda_S, Beispiel: {txt(ex)} (Ladung {sum(ex)}, erscheint bei Grad {gens[ex]})")
print(f"A6 gilt fuer alle Vertreter: {A6}")

# A7: echtes Produkt gegen das Monom
def zufallswort(S, grad):
    if grad == 1:
        a = random.choice(S); return ("f", a)
    k = random.randint(1, grad - 1); return ("p", zufallswort(S, k), zufallswort(S, grad - k))
def monom(w):
    if w[0] == "f": return (w[1], vec({w[1]: 1}))
    (t1, m1), (t2, m2) = monom(w[1]), monom(w[2])
    if t1 is None or t2 is None: return (None, None)
    if t1 and t2:
        return (t1 ^ t2, tuple(-(x + y) for x, y in zip(m1, m2))) if t1 != t2 else (0, tuple(y - x for x, y in zip(m1, m2)))
    if t1 == 0 and t2: return (t2, tuple(y - x for x, y in zip(m1, m2)))
    if t1 and t2 == 0: return (t1, tuple(x + y for x, y in zip(m1, m2)))
    return (0, tuple(x + y for x, y in zip(m1, m2)))
def wert(w, al):
    if w[0] == "f": return ufield(al[:, w[1] - 1], w[1])
    return P(wert(w[1], al), wert(w[2], al))
maxerr = 0.0; nkern = 0
al = rng.uniform(0, 2 * math.pi, size=(3, 7))
for _ in range(2000):
    w = zufallswort((1, 2, 3, 4, 5, 6, 7), random.randint(2, 8))
    t, m = monom(w); v = wert(w, al)
    ph = al @ np.array(m)
    zc = v[:, 0] + 1j * v[:, 8] if t == 0 else v[:, t] + 1j * v[:, t + 8]
    rest = v.copy()
    if t == 0: rest[:, [0, 8]] = 0
    else: rest[:, [t, t + 8]] = 0
    q = zc * np.exp(-1j * ph)                      # muss eine feste Zahl +-1 sein
    maxerr = max(maxerr, np.abs(rest).max(), np.abs(q - q[0]).max(), abs(abs(q[0]) - 1), abs(q[0].imag)); nkern += (t == 0)
print(f"A7  2000 zufaellige Woerter (Grad 2 bis 8, sieben Felder), echtes Produkt gegen +- e^(i m.alpha) am vorhergesagten Ort:"
      f" max Abweichung {maxerr:.1e} ({nkern} Woerter enden im Kern)")
K1 = A5 and A6 and maxerr < 1e-9
print(f"K1 (A1 bis A7): {K1}")

# ---------------- Teil B ----------------
print()
print("=" * 78)
print("TEIL B: die Mischung")
X = 0.0395773; dI0, dR0 = math.pi / 12, math.pi / 6
def sektorfelder(perm, line, delta):
    """Generation k auf Richtung line[perm[k]] mit Phase -delta + 2 pi k/3; delta Feld (g,)."""
    return {k: ufield(-delta + 2 * math.pi * k / 3, line[perm[k]]) for k in range(3)}
def kernmoden(felder_von, grad, N):
    g = np.stack(np.meshgrid(np.arange(N) * 2 * math.pi / N, np.arange(N) * 2 * math.pi / N, indexing="ij"), -1).reshape(-1, 2)
    B = felder_von(g[:, 0], g[:, 1])
    moden = Counter(); prev = {1: list(B.items())}
    for n in range(2, grad + 1):
        lst = []
        for k in range(1, n):
            for na, va in prev[k]:
                for nb, vb in prev[n - k]:
                    v = P(va, vb)
                    kern = (v[:, 0] + 1j * v[:, 8]).reshape(N, N)
                    c = np.fft.fft2(kern) / kern.size
                    for ix in np.argwhere(np.abs(c) > 1e-9):
                        mm = tuple(int(i if i <= N // 2 else i - N) for i in ix)
                        if any(mm):
                            if next(x for x in mm if x) < 0: mm = tuple(-x for x in mm)
                            moden[mm] += 1
                    if n < grad: lst.append((na + nb, v))
        prev[n] = lst
    return moden
def werte_am_register(felder_von, grad):
    """arg des Kernanteils aller Woerter am Registerpunkt und bei verschobenem phi; Einteilung nach Abhaengigkeit von phi."""
    ph = np.array([X, X + 0.01])
    B = felder_von(dI0 - ph, dR0 - ph)
    klass = Counter(); prev = {1: list(B.items())}
    for n in range(2, grad + 1):
        lst = []
        for k in range(1, n):
            for na, va in prev[k]:
                for nb, vb in prev[n - k]:
                    v = P(va, vb); z = v[:, 0] + 1j * v[:, 8]
                    if abs(z[0]) > 1e-9:
                        a0, a1 = np.angle(z[0]), np.angle(z[1])
                        j = round(math.remainder(a1 - a0, 2 * math.pi) / 0.01)          # Koeffizient von phi
                        tree = a0 - j * X
                        r12 = math.remainder(tree, math.pi / 12)
                        klass[(j, abs(r12) < 1e-7)] += 1
                    if n < grad: lst.append((na + nb, v))
        prev[n] = lst
    return klass

L1, L2 = (1, 2, 3), (1, 4, 5)
print("B1  ein Sektor auf einer Geraden, Generation k mit Phase -delta + 2 pi k/3 (Grad bis 6):")
m1 = kernmoden(lambda a, b: {f"I{k}": f for k, f in sektorfelder((0, 1, 2), L1, a).items()}, 6, 13)
print(f"    Moden in delta: {sorted({m[0] for m in m1})}  (nur Vielfache von 3: {all(m[0] % 3 == 0 and m[1] == 0 for m in m1)})")
print("B4  (blind) zwei Sektoren; Moden (m_Im, m_Re) des Kernanteils in (delta_Im, delta_Re)")
B4ok = True; B5ok = True
lagen = [("dieselbe Gerade", L1, L1, 3), ("zwei Geraden mit gemeinsamem Punkt e1", L1, L2, 4)]
for name, la, lb, grad in lagen:
    allm = Counter(); kl = Counter(); nl = 0
    perlage = set()
    for pa in itertools.permutations(range(3)):
        for pb in itertools.permutations(range(3)):
            if pa != (0, 1, 2) and la == lb: continue        # bei gleicher Geraden genuegt eine feste Ordnung des ersten Sektors
            def fv(a, b, pa=pa, pb=pb):
                d = {f"I{k}": f for k, f in sektorfelder(pa, la, a).items()}
                d.update({f"R{k}": f for k, f in sektorfelder(pb, lb, b).items()}); return d
            mo = kernmoden(fv, grad, 2 * grad + 1); allm.update(mo.keys()); perlage.add(tuple(sorted(mo)))
            kl.update(werte_am_register(fv, grad)); nl += 1
    ch = sorted({m[0] + m[1] for m in allm})
    ok = all(c % 3 == 0 for c in ch)
    B4ok &= ok
    print(f"  {name} ({nl} Zuordnungen, Grad bis {grad}): Moden {sorted(allm)}")
    print(f"      Ladungen m_Im + m_Re: {ch} -> nur 0 oder Vielfache von 3: {ok}; verschiedene Modenmengen ueber die Zuordnungen: {len(perlage)}")
    neutral = {k: v for k, v in kl.items() if k[0] == 0}; gel = {k: v for k, v in kl.items() if k[0] != 0}
    bad = [k for k in kl if not k[1]]
    B5ok &= not bad
    print(f"  B5  am Registerpunkt: Woerter mit Kernanteil, nach Koeffizient j von phi in arg(Kern) = Baumzahl + j phi:"
          f" {dict(sorted(Counter({k[0]: 0 for k in kl}).items()))!s:.0s}" + str({j: sum(v for (jj, t), v in kl.items() if jj == j) for j in sorted({k[0] for k in kl})}))
    print(f"      Baumzahl ist immer ein Vielfaches von pi/12: {not bad}")
print(f"K2 (B4: nur Ladung 0 oder Vielfache von 3): {B4ok}")
print(f"K3 (ein Vierer-Wert, der kein Vielfaches von pi/12 ist, oder eine Bedingung an phi): {not B5ok}")
print()
# B3: gemeinsamer Versatz = eine gemeinsame Phase von C^7
def glob(phi, x):
    y = x.copy(); c, s = math.cos(phi), math.sin(phi)
    y[:, 1:8] = c * x[:, 1:8] + s * x[:, 9:16]; y[:, 9:16] = -s * x[:, 1:8] + c * x[:, 9:16]; return y      # w -> e^{-i phi} w
err = 0.0
for k in range(3):
    for a, d0 in ((1, dI0), (2, dR0)):
        tree = ufield(np.array([-d0 + 2 * math.pi * k / 3]), a); off = ufield(np.array([-(d0 - X) + 2 * math.pi * k / 3]), a)
        err = max(err, np.abs(glob(-X, tree) - off).max())
print(f"B3  gemeinsamer Versatz = eine Phase e^(i phi) auf ganz C^7 (Kern fest), angewandt auf die Baumfelder beider Sektoren: Abweichung {err:.1e}")
print(f"    diese Phase ist kein Automorphismus; ihr Leck (H238) ist 42 sin^2(3 phi) = {42 * math.sin(3 * X) ** 2:.4f}")
print(f"    Tripel-Summen am Registerpunkt: 3 delta_Im = pi/4 - 3 phi = {math.degrees(3 * (dI0 - X)):.3f} Grad, 3 delta_Re = pi/2 - 3 phi = {math.degrees(3 * (dR0 - X)):.3f} Grad;"
      f" Vierer zwischen den Sektoren: 3 (delta_Re - delta_Im) = {math.degrees(3 * (dR0 - dI0)):.1f} Grad, ohne phi")
print()
urteil = "traegt" if (K1 and B4ok and not B5ok) else ("traegt teilweise" if (K1 and B4ok) else "widerlegt")
print(f"URTEIL nach Vorab-Notiz: K1={K1} (A5={A5}, A6={A6}), K2={B4ok}, K3={not B5ok} -> {urteil}")
