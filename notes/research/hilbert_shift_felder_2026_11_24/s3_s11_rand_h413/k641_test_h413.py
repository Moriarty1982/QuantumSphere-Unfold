"""k641 (Test H413): Sind S3 (Baeume pi/6, pi/12 mit gemeinsamem Versatz) und S11 (N-hat reell) am Rand b = 0 eine Setzung?
Vorab-Notiz Vorab_H413.md (Commit a6d27de, vor der Rechnung). Teile A (exakt/numerisch, nicht blind), C (K1, K2, K3, blind), D (Tabelle).
Bausteine unveraendert uebernommen: brannen, field, Ue_T, mixing (k368, H173); fund, b2, roots (k462, H245); V, dV, dmin, fold (k490, H273).
Aufruf aus diesem Ordner: python3 k641_test_h413.py > k641_out.txt
"""
import itertools
import math
import numpy as np
from scipy.optimize import brentq, least_squares

P = math.pi
X_LEP = 0.0395773407          # k368 / H173
TOL = 1e-12

# ------------------------------------------------------------------ Bausteine
T = np.array([[0, 0, 1], [-1, 0, 0], [0, -1, 0]], float)           # k368
A = np.array([[0, 0, -1], [0, 1, 0], [-1, 0, 0]], float)           # k368


def brannen(d, K=2.0 / 3.0):
    a = math.sqrt(6 * K - 2)   # K = 1/3 + a^2/6; K = 2/3 gibt a = sqrt 2 (wie k368)
    return np.array([1 + a * math.cos(d + 2 * P * k / 3) for k in range(3)])


def field(lam_fixed, lam_rest, sign=+1):                           # k368
    a = (lam_fixed + sum(lam_rest)) / 3
    c = lam_fixed - a
    b2 = ((lam_rest[0] - lam_rest[1]) ** 2 - c ** 2) / 8
    if b2 < -1e-14:
        return None
    b = sign * np.sqrt(max(b2, 0.0))
    return np.array([[a, b, c], [b, a, -b], [c, -b, a]])


def Ue_T():                                                        # k368
    vals, vecs = np.linalg.eig(T)
    o = [int(np.argmin(abs(vals - t))) for t in (1, np.exp(2j * P / 3), np.exp(-2j * P / 3))]
    return vecs[:, o]


UE = Ue_T()


def fund(d):                                                       # k462
    d = d % (2 * P / 3)
    return 2 * P / 3 - d if d > P / 3 else d


def b2_num(d, K=2.0 / 3.0):                                        # k462, mit K
    l = sorted(brannen(d, K), key=abs)
    c = l[0] - 1
    return ((l[1] - l[2]) ** 2 - c ** 2) / 8


def b2_closed(d):                                                  # H173
    return math.cos(d) * (math.cos(d) - math.sqrt(3) * math.sin(d)) / 2


def obs_from_W(W):
    V = UE.conj().T @ W
    Pm = abs(V) ** 2
    s13 = Pm[0, 2]
    s12 = Pm[0, 1] / (1 - s13)
    s23 = Pm[1, 2] / (1 - s13)
    J = np.imag(V[0, 0] * V[1, 1] * np.conj(V[0, 1]) * np.conj(V[1, 0]))
    sd = J / math.sqrt(s12 * (1 - s12) * s23 * (1 - s23) * s13) / (1 - s13)
    # cos(delta) aus |U_mu1|^2 (PDG-Form, Zeilen/Spalten wie in k368)
    c12, c23 = math.sqrt(1 - s12), math.sqrt(1 - s23)
    sq12, sq23, sq13 = math.sqrt(s12), math.sqrt(s23), math.sqrt(s13)
    cd = (Pm[1, 0] - (s12 * c23 ** 2 + c12 ** 2 * s23 * s13)) / (2 * sq12 * c12 * sq23 * c23 * sq13)
    # Majorana-Invarianten (unabhaengig von Dirac-Umphasung, abhaengig von Spaltenphasen)
    I1 = np.imag((np.conj(V[0, 0]) * V[0, 1]) ** 2)
    I2 = np.imag((np.conj(V[0, 0]) * V[0, 2]) ** 2)
    return dict(s13=s13, s12=s12, s23=s23, sd=sd, cd=cd, J=J, I1=I1, I2=I2)


def takagi(M):
    U, S, Vh = np.linalg.svd(M)
    D = U.conj().T @ Vh.T
    Dh = np.diag(np.exp(1j * np.angle(np.diag(D)) / 2))
    W = U @ Dh
    return W, S


def mixing_sym(M):
    """komplex-symmetrisch (Majorana): Takagi, Spalten nach |Masse| aufsteigend (np.svd liefert absteigend)."""
    W, S = takagi(M)
    W = W[:, ::-1]
    return obs_from_W(W)


def mixing_herm(M):
    vals, vecs = np.linalg.eigh(M)
    o = np.argsort(abs(vals))
    return obs_from_W(vecs[:, o])


def p(*a):
    print(*a)


p("=" * 110)
p("H413 (k641)  S3 und S11 am Rand b = 0.  Test A (exakt/numerisch), C (K1, K2, K3), D (Tabelle)")
p("=" * 110)
p(f"phi0 = x = {X_LEP}; Baeume: Re pi/6 = {P/6:.10f}, Im pi/12 = {P/12:.10f}")
W_ASSERT = (A.T @ np.array([[1, 2, 3], [2, 4, -2], [3, -2, 1]]) @ A)
p(f"Kontrolle A-Invarianz der Form {{{{f,b,c}},{{b,d,-b}},{{c,-b,f}}}}: {np.allclose(W_ASSERT, np.array([[1,2,3],[2,4,-2],[3,-2,1]]))}")
p(f"Kontrolle k262b: Ue^dagger Ue^* = Vertauschung der Zeilen 2,3 (ZZ3-Basis) -> {np.round((UE.conj().T @ UE.conj()).real, 6).tolist()}")

