# k655 (H425): Zeitordnung aus S6 und Klammerungs-Bit. T1-T4 gemaess Vorab_H425.md (OHNE Urteil).
# Aufruf aus diesem Ordner: python3 k655_zeitordnung_h425.py > k655_out.txt
# Definitionen kopiert aus k654/k652/k650 (mul, u, Gm, fields_from, cases, n3_of, kernang, hits_direct, analyse, ...).
import itertools
from collections import Counter
import numpy as np
np.set_printoptions(linewidth=200, suppress=True)
deg = np.degrees
from collections import Counter
import numpy as np
np.set_printoptions(linewidth=200, suppress=True)
deg = np.degrees

def conj(x): y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
def basis(i): v = np.zeros(16); v[i] = 1.0; return v
e = [basis(i) for i in range(16)]
TT = np.array([[mul_rek(e[i], e[j]) for j in range(16)] for i in range(16)])
def mul(x, y): return np.tensordot(x, TT, 1).T @ y
E8 = basis(8)
def u(th, q): return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])
Lm = np.array([mul(E8, basis(i)) for i in range(16)]).T; Rm = np.array([mul(basis(i), E8) for i in range(16)]).T
Gm = -0.5 * Lm - Rm
Km = np.diag([1.0] + [-1.0] * 15); KGKm = Km @ Gm @ Km
Q8 = 0.5 * np.eye(16) - (1j / 6) * (Lm + 2 * Rm); Q8K = Km @ Q8 @ Km
def idx(v): k = int(np.argmax(np.abs(v))); return k, int(np.sign(v[k]))
LINES = sorted({tuple(sorted((a, b, idx(mul(e[a], e[b]))[0]))) for a in range(1, 8) for b in range(1, 8) if a != b})
LINESET = set(LINES)
NONCOL = [t for t in itertools.combinations(range(1, 8), 3) if t not in LINESET]
def cases(trips):
    for t in trips:
        for perm in itertools.permutations(t):
            for sg in itertools.product((1, -1), repeat=3):
                yield tuple(s * e[i] for s, i in zip(sg, perm))
D = np.pi / 12; PHI = 0.0395773407; DS = D - PHI
def fields_from(delta, trip): return [u(2 * np.pi * k / 3 - delta, trip[k]) for k in range(3)]
NCASES = list(cases(NONCOL)); GCASES = list(cases(LINES))
tN = (e[1], e[2], e[4])
def n3_of(t): return mul(mul(t[0], t[1]), t[2])
def R4basis(n3): return np.concatenate([n3[:8], np.zeros(8)]), np.concatenate([np.zeros(8), n3[:8]])
def zproj(w, n3): b1, b2 = R4basis(n3); return complex(w @ b1, w @ b2)
def rest(w, n3): b1, b2 = R4basis(n3); return float(np.linalg.norm(w - (w @ b1) * b1 - (w @ b2) * b2))
def kernang(v):
    x1, x8 = float(v[0]), float(v[8])
    if np.hypot(x1, x8) < 1e-12: return None, None, 0.0
    ps = np.arctan2(x8, x1); return float(deg(ps) % 180), float(np.cos(ps) ** 2), float(np.hypot(x1, x8))
def kern_rest(v): return float(np.linalg.norm(np.delete(v, [0, 8])))
KEYS = ["((U0U1)U2)", "(U0(U1U2))", "((U0U2)U1)", "(U0(U2U1))", "((U1U0)U2)", "(U1(U0U2))", "((U1U2)U0)", "(U1(U2U0))", "((U2U0)U1)", "(U2(U0U1))", "((U2U1)U0)", "(U2(U1U0))",
        "A[U0,U1,U2]", "A[U0,U2,U1]", "A[U1,U0,U2]", "A[U1,U2,U0]", "A[U2,U0,U1]", "A[U2,U1,U0]"]
def word(U, key):
    ix = [int(c) for c in key if c.isdigit()]
    a, b, c = (U[i] for i in ix)
    if key.startswith("A"): return mul(mul(a, b), c) - mul(a, mul(b, c))
    if key.startswith("(("): return mul(mul(a, b), c)
    return mul(a, mul(b, c))
