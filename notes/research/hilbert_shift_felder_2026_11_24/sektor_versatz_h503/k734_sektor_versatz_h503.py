"""k734 (Test H503): Ersetzt ein Versatz der Sektoren gegeneinander die Zeitumkehr, und legt eine gefuehrte Setzung dann "nur Stroeme" fest?
Rechenteil K0-K4 gemaess Vorab_H503.md, OHNE Urteil.
Aufruf aus diesem Ordner: python3 k734_sektor_versatz_h503.py > k734_out.txt 2> k734_err.txt
Bausteine (relative Pfade):
  - k732 (gsym_ausschluss_h501): der Aufbau-Teil vor dem Abschnitt K0 wird unveraendert ausgefuehrt (Ausgabe unterdrueckt): Kopplungen S, T, C (LBAS),
    Eigenbasis des Umlaufs (VB, UN_O), Neutrino-Seite UN, Fit-Funktionen werden unten (K4 von k732) nachgebaut.
  - k525_modell (ueber k732): Cmat, Nhat, eig_sorted, angles, full_model.
  - k729/k510: Sedenionen fuer (b1)/(b2) auf der Algebra-Seite (von Hand uebernommen).
sympy: exakte Rechnung (K1, K2-Formeln, K3 Casimir); numpy/scipy: Zahlen, Scans, Fits.
"""
import io, os, sys, math, itertools, contextlib
import numpy as np
import sympy as sp
from scipy.optimize import least_squares
from scipy.linalg import expm

HERE = os.path.dirname(os.path.abspath(__file__))
K732 = os.path.join(HERE, "..", "gsym_ausschluss_h501", "k732_gsym_ausschluss_h501.py")
_src = open(K732, encoding="utf-8").read()
_cut = _src.index("# ================================================================== K0")
NS = {"__file__": os.path.abspath(K732), "__name__": "k732_aufbau"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(_src[:_cut], K732, "exec"), NS)
km, LBAS, Lval, UN, UN_O, VB, Dm, eb, abc = (NS[k] for k in ("km", "LBAS", "Lval", "UN", "UN_O", "VB", "Dm", "eb", "abc"))
HS, nrm, PHI, P1, ucoord = NS["HS"], NS["nrm"], NS["PHI"], NS["P1"], NS["ucoord"]
MEAS, SG, DCP_MEAS, DCP_LO, DCP_HI = NS["MEAS"], NS["SG"], NS["DCP_MEAS"], NS["DCP_LO"], NS["DCP_HI"]
ME, MMU, MTAU = NS["ME"], NS["MMU"], NS["MTAU"]
uk_dirs = NS["Dd"]
deg, rad = np.degrees, np.radians
np.set_printoptions(linewidth=200, precision=6, suppress=False)
R2, R3 = math.sqrt(2), math.sqrt(3)
def banner(s): print("\n" + "=" * 118 + "\n" + s + "\n" + "=" * 118, flush=True)
print("=" * 118); print("H503 (k734)  Sektor-Versatz D_chi statt Zeitumkehr?  K0-K4 (Rechenteil, ohne Urteil)"); print("=" * 118)

WE = Dm @ VB                       # Eigenbasis des Umlaufs in der Original-Basis; Spalten m = 0, +1, -1
def Dchi(chi): return WE @ np.diag([np.exp(1j * chi), 1, 1]) @ WE.conj().T
def Dgen(a0, ap, am): return WE @ np.diag([np.exp(1j * a0), np.exp(1j * ap), np.exp(1j * am)]) @ WE.conj().T
def ang_diff(x, y, key):
    d = x[key] - y[key]
    return ((d + 180) % 360 - 180) if key == "dcp" else d

# ------------------------------------------------------------------ Fit-Funktionen (wie K4 von k732; Neutrino-Seite als Argument)
def fit_masses(P, start):
    sq = np.sqrt(np.array((ME, MMU, MTAU))); tgt = sq / sq[2]
    f = lambda q: np.sort(abs(np.linalg.eigvalsh(km.Cmat(q[0], q[1]) + P)))
    res = lambda q: (f(q)[:2] / f(q)[2] - tgt[:2]) / tgt[:2]
    r = least_squares(res, start, xtol=1e-15, ftol=1e-15, gtol=1e-15)
    return r.x, np.max(abs(r.fun))
def mixP(P, UNu=None, full=False):
    UNu = UN if UNu is None else UNu
    best = None
    for st in ([1.0, km.START_D], [1.0, km.START_D + 0.3], [1.0, km.START_D - 0.3], [1.0, km.START_D + 0.6], [1.0, km.START_D - 0.6]):
        try: q, err = fit_masses(P, st)
        except Exception: continue
        if best is None or err < best[1]: best = (q, err)
        if err < 1e-9: break
    q, err = best
    if err > 1e-9: return None, q, err
    M = km.Cmat(q[0], q[1]) + P; Ue = km.eig_sorted(M)[1]
    A = km.angles(Ue.conj().T @ UNu)
    return (A, q, err, Ue) if full else (A, q, err)
def sig(A):
    d = {k: (A[k] - MEAS[k]) / SG[k] for k in SG}
    dc = A["dcp"]; d["dcp"] = ((dc - DCP_MEAS) / DCP_HI) if dc >= DCP_MEAS else ((dc - DCP_MEAS) / DCP_LO)
    return d
def row(label, A, q=None):
    d = sig(A)
    print(f"  {label:34s}: s12 {A['s12']:.6f} s13 {A['s13']:.6f} s23 {A['s23']:.6f} dCP {A['dcp']:8.3f} | sigma: s12 {d['s12']:+7.2f} s13 {d['s13']:+7.2f} s23 {d['s23']:+6.2f} dCP {d['dcp']:+6.2f}" + ("" if q is None else f" | rho {q[0]:.6f} de {deg(q[1])%360:.4f}"))
PS = (2 / 3) * Lval(LBAS["S"], ucoord)          # Register-Stoerung P0 (S, +)
Pjs = lambda Z, u: (2 / 3) * Lval(LBAS[Z], u)
SECT = ["s12", "s13", "s23", "dcp"]

# ================================================================== K0
banner("K0  Kontrolle: S, T, C aus H501 (a, b, c in der Eigenbasis m = 0, +, -); Registerwerte der Mischung fuer S")
EXACT_ABC = {"S": (2, 2, 0), "T": (2, -2, 0), "C": (0, 0, 2 * R2 * 1j)}
for k in "STC":
    a, b, c, r = abc(LBAS[k][0] + 1j * LBAS[k][1]); ea, eb_, ec = EXACT_ABC[k]
    print(f"  {k}: (a, b, c) = ({a:.6f}, {b:.6f}, {c:.6f}), Rest ausserhalb {r:.1e};  exakt ({ea}, {eb_}, {ec}): max Abweichung {max(abs(a-ea), abs(b-eb_), abs(c-ec)):.2e}")
print(f"  U = n.L (Original-Basis) hat Eigenwerte {np.round(np.linalg.eigvalsh(UN_O), 12)}; WE^+ U WE - diag(0,1,-1): {np.abs(WE.conj().T @ UN_O @ WE - np.diag([0, 1, -1])).max():.1e}")
print(f"  Eigenvektor m=0 in der Original-Basis: WE[:,0] = {np.round(WE[:,0].real, 6)} (= (1,-1,1)/sqrt3, weil T in der Original-Basis ein vorzeichenbehafteter Zyklus ist; D T D ist der reine Zyklus)")
Afull = km.full_model(km.P0)
Anum, qnum, enum = mixP(PS)
print(f"  Registerwerte (full_model, k525): s12 {Afull['s12']:.6f} s13 {Afull['s13']:.6f} s23 {Afull['s23']:.6f} dCP {Afull['dcp']:.4f}")
print(f"  S-Modell mit Massenfit aus diesem Skript:             s12 {Anum['s12']:.6f} s13 {Anum['s13']:.6f} s23 {Anum['s23']:.6f} dCP {Anum['dcp']:.4f} | rho {qnum[0]:.9f} de {deg(qnum[1])%360:.6f} | Rest zu full_model: {max(abs(Anum[k]-Afull[k]) for k in SECT):.2e}")
print(f"  Registerwerte der Notiz (gedruckt): 0.304046, 0.021797, 0.494488, 101.511  ->  Abweichung (gedruckte Stellen): {max(abs(Afull['s12']-0.304046), abs(Afull['s13']-0.021797), abs(Afull['s23']-0.494488), abs(Afull['dcp']-101.511)/100):.1e}")
print(f"  P0 = (2/3) L_S(Delta o) gegen km-Formel P1: {nrm(PS - P1):.2e}")
print(f"  Isotropie ||L_Z(e_k)|| = 2: " + ", ".join(f"{z}: {[round(nrm(x), 12) for x in LBAS[z]]}" for z in "STC"))

