"""H287 (k504): Ist die Haftung (u hat einen Kern) eine Nullteiler-Eigenschaft, die der Turm vorgibt?
Vorab-Notiz: Vorab_H287_Nullteiler_Haftung.md (Commit 7343bce). Aufruf ohne Argumente; Ausgabe nach stdout (abgelegt als k504_out.txt).
Wandprodukt wie k452: (a, b)(c, d) = (ac + g conj(d) b, d a + b conj(c)), Vorzeichenfolge innerste Wand zuerst."""
import itertools
from collections import Counter
import numpy as np
from scipy.linalg import expm

rng = np.random.default_rng(504)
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


def tensor(gs):
    dim = 2 ** len(gs)
    E = np.eye(dim)
    T = np.zeros((dim, dim, dim))
    for i in range(dim):
        for j in range(dim):
            T[i, j] = mul(E[i], E[j], gs)
    return T


def Lm(u, T):
    return np.einsum("i,ijk->kj", u, T)


def Rm(u, T):
    return np.einsum("i,jik->kj", u, T)


def rang(M):
    s = np.linalg.svd(M, compute_uv=False)
    return int((s > TOL * max(1.0, s.max() if s.size else 1.0)).sum())


def nilindex(M, kmax=None):
    """Kleinster Exponent k mit M^k = 0, sonst 0. M wird auf Spektralnorm 1 gebracht; zusaetzlich muessen alle Eigenwerte verschwinden
    (Schranke 1e-3: Eigenwerte eines Jordan-Blocks der Groesse k sind numerisch von der Ordnung eps^(1/k))."""
    nrm = np.linalg.norm(M, 2)
    if nrm < TOL:
        return 0
    A = M / nrm
    if np.abs(np.linalg.eigvals(A)).max() > 1e-3:
        return 0
    Pw = np.eye(len(M))
    for k in range(1, (kmax or len(M)) + 1):
        Pw = Pw @ A
        if np.abs(Pw).max() < TOL:
            return k
    return 0


def klass(u, T):
    L = Lm(u, T)
    dim = len(u)
    r = rang(L); r2 = rang(L @ L)
    u2 = np.einsum("i,j,ijk->k", u, u, T)
    return dict(kern=dim - r, u2null=np.abs(u2).max() < TOL, u2skal=np.abs(u2[1:]).max() < TOL, nil=nilindex(L), jordan=r > r2,
                skew=np.abs(L + L.T).max() < TOL, rang=r)


print("H287 (k504)  Haftung als Nullteiler-Eigenschaft der Wand")

