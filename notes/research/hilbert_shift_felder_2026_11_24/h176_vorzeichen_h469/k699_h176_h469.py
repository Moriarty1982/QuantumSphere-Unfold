"""k699 (H469): Folgt das Vorzeichen von sin delta_CP in der Ein-Feld-Zeile H176 ohne S9 aus dem Bestand? Teile A-D gemaess Vorab_H469.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k699_h176_h469.py > k699_out.txt
Importe (nichts kopiert): k525_modell (km: K1, K2, E1, E2, Nhat, Cmat, eig_sorted, angles, T, P0), k659 (S8 der Kette aus k658; wie k698).
Konventionen: Frobenius-Skalarprodukt <A,B> = Re tr(A^dagger B). Ebene des vollen Modells = span(E1, E2) in G_anti (i * reell antisymmetrisch, 3-dim).
Stellung des vollen Modells (H261/H263): P = s*kappa*(cos a E1 + sin a E2), kappa = 4 sqrt(2/3) sin(x/2) (lam = 2/3), a = -30 Grad - x/2 (Z01).
Ein-Feld-Form (H176/k373): P = tan(x) (K1+K2)/sqrt2, x = 0.04478, Nhat bei pi/6 - x.
(s, sign delta_e): sign delta_e = -1 bedeutet Cmat(rho, -d); alle Rechnungen mit Massenfit der geladenen Leptonen exakt (Rest gedruckt)."""
import os, io, contextlib, math, sys
import numpy as np
from scipy.optimize import least_squares
HERE = os.path.dirname(os.path.abspath(__file__)); base = os.path.join(HERE, "..")
sys.path.insert(0, os.path.join(base, "..", "abhaengigkeiten_modellgroessen_k525"))
import k525_modell as km
p659 = os.path.join(base, "versatz_brannen_h429", "k659_versatz_h429.py")
s = open(p659).read(); s = s[:s.index("\n# =====")]
ns = {"__name__": "k659defs", "__file__": p659}
cwd = os.getcwd(); os.chdir(os.path.dirname(p659))
with contextlib.redirect_stdout(io.StringIO()): exec(compile(s, "k659defs", "exec"), ns)
os.chdir(cwd)
S8 = ns["S8"]; SG, SD = S8[+1]
deg = math.degrees; rad = math.radians; R2 = math.sqrt(2.0)
P0 = dict(km.P0); PHI = P0["phi"]; X176 = P0["xH176"]; KK = P0["K"]; MS = (P0["me"], P0["mmu"], P0["mtau"])
HDR = "=" * 125
def ip(A, B): return float(np.real(np.trace(A.conj().T @ B)))
def nrm(A): return math.sqrt(ip(A, A))
def mix(P, xnu, sd=+1, sb=+1):
    """PMNS fuer Ladungssektor Cmat(rho, sd*d) + P, Neutrinos Nhat(pi/6 - xnu, sb). Gibt dict + |V|."""
    sq = np.sqrt(np.array(MS)); tgt = sq / sq[2]
    f = lambda q: np.sort(abs(np.linalg.eigvalsh(km.Cmat(q[0], sd * q[1]) + P)))
    r = least_squares(lambda q: (f(q)[:2] / f(q)[2] - tgt[:2]) / tgt[:2], [1.0, km.START_D], xtol=1e-15, ftol=1e-15, gtol=1e-15)
    U = km.eig_sorted(km.Cmat(r.x[0], sd * r.x[1]) + P)[1]; Un = km.eig_sorted(km.Nhat(math.pi / 6 - xnu, sb, KK))[1]
    V = U.conj().T @ Un; a = km.angles(V); a["rest"] = float(np.max(abs(r.fun))); a["V"] = abs(V)
    a["J"] = math.sqrt(a["s12"] * (1 - a["s12"]) * a["s23"] * (1 - a["s23"]) * a["s13"]) * (1 - a["s13"]) * a["sd"]
    return a
