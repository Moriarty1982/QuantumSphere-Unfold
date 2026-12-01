"""k544 (Test H320): Wirkung des Frame-Tauschs J auf den Tiefen-Erzeuger von D_theta in den Sedenionen; Familie der J-ungeraden Fluesse; Gewicht.
Vorab: Vorab_H320_J_ungerader_Fluss.md.  Produkt wie k542.  Aufruf: python3 k544_test_h320.py > k544_out.txt"""
import math
import numpy as np
import sympy as sp

rng = np.random.default_rng(544)
N = 16
BETA = 0.5494056410
WIN = (0.549074, 0.549784)


def conj(x):
    y = -x.copy(); y[0] = x[0]; return y


def mul(x, y):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])


E = np.eye(N); I = np.eye(N)
LB = [np.array([mul(E[i], E[k]) for k in range(N)]).T for i in range(N)]
RB = [np.array([mul(E[k], E[i]) for k in range(N)]).T for i in range(N)]
L8, R8 = LB[8], RB[8]
C = np.diag([1.0] + [-1.0] * 15)


def uvec(t, p7):
    v = np.zeros(N); v[1:8] = np.cos(t) * p7; v[9:16] = np.sin(t) * p7; return v


def Lvec(v):
    return sum(v[i] * LB[i] for i in range(N))


# ------------------------------------------------------------------ Teil A
print("=== Teil A: Familie der J-ungeraden Fluesse a V_i + c V_j (nicht blind) ===")
t, a, c, v = sp.symbols("t a c v", positive=True)
F = a * (1 + t ** 2) / 2 - c * t
print("feste Punkte von a V_i - c V_j:", [sp.simplify(x) for x in sp.solve(F, t)], "; Diskriminante c^2 - a^2")
print("c = a (Null-Erzeuger): F =", sp.factor(F.subs(c, a)), "-> doppelter fester Punkt beim Lichtpunkt t = 1")
tst = (1 - sp.sqrt(1 - v ** 2)) / v
print("mit a/c = v: fester Punkt t* = (1 - sqrt(1 - v^2))/v; Probe t* - tanh(artanh(v)/2) bei v = 3/5:", sp.simplify(tst.subs(v, sp.Rational(3, 5)) - sp.tanh(sp.atanh(sp.Rational(3, 5)) / 2)),
      "; 2 t*/(1 + t*^2) - v =", sp.simplify(2 * tst / (1 + tst ** 2) - v))
print(f"   {'v_m':>8s} {'t* (anziehend)':>15s} {'1/t* (abstossend)':>18s} {'Rate/c':>10s}")
for x in [0.0001, 0.25, 0.5, 0.8, 0.8440405, 0.9, 0.99, 0.999999]:
    ts = (1 - math.sqrt(1 - x * x)) / x
    print(f"   {x:8.6f} {ts:15.7f} {1 / ts:18.6g} {math.sqrt(1 - x * x):10.6f}")
vw = [2 * b / (1 + b * b) for b in WIN]
print(f"Fenster von m_W: beta in [{WIN[0]}; {WIN[1]}] entspricht v_m in [{vw[0]:.6f}; {vw[1]:.6f}]; Zaehlpostulat v_m = {2 * BETA / (1 + BETA ** 2):.7f}; "
      f"1/2 ln 3 als beta: v_m = {2 * (math.log(3) / 2) / (1 + (math.log(3) / 2) ** 2):.7f}")
print("Der feste Punkt haengt nicht von der Tiefe ab; die Lesart H276 (M in der Tiefe 1/2 ln 3 erreicht, v_m = 1) und die Lesart 'M ist fester Punkt' (v_m = 0,844) "
      "verlangen verschiedene Moden.")
print("v_m > 1 (c < a): keine reellen festen Punkte, Umlauf ueber den Gegenpol mit Periode 2 pi/sqrt(a^2 - c^2)")