# ------------------------------------------------------------ Teil A
print("\nTeil A: Kern, u^2 = 0 und Nilpotenz von L_u fuer imaginaere u, alle Vorzeichenfolgen (innerste Wand zuerst; + Spiegel, - Verdrehung)")
print("  Spalten: Muster | Proben | u^2 skalar bei allen | Kern>0 | u^2=0 | Kern und L^2=0 | Kern ohne Nilpotenz | u^2=0 ohne L^2=0 | u^2=0 ohne Kern | kleinster Rang | L antisym. bei allen")
ausnahmen_bis3 = 0
zus = {}
for n in (2, 3, 4):
    for gs in itertools.product((1, -1), repeat=n):
        T = tensor(gs)
        dim = 2 ** n
        E = np.eye(dim)
        sgn = np.array([np.einsum("i,j,ijk->k", E[a], E[a], T)[0] for a in range(dim)])   # e_a^2
        proben = [E[a] for a in range(1, dim)]
        proben += [E[a] + s * E[b] for a in range(1, dim) for b in range(a + 1, dim) for s in (1, -1)]
        for _ in range(2000):
            v = rng.normal(size=dim); v[0] = 0
            proben.append(v)
        pos = [a for a in range(1, dim) if sgn[a] > 0]; neg = [a for a in range(1, dim) if sgn[a] < 0]
        if pos and neg:
            for _ in range(2000):
                v = np.zeros(dim)
                vp = rng.normal(size=len(pos)); vn = rng.normal(size=len(neg))
                v[pos] = vp / np.linalg.norm(vp); v[neg] = vn / np.linalg.norm(vn)
                proben.append(v)
        c = Counter(); minr = dim; skew = True; skal = True
        for u in proben:
            k = klass(u, T)
            minr = min(minr, k["rang"]); skew &= k["skew"]; skal &= k["u2skal"]
            c["kern"] += k["kern"] > 0
            c["u2"] += k["u2null"]
            c["kern_nil2"] += (k["kern"] > 0 and k["nil"] == 2)
            c["kern_ohne_nil"] += (k["kern"] > 0 and k["nil"] == 0)
            c["u2_ohne_nil2"] += (k["u2null"] and k["nil"] != 2)
            c["u2_ohne_kern"] += (k["u2null"] and k["kern"] == 0)
            c["nil_hoeher"] += (k["nil"] > 2)
            c["u2_nil_hoeher"] += (k["u2null"] and k["nil"] > 2)
            c["u2_jordan"] += (k["u2null"] and k["jordan"])
            c["u2_nichtnil"] += (k["u2null"] and k["nil"] == 0)
            c["kern_ohne_u2"] += (k["kern"] > 0 and not k["u2null"])
        name = "".join("+" if g > 0 else "-" for g in gs)
        print(f"  {name:5s} | {len(proben):5d} | {str(skal):5s} | {c['kern']:5d} | {c['u2']:5d} | {c['kern_nil2']:5d} | {c['kern_ohne_nil']:5d} | {c['u2_ohne_nil2']:5d} |"
              f" {c['u2_ohne_kern']:5d} | {minr:3d} | {skew}" + (f" | Nilpotenz hoeher als 2: {c['nil_hoeher']}" if c["nil_hoeher"] else ""))
        if n == 4 and c["u2"]:
            print(f"          unter den {c['u2']} Proben mit u^2 = 0: L^2 = 0 bei {c['u2'] - c['u2_ohne_nil2']}, Nilpotenz hoeher bei {c['u2_nil_hoeher']}, nicht nilpotent bei {c['u2_nichtnil']}, Jordan-Block zur 0 bei {c['u2_jordan']}")
        zus[gs] = c
        if n <= 3:
            ausnahmen_bis3 += c["kern_ohne_nil"] + c["u2_ohne_nil2"] + c["u2_ohne_kern"] + c["kern_ohne_u2"] + c["nil_hoeher"]
print(f"  Ausnahmen bis drei Waende (Kern, u^2 = 0, L^2 = 0 nicht gleichbedeutend): {ausnahmen_bis3}")
c4 = zus[(-1, -1, -1, -1)]
print(f"  vier Waende, alle verdreht (Sedenionen): Kern>0 bei {c4['kern']} Proben, davon ohne Nilpotenz {c4['kern_ohne_nil']}; u^2 = 0 bei {c4['u2']}")
mit_spiegel4 = [gs for gs in zus if len(gs) == 4 and 1 in gs]
print(f"  vier Waende mit mindestens einem Spiegel ({len(mit_spiegel4)} Muster): Summe 'u^2 = 0 ohne L^2 = 0' = {sum(zus[g]['u2_ohne_nil2'] for g in mit_spiegel4)},"
      f" 'u^2 = 0 ohne Kern' = {sum(zus[g]['u2_ohne_kern'] for g in mit_spiegel4)}, 'Kern ohne u^2 = 0' = {sum(zus[g]['kern_ohne_u2'] for g in mit_spiegel4)},"
      f" 'Kern ohne Nilpotenz' = {sum(zus[g]['kern_ohne_nil'] for g in mit_spiegel4)}")

# Beispiel: Spektrum eines Sedenion-Nullteilers
GS4 = (-1, -1, -1, -1)
T4 = tensor(GS4)
E = np.eye(16)
x0 = E[1] + E[10]; y0 = E[4] - E[15]
L0 = Lm(x0, T4)
ev = np.sort(np.abs(np.linalg.eigvals(L0).imag))
print(f"  Beispiel x = e1 + e10 (N = 2): x y = max {np.abs(mul(x0, y0, GS4)).max():.1e} fuer y = e4 - e15; L_x antisymmetrisch: {np.abs(L0 + L0.T).max() < TOL};"
      f" Rang {rang(L0)}, Kern {16 - rang(L0)}, Rang(L^2) {rang(L0 @ L0)}; Drehraten |Eigenwert|: { {float(k_): v_ for k_, v_ in Counter(np.round(ev, 6)).items()} }")