# ================================================================== K1
banner("K1  Verschiebung S <-> T: D_chi = exp(i chi (1 - U^2)) (U = n.L, Eigenwerte 0, +-1)")
print("  --- numerische Eigenschaften von D_chi (Original-Basis) ---")
for chi in (0.3, math.pi / 2, 2.0, math.pi):
    D = Dchi(chi); Dex = expm(1j * chi * (np.eye(3) - UN_O @ UN_O))
    comm = max(nrm(D @ X - X @ D) for X in (km.T.astype(complex), km.T @ km.T, km.Cmat(0.9993, 2.3), UN_O))
    print(f"  chi = {deg(chi):7.2f} Grad: ||D - expm(i chi (1-U^2))|| = {nrm(D - Dex):.1e}; unitaer ||D^+ D - 1|| = {nrm(D.conj().T @ D - np.eye(3)):.1e}; max ||[D, X]|| fuer X in (T, T^2, C(rho,delta), U) = {comm:.1e}")
print("  D_chi = 1 + (e^{i chi} - 1)|0><0| (rein auf m = 0): |<0|0>|-Zeile ||D - (1 + (e^{i chi}-1) w0 w0^T)|| (chi = 0.3): " + f"{nrm(Dchi(0.3) - (np.eye(3) + (np.exp(0.3j)-1) * np.outer(WE[:,0], WE[:,0].conj()))):.1e}")

# ---- exakt (sympy) in der Eigenbasis (0, +, -)
def Aex(a, b, c):
    M = sp.zeros(3, 3); M[1, 0] = a; M[0, 2] = b; M[2, 1] = c; return M
AEX = {"S": Aex(2, 2, 0), "T": Aex(2, -2, 0), "C": Aex(0, 0, 2 * sp.sqrt(2) * sp.I)}
def LEX(Z):
    A = AEX[Z]; return [(A + A.H) / 2, (A - A.H) / (2 * sp.I)]          # L(e1), L(e2) mit L(e1) + i L(e2) = A (Klasse +1)
Uex = sp.diag(0, 1, -1)
print("  --- Kontrolle: exakte Matrizen = numerische LBAS in der Eigenbasis ---")
for Z in "STC":
    r_ = max(np.abs(np.array(LEX(Z)[j].evalf(20).tolist(), dtype=complex) - eb(LBAS[Z][j])).max() for j in range(2))
    print(f"    {Z}: max Abweichung exakt/numerisch {r_:.1e}")
x_, y_ = sp.symbols("x y", real=True)           # z = e^{i chi} = x + i y
Jsym = sp.Matrix(2, 2, lambda i, j: sp.Symbol(f"J{i}{j}", real=True))
def polys_of(M):
    out = []
    for i in range(3):
        for j in range(3):
            e_ = sp.expand(M[i, j]); out += [sp.expand(sp.re(e_)), sp.expand(sp.im(e_))]
    return [e_ for e_ in dict.fromkeys(out) if e_ != 0]
Dx = sp.diag(x_ + sp.I * y_, 1, 1); Dxh = sp.diag(x_ - sp.I * y_, 1, 1)
def solve_shift(Zfrom, Zto):
    Lf, Lt = LEX(Zfrom), LEX(Zto)
    eqs = [x_**2 + y_**2 - 1]
    for j in range(2):
        eqs += polys_of(Dx * Lf[j] * Dxh - sum((Jsym[k, j] * Lt[k] for k in range(2)), sp.zeros(3, 3)))
    unk = [x_, y_] + list(Jsym)
    return sp.solve(eqs, unk, dict=True)
print("\n  --- (1) exakt: D_chi L_S(u) D_chi^+ = L_Z(J u) fuer alle u?  Unbekannte (chi, J), Gleichungen: Real/Imaginaer aller Matrixeintraege fuer u = e1, e2 und x^2 + y^2 = 1 ---")
SOLK1 = {}
for Zto in "TSC":
    sol = solve_shift("S", Zto); SOLK1[Zto] = sol
    print(f"  Ziel L_{Zto}: {len(sol)} reelle Loesung(en) (chi, J):")
    for s_ in sol:
        chi_ = sp.atan2(s_[y_], s_[x_]); print(f"      cos chi = {s_[x_]}, sin chi = {s_[y_]} -> chi = {sp.nsimplify(chi_)} = {float(deg(float(chi_))):.1f} Grad; J = {[[s_[Jsym[0,0]], s_[Jsym[0,1]]], [s_[Jsym[1,0]], s_[Jsym[1,1]]]]}")
    if not sol: print("      keine")
print("  Lesart: Ziel T: chi = +90 Grad mit J = Drehung um +90 Grad bzw. chi = -90 Grad (270) mit J = Drehung um -90 Grad (in den ON-Koordinaten u); Ziel S: chi = 0 (J = 1) und chi = 180 (J = -1); Ziel C: keine.")
print("  Allgemein (Rechnung mit komplexer Koordinate u = u1 + i u2, L(u) = (ubar A + u A^+)/2, A = a|+><0| + b|0><-| + c|-><+|): D A D^+ = (a e^{-i chi}, b e^{+i chi}, c); L_T(Ju) mit J u = p u + q ubar verlangt q = 0 und (a, b)_S e^{-+i chi} = pbar (a, b)_T, also e^{-i chi} = pbar, e^{i chi} = -pbar -> e^{2 i chi} = -1.")

# ---- Zerlegung D_chi L_S D_chi^+ = cos(chi) L_S + sin(chi) L_T o R(90 Grad), exakt
chi = sp.Symbol("chi", real=True)
Dc = sp.diag(sp.exp(sp.I * chi), 1, 1)
LS_, LT_, LC_ = LEX("S"), LEX("T"), LEX("C")
R90 = sp.Matrix([[0, -1], [1, 0]])
for sgn, name in ((1, "R(+90)"), (-1, "R(-90)")):
    res_ = []
    for j in range(2):
        lhs = Dc * LS_[j] * Dc.H
        rhs = sp.cos(chi) * LS_[j] + sp.sin(chi) * sum((sgn * R90[k, j] * LT_[k] for k in range(2)), sp.zeros(3, 3))
        res_.append(sp.simplify((lhs - rhs).applyfunc(lambda t: sp.simplify(sp.expand_complex(t)))))
    print(f"  Zerlegung D L_S(e_j) D^+ - [cos chi L_S(e_j) + sin chi L_T(R e_j)] mit R = {name}: Rest = {[list(r_) for r_ in res_]}")
print("  -> D_chi L_S(u) D_chi^+ = cos(chi) L_S(u) + sin(chi) L_T(R u) fuer alle chi (R = Drehung um +90 Grad, mit der Konvention L(e1) + i L(e2) = A); kein C-Anteil.")
print("     Also liegt das Bild fuer JEDES chi in span{S o J1, T o J2, C o J3} (J1 = cos chi 1, J2 = sin chi R, J3 = 0; Zerlegung eindeutig, da S, T, C als Abbildungen paarweise orthogonal (Gram aus K0 von k732)).")
print("     Im aequivarianten Raum der Zuordnung Z01 (alpha S + beta T + gamma C ohne J): numerischer Rest als Funktion von chi (Frobenius-Abstand des Bildes zum Teilraum span{S,T,C}, Summe ueber u = e1, e2):")
LB = {Z: LBAS[Z] for Z in "STC"}
def dist_to_equiv(chi_):
    D = Dchi(chi_); tot = 0.0; res = []
    for j in range(2):
        Y = D @ LB["S"][j] @ D.conj().T
        coef = [HS(LB[Z][j], Y).real / HS(LB[Z][j], LB[Z][j]).real for Z in "STC"]
        res.append(coef); tot += nrm(Y - sum(c_ * LB[Z][j] for c_, Z in zip(coef, "STC"))) ** 2
    return math.sqrt(tot)
for cd in (0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330):
    print(f"      chi = {cd:3d}: Rest {dist_to_equiv(rad(cd)):.6f}   (erwartet 2 sqrt2 |sin chi| = {2*R2*abs(math.sin(rad(cd))):.6f}); bei chi = 180: Bild = -L_S (Rest {max(nrm(Dchi(math.pi) @ LB['S'][j] @ Dchi(math.pi).conj().T + LB['S'][j]) for j in range(2)):.1e})")
