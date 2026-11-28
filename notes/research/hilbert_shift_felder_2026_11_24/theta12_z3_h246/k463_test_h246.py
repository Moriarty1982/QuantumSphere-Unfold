"""k463 (Test H246): theta12-Boden im rein Z3-geladenen Stoerraum G des geladenen Sektors (OP4).
Vorab Vorab_H246_Theta12_Z3.md (1a88c76). Maschinerie k371/k370 unveraendert. Aufruf aus diesem Ordner: python3 k463_test_h246.py > k463_out.txt
"""
import multiprocessing as mp
import numpy as np
from scipy.optimize import brentq, minimize

code = open("../mischung_h175/k371_test_h175.py").read()
ns = {"__name__": "nicht_main"}
exec(code, ns)
DIRS, solve, X_LEP = ns["DIRS"], ns["solve"], ns["X_LEP"]
Nhat, eig_sorted, pmns, z, T = ns["Nhat"], ns["eig_sorted"], ns["pmns"], ns["z"], ns["ns"]["T"]
k370 = ns["ns"]
S12, S12E, S13 = k370["S12"], k370["S12E"], k370["S13"]
x = X_LEP
Un = eig_sorted(Nhat(np.pi / 6 - x, 1))[1]
w = np.exp(2j * np.pi / 3)
ev, V = np.linalg.eig(T)
Tb = np.column_stack([V[:, np.argmin(abs(ev - w ** k))] / np.linalg.norm(V[:, np.argmin(abs(ev - w ** k))]) for k in range(3)])


def W0(D):
    M = Tb.conj().T @ D @ Tb; return float(np.sum(abs(np.diag(M)) ** 2) / np.sum(abs(M) ** 2))


def herm_basis_offdiag():
    B = []
    for i in range(3):
        for j in range(i + 1, 3):
            for typ in ("re", "im"):
                M = np.zeros((3, 3), complex)
                if typ == "re": M[i, j] = M[j, i] = 1
                else: M[i, j] = 1j; M[j, i] = -1j
                D = Tb @ M @ Tb.conj().T; B.append(D / np.linalg.norm(D))
    return B


def orthonormal(mats):
    vecs = np.array([np.concatenate([m.real.ravel(), m.imag.ravel()]) for m in mats])
    q, r = np.linalg.qr(vecs.T); keep = abs(np.diag(r)) > 1e-10
    out = [(c[:9] + 1j * c[9:]).reshape(3, 3) for c in q[:, keep].T]
    return out


G = orthonormal(herm_basis_offdiag())
DL = orthonormal([DIRS[n] for n in DIRS])
G_sym = orthonormal([0.5 * (D + D.T) for D in G]); G_sym = [D for D in G_sym if np.linalg.norm(D) > 1e-9]
G_anti = orthonormal([0.5 * (D - D.T) for D in G]); G_anti = [D for D in G_anti if np.linalg.norm(D) > 1e-9]
Z0 = orthonormal([np.eye(3), T + T.T, 1j * (T - T.T)])


def observe(P):
    s = solve(P, x)
    if s is None: return None
    rho, delta, Ue = s; s12, s23, s13, sd = pmns(Ue, Un)
    return dict(rho=rho, s12=s12, s23=s23, s13=s13, sd=sd)


def pin(P):
    """kleinste kappa > 0 mit sin^2 th13 = S13 entlang P (Frobenius 1)."""
    g = lambda k: (lambda o: o["s13"] - S13 if o else np.nan)(observe(k * P))
    grid = np.linspace(0.0025, 0.3, 30); prev = None
    for k in grid:
        v = g(k)
        if prev is not None and np.isfinite(v) and np.isfinite(prev[1]) and prev[1] * v < 0:
            try:
                kk = brentq(g, prev[0], k, xtol=1e-12); o = observe(kk * P)
                if o and abs(o["s13"] - S13) < 1e-7: o["kappa"] = kk; return o
            except Exception: return None
        prev = (k, v)
    return None


def point(basis, c):
    c = np.asarray(c, float); c = c / np.linalg.norm(c)
    return sum(ci * B for ci, B in zip(c, basis))


def eval_dir(args):
    name, c = args; basis = SPACES[name]; o = pin(point(basis, c))
    return (name, tuple(c), o)


SPACES = {"G": G, "DIRS": DL, "G_sym": G_sym, "G_anti": G_anti}


def ok_full(o): return o is not None and abs(o["rho"] - 1) < 2e-3 and abs(o["sd"]) > 0.99


def ok_mass(o): return o is not None and abs(o["rho"] - 1) < 2e-3


def refine(name, c0, cond):
    basis = SPACES[name]
    def f(c):
        o = pin(point(basis, c)); return o["s12"] if cond(o) else 1.0
    r = minimize(f, c0, method="Nelder-Mead", options={"maxiter": 250, "xatol": 1e-5, "fatol": 1e-7})
    o = pin(point(basis, r.x)); return r.x, o


