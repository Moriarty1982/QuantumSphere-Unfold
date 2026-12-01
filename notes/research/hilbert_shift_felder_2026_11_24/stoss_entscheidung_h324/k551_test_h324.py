"""k551 (Test H324): Hat der erste Stoss zunaechst 50 % in beide Richtungen, und was legt die Richtung danach fest?
Vorab: Vorab_H324_Stoss_Entscheidung.md (Commit d3a5418). Sedenionen-Produkt und Objekte wie k550; Registermodell k525.
Aufruf aus diesem Ordner: python3 k551_test_h324.py > k551_out.txt
"""
import itertools
import math
import os
import sys

import numpy as np
import sympy as sp
from scipy.linalg import expm

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "abhaengigkeiten_modellgroessen_k525"))
import k525_modell as km  # noqa: E402

rng = np.random.default_rng(551)
BETA = 0.5494056410
GL = (1 + BETA ** 2) / (1 - BETA ** 2)

# ------------------------------------------------------------------------------------------- Teil A
print("=== Teil A: Ellipse psi = a e^(i w t) + b e^(-i w t), eps = (a - b)/(a + b) (exakt, sympy) ===")
eps, chi, A0, w = sp.symbols("epsilon chi A omega", real=True)
ap, bp = A0 * (1 + eps) / 2, A0 * (1 - eps) / 2            # +Stoss
am, bm = bp, ap                                          # -Stoss = Zeitumkehr-Bild
a_s = ap + sp.exp(sp.I * chi) * am
b_s = bp + sp.exp(sp.I * chi) * bm
Qs = sp.simplify(sp.expand((a_s * sp.conjugate(a_s) - b_s * sp.conjugate(b_s)).rewrite(sp.cos)))
print("A1 Ueberlagerung psi_+ + e^(i chi) psi_-: |a|^2 - |b|^2 =", Qs, " (Ladung null fuer jedes chi und jedes eps: wieder eine Linie)")
amp2 = sp.simplify(sp.expand((a_s * sp.conjugate(a_s)).rewrite(sp.cos)))
print("   |a|^2 = |b|^2 =", sp.factor(amp2), "; chi = 0:", sp.simplify(amp2.subs(chi, 0)), "(HS(0) selbst); chi = pi:", sp.simplify(amp2.subs(chi, sp.pi)), "(Linie quer, Amplitude ~ eps)")
Q = w * (ap ** 2 - bp ** 2)
En = w ** 2 * (ap ** 2 + bp ** 2)
print("A2 Q(eps) =", sp.factor(Q), "(ungerade unter Theta); E(eps) =", sp.factor(En), "(gerade); d2E/deps2 bei 0 =", sp.diff(En, eps, 2).subs(eps, 0), "> 0: HS(0) ist Minimum bei festem a + b")
r0, v, V = sp.symbols("r0 v", positive=True), None, sp.Function("V")
r0, v = r0
Egen = v ** 2 / 2 + V(r0 ** 2) / 2
print("   allgemeines V(|psi|^2), Umkehrpunkt r0 fest, Tangentialgeschwindigkeit v: E =", Egen, "; dE/dv bei 0 =", sp.diff(Egen, v).subs(v, 0), ", d2E/dv2 =", sp.diff(Egen, v, 2), "(keine Instabilitaet, kein ungerader Term)")

# ------------------------------------------------------------------------------------------- Teil B
print("\n=== Teil B: Entscheidung durch den HC laengs der Laufrichtung (Dublett der zwei Drehsinne) ===")
sz = np.diag([1.0, -1.0])


def kraus(m):
    return np.diag([math.sqrt((1 + m) / 2), math.sqrt((1 - m) / 2)]), np.diag([math.sqrt((1 - m) / 2), math.sqrt((1 + m) / 2)])


def eps_of(psi):
    a, b = abs(psi[0]), abs(psi[1])
    return (a - b) / (a + b)


hs0 = np.array([1.0, 1.0]) / math.sqrt(2)
worst_p, worst_theta = 0.0, 0.0
print("B1  m | p(+) | p(-) | eps nach +  | eps nach - | Theta-Bild?")
for m in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]:
    Kp, Km = kraus(m)
    up, um = Kp @ hs0, Km @ hs0
    pp, pm = up @ up, um @ um
    up, um = up / math.sqrt(pp), um / math.sqrt(pm)
    worst_p = max(worst_p, abs(pp - 0.5), abs(pm - 0.5))
    worst_theta = max(worst_theta, np.linalg.norm(up - um[::-1]))
    print(f"   {m:.1f} | {pp:.12f} | {pm:.12f} | {eps_of(up):+.6f} | {eps_of(um):+.6f} | Rest {np.linalg.norm(up - um[::-1]):.1e}")