print("  Aequivariante Menge (ohne J): chi in {0, 180 Grad} (chi = 180: P -> -P, eine Ortsspiegelung, vgl. H502).")

print("\n  --- (2) allgemeines diagonales D = diag(e^{i a0}, e^{i a+}, e^{i a-}) (voller unitaerer Kommutant von C0 in der Umlauf-Eigenbasis; globale Phase unerheblich, a0 = 0) ---")
ap_, am_ = sp.symbols("a_p a_m", real=True)
Dg = sp.diag(1, sp.exp(sp.I * ap_), sp.exp(sp.I * am_))
print("  D A D^+ = (a e^{i a+}, b e^{-i a-}, c e^{i(a- - a+)}) fuer A = (a, b, c); L(u) = (ubar A + u A^+)/2.")
print("  Ziel T: (2 e^{i a+}, 2 e^{-i a-}, 0) = pbar (2, -2, 0) -> e^{i a+} = pbar, e^{-i a-} = -pbar -> e^{i(a+ + a-)} = -1; J = Drehung um -a+ (u -> e^{-i a+} u).")
print("  Ziel S (Stabilisator mit J): e^{i a+} = e^{-i a-} -> e^{i(a+ + a-)} = +1; J = Drehung um -a+; mit J = 1 (strikt): a+ = a0 und a- = a0, also D = 1 (mod globaler Phase), sonst a+ = a- = pi: D = diag(1, -1, -1), J = -1.")
print("  Ziel C: A' hat (a', b') != 0, aber C hat nur c: nie erreichbar (Klasse-1-Positionen sind getrennt).")
# numerischer Scan Gitter ueber (a+, a-) mit bestem J (lineare kleinste Quadrate), alle drei Ziele
def best_J_res(Dm_, Zto):
    # minimiere sum_j ||D L_S(e_j) D^+ - sum_k J_kj L_Z(e_k)||^2 ueber reelle J (linear)
    Bm = []; rhs = []
    for j in range(2):
        Y = Dm_ @ LB["S"][j] @ Dm_.conj().T
        for k in range(2):
            pass
    Lz = [eb(LB[Zto][k]) for k in range(2)]; Ls = [eb(LB["S"][j]) for j in range(2)]
    tot = 0.0; Jm = np.zeros((2, 2))
    for j in range(2):
        Y = np.diag(Dm_) @ Ls[j] @ np.diag(Dm_).conj().T
        Amat = np.array([np.concatenate([Lz[k].real.ravel(), Lz[k].imag.ravel()]) for k in range(2)]).T
        yv = np.concatenate([Y.real.ravel(), Y.imag.ravel()])
        sol_, res_, *_ = np.linalg.lstsq(Amat, yv, rcond=None); Jm[:, j] = sol_
        tot += np.linalg.norm(Amat @ sol_ - yv) ** 2
    return math.sqrt(tot), Jm
grid = np.arange(0, 360, 5)
for Zto in "TSC":
    zeros = []
    for a_p in grid:
        for a_m in grid:
            Dd_ = np.array([1, np.exp(1j * rad(a_p)), np.exp(1j * rad(a_m))])
            r_, Jm = best_J_res(Dd_, Zto)
            if r_ < 1e-9: zeros.append((a_p, a_m, Jm))
    cond = {"T": lambda p, m: (p + m) % 360 == 180, "S": lambda p, m: (p + m) % 360 == 0, "C": lambda p, m: False}[Zto]
    ok = all(cond(p, m) for p, m, _ in zeros); n_pred = sum(1 for p in grid for m in grid if cond(p, m))
    print(f"  Gitter (a+, a-) in 5 Grad-Schritten, Ziel L_{Zto}: {len(zeros)} Loesungen (Rest < 1e-9); vorhergesagte Linie a+ + a- = {'180' if Zto=='T' else '0'} (mod 360): {n_pred} Gitterpunkte; alle Loesungen auf der Linie: {ok}" + (f"; Beispiel a+ = {zeros[0][0]}, a- = {zeros[0][1]}, J = {np.round(zeros[0][2], 6).tolist()}" if zeros else ""))
chi_line = [(a_p, 180 - a_p) for a_p in (0, 90, 180)]
print("  Sonderfall D_chi: a+ = a- = 0, a0 = chi -> (a0 = 0, Normierung) a+ = a- = -chi: Summe -2 chi = 180 -> chi = +-90: D_chi liegt auf der Linie bei chi = 90 und 270 (Kontrolle zu (1)).")

print("\n  --- (3) Darstellungen: Casimir der von {L_Z(e1), L_Z(e2), U} erzeugten Lie-Algebra (exakt, sympy) ---")
com = lambda A, B: A * B - B * A
CASI = {}
for Z in "STC":
    L1, L2 = LEX(Z)
    Q = sp.I * com(L1, L2); f_ = sp.simplify(sp.trace(Uex * Q) / sp.trace(Uex * Uex))
    res_f = sp.simplify(Q - f_ * Uex)
    C1 = sp.I * com(Uex, L1); s1 = sp.simplify(sp.trace(L2 * C1) / sp.trace(L2 * L2)); res_s1 = sp.simplify(C1 - s1 * L2)
    C2 = sp.I * com(Uex, L2); s2 = sp.simplify(sp.trace(L1 * C2) / sp.trace(L1 * L1)); res_s2 = sp.simplify(C2 - s2 * L1)
    k2 = sp.simplify(f_ * s1)                                   # Jx = L1/k, Jy = L2/k, Jz = -f U / k^2 mit k^2 = f * s1
    Jx, Jy, Jz = L1 / sp.sqrt(k2), L2 / sp.sqrt(k2), -f_ * Uex / k2
    chk = [sp.simplify(com(Jx, Jy) - sp.I * Jz), sp.simplify(com(Jy, Jz) - sp.I * Jx), sp.simplify(com(Jz, Jx) - sp.I * Jy)]
    Cas = sp.simplify(Jx * Jx + Jy * Jy + Jz * Jz)
    # Dimension der erzeugten Lie-Algebra
    gens = [L1, L2, Uex]; basis = []
    def addv(M):
        v = sp.Matrix([sp.re(M[i, j]) for i in range(3) for j in range(3)] + [sp.im(M[i, j]) for i in range(3) for j in range(3)])
        if sp.Matrix.hstack(*(basis + [v])).rank() > len(basis): basis.append(v); return True
        return False
    for g in gens: addv(g)
    for _ in range(3):
        for A_ in list(gens):
            for B_ in list(gens):
                C_ = com(A_, B_)
                if addv(C_ * sp.I): gens.append(C_ * sp.I)
    CASI[Z] = (f_, s1, k2, Cas)
    ev = {sp.simplify(e_): m_ for e_, m_ in Cas.eigenvals().items()}
    print(f"  {Z}: i[L1,L2] = f U mit f = {f_} (Rest {res_f.norm()}); i[U,L1] = s1 L2 mit s1 = {s1} (Rest {res_s1.norm()}); i[U,L2] = {s2} L1 (Rest {res_s2.norm()}); Normierung Jx = L1/sqrt(k2), k2 = f s1 = {k2}")
    print(f"     su(2)-Relationen [Jx,Jy] = i Jz usw.: Reste {[c_.norm() for c_ in chk]}; Dimension der erzeugten reellen Lie-Algebra: {len(basis)}")
    print(f"     Casimir Jx^2 + Jy^2 + Jz^2 = {Cas.tolist()}; Eigenwerte (mit Vielfachheit): {ev}; Eigenwerte von Jz = -f U / k2: {sorted([sp.simplify(e_) for e_ in (-f_*Uex/k2).eigenvals().keys()])}")
    print(f"     L_Z(e1) hat Eigenwerte {sorted([sp.simplify(e_) for e_ in L1.eigenvals().keys()])}")
print("  Lesart: Casimir j(j+1): S, T: 2 (j = 1, irreduzibel, 3-dim Darstellung); C: 3/4 (zweifach, Spin 1/2) und 0 (einfach): Spin 1/2 plus ein unbeteiligter Zustand m = 0.")
print("  Spur-Invarianten fuer eine u-unabhaengige unitaere Abbildung W mit W L_S(u) W^+ = L_C(J u) (J reell 2x2, beliebig): tr L(Ju)^2 = 4|Ju|^2 verlangt J orthogonal (|det J| = 1); ||[L1,L2]||_F^2:")
for Z in "STC":
    L1, L2 = LEX(Z); print(f"      {Z}: ||[L(e1),L(e2)]||_F^2 = {sp.simplify(sp.trace(com(L1,L2).H * com(L1,L2)))}")