def line(a): return f"s12 {a['s12']:.7f} s13 {a['s13']:.7f} s23 {a['s23']:.7f} | sin d {a['sd']:+.8f} d {a['dcp']:.4f} Grad | J {a['J']:+.6e} | Fit-Rest {a['rest']:.1e}"
def Pst(kap, a_deg): return kap * (math.cos(rad(a_deg)) * km.E1 + math.sin(rad(a_deg)) * km.E2)
kapF = lambda x: P0["lam"] * 6 * math.sqrt(2 / 3) * math.sin(x / 2)
A0 = -30.0 - deg(PHI) / 2
u = (km.K1 + km.K2) / R2
print(HDR); print("H469 (k699)  Vorzeichen der Ein-Feld-Zeile H176 ohne S9: Teile A-D gemaess Vorab_H469.md (ohne Urteil)"); print(HDR)
print(f"phi = {PHI:.10f} (voll), x_H176 = {X176}; Differenz x - phi = {X176 - PHI:.6f}; Z01: a = -30 - phi/2 = {A0:.6f} Grad; S8 (Kette, c>0): (s, sign delta_e) = ({SG:+d}, {SD:+d})")

print("\n" + HDR + "\nA  Richtung der Ein-Feld-Stoerung gegen die Ebene des vollen Modells (gleiche Basis: Frobenius-Koordinaten in G_anti)\n" + HDR)
c1, c2 = ip(km.E1, u), ip(km.E2, u); res = u - c1 * km.E1 - c2 * km.E2
print(f"Orthonormal: <E1,E1> = {ip(km.E1, km.E1):.12f}, <E2,E2> = {ip(km.E2, km.E2):.12f}, <E1,E2> = {ip(km.E1, km.E2):+.1e}; K1, K2: <K1,K1> = {ip(km.K1, km.K1):.6f}, <K2,K2> = {ip(km.K2, km.K2):.6f}, <K1,K2> = {ip(km.K1, km.K2):+.1e}")
print(f"u = (K1+K2)/sqrt2: |u|^2 = {ip(u, u):.12f}; Koordinaten (E1, E2) = ({c1:+.12f}, {c2:+.12f}); exakt (1, -sqrt(2/3)) = (1, {-math.sqrt(2/3):+.12f})")
print(f"Anteil ausserhalb der Ebene |res|^2/|u|^2 = {ip(res, res) / ip(u, u):.12f} (exakt 1/6 = {1/6:.12f}); Winkel zur Ebene = {deg(math.asin(math.sqrt(ip(res, res) / ip(u, u)))):.6f} Grad")
nvec = 1j * (km.E(0, 1) - km.E(1, 0) + km.E(0, 2) - km.E(2, 0) + km.E(1, 2) - km.E(2, 1)); nvec = nvec / nrm(nvec)
print(f"Rest liegt in Richtung des zyklischen Erzeugers n = i(A01 + A02 + A12)/|.|: |<n,res>| / |res| = {abs(ip(nvec, res)) / nrm(res):.12f}; <n,E1> = {ip(nvec, km.E1):+.1e}, <n,E2> = {ip(nvec, km.E2):+.1e}")
a176 = deg(math.atan2(c2, c1))
print(f"Richtungswinkel der Projektion von +u in der Ebene: a_176 = {a176:.8f} Grad (= -arctan sqrt(2/3), unabhaengig von x); Z01: a = {A0:.8f} Grad; Differenz = {a176 - A0:+.6f} Grad")
cands = []
for k in range(3):
    for sg in (0, 180):
        for nm, a0 in (("a=-30-phi/2+120k", -30 - deg(PHI) / 2), ("a=-30+phi/2+120k (Z11)", -30 + deg(PHI) / 2)):
            a = a0 + 120 * k + sg; d = math.cos(rad(a)) * km.E1 + math.sin(rad(a)) * km.E2
            cands.append((nrm(u / nrm(u) - d), a % 360, nm, k, sg))