print("  => eine Drehung mit ruhendem Unterraum (wie eine Drehung im Raum um eine Achse): Haftung ohne Scherung. Der Fluss exp(s L_x) ist beschraenkt.")
nn = max(np.linalg.norm(expm(s * L0), 2) for s in (1.0, 10.0, 100.0))
print(f"     groesste Norm von exp(s L_x) bei s = 1, 10, 100: {nn:.6f}")

# ------------------------------------------------------------ Teil B
print("\nTeil B: zusammengesetzte Erzeuger aus Nullteiler-Paaren von S (x = e_a +- e_b, y = e_c +- e_d, x y = 0)")
zd = [(a, b, s) for a in range(1, 16) for b in range(a + 1, 16) for s in (1, -1)]
vec = {t: E[t[0]] + t[2] * E[t[1]] for t in zd}
Lz = {t: Lm(vec[t], T4) for t in zd}
Rz = {t: Rm(vec[t], T4) for t in zd}
paare = [(p, q) for p in zd for q in zd if np.abs(Lz[p] @ vec[q]).max() < TOL]
nzd = len({p for p, _ in paare})
print(f"  Basis-Nullteiler (bis auf Vorzeichen): {nzd}; geordnete Paare mit x y = 0: {len(paare)}")
ops = {
    "L_x L_y": lambda p, q: Lz[p] @ Lz[q],
    "L_y L_x": lambda p, q: Lz[q] @ Lz[p],
    "L_x R_y": lambda p, q: Lz[p] @ Rz[q],
    "R_y L_x": lambda p, q: Rz[q] @ Lz[p],
    "[L_x, L_y]": lambda p, q: Lz[p] @ Lz[q] - Lz[q] @ Lz[p],
    "L_x + L_y": lambda p, q: Lz[p] + Lz[q],
    "L_x - R_x": lambda p, q: Lz[p] - Rz[p],
    "Assoziator -x(y z)": lambda p, q: -Lz[p] @ Lz[q],
    "D_{x,y}": lambda p, q: (Lz[p] @ Lz[q] - Lz[q] @ Lz[p]) + (Lz[p] @ Rz[q] - Rz[q] @ Lz[p]) + (Rz[p] @ Rz[q] - Rz[q] @ Rz[p]),
}
treffer_B = 0
print("  (Die Assoziator-Abbildung ist -L_x L_y, also dieselbe Abbildung bis auf das Vorzeichen; sie zaehlt nicht eigens.)")
print("  Operator            | Rang (Haeufigkeit)        | Rang des Quadrats         | nilpotent, nicht null | Jordan-Block zur 0 | max |Spur| | Nilpotenz-Exponent (0 = nicht nilpotent)")
for name, f in ops.items():
    rr = Counter(); rr2 = Counter(); nil = 0; jb = 0; sp = 0.0; idx = Counter()
    for p, q in paare:
        M = f(p, q)
        r = rang(M); r2 = rang(M @ M)
        rr[r] += 1; rr2[r2] += 1
        ni = nilindex(M)
        nil += (ni > 0 and r > 0); jb += r > r2; sp = max(sp, abs(np.trace(M))); idx[ni] += 1
    treffer_B += nil if not name.startswith("Assoziator") else 0
    print(f"  {name:19s} | {str(dict(rr)):25s} | {str(dict(rr2)):25s} | {nil:5d} von {len(paare)} | {jb:5d} | {sp:.1e} | Exponent {dict(idx)}")
print(f"  Summe nilpotenter, nicht verschwindender Operatoren der Liste: {treffer_B}")
M0 = Lm(x0, T4) @ Lm(y0, T4)
rk = [rang(np.linalg.matrix_power(M0, k_)) for k_ in (1, 2, 3)]
print(f"  Beispiel M = L_x L_y (x = e1 + e10, y = e4 - e15): Raenge von M, M^2, M^3: {rk}; Jordan-Bloecke zur 0: {16 - 2 * rk[0] + rk[1]} der Groesse 1,"
      f" {rk[0] - 2 * rk[1] + rk[2]} der Groesse 2, {rk[1] - rk[2]} der Groesse 3")
print(f"  Fluss exp(s M) = 1 + s M + s^2 M^2/2: Rest bei s = 0.7: {np.abs(expm(0.7 * M0) - (np.eye(16) + 0.7 * M0 + 0.245 * M0 @ M0)).max():.1e};"
      f" M antisymmetrisch: {np.abs(M0 + M0.T).max() < TOL}, symmetrisch: {np.abs(M0 - M0.T).max() < TOL}")