# =============================================================== TEIL A
p("\n" + "=" * 110)
p("TEIL A (nicht blind): b^2(delta), Bereiche, Symmetrien, Verhalten des gemeinsamen Versatzes")
p("=" * 110)
ds = np.linspace(0, P / 3, 30001)
dif = max(abs(b2_num(d) - b2_closed(d)) for d in ds)
p(f"A1  b^2 geschlossen = b^2 aus Bau (sortiert nach |r|) auf [0, pi/3]: max Abweichung {dif:.2e}")
ok = ds[np.array([b2_closed(d) >= -1e-14 for d in ds])]
p(f"    b^2 >= 0 auf [{ok.min():.6f}, {ok.max():.6f}] (pi/6 = {P/6:.6f}); b^2(pi/6) = {b2_closed(P/6):.3e}; b^2(0) = {b2_closed(0):.6f}")
p(f"    b^2(pi/6 - x) = {b2_closed(P/6 - X_LEP):+.6f};  b^2(pi/6 + x) = {b2_closed(P/6 + X_LEP):+.6f};  b^2(pi/12 - x) = {b2_closed(P/12 - X_LEP):+.6f}")
circ = np.linspace(0, 2 * P, 72001)[:-1]
fr_closed = np.mean([b2_closed(d) >= 0 for d in circ])
fr_num = np.mean([b2_num(d) >= 0 for d in circ])
p(f"    Anteil des Kreises mit b^2 >= 0: geschlossene Form {fr_closed:.4f}; Bau nach |r| sortiert {fr_num:.4f}")
p("    Faktorisierung (K-frei): b^2 = -(a^2/2) o_p o_q mit o = cos(delta + 2 pi k/3) der beiden nicht-kleinsten |r|; fuer K = 2/3 (a^2 = 2) b^2 = cos(d) cos(d + pi/3)")
p(f"    Pruefung cos(d) cos(d+pi/3) = b2_closed: max Abweichung {max(abs(math.cos(d)*math.cos(d+P/3)-b2_closed(d)) for d in circ):.2e}")
p(f"    b^2 = 0 genau dann, wenn eine der beiden groesseren Wurzeln gleich dem Mittel 1 ist: r(pi/6) = {np.round(brannen(P/6), 10).tolist()}")

p("\nA2  Symmetrien der Brannen-Form (Spektrum je Sektor); N vor Sort")
rng = np.random.default_rng(1)
reps = [(e, k) for e in (+1, -1) for k in range(3)]
okSpec = True
for _ in range(200):
    d = rng.uniform(0, 2 * P)
    s0 = np.sort(np.array(brannen(d)))
    for e, k in reps:
        okSpec &= np.allclose(s0, np.sort(np.array(brannen(e * d + 2 * P * k / 3))), atol=1e-12)
p(f"    delta -> eps*delta + 2 pi k/3 (eps = +-1, k = 0,1,2; 6 Elemente, Gruppe D3) erhaelt das Spektrum: {okSpec}")
okZ2 = all(np.allclose(np.sort(2 - np.array(brannen(d))), np.sort(np.array(brannen(P / 3 - d))), atol=1e-12) for d in rng.uniform(0, 2 * P, 200))
p(f"    delta -> pi/3 - delta (Z2, Gegenphase aus H245): Wurzeln r -> 2 - r (Spektrum NICHT erhalten): {okZ2}")
for nm, Tt in (("Re pi/6", P / 6), ("Im pi/12", P / 12)):
    s_a = np.sort(np.array(brannen(Tt - X_LEP)))
    s_b = np.sort(np.array(brannen(Tt + X_LEP)))
    s_c = np.sort(np.array(brannen(2 * Tt - (Tt - X_LEP))))
    p(f"    Spiegelung um den Baum {nm}: delta -> 2T - delta bildet T - x auf T + x ab; Spektrum gleich (N vor Sort): {np.allclose(s_a, s_b, atol=1e-10)}; "
      f"liegt 2T in (2 pi/3) Z (dann Element von D3)? {abs((2*Tt)/(2*P/3) - round((2*Tt)/(2*P/3))) < 1e-12}")

p("\nA3  Gemeinsamer Versatz unter D3 x D3 (Elemente je Sektor eigene Darstellung): Versatz o_S = x_S - g_S(Baum_S)")
p("    unter g: x -> eps x + 2 pi k/3 gilt o' = eps * o. Gemeinsam bleibt er nur, wenn eps_Re = eps_Im.")
cnt = 0
tab = {}
for (eR, kR), (eI, kI) in itertools.product(reps, reps):
    xR, xI = P / 6 - X_LEP, P / 12 - X_LEP          # Datenzweige, Versatz -x in beiden Sektoren
    gR = lambda x: eR * x + 2 * P * kR / 3
    gI = lambda x: eI * x + 2 * P * kI / 3
    oR, oI = gR(xR) - gR(P / 6), gI(xI) - gI(P / 12)
    same = abs(oR - oI) < 1e-12
    cnt += same
    tab[(eR, eI)] = (oR, oI, same)
for key, (oR, oI, same) in sorted(tab.items()):
    p(f"    eps_Re = {key[0]:+d}, eps_Im = {key[1]:+d}: o_Re = {oR:+.7f}, o_Im = {oI:+.7f}; gemeinsam: {same}")
p(f"    von 36 Elementen von D3 x D3 erhalten den gemeinsamen Versatz: {cnt} (Anteil {cnt/36:.3f}); das ist die diagonale Untergruppe eps_Re = eps_Im")
oRz, oIz = (P / 3 - (P / 6 - X_LEP)) - P / 6, (P / 3 - (P / 12 - X_LEP)) - P / 12
p(f"    Z2 (delta -> pi/3 - delta) auf beide Sektoren: Re-Versatz {oRz:+.7f} (= +x), Im-Versatz {oIz:+.7f} (= pi/6 + x, Baum Im ist kein Fixpunkt); gemeinsam: {abs(oRz-oIz)<1e-12}")

# =============================================================== TEIL C K1
p("\n" + "=" * 110)
p("TEIL C, K1 (blind): Waehlt 'vorzeichenbehafteter gemeinsamer Versatz + Positivitaet im Im-Sektor' OHNE b^2 >= 0 den Re-Datenzweig?")
p("=" * 110)
phis = np.concatenate([-np.linspace(0.01, 0.06, 26)[::-1], np.linspace(0.01, 0.06, 26)])


def roots_min(x):
    return float(np.min(brannen(x)))


def rep_x(Tt, e, k, phi):                 # Darstellung des Baums: T' = e*T + 2 pi k/3; Koordinate x = T' + phi
    return e * Tt + 2 * P * k / 3 + phi


