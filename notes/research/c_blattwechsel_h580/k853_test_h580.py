# k853 · Test H580: Zeitumkehr C auf der Wand - Blattwechsel (Monodromie) oder Umkehr des Drehsinns?
# Aufruf: python k853_test_h580.py > k853_out.txt     (numpy; exakte Teile in sympy am Ende)
import itertools, numpy as np, sympy as sp
np.set_printoptions(precision=6, suppress=True)
rng = np.random.default_rng(853)
NP = [0, 0]
def chk(name, ok):
    NP[0 if ok else 1] += 1; print(("[PASS] " if ok else "[FAIL] ") + name)

# ---------- Sedenionen (Cayley-Dickson), wie k840/k850 ----------
N = 16
def conj(x):
    y = -x.copy(); y[0] = x[0]; return y
def mul(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])
E = np.eye(N)
L8 = np.array([mul(E[8], E[k]) for k in range(N)]).T
R8 = np.array([mul(E[k], E[8]) for k in range(N)]).T
C16 = np.diag([1.0] * 8 + [-1.0] * 8)
JB = L8 @ C16; X = R8 @ C16; G = -0.5 * L8 - R8
chk("L8^2 = R8^2 = -1, C anti zu L8, R8, J_B, G; J_B^2 = 1", all(np.allclose(a, b) for a, b in
    [(L8 @ L8, -np.eye(N)), (R8 @ R8, -np.eye(N)), (C16 @ L8, -L8 @ C16), (C16 @ R8, -R8 @ C16), (C16 @ JB, -JB @ C16),
     (C16 @ G, -G @ C16), (JB @ JB, np.eye(N))]))

# ---------- Wandalgebra: reelle 2x2-Matrizen, Koordinaten (1,i,j,k) ----------
one = np.eye(2); i_ = np.array([[0., 1], [-1, 0]]); j_ = np.array([[1., 0], [0, -1]]); k_ = np.array([[0., 1], [1, 0]])
BAS = [one, i_, j_, k_]; UN = {'i': i_, 'j': j_, 'k': k_}
def co(M): return np.array([np.trace(M) / 2, (M[0, 1] - M[1, 0]) / 2, (M[0, 0] - M[1, 1]) / 2, (M[0, 1] + M[1, 0]) / 2])
def el(v): return sum(v[n] * BAS[n] for n in range(4))
def Lm(x): return np.array([co(x @ b) for b in BAS]).T
def Rm(x): return np.array([co(b @ x) for b in BAS]).T
def Adm(x): return np.array([co(x @ b @ np.linalg.inv(x)) for b in BAS]).T
kap = np.diag([1., -1, -1, -1])
AA = [('1', np.eye(4)), ('Ad(i)', Adm(i_)), ('Ad(j)', Adm(j_)), ('Ad(k)', Adm(k_)), ('kap', kap),
      ('kap.Ad(i)', kap @ Adm(i_)), ('kap.Ad(j)', kap @ Adm(j_)), ('kap.Ad(k)', kap @ Adm(k_))]
ell = [(f"{'+' if sg > 0 else '-'}L({n}){'' if an == '1' else '.' + an}", sg * Lm(UN[n]) @ A, an == '1', n)
       for sg in (1, -1) for n in 'ijk' for an, A in AA]
rrr = [(f"{'+' if sg > 0 else '-'}R({n}){'' if an == '1' else '.' + an}", sg * Rm(UN[n]) @ A, an == '1', n)
       for sg in (1, -1) for n in 'ijk' for an, A in AA]

def nullsp(M, tol=1e-9):
    u, s, vt = np.linalg.svd(M); r = int((s > tol * max(1.0, s[0])).sum()); return vt[r:].T
def sysm(Pm, Q): return np.kron(Pm.T, np.eye(4)) - np.kron(np.eye(16), Q)      # vec_col(D), D 4x16 reell
def Dof(v): return v.reshape(16, 4).T
def wall(s, th): return s * i_ + np.cos(th) * j_ + np.sin(th) * k_

# Vorfilter: Loesungsraeume je Bedingung
NL = [nullsp(sysm(L8, Q)) for _, Q, _, _ in ell]
print(f"Raster reell: {len(ell)} x {len(rrr)} x {len(AA)} = {len(ell) * len(rrr) * len(AA)} Zuordnungen")