# ------------------------------------------------------------------ Teil B
print("\n=== Teil B: J auf D_theta (blind) ===")
J1 = L8 @ C
J2 = R8 @ C
Wbar = np.diag([1.0] * 8 + [-1.0] * 8)                      # Vorzeichenwechsel der Komponenten e8..e15
J3 = np.zeros((N, N)); J3[8, 0] = 1; J3[0, 8] = 1           # Kern: 1 -> e8, e8 -> 1
P_dir = np.diag([0.0] + [1.0] * 7 + [0.0] + [1.0] * 7)
J3 = J3 + P_dir @ L8 @ Wbar @ P_dir
J4 = np.zeros((N, N)); J4[8, 0] = 1; J4[0, 8] = 1; J4 = J4 + P_dir
JS = {"J1: x -> e8 conj(x)": J1, "J2: x -> conj(x) e8": J2, "J3: Kern i zbar, Richtungen i wbar": J3, "J4: Kern i zbar, Richtungen fest": J4}
for nm, J in JS.items():
    z = np.array([0.3, 0, 0, 0, 0, 0, 0, 0, -0.7, 0, 0, 0, 0, 0, 0, 0])
    want = np.zeros(N); want[0] = -z[8] * -1; want[8] = z[0]     # i conj(z) = i(x - i y) = y + i x
    print(f"{nm}: det = {np.linalg.det(J):+.3f}; J^2 = 1: {np.allclose(J @ J, I)}; J^2 = -1: {np.allclose(J @ J, -I)}; orthogonal: {np.allclose(J.T @ J, I)}; "
          f"Kern z -> i zbar: {np.allclose(J @ z, [z[8] * -1 * -1 if i == 0 else (z[0] if i == 8 else 0) for i in range(N)])}")

THETAS = [0.0, np.pi / 12, np.pi / 6, np.pi / 4, np.pi / 3, 0.7]
dirs = [("e%d" % (i + 1), np.eye(7)[i]) for i in range(7)]
for r in range(20):
    p = rng.normal(size=7); dirs.append(("zuf%d" % r, p / np.linalg.norm(p)))

# Zerlegungsbasis: 1, L8, L(e_i), L(e_{8+i}), L8 L(e_i), L8 L(e_{8+i})
names = ["1", "L8"] + [f"L(e{i})" for i in range(1, 8)] + [f"L(e{i})" for i in range(9, 16)] + [f"L8L(e{i})" for i in range(1, 8)] + [f"L8L(e{i})" for i in range(9, 16)]
mats = [I, L8] + [LB[i] for i in range(1, 8)] + [LB[i] for i in range(9, 16)] + [L8 @ LB[i] for i in range(1, 8)] + [L8 @ LB[i] for i in range(9, 16)]
A = np.stack([m.ravel() for m in mats], axis=1)


def decomp(X):
    co, *_ = np.linalg.lstsq(A, X.ravel(), rcond=None)
    return co, np.linalg.norm(A @ co - X.ravel())


def show(co):
    return " + ".join(f"{co[i]:+.4f} {names[i]}" for i in range(len(co)) if abs(co[i]) > 1e-9) or "0"


print("\nBeispiel p = e1, theta = pi/6 (u = cos th e1 + sin th e9; E1 = L8, E2 = L8 L(u), E3 = L(u)):")
th = np.pi / 6; Lu = Lvec(uvec(th, np.eye(7)[0]))
for nm, J in JS.items():
    Ji = np.linalg.inv(J)
    print(f"  {nm}")
    for lab, X in (("E1", L8), ("E2", L8 @ Lu), ("E3", Lu)):
        co, r = decomp(J @ X @ Ji)
        print(f"     J {lab} J^-1 = {show(co)}   (Rest {r:.1e})")

