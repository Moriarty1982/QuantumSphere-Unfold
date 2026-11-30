"""k529 (Test H305): Geometrie der Abhängigkeitskarte (k525/k526) und Vergleich mit Teichmüller-Räumen.

Koordinaten: x = ln(Eingaben), y = ln(Registerzeilen).  Fisher-Metrik = zurückgezogene Metrik g = E^T W E.
Teile: 1 Numerik-Kontrolle, 2 effektive Dimension (Metriken A, B, C), 3 Zufallskontrolle Dimension,
       4 Gebiet und Krümmung der Untermannigfaltigkeiten S_2, S_3 (Gauß-Gleichung), 5 Zufallskontrolle Krümmung,
       6 H305c (β-Linie und Möbius-Gruppen aus H285), 7 Urteil nach den Kriterien der Vorab-Notiz.
Aufruf: python3 k529_geometrie.py > k529_out.txt      (keine festen absoluten Pfade)
"""
import functools, itertools, json, math, os, sys, time, warnings
from multiprocessing import Pool
import numpy as np
print = functools.partial(print, flush=True)
T0 = time.time()
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "abhaengigkeiten_modellgroessen_k525"))
import k525_modell as M

PAR = list(M.P0); NAMES = list(M.REGISTER); NP_, NR = len(PAR), len(NAMES)
X0 = np.log(np.array([M.P0[k] for k in PAR]))
rng = np.random.default_rng(304)
DATA = [("H15 m_W [GeV]", 80.3625, 0.0077), ("H96 Ω_m", 0.2975, 0.0086), ("Voll sin²θ₁₂", 0.3036, 0.0064),
        ("Voll sin²θ₁₃", 0.02248, 0.00056), ("Voll sin²θ₂₃", 0.470, 0.017), ("H227 m_τ Koide [MeV]", 1776.93, 0.09)]
FREE = ["beta", "K", "lam", "a0"]


def ymap(x, comoving=False):
    """ln(Registerzeilen) als Funktion von ln(Eingaben); comoving: φ als Knoten aus m_e/m_μ und K."""
    p = dict(zip(PAR, np.exp(x)))
    if comoving:
        p["phi"] = M.phi_from_masses(p["me"], p["mmu"], p["K"])
    r_ = M.rows(p); v = np.array([r_[n] for n in NAMES])
    if not np.all(np.isfinite(v)) or np.any(v <= 0):
        raise ValueError("Zeile nicht positiv/endlich")
    return np.log(v)


def jac(f, x, h=1e-4):
    return np.array([(f(x + h * e) - f(x - h * e)) / (2 * h) for e in np.eye(len(x))]).T


def hess(f, x, h):
    """Zweite Ableitungen H[a, i, j] (zentrale Differenzen)."""
    n = len(x); f0 = f(x); I = np.eye(n)
    fp = [f(x + h * I[i]) for i in range(n)]; fm = [f(x - h * I[i]) for i in range(n)]
    H = np.zeros((len(f0), n, n))
    for i in range(n):
        H[:, i, i] = (fp[i] - 2 * f0 + fm[i]) / h ** 2
        for j in range(i):
            H[:, i, j] = H[:, j, i] = (f(x + h * (I[i] + I[j])) - f(x + h * (I[i] - I[j])) - f(x - h * (I[i] - I[j]))
                                       + f(x - h * (I[i] + I[j]))) / (4 * h ** 2)
    T = np.array([(fp[i] - fm[i]) / (2 * h) for i in range(n)]).T
    return T, H