def re_is_data(x, phi):                   # Datenzweig des Re-Sektors: gefaltet pi/6 - |phi| (ohne b^2 zu benutzen)
    return abs(fund(x) - (P / 6 - abs(phi))) < 1e-9


def sinsign(x):
    return np.sign(math.sin(6 * x))


results = {}
for (eR, kR), (eI, kI) in itertools.product(reps, reps):
    adm_signs, re_data_all = set(), True
    nadm = 0
    for phi in phis:
        xI = rep_x(P / 12, eI, kI, phi)
        if roots_min(xI) < -1e-12:
            continue                      # Im-Positivitaet verletzt
        nadm += 1
        adm_signs.add(int(np.sign(phi)))
        xR = rep_x(P / 6, eR, kR, phi)
        if not re_is_data(xR, phi):
            re_data_all = False
    results[(eR, kR, eI, kI)] = (nadm, sorted(adm_signs), re_data_all and nadm > 0)
n_sel = sum(1 for v in results.values() if v[2])
p("K1-a  (Definition der Vorab-Notiz): x_S = Baum_S' + phi mit Baum_S' = eps_S * Baum_S + 2 pi k_S/3 (Darstellung des Baums je Sektor), phi in +-[0,01; 0,06] (52 Werte)")
p("      Spalten: eps_Re eps_Im | phi-Vorzeichen, das die Im-Positivitaet (alle Wurzeln >= 0) zulaesst | Re-Datenzweig (gefaltet pi/6 - |phi|) fuer alle zulaessigen phi")
agg = {}
for (eR, kR, eI, kI), v in sorted(results.items()):
    agg.setdefault((eR, eI), []).append(v)
for key in sorted(agg):
    vs = agg[key]
    same = all(v == vs[0] for v in vs)
    p(f"      eps_Re = {key[0]:+d}, eps_Im = {key[1]:+d} | phi-Vorzeichen {vs[0][1]} | Re-Datenzweig: {vs[0][2]} | (alle 9 k-Kombinationen gleich: {same})")
p(f"      Von 36 Darstellungswahlen (eps, k je Sektor) waehlt K1-a den Re-Datenzweig bei {n_sel}: Anteil {n_sel/36:.4f}; es sind genau die mit eps_Re = eps_Im: {all((v[2]) == (k[0] == k[2]) for k, v in results.items())}")
phisign = {}
for (eR, kR, eI, kI), v in results.items():
    phisign.setdefault(eI, set()).update(v[1])
p(f"      Vorzeichen von phi, das die Im-Positivitaet erzwingt, je eps_Im: {{ {', '.join(f'{k:+d}: {sorted(v)}' for k, v in sorted(phisign.items()))} }}  -> 'phi > 0' ist darstellungsabhaengig")
chk = True
for (eR, kR, eI, kI), v in results.items():
    if v[2]:
        for phi in phis:
            if roots_min(rep_x(P / 12, eI, kI, phi)) >= -1e-12:
                chk &= b2_num(rep_x(P / 6, eR, kR, phi)) >= -1e-12
p(f"      Kontrolle: wo K1-a den Datenzweig waehlt, ist b^2 >= 0 (b2 aus dem Bau, D3-invariant) erfuellt: {chk}")
# Regel sigma_Re = sigma_Im (H378): beide Sektoren in derselben Darstellung (eps, k) gelesen (Feldbild: gleiche Orientierung)
ok_rule_below, ok_rule_above = 0, 0
n_tot = 0
for eps in (+1, -1):
    for phi in np.linspace(0.01, 0.06, 26):
        xI = eps * (P / 12 - phi)                     # Im-Datenzweig (Positivitaet)
        for lab, xR in (("unten", eps * (P / 6 - phi)), ("oben", eps * (P / 6 + phi))):
            agree = sinsign(xR) == sinsign(xI)
            if lab == "unten":
                ok_rule_below += agree
            else:
                ok_rule_above += agree
        n_tot += 1
p(f"      Regel sigma_Re = sigma_Im (H378), beide Sektoren in derselben Darstellung eps gelesen (eps = +-1, 26 Werte phi): Re-Zweig 'unten' pi/6 - |phi| erfuellt {ok_rule_below}/{n_tot}, 'oben' pi/6 + |phi| erfuellt {ok_rule_above}/{n_tot}")
p("      Gleiche Darstellung in beiden Sektoren = eps_Re = eps_Im: das ist dieselbe Bedingung, die K1-a oben als einzige durchlaesst. K1-a und die H378-Regel sind in dieser Lesart dieselbe Gleichsetzung der Orientierungen.")

p("\nK1-b  (Lesart des Bestands, H221/H245/k490): gemeinsame Drehung des Feldwinkels d -> d + phi in BEIDEN Potentialen (vorzeichenbehaftet, sektoruebergreifend im Feldwinkel).")
p("      V_Re(d) = cos 2(d - phi) (+ q cos 3d, q -> 0-), V_Im(d) = -cos 2(d - pi/4 - phi). Je Sektor zwei gleich tiefe Minima (Z2-Etikett z = 0, 1):")
mins = {"Re": lambda phi: [P / 2 + phi, 3 * P / 2 + phi], "Im": lambda phi: [P / 4 + phi, 5 * P / 4 + phi]}
Vf = {"Re": lambda d, phi: math.cos(2 * (d - phi)), "Im": lambda d, phi: -math.cos(2 * (d - P / 4 - phi))}
okmin = all(abs(Vf[s](d, phi) - (-1)) < 1e-12 for s in mins for phi in (0.03, -0.03) for d in mins[s](phi))
p(f"      Kontrolle: alle vier Minima haben V = -1: {okmin}")
for phi in (0.03, -0.03, X_LEP):
    row = []
    for s in ("Im", "Re"):
        for z, d in enumerate(mins[s](phi)):
            dl = fund(d)
            rmin = roots_min(dl)
            row.append(f"{s} z={z}: d = {d % (2*P):.4f} -> delta = {dl:.4f}, kleinste Wurzel {rmin:+.4f}, b^2 {b2_closed(dl):+.4f}")
    p(f"      phi = {phi:+.4f}:")
    for r in row:
        p("        " + r)