SIX = [("absteigend links  (U0U1)U2", "((U0U1)U2)"), ("aufsteigend rechts U2(U1U0)", "(U2(U1U0))"), ("aufsteigend links  (U2U1)U0", "((U2U1)U0)"),
       ("absteigend rechts U0(U1U2)", "(U0(U1U2))"), ("absteigend Assoziator A[U0,U1,U2]", "A[U0,U1,U2]"), ("aufsteigend Assoziator A[U2,U1,U0]", "A[U2,U1,U0]")]
def amp(k, dl): return 1 + np.sqrt(2) * np.cos(2 * np.pi * k / 3 - dl)
def fmtl(l): return "[" + ", ".join(f"{x:.4f}" for x in l) + "]"

def side_vec(W, n3, side): return mul(n3, W) if side == "n3.W" else mul(W, n3)
def kernel_curve(t, builder, side, dls):
    n3 = n3_of(t); out = []
    for dl in dls:
        v = side_vec(builder(fields_from(dl, t)), n3, side); out.append((float(v[0]), float(v[8]), kern_rest(v)))
    return out
SAMP = np.radians([7.0, 15.0, 29.0, 41.0, 53.0])
def hits_direct(t, builder, side, step=0.05):
    n3 = n3_of(t)
    def f(dl):
        v = side_vec(builder(fields_from(dl, t)), n3, side); k = kernang(v); return np.nan if k[1] is None else k[1] - 0.5
    grid = np.radians(np.arange(0.002, 60.0, step)); vals = [f(x) for x in grid]; roots = []
    for i in range(len(grid) - 1):
        if np.isnan(vals[i]) or np.isnan(vals[i + 1]): continue
        if vals[i] * vals[i + 1] < 0:
            lo, hi = grid[i], grid[i + 1]
            for _ in range(50):
                mid = 0.5 * (lo + hi)
                if f(lo) * f(mid) <= 0: hi = mid
                else: lo = mid
            roots.append(round(float(deg(0.5 * (lo + hi))), 5))
    return roots
def analyse(t, builder, side):
    """Kernwinkel-Gesetz psi(delta) = psi0 + s delta (mod 180)? Rueckgabe dict."""
    cur = kernel_curve(t, builder, side, SAMP)
    mags = [np.hypot(a, b) for a, b, r in cur]; rs = max(r for a, b, r in cur)
    res = {"mag": (min(mags), max(mags)), "rest": rs, "law": None, "psi0": None}
    if min(mags) < 1e-10: res["law"] = "Kern 0"; return res
    ps = [np.arctan2(b, a) for a, b, r in cur]
    for s in (+1, -1):
        c = [deg(p) - s * deg(d) for p, d in zip(ps, SAMP)]
        spread = max(abs(((x - c[0] + 90) % 180) - 90) for x in c)
        if spread < 1e-6 and (max(mags) - min(mags)) < 1e-9: res["law"] = s; res["psi0"] = c[0] % 180; return res
    return res
def hits_from_law(psi0, s):
    out = []
    for target in (45.0, 135.0):
        d = (s * (target - psi0)) % 180
        for m in range(2):
            x = d + 180 * m
            if 1e-9 < x < 60 - 1e-9: out.append(round(x, 5))
    return sorted(set(out))
def r4frac(t, builder, dl):
    W = builder(fields_from(dl, t)); n3 = n3_of(t); nW = np.linalg.norm(W)
    return (abs(zproj(W, n3)) ** 2 / nW ** 2 if nW > 1e-12 else float('nan')), rest(W, n3), float(nW)

from scipy.linalg import expm

def amp_order(dl): return tuple(int(k) for k in np.argsort([amp(k, dl) for k in range(3)])[::-1])
def read_theta(x, q):
    """Ablesung (cos, sin) der Phase von x in der Richtung q: x = cos th (q,0) + sin th (0,q) (+ Rest)."""
    b1 = np.concatenate([q[:8], np.zeros(8)]); b2 = np.concatenate([np.zeros(8), q[:8]])
    return float(np.arctan2(x @ b2, x @ b1)), float(x @ b1), float(x @ b2)