def curvature(T, H):
    """Gauß-Gleichung für eine in R^N eingebettete Fläche: T[a,i] Tangenten, H[a,i,j] zweite Ableitungen."""
    d = T.shape[1]; g = T.T @ T; gi = np.linalg.inv(g)
    Nn = np.eye(T.shape[0]) - T @ gi @ T.T
    II = np.einsum("ab,bij->aij", Nn, H)
    R = np.einsum("aik,ajl->ijkl", II, II) - np.einsum("ail,ajk->ijkl", II, II)
    sec = {(i, j): R[i, j, i, j] / (g[i, i] * g[j, j] - g[i, j] ** 2) for i in range(d) for j in range(i + 1, d)}
    Ric = np.einsum("ik,ijkl->jl", gi, R)
    Lc = np.linalg.cholesky(g); Li = np.linalg.inv(Lc)
    ric_ev = np.sort(np.linalg.eigvalsh(Li @ Ric @ Li.T))
    # Haupt-Schnittkrümmungen (d = 3): K_a = S/2 − r_a
    S = ric_ev.sum()
    return dict(g=g, sec=sec, ric=ric_ev, scalar=S, KG=S / 2 if d == 2 else None)


def dims(lam):
    lam = np.sort(lam)[::-1]; lam = lam[lam > 1e-12 * lam[0]]
    gaps = np.log10(lam[:-1] / lam[1:]) if len(lam) > 1 else np.array([0.0])
    return dict(lam=lam, d_gap=int(np.argmax(gaps)) + 1, gap=float(gaps.max()), PR=float(lam.sum() ** 2 / (lam ** 2).sum()),
                N3=int((lam >= 1e-3 * lam[0]).sum()))


def show(name, D):
    print(f"  {name}: Eigenwerte " + " ".join(f"{v:.3g}" for v in D["lam"]))
    print(f"     d_gap = {D['d_gap']} (Lücke {D['gap']:.2f} Dekaden), Teilnahmezahl PR = {D['PR']:.2f}, N₃ = {D['N3']}")
    g = np.log10(D["lam"][:-1] / D["lam"][1:])
    print("     Lücken (Dekaden): " + " ".join(f"{v:.2f}" for v in g))


print("=" * 110); print("k529  Test H305: Geometrie der Abhängigkeitskarte, Vergleich mit Teichmüller-Räumen"); print("=" * 110)

# ------------------------------------------------------------------------------------------ Teil 1
E = jac(ymap, X0)
ref = np.load(os.path.join(HERE, "..", "abhaengigkeitsnetz_k526", "k526_jacobi_autograd.npy"))
dev = abs(E - ref).max()
print(f"\nTeil 1 Kontrolle: Elastizitätsmatrix (zentrale Differenzen) gegen k526 (Autograd): größte Abweichung {dev:.1e} "
      f"(Schranke 1e-5: {'erfüllt' if dev < 1e-5 else 'NICHT erfüllt'})")
np.save(os.path.join(HERE, "k529_E.npy"), E)

# ------------------------------------------------------------------------------------------ Teil 2
print("\nTeil 2 Effektive Dimension am Registerpunkt")
gA = E.T @ E
lamA, VA = np.linalg.eigh(gA); o = np.argsort(lamA)[::-1]; lamA, VA = lamA[o], VA[:, o]
DA = dims(lamA); show("Metrik A (alle 25 Zeilen, gleiches Gewicht, 13 Eingaben)", DA)
print("     Oberste Eigenrichtungen von A (Anteile der Eingaben, Betrag ≥ 0,05):")
for i in range(6):
    v = VA[:, i] * np.sign(VA[np.argmax(abs(VA[:, i])), i])
    print(f"       v{i + 1} (λ = {lamA[i]:.4g}): " + ", ".join(f"{PAR[j]} {v[j]:+.3f}" for j in np.argsort(-abs(v)) if abs(v[j]) >= 0.05))
