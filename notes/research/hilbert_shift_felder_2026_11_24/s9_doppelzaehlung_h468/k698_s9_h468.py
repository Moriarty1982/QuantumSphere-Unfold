"""k698 (H468): Folgt sin delta_CP < 0 der Z01-Konfiguration ohne S9? Teile B und E gemaess Vorab_H468.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k698_s9_h468.py > k698_out.txt
Importe (nichts kopiert; Muster wie k661/k679/k688): k659 (-> k658 -> k525: model, S8, X, km), k684 (A2[(t, eps)]).
Konfiguration Z01 (H449): t = 0, Reihenfolge g, Lage a = -30 Grad - x/2, s_b = +1; (s, sign delta_e) = S8[c>0] aus der Kette (S6, S8; k658), NICHT aus S9.
Es gibt zwei Konventionen fuer sin delta_CP, beide gedruckt:
  (K) "Kette": model(sd = sign delta_e, s) mit den S8-Werten (s, sign delta_e) = (-1, -1): wie k661/k676/k679 (dort 'Basis sin dCP -0.97989', bez. Zeit-Einheit c = +1: sinZ = c * sd).
  (F) "k525/k688": full_model(P0) ohne S8-Werte (sign delta_e = +1, s = +1): |delta| = 101.5, sin delta = +0.98 (festes I, Vorzeichen nicht gesetzt); k688 K1-Kontrolle.
KEINE Eingabe aus S9/H125/J_CKM."""
import os, io, contextlib, math, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); base = os.path.join(HERE, "..")
def load(path, marker, name):
    s = open(path).read(); s = s[:s.index(marker)]
    ns = {"__name__": name, "__file__": path}
    cwd = os.getcwd(); os.chdir(os.path.dirname(path))
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(s, name, "exec"), ns)
    os.chdir(cwd); return ns
n59 = load(os.path.join(base, "versatz_brannen_h429", "k659_versatz_h429.py"), "\n# =====", "k659defs")
km = n59["km"]; model = n59["model"]; S8 = n59["S8"]; X = n59["X"]
P684 = os.path.join(base, "z5_zuordnung_h454", "k684_z5_h454.py")
n684 = {"__name__": "k684_import", "__file__": P684}
cwd = os.getcwd(); os.chdir(os.path.dirname(P684))
with contextlib.redirect_stdout(io.StringIO()): exec(compile(open(P684).read(), "k684", "exec"), n684)
os.chdir(cwd)
A2 = n684["A2"]; P0 = dict(km.P0); deg = np.degrees; rad = np.radians
HDR = "=" * 125
REG_SIN, REG_DCP = -0.97989, 258.5     # Register v5.10.0 ("with H125", gedruckt), k679_out.txt Basis
KAP = P0["lam"] * 6 * math.sqrt(2 / 3) * math.sin(X / 2)
A0 = -30.0 - deg(X) / 2
def Pa(a_eff): return KAP * (math.cos(rad(a_eff)) * km.E1 + math.sin(rad(a_eff)) * km.E2)
def aeff(a, s): return a + (180.0 if s < 0 else 0.0)
def jpmns(a): return math.sqrt(a["s12"] * (1 - a["s12"]) * a["s23"] * (1 - a["s23"]) * a["s13"]) * (1 - a["s13"]) * a["sd"]
SG, SD = S8[+1]
print(HDR); print("H468 (k698)  Z01 ohne S9: sin delta_CP, delta_CP, J_PMNS (Teile B, E gemaess Vorab_H468.md, ohne Urteil)"); print(HDR)
print(f"x = phi = {X:.10f} rad = {deg(X):.5f} Grad; Z01: a = -30 - x/2 = {A0:.6f} Grad; S8 aus der Kette (k658): c>0 -> (s, sign delta_e) = ({SG:+d}, {SD:+d}); c<0 (Spiegel) -> {S8[-1]}")
print("Eingaben: P0 aus k525 (beta, K, phi, m_e, m_mu, m_tau, lam, a0), S8 aus der Kette (S6, S8, H263-Paarung); keine S9/H125/J_CKM-Eingabe.")
print("\n--- (K) Kette: model(sd, +1, s_b, 'base', Pover = P(a_eff(a, s)))  [wie k661 ev]")
res = {}
for sb in (1, -1):
    for lab, a in (("a = Z01", A0), ("a -> 180 - a", 180 - A0)):
        F = model(SD, +1, sb, "base", False, Pover=Pa(aeff(a, SG))); an = F["ang"]; res[(sb, lab)] = F
        print(f"  s_b = {sb:+d}, {lab:13s}: s12 {an['s12']:.7f} s13 {an['s13']:.7f} s23 {an['s23']:.7f} | sin dCP {an['sd']:+.10f} dCP {an['dcp']:.5f} Grad | J_PMNS {jpmns(an):+.6e}")