print("     Unter W L_S W^+ = L_C(J .) wuerde ||[L_S(e1),L_S(e2)]||^2 = 8 gleich det(J)^2 * 32 = 32 sein: Widerspruch. Also fuer KEIN J (auch nicht singulaer: tr L(Ju)^2 muss |u|^2 sein) existiert ein W.")
# numerische Gegenprobe: Minimierung ueber W (unitaer) und J
def herm_from(v):
    H = np.zeros((3, 3), complex); idx = 0
    for i in range(3):
        H[i, i] = v[idx]; idx += 1
    for i in range(3):
        for j in range(i + 1, 3):
            H[i, j] = v[idx] + 1j * v[idx + 1]; H[j, i] = np.conj(H[i, j]); idx += 2
    return H
def wres(x, Zto, Jfree=True):
    W = expm(1j * herm_from(x[:9])); Jm = x[9:13].reshape(2, 2); r = []
    for j in range(2):
        d = W @ eb(LB["S"][j]) @ W.conj().T - sum(Jm[k, j] * eb(LB[Zto][k]) for k in range(2))
        r += list(d.real.ravel()) + list(d.imag.ravel())
    return r
rng = np.random.default_rng(734)
for Zto in ("T", "C"):
    best = 1e9
    for _ in range(80):
        r = least_squares(wres, np.concatenate([rng.normal(size=9), rng.normal(size=4)]), args=(Zto,), xtol=1e-14, ftol=1e-14, gtol=1e-14)
        best = min(best, math.sqrt(2 * r.cost))
    print(f"  numerische Gegenprobe (80 Zufallsstarts, W unitaer in U(3), J reell 2x2 frei): kleinster Rest ||W L_S W^+ - L_{Zto}(J .)||_F = {best:.3e}" + ("   (Kontrolle: Ziel T, erwartet 0)" if Zto == "T" else "   (Ziel C, erwartet > 0)"))

# ================================================================== K2
banner("K2  Neutrino-Seite: Mischung (T-Modell) = Mischung (S-Modell mit D_chi^+ U_nu); die gefuehrten Setzungen an der verschobenen Neutrino-Seite")
print("  Aufbau Neutrino-Seite (k525): N^ = Nhat(delta_nu = pi/6 - phi, sb = +1, K = 2/3) = [[1, b, c], [b, 1, -b], [c, -b, 1]] (reell symmetrisch, gleiche Diagonale, Spektrum = Brannen-Wurzeln l_k = 1 + w cos(delta_nu + 2 pi k/3)),")
print("  U_nu = Eigenvektoren von N^, sortiert nach |Eigenwert|. Es gibt auf der Neutrino-Seite KEINEN Zirkulanten; die Massenmatrix der geladenen Seite ist C(rho, delta_e) + P.")
Nh = km.Nhat(math.pi / 6 - PHI, 1, 2.0 / 3.0); bN, cN = Nh[0, 1], Nh[0, 2]
print(f"  Zahlen: b = {bN:.9f}, c = {cN:.9f}; Eigenwerte {np.round(np.linalg.eigvalsh(Nh), 9)}; U_nu - eig_sorted = {nrm(UN - km.eig_sorted(Nh)[1]):.1e}")
print("  Setzungen im Wortlaut (notes/research/Seed_Liste.md, Zeile S11): 'N^ reell aus den Brannen-Wurzeln gebaut' | H173: 'legt mit S3 den Zweig pi/6 - phi fest (H245)'; H413: 'zwei Rollen, Zweig (<=> sigma_Re = sigma_Im) und reelle Form (<=> CP-Bedingung G = 1, wirkt auf theta13, theta23, delta_CP)';")
print("     H173a (Ergebnis_H173): 'Verlangt man fuer das neutrale Feld die Ein-Feld-Form (gleiche Diagonale), ...': N = {{a, b, c}, {b, a, -b}, {c, -b, a}}; H245: 'Re-Sektor: neutrale Form N^ reell (Setzung aus H173)'; S3 (Seed_Liste): 'Baeume pi/6 und pi/12 mit gemeinsamem Versatz'.")
print("\n  --- (a) Identitaet der Mischung: V(P_chi, U_nu) = V(P_S, D_chi^+ U_nu) mit P_chi = D_chi P_S D_chi^+ (Massenfit frei in rho, delta_e) ---")
maxid = 0.0
for cd in (0, 30, 60, 90, 135, 180, 270):
    D = Dchi(rad(cd)); A1, q1, e1 = mixP(D @ PS @ D.conj().T, UN); A2, q2, e2 = mixP(PS, D.conj().T @ UN)
    dd = max(abs(ang_diff(A1, A2, k)) for k in SECT); maxid = max(maxid, dd)
    print(f"    chi = {cd:3d}: P_chi-Modell mit U_nu: s12 {A1['s12']:.9f} s13 {A1['s13']:.9f} s23 {A1['s23']:.9f} dCP {A1['dcp']:.6f} | P_S-Modell mit D^+U_nu: s12 {A2['s12']:.9f} s13 {A2['s13']:.9f} s23 {A2['s23']:.9f} dCP {A2['dcp']:.6f} | max Abw. {dd:.1e}")
print(f"    groesste Abweichung der Identitaet: {maxid:.1e}")
print("\n    T-Modell: Kopplung L_T mit u' = J u (J = R(+90 Grad), chi = 90 Grad): P_T(J Delta u) = D_{90} P_S D_{90}^+ (Rest siehe unten), also Mischung(T mit J Delta u, U_nu) = Mischung(S, D_{90}^+ U_nu).")
chiT = math.pi / 2; D = Dchi(chiT)
Rm90 = np.array([[0.0, -1.0], [1.0, 0.0]])
# numerisches J aus Fit (unabhaengig von der Konvention)
Jfit = np.zeros((2, 2))
for j in range(2):
    Y = D @ LB["S"][j] @ D.conj().T
    for k in range(2): Jfit[k, j] = HS(LB["T"][k], Y).real / HS(LB["T"][k], LB["T"][k]).real
resJ = max(nrm(D @ LB["S"][j] @ D.conj().T - sum(Jfit[k, j] * LB["T"][k] for k in range(2))) for j in range(2))
print(f"    numerisch: J (chi = 90) = {np.round(Jfit, 9).tolist()} (Rest {resJ:.1e}); Delta u = {ucoord}; J Delta u = {Jfit @ ucoord}")
PT_J = Pjs("T", Jfit @ ucoord)
print(f"    ||P_T(J Delta u) - D P_S D^+|| = {nrm(PT_J - D @ PS @ D.conj().T):.1e}")
A1, q1, e1 = mixP(PT_J, UN); A2, q2, e2 = mixP(PS, D.conj().T @ UN)
print(f"    T-Modell (u' = J Delta u), U_nu: s12 {A1['s12']:.9f} s13 {A1['s13']:.9f} s23 {A1['s23']:.9f} dCP {A1['dcp']:.6f}; S-Modell, D^+ U_nu: s12 {A2['s12']:.9f} s13 {A2['s13']:.9f} s23 {A2['s23']:.9f} dCP {A2['dcp']:.6f}; max Abw. {max(abs(ang_diff(A1,A2,k)) for k in SECT):.1e}")
A3, q3, e3 = mixP(Pjs("T", ucoord), UN)
print(f"    Zum Vergleich: T mit u' = Delta u (k732 K4, OHNE Drehung J): s12 {A3['s12']:.6f} s13 {A3['s13']:.6f} s23 {A3['s23']:.6f} dCP {A3['dcp']:.3f} (anders als oben: die 90-Grad-Drehung des Dubletts Delta u ist Teil der Verschiebung).")
print(f"    Drehwinkel des Dubletts Delta u: Richtung {deg(math.atan2(ucoord[1], ucoord[0])):.4f} Grad; J Delta u: {deg(math.atan2((Jfit@ucoord)[1], (Jfit@ucoord)[0])):.4f} Grad")

print("\n  --- (b) Setzungen an M_nu' = D_chi^+ N^ D_chi (exakte Reste als Funktion von chi; sympy) ---")
b_, c_ = sp.symbols("b c", real=True)
Nsp = sp.Matrix([[1, b_, c_], [b_, 1, -b_], [c_, -b_, 1]])
w0 = sp.Matrix([1, -1, 1]) / sp.sqrt(3); P0s = w0 * w0.T                    # |m=0><m=0| in der Original-Basis
zz = sp.exp(sp.I * chi)
Dsp_ = sp.eye(3) + (zz - 1) * P0s; Dsph = sp.eye(3) + (sp.conjugate(zz) - 1) * P0s
Np = (Dsph * Nsp * Dsp_).applyfunc(lambda t: sp.simplify(sp.expand_complex(t)))
print("  w0 = (1,-1,1)/sqrt3 (m = 0 in der Original-Basis).  N^' = D^+ N^ D:")
for i in range(3):
    print("     " + " | ".join(f"{sp.simplify(Np[i,j])}" for j in range(3)))