cands.sort(); print("Naechste Stellungen (Kopie k, Vorzeichen s) des vollen Modells: Abstand der Einheitsrichtungen |u/|u| - d(a)|:")
for c in cands[:4]: print(f"   a = {c[1]:9.4f} Grad ({c[2]}, Kopie {c[3]}, +180: {c[4]}): Abstand {c[0]:.6f}")
print(f"Kleinster Abstand {cands[0][0]:.6f} (K1 verlangt < 1e-12); Winkel zwischen u und der naechsten Stellung = {deg(math.acos(min(1, 1 - cands[0][0]**2 / 2))):.4f} Grad")
print("In der Ebene allein (Projektion von u gegen d(a)): Abstand der Einheitsrichtungen:", f"{abs(2*math.sin(rad(a176 - cands[0][1]) / 2)):.6f}")
print("Fazit A: die Richtung (K1+K2)/sqrt2 liegt nicht in der Ebene (1/6 ausserhalb, zyklische Richtung) und ihre Projektion hat a = -39,23 Grad, nicht -31,13 Grad (und nicht eine der Kopien); x kommt in a_176 nicht vor, in a(Z01) nur als -x/2.")

print("\n" + HDR + "\nB  Abbildung x <-> (phi, kappa, a, s, sb) und PMNS-Vergleich\n" + HDR)
kap_p = math.tan(X176) * math.hypot(c1, c2)
print(f"Staerke: Ein-Feld: tan x |u| = {math.tan(X176) * nrm(u):.6f} (Gesamt), in der Ebene tan x sqrt(5/3) = {kap_p:.6f}; voll: kappa(phi) = {kapF(PHI):.6f}, kappa(x_H176) = {kapF(X176):.6f} (H261: 2 sqrt(2/3) x = {2*math.sqrt(2/3)*X176:.6f})")
print(f"Verhaeltnis Ein-Feld (Ebene) / voll bei x_H176: {kap_p / kapF(X176):.6f}; bei phi: {kap_p / kapF(PHI):.6f}. Keine Abbildung x -> kappa macht beide gleich, die Richtung bleibt verschieden (A).")
configs = [
    ("H176 Ein-Feld (x=0.04478, +tan x u)", math.tan(X176) * u, X176),
    ("Projektion in die Ebene (a_176, kappa_p, x=0.04478)", Pst(kap_p, a176), X176),
    ("Voll Z01 bei x = 0.04478 (a = -30 - x/2, kappa(x))", Pst(kapF(X176), -30 - deg(X176) / 2), X176),
    ("Voll Z01 nativ (phi = 0.03958; Register Zeile full model)", Pst(kapF(PHI), A0), PHI),
]
R = {}
for nm, P, xn in configs:
    R[nm] = mix(P, xn, +1); print(f"  {nm}:\n      {line(R[nm])}")
ref = R[configs[0][0]]
print("\n|U| und Abweichungen (Basis sd = +1, d. h. Konvention F; die Spiegelung sd = -1 aendert |U| und J nicht):")
for nm, P, xn in configs:
    r = R[nm]; dV = np.max(abs(r["V"] - ref["V"]))
    print(f"  {nm[:58]:58s} max|dU| gegen H176 = {dV:.4e}; dJ = {r['J'] - ref['J']:+.3e}; d(sin d) = {r['sd'] - ref['sd']:+.3e}; d(s12, s13, s23) = ({r['s12']-ref['s12']:+.1e}, {r['s13']-ref['s13']:+.1e}, {r['s23']-ref['s23']:+.1e})")
print("|U| H176:\n", np.array2string(ref["V"], precision=6, suppress_small=True))
print("|U| Voll Z01 bei x = 0.04478:\n", np.array2string(R[configs[2][0]]["V"], precision=6, suppress_small=True))
print("Fuehrende Ordnung: Skalierung x -> x/2, x/4 (P und Nhat zusammen; Massenfit gleich), max|dU| H176 gegen Projektion und gegen Voll Z01(x):")
for fct in (1.0, 0.5, 0.25):
    x = X176 * fct; h = mix(math.tan(x) * u, x); pr = mix(Pst(math.tan(x) * math.hypot(c1, c2), a176), x); zv = mix(Pst(kapF(x), -30 - deg(x) / 2), x)
    print(f"   x = {x:.6f}: max|dU|(H176,Proj) = {np.max(abs(h['V']-pr['V'])):.3e}; max|dU|(H176,Voll Z01(x)) = {np.max(abs(h['V']-zv['V'])):.3e}; s12: H176 {h['s12']:.5f}, Voll {zv['s12']:.5f}; s13 {h['s13']:.5f}, {zv['s13']:.5f}")