B = res[(1, "a = Z01")]["ang"]; PART = res[(-1, "a -> 180 - a")]["ang"]
print("\nBasis (s_b = +1, Z01) gegen Register 'delta_CP, full model, with H125':")
print(f"  sin dCP = {B['sd']:+.12f}; Register {REG_SIN}; |Differenz| gegen die gedruckte 5-Stellen-Zahl = {abs(round(B['sd'], 5) - REG_SIN):.2e}")
print(f"  dCP = {B['dcp']:.6f} Grad; Register ~{REG_DCP}; |Differenz| (0.1 Grad gerundet) = {abs(round(B['dcp'], 1) - REG_DCP):.2e}; Vorzeichen sin dCP < 0: {B['sd'] < 0}")
print(f"  J_PMNS = {jpmns(B):+.8e}  (Standardformel J = c12 s12 c23 s23 c13^2 s13 sin d mit d in Grad: {math.sqrt(B['s12']*(1-B['s12'])*B['s23']*(1-B['s23'])*B['s13'])*(1-B['s13'])*math.sin(math.radians(B['dcp'])):+.8e})")
print(f"  Partner B2 (s_b = -1, a -> 180 - a): sin dCP = {PART['sd']:+.10f}, dCP = {PART['dcp']:.5f}; gleiche Winkel: {max(abs(B[k]-PART[k]) for k in ('s12','s13','s23')):.1e}; sin-Summe {B['sd']+PART['sd']:+.2e}")
# Zusatz: Rest gegen die aus k679_out.txt gelesene Zahl (ungerundet gedruckt: -0.97989) und k525-Standard
std = km.full_model(P0)
print("\n--- (F) k525/k688-Konvention: full_model(P0) (sign delta_e = +1, s = +1, edge = -1)")
print(f"  sin dCP = {std['sd']:+.15f}; dCP = {std['dcp']:.6f}; |sin dCP(K)| - |sin dCP(F)| = {abs(abs(B['sd']) - abs(std['sd'])):.2e}; sin dCP(K) + sin dCP(F) = {B['sd'] + std['sd']:+.2e} (Spiegelung); dCP(K) + dCP(F) = {B['dcp'] + std['dcp']:.6f}")
print("  Deutung: (F) liest delta_e und s nicht aus der Kette; die Kette (S8: sign delta_e = -1, s = -1) spiegelt delta_CP -> 360 - delta_CP. Das Vorzeichen kommt aus S8 (Kette), nicht aus S9.")
RK2 = abs(abs(B['sd']) - abs(std['sd']))
print(f"  Rest |Betrag|(K) - |Betrag|(F) < 1e-12: {RK2 < 1e-12}; Register-Betrag |dCP| = 101.5: |360 - dCP(K)| = {360 - B['dcp']:.5f}")
# k688-Kontrolle t = 0: Z01 ueber A2
v = A2[(0, 1)]; print(f"  k684 A2[(0,+1)]: a0 = {v['a0']:.6f}, edge_H = {v['edge']:+d}, a = {v['a']:+.6f}, Z01 exakt {v['hit']}, s_b-Etikett {v['sb']}")
# H176-Zeile (Register 'delta_CP': +-77.7, sin d < 0 (H125)): gleiche Kette?
print("\n--- Zeile 'delta_CP' (H176: +-77.7 Grad, 'sin delta < 0 (H125)'): Ein-Feld-Form P = tan(x)(K1 + K2)/sqrt2, x = 0.04478; Vorzeichen bei (s, sign delta_e) = (+1,+1) und = S8 (-1,-1)")
x176 = P0["xH176"]; Ph = math.tan(x176) * (km.K1 + km.K2) / math.sqrt(2.0)
for s_, sd_ in ((+1, +1), (-1, -1), (+1, -1), (-1, +1)):
    try:
        import scipy  # noqa
        # model benutzt X (phi) fuer N-hat; fuer H176 mit x176: eigener Aufruf ueber km.mixing mit Vorzeichen
        rho_d = None
        sq = np.sqrt(np.array((P0["me"], P0["mmu"], P0["mtau"]))); tgt = sq / sq[2]
        from scipy.optimize import least_squares
        Pm = s_ * Ph; Cm = lambda r, d: km.Cmat(r, sd_ * d)
        f = lambda q: np.sort(abs(np.linalg.eigvalsh(Cm(q[0], q[1]) + Pm)))
        rs = lambda q: (f(q)[:2] / f(q)[2] - tgt[:2]) / tgt[:2]
        r = least_squares(rs, [1.0, km.START_D], xtol=1e-15, ftol=1e-15, gtol=1e-15)
        U = km.eig_sorted(Cm(r.x[0], r.x[1]) + Pm)[1]; Un = km.eig_sorted(km.Nhat(math.pi / 6 - x176, +1, P0["K"]))[1]
        a = km.angles(U.conj().T @ Un)
        print(f"  (s, sign delta_e) = ({s_:+d},{sd_:+d}): s12 {a['s12']:.5f} s13 {a['s13']:.5f} s23 {a['s23']:.5f} sin d {a['sd']:+.5f} dCP {a['dcp']:.2f} (Fit-Rest {np.max(abs(r.fun)):.1e})")
    except Exception as ex:  # noqa: BLE001
        print(f"  ({s_:+d},{sd_:+d}): {ex}")