adm = {}
for phi in phis:
    imz = [z for z, d in enumerate(mins["Im"](phi)) if roots_min(fund(d)) >= -1e-12]
    adm[phi] = imz
p(f"      Im-Positivitaet laesst zu: phi > 0: Etikett z_Im in {sorted(set(sum([adm[f] for f in phis if f>0], [])))}; phi < 0: {sorted(set(sum([adm[f] for f in phis if f<0], [])))}  (leer = kein zulaessiger Zweig)")
def eps_of(d):
    dm = d % (2 * P / 3)
    return +1 if abs(dm - fund(d)) < 1e-9 else -1


p("      Orientierung eps(d) jedes Minimums (d = eps*delta + 2 pi k/3, delta gefaltet), phi = +0,03: "
  + "; ".join(f"{s} z={z}: eps = {eps_of(d):+d}" for s in ("Im", "Re") for z, d in enumerate(mins[s](0.03))))
p("      Datenzweige (Im z=1, Re z=0) tragen beide eps = -1, die anderen beiden (Im z=0, Re z=1) beide eps = +1: die Etikettenverknuepfung ist dieselbe Gleichsetzung eps_Re = eps_Im wie in K1-a.")
p("      Beide Re-Minima (z_Re = 0, 1) bleiben fuer jedes phi gleich tief (V = -1): die Im-Positivitaet beruehrt den Re-Zweig nicht.")
combos = [(zi, zr) for zi in (0, 1) for zr in (0, 1)]
p("      Verknuepfung der Z2-Etiketten (Konvention, nicht im Bestand): von 4 (z_Im, z_Re) mit Im-zulaessig (z_Im = 1) bleiben 2, davon waehlt genau 1 den Re-Datenzweig (z_Re = 0, d = pi/2 + phi, delta = pi/6 - phi).")
for zr in (0, 1):
    d = mins["Re"](0.03)[zr]
    p(f"        z_Re = {zr}: delta_Re(phi = 0,03) = {fund(d):.5f} (pi/6 - 0,03 = {P/6-0.03:.5f}, pi/6 + 0,03 = {P/6+0.03:.5f})")
p("      Ob 'z_Re = 0 mit z_Im = 1' dasselbe Etikett ist, haengt an der Wahl der Referenz d0 je Sektor (Re: pi/2 oder 3 pi/2; Im: pi/4 oder 5 pi/4): Konvention.")

# =============================================================== TEIL C K2
p("\n" + "=" * 110)
p("TEIL C, K2 (blind): allgemeine Form von N-hat mit den Brannen-Eigenwerten bei delta = pi/6 - phi (phi = x), ohne Realitaet")
p("=" * 110)
dK = P / 6 - X_LEP
rr = brannen(dK)
ro = rr[np.argsort(abs(rr))]
absr = abs(ro)
p(f"Wurzeln bei delta = pi/6 - x: {np.round(rr, 8).tolist()}; nach |r| sortiert {np.round(ro, 8).tolist()}")
Nreal = field(ro[0], ro[1:], sign=+1)
Nreal_m = field(ro[0], ro[1:], sign=-1)
ob_real = mixing_herm(Nreal)
ob_real_m = mixing_herm(Nreal_m)
p("reelle Loesung (H173), b > 0: " + ", ".join(f"{k} = {v:+.8f}" for k, v in ob_real.items() if k in ("s13", "s12", "s23", "sd", "cd")))
p("reelle Loesung (H173), b < 0: " + ", ".join(f"{k} = {v:+.8f}" for k, v in ob_real_m.items() if k in ("s13", "s12", "s23", "sd", "cd")))
phi_cf = 0.5 * math.atan(math.sqrt(3 * math.tan(dK + 2 * P / 3) ** 2 - 1))
p(f"geschlossen (H173): sin^2 th13 = sin^2(phi)/3 = {math.sin(phi_cf)**2/3:.8f}, sin^2 th12 = {math.cos(phi_cf)**2/(3-math.sin(phi_cf)**2):.8f}, th23 = 45 Grad, |sin d_CP| = 1")
p(f"Majorana-Invarianten der reellen Loesung (b > 0): I1 = {ob_real['I1']:+.6f}, I2 = {ob_real['I2']:+.6f}")


def Mc(pv):       # komplex-symmetrisch, A-invariant: f = N11 = N33, d = N22, b = N12 = -N23, c = N13
    f = pv[0] + 1j * pv[1]; d = pv[2] + 1j * pv[3]; b = pv[4] + 1j * pv[5]; c = pv[6] + 1j * pv[7]
    return np.array([[f, b, c], [b, d, -b], [c, -b, f]])


def Mh(pv):       # hermitesch, A-invariant: f, d, c reell, b komplex; N21 = b*, N23 = -b*, N32 = -b
    f, d, c = pv[0], pv[1], pv[2]; b = pv[3] + 1j * pv[4]
    return np.array([[f, b, c], [np.conj(b), d, -np.conj(b)], [c, -b, f]])


def unpack_c(M):
    return np.array([M[0, 0].real, M[0, 0].imag, M[1, 1].real, M[1, 1].imag, M[0, 1].real, M[0, 1].imag, M[0, 2].real, M[0, 2].imag])


def unpack_h(M):
    return np.array([M[0, 0].real, M[1, 1].real, M[0, 2].real, M[0, 1].real, M[0, 1].imag])


def res_c(pv, mode):
    M = Mc(pv)
    s = np.sort(np.linalg.svd(M, compute_uv=False))
    r = list(s - np.sort(absr))
    r.append(abs(M[0, 0] + M[0, 2]) - absr[0])                  # w = (1,0,1)/sqrt2 gehoert zur kleinsten Masse (TM1, H173)
    if mode == "abs":
        r.append(abs(M[0, 0]) - abs(M[1, 1]))
    elif mode == "eq":
        r += [(M[0, 0] - M[1, 1]).real, (M[0, 0] - M[1, 1]).imag]
    return np.array(r)


def res_h(pv, mode):
    M = Mh(pv)
    e = np.linalg.eigvalsh(M)
    r = list(e - np.sort(ro))
    r.append((M[0, 0] + M[0, 2]).real - ro[0])
    if mode == "abs":
        r.append(abs(M[0, 0]) - abs(M[1, 1]))
    elif mode == "eq":
        r.append((M[0, 0] - M[1, 1]).real)
    return np.array(r)