print(f"   groesste Abweichung der Gewichte von 1/2: {worst_p:.1e}; groesster Rest 'Ausgang - ist Theta-Bild von Ausgang +': {worst_theta:.1e}")
print("   geschlossen: nach Ausgang + ist z = <sigma_z> = m und eps = tanh(artanh(m)/2), also m = 2 eps/(1 + eps^2)")
print("B2  Staerke m, die aus HS(0) in einem Schritt das Ziel-eps gibt:")
for lab, e in (("eps = 1/2 (erster Stoss 1/2 als Achsenverhaeltnis)", 0.5), ("eps = beta_sym (Zaehlpostulat)", BETA),
               ("eps = tanh(1/2) (Rapiditaet 1/2)", math.tanh(0.5)), ("eps = 1/2 ln 3 (Alternativlesart als Verhaeltnis)", 0.5 * math.log(3))):
    m = 2 * e / (1 + e * e)
    print(f"   {lab}: m = {m:.7f}; Gewichte der Kraus-Operatoren {(1+m)/2:.6f} : {(1-m)/2:.6f}; Rest-Kohaerenz sqrt(1 - m^2) = {math.sqrt(1-m*m):.7f}")
print(f"   Vergleich Bestand (H312): Zustand von M hat b = 1/gamma_L = {1/GL:.7f}; sqrt(1 - m^2) bei eps = beta_sym = {math.sqrt(1-(2*BETA/(1+BETA**2))**2):.7f}; "
      f"Gegenwelle Energieanteil (1 - m)/2 = {(1-2*BETA/(1+BETA**2))/2:.6f} (H312: 0,0780)")
print("B3  wiederholter schwacher HC (m = 0,1; 3000 Schritte; 20000 Verlaeufe): z -> (z +- m)/(1 +- m z) mit Gewicht (1 +- m z)/2 (Geschwindigkeitsaddition)")
m = 0.1
dz = math.atanh(m)
for lab, e0 in (("HS(0), eps = 0", 0.0), ("eps = 1/2", 0.5), ("eps = beta_sym", BETA)):
    z0 = 2 * e0 / (1 + e0 * e0)
    zeta = np.full(20000, math.atanh(z0))
    for _ in range(3000):
        up_ = rng.random(zeta.size) < (1 + m * np.tanh(zeta)) / 2
        zeta = zeta + np.where(up_, dz, -dz)
    frac = np.mean(zeta > 0)
    born = (1 + z0) / 2
    sig = math.sqrt(born * (1 - born) / zeta.size)
    print(f"   Start {lab}: Anteil mit Ende bei +: {frac:.4f}; Born-Gewicht a^2/(a^2 + b^2) = {born:.4f}; Abweichung {(frac-born)/sig if sig else 0:+.2f} sigma; "
          f"kleinstes |Rapiditaet| am Ende {np.min(abs(zeta)):.1f}")
print("B4  Qiskit: HS(0) auf Qubit 0, HC der Staerke m ueber Hilfs-Qubit 1 (gesteuerte Drehungen), exakte Gewichte aus dem Zustandsvektor")
try:
    import qiskit
    from qiskit import QuantumCircuit
    from qiskit.quantum_info import Statevector
    worst = 0.0
    for m in (0.1, 0.5, 0.8, 2 * BETA / (1 + BETA ** 2), 1.0):
        t0 = 2 * math.acos(math.sqrt((1 + m) / 2)); t1 = 2 * math.acos(math.sqrt((1 - m) / 2))
        qc = QuantumCircuit(2)
        qc.h(0)
        qc.x(0); qc.cry(t0, 0, 1); qc.x(0)
        qc.cry(t1, 0, 1)
        sv = np.asarray(Statevector.from_instruction(qc).data).reshape(2, 2)   # Index [Hilfs-Qubit, System]
        p0, p1 = np.sum(abs(sv[0]) ** 2), np.sum(abs(sv[1]) ** 2)
        e_plus = eps_of(sv[0] / math.sqrt(p0)); e_minus = eps_of(sv[1] / math.sqrt(p1))
        worst = max(worst, abs(p0 - 0.5), abs(e_plus + e_minus), abs(e_plus - math.tanh(math.atanh(min(m, 1 - 1e-16)) / 2)))
        print(f"   m = {m:.7f}: p(Hilfs-Qubit 0) = {p0:.12f}, p(1) = {p1:.12f}; eps = {e_plus:+.7f} / {e_minus:+.7f}")
    print(f"   Qiskit {qiskit.__version__}: groesste Abweichung von 1/2 bzw. von der Kraus-Formel: {worst:.1e}")
except ImportError:
    print("   Qiskit nicht installiert; Teil B4 ausgelassen")

# ------------------------------------------------------------------------------------------- Teil C
print("\n=== Teil C: Zeichnet G eine Stossrichtung aus? (Sedenionen, Objekte wie k550) ===")
N = 16