y0 = ymap(X0)
idx = [NAMES.index(r[0]) for r in DATA]
wB = np.array([math.exp(y0[i]) / r[2] for i, r in zip(idx, DATA)])          # y/σ je Datenzeile (Modellwert/σ)
EB = E[idx] * wB[:, None]
DB = dims(np.linalg.eigvalsh(EB.T @ EB)); show("Metrik B (sechs Messzeilen mit Messfehler, 13 Eingaben)", DB)
fi = [PAR.index(n) for n in FREE]
fC = lambda z: (ymap(np.concatenate([X0[:0], X0]) + np.bincount(fi, weights=z, minlength=NP_), comoving=True)[idx]) * wB
EC = jac(fC, np.zeros(4))
lamC, VC = np.linalg.eigh(EC.T @ EC); o = np.argsort(lamC)[::-1]; lamC, VC = lamC[o], VC[:, o]
DC = dims(lamC); show("Metrik C (sechs Messzeilen, vier Setzungen β, K, λ, a0; φ läuft mit)", DC)
for i in range(4):
    print(f"       c{i + 1} (λ = {lamC[i]:.4g}): " + ", ".join(f"{FREE[j]} {VC[j, i]:+.3f}" for j in range(4)))

# ------------------------------------------------------------------------------------------ Teil 3
print("\nTeil 3 Zufallskontrolle Dimension (1000 Matrizen, Muster wie E, Nicht-Null-Einträge von E verteilt, Vorzeichen zufällig)")
mask = abs(E) > 1e-9; vals = abs(E[mask])
print(f"  Muster: {mask.sum()} von {mask.size} Einträgen ungleich null")
res = []
for _ in range(1000):
    Z = np.zeros_like(E); Z[mask] = rng.permutation(vals) * rng.choice([-1, 1], mask.sum())
    res.append(dims(np.linalg.eigvalsh(Z.T @ Z)))
dg = np.array([r["d_gap"] for r in res]); gp = np.array([r["gap"] for r in res])
print("  Verteilung d_gap: " + ", ".join(f"{k}: {np.mean(dg == k) * 100:.1f} %" for k in sorted(set(dg))))
print(f"  PR: Median {np.median([r['PR'] for r in res]):.2f} (5–95 %: {np.percentile([r['PR'] for r in res], 5):.2f}–"
      f"{np.percentile([r['PR'] for r in res], 95):.2f});  N₃: Median {np.median([r['N3'] for r in res]):.0f}")
p3 = np.mean((dg == 3) & (gp >= max(DA["gap"], 1.0)))
print(f"  Anteil mit d_gap = 3 und Lücke ≥ max(Lücke von A, 1 Dekade): {p3 * 100:.1f} %")
pA = np.mean((dg == DA["d_gap"]) & (gp >= DA["gap"]))
print(f"  Anteil mit demselben d_gap wie A ({DA['d_gap']}) und mindestens so großer Lücke: {pA * 100:.1f} %")
print(f"  Anteil mit PR ≤ PR von A ({DA['PR']:.2f}): {np.mean(np.array([r['PR'] for r in res]) <= DA['PR']) * 100:.1f} %")

# ------------------------------------------------------------------------------------------ Teil 4
print("\nTeil 4 Krümmung der effektiven Untermannigfaltigkeiten (Metrik A, oberste Eigenrichtungen von g_A am Registerpunkt)")
LADDER = [0.2, 0.1, 0.05, 0.02, 0.01, 0.005, 0.002, 0.001]


def slice_map(V):
    return lambda u: ymap(X0 + V @ np.asarray(u, float))


def ok(f, pts):
    try:
        ys = np.array([f(p) for p in pts])
    except Exception:
        return False
    return True


def axis_L(f, d, i, npts):
    for L in LADDER:
        pts = [np.eye(d)[i] * s for s in np.linspace(-L, L, npts)]
        if ok(f, pts): return L
    return None