found = []
for (li, (ln, Lq, lsimple, lS)) in enumerate(ell):
    B1 = NL[li]
    if B1.shape[1] == 0: continue
    for (rn, Rq, rsimple, rS) in rrr:
        B2 = B1 @ nullsp(sysm(R8, Rq) @ B1)
        if B2.shape[1] == 0: continue
        for (cn, Cq) in AA:
            B3 = B2 @ nullsp(sysm(C16, Cq) @ B2)
            if B3.shape[1] == 0: continue
            D = Dof(B3 @ rng.normal(size=B3.shape[1]))
            if np.linalg.matrix_rank(D, 1e-9) < 4: continue
            T0, S0 = el(D[:, 0]), el(D[:, 8])
            if np.linalg.matrix_rank(np.column_stack([D[:, 0], D[:, 8]]), 1e-9) < 2: continue
            if abs(np.linalg.det(T0)) < 1e-9 * np.linalg.norm(T0) ** 2:
                typ = 'singulaer'; Sh = None
            else:
                Sh = S0 @ np.linalg.inv(T0); q = Sh @ Sh
                typ = 'Spiegel' if np.allclose(q, np.eye(2), atol=1e-8) else ('Dreh' if np.allclose(q, -np.eye(2), atol=1e-8) else 'anders')
            found.append(dict(ln=ln, rn=rn, cn=cn, Cq=Cq, B=B3, D=D, typ=typ, Sh=Sh, Lq=Lq, Rq=Rq))
import collections
cnt = collections.Counter((f['typ'], f['cn']) for f in found)
print(f"\nReelle Zuordnungen mit Rang 4 und Kern-Rang 2: {len(found)}  (H577: 96)")
for key in sorted(cnt): print(f"   Typ {key[0]:10s} C -> {key[1]:10s}: {cnt[key]}")
chk("96 reelle Zuordnungen wie in H577 (Spiegel 48, Dreh 16, singulaer 32)",
    len(found) == 96 and sum(v for k, v in cnt.items() if k[0] == 'Spiegel') == 48 and
    sum(v for k, v in cnt.items() if k[0] == 'Dreh') == 16 and sum(v for k, v in cnt.items() if k[0] == 'singulaer') == 32)

# ---------- Teil a/b: Art des Gegenstuecks von C im Spiegel-Typ ----------
print("\n=== Teil a/b: Spiegel-Typ, Art von C ===")
def restplaces(Sh):
    out = []
    for s in (1, -1):
        for a in (np.pi / 4, 3 * np.pi / 4):
            m = np.cos(a) * one + np.sin(a) * Sh
            ths = np.linspace(0, 2 * np.pi, 7201)[:-1]
            f = np.array([np.linalg.norm(wall(s, t) @ m) for t in ths])
            for n in np.where((f < np.roll(f, 1)) & (f < np.roll(f, -1)) & (f < 1e-3))[0]:
                out.append((s, round(np.degrees(ths[n]), 3), round(np.degrees(a), 1)))
    return out
def fam(v):   # Koordinaten -> (s, theta) falls Element der Wandfamilie
    if abs(v[0]) > 1e-9 or abs(abs(v[1]) - 1) > 1e-9 or abs(v[2] ** 2 + v[3] ** 2 - 1) > 1e-9: return None
    return (int(np.sign(v[1])), round(np.degrees(np.arctan2(v[3], v[2])) % 360, 3))
kinds = collections.Counter(); a_ok = True; rows = collections.Counter()
for f in found:
    if f['typ'] != 'Spiegel': continue
    Sh = f['Sh']; cS = co(Sh)
    chi = np.degrees(np.arctan2(cS[3], cS[2])) % 360
    pure = abs(cS[0]) < 1e-9 and abs(cS[1]) < 1e-9
    flips = np.allclose(f['Cq'] @ cS, -cS)
    ci = f['Cq'] @ co(i_)
    kind = 'M (i fest: Monodromie)' if np.allclose(ci, co(i_)) else ('U (i kehrt um)' if np.allclose(ci, -co(i_)) else '?')
    # Ad(j_chi) ausgeschlossen?  C laesst die Spiegeleinheit nie fest
    rp = restplaces(Sh); img_ok = True; act = set()
    for (s, th, a) in rp:
        im = fam(f['Cq'] @ co(wall(s, np.radians(th))))
        if im is None: img_ok = False; continue
        s2, th2 = im; a2 = 180 - a           # C: (cos a, sin a) -> (cos a, -sin a) ~ Strahl 180 - a
        if (s2, round(th2, 1) % 360, a2) not in [(x, round(y, 1) % 360, z) for x, y, z in rp]: img_ok = False
        act.add(('s fest' if s2 == s else 's kehrt um', f"dtheta={round((th2 - th) % 360, 1)}"))
    r360 = lambda x: round(x, 1) % 360
    exp_rest = sorted((s, r360(chi + s * 90 * (1 if a == 45 else -1)), a) for s in (1, -1) for a in (45.0, 135.0))
    got_rest = sorted((s, r360(th), a) for s, th, a in rp)
    ok = pure and flips and img_ok and exp_rest == got_rest and kind != '?'
    if not ok: print('   Abweichung:', f['ln'], f['rn'], f['cn'], pure, flips, img_ok, exp_rest, got_rest)
    a_ok &= ok; kinds[kind] += 1
    rows[(f['cn'], round(chi, 1) % 180, kind, tuple(sorted(act)))] += 1