def conj(x):
    y = -x.copy(); y[0] = x[0]; return y


def mul(x, y):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b), mul(d, a) + mul(b, conj(c))])


E = np.eye(N); I = np.eye(N)
LB = [np.array([mul(E[i], E[k]) for k in range(N)]).T for i in range(N)]
RB = [np.array([mul(E[k], E[i]) for k in range(N)]).T for i in range(N)]
L8, R8 = LB[8], RB[8]
G = -0.5 * L8 - R8
J = np.linalg.inv(L8) @ R8
g = 0.5 * I + J
C = np.diag([1.0] * 8 + [-1.0] * 8)
KK = np.diag([1.0] + [-1.0] * 15)
PSI = np.eye(N)
c3, s3 = np.cos(2 * np.pi / 3), np.sin(2 * np.pi / 3)
for i in range(1, 8):
    PSI[i, i] = c3; PSI[i, 8 + i] = -s3; PSI[8 + i, i] = s3; PSI[8 + i, 8 + i] = c3
XT = expm(np.pi / 3 * G) @ C


def uvec(t, i):
    v = np.zeros(N); v[i] = np.cos(t); v[8 + i] = np.sin(t); return v


def Lvec(v):
    return sum(v[i] * LB[i] for i in range(N))


def Rvec(v):
    return sum(v[i] * RB[i] for i in range(N))


def in_span(M, basis):
    B = np.array([b.ravel() for b in basis]).T
    co, *_ = np.linalg.lstsq(B, M.ravel(), rcond=None)
    return co, np.linalg.norm(B @ co - M.ravel())


def klass(M, ref):
    if np.linalg.norm(M - ref) < 1e-10:
        return "+"
    if np.linalg.norm(M + ref) < 1e-10:
        return "-"
    return "anders"


print(f"Kontrollen: C Automorphismus (Rest {max(np.linalg.norm(C @ mul(x, y) - mul(C @ x, C @ y)) for x, y in [(rng.normal(size=N), rng.normal(size=N)) for _ in range(200)]):.1e}); "
      f"K Antiautomorphismus (Rest {max(np.linalg.norm(KK @ mul(x, y) - mul(KK @ y, KK @ x)) for x, y in [(rng.normal(size=N), rng.normal(size=N)) for _ in range(200)]):.1e}); "
      f"K L(e8) K = -R(e8): Rest {np.linalg.norm(KK @ L8 @ KK + R8):.1e}")
gens = {"C": C, "K": KK, "psi": PSI, "J": J, "X_T": XT}
print("Abbildung A | A G A^-1 | A L(e8) A^-1 | A J A^-1 | A g A^-1 | D_theta -> ?")
for name, A in gens.items():
    Ai = np.linalg.inv(A)
    imG = A @ G @ Ai
    co, rest = in_span(imG, [L8, R8])
    # D_theta
    th = 0.37
    D = Lvec(uvec(th, 1))
    imD = A @ D @ Ai
    cand = {"L(u_-theta)": Lvec(uvec(-th, 1)), "L(u_theta)": D, "-R(u_theta)": -Rvec(uvec(th, 1)), "L(u_(pi/3-theta))": Lvec(uvec(np.pi / 3 - th, 1)),
            "L(u_(theta+2pi/3))": Lvec(uvec(th + 2 * np.pi / 3, 1)), "R(u_theta)": Rvec(uvec(th, 1)), "-R(u_-theta)": -Rvec(uvec(-th, 1))}
    hit = [k for k, v_ in cand.items() if np.linalg.norm(imD - v_) < 1e-10]
    print(f"  {name:4s} | {klass(imG, G):6s} (= {co[0]:+.3f} L8 {co[1]:+.3f} R8, Rest {rest:.0e}) | {klass(A @ L8 @ Ai, L8):6s} | {klass(A @ J @ Ai, J):6s} | {klass(A @ g @ Ai, g):6s} | {hit if hit else 'kein Kandidat'}")
print("Woerter aus C, K, psi (Laenge 1 bis 3): Bild von G")
tab = {}
for n in (1, 2, 3):
    for wd in itertools.product(["C", "K", "psi"], repeat=n):
        A = I.copy()
        for s_ in wd:
            A = A @ gens[s_]
        imG = A @ G @ np.linalg.inv(A)
        co, rest = in_span(imG, [L8, R8])
        key = (round(co[0], 6) + 0.0, round(co[1], 6) + 0.0, rest < 1e-9)
        tab.setdefault(key, []).append("".join(wd if n == 1 else [x + "." for x in wd]).rstrip("."))