def region(f, d, npts):
    """L_i: erst je Achse, dann alle gemeinsam die Leiter hinunter, bis das ganze Gitter (plus Rand für die Differenzen) lösbar ist."""
    La = [axis_L(f, d, i, npts) for i in range(d)]
    k = [LADDER.index(l) for l in La]
    while True:
        L = [LADDER[min(j, len(LADDER) - 1)] for j in k]
        grid = [np.array(u) for u in itertools.product(*[np.linspace(-l, l, npts) for l in L])]
        ext = [np.array(u) for u in itertools.product(*[(-l * 1.02, l * 1.02) for l in L])]
        if ok(f, grid + ext): return La, L, grid
        k = [j + 1 for j in k]


def curv_at(f, u, d, h):
    T, H = hess(lambda du: f(u + du), np.zeros(d), h)
    return curvature(T, H)


def _two(d, u, h1, h2):
    f = slice_map(VA[:, :d]); u = np.array(u)
    return curv_at(f, u, d, h1), curv_at(f, u, d, h2)


OUT = {}
for d, npts in ((2, 7), (3, 5)):
    V = VA[:, :d]; f = slice_map(V)
    La, L, grid = region(f, d, npts)
    ell = [math.sqrt(lamA[i]) * L[i] for i in range(d)]
    print(f"    [Laufzeit bis hier {time.time() - T0:.0f} s]")
    print(f"\n  S_{d}: Achsen-Grenzen {La}, Quader L = {L}; Größe in der Metrik ℓ_i = " + ", ".join(f"{v:.3f}" for v in ell))
    hstep = [min(L) * 0.02, min(L) * 0.01]
    c0 = curv_at(f, np.zeros(d), d, hstep[0]); c0b = curv_at(f, np.zeros(d), d, hstep[1])
    if d == 2:
        print(f"    Registerpunkt: Gauß-Krümmung K_G = {c0['KG']:+.6g} (halbe Schrittweite {c0b['KG']:+.6g})")
    else:
        print(f"    Registerpunkt: Ricci-Eigenwerte {np.array2string(c0['ric'], precision=5)} (halbe Schrittweite "
              f"{np.array2string(c0b['ric'], precision=5)}), Skalarkrümmung {c0['scalar']:+.6g}")
        print("    Schnittkrümmungen der Koordinatenebenen: " + ", ".join(f"K{i + 1}{j + 1} = {v:+.5g}" for (i, j), v in c0["sec"].items()))
        print("    Haupt-Schnittkrümmungen (S/2 − r_a): " + np.array2string(c0["scalar"] / 2 - c0["ric"], precision=5))
    rows_ = []; worst = 0.0
    with Pool(4) as pool:
        both = pool.starmap(_two, [(d, tuple(u), hstep[0], hstep[1]) for u in grid])
    for u, (c, c2) in zip(grid, both):
        a, b = (c["KG"], c2["KG"]) if d == 2 else (c["ric"], c2["ric"])
        err = float(np.max(abs(np.asarray(a) - np.asarray(b)))); scale = float(np.max(abs(np.asarray(a))))
        worst = max(worst, min(err / max(scale, 1e-300), err / 1e-6 * 0.02))
        rows_.append((u, c))
    print(f"    Schrittweitenkontrolle auf dem Gitter: größte Abweichung (relativ bzw. auf 1e-6 absolut bezogen) {worst:.2e} "
          f"(Schranke 2e-2: {'erfüllt' if worst <= 2e-2 else 'NICHT erfüllt'})")
    if d == 2:
        KG = np.array([c["KG"] for _, c in rows_]).reshape(npts, npts)
        print("    Gauß-Krümmung auf dem Gitter (Zeilen u1 von −L1 bis +L1, Spalten u2):")
        for r in KG: print("      " + " ".join(f"{v:+10.4g}" for v in r))
        mean, sd = KG.mean(), KG.std()
        print(f"    Mittel {mean:+.5g}, Standardabweichung {sd:.5g}, Streuung {sd / abs(mean):.3f}; Anteil negativ {np.mean(KG < 0) * 100:.0f} %; "
              f"Bereich [{KG.min():+.4g}; {KG.max():+.4g}]")
        print(f"    |Mittel| · ℓ_max² = {abs(mean) * max(ell) ** 2:.4g}")
        fit = bool(np.all(KG < 0) and sd / abs(mean) <= 0.2 and abs(mean) * max(ell) ** 2 >= 0.1)
        print(f"    Kriterium obere Halbebene (alle negativ, Streuung ≤ 0,2, |Mittel|·ℓ² ≥ 0,1): {'erfüllt' if fit else 'nicht erfüllt'}")
        OUT["S2"] = dict(L=L, ell=ell, KG0=c0["KG"], mean=mean, sd=sd, neg=float(np.mean(KG < 0)), fit=fit, grid=KG.tolist())
    else:
        RIC = np.array([c["ric"] for _, c in rows_])           # aufsteigend: r_min ≤ r_mid ≤ r_max
        print("    Ricci-Eigenwerte auf dem Gitter (125 Punkte): Quantile 0/25/50/75/100 %")
        for a, nm in enumerate(("kleinster", "mittlerer", "größter")):
            print(f"      {nm:10s}: " + " ".join(f"{v:+10.4g}" for v in np.percentile(RIC[:, a], [0, 25, 50, 75, 100])))
        SEC = RIC.sum(1)[:, None] / 2 - RIC
        print(f"    Haupt-Schnittkrümmungen: Anteil Punkte mit allen drei negativ {np.mean(np.all(SEC < 0, 1)) * 100:.0f} %, "
              f"mit allen drei positiv {np.mean(np.all(SEC > 0, 1)) * 100:.0f} %, gemischt {np.mean((SEC.min(1) < 0) & (SEC.max(1) > 0)) * 100:.0f} %")
        # H² × R: Ricci (−κ, −κ, 0)
        kap = -(RIC[:, 0] + RIC[:, 1]) / 2
        pat = (kap > 0) & (abs(RIC[:, 2]) <= 0.1 * kap) & (abs(RIC[:, 0] - RIC[:, 1]) <= 0.2 * kap)
        print(f"    Muster H² × ℝ (|r_max| ≤ 0,1 κ, |r_1 − r_2| ≤ 0,2 κ, κ > 0): an {pat.mean() * 100:.0f} % der Punkte; "
              f"κ Mittel {kap.mean():+.4g}, Streuung {kap.std() / abs(kap.mean()):.3f}, κ·ℓ_max² = {kap.mean() * max(ell) ** 2:.4g}")
        fitHR = bool(pat.all() and kap.std() / abs(kap.mean()) <= 0.2 and kap.mean() * max(ell) ** 2 >= 0.1)
        h3 = np.all(SEC < 0, 1) & ((SEC.max(1) - SEC.min(1)) <= 0.2 * abs(SEC.mean(1)))
        print(f"    Kriterium H² × ℝ: {'erfüllt' if fitHR else 'nicht erfüllt'};  H³ (alle negativ, auf 20 % gleich): an {h3.mean() * 100:.0f} % der Punkte")
        OUT["S3"] = dict(L=L, ell=ell, ric0=c0["ric"].tolist(), fit=fitHR, h3=float(h3.mean()), pat=float(pat.mean()))