def wrap(a): return (a + np.pi) % (2 * np.pi) - np.pi
def cyc_order(thetas, c, start=0, thref=None):
    """Reihenfolge der Ankunft am Bezugswinkel thref unter dtheta/dt = omega (omega aus Rechnung), zyklisch ab 'start'."""
    return None

print("=" * 110); print("H425 (k655)  Zeitordnung aus S6 und Klammerungs-Bit. T1-T4 gemaess Vorab_H425.md (ohne Urteil)"); print("=" * 110)
print(f"Kontrolle: Faelle (N) {len(NCASES)}, (G) {len(GCASES)}, phi = {PHI}, delta_I = 15 deg")
print(f"Massenordnung im Fenster (0,60 deg): schwerste Generation = U0 fuer alle getesteten delta: {all(amp_order(np.radians(x))[0] == 0 for x in np.arange(0.5, 60, 0.5))}")
for x in (5, 15, 30, 45, 55): print(f"   delta={x:2d} deg: Ordnung (schwer->leicht) {amp_order(np.radians(x))}, m = {fmtl([amp(k, np.radians(x)) for k in range(3)])}")

# ================================================================= T1
print("\n" + "=" * 110 + "\nT1  Umlaufsinn unter exp(t c G), t > 0 klein\n" + "=" * 110)
print("  G = -1/2 L(e8) - R(e8) (Bestand H404/k650). I = sign(c) R(e8) (H404). Konvention G = -I H, H = I (cG) > 0, e^{-i Omega t}.")
print(f"  Kontrolle: Spektrum von -G^2 auf Richtungen = 1/4: {np.allclose(np.sort(np.linalg.eigvalsh(-Gm@Gm))[[1,5,9]], 0.25) if False else sorted({round(x,6) for x in np.linalg.eigvalsh(-(Gm@Gm+Gm@Gm.T)/2 if False else -(Gm@Gm))})}")
tt = 1e-3
T1 = {}
for sc in (+1, -1):
    c = float(sc); dth_all = []; flips = []; evI = []
    for t in NCASES:
        for dl in (D, 0.3, 0.8):
            U = fields_from(dl, t)
            E = expm(tt * c * Gm)
            for k in range(3):
                th0 = read_theta(U[k], t[k])
                Ut = E @ U[k]; th1 = read_theta(Ut, t[k])
                dth_all.append(wrap(th1[0] - th0[0]) / tt)
                # Eigenwert bezueglich I = sign(c) R(e8): (cG) U ?= -H (I U), H=|c|/2: pruefen (cG U) = lam * (I U)
                IU = sc * (U[k] @ np.eye(16) if False else Rm @ U[k]); cGU = c * (Gm @ U[k])
                lam = float(cGU @ IU / (IU @ IU)); res = float(np.linalg.norm(cGU - lam * IU)); evI.append((lam, res))
    d = np.array(dth_all)
    print(f"  sign(c) = {sc:+d}: dtheta/dt aus (cos,sin)-Ablesung (alle 1344 Faelle x 3 delta x 3 Felder = {len(d)}): min {d.min():.6f}, max {d.max():.6f}  -> theta {'FAELLT' if d.max() < 0 else 'STEIGT' if d.min() > 0 else 'gemischt'} mit Rate c/2*(-1) = {-c/2:+.3f}")
    lams = np.array([x[0] for x in evI]); rs = max(x[1] for x in evI)
    print(f"      Eigenwert bzgl. I = sign(c) R(e8): c G U = lam (I U), lam in [{lams.min():.6f}, {lams.max():.6f}], Rest {rs:.1e}  -> cG = lam I mit lam = -|c|/2 (= -H): exp(tcG) = exp(-H t I), also e^{{-i H t}} in der I-Ablesung (positive Frequenz).")
    # Ankunftsreihenfolge an festem Bezugswinkel (kanonischer Fall, mehrere thref, delta)
    for dl in (D, 0.3, 0.8):
        U = fields_from(dl, tN); th = np.array([read_theta(U[k], tN[k])[0] for k in range(3)])
        om = -c / 2   # dtheta/dt aus Rechnung (oben bestaetigt)
        res_ = []
        for thref in np.radians([0, 90, 180, 270, 45]):
            tk = np.array([(wrap(thref - th[k]) / om) % (2 * np.pi / abs(om)) for k in range(3)])
            res_.append("->".join(f"U{k}" for k in np.argsort(tk)))
        # zyklische Reihenfolge ab U0
        def cyc(s): 
            ks = [int(x[1]) for x in s.split("->")]; i = ks.index(0); return "->".join(f"U{ks[(i+j)%3]}" for j in range(3))
        cs = sorted({cyc(s) for s in res_})
        print(f"      delta={deg(dl):5.1f} deg: Ankunftsreihenfolgen bei 5 Bezugswinkeln {res_}; zyklisch ab U0: {cs}")
        T1[(sc, dl)] = cs
    # alle Faelle: Reihenfolge nur aus theta_k; pruefe dass sie fallunabhaengig ist (Ablesung aus U_k selbst)
    cyc_all = Counter()
    for t in NCASES:
        for dl in (D, 0.3, 0.8):
            U = fields_from(dl, t); th = np.array([read_theta(U[k], t[k])[0] for k in range(3)]); om = -c / 2
            tk = np.array([(wrap(0.0 - th[k]) / om) % (2 * np.pi / abs(om)) for k in range(3)])
            ks = list(np.argsort(tk)); i = ks.index(0); cyc_all["->".join(f"U{ks[(i+j)%3]}" for j in range(3))] += 1
    print(f"      alle Faelle (thref = 0): zyklische Reihenfolge ab U0 {dict(cyc_all)}")
