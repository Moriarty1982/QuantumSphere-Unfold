"""k926 (Test H651): Rest zwischen Zaehlwert und 1/2 ln 3 aus einer relationalen Ablesung.
Vorab: Vorab_H651_Rest_aus_Ablesung.md. Aufruf aus diesem Ordner:  python3 k926_rest_ablesung.py > k926_out.txt
Kein Urteil, nur Zahlen. Teil a verwendet die Turm-Mechanik aus k717 (dort K2) samt k712/k713 (relativ eingebunden)."""
import os, json, time, subprocess
import numpy as np
import mpmath as mp
import sympy as sp

HIER = os.path.dirname(os.path.abspath(__file__))
BASIS = os.path.join(HIER, "..", "hilbert_shift_felder_2026_11_24")
T0 = time.time()
print("=" * 100); print("H651 (k926): Rest zwischen Zaehlwert und 1/2 ln 3 aus einer relationalen Ablesung"); print("=" * 100)
try:
    print("Freier Arbeitsspeicher vor dem Lauf (free -m):")
    print(subprocess.run(["free", "-m"], capture_output=True, text=True).stdout.strip())
except OSError as ex:
    print("free nicht verfuegbar:", ex)

# ---------------------------------------------------------------- Turm-Mechanik aus k712/k713/k717
def _lies(*teile):
    with open(os.path.join(BASIS, *teile)) as fh:
        return fh.read()

exec(_lies("seitentausch_frametausch_h481", "k712_seitentausch_frametausch_h481.py").split("def run(")[0], globals())
exec("def sk_space" + _lies("multiplett_enden_h482", "k713_multiplett_enden_h482.py").split("def sk_space", 1)[1].split("K3 = {}", 1)[0], globals())
x0, xe = sp.symbols('x0 xe')
_k717 = _lies("tiefe_fluss_jb_h486", "k717_tiefe_fluss_jb_h486.py")
exec("def comp_c" + _k717.split("def comp_c", 1)[1].split("def expm_h", 1)[0], globals())
exec("def lin_coeffs" + _k717.split("def lin_coeffs", 1)[1].split("def prop", 1)[0], globals())
mp.mp.dps = 40
np.set_printoptions(precision=10, suppress=True, linewidth=160)

# ---------------------------------------------------------------- gemeinsame Loeser
def reihe(term):
    s = mp.mpf(0); k = 1
    while True:
        t = term(k); s += t
        if k > 5 and t < mp.mpf(10) ** -48:
            return s
        if s > 1000:
            return s
        k += 1

def bisekt(f, lo, hi, n=150):
    flo = f(lo)
    for _ in range(n):
        m = (lo + hi) / 2
        fm = f(m)
        if (fm > 0) == (flo > 0):
            lo, flo = m, fm
        else:
            hi = m
    return (lo + hi) / 2

def M_r(r, a, b):
    a = mp.mpf(a); b = mp.mpf(b)
    if r == "-inf": return min(a, b)
    if r == "+inf": return max(a, b)
    if r == "0": return mp.sqrt(a * b)
    r = mp.mpf(int(r))
    return ((a ** r + b ** r) / 2) ** (1 / r)

def loese_Z(r):
    m1 = M_r(r, 1, 3)
    c = {}
    def ck(k):
        if k not in c: c[k] = M_r(r, k, k + 2) / m1
        return c[k]
    gam = bisekt(lambda g: reihe(lambda k: mp.power(2, 1 - g * ck(k))) - 1, mp.mpf('1.0001'), mp.mpf(8))
    return gam, mp.tanh(mp.acosh(gam) / 2)

def loese_T(r):
    c = {}
    def ck(k):
        if k not in c: c[k] = M_r(r, k, k + 2)
        return c[k]
    return bisekt(lambda e: reihe(lambda k: 2 * mp.exp(-2 * e * ck(k))) - 1, mp.mpf('0.05'), mp.mpf(5))