# zusätzlich d = d_gap, falls abweichend und ≤ 5
if DA["d_gap"] not in (2, 3) and DA["d_gap"] <= 5:
    d = DA["d_gap"]; f = slice_map(VA[:, :d]); c = curv_at(f, np.zeros(d), d, 2e-3)
    print(f"\n  S_{d} (d = d_gap), Registerpunkt: Schnittkrümmungen der Koordinatenebenen: "
          + ", ".join(f"K{i + 1}{j + 1} = {v:+.4g}" for (i, j), v in c["sec"].items()))
    print(f"    alle ≤ 0: {all(v <= 0 for v in c['sec'].values())}")

# Nebenrechnung: Metrik C, oberste zwei Richtungen
fCs = lambda u: fC(VC[:, :2] @ np.asarray(u, float))
try:
    cC = curv_at(fCs, np.zeros(2), 2, 2e-5); cC2 = curv_at(fCs, np.zeros(2), 2, 1e-5)
    print(f"\n  Nebenrechnung Metrik C, oberste zwei Richtungen, Registerpunkt: K_G = {cC['KG']:+.5g} (halbe Schrittweite {cC2['KG']:+.5g}); "
          f"Metrik-Eigenwerte {lamC[0]:.4g}, {lamC[1]:.4g}")