print("  Lesart in der I-Ablesung: phi_k = sign(c) theta_k (Winkel bzgl. I), phi faellt unter dem Fluss fuer beide sign(c) (e^{-iHt}); die k-Reihenfolge der Felder")
print("  im I-Winkel kehrt mit sign(c) um (phi_k = sign(c)(2 pi k/3 - delta)). Netto: Umlaufsinn der Felder (U_k-Folge) wechselt mit sign(c) (siehe oben).")

# ================================================================= T2
print("\n" + "=" * 110 + "\nT2  Kette: Start schwerste (U0), Umlaufsinn, spaetere von rechts / (Gegenprobe) von links\n" + "=" * 110)
ORD = {+1: (0, 1, 2), -1: (0, 2, 1)}   # aus T1 (siehe oben, wird unten geprueft)
for sc in (+1, -1):
    ORD[sc] = tuple(int(x[1]) for x in T1[(sc, D)][0].split("->"))
print(f"  Umlaufsinn aus T1 (zyklisch ab U0): c>0: {ORD[+1]}, c<0: {ORD[-1]}")
def chain_right(order):
    a, b, c_ = order; return (lambda U: mul(mul(U[a], U[b]), U[c_])), f"((U{a}U{b})U{c_})"      # spaetere von rechts
def chain_left(order):
    a, b, c_ = order; return (lambda U: mul(U[c_], mul(U[b], U[a]))), f"(U{c_}(U{b}U{a}))"      # spaetere von links