r_vec = Nsp * w0
ImN = sp.simplify(sp.im(Np[0, 1])), sp.simplify(sp.im(Np[0, 2])), sp.simplify(sp.im(Np[1, 2]))
print(f"  Imaginaerteil: Im N^'_01 = {ImN[0]}, Im N^'_02 = {ImN[1]}, Im N^'_12 = {ImN[2]}  (= sin chi (N^ P0 - P0 N^)_ij)")
imF2 = sp.simplify(2 * (r_vec.dot(r_vec) - (w0.dot(r_vec)) ** 2))
print(f"  (i) N^ reell: ||Im N^'||_F = |sin chi| * sqrt(2 (|N^ w0|^2 - (w0.N^ w0)^2)) = |sin chi| * sqrt({sp.factor(imF2)})")
print(f"      N^ w0 = {sp.simplify(r_vec.T*sp.sqrt(3))}/sqrt3; w0 ist Eigenvektor von N^ nur wenn b = c = 0.")
fIm = sp.lambdify((b_, c_), sp.sqrt(imF2))
print(f"      Zahl am Registerpunkt (b, c) = ({bN:.6f}, {cN:.6f}): ||N^ P0 - P0 N^||_F = {float(fIm(bN, cN)):.6f}; Rest(chi) = {float(fIm(bN, cN)):.6f} |sin chi|")
# (ii) TM1
nu1 = UN[:, 0]
print(f"  (ii) TM1-Form: erste Spalte nu1 von U_nu = {np.round(nu1.real, 6)} (exakt (1,0,1)/sqrt2 fuer alle b, c: N^ (1,0,1) = (1+c)(1,0,1), Eigenwert 1+c = {1+cN:.6f}, kleinster |Eigenwert|)")
wgt = lambda v: np.abs(WE.conj().T @ v) ** 2
print(f"      Gewichte |<m|nu1>|^2 in der Umlauf-Eigenbasis (m = 0, +, -) = {np.round(wgt(nu1), 9)} (= (2/3, 1/6, 1/6), TM1-Betragsform)")
tm_rows = []
for cd in (0, 30, 60, 90, 120, 150, 180):
    v = Dchi(rad(cd)).conj().T @ nu1
    ov = abs(np.vdot(nu1, v)); perp = math.sqrt(max(1 - ov ** 2, 0))
    tm_rows.append((cd, wgt(v), perp, np.abs(v.imag).max() if np.abs(v.real).max() > 1e-9 else 0))
    print(f"      chi = {cd:3d}: Gewichte(D^+ nu1) = {np.round(wgt(v), 9)}; Abstand von D^+ nu1 zum Strahl von nu1 (sin des Winkels) = {perp:.6f} (exakt (2 sqrt2/3)|sin(chi/2)| = {2*R2/3*abs(math.sin(rad(cd)/2)):.6f}); max |Im| von D^+ nu1 (global Phase auf Re(nu1.v)>0 gedreht) = {np.abs((v*np.exp(-1j*np.angle(np.vdot(nu1, v)))).imag).max():.6f}")
print("      -> Betragsform (2/3, 1/6, 1/6): fuer jedes chi erfuellt (D diagonal in der Umlauf-Eigenbasis). Spalte fest (D^+ nu1 parallel nu1) und reell: nur chi = 0 (mod 360).")
# (iii) Spektrum / Zirkulant
ev0 = np.linalg.eigvalsh(Nh)
print("  (iii) delta_nu = pi/6 - phi: das Spektrum von N^' = D^+ N^ D ist das von N^ (unitaere Aehnlichkeit):")
for cd in (30, 90, 180):
    Npn = Dchi(rad(cd)).conj().T @ Nh @ Dchi(rad(cd)); evp = np.sort(np.linalg.eigvals(Npn).real)
    print(f"      chi = {cd:3d}: max |Eigenwert(N^') - Eigenwert(N^)| = {np.abs(evp - ev0).max():.1e}; Hermitizitaet ||N^' - N^'^+|| = {nrm(Npn - Npn.conj().T):.1e}")
print(f"      Brannen-Wurzeln l_k = 1 + w cos(delta_nu + 2 pi k/3): w = sqrt(6K-2) = {km.weight(2/3):.6f}; Eigenwerte N^ = {np.round(ev0, 9)}, Brannen {np.round(np.sort(km.brannen(math.pi/6-PHI, 2/3)), 9)}")
print(f"      Ein Zirkulant C(1, delta) = 1 + (e^{{i delta}} T + h.c.)/sqrt2 vertauscht mit D_chi: max ||[D, C(rho,delta)]|| (chi = 1.0, 20 Zufallswerte) = {max(nrm(Dchi(1.0) @ km.Cmat(r_, d_) - km.Cmat(r_, d_) @ Dchi(1.0)) for r_, d_ in np.random.default_rng(3).uniform(0.2, 1.5, (20, 2))):.1e}; der Neutrino-Seite fehlt ein Zirkulant im Bestand von k525, delta_nu steckt im Spektrum und aendert sich nicht.")
# (iv) Ein-Feld-Form
print("  (iv) Ein-Feld-Form (H173a: gleiche Diagonale, N_01 = -N_12 (b, -b), N_02 = c, reell symmetrisch) fuer N^' = D^+ N^ D, Rest je Teil als Funktion von chi (numerisch am Registerpunkt):")
def form_res(M):
    return dict(real=nrm(M.imag), herm=nrm(M - M.conj().T), diag=max(abs(M[0, 0] - M[1, 1]), abs(M[1, 1] - M[2, 2]), abs(M[0, 0] - M[2, 2])),
                antib=abs(M[0, 1] + M[1, 2]), sym02=abs(M[0, 2] - M[2, 0]))
for cd in (0, 30, 60, 90, 120, 150, 180, 210, 270, 330):
    Mq = Dchi(rad(cd)).conj().T @ Nh @ Dchi(rad(cd)); fr = form_res(Mq)
    print(f"      chi = {cd:3d}: ||Im||={fr['real']:.4f}  Hermitesch {fr['herm']:.1e}  gleiche Diagonale (max Differenz) {fr['diag']:.4f}  |N_01 + N_12| {fr['antib']:.4f}  |N_02 - N_20| {fr['sym02']:.1e}   (Diagonale: {np.round(np.diag(Mq).real, 5)})")
print("      chi = 180: N^' = D_pi N^ D_pi mit D_pi = 1 - 2 w0 w0^T (reell, orthogonal): Matrix:")
print(np.round((Dchi(math.pi).conj().T @ Nh @ Dchi(math.pi)).real, 6))
# Menge der zulaessigen chi
print("\n  --- (c) Menge der chi, fuer die alle Setzungen erfuellt sind ---")
cand = []
for cd in range(0, 360, 1):
    Mq = Dchi(rad(cd)).conj().T @ Nh @ Dchi(rad(cd)); fr = form_res(Mq)
    ok_real = fr["real"] < 1e-9; ok_diag = fr["diag"] < 1e-9; ok_antib = fr["antib"] < 1e-9
    cand.append((cd, ok_real, ok_diag, ok_antib))
print(f"  Gitter 1 Grad: (i) reell: chi in {[c[0] for c in cand if c[1]]}; (iv-a) gleiche Diagonale: chi in {[c[0] for c in cand if c[2]]}; (iv-b) N_01 = -N_12: chi in {[c[0] for c in cand if c[3]]}")
print(f"  alle zugleich: chi in {[c[0] for c in cand if c[1] and c[2] and c[3]]}")
print(f"  Spektrum (iii) und TM1-Betragsform (ii, 1. Teil): fuer alle chi.  Spalte fest (ii, 2. Teil): chi = 0 allein.")
print("\n  --- (d) Kontrolle: D_chi auf BEIDE Sektoren zugleich aendert die Mischung nicht ---")
for cd in (30, 90, 180):
    D = Dchi(rad(cd)); A1, q1, e1 = mixP(D @ PS @ D.conj().T, D @ UN); A0 = Anum
    print(f"    chi = {cd:3d}: max |Delta Winkel| = {max(abs(ang_diff(A1, A0, k)) for k in SECT):.1e}")