except Exception as ex:
    print("\n  Nebenrechnung Metrik C gescheitert:", ex)

# ------------------------------------------------------------------------------------------ Teil 5
print("\nTeil 5 Zufallskontrolle Krümmung (500 quadratische Zufallskarten, echtes E, zweite Ableitungen je Zeile auf ihr Muster verteilt)")
_, Hfull = hess(ymap, X0, 2e-3)
tol = 1e-5
iu = np.triu_indices(NP_)
KGr, patr, h3r, negall = [], [], [], []
for _ in range(500):
    Hr = np.zeros_like(Hfull)
    for a in range(NR):
        v = Hfull[a][iu]; m = abs(v) > tol
        w = np.zeros_like(v); w[m] = rng.permutation(abs(v[m])) * rng.choice([-1, 1], m.sum())
        S = np.zeros((NP_, NP_)); S[iu] = w; Hr[a] = S + S.T - np.diag(np.diag(S))
    for d in (2, 3):
        V = VA[:, :d]; c = curvature(E @ V, np.einsum("aij,ik,jl->akl", Hr, V, V))
        if d == 2: KGr.append(c["KG"])
        else:
            r = c["ric"]; kap = -(r[0] + r[1]) / 2; sec = r.sum() / 2 - r
            patr.append(kap > 0 and abs(r[2]) <= 0.1 * kap and abs(r[0] - r[1]) <= 0.2 * kap)
            h3r.append(np.all(sec < 0) and (sec.max() - sec.min()) <= 0.2 * abs(sec.mean())); negall.append(np.all(sec < 0))
KGr = np.array(KGr)
cq2 = curvature(E @ VA[:, :2], np.einsum("aij,ik,jl->akl", Hfull, VA[:, :2], VA[:, :2]))
print(f"  Muster der zweiten Ableitungen: {int((abs(Hfull) > tol).sum())} von {Hfull.size} Einträgen über {tol}")
print(f"  Echte Karte, S_2 aus dem vollen Hesse-Tensor: K_G = {cq2['KG']:+.6g} (Vergleich mit Teil 4: {OUT['S2']['KG0']:+.6g})")
print(f"  Zufall S_2: Anteil K_G < 0: {np.mean(KGr < 0) * 100:.1f} %; Median |K_G| {np.median(abs(KGr)):.4g}; "
      f"Anteil |K_G| ≥ |echt|: {np.mean(abs(KGr) >= abs(cq2['KG'])) * 100:.1f} %")
print(f"  Zufall S_3 am Punkt: Muster H² × ℝ {np.mean(patr) * 100:.1f} %, H³ {np.mean(h3r) * 100:.1f} %, alle Schnittkrümmungen negativ {np.mean(negall) * 100:.1f} %")

# ------------------------------------------------------------------------------------------ Teil 6
print("\nTeil 6 H305c (nicht blind): Linienelement längs β (Zeilen Ω_m, H9, m_W, H102) gegen die drei Möbius-Gruppen aus H285")
rb = [NAMES.index(n) for n in ("H96 Ω_m", "H9 sin²θ₁₂", "H15 m_W [GeV]", "H102 m_τ [MeV]")]
jb = PAR.index("beta")