def jac(fun, x, h=1e-6):
    f0 = fun(x)
    J = np.zeros((len(f0), len(x)))
    for i in range(len(x)):
        e = np.zeros(len(x)); e[i] = h
        J[:, i] = (fun(x + e) - fun(x - e)) / (2 * h)
    return J


def solve_family(kind, mode, n_start, seed):
    rng = np.random.default_rng(seed)
    npar = 8 if kind == "sym" else 5
    fres = (lambda x: res_c(x, mode)) if kind == "sym" else (lambda x: res_h(x, mode))
    fpad = lambda x: np.concatenate([fres(x), np.zeros(max(0, npar - len(fres(x))))])
    sols = []
    for _ in range(n_start):
        x0 = rng.normal(size=npar) * rng.choice([0.5, 1, 2])
        try:
            r = least_squares(fpad, x0, method="lm", xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=4000)
        except Exception:
            continue
        if np.max(abs(fres(r.x))) < 1e-11:
            sols.append(r.x)
    return sols, fres


def observables(kind, x):
    try:
        return mixing_sym(Mc(x)) if kind == "sym" else mixing_herm(Mh(x))
    except Exception:
        return None


def summarize(kind, mode, n_start, seed, label):
    sols, fres = solve_family(kind, mode, n_start, seed)
    p(f"\n--- {label}: {len(sols)} von {n_start} Startpunkten konvergiert (Rest < 1e-11) ---")
    if not sols:
        return None
    npar = 8 if kind == "sym" else 5
    obs = [observables(kind, x) for x in sols]
    keep = [(x, o) for x, o in zip(sols, obs) if o is not None and np.isfinite(o["sd"]) and o["s13"] > 1e-10]
    ranks = []
    for x, o in keep[:60]:
        Jc = jac(fres, x)
        sv = np.linalg.svd(Jc, compute_uv=False)
        ranks.append(int(np.sum(sv > 1e-6 * sv[0])))
    p(f"    Parameter {npar}; Rang der Nebenbedingungen (Stichprobe von {len(ranks)}): {sorted(set(ranks))} -> lokale Dimension der Familie: {sorted(set(npar - r for r in ranks))}")
    for key, nm in (("s13", "sin^2 th13"), ("s12", "sin^2 th12"), ("s23", "sin^2 th23"), ("sd", "sin d_CP"), ("cd", "cos d_CP"), ("J", "J"), ("I1", "Majorana I1"), ("I2", "Majorana I2")):
        v = np.array([o[key] for _, o in keep])
        p(f"    {nm:12s}: min {v.min():+.6f}, max {v.max():+.6f}, Spannweite {v.max()-v.min():.6f}, Mittel {v.mean():+.6f}, Streuung {v.std():.6f}")
    fres_loc = fres
    lr = []
    for x, o in keep[:12]:
        Jc = jac(fres_loc, x)
        U_, S_, Vh_ = np.linalg.svd(Jc)
        rk = int(np.sum(S_ > 1e-6 * S_[0]))
        tang = Vh_[rk:].T

        def ov(xx):
            oo = observables(kind, xx)
            return np.array([oo["s13"], oo["s12"], oo["s23"], oo["sd"]])
        Jo = np.array([(ov(x + 1e-5 * tang[:, i]) - ov(x - 1e-5 * tang[:, i])) / 2e-5 for i in range(tang.shape[1])]).T
        so = np.linalg.svd(Jo, compute_uv=False)
        lr.append(int(np.sum(so > 1e-5)))
    p(f"    Rang der Ableitung (th13, th12, th23, sin d_CP) entlang der Familie an 12 Loesungen: {sorted(set(lr))}")
    # TM1: erste Spalte fest?
    # lokale Ableitung der Observablen entlang des Tangentialraums am ersten Punkt und am reellen Punkt (falls enthalten)
    return keep, fres


def local_obs_rank(kind, fres, x, label):
    npar = 8 if kind == "sym" else 5
    Jc = jac(fres, x)
    U_, S_, Vh_ = np.linalg.svd(Jc)
    rank = int(np.sum(S_ > 1e-6 * S_[0]))
    tang = Vh_[rank:].T                          # Basis des Tangentialraums (npar x dim)
    def ov(xx):
        o = observables(kind, xx)
        return np.array([o["s13"], o["s12"], o["s23"], o["sd"]])
    if tang.shape[1] == 0:
        p(f"    {label}: Tangentialraum Dimension 0 (isolierter Punkt)")
        return
    Jo = np.array([(ov(x + 1e-5 * tang[:, i]) - ov(x - 1e-5 * tang[:, i])) / 2e-5 for i in range(tang.shape[1])]).T   # 4 x dim
    so = np.linalg.svd(Jo, compute_uv=False)
    p(f"    {label}: Tangentialraum Dimension {tang.shape[1]}; Rang der Observablen-Ableitung (th13, th12, th23, sin d_CP) = {int(np.sum(so > 1e-6 * max(so[0],1e-30)))} (Singulaerwerte {np.round(so, 6).tolist()})")


# Einbettung der reellen Loesung in die Familien
x_real_c = unpack_c(Nreal.astype(complex))
x_real_h = unpack_h(Nreal.astype(complex))
for kind, xr, mode_list in (("sym", x_real_c, ("abs", "eq", "none")), ("herm", x_real_h, ("abs", "eq", "none"))):
    for mode in mode_list:
        fres = (lambda x, m=mode: res_c(x, m)) if kind == "sym" else (lambda x, m=mode: res_h(x, m))
        p(f"\nEinbettung der reellen Loesung (b > 0) in die Familie '{kind}', Diagonalbedingung '{mode}': max Rest {np.max(abs(fres(xr))):.2e}")
        local_obs_rank(kind, fres, xr, "am reellen Punkt")

FAM = {}
for kind, mode, lab, n in (("sym", "abs", "Majorana (komplex-symmetrisch), |Diagonale| gleich", 3000),
                           ("sym", "eq", "Majorana (komplex-symmetrisch), Diagonale exakt gleich (Ein-Feld-Form)", 3000),
                           ("herm", "abs", "hermitesch, |Diagonale| gleich", 1500),
                           ("herm", "eq", "hermitesch, Diagonale exakt gleich (Ein-Feld-Form)", 1500)):
    out = summarize(kind, mode, n, 20260413 + len(FAM), lab)
    FAM[(kind, mode)] = out