print("\n  --- (e) Symmetrien: chi != 0 mit derselben Mischung wie chi = 0 (S-Modell, Neutrino-Seite D_chi^+ U_nu), Gitter 1 Grad; Abstand in Einheiten der Messfehler ---")
ref = Anum; lst = []
for cd in range(0, 360, 1):
    A1, q1, e1 = mixP(PS, Dchi(rad(cd)).conj().T @ UN)
    if A1 is None: lst.append((cd, float("nan"), None)); continue
    lst.append((cd, max(abs(ang_diff(A1, ref, k)) / s_ for k, s_ in (("s12", 1e-3), ("s13", 1e-3), ("s23", 1e-3), ("dcp", 1.0))), A1))
vals = np.array([l[1] for l in lst]); order = np.argsort(np.nan_to_num(vals, nan=1e9))
print("    kleinste Abweichungen (max ueber s12, s13, s23 in 1e-3 und dCP in Grad):")
for i in order[:6]: print(f"      chi = {lst[i][0]:3d}: {vals[i]:.4g}")
loc = [l[0] for i, l in enumerate(lst) if 0 < i < len(lst) - 1 and l[1] <= lst[i-1][1] and l[1] <= lst[i+1][1]]
print(f"    lokale Minima der Abweichung im Gitter: chi = {loc}; Wert der Abweichung dort: {[round(lst[c][1], 4) for c in loc]}")
# Verfeinerung chi in (0, 360): globales Minimum ausser Umgebung 0
def devchi(c):
    A1, _, _ = mixP(PS, Dchi(c).conj().T @ UN); return max(abs(ang_diff(A1, ref, k)) / s_ for k, s_ in (("s12", 1e-3), ("s13", 1e-3), ("s23", 1e-3), ("dcp", 1.0)))
sm = min(((devchi(rad(cd)), cd) for cd in np.arange(10, 351, 0.5)))
print(f"    Minimum ausserhalb (-10, +10) Grad bei 0.5-Grad-Gitter: chi = {sm[1]} Grad, Abweichung {sm[0]:.4g} (gleiche Einheiten); also keine zweite Stelle mit derselben Mischung.")

# ================================================================== K3
banner("K3  Die dritte Gerade C: Blockform, Casimir (K1), Pruefgleichung (b1), Algebra-Seite (b2)")
print("  (a) Blockform unter C: L_C(u) = (ubar A + u A^+)/2 mit A = c |-><+|: wirkt nur auf {|+>, |->}, |0> wird vernichtet (exakt: Spalte/Zeile m = 0 der Matrix A, A^+ ist 0, siehe a, b = 0 in K0).")
P_C = Pjs("C", ucoord)
print(f"      ||P_C w0|| = {np.linalg.norm(P_C @ WE[:,0]):.1e}  (w0 = Eigenvektor m = 0; Original-Basis)")
for Z in "STC":
    Ac_, qc, ec, Uec = mixP(Pjs(Z, ucoord), UN, full=True)
    M_ = km.Cmat(qc[0], qc[1]) + Pjs(Z, ucoord)
    ov = [abs(np.vdot(WE[:, 0], Uec[:, i])) ** 2 for i in range(3)]
    lam0 = 1 + R2 * qc[0] * math.cos(qc[1])
    print(f"      {Z}-Modell (Massenfit): rho {qc[0]:.6f}, delta_e {deg(qc[1])%360:.4f}; Gewicht |<w0|Zustand>|^2 der geladenen Massenzustaende (e, mu, tau) = {np.round(ov, 9)}; Eigenwert von C(rho,delta_e) auf w0: {lam0:.6f}; ||M w0 - lam0 w0|| = {np.linalg.norm(M_ @ WE[:,0] - lam0 * WE[:,0]):.1e}; Eigenwerte (nach |.|) {np.round(np.sort(abs(np.linalg.eigvalsh(M_))), 6)}")
Acs, qcs, ecs, Uecs = mixP(P_C, UN, full=True)
iw = int(np.argmax([abs(np.vdot(WE[:, 0], Uecs[:, i])) ** 2 for i in range(3)]))
print(f"      Folge fuer C: w0 ist exakt Eigenvektor von M = C(rho,delta_e) + P_C; die Massen-Eigenzustand-Nummer (sortiert nach |Eigenwert|: 0 = e, 1 = mu, 2 = tau) ist {iw} = {'e' if iw==0 else ('mu' if iw==1 else 'tau')}.")
Vrow = Uecs.conj().T @ UN
print(f"      Zeile dieses Zustands in V = U_e^+ U_nu: |V|^2 = {np.round(abs(Vrow[iw])**2, 9)}; (2/3, 0.319.., 0.0143..) = Gewichte von w0 in nu1, nu2, nu3: {np.round(abs(WE[:,0].conj() @ UN)**2, 9)} -> sin^2 theta13 = |V_e3|^2 = {abs(Vrow[iw, 2])**2:.6f} (nur wenn der Zustand = e).")
print("      Fuer S und T bleibt kein Eigenvektor exakt unveraendert (m = 0 koppelt: a, b != 0).")

# ---- (b1) Pruefgleichung
print("\n  (b1) Pruefgleichung (H293/H295): Algebra-Seite [sigma Y_e, sigma Y_f] = lambda c sigma (2G) Y_g, Y_ab = 1/2 [U_a, U_b], U_k = u(2 pi k/3 - delta, n_k) (Sedenionen, Euklid-Norm auf R^16);")
print("       Matrixseite (H501 K2 (B-i)): i[P_e, P_f] = lambda' P_g, P_k = L_Z(u_k) + m U (u_k = ON-Koordinaten der k-ten Kopie auf Sigma = 0, ||L(e_k)|| = 2, U = n.L).")
com3 = lambda A, B: A @ B - B @ A
uk = [np.diag([R2, math.sqrt(6)]) @ np.array(NS["pinvD"].tolist(), float)[:, k] for k in range(3)]
def solveB(Z):
    found = []
    for m0 in np.linspace(-2, 2, 9):
        for l0 in np.linspace(-4, 4, 9):
            def resB(x):
                Pk = [Lval(LBAS[Z], u) + x[0] * UN_O for u in uk]; r = []
                for (a_, b2_, c2_) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
                    d = 1j * com3(Pk[a_], Pk[b2_]) - x[1] * Pk[c2_]; r += list(d.real.ravel()) + list(d.imag.ravel())
                return r
            rr = least_squares(resB, [m0, l0], xtol=1e-15, ftol=1e-15, gtol=1e-15)
            if rr.cost < 1e-24 and not any(abs(rr.x[0]-f_[0]) < 1e-7 and abs(rr.x[1]-f_[1]) < 1e-7 for f_ in found): found.append(tuple(rr.x))
    return found
MAT = {}
print("      Matrixseite, Loesungen (m, lambda') und Normen (beide Vorzeichen-Zweige (m, lambda') <-> (-m, -lambda') haben gleiche Normen; Zweig lambda' < 0 gezeigt):")
for Z in "STC":
    fnd = solveB(Z); m_, l_ = [f for f in fnd if f[1] < 0][0]
    Pk = [Lval(LBAS[Z], u) + m_ * UN_O for u in uk]
    nhs = [nrm(P) for P in Pk]; nop = [np.linalg.norm(P, 2) for P in Pk]
    comm_hs = nrm(com3(Pk[0], Pk[1])); comm_op = np.linalg.norm(com3(Pk[0], Pk[1]), 2)
    MAT[Z] = dict(m=m_, lam=l_, nhs=nhs, nop=nop, chs=comm_hs, cop=comm_op, spec=np.round(np.sort(np.linalg.eigvalsh(Pk[0])), 6))
    print(f"        {Z}: Loesungen {[ (round(a,6), round(b,6)) for a,b in fnd]}; Zweig lambda' = {l_:+.6f}, m = {m_:+.6f}; ||P_k||_HS = {np.round(nhs, 6)}, ||P_k||_op = {np.round(nop, 6)}; Eigenwerte von P_0: {MAT[Z]['spec']}; ||[P_0,P_1]||_HS = {comm_hs:.6f}, ||[P_0,P_1]||_op = {comm_op:.6f}")