# ================================================================ K0
print("\n" + "=" * 100 + "\nK0: Kontrollen\n" + "=" * 100)
gam_sym, beta_sym = loese_Z("0")
halb = mp.log(3) / 2
eta_kette = loese_T("-inf")
print(f"gamma_L (Summe 2^(1-gamma c_k) = 1) = {mp.nstr(gam_sym, 30)}")
print(f"beta_sym = {mp.nstr(beta_sym, 30)}")
print(f"halfln3_kette (Summe 2 e^(-2 eta k) = 1) = {mp.nstr(eta_kette, 30)}")
print(f"ln(3)/2 = {mp.nstr(halb, 30)};  Differenz Kette - ln3/2 = {mp.nstr(eta_kette - halb, 5)}")
print(f"Rest beta_sym - 1/2 ln 3 = {mp.nstr(beta_sym - halb, 12)} (relativ {mp.nstr((beta_sym - halb) / beta_sym, 6)})")
k0_ok = abs(gam_sym - mp.mpf('1.8646997646')) < mp.mpf('1e-9') and abs(beta_sym - mp.mpf('0.5494056410')) < mp.mpf('1e-9') and abs(eta_kette - halb) < mp.mpf('1e-30')

# ================================================================ Teil a
print("\n" + "=" * 100 + "\nTeil a: normiertes Uebergangsgewicht q = |<F1,F2>|^2 / (<F1,F1><F2,F2>) im Turm (Raeume W_k, k717 K2)\n" + "=" * 100)
print("Frame-Zustand F_t = Element von W_k mit Kern-Einschraenkung (xe - t x0)^k.")
print("Formen (Fischer, sesquilinear, <x^a,x^b> = a! prod_i eta_i^a_i delta_ab):")
print("  E    : eta = +1 auf allen n Variablen.")
print("  K+   : eta = -1 auf xe, +1 auf x0 und allen uebrigen Richtungen.")
print("  KC   : eta = diag(+1 erste Haelfte, -1 zweite Haelfte) (= Konjugation C aus k712; auf dem Kern diag(1,-1); antikommutiert mit J_B, also schubinvariant).")
print("Vergleich: mit q_E^k bzw. q_K^k (q_K = sech^2-Formel der Vorab-Notiz) und bei K zusaetzlich mit dem Kehrwert q_K^(-k)")
print("  (die Definition <F1,F2>^2/(<F1,F1><F2,F2>) ergibt auf der Kern-Ebene mit diag(1,-1) (1-t1 t2)^2/((1-t1^2)(1-t2^2)), den Kehrwert der Handformel).")
b = float(beta_sym)
PAARE = (("R,M", 0.0, b), ("M,T", b, 1 / b), ("M,P", b, 1.0))

def q_formel(form, t1, t2):
    if form == "E":
        return (1 + t1 * t2) ** 2 / ((1 + t1 ** 2) * (1 + t2 ** 2))
    d = (1 - t1 * t2) ** 2
    if d < 1e-24:
        return None
    return (1 - t1 ** 2) * (1 - t2 ** 2) / d

def gewicht(u, v, w):
    n1 = np.vdot(u, w * u); n2 = np.vdot(v, w * v); s = np.vdot(u, w * v)
    sc = np.sqrt(np.vdot(u, np.abs(w) * u).real * np.vdot(v, np.abs(w) * v).real)
    if abs(n1) < 1e-10 * sc or abs(n2) < 1e-10 * sc:
        return None, n1.real, n2.real, s
    return float((abs(s) ** 2 / (n1 * n2)).real), n1.real, n2.real, s

def fmt(v):
    return "nicht definiert" if v is None else f"{v:+.12f}"