print("\n" + HDR + "\nE  S9 als Beziehung (J_CKM > 0 <=> sin delta_PMNS < 0) auf das Ergebnis der Kette angewandt (nicht blind, nur Vertraeglichkeit, K4)\n" + HDR)
J_CKM_PDG, up, dn = 3.08e-5, 0.15e-5, 0.13e-5
print(f"  sin dPMNS (Basis, Kette) = {B['sd']:+.5f} < 0: {B['sd'] < 0}  ->  mit S9: sign J_CKM = -sign(sin dPMNS) = {'+' if B['sd'] < 0 else '-'}")
print(f"  PDG: J_CKM = {J_CKM_PDG:.2e} (+{up:.2e} / -{dn:.2e}) > 0; Vorzeichen stimmt: {(B['sd'] < 0) == (J_CKM_PDG > 0)}")
print(f"  Partner (sin dPMNS = {PART['sd']:+.5f} > 0) gaebe mit S9 J_CKM < 0, gegen die Messung; H449: Partner unter S6, S8, H263 nicht erreichbar.")
print("  S9 gibt nur ein Vorzeichen, keinen Betrag. Ohne S9 ist J_CKM > 0 eine Folgerung (nicht blind: H125 und H325 kannten es; Messung bekannt).")
WL_SIN, WL_DCP, WL_J = -0.979887674250668440267180028070, 258.489362801269028355974637046, -0.0325464699794037783754350307741   # k698b_out.txt (Wolfram, 30 Stellen)
print(f"\nVergleich mit Wolfram (k698b_out.txt, 30 Stellen): sin dCP Python {B['sd']:+.16f} | WL {WL_SIN:+.16f} | |Diff| {abs(B['sd'] - WL_SIN):.2e}; dCP |Diff| {abs(B['dcp'] - WL_DCP):.2e}; J |Diff| {abs(jpmns(B) - WL_J):.2e}")
print("Ende k698.")