print("      (exakt: S und T: lambda' = -+sqrt2, m = +-sqrt(2/3); C: lambda' = -+2 sqrt2, m = +-sqrt(2/3); ||P_k||_HS = 2 in allen drei Faellen; alles aus K2 von k732, sympy)")
# Normierungsunabhaengige Groesse r = ||[P_e,P_f]|| / (||P_e|| ||P_f||) = |lambda'| / ||P||  (gleiche Norm der drei Kanten)
# Algebra-Seite (Sedenionen, wie k510/k729)
def conj16(x): y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj16(d), b), mul_rek(d, a) + mul_rek(b, conj16(c))])
def basis16(i): v = np.zeros(16); v[i] = 1.0; return v
E16 = [basis16(i) for i in range(16)]
TT = np.array([[mul_rek(E16[i], E16[j]) for j in range(16)] for i in range(16)])
def mul16(x, y): return np.tensordot(x, TT, 1).T @ y
def Lm16(x): return np.tensordot(x, TT, 1).T
def Rm16(x): return np.einsum('ijk,j->ki', TT, x)
def u16(th, q): return np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]])
G16 = -0.5 * Lm16(E16[8]) - Rm16(E16[8])
def jab(a, b):
    M = np.zeros((3, 3), complex); M[a, b] = 1j; M[b, a] = -1j; return M
EDGES = [(0, 1), (1, 2), (0, 2)]; Jm3 = [jab(*e_) for e_ in EDGES]
CF = {}
for x in range(3):
    for y in range(3):
        if x == y: continue
        Cm = Jm3[x] @ Jm3[y] - Jm3[y] @ Jm3[x]
        CF[(x, y)] = [np.real(np.trace((1j * Jm3[g]).conj().T @ Cm)) / 2.0 for g in range(3)]
k12 = int(np.argmax(np.abs(mul16(E16[1], E16[2])))); s12 = int(np.sign(mul16(E16[1], E16[2])[k12]))
N3 = (E16[1], E16[2], E16[4]); G3 = (E16[1], E16[2], s12 * E16[k12]); SIGMA = {"(N)": 1, "(G)": -1}
def alg_numbers(lage, trip, delta):
    sg = SIGMA[lage]
    U = [u16(2 * np.pi * k / 3 - delta, trip[k]) for k in range(3)]
    Y = {ab: 0.5 * (mul16(U[ab[0]], U[ab[1]]) - mul16(U[ab[1]], U[ab[0]])) for ab in EDGES}
    Ys = [Y[ab] for ab in EDGES]
    Ls, Rs = [], []
    for (x, y), coef in CF.items():
        Ls.append(mul16(Ys[x], Ys[y]) - mul16(Ys[y], Ys[x])); Rs.append(sg * sum(c * 2 * (G16 @ Ys[g]) for g, c in enumerate(coef)))
    Ls, Rs = np.array(Ls), np.array(Rs)
    lam = np.sum(Ls * Rs) / np.sum(Rs * Rs); rest = math.sqrt(np.sum((Ls - lam * Rs) ** 2) / np.sum(Ls ** 2))
    ny = [np.linalg.norm(y_) for y_ in Ys]; n2G = [np.linalg.norm(2 * (G16 @ y_)) for y_ in Ys]
    # r = ||[Y_e,Y_f]|| / (||Y_e|| ||Y_f||) (Euklid) fuer die drei Paare
    rr = [np.linalg.norm(mul16(Ys[x], Ys[y]) - mul16(Ys[y], Ys[x])) / (ny[x] * ny[y]) for (x, y) in ((0, 1), (1, 2), (0, 2))]
    # Operatornormen der Linksmultiplikation (16x16)
    nopL = [np.linalg.norm(Lm16(y_), 2) for y_ in Ys]; nopad = [np.linalg.norm(Lm16(y_) - Rm16(y_), 2) for y_ in Ys]
    return dict(lam=lam, rest=rest, ny=ny, n2G=n2G, r=rr, nopL=nopL, nopad=nopad)
ALGN = {}
for lage, trip in (("(N)", N3), ("(G)", G3)):
    d_ = alg_numbers(lage, trip, math.pi / 12); ALGN[lage] = d_
    print(f"      Algebra-Seite, Lage {lage}, delta = pi/12, sigma = {SIGMA[lage]:+d}: lambda = {d_['lam']:+.6f} (Rest {d_['rest']:.1e}); ||Y_ab||_Euklid = {np.round(d_['ny'], 9)}; ||2G Y_ab||/||Y_ab|| = {np.round(np.array(d_['n2G'])/np.array(d_['ny']), 9)}; ||[Y_e,Y_f]||/(||Y_e|| ||Y_f||) = {np.round(d_['r'], 9)}; ||L(Y_ab)||_op = {np.round(d_['nopL'], 6)}, ||ad(Y_ab)||_op = {np.round(d_['nopad'], 6)}")
dN = alg_numbers("(N)", N3, math.pi / 12 - PHI)
print(f"      Lage (N), delta = pi/12 - phi: lambda = {dN['lam']:+.6f} (Rest {dN['rest']:.3e}; H293 T7: Rest sin 6 phi = {math.sin(6*PHI):.4f}, lambda = 2 cos 6phi = {2*math.cos(6*PHI):.4f}); ||Y|| = {np.round(dN['ny'], 6)}")
print("\n      Normierungsunabhaengige Groesse r = |lambda|/||Y|| (Algebra) bzw. |lambda'|/||P|| (Matrix), da [aY, aY] = a^2 [Y, Y] und ||aY|| = a ||Y||:")
alg_r = abs(ALGN["(N)"]["lam"]) / ALGN["(N)"]["ny"][0]
print(f"        Algebra (Euklid-Norm, 16-dim): r_alg = {alg_r:.6f} (= lambda/||Y||; ||[Y,Y]||/(||Y|| ||Y||) = {ALGN['(N)']['r'][0]:.6f}; mit (2G): ||(2G) Y|| = ||Y||)")
print(f"        Matrix HS:   r_S = {abs(MAT['S']['lam'])/MAT['S']['nhs'][0]:.6f}, r_T = {abs(MAT['T']['lam'])/MAT['T']['nhs'][0]:.6f}, r_C = {abs(MAT['C']['lam'])/MAT['C']['nhs'][0]:.6f}   (Konvention: ||P_k||_HS, lambda' aus dem Zweig lambda' < 0)")
print(f"        Matrix op:   r_S = {abs(MAT['S']['lam'])/MAT['S']['nop'][0]:.6f}, r_T = {abs(MAT['T']['lam'])/MAT['T']['nop'][0]:.6f}, r_C = {abs(MAT['C']['lam'])/MAT['C']['nop'][0]:.6f}   (Konvention: ||P_k||_op)")
print(f"        Matrix gemischt: ||[P_0,P_1]||_HS / (||P_0||_HS ||P_1||_HS): S {MAT['S']['chs']/(MAT['S']['nhs'][0]*MAT['S']['nhs'][1]):.6f}, T {MAT['T']['chs']/(MAT['T']['nhs'][0]*MAT['T']['nhs'][1]):.6f}, C {MAT['C']['chs']/(MAT['C']['nhs'][0]*MAT['C']['nhs'][1]):.6f};  ||[P_0,P_1]||_op/(||P_0||_op ||P_1||_op): S {MAT['S']['cop']/(MAT['S']['nop'][0]*MAT['S']['nop'][1]):.6f}, T {MAT['T']['cop']/(MAT['T']['nop'][0]*MAT['T']['nop'][1]):.6f}, C {MAT['C']['cop']/(MAT['C']['nop'][0]*MAT['C']['nop'][1]):.6f}")
print("        Algebra-Seite der Matrix-HS-Konvention: die Euklid-Norm von Y entspricht der HS-Norm von P (Faktor 1 gesetzt) -> r_alg/r_Z = Verhaeltnis; Faktor nu mit nu * r_Z = r_alg:")
for conv in ("hs", "op"):
    key = "nhs" if conv == "hs" else "nop"
    print(f"        {conv}: nu_S = {alg_r/(abs(MAT['S']['lam'])/MAT['S'][key][0]):.6f}, nu_T = {alg_r/(abs(MAT['T']['lam'])/MAT['T'][key][0]):.6f}, nu_C = {alg_r/(abs(MAT['C']['lam'])/MAT['C'][key][0]):.6f}   (nu = 1 hiesse: gleiche Zahl ohne Umrechnung)")
print("        Gewaehlte Konventionen (alle): Zweig lambda' < 0 (Betrag), Matrixnorm HS bzw. op, gleiche Norm der drei Kanten (alle Kantenbilder haben dieselbe Norm), Algebra: Euklid-Norm der 16 Koordinaten, Strukturkonstanten c = -1 der J_ab (Betrag 1), (2G) als Drehung mit ||2G Y|| = ||Y||. Eine feste Umrechnung nu zwischen den Normen Y <-> P gibt es im Bestand nicht (j_ab <-> sigma Y_ab fixiert nur die Strukturkonstanten, nicht die Norm).")