teil_a = []
def zeile(ort, n_, k, paar, form, q, t1, t2, n1, n2, s):
    qf = q_formel("E" if form == "E" else "K", t1, t2)
    soll = None if qf is None else qf ** k
    rest = None if (q is None or soll is None) else abs(q - soll)
    rest_inv = None
    if form != "E" and q is not None and qf is not None and abs(qf) > 1e-12:
        rest_inv = abs(q - qf ** (-k))
    eintrag = dict(ort=ort, n=n_, k=k, paar=paar, form=form, q=q, soll=soll, rest=rest, rest_kehrwert=rest_inv,
                   norm1=n1, norm2=n2, skalar=[s.real, s.imag])
    teil_a.append(eintrag)
    r = "-" if rest is None else f"{rest:.2e}"
    ri = "" if form == "E" else (" ; Rest gegen Kehrwert = " + ("-" if rest_inv is None else f"{rest_inv:.2e}"))
    print(f"  {ort:5s} n={n_} k={k} ({paar}) {form:3s}: q = {fmt(q):>18s} ; Potenzformel = {fmt(soll):>18s} ; Rest = {r}{ri} ; <1,1>={n1:+.6g} <2,2>={n2:+.6g} <1,2>={s.real:+.6g}")

print("\n--- Kontrolle: direkt auf Sym^k(x0,xe) der Kern-Ebene ---")
for k in range(1, 6):
    mons = [(k - i, i) for i in range(k + 1)]
    fac = np.array([factorial(a) * factorial(c) for a, c in mons], float)
    for paar, t1, t2 in PAARE:
        u, v = lin_coeffs(t1, k), lin_coeffs(t2, k)
        for form, w in (("E", fac), ("K", fac * np.array([(-1.0) ** c for a, c in mons]))):
            q, n1, n2, s = gewicht(u, v, w)
            zeile("Kern", 2, k, paar, form, q, t1, t2, n1, n2, s)

print("\n--- Turm: W_k = {f o V_C^-1 : f in S_k} ---")
info = []
for n_, ks in ((4, range(1, 6)), (8, range(1, 4))):
    h = n_ // 2
    d_ = np.ones(n_, dtype=complex); d_[h:] = 1j
    Vin = np.linalg.inv(np.diag(d_))
    for k in ks:
        d = sk_space(n_, k); Ms = d["Ms"]; idx = d["idx"]
        Wk = comp_c(Vin, n_, Ms, idx) @ d["Ck"].astype(complex)
        Pm = np.zeros((k + 1, len(Ms)), dtype=complex)
        for j, i in restr_rows(n_, Ms).items():
            Pm[i, j] = 1.0
        Pw = Pm @ Wk
        sv = np.linalg.svd(Pw, compute_uv=False)
        fac = np.array([np.prod([float(factorial(a)) for a in m]) for m in Ms])
        W = {"E": fac,
             "K+": fac * np.array([(-1.0) ** m[h] for m in Ms]),
             "KC": fac * np.array([(-1.0) ** sum(m[h:]) for m in Ms])}
        def frame(t0):
            tgt = lin_coeffs(t0, k)
            cvec, *_ = np.linalg.lstsq(Pw, tgt, rcond=None)
            F = Wk @ cvec
            return F, np.abs(Pw @ cvec - tgt).max()
        Fs = {t: frame(t) for t in (0.0, b, 1 / b, 1.0)}
        ex = max(v[1] for v in Fs.values())
        aussen = max(np.abs(np.delete(v[0], list(restr_rows(n_, Ms).keys()))).max() for v in Fs.values()) if k > 0 else 0
        im = max(np.abs(v[0].imag).max() for v in Fs.values())
        print(f"\n n={n_}, k={k}: dim W_k = {Wk.shape[1]}, Rang der Kern-Einschraenkung {int((sv > 1e-9).sum())}, Existenz-Rest {ex:.1e}, groesster Koeffizient ausserhalb der Kern-Monome {aussen:.6g}, groesster Imaginaerteil {im:.1e}")
        info.append(dict(n=n_, k=k, dim=Wk.shape[1], aussen=float(aussen)))
        for paar, t1, t2 in PAARE:
            for form in ("E", "K+", "KC"):
                q, n1, n2, s = gewicht(Fs[t1][0], Fs[t2][0], W[form])
                zeile("Turm", n_, k, paar, form, q, t1, t2, n1, n2, s)