def ds_dbeta(beta, rows_idx):
    def f(b):
        p = dict(M.P0); p["beta"] = b; gl = M.gamma_L(b)
        v = {"H96 Ω_m": b * b, "H9 sin²θ₁₂": b * b / (1 - M.S13_H9), "H15 m_W [GeV]": p["mZ"] * gl / math.sqrt(1 + gl * gl)}
        th = (math.pi / 4 - M.gamma_M(b) / 2) / 3
        from scipy.optimize import brentq
        r2 = brentq(lambda r: M.ratios_k224(r, th)[0] - p["me"] / p["mmu"], 0.05, 0.999, xtol=1e-16)
        v["H102 m_τ [MeV]"] = M.ratios_k224(r2, th)[2] * p["mmu"]
        return np.log(np.array([v[NAMES[i]] for i in rows_idx]))
    h = 1e-5
    return float(np.linalg.norm((f(beta + h) - f(beta - h)) / (2 * h)))


betas = np.linspace(0.3, 0.8, 11)
for label, rws in (("vier Zeilen", rb), ("ohne H102", rb[:3])):
    try:
        s = np.array([ds_dbeta(b, rws) for b in betas])
    except Exception as ex:
        print(f"  {label}: nicht über den ganzen Bereich lösbar ({ex})"); continue
    print(f"  {label}: ds/dβ bei β = 0,3 … 0,8: " + " ".join(f"{v:.3f}" for v in s))
    for nm, wgt in (("Schub  ds ∝ dβ/(1−β²)", 1 - betas ** 2), ("Drehung ds ∝ dβ/(1+β²)", 1 + betas ** 2), ("Dehnung ds ∝ dβ/β", betas)):
        r = s * wgt; sw = (r.max() - r.min()) / r.mean()
        print(f"     {nm:24s}: Verhältnis {r.min():.3f} … {r.max():.3f}, Schwankung {sw * 100:.1f} % → {'invariant (≤ 10 %)' if sw <= 0.1 else 'nicht invariant'}")

# ------------------------------------------------------------------------------------------ Teil 7
print("\nTeil 7 Urteil nach den Kriterien der Vorab-Notiz")
a_strong = DA["d_gap"] == 3 and DA["gap"] >= 1.0 and p3 <= 0.05
a_weak = DA["d_gap"] in (2, 3) and (DB["d_gap"] in (2, 3) or DC["d_gap"] in (2, 3))
print(f"  H305a stark (d_gap = 3, Lücke ≥ 1 Dekade, Zufall ≤ 5 %): {'erfüllt' if a_strong else 'nicht erfüllt'}; "
      f"schwach (d_gap ∈ {{2,3}} in A und in B oder C): {'erfüllt' if a_weak else 'nicht erfüllt'}  "
      f"[A {DA['d_gap']}, B {DB['d_gap']}, C {DC['d_gap']}]")
dd = DA["d_gap"]
b_fit = OUT["S2"]["fit"] if dd == 2 else OUT["S3"]["fit"] if dd == 3 else False
print(f"  H305b (Kandidat zur Dimension d_gap = {dd}): {'erfüllt' if b_fit else 'nicht erfüllt'}; "
      f"unabhängig von d_gap: S_2 obere Halbebene {'erfüllt' if OUT['S2']['fit'] else 'nicht erfüllt'}, "
      f"S_3 H² × ℝ {'erfüllt' if OUT['S3']['fit'] else 'nicht erfüllt'}")
n = int(a_strong or a_weak) + int(b_fit)
print("  Urteil: " + ("trägt" if (a_strong and b_fit) else "trägt teilweise" if n == 1 or (a_weak and b_fit) else "widerlegt"))
json.dump(dict(lamA=lamA.tolist(), dA=DA["d_gap"], gapA=DA["gap"], PRA=DA["PR"], lamB=DB["lam"].tolist(), lamC=lamC.tolist(),
               S2=OUT["S2"], S3=OUT["S3"]), open(os.path.join(HERE, "k529_out.json"), "w"), indent=1, default=float)