for key in sorted(rows): print(f"   C -> {key[0]:6s} | chi = {key[1]:5.1f} (mod 180) | Art {key[2]:24s} | Wirkung an den Ruhestellen {key[3]} | {rows[key]} Zuordnungen")
print("   Arten im reellen Spiegel-Typ:", dict(kinds))
chk("H580a: Spiegeleinheit rein (kein i-Anteil), C kehrt sie um, Ruhestellen theta = chi + s*90 (45 Grad) bzw. chi - s*90 (135 Grad), C bildet Ruhestellen auf Ruhestellen ab und tauscht 45/135", a_ok)
print("   H580b (genau eine Art):", "erfuellt" if len(kinds) == 1 else "NICHT erfuellt")

# ---------- Teil c1: Strang-Lift ----------
print("\n=== Teil c1: Worte Y aus {L8,R8,C} (Laenge <= 4) mit D.Y = +-L(x).D oder +-R(x).D auf dem ganzen Loesungsraum ===")
gens = {'L8': L8, 'R8': R8, 'C': C16}
words = {}
for n in range(1, 5):
    for w in itertools.product(gens, repeat=n):
        M = np.eye(N)
        for g in w: M = M @ gens[g]
        key = tuple(np.round(M, 9).flatten())
        if key not in words and tuple(-np.array(key)) not in words: words[key] = ('.'.join(w), M)
print(f"   verschiedene Operatoren bis auf Vorzeichen: {len(words)}")
c1 = collections.defaultdict(set)
for f in found:
    if f['typ'] != 'Spiegel': continue
    ci = f['Cq'] @ co(i_); kind = 'M' if np.allclose(ci, co(i_)) else 'U'
    Bs = [Dof(f['B'][:, n]) for n in range(f['B'].shape[1])]
    for name, Y in words.values():
        for side, fn in (('L', Lm), ('R', Rm)):
            for xn, x in UN.items():
                for sg in (1, -1):
                    Q = sg * fn(x)
                    if all(np.allclose(Db @ Y, Q @ Db, atol=1e-8) for Db in Bs):
                        sq = '+1' if np.allclose(Y @ Y, np.eye(N)) else ('-1' if np.allclose(Y @ Y, -np.eye(N)) else 'x')
                        c1[kind].add((name, f"{'+' if sg > 0 else '-'}{side}({xn})", f"Y^2={sq}",
                                      'x = Einheit von C' if f['cn'] == f"Ad({xn})" else 'andere Einheit'))
for kind in ('M', 'U'):
    print(f"   Art {kind}: {len(c1[kind])} Treffer")
    for t in sorted(c1[kind]): print("      ", t)

# ---------- Teil c2: Fluss von G auf der Wand ----------
print("\n=== Teil c2: Wand-Gegenstueck des Flusses e^{tG} ===")
def expm(M, t):
    w, V = np.linalg.eig(M); return (V @ np.diag(np.exp(w * t)) @ np.linalg.inv(V)).real