print("\nZusammenfassung Teil a (Turm): groesster Rest gegen die Potenzformel der Vorab-Notiz und Zahl der Zeilen mit Rest <= 1e-10")
def bilanz(ort, form, feld):
    z = [e for e in teil_a if e["ort"] == ort and e["form"] == form]
    r = [e[feld] for e in z if e[feld] is not None]
    return len(z), len(r), sum(1 for x in r if x <= 1e-10), (max(r) if r else None)
for ort, forms in (("Kern", ("E", "K")), ("Turm", ("E", "K+", "KC"))):
    for form in forms:
        for feld in ("rest",) + (() if form == "E" else ("rest_kehrwert",)):
            tot, defd, ok, mx = bilanz(ort, form, feld)
            print(f"  {ort} {form:3s} [{feld}]: Zeilen {tot}, vergleichbar {defd}, Rest<=1e-10: {ok}, groesster Rest {mx}")
    
# Potenzform nach Wortlaut: alle Turm-Zeilen (fuer K mindestens eine der zwei Fortsetzungen)
def form_ok(form):
    z = [e for e in teil_a if e["ort"] == "Turm" and e["form"] == form]
    return all(e["rest"] is not None and e["rest"] <= 1e-10 for e in z)
a_E, a_Kp, a_KC = form_ok("E"), form_ok("K+"), form_ok("KC")

# ================================================================ Teil b
print("\n" + "=" * 100 + "\nTeil b: Summe_{k>=1} N q^(p e(k)) = 1, Qi(beta) = q*, beta in (0,1)\n" + "=" * 100)
EXP = {"k": lambda k: mp.mpf(k), "k1": lambda k: mp.mpf(k + 1), "k2": lambda k: mp.mpf(k + 2),
       "w": lambda k: mp.sqrt(k * (k + 2)), "w3": lambda k: mp.sqrt(mp.mpf(k * (k + 2)) / 3)}
ENAME = {"k": "k", "k1": "k+1", "k2": "k+2", "w": "sqrt(k(k+2))", "w3": "sqrt(k(k+2)/3)"}
Q = {1: lambda x: 1 / (1 + x * x), 2: lambda x: x * x / (1 + x * x), 3: lambda x: 4 * x * x / (1 + x * x) ** 2,
     4: lambda x: ((1 - x * x) / (1 + x * x)) ** 2, 5: lambda x: (1 + x) ** 2 / (2 * (1 + x * x)),
     6: lambda x: (1 - x) ** 2 / (2 * (1 + x * x)), 7: lambda x: 1 - x * x, 8: lambda x: x * x,
     9: lambda x: mp.sech(x) ** 2, 10: lambda x: mp.tanh(x) ** 2}
qstern = {}
for N in (1, 2):
    for pn, p in (("12", mp.mpf(1) / 2), ("1", mp.mpf(1))):
        for en, e in EXP.items():
            ek = {}
            def ee(k, e=e, ek=ek):
                if k not in ek: ek[k] = e(k)
                return ek[k]
            q = bisekt(lambda q: reihe(lambda k: N * mp.exp(p * ee(k) * mp.log(q))) - 1, mp.mpf('1e-8'), mp.mpf('0.999'))
            qstern[(N, pn, en)] = q
            rest = reihe(lambda k: N * mp.exp(p * ee(k) * mp.log(q))) - 1
            print(f"  q*(N={N}, p={'1/2' if pn == '12' else '1'}, e={ENAME[en]}) = {mp.nstr(q, 30)}   (Summe-1 = {mp.nstr(rest, 3)})")

