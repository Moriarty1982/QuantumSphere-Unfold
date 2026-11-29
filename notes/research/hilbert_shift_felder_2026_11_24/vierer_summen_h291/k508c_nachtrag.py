#!/usr/bin/env python3
"""k508c (H291), Nachtrag, NACHTRAEGLICH (nach dem ersten Lauf gestellt): Was ist das sichtbare Gitter K_S wirklich?
1. Regel fuer alle 127 Teilmengen: K_S = Lambda geschnitten Z^S, sobald S drei Punkte enthaelt, die nicht auf einer Geraden liegen;
   sonst nur die Geraden-Summe (oder nichts). Lambda = {m : m mod 2 im Code der Geraden, Summe m = 0 mod 3}.
2. Beispielwoerter fuer die neuen Kombinationen (Tripel nicht auf einer Geraden), mit dem echten Produkt geprueft.
3. Brannen-Belegung auf einem Tripel, das keine Gerade ist: welche Vielfachen von delta sind sichtbar?
Aufruf: python3 k508c_nachtrag.py > k508c_out.txt
"""
import itertools, math, os, io, contextlib, importlib.util
import numpy as np
hier = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("k508", os.path.join(hier, "k508_erkundung_h291.py"))
k = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(k)
LINES, LAM, hnf, contains, same_lattice, K_exakt, vec, chi, txt, P, ufield, smith = (getattr(k, n) for n in
    ("LINES", "LAM", "hnf", "contains", "same_lattice", "K_exakt", "vec", "chi", "txt", "P", "ufield", "smith"))
HL = hnf(LAM, 7)
print("k508c (H291), Nachtrag, NACHTRAEGLICH")
# Beschreibung von Lambda
code = {tuple(sum(c * v[i] for c, v in zip(cs, LAM)) % 2 for i in range(7)) for cs in itertools.product((0, 1), repeat=7)}
ok = True
for m in itertools.product(range(-2, 4), repeat=7):
    inL = contains(HL, m, 7); rule = (tuple(x % 2 for x in m) in code) and sum(m) % 3 == 0
    ok &= (inL == rule)
print(f"0. Lambda = {{m : m mod 2 im Code der Geraden ({len(code)} Woerter, Gewichte {sorted({sum(c) for c in code})}), Summe m = 0 mod 3}}:"
      f" geprueft an allen {6**7} m mit Eintraegen -2..3: {ok}")
print("1. Regel fuer alle 127 Teilmengen")
stat = {}
for n in range(1, 8):
    for S in itertools.combinations(range(1, 8), n):
        r, grad, gens = K_exakt(S)
        spann = any(a ^ b != c for a, b, c in itertools.combinations(S, 3))          # drei Punkte nicht auf einer Geraden
        # Lambda geschnitten Z^S: Erzeuger durch Aufzaehlung kleiner m
        cand = [vec(dict(zip(S, mm))) for mm in itertools.product(range(-6, 7), repeat=n)] if n <= 3 else None
        if cand is not None:
            schnitt = [m for m in cand if contains(HL, m, 7)]
        else:
            # Schnitt ueber die Regel: Basis aus 2 e_a - 2 e_b, 6 e_a, Codewoertern in S (mit passender Ladung)
            schnitt = [vec({a: 2, b: -2}) for a, b in itertools.combinations(S, 2)] + [vec({S[0]: 6})]
            for c in code:
                sup = [i + 1 for i in range(7) if c[i]]
                if sup and set(sup) <= set(S):
                    m = {a: 1 for a in sup}; q = (-len(sup)) % 3          # Ladung auf Vielfaches von 3 bringen mit 2 e_a
                    a0 = sup[0]; m[a0] += 2 * ((q * 2) % 3)             # 2*t = q mod 3 -> t = 2q mod 3
                    schnitt.append(vec(m))
            assert all(contains(HL, m, 7) for m in schnitt)
        if spann: gleich = same_lattice(list(gens), schnitt, 7)
        else:
            lin = [chi(L) for L in LINES if set(L) <= set(S)]
            gleich = same_lattice(list(gens), lin, 7) if (gens or lin) else True
        key = (n, "enthaelt drei Punkte nicht auf einer Geraden" if spann else "liegt auf einer Geraden")
        st = stat.setdefault(key, [0, 0]); st[0] += 1; st[1] += gleich