print("\nAlle Winkel und Richtungen: groesster Rest der Zerlegung und Form des Bildes")
summary = {}
for nm, J in JS.items():
    Ji = np.linalg.inv(J)
    res = {"E1": 0.0, "E2": 0.0, "E3": 0.0}
    e1_sign = set(); e2_form = set(); e3_form = set()
    for th in THETAS:
        for dn, p in dirs:
            u = uvec(th, p); Lu = Lvec(u)
            for lab, X in (("E1", L8), ("E2", L8 @ Lu), ("E3", Lu)):
                co, r = decomp(J @ X @ Ji); res[lab] = max(res[lab], r)
                if lab == "E1":
                    e1_sign.add((round(co[1], 9), round(float(np.linalg.norm(np.delete(co, 1))), 9)))
                else:
                    # Anteile: 1, L8, L(Richtung), L8 L(Richtung)
                    lin = co[2:16]; l8lin = co[16:30]
                    # Vergleich mit +-u und mit u bei -theta, sowie gedrehten Winkeln
                    um = uvec(-th, p)[[1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15]]; uu = u[[1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15]]
                    up = uvec(th + np.pi / 2, p)[[1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15]]; umq = uvec(np.pi / 2 - th, p)[[1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15]]
                    form = []
                    for part, vec in (("L", lin), ("L8L", l8lin)):
                        if np.linalg.norm(vec) < 1e-9:
                            continue
                        hit = None
                        for tag, ref in (("u(th)", uu), ("u(-th)", um), ("u(th+90)", up), ("u(90-th)", umq)):
                            for s in (1, -1):
                                if np.allclose(vec, s * ref, atol=1e-9):
                                    hit = f"{'+' if s > 0 else '-'}{part}({tag})"
                        form.append(hit or f"{part}(andere Richtung, Norm {np.linalg.norm(vec):.3f})")
                    if abs(co[0]) > 1e-9: form.append(f"{co[0]:+.3f}*1")
                    if abs(co[1]) > 1e-9: form.append(f"{co[1]:+.3f}*L8")
                    (e2_form if lab == "E2" else e3_form).add(" ".join(form))
    summary[nm] = (res, e1_sign, e2_form, e3_form)
    print(f"  {nm}: Reste E1 {res['E1']:.1e}, E2 {res['E2']:.1e}, E3 {res['E3']:.1e}")
    print(f"     J E1 J^-1: (Koeffizient von L8, Norm des Rests der Koeffizienten) = {sorted(e1_sign)}")
    print(f"     J E2 J^-1: {sorted(e2_form)[:6]}{' ...' if len(e2_form) > 6 else ''}  ({len(e2_form)} Formen)")
    print(f"     J E3 J^-1: {sorted(e3_form)[:6]}{' ...' if len(e3_form) > 6 else ''}  ({len(e3_form)} Formen)")

print("\nB2 Symbol von D_theta: sigma = a + b L(u) + c L8; J sigma J^-1 fuer die Fortsetzungen mit Rest 0 (aus den Bildern oben abzulesen).")
print("B3 Paritaet nach x0 = it: Erzeuger M = L8 (i om + k L(u)) = i om E1 + k E2.  Lineare Fortsetzung: Paritaet wie reell.  Antilineare: i om E1 wechselt zusaetzlich das Vorzeichen.")

# ------------------------------------------------------------------ Teil C
print("\n=== Teil C: Kandidaten fuer v_m (Liste vorab fest) ===")
PHI = 0.0395773
cands = [("1/2 (Gewichte von G)", 0.5), ("1/sqrt3", 1 / math.sqrt(3)), ("1/sqrt2", 1 / math.sqrt(2)), ("2/3 (K)", 2 / 3), ("sqrt(2/3)", math.sqrt(2 / 3)),
         ("sqrt3/2 (|1/2 + J|)", math.sqrt(3) / 2), ("3/4", 0.75), ("ln 2", math.log(2)), ("tanh 1", math.tanh(1)), ("2 sqrt2/3", 2 * math.sqrt(2) / 3),
         ("cos(pi/6 - phi)", math.cos(math.pi / 6 - PHI)), ("cos(pi/12 - phi)", math.cos(math.pi / 12 - PHI))]
shifts = [0.80, 0.81, 0.82, 0.83, 0.835, 0.85, 0.855, 0.86, 0.87, 0.88, 0.89, 0.90, 0.91]
width = vw[1] - vw[0]
print(f"   {'Kandidat':24s} {'v_m':>10s} {'beta = t*':>10s}  im Fenster")
hits = 0
for nm, x in cands:
    ts = (1 - math.sqrt(1 - x * x)) / x
    ok = WIN[0] <= ts <= WIN[1]; hits += ok
    print(f"   {nm:24s} {x:10.6f} {ts:10.6f}  {'ja' if ok else 'nein'}")
ch = sum(1 for s in shifts for _, x in cands if s - width / 2 <= x <= s + width / 2)
near = min(cands, key=lambda q: abs(q[1] - 2 * BETA / (1 + BETA ** 2)))
print(f"Treffer im Fenster: {hits} von {len(cands)}; Kontrolle (13 verschobene Ziele gleicher Breite {width:.6f}): {ch} Treffer; "
      f"naechster Kandidat: {near[0]} (Abstand {near[1] - 2 * BETA / (1 + BETA ** 2):+.4f}, {abs(near[1] - 2 * BETA / (1 + BETA ** 2)) / width:.0f} Fensterbreiten)")