bres = []
for i in range(1, 11):
    lo, hi = mp.mpf(0), mp.mpf(1)
    a0, a1 = Q[i](lo), Q[i](hi)
    for (N, pn, en), q in qstern.items():
        name = f"B_Q{i}_N{N}_p{pn}_{en}"
        beta = None
        if min(a0, a1) < q < max(a0, a1):
            beta = bisekt(lambda x: Q[i](x) - q, lo, hi)
        bres.append(dict(name=name, Q=i, N=N, p=pn, e=en, q=q, beta=beta))
sol = sorted([r for r in bres if r["beta"] is not None], key=lambda r: r["beta"])
FA = (mp.mpf('0.549074'), mp.mpf('0.549784'))
TOLS = mp.mpf('2e-5')
def marken(beta):
    m = []
    if FA[0] <= beta <= FA[1]: m.append("Fenster A")
    if abs(beta - beta_sym) <= TOLS: m.append("STRENG beta_sym")
    if abs(beta - halb) <= TOLS: m.append("STRENG ln3/2")
    return ", ".join(m)
print(f"\nKombinationen: {len(bres)}; mit Loesung in (0,1): {len(sol)}; ohne Loesung: {len(bres) - len(sol)}; verschiedene beta (auf 25 Stellen): {len(set(mp.nstr(r['beta'], 25) for r in sol))}")
print("Kontrolle K0b: q = e^(-2 beta), N=2, p=1, e=k: q* =", mp.nstr(qstern[(2, '1', 'k')], 30), "-> beta = -ln(q*)/2 =", mp.nstr(-mp.log(qstern[(2, '1', 'k')]) / 2, 30))
print("\nLoesungen sortiert nach beta:  Name | beta | beta - beta_sym | beta - ln3/2 | Marke")
for r in sol:
    print(f"  {r['name']:18s} {mp.nstr(r['beta'], 20):>24s} {mp.nstr(r['beta'] - beta_sym, 6):>14s} {mp.nstr(r['beta'] - halb, 6):>14s}  {marken(r['beta'])}")
print("\nZeilen fuer den Wertevergleich (nur Loesungen):")
for r in bres:
    if r["beta"] is not None:
        print(f"{r['name']} = {mp.nstr(r['beta'], 25)}")
print("\nOhne Loesung:", " ".join(r["name"] for r in bres if r["beta"] is None))

inA = [r for r in sol if FA[0] <= r["beta"] <= FA[1]]
s_sym = [r for r in sol if abs(r["beta"] - beta_sym) <= TOLS]
s_halb = [r for r in sol if abs(r["beta"] - halb) <= TOLS]
n_dens = sum(1 for r in sol if mp.mpf('0.50') <= r["beta"] <= mp.mpf('0.60'))
dens = mp.mpf(n_dens) / mp.mpf('0.1')
mu_A = dens * (FA[1] - FA[0]); mu_s = dens * mp.mpf('8e-5')
p_A = 1 - mp.exp(-mu_A); p_s = 1 - mp.exp(-mu_s)
print(f"\nIm Fenster A: {len(inA)}: {[r['name'] for r in inA]}")
print(f"Strenge Treffer beta_sym: {len(s_sym)} {[r['name'] for r in s_sym]}; ln3/2: {len(s_halb)} {[r['name'] for r in s_halb]}")
for nm, z in (("beta_sym", beta_sym), ("ln3/2", halb)):
    nah = sorted(sol, key=lambda r: abs(r["beta"] - z))[:5]
    print(f"Naechste Werte zu {nm}: " + "; ".join(f"{r['name']} = {mp.nstr(r['beta'], 12)} (Abstand {mp.nstr(r['beta'] - z, 5)})" for r in nah))
print(f"Werte in [0,50; 0,60]: {n_dens}; lokale Dichte {mp.nstr(dens, 6)} je Einheit")
print(f"erwartet im Fenster A: mu = {mp.nstr(mu_A, 6)}, Poisson-p(>=1) = {mp.nstr(p_A, 6)}")
print(f"erwartet strenge Treffer (Breite 8e-5): mu = {mp.nstr(mu_s, 6)}, Poisson-p(>=1) = {mp.nstr(p_s, 6)}")
b_ok = bool(s_sym or s_halb) and p_s <= mp.mpf('0.01')