for key, wds in sorted(tab.items()):
    nK = {w_.count("K") % 2 for w_ in wds}; nC = {w_.replace("psi", "").count("C") % 2 for w_ in wds}
    print(f"  Bild = {key[0]:+.1f} L(e8) {key[1]:+.1f} R(e8) (im Spann: {key[2]}): {len(wds)} Woerter; Zahl der K modulo 2: {sorted(nK)}; Zahl der C modulo 2: {sorted(nC)}")
print("  (G = -0.5 L(e8) - 1.0 R(e8); -G = +0.5 L(e8) + 1.0 R(e8); Handtausch waere -1.0 L(e8) - 0.5 R(e8) oder sein Negatives)")
worst = 0.0
for _ in range(50):
    x = rng.normal(); p0 = rng.normal(size=N)
    worst = max(worst, np.linalg.norm(C @ expm(x * G) @ p0 - expm(-x * G) @ C @ p0))
print(f"Feldregel psi' = G psi: C psi(x) loest sie mit x8 -> -x8 (Rest {worst:.1e})  => G ist unter der Zeitumkehr kovariant, keine Stossrichtung bevorzugt")
ev = np.linalg.eigvals(G)
print(f"Spektrum von G: Realteile max {np.max(abs(ev.real)):.1e} (rein imaginaer: Drehung, kein Wachstum, keine Instabilitaet laengs der Tiefe); Imaginaerteile {sorted(set(np.round(ev.imag, 6)))}")
# Was unterscheidet G von seinem Hand-Bild? Kern : Richtungen
Gh = KK @ G @ KK
for lab, M in (("G", G), ("K G K (Hand-Bild)", Gh)):
    kern = (M @ E[0]) @ (L8 @ E[0]); rich = (M @ E[1]) @ (L8 @ E[1])
    print(f"  {lab}: in Einheiten von L(e8) auf dem Kern {kern:+.2f}, auf den Richtungen {rich:+.2f}  (Verhaeltnis {kern/rich:+.1f})")

# ------------------------------------------------------------------------------------------- Teil D
print("\n=== Teil D: Registerzeilen (Modell k525) im Zweig und im Zeitumkehr-Spiegel ===")
p = dict(km.P0)
rows0 = km.rows(p)
f0 = km.full_model(p); f0m = km.full_model(p, s=-1)
orig = dict(brannen=km.brannen, ratios=km.ratios_k224, Cmat=km.Cmat, mixing=km.mixing)
km.brannen = lambda d, K: orig["brannen"](-d, K)
km.ratios_k224 = lambda r2, th: orig["ratios"](r2, -th)
km.Cmat = lambda rho, d: orig["Cmat"](rho, -d)
km.mixing = lambda P, x_nu, masses, K, sb=1: orig["mixing"](np.conj(P), x_nu, masses, K, sb)
pm_ = dict(p); pm_["beta"] = -p["beta"]
rows1 = km.rows(pm_)
f1 = km.full_model(pm_); f1m = km.full_model(pm_, s=-1)
km.brannen, km.ratios_k224, km.Cmat, km.mixing = orig["brannen"], orig["ratios"], orig["Cmat"], orig["mixing"]
worst = 0.0
print("Zeile | Zweig | Spiegel | rel. Abweichung")
for k_ in rows0:
    a_, b_ = rows0[k_], rows1[k_]
    if "δ_CP" in k_:
        print(f"  {k_}: {a_:.4f} | {b_:.4f} | Summe {a_ + b_:.6f} (360 = Vorzeichenwechsel von δ_CP)")
        continue
    rel = abs(a_ - b_) / abs(a_)
    worst = max(worst, rel)
    print(f"  {k_}: {a_:.9g} | {b_:.9g} | {rel:.1e}")
print(f"groesste relative Abweichung der Betragszeilen: {worst:.1e}")
print(f"sin δ_CP: Zweig {f0['sd']:+.6f}, Spiegel {f1['sd']:+.6f}; |U_e1|^2: Zweig {f0['Ue1']:.6f}, Spiegel {f1['Ue1']:.6f}")
print("Vorzeichenbit: Parameter s umgeklappt (ohne Spiegel) gegen den Spiegel")
for lab, f in (("Zweig, s = +1", f0), ("Zweig, s = -1", f0m), ("Spiegel (P -> conj P), s = +1", f1), ("Spiegel, s = -1", f1m)):
    print(f"  {lab}: sin2 th12 = {f['s12']:.5f}, sin2 th13 = {f['s13']:.5f}, sin2 th23 = {f['s23']:.5f}, |U_e1|^2 = {f['Ue1']:.4f}, δ_CP = {f['dcp']:.2f} Grad")
print("  (E1, E2 sind i mal reell: conj P = -P; der Spiegel ist in dieser Schreibweise (delta_e, s) -> (-delta_e, -s) wie H268; das Bit S^ = s * sign(delta_e) ist gerade)")