print(f"  (x y) z = 0 fuer alle z, also ist L_x L_y z = x (y z) zugleich der negative Assoziator: die Scherung ist das Leck der fehlenden Assoziativitaet.")

# ------------------------------------------------------------ Teil C
print("\nTeil C (Kontrolle, zaehlt als Annahme): mit Projektor P auf den Kern von L_x, x = e1 + e10")
w, V = np.linalg.eigh(-(L0 @ L0))
K = V[:, w < 1e-9]
P = K @ K.T
print(f"  P: Rang {rang(P)}, P^2 = P: {np.abs(P @ P - P).max() < 1e-12}; P als Polynom in L_x: P = (1 + L^2/2)(1 + L^2/4): {np.abs((np.eye(16) + L0 @ L0 / 2) @ (np.eye(16) + L0 @ L0 / 4) - P).max():.1e}")
cnt = Counter()
for z in range(1, 16):
    Lzz = Lm(E[z], T4)
    for nm, M in (("L_z P", Lzz @ P), ("P L_z", P @ Lzz)):
        cnt[(nm, nilindex(M) == 2 and rang(M) > 0)] += 1
print(f"  L_z P und P L_z fuer die 15 Basiseinheiten z: nilpotent (Quadrat 0), nicht null: L_z P {cnt[('L_z P', True)]} von 15, P L_z {cnt[('P L_z', True)]} von 15")
My = Lm(y0, T4) @ P
print(f"  L_y P fuer den Partner y = e4 - e15: Rang {rang(My)} (y liegt im Kern von L_x)")
print("  => Mit Projektor entstehen Scherungen (wie H277 G5 (i)); die Regel mit Projektor ist eine Annahme.")

# ------------------------------------------------------------ Teil E
print("\nTeil E: Nullteiler mit Einheitsanteil in der Zwei-Wand-Algebra (Muster +-: j^2 = +1, i^2 = -1)")
T2 = tensor((1, -1))
e2 = np.eye(4)
sq = [np.einsum("i,j,ijk->k", e2[a], e2[a], T2)[0] for a in range(1, 4)]
print(f"  Quadrate der drei imaginaeren Einheiten: {sq}; Norm N(q0 + v) = q0^2 - v^2")
for q0 in (0.0, 0.01, 0.03, 0.0648, 0.1, 0.3):
    # v mit v^2 = q0^2: v = q0 * (Spiegeleinheit) + lam * (Null-Element); Null-Element n = e_i + e_j-Paar mit entgegengesetzten Quadraten
    spi = e2[1 + sq.index(1.0)]
    a_m = 1 + sq.index(-1.0)
    b_m = [a for a in range(1, 4) if sq[a - 1] > 0 and not np.allclose(e2[a], spi)][0]
    nul = e2[a_m] + e2[b_m]
    v = q0 * spi + nul
    u = v.copy(); u[0] = q0
    Lu = Lm(u, T2)
    v2 = np.einsum("i,j,ijk->k", v, v, T2)
    les = np.tanh(q0 * P0) / q0 if q0 > 0 else P0
    print(f"  q0 = {q0:<6g}: N(u) = {mul(u, conj(u), (1, -1))[0]:+.1e}, Kern von L_u: {4 - rang(Lu)}, v^2 = {v2[0]:.6f} (= q0^2), B/A = {-q0**2:+.6f},"
          f" Lesart tanh(q0 p0)/q0 = {les:.6f}, im Fenster: {FENSTER[0] <= les <= FENSTER[1]}")
print("  => 'u ist Nullteiler' allein gibt u_vec^2 = q0^2 >= 0 (Lesart <= ln(3)/2); u^2 = 0 folgt erst mit 'u rein imaginaer' (q0 = 0).")

print(f"\nPruefgroessen K1: Ausnahmen bis drei Waende = {ausnahmen_bis3} (erfuellt: {ausnahmen_bis3 == 0})")
print(f"Pruefgroessen K2: nilpotente, nicht verschwindende Operatoren der Liste B = {treffer_B} (erfuellt: {treffer_B > 0})")
print("Pruefgroessen K3 (Feststellung, keine Rechnung): siehe Ergebnis-Notiz, Teil D")