# ================================================================ Teil c
print("\n" + "=" * 100 + "\nTeil c: Rest als relationaler Faktor je Spin\n" + "=" * 100)
gW = mp.cosh(2 * mp.atanh(halb))
c3 = {}
def ck3(k):
    if k not in c3: c3[k] = mp.sqrt(mp.mpf(k * (k + 2)) / 3)
    return c3[k]
rho1 = bisekt(lambda r: reihe(lambda k: 2 * mp.power(2, -gW * ck3(k)) * r ** k) - 1, mp.mpf('0.9'), mp.mpf('1.1'))
rho2 = mp.exp(2 * (beta_sym - halb))
print(f"gamma_W = {mp.nstr(gW, 30)}")
print(f"RHO1 = {mp.nstr(rho1, 30)}")
print(f"LN_RHO1 = {mp.nstr(mp.log(rho1), 30)}")
print(f"RHO2 = {mp.nstr(rho2, 30)}")
print(f"LN_RHO2 = {mp.nstr(mp.log(rho2), 30)}")
cres = {}; c_ok = False
for rn, rho in (("rho1", rho1), ("rho2", rho2)):
    lr = mp.log(rho); vgl = []
    for i in range(1, 11):
        for pn, p in (("1/2", mp.mpf(1) / 2), ("1", mp.mpf(1))):
            for sg in (1, -1):
                for bn, bv in (("beta_sym", beta_sym), ("ln3/2", halb)):
                    lq = sg * p * mp.log(Q[i](bv))
                    vgl.append(dict(Q=i, p=pn, vz=sg, beta=bn, ln=lq, rel=abs(lq - lr) / abs(lr)))
    vgl.sort(key=lambda v: v["rel"])
    nt = sum(1 for v in vgl if v["rel"] <= mp.mpf('0.05'))
    c_ok = c_ok or nt > 0
    print(f"{rn}: Vergleiche {len(vgl)}, Treffer (rel <= 0,05): {nt}; kleinster relativer Abstand {mp.nstr(vgl[0]['rel'], 12)} bei Q{vgl[0]['Q']}, p={vgl[0]['p']}, Vorzeichen {vgl[0]['vz']:+d}, beta={vgl[0]['beta']} (ln = {mp.nstr(vgl[0]['ln'], 8)}); kleinstes |ln Qi^(+-p)| = {mp.nstr(min(abs(v['ln']) for v in vgl), 8)}")
    for v in vgl[1:4]:
        print(f"      weiter: {mp.nstr(v['rel'], 10)} bei Q{v['Q']}, p={v['p']}, Vz {v['vz']:+d}, {v['beta']}")
    cres[rn] = dict(wert=mp.nstr(rho, 35), vergleiche=[dict(Q=v["Q"], p=v["p"], vz=v["vz"], beta=v["beta"], ln=mp.nstr(v["ln"], 20), rel=mp.nstr(v["rel"], 20)) for v in vgl])

# ================================================================ Teil d
print("\n" + "=" * 100 + "\nTeil d: Potenzmittel M_r(k,k+2)\n" + "=" * 100)
dres = {}
for r, rn in (("-inf", "mi"), ("-1", "m1"), ("0", "0"), ("1", "1"), ("2", "2"), ("+inf", "pi")):
    gam, bz = loese_Z(r); et = loese_T(r)
    dres[f"D_Z_{rn}"] = bz; dres[f"D_T_{rn}"] = et
    print(f"  r={r:>4}: (Z) gamma = {mp.nstr(gam, 20)}")
for nm, v in dres.items():
    print(f"{nm} = {mp.nstr(v, 25)}")
print("\n  Name | Wert | Abstand zu beta_sym | Abstand zu ln3/2 | Marke")
for nm, v in dres.items():
    print(f"  {nm:8s} {mp.nstr(v, 15):>20s} {mp.nstr(v - beta_sym, 6):>14s} {mp.nstr(v - halb, 6):>14s}  {marken(v)}")
