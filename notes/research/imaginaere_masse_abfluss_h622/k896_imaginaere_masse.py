"""k896 (H622): vierter Kanal mit imaginärer Masse als Abfluss.
Aufruf: python k896_imaginaere_masse.py  (schreibt nur auf stdout; Ausgabe nach k896_out.txt umleiten)
Vorab-Notiz: Vorab_H622_Imaginaere_Masse_Abfluss.md (Commit 4a863b7).
Einheiten: omega0 = 1."""
import math, numpy as np, mpmath as mp
from scipy.linalg import eigh
mp.mp.dps = 40
PASS = FAIL = 0
def check(name, ok, info=""):
    global PASS, FAIL
    PASS += ok; FAIL += (not ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {info}")

def Q(w, m2):            # retardiert: sqrt(w^2 - m2 + i0), Hauptzweig nahe der reellen Achse
    return mp.sqrt(w*w - m2 + mp.mpc(0, mp.mpf(10)**-35))

def G(d, w, m2):          # G_d mit endlichem Teil (d=1 exakt, d=3 dim. Reg.)
    q = Q(w, m2)
    if d == 1: return mp.mpc(0, 1)/(2*q)
    if d == 3: return mp.mpc(0, 1)*q/(4*mp.pi)
    raise ValueError

def root(d, g, m2, w0=1):
    f = lambda w: w*w - w0**2 + g*g*G(d, w, m2)
    w = mp.findroot(f, mp.mpc(w0, -0.01))
    return w

def ImG(d, Qv):            # Im G_d = pi S_{d-1} Q^{d-2} / (2 (2pi)^d)
    S = {1: 2, 2: 2*math.pi, 3: 4*math.pi}[d]
    return math.pi*S*Qv**(d-2)/(2*(2*math.pi)**d)

print("== H622a: exakte Wurzeln, imaginäre Masse m^2 = -M^2 (omega0 = 1) ==")
ok_all = True
for d in (1, 3):
    for g in (0.5, 1.0):
        for ratio in (0.1, 0.5, 1, 2, 5):          # omega0/|m|
            M = 1/ratio; w = root(d, g, -M*M)
            lo = g*g*ImG(d, math.sqrt(1+M*M))/2
            print(f"d={d} g={g} w0/|m|={ratio}: omega = {mp.nstr(w,12)}  Gamma/w = {mp.nstr(-w.imag/w.real,10)}  (führend {lo:.10f})")
            ok_all &= (w.imag < 0)
check("a1 Im omega < 0 für alle (d=1,3)", ok_all)
print("-- Kontrolle reelle Masse m^2 = +M^2, omega0 < M --")
ok_c = True
for d in (1, 3):
    for g in (0.5, 1.0):
        for M in (1.5, 2.0, 5.0):
            w = mp.findroot(lambda w: w*w - 1 + g*g*G(d, w, M*M), mp.mpf(0.9))
            print(f"d={d} g={g} M={M}: omega = {mp.nstr(w,14)}")
            ok_c &= abs(w.imag) < mp.mpf(10)**-20
check("a2 Kontrolle: unter der Schwelle Im omega = 0", ok_c)

print("\n== Zeitsimulation d=1 (Spektralmethode, periodische Box) ==")
def build(L, qmax, M, g, cut):
    n = np.arange(0, int(qmax*L/(2*np.pi))+1); q = 2*np.pi*n/L
    keep = q >= M if cut else np.ones_like(q, bool)
    q = q[keep]
    c = np.where(q == 0, 1/np.sqrt(L), np.sqrt(2/L))   # cos-Moden, phi(0) = sum c_k phi_k
    N = len(q)+1
    K = np.zeros((N, N)); K[0, 0] = 1.0
    K[1:, 1:] = np.diag(q**2 - M**2); K[0, 1:] = g*c; K[1:, 0] = g*c
    return K, q
def simulate(L, qmax, M, g, cut, tmax, nt):
    K, q = build(L, qmax, M, g, cut)
    lam, V = eigh(K)
    t = np.linspace(0, tmax, nt)
    X0 = np.zeros(len(K)); X0[0] = 1.0
    a = V.T @ X0
    om = np.sqrt(lam.astype(complex))
    X = (V * a) @ np.cos(np.outer(om, t))          # Positionen
    Vt = (V * a) @ (-(om[:, None])*np.sin(np.outer(om, t)))
    X = X.real; Vt = Vt.real
    E_tot = 0.5*(Vt*Vt).sum(0) + 0.5*(X*(K@X)).sum(0)
    E_x = 0.5*Vt[0]**2 + 0.5*X[0]**2
    return t, E_x, E_tot, lam
def exact_cut(g, M):        # Wurzel mit fehlenden Moden |q|<M (d=1)
    def Gc(w):
        corr = mp.quad(lambda qq: 1/(qq*qq - (w*w+M*M)), [0, M])/mp.pi
        return G(1, w, -M*M) - corr
    return mp.findroot(lambda w: w*w - 1 + g*g*Gc(w), mp.mpc(1, -0.01))
L, qmax = 3000.0, 12.0
for (g, M) in ((0.5, 1.0), (1.0, 1.0), (0.5, 0.5)):
    t, Ex, Et, lam = simulate(L, qmax, M, g, True, 120.0, 2401)
    sel = (t > 20) & (t < 100)
    # Hüllkurve: Energie der Mode, Fit von ln E_x
    slope = np.polyfit(t[sel], np.log(Ex[sel]), 1)[0]
    Gsim = -slope/2
    wc = exact_cut(g, M); wf = root(1, g, -M*M)
    Gc = float(-wc.imag); Gf = float(-wf.imag)
    dE = np.max(np.abs(Et-Et[0]))/Et[0]
    print(f"g={g} |m|={M}: Gamma_sim = {Gsim:.6f}, exakt (Schnitt) = {Gc:.6f}, exakt (voll) = {Gf:.6f}, rel. Abw. Schnitt {abs(Gsim/Gc-1):.4f}, voll {abs(Gsim/Gf-1):.4f}; Energie rel. {dE:.2e}; min Eigenwert {lam.min():.4f}")
    check(f"a3 Simulation trifft exakte Rate (Schnitt) g={g} |m|={M}", abs(Gsim/Gc-1) < 0.05)
    check(f"a4 Energie erhalten g={g} |m|={M}", dE < 1e-6, f"({dE:.1e})")
print("-- ohne Schnitt (b) --")
for (g, M) in ((0.5, 1.0), (0.5, 0.5)):
    K, q = build(L, qmax, M, g, False)
    lam = np.linalg.eigvalsh(K)
    neg = lam[lam < 0]
    rate = math.sqrt(-lam.min())
    print(f"g={g} |m|={M}: {len(neg)} instabile Moden, größte Wachstumsrate {rate:.6f} (|m| = {M})")
    check(f"b1 Wachstumsrate ohne Schnitt ≈ |m| (5 %) g={g} |m|={M}", abs(rate/M-1) < 0.05)
print("b2 (Fundstelle): keine Bestandsstelle legt den Schnitt |q| >= |m| fest -> siehe Ergebnis-Notiz")

print("\n== H622c: Kandidaten gegen Zielwerte ==")
phi = 0.0395773; bsym = 0.5494056; gL = 1.8646998
targets = {"phi": phi, "3phi": 3*phi, "Rest": 0.012376, "beta-1/2": bsym-0.5}
mus = {"1": 1.0, "1/1.344369": 1/1.344369, "beta_sym": bsym, "1/gamma_L": 1/gL}
def ratio(d, g, mu):
    if d == 2: return g*g*ImG(2, 1.0)/2
    w = root(d, g, -mu*mu); return float(-w.imag/w.real)
hits = 0; rows = []
for d in (1, 2, 3):
    for g in (0.5, 1.0):
        for mn, mu in mus.items():
            r = ratio(d, g, mu)
            best = min(targets.items(), key=lambda kv: abs(r/kv[1]-1))
            dev = r/best[1]-1
            h = abs(dev) <= 1e-3; hits += h
            print(f"d={d} g={g} mu={mn:11s}: Gamma/w = {r:.8f}  nächstes Ziel {best[0]:8s} rel. {dev:+.4f} {'TREFFER' if h else ''}")
print(f"Treffer: {hits} von 24 Werten")
# Nullmodell (führende Ordnung; Abweichung zur exakten Wurzel < 1 % hier unerheblich für p)
rng = np.random.default_rng(622); NS = 20000
tv = np.array(list(targets.values()))
cnt = 0; any1 = 0
for s in range(NS):
    gg = rng.uniform(0.25, 1.25, 24); mu = rng.uniform(0.3, 1.5, 24); dd = np.repeat([1, 2, 3], 8)
    Qv = np.sqrt(1+mu*mu)
    r = np.where(dd == 1, gg*gg/(4*Qv), np.where(dd == 2, gg*gg/8, gg*gg*Qv/(8*np.pi)))
    h = (np.abs(r[:, None]/tv[None, :]-1) <= 1e-3).any(axis=1).sum()
    cnt += (h >= max(hits, 1)); any1 += (h >= 1)
p = cnt/NS
print(f"Nullmodell (Saat 622, {NS} Sätze): Anteil mit >= {max(hits,1)} Treffern p = {p:.4f}; mittlere Erwartung je Satz ~ {any1/NS:.4f}")
check("c Treffer und p < 0,01", hits >= 1 and p < 0.01)

print("\n== Vorzeichen der Restgrößen (Nachrechnung, Zusatz ohne Urteil) ==")
pi = math.pi
print(f"3phi = {3*phi:.6f}; pi/4 - 0,679042 (Spin-1-Dreieck) = {pi/4-0.679042:.6f}; Rest = {3*phi-(pi/4-0.679042):+.6f} (Defizit der Bargmann-Phase unter pi/4)")
print(f"delta_e = pi/12 - phi? Baum pi/12 = {pi/12:.6f}, Lepton-Phase liegt um phi = {phi} darunter (Defizit)")
print(f"beta_sym - 1/2 = {bsym-0.5:+.7f} (Überschuss)")
print(f"gamma_M/6 = {0.237532957965921/6:.7f} gegen phi = {phi} (rel. {0.237532957965921/6/phi-1:+.2e}, H102, gesetzt)")
def koide(a, b, c): return (a+b+c)/(math.sqrt(a)+math.sqrt(b)+math.sqrt(c))**2
Kl = koide(0.51099895, 105.6583755, 1776.93)
Ku = koide(2.16, 1273.0, 172570.0); Kd = koide(4.70, 93.5, 4183.0)
print(f"K_Leptonen - 2/3 = {Kl-2/3:+.2e}; K_up - 2/3 = {Ku-2/3:+.4f}; K_down - 2/3 = {Kd-2/3:+.4f} (PDG, gemischte Skalen, nur Vorzeichen belastbar)")
print("D/B - 1 = +0,0085 (aus H196/H199 übernommen, nicht neu gefittet)")
print(f"\nGESAMT: {PASS} PASS, {FAIL} FAIL")