c2 = collections.Counter()
for f in found:
    if f['typ'] != 'Spiegel': continue
    ci = f['Cq'] @ co(i_); kind = 'M' if np.allclose(ci, co(i_)) else 'U'
    D = f['D']; gw = D @ G @ np.linalg.pinv(D)
    res = np.linalg.norm(D @ G - gw @ D)
    ev = sorted(round(abs(x.imag), 6) for x in np.linalg.eigvals(gw)); maxres = max(globals().get('maxres', 0), res)
    realpart = max(abs(x.real) for x in np.linalg.eigvals(gw))
    t = 0.37; W = expm(gw, t)
    # (i) direktes Bild der Familie, (ii) transportierte Linkswirkung W L(u) W^-1 = L(u')?
    direct = all(fam(W @ co(wall(s, th))) is not None for s in (1, -1) for th in (0.3, 1.1, 2.9))
    conjL = True; shifts = set()
    for s in (1, -1):
        for th in (0.3, 1.1, 2.9):
            Mt = W @ Lm(wall(s, th)) @ np.linalg.inv(W)
            up = el(Mt @ co(one))                          # falls Linksmultiplikation: u' = M(1)
            if not np.allclose(Mt, Lm(up), atol=1e-8) or fam(co(up)) is None: conjL = False
            else:
                s2, th2 = fam(co(up)); shifts.add((s, s2, round((th2 - np.degrees(th)) % 360 / t if False else (th2 - np.degrees(th)) % 360, 3)))
    autom = any(np.allclose(W, Adm(expm_ := np.cos(p) * one + np.sin(p) * i_), atol=1e-8) for p in np.linspace(0, 2 * np.pi, 3601))
    c2[(kind, f['cn'], f"|Im Eigenwerte| {[float(x) for x in ev]}, Re < 1e-12: {realpart < 1e-12}", f"Familie direkt: {direct}", f"Linkswirkung transportiert: {conjL}", f"W = Ad_d: {autom}", str(sorted(shifts)))] += 1
for key in sorted(c2): print("   ", key, ":", c2[key], "Zuordnungen")
print(f"   groesster Rest von D.G = g_w.D: {maxres:.1e}")

# ---------- exakte Kontrolle (sympy) fuer D(chi): 1 -> 1, e8 -> j_chi ----------
print("\n=== Exakt (sympy): Wand u(s,theta), Woerterbuch D(chi), C als Ad(i) bzw. Ad(k_chi) ===")
th, ch, a = sp.symbols('theta chi a', real=True); s = sp.Symbol('s')
I2 = sp.eye(2); si = sp.Matrix([[0, 1], [-1, 0]]); sj = sp.Matrix([[1, 0], [0, -1]]); sk = sp.Matrix([[0, 1], [1, 0]])
def u(s_, t_): return s_ * si + sp.cos(t_) * sj + sp.sin(t_) * sk
jc = sp.cos(ch) * sj + sp.sin(ch) * sk; kc = -sp.sin(ch) * sj + sp.cos(ch) * sk
m = lambda a_: sp.cos(a_) * I2 + sp.sin(a_) * jc
z = lambda M: sp.simplify(M) == sp.zeros(2, 2)
for sv in (1, -1):
    chk(f"s={sv:+d}: u(s, chi + s*pi/2).m(45) = 0 und u(s, chi - s*pi/2).m(135) = 0",
        z(u(sv, ch + sv * sp.pi / 2) * m(sp.pi / 4)) and z(u(sv, ch - sv * sp.pi / 2) * m(3 * sp.pi / 4)))
chk("Ad(i): u(s,theta) -> u(s, theta+pi), j_chi -> -j_chi  (Art M, Monodromie)",
    z(si * u(s, th) * si.inv() - u(s, th + sp.pi)) and z(si * jc * si.inv() + jc))
chk("Ad(k_chi): u(s,theta) -> u(-s, 2chi + pi - theta), j_chi -> -j_chi  (Art U)",
    z(kc * u(s, th) * kc.inv() - u(-s, 2 * ch + sp.pi - th)) and z(kc * jc * kc.inv() + jc))
chk("Art U an den Ruhestellen theta = chi +- pi/2: theta fest, s kehrt um", all(sp.simplify(sp.sin((2 * ch + sp.pi - t0) - t0)) == 0 and
    sp.simplify(sp.cos((2 * ch + sp.pi - t0) - t0)) == 1 for t0 in (ch + sp.pi / 2, ch - sp.pi / 2)))
chk("Ad(j_chi) laesst j_chi fest (kann C nicht sein): u(s,theta) -> u(-s, 2chi - theta)",
    z(jc * jc * jc.inv() - jc) and z(jc * u(s, th) * jc.inv() - u(-s, 2 * ch - th)))
chk("Art U = Ad(j_theta) mit der oertlichen Spiegelrichtung an der Ruhestelle (k_chi = j_{chi+pi/2})",
    z(kc - (sp.cos(ch + sp.pi / 2) * sj + sp.sin(ch + sp.pi / 2) * sk)))
print(f"\nSumme: {NP[0]} PASS, {NP[1]} FAIL")