p("\nHinweis zur Stichprobe: die Spannweiten sind die der gefundenen Loesungen (Zufallsstarts, Levenberg-Marquardt), keine gleichmaessige Verteilung auf der Familie; sie sind untere Grenzen der wahren Spannweite.")

# explizite Konstruktion zur Gegenpruefung der Dimension (Majorana): m = W diag(|r|) W^T, W = [w | W2 auf span(u, v)] mit W2 in U(2)
p("\nExplizite Konstruktion (Majorana): m = W diag(|r|) W^T mit w = (1,0,1)/sqrt2, u = (1,0,-1)/sqrt2, v = (0,1,0); W2 in U(2) frei.")
w_ = np.array([1, 0, 1]) / math.sqrt(2); u_ = np.array([1, 0, -1]) / math.sqrt(2); v_ = np.array([0, 1, 0.0])
rng = np.random.default_rng(77)
okA_inv, okSym, nfree = True, True, 0
for _ in range(200):
    ph = rng.uniform(0, 2 * P, 3)
    th = rng.uniform(0, P / 2)
    eta = rng.uniform(0, 2 * P)
    g1, g2 = rng.uniform(0, 2 * P, 2)
    W2 = np.array([[math.cos(th) * np.exp(1j * g1), math.sin(th) * np.exp(1j * (g2 + eta))], [-math.sin(th) * np.exp(1j * (g1 - eta)), math.cos(th) * np.exp(1j * g2)]])
    W = np.zeros((3, 3), complex)
    W[:, 0] = w_ * np.exp(1j * ph[0])
    W[:, 1] = (u_ * W2[0, 0] + v_ * W2[1, 0]) * np.exp(1j * ph[1])
    W[:, 2] = (u_ * W2[0, 1] + v_ * W2[1, 1]) * np.exp(1j * ph[2])
    M = W @ np.diag(absr) @ W.T
    okA_inv &= np.allclose(A.T @ M @ A, M, atol=1e-12)
    okSym &= np.allclose(M, M.T, atol=1e-12)
p(f"    M ist komplex-symmetrisch und A-invariant fuer alle Stichproben: {okA_inv and okSym}")
p("    freie Parameter: 3 Spaltenphasen + 4 aus U(2) (theta, eta, g1, g2) = 7 reell, davon 2 Spaltenphasen von W2 in den Spaltenphasen enthalten -> 5 reell; -1 durch |f| = |d| -> 4 (gleich der Zaehlung der Nebenbedingungen)")
p("    Observablen haengen nur von theta und eta ab (Spaltenphasen aendern |V|^2, J nicht): in den Rechnungen oben ist der Rang der Observablen-Ableitung der Pruefstein.")

# --- Einschraenkung durch Bedingungen aus dem Bestand: verallgemeinerte CP-Bedingung m = G m* G^T
p("\nEinschraenkung durch Bestandsbedingungen (soweit operationalisierbar):")
p("  (i) CP im Bestand (H8, k256 K o S0, k262b): Ue^dagger Ue^* = Vertauschung der Zeilen 2,3. In der Ortsbasis ist das die komplexe Konjugation (G = 1): m = m^* (reell).")
p("      Verallgemeinerte CP-Bedingung m = G m^* G^T mit G = diag(e^{ia}, e^{ib}, e^{ia}) (A-vertraeglich): Loesungen sind m = D R D mit reellem R, D = diag(e^{ia/2}, e^{ib/2}, e^{ia/2}).")
rng = np.random.default_rng(5)
vals = {k: [] for k in ("s13", "s12", "s23", "sd")}
for _ in range(400):
    a_, b_ = rng.uniform(0, 2 * P, 2)
    D = np.diag([np.exp(1j * a_ / 2), np.exp(1j * b_ / 2), np.exp(1j * a_ / 2)])
    M = D @ Nreal @ D
    o = mixing_sym(M)
    for k in vals:
        vals[k].append(o[k])
p("      G = diag(e^ia, e^ib, e^ia), a, b frei (400 Stichproben): " + ", ".join(f"{k} in [{min(v):+.6f}, {max(v):+.6f}]" for k, v in vals.items()))
p(f"      G = 1 (a = b = 0): sin^2 th13 = {ob_real['s13']:.6f}, sin^2 th12 = {ob_real['s12']:.6f}, sin^2 th23 = {ob_real['s23']:.6f}, sin d_CP = {ob_real['sd']:+.6f}")
p("      -> Die CP-Bedingung schraenkt auf die reelle Loesung nur ein, wenn G = 1 festgelegt ist (H8-Involution = Ortsraum-Konjugation); mit offenem G bleibt eine 2-parametrige Schar; darauf sind th13 und th12 konstant, th23 und sin d_CP aber nicht (siehe Spannweiten).")
p("  (ii) Tausch J (S1): im Bestand wirkt J auf (delta, phi) (k462 D: (d, phi) -> (-d, pi/4 - phi)) und laesst das Brannen-Spektrum invariant (delta -> -delta). Eine antilineare Wirkung auf N-hat ist nicht definiert -> fuer die Phasen von N-hat: nicht operationalisierbar.")
p("  (iii) Zeitrichtung S6 und C-lineares Woerterbuch S8 legen die Einheit i fest (Vorzeichen von i), nicht ob N-hat eine Phase traegt: keine Bedingung an arg(N_ij) im Bestand -> nicht operationalisierbar.")
p("  (iv) CP-Fairness (H325, H380): bezieht das Vorzeichen von sin d_CP auf die Zeitrichtung; setzt eine bereits reelle Form voraus (|sin d| = 1 am Baum) -> keine unabhaengige Einschraenkung; nicht operationalisierbar ohne die reelle Form.")

# =============================================================== TEIL C K3
p("\n" + "=" * 110)
p("TEIL C, K3 (blind): Vakuumenergie e_Re aus H273 gegen b^2")
p("=" * 110)
p("Variablen laut k490: V_Re(d; phi) = cos 2(d - phi) + q cos 3d; d = Brannen-delta (gefaltet), phi = Versatz (Drehwinkel). off_Re = pi/6 - fold(d).")
p("fuehrende Ordnung q -> 0-: e_Re(phi) = -1 + q |sin 3 phi|  (phi = Versatz, nicht delta). Mit delta = pi/6 - phi: e_Re(delta) = -1 + q |cos 3 delta|.")
Q = -1e-4


