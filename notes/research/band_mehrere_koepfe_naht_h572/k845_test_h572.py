# k845 - Test H572: Band als Spirale mit einfuegender Naht und mehreren Koepfen (Windungen l_k = k + s*c, Zelle = Ganghoehe pi)
# Vorab-Notiz: Vorab_H572_Band_mehrere_Koepfe_Naht.md (vor der Rechnung festgeschrieben, Kriterien unveraendert).
# Aufruf: python3 k845_test_h572.py > k845_out.txt   (keine Dateizugriffe)
import subprocess
import numpy as np
import sympy as sp
import mpmath as mp

mp.mp.dps = 50
PASS = FAIL = 0


def check(name, ok, info=""):
    global PASS, FAIL
    PASS += bool(ok)
    FAIL += (not ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {info}")


def krit(name, ok, info=""):
    print(f"[KRITERIUM {name}] {'erfuellt' if ok else 'nicht erfuellt'} {info}")


try:
    mem = subprocess.run(["free", "-g"], capture_output=True, text=True).stdout.splitlines()[1].split()
    print(f"# RAM vor dem Lauf (free -g): gesamt {mem[1]} GB, frei {mem[3]} GB, verfuegbar {mem[6]} GB")
except Exception as e:
    print("# RAM-Pruefung nicht moeglich:", e)

print("""
=== Gesetzte Details (nicht in der Vorab-Notiz) ===
 G1 Band = eine durchgehende Linie in Zellen; Windung k belegt [X_k, X_k + l_k); Koepfe j >= 1 bewegen sich auf der Linie ohne
    Ruecksicht auf Windungsgrenzen (Fenster darf ueber das Ende einer Windung hinausragen). Linie ist vorab ausreichend lang (0 = leer).
 G2 Raster nur fuer Kopf 0: Zellen [X_k+i, X_k+i+1), i = 0..floor(l_k)-1, dann Teilzelle [X_k+floor(l_k), X_k+l_k) der Laenge frac(l_k)
    (falls > 1e-9). Kopf 0 durchlaeuft alle Zellen aller Windungen in Reihenfolge, ein Schritt je Zelle (Teilzelle = ein Schritt).
    Bei s=+1 hat Windung 1 (l_1 = 0,640) nur eine Teilzelle (keine ganze Zelle); sie wird als erster Schritt durchlaufen.
 G3 Fenster eines Kopfes [a,b) mit Laenge w; linker Nachbar [a-w,a), rechter Nachbar [b,b+w) (gleiche Laenge w wie das Fenster, also bei
    der Teilzelle verkuerzt); Nachbarn links von Position 0 lesen 0 (Linie beginnt bei X_1 = 0, davor leer).
 G4 Kopf j >= 1: Fenster [a_j, a_j+1) mit a_j = a_0 + j*l_k/n, k = Windung, in der Kopf 0 im aktuellen Schritt steht (Fenster Laenge 1).
 G5 Stuetzpunkte: Zelle = nsub = 200 Punkte; Fenstergrenzen auf round(x*nsub) gerundet. Band ist 0/1 (uint8); Fenstermittel >= Schwelle -> Bit.
 G6 Schreiben: Fenster wird mit dem Ergebnisbit von Regel 110 ueberschrieben. Reihenfolge j = 0..n-1, jeder Kopf sieht die Schreibung der vorigen.
 G7 Start: S1 = eine 1 auf [X_4, X_4+1), S2 = 1,1,0,1,0,0 auf je einer Einheitszelle [X_4+i, X_4+i+1) ab X_4 (Einheitsintervalle der Linie,
    nicht an der Teilzelle der Windung 4 ausgerichtet). Referenz (c = 0): X_4 = 6, gleiche Muster.
 G8 H: Windungen 1..Kc-1, Kc = min(Windung von Kopf 0 am Ende im s-Lauf, im Referenzlauf); je Windung k Zellen i = 0..min(floor(l_k), k)-1
    (Zellen, die in beiden Laeufen existieren); Zellenbit = Mittel [X_k+i, X_k+i+1) >= Schwelle; H = abweichende Zellen / verglichene Zellen.
 G9 k_dev = kleinste Windung 1..Kc-1 mit mindestens einer abweichenden verglichenen Zelle (keine: 'keine'; Windungen ohne verglichene Zelle zaehlen nicht).
 G10 Aktivitaet = Zahl der Windungen k mit 0.75*(Kc-1) < k <= Kc-1, deren Zellenbits (Raster, ganze Zellen) mindestens eine 1 tragen, in
    der Form 'x/y' (y = Zahl der Windungen im letzten Viertel); Referenzlauf gleich bewertet.
 G11 Kontrolle: |c'| gleichverteilt in (0,05; 0,45) aus default_rng(572); ein Kontrollwert c' = -|c'| (Vorzeichen wie das wahre c), Lauf s=+1 (l = k - |c'|)
    und s=-1 (l = k + |c'|); das deckt '+-c'' ab ((c'=+x, s) ist (c'=-x, -s)). Bevorzugung = Vorzeichen mit strikt kleinerem H; 'dieselbe einheitliche
    Bevorzugung' = dieselbe Bevorzugung wie in den 18 Laeufen (nur zaehlbar, wenn diese einheitlich ist; sonst werden beide Zahlen berichtet).
 G12 Teil a/b: Gitter k = 1..n; 'k = 4 mod n' bedeutet k = 4 mod n mit Vertreter in 1..n (n=2: k=2, n=3: k=1, n=4: k=4); eindeutiges Minimum mit Toleranz 1e-12.
 G13 Zufallssaat: Teil b und Teil c je ein frisches numpy default_rng(572).
""")

tau0 = -2 * mp.atan(3 / mp.sqrt(2))
c = tau0 / (2 * mp.pi)
cf_ = float(c)
print(f"tau0 = {mp.nstr(tau0, 20)}, c = tau0/(2 pi) = {mp.nstr(c, 20)}")


def dist_int(x):
    return abs(x - mp.nint(x))


# ================================================================ Teil a
print("\n=== Teil a: delta_n(k,s) = frac((k + s c)/n) ===")
ct = sp.cos(-2 * sp.atan(3 / sp.sqrt(2)))
ok_cos = sp.simplify(ct + sp.Rational(7, 11)) == 0
check("a1 cos(tau0) = -7/11 exakt (sympy)", ok_cos, f"cos = {sp.simplify(ct)}")
check("a1b numerisch cos(tau0) = -7/11 (mpmath)", abs(mp.cos(tau0) + mp.mpf(7) / 11) < mp.mpf(10)**-45)
check("a1c Niven: 2 cos(tau0) = -14/11 nicht in {-2,-1,0,1,2} => tau0/pi irrational => c irrational",
      sp.Rational(-14, 11) not in (-2, -1, 0, 1, 2) and sp.simplify(2 * ct + sp.Rational(14, 11)) == 0)
print("   Tabelle delta_n(k,s) (n, k, s=+1, s=-1):")
tab_a = {}
for n in (2, 3, 4):
    for k in range(1, n + 1):
        d = {s: ((k + s * c) / n) % 1 for s in (1, -1)}
        tab_a[(n, k)] = d
        print(f"      n={n} k={k}:  s=+1: {mp.nstr(d[1], 10)}   s=-1: {mp.nstr(d[-1], 10)}")
per_ok = True
for n in range(2, 13):
    for s in (1, -1):
        for k in range(1, 3 * n):
            a1 = ((k + s * c) / n) % 1
            a2 = ((k + n + s * c) / n) % 1
            if abs(a1 - a2) > mp.mpf(10)**-40:
                per_ok = False
check("a2 Periode n in k: delta_n(k+n,s) = delta_n(k,s) (n=2..12, k < 3n, s=+-1)", per_ok)
s_dep = all(abs(tab_a[(n, k)][1] - tab_a[(n, k)][-1]) > mp.mpf(10)**-10 for n in (2, 3, 4) for k in range(1, n + 1))
check("a3 s-Abhaengigkeit: delta_n(k,+1) != delta_n(k,-1) fuer alle n=2,3,4, k=1..n", s_dep)
k_dep = True
for n in (2, 3, 4):
    for s in (1, -1):
        vals = [tab_a[(n, k)][s] for k in range(1, n + 1)]
        for i in range(n):
            for j in range(i + 1, n):
                if abs(vals[i] - vals[j]) < mp.mpf(10)**-10:
                    k_dep = False
check("a4 k mod n-Abhaengigkeit: die n Werte delta_n(k,s), k=1..n, sind je s paarweise verschieden", k_dep)
mind = mp.mpf(10)
arg = None
for n in range(2, 13):
    for k in range(1, 51):
        for s in (1, -1):
            d = ((k + s * c) / n) % 1
            for t in (0, mp.mpf(1) / 4, mp.mpf(1) / 2, mp.mpf(3) / 4):
                v = dist_int(d - t)
                if v < mind:
                    mind, arg = v, (n, k, s, t)
print(f"   Mindestabstand von delta_n(k,s) zu {{0, 1/4, 1/2, 3/4}} (kreisfoermig) ueber n=2..12, k=1..50, s=+-1: {mp.nstr(mind, 8)} bei (n,k,s,t) = "
      f"{(arg[0], arg[1], arg[2], mp.nstr(arg[3], 3))}")
check("a5 nie 0, 1/4, 1/2 (Mindestabstand > 1e-4 numerisch, exakt aus Irrationalitaet von c)", mind > mp.mpf("1e-4") and ok_cos)
krit("H572a", ok_cos and per_ok and s_dep and k_dep and mind > mp.mpf("1e-4"),
     "(Periode n, s- und k mod n-Abhaengigkeit, nie 0/1/4/1/2; zweites Werkzeug: k845b)")

# ================================================================ Teil b
print("\n=== Teil b: D_{n,t}(k,s) = | ||(k+s c)/n|| - t | ===")
TS = [mp.mpf(0), mp.mpf(1) / 4, mp.mpf(1) / 2]
TS_f = [0.0, 0.25, 0.5]
TOL = 1e-12


def tabelle_b(cval, verbose=False, mpmode=False):
    """liefert dict (n,ti) -> (eindeutig_bei_4modn_plus, D_bei_4modn_plus, min, argmin-Liste)."""
    res = {}
    for n in (2, 3, 4):
        kk = 4 % n if 4 % n != 0 else n
        for ti, t in enumerate(TS_f):
            grid = {}
            for k in range(1, n + 1):
                for s in (1, -1):
                    x = (k + s * cval) / n
                    nn = abs(x - round(x))
                    grid[(k, s)] = abs(nn - t)
            vmin = min(grid.values())
            argm = [key for key, v in grid.items() if abs(v - vmin) < TOL]
            res[(n, ti)] = (argm == [(kk, 1)], grid[(kk, 1)], vmin, argm, grid, kk)
    return res


def zaehle(res):
    return sum(1 for v in res.values() if v[0] and v[1] < 0.02)


# exakte (mp) Tabelle fuer den Druck
for n in (2, 3, 4):
    kk = 4 % n if 4 % n != 0 else n
    for ti, t in enumerate(TS):
        grid = {}
        for k in range(1, n + 1):
            for s in (1, -1):
                grid[(k, s)] = abs(dist_int((k + s * c) / n) - t)
        vmin = min(grid.values())
        argm = [key for key, v in grid.items() if abs(v - vmin) < mp.mpf(10)**-30]
        print(f"   n={n}, t={mp.nstr(t, 3)}: " + "; ".join(f"({k},{'+' if s > 0 else '-'}) {mp.nstr(v, 6)}" for (k, s), v in grid.items()))
        print(f"        Minimum {mp.nstr(vmin, 6)} bei {[(k, '+' if s > 0 else '-') for k, s in argm]}, eindeutig: {len(argm) == 1}; "
              f"Punkt (k={kk} = 4 mod {n}, +): D = {mp.nstr(grid[(kk, 1)], 6)}, eindeutiges Minimum dort: {argm == [(kk, 1)]}")
resb = tabelle_b(cf_)
nb = zaehle(resb)
print(f"   Zahl der Ablesungen (n,t) mit eindeutigem Minimum bei (4 mod n, +1) und D < 0,02: {nb} von 9")
# Handwerte
h = {n: dist_int((4 + c) / n) for n in (2, 3, 4)}
check("b1 Handwert ||(4+c)/2|| = 0,1799", abs(h[2] - mp.mpf("0.1799")) < mp.mpf("5e-5"), mp.nstr(h[2], 6))
check("b2 Handwert ||(4+c)/3|| = 0,2134", abs(h[3] - mp.mpf("0.2134")) < mp.mpf("5e-5"), mp.nstr(h[3], 6))
check("b3 Handwert ||(4+c)/4|| = 0,0899", abs(h[4] - mp.mpf("0.0899")) < mp.mpf("5e-5"), mp.nstr(h[4], 6))
allD = [abs(dist_int((4 + c) / n) - t) for n in (2, 3, 4) for t in TS]
d3q = abs(dist_int((4 + c) / 3) - mp.mpf(1) / 4)
check("b4 Handwert 0,0366 (n=3, t=1/4) = kleinster Abstand der neun Ablesungen bei (4 mod n,+1)", abs(d3q - mp.mpf("0.0366")) < mp.mpf("5e-5") and abs(min(allD) - d3q) < mp.mpf(10)**-30,
      f"{mp.nstr(d3q, 6)}, Minimum der neun: {mp.nstr(min(allD), 6)}")
check("b5 n=4, t=0: s=+1 und s=-1 gleicher Abstand |c|/4 = 0,0899 (Gleichstand)",
      abs(abs(dist_int((4 + c) / 4)) - abs(dist_int((4 - c) / 4))) < mp.mpf(10)**-30 and abs(h[4] - abs(c) / 4) < mp.mpf(10)**-30, mp.nstr(abs(c) / 4, 6))
rng = np.random.default_rng(572)
cs = rng.uniform(-0.5, 0.5, 2000)
cnts = np.array([zaehle(tabelle_b(float(cp))) for cp in cs])
pb = float(np.mean(cnts >= nb))
print(f"   Kontrolle: 2000 zufaellige c' in (-1/2,1/2), Saat 572; Verteilung der Trefferzahlen (0..9): "
      f"{np.bincount(cnts, minlength=10).tolist()}; wahres c: {nb}")
print(f"   p_b = Anteil mit Trefferzahl >= {nb}: {pb:.4f}")
b_ok = (nb >= 1) and (pb <= 0.01)
krit("H572b", b_ok, f"(Trefferzahl {nb} von 9 Ablesungen, p_b = {pb:.4f})")

# ================================================================ Teil c
print("\n=== Teil c: Automat, Spirale mit einfuegender Naht, n Koepfe im Abstand l_k/n, Regel 110 ===")
NS = 200
T = 4000
R110 = [(110 >> i) & 1 for i in range(8)]


def zellenliste(cval, s, nsteps):
    """Raster von Kopf 0: Liste (a, b, k, l_k) fuer alle Zellen der Windungen 1.. bis nsteps Zellen; plus X der Windungen."""
    cells = []
    X = 0.0
    k = 0
    Xs = {}
    ls = {}
    while len(cells) < nsteps + 5:
        k += 1
        l = k + s * cval
        Xs[k] = X
        ls[k] = l
        nf = int(np.floor(l + 1e-9))
        for i in range(nf):
            cells.append((X + i, X + i + 1, k))
        if l - nf > 1e-9:
            cells.append((X + nf, X + l, k))
        X += l
    return cells, Xs, ls, k


def lauf(cval, s, n, thr, start, T=T, nsub=NS):
    cells, Xs, ls, Kmax = zellenliste(cval, s, T)
    ext = Xs[Kmax] + ls[Kmax] + 2 * (Kmax + 2) + 10
    band = np.zeros(int(ext * nsub) + 10 * nsub, dtype=np.uint8)
    X4 = Xs[4]
    pat = {"S1": [1], "S2": [1, 1, 0, 1, 0, 0]}[start]
    for j, v in enumerate(pat):
        band[int(round((X4 + j) * nsub)):int(round((X4 + j + 1) * nsub))] = v

    def idx(x):
        i = int(round(x * nsub))
        return i if i > 0 else 0

    def bit(a, b):
        i0, i1 = idx(a), idx(b)
        if i1 <= i0:
            return 0
        return 1 if band[i0:i1].sum() >= thr * (i1 - i0) - 1e-9 else 0

    kend = 1
    for N in range(T):
        a0, b0, kw = cells[N]
        kend = kw
        lk = ls[kw]
        for j in range(n):
            a = a0 + j * lk / n
            b = (b0 if j == 0 else a + 1.0)
            w = b - a
            l_ = bit(a - w, a)
            c_ = bit(a, b)
            r_ = bit(b, b + w)
            v = R110[4 * l_ + 2 * c_ + r_]
            i0, i1 = idx(a), idx(b)
            if i1 > i0:
                band[i0:i1] = v
    return band, Xs, ls, kend


def zellenbits(band, Xs, ls, k, thr, nsub=NS):
    nf = int(np.floor(ls[k] + 1e-9))
    out = []
    for i in range(nf):
        i0 = int(round((Xs[k] + i) * nsub))
        i1 = int(round((Xs[k] + i + 1) * nsub))
        out.append(int(band[i0:i1].sum() >= thr * (i1 - i0) - 1e-9))
    return out


def vergleich(res_s, res_ref, thr):
    band, Xs, ls, ke = res_s
    bandr, Xr, lr, ker = res_ref
    Kc = min(ke, ker)
    tot = dev = 0
    kdev = None
    aktz = []
    for k in range(1, Kc):
        bs = zellenbits(band, Xs, ls, k, thr)
        br = zellenbits(bandr, Xr, lr, k, thr)
        m = min(len(bs), len(br))
        d = sum(1 for i in range(m) if bs[i] != br[i])
        tot += m
        dev += d
        if d > 0 and kdev is None:
            kdev = k
        aktz.append((k, any(bs), any(br)))
    H = dev / tot if tot else float("nan")
    last = [a for a in aktz if a[0] > 0.75 * (Kc - 1)]
    act_s = f"{sum(1 for a in last if a[1])}/{len(last)}"
    act_r = f"{sum(1 for a in last if a[2])}/{len(last)}"
    return H, kdev, act_s, act_r, Kc


THRS = (0.4, 0.5, 0.6)
STARTS = ("S1", "S2")
rows = []
print("   n | Start | Schw | H(+1)  H(-1)  | bevorzugt | k_dev(+1) k_dev(-1) | Akt(+1) Akt(-1) Akt(Ref) | Kc")
refcache = {}
for n in (1, 2, 3, 4):
    for start in STARTS:
        for thr in THRS:
            ref = lauf(0.0, 1, n, thr, start)
            rp = lauf(cf_, +1, n, thr, start)
            rm = lauf(cf_, -1, n, thr, start)
            Hp, kp, ap, arp, Kcp = vergleich(rp, ref, thr)
            Hm, km, am, arm, Kcm = vergleich(rm, ref, thr)
            pref = "+1" if Hp < Hm - 1e-12 else ("-1" if Hm < Hp - 1e-12 else "gleich")
            rows.append(dict(n=n, start=start, thr=thr, Hp=Hp, Hm=Hm, pref=pref, kp=kp, km=km, ap=ap, am=am, ar=arp, arm=arm))
            print(f"   {n} | {start}    | {thr}  | {Hp:.4f} {Hm:.4f} | {pref:7s}   | {str(kp):>4} {str(km):>4}     | {ap:>6} {am:>6} {arp:>6} | {Kcp},{Kcm}")
r18 = [r for r in rows if r["n"] >= 2]
r1 = [r for r in rows if r["n"] == 1]
prefs = [r["pref"] for r in r18]
uni = len(set(prefs)) == 1 and prefs[0] in ("+1", "-1")
print(f"   18 Laeufe n>=2: Bevorzugung +1: {prefs.count('+1')}, -1: {prefs.count('-1')}, gleich: {prefs.count('gleich')}; einheitlich: {uni}")
kdv = [r["kp"] for r in r18]
print(f"   k_dev(+1) in den 18 Laeufen: Verteilung {dict(sorted({str(x): kdv.count(x) for x in set(kdv)}.items()))}")
kdm = [r["km"] for r in r18]
print(f"   k_dev(-1) in den 18 Laeufen: Verteilung {dict(sorted({str(x): kdm.count(x) for x in set(kdm)}.items()))}")
Hs = np.array([[r["Hp"], r["Hm"]] for r in r18])
print(f"   H in den 18 Laeufen: min {Hs.min():.4f}, max {Hs.max():.4f}; Anteil Laeufe mit H=0 (beide Vorzeichen): {np.mean((Hs == 0).all(axis=1)):.3f}")

# Kontrolle
print("\n   Kontrolle: 20 zufaellige |c'| in (0,05; 0,45), Saat 572, n=3, Schwelle 0,5, Start S2; c' = -|c'|, s=+1 (l=k-|c'|), s=-1 (l=k+|c'|)")
rng = np.random.default_rng(572)
cabs = rng.uniform(0.05, 0.45, 20)
ref3 = lauf(0.0, 1, 3, 0.5, "S2")
kct = []
print("   |c'|   | H(+1)  H(-1)  | bevorzugt | k_dev(+1) k_dev(-1)")
for cp in cabs:
    cv = -float(cp)
    rp = lauf(cv, +1, 3, 0.5, "S2")
    rm = lauf(cv, -1, 3, 0.5, "S2")
    Hp, kp, _, _, _ = vergleich(rp, ref3, 0.5)
    Hm, km, _, _, _ = vergleich(rm, ref3, 0.5)
    pref = "+1" if Hp < Hm - 1e-12 else ("-1" if Hm < Hp - 1e-12 else "gleich")
    kct.append((pref, kp, km))
    print(f"   {cp:.4f} | {Hp:.4f} {Hm:.4f} | {pref:7s}   | {str(kp):>4} {str(km):>4}")
cp_plus = sum(1 for p in kct if p[0] == "+1")
cp_minus = sum(1 for p in kct if p[0] == "-1")
print(f"   Kontrolle: Bevorzugung +1 in {cp_plus} von 20, -1 in {cp_minus} von 20, gleich {20 - cp_plus - cp_minus}")
kc4 = sum(1 for p in kct if p[1] == 4)
print(f"   Kontrolle: k_dev(+1) = 4 in {kc4} von 20")
if uni:
    xs = sum(1 for p in kct if p[0] == prefs[0])
else:
    xs = None
print(f"   x (Kontrollen mit derselben einheitlichen Bevorzugung wie die 18 Laeufe): {xs if xs is not None else 'nicht definiert (18 Laeufe nicht einheitlich)'}")
krit("H572c-s", bool(uni and xs is not None and xs <= 2),
     f"(einheitlich in 18: {uni}, Bevorzugung {prefs[0] if uni else '-'}; Kontrolle x = {xs} von 20, noetig <= 2)")
k_all4 = all(r["kp"] == 4 for r in r18)
krit("H572c-k", bool(k_all4 and kc4 <= 2), f"(k_dev(+1) = 4 in allen 18: {k_all4}; Kontrolle {kc4} von 20, noetig <= 2)")

print("\n   Bericht ohne Wertung:")
print("   n = 1 (6 Laeufe):  Start | Schw | H(+1) H(-1) | bevorzugt | k_dev(+1) k_dev(-1) | Akt(+1) Akt(-1) Akt(Ref)")
for r in r1:
    print(f"      {r['start']} | {r['thr']} | {r['Hp']:.4f} {r['Hm']:.4f} | {r['pref']:7s} | {str(r['kp']):>4} {str(r['km']):>4} | {r['ap']:>6} {r['am']:>6} {r['ar']:>6}")
for n in (1, 2, 3, 4):
    rr = [r for r in rows if r["n"] == n]
    print(f"   n={n}: mittleres H(+1) {np.mean([r['Hp'] for r in rr]):.4f}, H(-1) {np.mean([r['Hm'] for r in rr]):.4f}; Bevorzugung +1/-1/gleich: "
          f"{sum(r['pref'] == '+1' for r in rr)}/{sum(r['pref'] == '-1' for r in rr)}/{sum(r['pref'] == 'gleich' for r in rr)}")
r4 = [r for r in rows if r["n"] == 4]
r23 = [r for r in rows if r["n"] in (2, 3)]
print(f"   n=4 gegen n=2,3: Bevorzugung n=4 {[r['pref'] for r in r4]}; n=2,3 {[r['pref'] for r in r23]}")
print(f"   n=4 k_dev(+1) {[r['kp'] for r in r4]}; n=2,3 {[r['kp'] for r in r23]}")
print("   Referenz (c = 0) Aktivitaet je (n, Start, Schwelle) [Windungen mit Einsen im letzten Viertel]:")
for n in (1, 2, 3, 4):
    print(f"      n={n}: " + ", ".join(f"{r['start']}/{r['thr']}: {r['ar']}" for r in rows if r["n"] == n))
check("c0 Kontrolle Determinismus: Wiederholung eines Laufs (n=3, S2, 0,5, s=+1) liefert identisches Band",
      np.array_equal(lauf(cf_, 1, 3, 0.5, "S2")[0], lauf(cf_, 1, 3, 0.5, "S2")[0]))
print(f"\n# Zaehler: PASS {PASS}, FAIL {FAIL}")