CLASS_L = {"((U0U1)U2)", "(U2(U1U0))"}; CLASS_R = {"(U0(U1U2))", "((U2U1)U0)"}
def classify(w): return "links" if w in CLASS_L else "rechts" if w in CLASS_R else "AUSSERHALB der Klassen (links/rechts) aus H422"
T2 = {}
for sc in (+1, -1):
    for nm, mk in (("spaetere von RECHTS (Hauptfall)", chain_right), ("spaetere von LINKS (Gegenprobe)", chain_left)):
        bld, w = mk(ORD[sc])
        print(f"\n  sign(c) = {sc:+d}, {nm}: Wort {w}  [{classify(w)}]")
        for side in ("n3.W",):
            a = analyse(tN, bld, side)
            form = f"psi(delta) = {a['psi0']:.4f} {'+' if a['law']>0 else '-'} delta (mod 180), |Kern| = {a['mag'][0]:.6f}, Rest ausserhalb Kern {a['rest']:.1e}" if a['law'] in (1, -1) else str(a)
            hd = hits_direct(tN, bld, side, 0.01)
            print(f"     kanonisch (e1,e2,e4), {side}: {form}\n       delta in (0,60) mit cos^2 = 1/2 (direkt, Gitter 0.01 + Bisektion): {hd}" + (f"; aus Formel {hits_from_law(a['psi0'], a['law'])}" if a['law'] in (1, -1) else ""))
            for dd in (15, 30, 45):
                v = side_vec(bld(fields_from(np.radians(dd), tN)), n3_of(tN), side); k_ = kernang(v)
                print(f"       delta = {dd} deg: psi = {k_[0]:.4f}, cos^2 = {k_[1]:.6f}, |Kern| = {k_[2]:.5f}")
        cnt = Counter(); nolaw = 0
        for t in NCASES:
            a = analyse(t, bld, "n3.W")
            if a["law"] in (1, -1): cnt[(a["law"], tuple(hits_from_law(a["psi0"], a["law"])))] += 1
            else: nolaw += 1; cnt[("direkt",) + tuple(round(x, 1) for x in hits_direct(t, bld, "n3.W", 0.25))] += 1
        print(f"     alle 1344 (N)-Faelle (n3.W): (Steigung s, Trefferliste) -> Anzahl: {dict(cnt)} (ohne lineares Gesetz: {nolaw})")
        T2[(sc, nm)] = (w, dict(cnt))
print("\n  Kontrolle (G) (kollineare Tripel, kein R4): Kern von n3.W nach Wort (nur Anzahl Faelle mit |Kern| > 1e-9, Trefferlisten):")
for sc in (+1, -1):
    bld, w = chain_right(ORD[sc]); cnt = Counter()
    for t in GCASES[:200]:
        a = analyse(t, bld, "n3.W"); cnt[("law", a["law"]) if a["law"] in (1, -1, "Kern 0") else "sonst"] += 1
    print(f"     sign(c) = {sc:+d}, {w}: {dict(cnt)} (erste 200 von {len(GCASES)})")

# ================================================================= T3
print("\n" + "=" * 110 + "\nT3  Zeitgeordnetes Produkt U(t_k) = exp(t_k c G) U_ref_k, t_k aus theta_k, spaetere rechts\n" + "=" * 110)
print("  U_ref_k = u(thref, n_k) (Phase thref, Richtung n_k). t_k = (theta_k - thref)/omega mod Periode (Fluss von U_ref nach U_k) (omega = -c/2), t_k in [0, 4 pi/|c|).")
print("  Produkt sortiert nach t_k aufsteigend: Fruehestes links, spaeter rechts: ((U_f U_m) U_s). Kontrolle: exp(t_k cG) U_ref_k = U_k.")
def time_word(dl, c, thref, t):
    th = np.array([2 * np.pi * k / 3 - dl for k in range(3)]); om = -c / 2
    tk = np.array([(wrap(th[k] - thref) / om) % (2 * np.pi / abs(om)) for k in range(3)])   # Fluss von U_ref erreicht theta_k nach t_k
    ordr = list(np.argsort(tk))
    Eg = lambda tau: expm(tau * c * Gm)
    Uk = [Eg(tk[k]) @ u(thref, t[k]) for k in range(3)]
    ctrl = max(np.abs(Uk[k] - u(th[k], t[k])).max() for k in range(3))
    W = mul(mul(Uk[ordr[0]], Uk[ordr[1]]), Uk[ordr[2]])
    return ordr, tk, W, ctrl
T3W = {}
for sc in (+1, -1):
    print(f"\n  sign(c) = {sc:+d}")
    for dl_deg in (15, 30, 45):
        dl = np.radians(dl_deg)
        for thref_deg in (0, 40, 100, 200, 300, -15 + 0.0):
            thref = np.radians(thref_deg)
            ordr, tk, W, ctrl = time_word(dl, float(sc), thref, tN)
            w = f"((U{ordr[0]}U{ordr[1]})U{ordr[2]})"; v = mul(n3_of(tN), W); k_ = kernang(v)
            T3W[(sc, dl_deg, thref_deg)] = w
            print(f"    delta={dl_deg:2d}, thref={thref_deg:6.1f} deg: t_k = {fmtl(tk)}, Zeitordnung {ordr}, Wort {w} [{classify(w)}]; Kern psi = {k_[0]:.3f}, cos^2 = {k_[1]:.6f}; Kontrolle U(t_k)=U_k {ctrl:.1e}")
    # thref so gewaehlt, dass U0 zuerst: thref = theta_0 + epsilon in Fluss-Richtung