KONTR = {"D_Z_0": beta_sym, "D_T_mi": halb, "D_Z_mi": mp.mpf('0.4757041')}
d_k = (abs(dres["D_Z_0"] - beta_sym) < mp.mpf('1e-25'), abs(dres["D_T_mi"] - halb) < mp.mpf('1e-25'), abs(dres["D_Z_mi"] - mp.mpf('0.4757041')) < mp.mpf('5e-8'))
rest9 = {k_: v for k_, v in dres.items() if k_ not in KONTR}
d_treffer = [k_ for k_, v in rest9.items() if abs(v - beta_sym) <= TOLS or abs(v - halb) <= TOLS]
print(f"uebrige Werte: {len(rest9)}; strenge Treffer: {d_treffer}")

# ================================================================ PASS/FAIL
print("\n" + "=" * 100 + "\nPASS/FAIL (nur Kontrollen und Kriterien nach Wortlaut)\n" + "=" * 100)
pf = lambda x: "PASS" if x else "FAIL"
kern_E = all(e["rest"] is not None and e["rest"] <= 1e-10 for e in teil_a if e["ort"] == "Kern" and e["form"] == "E")
kern_K = all(e["rest"] is not None and e["rest"] <= 1e-10 for e in teil_a if e["ort"] == "Kern" and e["form"] == "K")
print(f"[{pf(k0_ok)}] K0: gamma_L, beta_sym, 1/2 ln 3")
print(f"[{pf(kern_E)}] Kontrolle Kern-Ebene, Form E: q = q_E^k")
print(f"[{pf(kern_K)}] Kontrolle Kern-Ebene, Form K: q = q_K^k (Handformel der Vorab-Notiz)")
print(f"[{pf(all(d_k))}] Kontrollen d: (Z,0)=beta_sym {d_k[0]}, (T,-inf)=ln3/2 {d_k[1]}, (Z,-inf)=0,4757041 {d_k[2]}")
print(f"[{pf(a_E and (a_Kp or a_KC))}] Kriterium a: Potenzform im Turm (E: {a_E}; K+: {a_Kp}; KC: {a_KC})")
print(f"[{pf(b_ok)}] Kriterium b: strenger Treffer mit Poisson-p <= 0,01")
print(f"[{pf(c_ok)}] Kriterium c: Treffer in den je 80 Vergleichen")
print(f"[{pf(bool(d_treffer))}] Kriterium d: strenger Treffer unter den neun uebrigen Werten")

daten = dict(
    K0=dict(gamma_L=mp.nstr(gam_sym, 35), beta_sym=mp.nstr(beta_sym, 35), halfln3=mp.nstr(halb, 35), halfln3_kette=mp.nstr(eta_kette, 35)),
    a=dict(raeume=info, zeilen=teil_a),
    b=dict(qstern={f"N{N}_p{p}_{e}": mp.nstr(q, 35) for (N, p, e), q in qstern.items()},
           werte=[dict(name=r["name"], Q=r["Q"], N=r["N"], p=r["p"], e=r["e"], q=mp.nstr(r["q"], 30), beta=None if r["beta"] is None else mp.nstr(r["beta"], 30)) for r in bres],
           statistik=dict(n_loesungen=len(sol), n_050_060=n_dens, mu_A=mp.nstr(mu_A, 12), p_A=mp.nstr(p_A, 12), mu_streng=mp.nstr(mu_s, 12), p_streng=mp.nstr(p_s, 12))),
    c=cres, d={k_: mp.nstr(v, 35) for k_, v in dres.items()})
with open(os.path.join(HIER, "k926_daten.json"), "w") as fh:
    json.dump(daten, fh, indent=1, ensure_ascii=False)
print(f"\nLaufzeit {time.time() - T0:.1f} s\nEnde k926.")