# ---- (b2) Algebra-Seite: Wirkung der Stroeme auf die Generationsfelder
print("\n  (b2) Algebra-Seite: Wirkung von sigma ad(Y_ab), sigma L(Y_ab), sigma R(Y_ab) auf die drei Generationsfelder U_c (Sedenionen, k729 K4(b))")
def span6(trip): return np.array([x for n in trip for x in (n, np.concatenate([np.zeros(8), n[:8]]))]).T
def leak_of(Op, B):
    return np.linalg.norm(Op @ B - B @ (B.T @ Op @ B)) / max(np.linalg.norm(Op @ B), 1e-300)
for lage, trip in (("(N)", N3), ("(G)", G3)):
    for dname, delta in (("pi/12", math.pi / 12), ("pi/12 - phi", math.pi / 12 - PHI)):
        sg = SIGMA[lage]
        U = [u16(2 * np.pi * k / 3 - delta, trip[k]) for k in range(3)]
        Y = [0.5 * (mul16(U[a], U[b]) - mul16(U[b], U[a])) for (a, b) in EDGES]
        B3 = np.array(U).T; B3q, _ = np.linalg.qr(B3); B6 = span6(trip)
        out = []
        for opn, opf in (("ad", lambda y: Lm16(y) - Rm16(y)), ("L", Lm16), ("R", Rm16)):
            ops = [sg * opf(y_) for y_ in Y]
            lk3 = [leak_of(o, B3q) for o in ops]; lk6 = [leak_of(o, B6) for o in ops]
            cas = sum(o @ o for o in ops)
            out.append(f"{opn}: Leck(Spann der 3 Felder U_c) {np.round(lk3, 3).tolist()}, Leck(6-dim Spann ((n_k,0),(0,n_k))) {np.round(lk6, 3).tolist()}, Leck des Casimir-Operators sum o^2: 3-dim {leak_of(cas, B3q):.3f}, 6-dim {leak_of(cas, B6):.3f}")
        print(f"     Lage {lage}, delta = {dname}: " + "\n          ".join(out))
        for opn, opf in (("ad", lambda y: Lm16(y) - Rm16(y)), ("L", Lm16), ("R", Rm16)):
            cas = sum((sg * opf(y_)) @ (sg * opf(y_)) for y_ in Y)
            ev6 = np.round(np.linalg.eigvalsh(-(B6.T @ cas @ B6 + (B6.T @ cas @ B6).T) / 2), 6) if False else np.round(np.sort(np.linalg.eigvalsh((B6.T @ cas @ B6 + (B6.T @ cas @ B6).T) / 2)), 6)
            ev3 = np.round(np.sort(np.linalg.eigvalsh((B3q.T @ cas @ B3q + (B3q.T @ cas @ B3q).T) / 2)), 6)
            print(f"          Casimir-Operator sum_e (sigma {opn}(Y_e))^2 (rohe Normierung, ohne su(2)-Umnormierung): Eigenwerte auf 6-dim Spann {ev6.tolist()}; auf 3-dim Spann der U_c {ev3.tolist()}; (Spann nicht invariant unter den einzelnen Y_e, Casimir-Leck siehe oben)")
print("      Lesart: Leck 0 hiesse invarianter Spann; Leck > 0: ein Teil des Bildes liegt ausserhalb. Casimir-Vergleich Spin 1 (2) gegen Spin 1/2 + 0 (3/4, 3/4, 0) nur sinnvoll bei Leck 0: siehe Zahlen oben.")

# ================================================================== K4
banner("K4  Mischung der Schar L_chi(u) = D_chi L_S(u) D_chi^+ mit fester Neutrino-Seite; Kontrolle (festes S, D_chi^+ U_nu); Herkunft der Viertelphase (exp(beta L8))")
print(f"  Messwerte: sin2 th12 {MEAS['s12']} +- {SG['s12']}, sin2 th13 {MEAS['s13']} +- {SG['s13']}, sin2 th23 {MEAS['s23']} +- {SG['s23']}; dCP {DCP_MEAS} (+{DCP_HI} / -{DCP_LO}) Grad. Register: 0.30405, 0.02180, 0.49449, 101.5 Grad.")
print("  P_chi = (2/3) D_chi L_S(Delta u) D_chi^+ (mit Massenfit, rho, delta_e frei), Neutrino-Seite U_nu fest:")
tab = {}
for cd in range(0, 91, 10):
    D = Dchi(rad(cd)); A1, q1, e1 = mixP(D @ PS @ D.conj().T, UN)
    A2, q2, e2 = mixP(PS, D.conj().T @ UN)
    tab[cd] = A1
    row(f"chi = {cd:2d} (Schar)", A1, q1)
    print(f"       Kontrolle (S fest, D^+ U_nu): max Abweichung {max(abs(ang_diff(A1, A2, k)) for k in SECT):.1e}")
bestchi = min(range(0, 91, 10), key=lambda c: max(abs(sig(tab[c])[k]) for k in SECT))
print(f"  Bestwert im 10-Grad-Raster (kleinstes Maximum der |sigma|-Abstaende der vier Groessen): chi = {bestchi}")
print("  Feineres Raster 1 Grad (0-90): Betrag des groessten Abstandes in sigma; Minimum und zugehoeriges chi:")
fine = []
for cd in range(0, 91):
    D = Dchi(rad(cd)); A1, _, _ = mixP(D @ PS @ D.conj().T, UN); fine.append((cd, max(abs(sig(A1)[k]) for k in SECT), A1))
fm = min(fine, key=lambda t: t[1]); print(f"    chi = {fm[0]}: max |sigma| = {fm[1]:.3f}; Wert bei chi = 0: {fine[0][1]:.3f}; chi = 90: {fine[90][1]:.3f}")
print("  Weitere Kontrolle: chi = 90 (S mit Drehung): P_chi = P_T(J Delta u)  ->  T-Zeile oben (K2 a)  vs  k732 K4 'L_T, +' (ohne Drehung J, anderer Punkt)")

print("\n  --- Bild von exp(beta L8) (k728, Sedenionen) auf Kern und Richtungen ---")
L8m = Lm16(E16[8]);
print(f"  L8^2 + 1 = 0 auf den 16 Koordinaten: max |L8^2 + 1| = {np.abs(L8m @ L8m + np.eye(16)).max():.1e}")
nvec = E16[3]
for bt_d in (10, 22.5, 45, 90):
    bt = rad(bt_d); Ex = expm(bt * L8m)
    th_ = 0.7
    u_in = u16(th_, nvec); u_out = Ex @ u_in; u_expect = u16(th_ - bt, nvec)
    ker_in = np.array([1.0 if i == 0 else 0.0 for i in range(16)]); ker_out = Ex @ ker_in
    print(f"    beta = {bt_d:5.1f}: exp(beta L8) u(theta, n) - u(theta - beta, n) (Richtungen, n = e3, theta = 0.7): {np.linalg.norm(u_out - u_expect):.1e}; Kern: exp(beta L8) e0 = (cos beta, sin beta) auf (e0, e8): ({ker_out[0]:+.6f}, {ker_out[8]:+.6f}) = (cos {bt_d}, sin {bt_d}) = ({math.cos(bt):+.6f}, {math.sin(bt):+.6f}) -> Drehung +beta; Richtungen -beta; Unterschied 2 beta = {2*bt_d:.1f} Grad")
print("  Lesart (keine Herleitung): Ordnet man Kern <-> m = 0 und Richtungen <-> m = +-1 zu, so waere chi = 2 beta (D_chi = Phase +beta auf m = 0 relativ zu -beta auf den Richtungen, bis auf eine globale Phase). beta = 45 Grad (Kern bei 45 Grad, H379/H380) gaebe chi = 90 Grad, die Stelle, an der S und T ineinander uebergehen (K1). Der Bestand hat kein Woerterbuch fuer M auf der Algebra-Seite (H497): die Zuordnung ist eine Lesart und geht nicht in ein Urteil ein.")
for bd in (0, 5, 10, 15, 20, 22.5, 30, 40, 45):
    chi_ = 2 * rad(bd); D = Dchi(chi_); A1, q1, e1 = mixP(D @ PS @ D.conj().T, UN)
    row(f"beta = {bd:5.1f} (chi = {2*bd:5.1f})", A1)
print("\nFERTIG.")