for sc in (+1, -1):
    ws = Counter(T3W[k] for k in T3W if k[0] == sc)
    wT2 = chain_right(ORD[sc])[1]
    print(f"  sign(c) = {sc:+d}: Woerter ueber alle thref/delta: {dict(ws)}; Wort aus T2 (Start U0): {wT2}; stimmt fuer {ws.get(wT2,0)} von {sum(ws.values())} Wahlen")
print("  Abhaengigkeit von U_ref: Das Wort haengt vom Bezugswinkel thref nur ueber den ANFANG der Zyklik ab (Startfeld = erstes, das thref erreicht); die zyklische Reihenfolge bleibt.")
print("  Weitere Wahl U_ref_k = u(2 pi k/3, n_k) (delta = 0 als Referenz): t_k = delta-Verschiebung gleich fuer alle k ->", end=" ")
for sc in (+1, -1):
    tks = [((-np.radians(15)) / (-sc / 2)) % (4 * np.pi) for k in range(3)]
    print(f"c={sc:+d}: t = {[round(x,4) for x in tks]} (gleich), Zeitordnung leer (Fall degeneriert, ordnet nicht)", end="; ")
print()
# T3-Kontrolle ueber alle Faelle: Start U0 (thref knapp vor theta_0 in Flussrichtung) -> Wort und Vergleich
print("  Alle 1344 Faelle (delta = 15 deg und 30 deg): thref knapp vor theta_0 (U0 zuerst), Zeitordnung und Wort; Vergleich mit T2-Woertern:")
for sc in (+1, -1):
    cnt = Counter()
    for t in NCASES:
        for dl in (D, 0.5):
            thref = -dl + (0.01 if sc > 0 else -0.01)
            ordr, tk, W, ctrl = time_word(dl, float(sc), thref, t)
            cnt[tuple(int(x) for x in ordr)] += 1
            W2 = mul(mul(Uk_ := fields_from(dl, t)[ordr[0]], fields_from(dl, t)[ordr[1]]), fields_from(dl, t)[ordr[2]])
            assert np.abs(W - W2).max() < 1e-9
    print(f"     sign(c) = {sc:+d}: Zeitordnung (U0 zuerst) {dict(cnt)}; T2-Ordnung (T1: Ankunft am Bezugswinkel) {ORD[sc]}; Gegen-Zyklik {ORD[-sc]}")
print("  BEFUND T3 vs T1: Die Ordnung 'Fluss von U_ref nach U_k' (T3) ist die UMGEKEHRTE Zyklik zur 'Ankunft der U_k am Bezugswinkel' (T1/T2) - zwei Lesarten der Uhrzeit t_k.")

# ================================================================= T4
print("\n" + "=" * 110 + "\nT4  Fundstellen (nur Zitate, siehe Anhang aus grep, k655_grep.txt)\n" + "=" * 110)
print("  (Grep wird von der Shell ausgefuehrt und unten an k655_out.txt angehaengt.)")

print("\nZUSAMMENFASSUNG")
for sc in (+1, -1):
    print(f"  sign(c)={sc:+d}: theta {'faellt' if sc>0 else 'steigt'} unter exp(tcG) (Rate -c/2); Umlaufsinn ab U0: {'->'.join('U'+str(k) for k in ORD[sc])}")
    for nm in ("spaetere von RECHTS (Hauptfall)", "spaetere von LINKS (Gegenprobe)"):
        w, cnt = T2[(sc, nm)]
        print(f"     {nm}: Wort {w} [{classify(w)}]; Treffer cos^2=1/2 (Mengen ueber 1344 Faelle): {cnt}")
print("Ende k655.")