def V(d, sec, phi):
    if sec == "Im":
        return -np.cos(2 * (d - P / 4 - phi)) + Q * np.cos(3 * d)
    return np.cos(2 * (d - phi)) + Q * np.cos(3 * d)


def dV(d, sec, phi):
    s = 2 * np.sin(2 * (d - P / 4 - phi)) if sec == "Im" else -2 * np.sin(2 * (d - phi))
    return s - 3 * Q * np.sin(3 * d)


DG = np.linspace(0, 2 * P, 16001)[:-1]
HH = DG[1] - DG[0]


def dmin(sec, phi):
    v = V(DG, sec, phi)
    best = (np.inf, None)
    for k in np.argsort(v)[:12]:
        a, b = DG[k] - HH, DG[k] + HH
        if dV(a, sec, phi) * dV(b, sec, phi) > 0:
            continue
        d = brentq(lambda t: dV(t, sec, phi), a, b, xtol=1e-15)
        e = V(d, sec, phi)
        if e < best[0] - 1e-14:
            best = (e, d)
    return best


p("Kontrolle LO gegen exakte Minimierung bei q = -1e-4:")
for phv in (0.03, 0.1, 0.2):
    ex = dmin("Re", phv)[0]
    lo = -1 + Q * abs(math.sin(3 * phv))
    p(f"    phi = {phv}: e_Re exakt {ex:.10f}, LO {lo:.10f}, Abweichung {abs(ex-lo):.2e}")
qn = -0.0852
phs = np.linspace(0, P / 3, 60001)
eR = np.array([-1 + qn * abs(math.sin(3 * f)) for f in phs])
imin = int(np.argmin(eR))
imax = int(np.argmax(eR))
dl_min = P / 6 - phs[imin]
p(f"K3-a  e_Re(phi) im LO (q = {qn}): Minimum bei phi = {phs[imin]:.6f} (pi/6 = {P/6:.6f}), also delta = pi/6 - phi = {dl_min:.6f}; dort b^2 = {b2_closed(dl_min):+.6f}")
p(f"      Maximum (Knick) bei phi = {phs[imax]:.6f}, delta = {P/6 - phs[imax]:.6f}; dort b^2 = {b2_closed(P/6 - phs[imax]):+.3e}; e_Re = {eR[imax]:.6f}")
p(f"      e_Re(phi = 0, Baum) = {-1:.6f} ist das Maximum; e_Re faellt mit |phi| (Kraft vom Baum weg, H273 A1): Ableitung bei phi -> 0+: {qn*3:+.4f}")
p(f"      -> Das Minimum von e_Re(phi) liegt bei b^2 = 1/2 (delta = 0, entartetes Spektrum), nicht bei b^2 = 0. Bei b^2 = 0 hat e_Re einen Knick am HOECHSTEN Punkt.")
p("K3-b  Tree-Potential (phi = 0): V_Re(d) = cos 2d, Minimum bei d = pi/2, 3 pi/2; gefaltet delta = pi/6 -> dort b^2 = 0 (Baum Re).")
deq = np.linspace(0.0, P / 3, 20001)
Vt = np.array([math.cos(2 * (2 * P / 3 - d)) for d in deq])       # d_Feld = 2 pi/3 - delta (Darstellung eps = -1, k = 1), V = cos 2 d_Feld
p(f"      V_Re als Funktion des gefalteten delta (Darstellung d = 2 pi/3 - delta): Minimum bei delta = {deq[int(np.argmin(Vt))]:.6f} (pi/6 = {P/6:.6f})")
p("      Faktorisierung (exakt): V_Re = cos 2(delta + pi/3) = 2 cos^2(delta + pi/3) - 1 = 2 o^2 - 1 mit o = cos(delta + pi/3) = -cos(delta + 4 pi/3) (Amplitude einer Kopie);")
p("      dV/d delta = -4 sin(delta + pi/3) cos(delta + pi/3);  b^2 = cos(delta) cos(delta + pi/3). Gemeinsamer Faktor: cos(delta + pi/3) = -o.")
dd = np.linspace(-P, P, 4001)
mx1 = max(abs(math.cos(2 * (x + P / 3)) - (2 * math.cos(x + P / 3) ** 2 - 1)) for x in dd)
mx2 = max(abs((-2 * math.sin(2 * x + 2 * P / 3)) - (-4 * math.sin(x + P / 3) * math.cos(x + P / 3))) for x in dd)
mx3 = max(abs(b2_closed(x) - math.cos(x) * math.cos(x + P / 3)) for x in dd)
p(f"      Pruefung: V-Identitaet {mx1:.1e}, V'-Identitaet {mx2:.1e}, b^2-Identitaet {mx3:.1e}")
cf = []
for x in dd:
    if abs(math.cos(x + P / 3)) > 1e-3:
        cf.append(abs(b2_closed(x) / math.cos(x + P / 3) - math.cos(x)))
p(f"      b^2 / cos(delta + pi/3) = cos(delta): max Abweichung {max(cf):.1e}; (dV/d delta) / cos(delta + pi/3) = -4 sin(delta + pi/3)")
zV = [x for x in np.linspace(0, P / 3, 200001) if abs(-4 * math.sin(x + P / 3) * math.cos(x + P / 3)) < 1e-5]
zB = [x for x in np.linspace(0, P / 3, 200001) if abs(b2_closed(x)) < 1e-5]
p(f"      Nullstellen auf delta in [0, pi/3] (Gitter, |.| < 1e-5): V'(delta): {round(min(zV),5)} .. {round(max(zV),5)}; b^2(delta): {round(min(zB),5)} .. {round(max(zB),5)}; pi/6 = {P/6:.5f}")
p("      auf [0, pi/3] ist sin(delta + pi/3) > 0 und cos(delta) > 0: beide Nullstellen kommen allein vom Faktor cos(delta + pi/3), also delta = pi/6 (jeweils einfache Nullstelle)")
p("      -> Am Baum fallen Stationaritaet von V_Re und b^2 = 0 zusammen, weil beide den Faktor o = cos(delta + pi/3) tragen (V_Re = 2 o^2 - 1, b^2 = -(a^2/2) o_p o_q mit o = o_p).")