if __name__ == "__main__":
    rng = np.random.default_rng(463)
    print("=" * 96)
    print("H246 (k463)  theta12-Boden im rein Z3-geladenen Stoerraum G (geladener Sektor)")
    print("=" * 96)
    print(f"dim G = {len(G)};  max W0 ueber Basis G = {max(W0(D) for D in G):.1e};  dim G_sym = {len(G_sym)}, dim G_anti = {len(G_anti)};  dim DIRS = {len(DL)}")
    proj = lambda D, B: np.linalg.norm(D - sum(np.real(np.trace(Bi.conj().T @ D)) * Bi for Bi in B)) / np.linalg.norm(D)
    for n in DIRS:
        print(f"  {n:4s}: W0 = {W0(DIRS[n]):.4f}, Abstand zu G = {proj(DIRS[n], G):.2e}")
    o = pin(DIRS["K-2"] / np.linalg.norm(DIRS["K-2"]))
    print(f"Kontrolle K2 allein (in G): sin^2 th12 = {o['s12']:.5f}, rho = {o['rho']:.5f}, sin d = {o['sd']:+.4f}, kappa = {o['kappa']:.5f}")
    # Klasse-0-Kontrolle
    o0 = observe(0.05 * Z0[1]); print(f"Klasse-0-Kontrolle (diagonal in Ladungsbasis, 0,05*Z0[1]): sin^2 th13 = {o0['s13']:.2e} (bleibt 0)")
    N = 2000
    jobs = []
    for name in ("G", "DIRS", "G_sym", "G_anti"):
        d = len(SPACES[name]); n = N if name in ("G", "DIRS") else 400
        for _ in range(n): jobs.append((name, rng.normal(size=d)))
    with mp.Pool(mp.cpu_count()) as pool:
        res = pool.map(eval_dir, jobs, chunksize=8)
    by = {k: [(c, o) for (n, c, o) in res if n == k and o is not None] for k in SPACES}
    summary = {}
    for name in ("G", "DIRS", "G_sym", "G_anti"):
        L = by[name]; print(f"\n== Raum {name}: {len(L)} Richtungen mit th13 getroffen ==")
        for lab, cond in (("ohne Zwang", lambda o: True), ("Massen (rho=1)", ok_mass), ("Massen + |sin d|>0,99", ok_full)):
            sub = [(c, o) for c, o in L if cond(o)]
            if not sub: print(f"  {lab}: keine"); continue
            c, ob = min(sub, key=lambda t: t[1]["s12"])
            print(f"  {lab}: min sin^2 th12 = {ob['s12']:.5f} ({(ob['s12']-S12)/S12E:+.2f} s), rho = {ob['rho']:.4f}, sin^2 th23 = {ob['s23']:.4f}, |sin d| = {abs(ob['sd']):.4f}  [{len(sub)} Punkte]")
        if name in ("G", "DIRS"):
            sub = sorted([(c, o) for c, o in L if ok_full(o)], key=lambda t: t[1]["s12"])[:10]
            best = None
            for c, ob in sub:
                cx, o2 = refine(name, np.array(c), ok_full)
                if o2 is not None and ok_full(o2) and (best is None or o2["s12"] < best[1]["s12"]): best = (cx, o2)
            if best:
                ob = best[1]; zz = z(ob["s12"], ob["s23"], ob["s13"])
                print(f"  verfeinert (Massen + |sin d|>0,99): sin^2 th12 = {ob['s12']:.5f} ({zz[1]:+.2f} s), sin^2 th23 = {ob['s23']:.4f} ({zz[2]:+.2f} s), "
                      f"th13 {zz[0]:+.2f} s, rho = {ob['rho']:.5f}, sin d = {ob['sd']:+.4f}, kappa = {ob['kappa']:.5f}")
                D = point(SPACES[name], best[0]); print(f"    W0 der besten Stoerung = {W0(D):.2e};  Anteile auf DIRS: " +
                      ", ".join(f"{n} {np.real(np.trace((DIRS[n]/np.linalg.norm(DIRS[n])).conj().T @ D)):+.3f}" for n in DIRS))
                summary[name] = ob
                if name == "G": np.save("k463_best_G.npy", D)
        if name == "G":
            print("  Pareto (Massen erhalten): min sin^2 th12 je |sin d|-Untergrenze")
            for thr in (0.0, 0.5, 0.8, 0.9, 0.95, 0.99):
                sub = [o for c, o in L if ok_mass(o) and abs(o["sd"]) >= thr]
                if sub:
                    ob = min(sub, key=lambda o: o["s12"]); print(f"    |sin d| >= {thr:.2f}: {ob['s12']:.5f} ({(ob['s12']-S12)/S12E:+.2f} s) bei |sin d| = {abs(ob['sd']):.4f}")
    print("\n" + "=" * 96)
    g = summary.get("G")
    if g:
        zz = z(g["s12"], g["s23"], g["s13"])
        verdict = "traegt" if abs(zz[1]) <= 1 and abs(zz[2]) <= 3 else ("traegt teilweise" if g["s12"] <= 0.3185 else "widerlegt")
        print(f"Boden in G (Massen + maximale CP): {g['s12']:.5f} ({zz[1]:+.2f} s);  Urteil nach Vorab: {verdict}")
    if summary.get("DIRS"): print(f"Kontrolle DIRS (gleiche Suche): {summary['DIRS']['s12']:.5f};  H208 (Paare): 0,3155")