vol = R[configs[3][0]]
print("\nK4-Vergleich (Groessenordnung): Abweichung H176-Zeile gegen Register-Zeile full model (gedruckt):")
print(f"   s12 {ref['s12']:.5f} vs {vol['s12']:.5f} (d {ref['s12']-vol['s12']:+.5f}); s13 {ref['s13']:.5f} vs {vol['s13']:.5f} (d {ref['s13']-vol['s13']:+.5f}); s23 {ref['s23']:.5f} vs {vol['s23']:.5f} (d {ref['s23']-vol['s23']:+.5f}); |sin d| {abs(ref['sd']):.5f} vs {abs(vol['sd']):.5f}")
zx = R[configs[2][0]]
print(f"   Dieselben Groessen H176 gegen Voll Z01 bei x = 0.04478: d s12 {ref['s12']-zx['s12']:+.5f}, d s13 {ref['s13']-zx['s13']:+.5f}, d s23 {ref['s23']-zx['s23']:+.5f}, d|sin d| {abs(ref['sd'])-abs(zx['sd']):+.5f}")

print("\n" + HDR + "\nC  Vorzeichen von x unter B4 (t = 0), S6, S8 ohne S9\n" + HDR)
print("Bausteine: (i) Z01 (B4, H263): Stellung P_F = +kappa d(a = -30 - phi/2) mit sd = +1 gibt die Konvention F (sin d > 0). (ii) S8-Kette (S6, S8; k658): (s, sign delta_e) = (-1,-1) wirkt als P -> -P und Cmat(rho,d) -> Cmat(rho,-d).")
print("      Wegen conj(i*reell antisymmetrisch) = -(.) und reeller Nhat ist (s, sd) = (-1,-1) exakt die komplexe Konjugation von (+1,+1): gleiche |U|, sin d -> -sin d.")
tab = {}
for sg_, sd_ in ((+1, +1), (-1, -1), (+1, -1), (-1, +1)):
    tab[(sg_, sd_)] = mix(sg_ * math.tan(X176) * u, X176, sd_); print(f"  H176-Form, (s, sd) = ({sg_:+d},{sd_:+d}): {line(tab[(sg_, sd_)])}")
print(f"  Konjugationskontrolle: max|dU| (+1,+1)/(-1,-1) = {np.max(abs(tab[(1,1)]['V']-tab[(-1,-1)]['V'])):.1e}; sin d-Summe {tab[(1,1)]['sd'] + tab[(-1,-1)]['sd']:+.1e}")
print("Z01 (Kette) zur Kontrolle, gleiches Verfahren bei phi:")
for sg_, sd_ in ((+1, +1), (-1, -1), (+1, -1), (-1, +1)):
    z = mix(sg_ * Pst(kapF(PHI), A0), PHI, sd_); print(f"  Voll Z01, (s, sd) = ({sg_:+d},{sd_:+d}): {line(z)}")
print("\nWas die Abbildung liefert und was nicht:")
print(f"  (a) Die Winkel (s12, s13, s23) passen nur zu den Paaren (s,sd) = (+1,+1), (-1,-1) (Produkt s*sd = +1); (+1,-1), (-1,+1) geben s12 {tab[(1,-1)]['s12']:.4f} (anderer Zweig). Das gilt fuer die H176-Form und fuer Z01 gleich.")
print(f"  (b) Das Produkt s*sd = +1 steht in S8 ((-1)*(-1)) und im Winkelfit; der Absolutwert sd = -1 (und damit sin d < 0) kommt in beiden Faellen NUR aus der S8-Ablesung der Kette. Die Abbildung (A) liefert dafuer nichts: sie existiert nicht (K1).")
print(f"  (c) Das relative Vorzeichen +tan x (Fall kappa = +tan x aus k373, nach 16 Faellen gewaehlt) gegen die Richtung d(a_176 = {a176:.2f}) ist gegen Z01 (a = {A0:.2f}) nur naeherungsweise festgelegt: die naechste Stellung ist die mit s = +1 (Abstand {cands[0][0]:.3f}), die mit s = -1 hat Abstand {nrm(u / nrm(u) + (math.cos(rad(cands[0][1])) * km.E1 + math.sin(rad(cands[0][1])) * km.E2)):.3f}.")
print(f"  (d) S8 (s, sd) stammt aus den Feldern der Kette (k658: fields_from(D15, NC[0]), sigma_of, phase_rel), die zu Z01 gehoeren. Fuer die Ein-Feld-Form gibt es keine solche Felderkonfiguration (Richtung nicht in der Ebene). Der Wert ({SG:+d},{SD:+d}) ist hier ubertragen, nicht hergeleitet.")
print(f"  Ergebnis C (bedingt auf die Uebertragung): sin d = {tab[(-1,-1)]['sd']:+.5f}, d = {tab[(-1,-1)]['dcp']:.4f} Grad (= 360 - {360 - tab[(-1,-1)]['dcp']:.4f}; cos d = {math.cos(rad(tab[(-1,-1)]['dcp'])):+.4f}); Register-Zeile '77,7 Grad / zusammen 282 Grad': 360 - 77.7 = 282.3 ist der Quadrant cos d > 0, das Modell hat cos d < 0 ({257.71:.2f} Grad), vgl. H468.")

