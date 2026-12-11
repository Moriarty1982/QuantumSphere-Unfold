# k829 — Test H560: Woerterbuch Wandkette <-> Stelle, Wandlaengen als Zeiten der Stelle
# Vorab-Notiz: Vorab_H560_Woerterbuch_Kette_Stelle.md (vor der Rechnung committet).
# Aufruf: python3 k829_test_h560.py > k829_out.txt
import sympy as sp
import mpmath as mp

mp.mp.dps = 40
PASS = FAIL = 0


def check(name, ok, info=""):
    global PASS, FAIL
    PASS += bool(ok)
    FAIL += (not ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {info}")


tau0 = -2 * mp.atan(3 / mp.sqrt(2))
c = tau0 / (2 * mp.pi)
W1, W2 = mp.mpf("0.54907"), mp.mpf("0.54978")
TWO_PI = 2 * mp.pi

# ------------------------------------------------------------ Teil a (exakt)
print("=== Teil a: allgemeine Zwei-Moden-Stelle in der Wandalgebra ===")
S, Dl, es, ea, th = sp.symbols("S Delta eps_s eps_a theta", real=True)
I2 = sp.eye(2)
jj = sp.Matrix([[1, 0], [0, -1]])
ii = sp.Matrix([[0, 1], [-1, 0]])
kk = jj * ii
check("a1 k = j i = symmetrische Nebendiagonale", kk == sp.Matrix([[0, 1], [1, 0]]))
u = Dl / 2 * jj + es * kk + ea * ii
D = S / 2 * I2 + u
check("a2 D = [[S/2+Delta/2, eps_s+eps_a],[eps_s-eps_a, S/2-Delta/2]]",
      D == sp.Matrix([[S / 2 + Dl / 2, es + ea], [es - ea, S / 2 - Dl / 2]]))
check("a3 u^2 = (Delta^2/4 + eps_s^2 - eps_a^2) 1", sp.simplify(u * u - (Dl**2 / 4 + es**2 - ea**2) * I2) == sp.zeros(2))
d = sp.cos(th / 2) * I2 + sp.sin(th / 2) * ii          # d(theta) = exp(theta i / 2)
dinv = sp.cos(th / 2) * I2 - sp.sin(th / 2) * ii
ur = sp.simplify(d * u * dinv)
# Koeffizienten des gedrehten u
cj = sp.simplify((ur[0, 0] - ur[1, 1]) / 2)
ck = sp.simplify((ur[0, 1] + ur[1, 0]) / 2)
ci = sp.simplify((ur[0, 1] - ur[1, 0]) / 2)
print("   Ad_d(theta) u: j-Koeff =", cj, "| k-Koeff =", ck, "| i-Koeff =", ci)
rot_ok = (sp.simplify(ci - ea) == 0
          and sp.simplify(sp.expand_trig(cj - (Dl / 2 * sp.cos(th) + es * sp.sin(th))).rewrite(sp.exp)) == 0
          and sp.simplify(sp.expand_trig(ck - (-Dl / 2 * sp.sin(th) + es * sp.cos(th))).rewrite(sp.exp)) == 0)
check("a4 Ad_d(theta): Delta/2 -> (Delta/2) cos th + eps_s sin th, eps_s -> -(Delta/2) sin th + eps_s cos th, eps_a fest", rot_ok)
upi = sp.simplify(ur.subs(th, sp.pi))
check("a5 theta = pi: Delta -> -Delta, eps_s -> -eps_s, eps_a fest (M und T tauschen die Plaetze)",
      sp.simplify(upi - (-Dl / 2 * jj - es * kk + ea * ii)) == sp.zeros(2))
check("a6 Konjugation mit k: j -> -j, i -> -i (kehrt auch eps_a um; unterscheidet sich von Ad_d(pi))",
      kk * jj * kk == -jj and kk * ii * kk == -ii)
# Abgeschlossenheit: Stelle hat S = Delta + 2 (omega_T = 1). Gedrehte Diagonale:
eta = sp.symbols("eta", positive=True)
Dst = Dl.subs(Dl, sp.sinh(2 * eta)**2)
wT2_rot = sp.simplify(1 + Dst / 2 * (1 - sp.cos(th)))     # unteres Diagonalelement nach Drehung (eps_s = 0)
check("a7 nach Drehung ist omega_T'^2 = 1 + (Delta/2)(1 - cos theta) != 1: Stelle mit omega_T = 1 nicht abgeschlossen",
      sp.simplify(wT2_rot.subs(th, sp.pi / 3) - 1) != 0)

# ------------------------------------------------------------ Teil b
print("\n=== Teil b: (T_U) mit Umrechnung der Wandeinheit ===")
def quantities(e):
    g = mp.cosh(2 * e)
    Dlv = mp.sinh(2 * e)**2
    ww = mp.sqrt((g * g + 1) / 2)
    b = mp.tanh(e)
    return g, Dlv, ww, b

LEN = [("Ganghoehe pi", lambda b: mp.pi), ("Meridian 2pi", lambda b: TWO_PI), ("Tiefe ln3/2", lambda b: mp.log(3) / 2),
       ("Ring 2pi/beta", lambda b: TWO_PI / b), ("Blatt 4pi/beta", lambda b: 2 * TWO_PI / b)]
UNIT = [("U2 (T = l/sqrt(Delta/2))", lambda Dlv, ww: 1 / mp.sqrt(Dlv / 2)), ("U1 (T = l*4w_w/Delta)", lambda Dlv, ww: 4 * ww / Dlv)]
FREQ = [("gamma_L", lambda g, ww: g), ("omega_w", lambda g, ww: ww)]


def F(e, L, U, Fq):
    g, Dlv, ww, b = quantities(e)
    return Fq(g, ww) * L(b) * U(Dlv, ww) - tau0


def dist(x):
    r = mp.fmod(x, TWO_PI)
    if r < 0:
        r += TWO_PI
    return min(r, TWO_PI - r), r


e1, e2 = mp.atanh(W1), mp.atanh(W2)
e4 = mp.atanh(2 / (4 + c))
hits = []
exp_sum = mp.mpf(0)
rows = []
for ln, L in LEN:
    for un, U in UNIT:
        for fn, Fq in FREQ:
            f1, f2 = F(e1, L, U, Fq), F(e2, L, U, Fq)
            lo, hi = min(f1, f2), max(f1, f2)
            # Nullstelle mod 2pi im Fenster <=> ein Vielfaches von 2pi liegt in [lo, hi] (F monoton im Fenster, geprueft)
            mono = True
            prev = f1
            for i in range(1, 201):
                cur = F(e1 + (e2 - e1) * i / 200, L, U, Fq)
                if (cur - prev) * (f2 - f1) < 0:
                    mono = False
                prev = cur
            n_lo = mp.ceil(lo / TWO_PI)
            hit = (n_lo * TWO_PI <= hi)
            pexp = (hi - lo) / TWO_PI
            exp_sum += pexp
            d4, r4 = dist(F(e4, L, U, Fq))
            rows.append((ln, un, fn, hit, pexp, d4, mono))
            if hit:
                root = mp.findroot(lambda e: F(e, L, U, Fq) - n_lo * TWO_PI, (e1 + e2) / 2)
                hits.append((ln, un, fn, mp.tanh(root), int(n_lo)))
for r in rows:
    print(f"   {r[0]:15s} {r[1]:26s} {r[2]:8s} Treffer im Fenster: {str(bool(r[3])):5s} Zufallserwartung {mp.nstr(r[4], 3):>9s} "
          f"Abstand bei beta_4: {mp.nstr(r[5], 5):>8s} rad  monoton: {r[6]}")
print(f"   Summe der Zufallserwartungen ueber 20 Gleichungen: {mp.nstr(exp_sum, 4)}")
for h in hits:
    print(f"   TREFFER: {h[0]} / {h[1]} / {h[2]}: beta = {mp.nstr(h[3], 12)} (m = {h[4]})")
print(f"   Zahl der Treffer: {len(hits)} von 20")
ring_hit = any(h[0].startswith(("Ring", "Blatt")) for h in hits)
b_ok = (len(hits) > 0) and (exp_sum <= 0.05) and ring_hit
check("b  Kriterium H560b (Treffer, Zufallssumme <= 0,05, Ring oder Blatt)", b_ok, "(erwartet: nicht erfuellt)")

# ------------------------------------------------------------ Teil c
print("\n=== Teil c: Gitterpunkte der Kette ===")
pts = [(k, s, 2 / (k + s * c)) for k in (3, 4, 5) for s in (+1, -1)]
sel = 0
for ln, L in LEN:
    for un, U in UNIT:
        for fn, Fq in FREQ:
            tol = abs(F(e2, L, U, Fq) - F(e1, L, U, Fq)) / 2
            ds = []
            for k, s, b in pts:
                dd, _ = dist(F(mp.atanh(b), L, U, Fq))
                ds.append(dd)
            marks = [dd <= tol for dd in ds]
            only4 = marks[2] and sum(marks) == 1      # pts[2] = (4, +1)
            sel += only4
            print(f"   {ln:15s} {un[:2]} {fn:8s} tol {mp.nstr(tol, 3):>8s} | " +
                  " ".join(f"k={k}{'+' if s > 0 else '-'}:{mp.nstr(dd, 4):>7s}" for (k, s, b), dd in zip(pts, ds)) +
                  ("  <-- nur k=4,s=+1" if only4 else ""))
print(f"   Gleichungen, die genau k=4, s=+1 auszeichnen: {sel} von 20")

# ------------------------------------------------------------ Bericht: Wandeinheit am Kettenpunkt
g, Dlv, ww, b = quantities(e4)
print("\n=== Bericht: Umrechnung am Kettenpunkt beta_4 ===")
print(f"   gamma_L = {mp.nstr(g, 12)}, Delta/2 = eps am Deckel = {mp.nstr(Dlv / 2, 12)}, omega_w = {mp.nstr(ww, 12)}")
print(f"   Wandeinheit als Zeit: U2 1/sqrt(Delta/2) = {mp.nstr(1 / mp.sqrt(Dlv / 2), 10)}, U1 4 w_w/Delta = {mp.nstr(4 * ww / Dlv, 10)} (in 1/omega_T)")
print(f"   T_U,req(m) = (tau0 + 2 pi m)/gamma_L: " + ", ".join(mp.nstr((tau0 + TWO_PI * m) / g, 8) for m in range(1, 6)))
print(f"\nSUMME: {PASS} PASS, {FAIL} FAIL (Check 'b' ist das Kriterium H560b, FAIL dort = nicht erfuellt)")