for (n, art), (tot, good) in sorted(stat.items()):
    print(f"   |S| = {n}, {art}: {tot} Teilmengen; K_S = {'Lambda geschnitten Z^S' if 'nicht' in art else 'Geraden-Summen in S'}: {good} von {tot}")
print("   (fuer |S| >= 4 ist der Schnitt ueber die Beschreibung aus 0. gebildet, fuer |S| <= 3 durch Aufzaehlung)")

print("2. Beispielwoerter, echtes Produkt")
def bfs_woerter(S, gmax):
    D = {1: {(a, vec({a: 1})): f"w{a}" for a in S}}
    for n in range(2, gmax + 1):
        new = {}
        for kk in range(1, n):
            for (t1, m1), n1 in D[kk].items():
                for (t2, m2), n2 in D[n - kk].items():
                    if t1 and t2: st = (t1 ^ t2, tuple(-(x + y) for x, y in zip(m1, m2))) if t1 != t2 else (0, tuple(y - x for x, y in zip(m1, m2)))
                    elif t1 == 0 and t2: st = (t2, tuple(y - x for x, y in zip(m1, m2)))
                    elif t1 and t2 == 0: st = (t1, tuple(x + y for x, y in zip(m1, m2)))
                    else: st = (0, tuple(x + y for x, y in zip(m1, m2)))
                    new.setdefault(st, f"({n1} {n2})")
        D[n] = new
    return D
def auswerten(wort, al):
    wort = wort.replace("(", " ( ").replace(")", " ) ").split()
    def parse(i):
        if wort[i] == "(":
            a, i = parse(i + 1); b, i = parse(i); return P(a, b), i + 1
        a = int(wort[i][1:]); return ufield(al[:, a - 1], a), i + 1
    return parse(0)[0]
rng = np.random.default_rng(1); al = rng.uniform(0, 2 * math.pi, size=(4, 7))
for S in ((1, 2, 4), (1, 2, 4, 7)):
    D = bfs_woerter(S, 6)
    erst = {}
    for n in sorted(D):
        for (t, m), w in D[n].items():
            if t == 0 and any(m):
                mm = m if next(x for x in m if x) > 0 else tuple(-x for x in m)
                erst.setdefault(mm, (n, w))
    print(f"   S = {S}: Kern-Moden bis Grad 6 (bis auf Vorzeichen) mit erstem Wort:")
    for mm, (n, w) in sorted(erst.items(), key=lambda kv: (kv[1][0], kv[0])):
        v = auswerten(w, al); z = v[:, 0] + 1j * v[:, 8]; q = z * np.exp(-1j * (al @ np.array(mm)))
        q2 = z * np.exp(+1j * (al @ np.array(mm)))
        fest = min(np.abs(q - q[0]).max(), np.abs(q2 - q2[0]).max())
        print(f"      Grad {n}: {txt(mm):28s} Ladung {sum(mm):+d}  Wort {w}   |Kern| = {abs(z[0]):.3f}, Phase folgt der Mode: Abweichung {fest:.1e}")

print("3. Brannen-Belegung theta_k = -delta + 2 pi k/3 auf einem Tripel")
N = 15; d = np.arange(N) * 2 * math.pi / N
for name, tr in (("Gerade (1,2,3)", (1, 2, 3)), ("keine Gerade (1,2,4)", (1, 2, 4))):
    B = {f"w{kk}": ufield(-d + 2 * math.pi * kk / 3, tr[kk]) for kk in range(3)}
    prev = {1: list(B.values())}; modes = {}
    for n in range(2, 7):
        lst = []
        for kk in range(1, n):
            for va in prev[kk]:
                for vb in prev[n - kk]:
                    v = P(va, vb); c = np.fft.fft(v[:, 0] + 1j * v[:, 8]) / N
                    for ix in np.flatnonzero(np.abs(c) > 1e-9):
                        mm = abs(int(ix if ix <= N // 2 else ix - N))
                        if mm: modes.setdefault(mm, n)
                    if n < 6: lst.append(v)
        prev[n] = lst
    print(f"   {name}: sichtbare Vielfache von delta (mit erstem Grad): {dict(sorted(modes.items()))}")
print(f"   Werte an den Baeumen: 3 delta = 45 Grad (Im, pi/12) und 90 Grad (Re, pi/6); 6 delta = 90 Grad (Im) und 180 Grad (Re)")