print("\n" + HDR + "\nD  Kontrolle: Gegenvorzeichen von x gegen B2-Partner und -G\n" + HDR)
Rr = np.array([[0, 0, 1], [0, 1, 0], [1, 0, 0]], float)
print(f"R K1 R = -K1: {np.allclose(Rr @ km.K1 @ Rr, -km.K1)}; R K2 R = +K2: {np.allclose(Rr @ km.K2 @ Rr, km.K2)}; R Nhat(sb) R = Nhat(-sb): {np.allclose(Rr @ km.Nhat(math.pi/6 - X176, 1, KK) @ Rr, km.Nhat(math.pi/6 - X176, -1, KK))}; R Cmat(rho,d) R = Cmat(rho,-d): {np.allclose(Rr @ km.Cmat(0.9, 0.7) @ Rr, km.Cmat(0.9, -0.7))}")
Ph = math.tan(X176) * u; Pp = -Rr @ Ph @ Rr
print(f"B2-Partner von +tan x u: P' = -R P R = tan x (K1 - K2)/sqrt2: {np.allclose(Pp, math.tan(X176) * (km.K1 - km.K2) / R2)}")
b2 = mix(Pp, X176, +1, -1)
print(f"  Partner (sb = -1, sd = +1): {line(b2)}")
print(f"  gleiche Winkel wie H176 (+1,+1): max|d(s12,s13,s23)| = {max(abs(b2[k]-tab[(1,1)][k]) for k in ('s12','s13','s23')):.1e}; sin d + sin d(H176) = {b2['sd'] + tab[(1,1)]['sd']:+.2e}")
print(f"  Gegenvorzeichen von tan x bei festem sd: (-1,+1) s12 {tab[(-1,1)]['s12']:.5f} s13 {tab[(-1,1)]['s13']:.5f} sin d {tab[(-1,1)]['sd']:+.5f}: andere Winkel, also kein Partner (kein B2, kein G-Spiegel).")
for sgx in (+1, -1):
    xn = sgx * X176; q = mix(math.tan(xn) * u, xn, +1)
    print(f"  x -> {'+' if sgx>0 else '-'}x (tan und Neutrinoversatz zusammen), sd = +1: {line(q)}")
print(f"  -G als komplexe Konjugation ((s, sd) = (-1,-1) statt (+1,+1)): sin d = {tab[(-1,-1)]['sd']:+.5f} bei gleichen Winkeln; das ist die S8-Wahl selbst, nicht ein Partner.")
print(f"  B2-Partner in Konvention F (sd = +1, sb = -1): sin d = {b2['sd']:+.5f}; in der Kette (sd = -1) kehrt sich das um (+{abs(b2['sd']):.5f}). Gegenvorzeichen heisst also B2-Partner oder -G, nicht ein anderes x (x -> -x oder tan x -> -tan x aendern die Winkel).")
print("  H449: unter S6, S8, H263 ist fuer Z01 nur die Basis (sb = +1, sd = -1) erreichbar; fuer die H176-Form ist das nicht neu hergeleitet (siehe C(d)).")
print("\nEnde k699.")