p("\nK3-c  Gegenprobe bei anderem K (K = 0,6; 2/3; 0,7): Lage der Nullstelle von b^2 und Lage der Minima des Tree-Potentials")
for K in (0.6, 2.0 / 3.0, 0.7):
    a = math.sqrt(6 * K - 2)
    # Nullstellen von b^2 auf [0, pi/3]
    grid = np.linspace(0.0, P / 3, 20001)
    vals = np.array([b2_num(d, K) for d in grid])
    zeros = []
    for i in range(len(grid) - 1):
        if vals[i] == 0 or vals[i] * vals[i + 1] < 0:
            zeros.append(brentq(lambda t: b2_num(t, K), grid[i], grid[i + 1], xtol=1e-15))
    # Faktorisierung b^2 = -(a^2/2) o_p o_q  mit p, q = die zwei Wurzeln mit groesserem |r|
    okf = True
    for d in np.linspace(0.01, P / 3 - 0.01, 200):
        r = brannen(d, K)
        o = (r - 1) / a
        order = np.argsort(abs(r))
        okf &= abs(b2_num(d, K) + (a ** 2 / 2) * o[order[1]] * o[order[2]]) < 1e-12
    p(f"    K = {K:.4f}: a^2 = {a**2:.4f}; Nullstelle(n) von b^2 auf [0, pi/3]: {[round(z, 9) for z in zeros]} (pi/6 = {P/6:.9f}); b^2 = -(a^2/2) o_p o_q gilt: {okf}")
p("    Das Tree-Potential V_Re(d) = cos 2d und e_Re(phi) (k490) enthalten K nicht: K geht nur ueber a in die Wurzeln, also in b^2 ein. Die Lage delta = pi/6 beider Bedingungen ist K-frei (o_p = 0 heisst r = 1).")
p("    Folge: die Koinzidenz (Baum = Stationaritaet von V_Re = Nullstelle von b^2) haengt NICHT am Wert K = 2/3; sie haengt am gemeinsamen Faktor o = 0. e_Re(phi): Minimum bei phi = pi/6 (delta = 0) fuer jedes K (K-frei).")
p("    Grenze: Annahme, dass das Potential (H225/H273) fuer K != 2/3 dieselbe Form hat; der Bestand rechnet es nur bei K = 2/3.")

# =============================================================== TEIL D
p("\n" + "=" * 110)
p("TEIL D: Tabelle Kandidat x (Ergebnis | ersetzt R1? | ersetzt R2? | neue Setzung noetig?)  [rein beschreibend, kein Urteil]")
p("=" * 110)
k1_frac = n_sel / 36
k2_key = ("sym", "abs")
def rng_of(key, k):
    out = FAM[key]
    if not out:
        return float("nan"), float("nan")
    v = np.array([o[k] for _, o in out[0]])
    return v.min(), v.max()


def fmt(key):
    return "; ".join(f"{nm} in [{rng_of(key, k)[0]:+.4f}, {rng_of(key, k)[1]:+.4f}]" for k, nm in (("s13", "sin^2 th13"), ("s12", "sin^2 th12"), ("s23", "sin^2 th23"), ("sd", "sin d_CP")))


rows = [
    ("K1 vorzeichenbehafteter gemeinsamer Versatz (delta-Koordinate) + Im-Positivitaet",
     f"waehlt den Re-Datenzweig in {n_sel} von 36 Darstellungswahlen ({k1_frac:.2f}); genau die mit eps_Re = eps_Im; phi-Vorzeichen darstellungsabhaengig",
     "nur bei gemeinsamer Darstellung (eps_Re = eps_Im), sonst nein", "nein", "ja: 'gleiche Orientierung der Sektoren' (= sigma_Re = sigma_Im, H378)"),
    ("K1' gemeinsame Drehung im Feldwinkel d (Bestand H221/H273)",
     "beide Re-Minima bleiben gleich tief; Im-Positivitaet waehlt nur Im (z_Im = 1, phi > 0); Re-Etikett offen (1 von 2 per Konvention)",
     "nein (nur Etikettenverknuepfung per Konvention)", "nein", "ja: Verknuepfung der Z2-Etiketten beider Sektoren"),
    ("K2 allgemeine komplex-symmetrische Form (|Diag| gleich)",
     f"Familie 4-dimensional (Diagonale exakt gleich: 3); Stichprobe: {fmt(('sym', 'abs'))}; reelle Loesung: th13 {ob_real['s13']:.5f}, th12 {ob_real['s12']:.5f}, th23 {ob_real['s23']:.3f}, |sin d_CP| 1",
     "nein", "nein: th13, th12, th23, d_CP aendern sich; reelle Form = Schnitt mit G = 1 (Ortsraum-Konjugation, H8-Involution)", "offen: noetig ist die Bedingung G = 1 (CP), im Bestand nur als H8/k256-Involution, nicht als Einschraenkung auf N-hat operationalisiert"),
    ("K2' hermitesche Form (zum Vergleich)",
     f"Familie 1-dimensional (Phase von b); Stichprobe: {fmt(('herm', 'abs'))}; th13 und th12 auf der Familie konstant (gleich dem reellen Wert), th23 und d_CP nicht", "nein", "nein: th23 und d_CP aendern sich", "ja, wie K2"),
    ("K3 e_Re-Minimum bei b^2 = 0",
     "e_Re(phi) hat bei b^2 = 0 (phi = 0) einen Knick am Maximum, Minimum bei delta = 0 (b^2 = 1/2); Tree-Potential V_Re = 2 o^2 - 1 und b^2 teilen den Faktor o = cos(delta + pi/3), K-frei",
     "nein (erklaert, warum der Baum auf dem Rand liegt, waehlt aber keinen Zweig)", "nein", "nein fuer die Koinzidenz selbst (Faktor o); die Zweigwahl bleibt offen"),
]
for r in rows:
    p(f"- {r[0]}")
    p(f"    Ergebnis: {r[1]}")
    p(f"    ersetzt R1 (Zweig)? {r[2]}")
    p(f"    ersetzt R2 (Form)? {r[3]}")
    p(f"    neue Setzung noetig? {r[4]}")
p("\nEnde.")
