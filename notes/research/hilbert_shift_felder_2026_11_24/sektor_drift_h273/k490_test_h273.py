"""k490 (Test H273): Was passiert, wenn die Sektoren auseinanderdriften?
Vorab: Vorab_H273_Sektor_Drift.md (Commit 381edfd, vor der Rechnung). Modell H225: getrennte Drehwinkel phi_Im, phi_Re,
E = e_Im(phi_Im) + e_Re(phi_Re), e_S(phi) = min_delta V_S(delta; phi), q = -0.0852, r = 0.
Aufruf aus diesem Ordner: python3 k490_test_h273.py > k490_out.txt
"""
import math
import numpy as np
from scipy.optimize import brentq, minimize_scalar

Q = -0.0852  # wird fuer die LO-Kontrolle kurz umgesetzt
XL = math.pi / 12 - 0.2222220470731      # Lepton-Versatz (Repo)
XNU, SXNU = 0.04336, 0.00213             # H213
DG = np.linspace(0, 2 * np.pi, 16001)[:-1]
H = DG[1] - DG[0]


def V(d, sec, phi):
    if sec == "Im":
        return -np.cos(2 * (d - np.pi / 4 - phi)) + Q * np.cos(3 * d)
    return np.cos(2 * (d - phi)) + Q * np.cos(3 * d)


def dV(d, sec, phi):
    s = 2 * np.sin(2 * (d - np.pi / 4 - phi)) if sec == "Im" else -2 * np.sin(2 * (d - phi))
    return s - 3 * Q * np.sin(3 * d)


def dmin(sec, phi):
    v = V(DG, sec, phi)
    best = (np.inf, None)
    for k in np.argsort(v)[:12]:
        a, b = DG[k] - H, DG[k] + H
        if dV(a, sec, phi) * dV(b, sec, phi) > 0:
            continue
        d = brentq(lambda t: dV(t, sec, phi), a, b, xtol=1e-15)
        e = V(d, sec, phi)
        if e < best[0] - 1e-14:
            best = (e, d)
    return best


def fold(d):
    d = d % (2 * np.pi / 3)
    return min(d, 2 * np.pi / 3 - d)


def e(sec, phi):
    return dmin(sec, phi)[0]


def off(sec, phi):
    d = dmin(sec, phi)[1]
    return (np.pi / 12 if sec == "Im" else np.pi / 6) - fold(d)


def de(sec, phi):
    """Envelope: e'(phi) = dV/dphi am Minimum"""
    d = dmin(sec, phi)[1]
    if sec == "Im":
        return -2 * np.sin(2 * (d - np.pi / 4 - phi))
    return 2 * np.sin(2 * (d - phi))


def num_d(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)


def roots(d):
    return np.array([1 + math.sqrt(2) * math.cos(d + 2 * math.pi * k / 3) for k in range(3)])


def masses(sec, o):
    """Massen (sortiert, feste Skala mu=1) aus Versatz o; Im: delta = pi/12 - o, Re: delta = pi/6 - o"""
    d = (math.pi / 12 if sec == "Im" else math.pi / 6) - o
    return np.sort(roots(d) ** 2)


def R_of(o):
    m = masses("Re", o)
    return (m[1] ** 2 - m[0] ** 2) / (m[2] ** 2 - m[0] ** 2)


def sum_fixed31(o):
    m = masses("Re", o)
    s = math.sqrt(2.511e-3 / (m[2] ** 2 - m[0] ** 2))
    return s * m.sum()


print("=" * 100)
print("H273 (k490)  Sektor-Drift: getrennte Drehwinkel phi_Im, phi_Re im Modell H225 (q = -0.0852, r = 0)")
print("=" * 100)

# Kontrolle Tausch e_Re(phi) = e_Im(pi/4 - phi)
mx = max(abs(e("Re", p) - e("Im", math.pi / 4 - p)) for p in np.linspace(0, math.pi, 37))
print(f"Kontrolle Tausch max|e_Re(phi) - e_Im(pi/4 - phi)| = {mx:.2e}")

# Datenpunkt bei endlichem q (Vorab-Definition)
print("\nDatenpunkt bei endlichem q = -0.0852 (globale delta-Minimierung, Definition der Vorab-Notiz):")
oR_min = min(off("Re", p) for p in np.linspace(-math.pi / 3, math.pi / 3, 481))
oI_rng = [off("Im", p) for p in np.linspace(-0.2, 0.2, 81)]
print(f"  off_Re(phi) >= {oR_min:.6f} fuer alle phi: x_nu = {XNU} ist im Re-Sektor bei q = -0.0852 NICHT erreichbar"
      f" ({(XNU - oR_min)/SXNU:+.1f} sigma(x_nu)); off_Im(0) = {off('Im', 0.0):.6f} (= x_l bei phi = 0, H167-Fit)")
print("  -> Teil A wird in fuehrender Ordnung q -> 0- ausgewertet (wie H225a/H228B, dort off_S = phi_S exakt); endliches q nur als Bericht.")

# ---- Teil A, fuehrende Ordnung ----
# H225a: e_Im = -1 + q |cos(pi/4 - 3 phi)|, e_Re = -1 + q |sin 3 phi|  (q < 0)
q0 = Q


def eI0(p):
    return -1 + q0 * abs(math.cos(math.pi / 4 - 3 * p))


def eR0(p):
    return -1 + q0 * abs(math.sin(3 * p))


print("\nKontrolle fuehrende Ordnung gegen exakte Minimierung bei q = -1e-4 (Tausch-Spiegel, phi in (0, pi/4)):")
QS = Q
for p in (0.03, 0.1, 0.2):
    Q = -1e-4
    ex_I, ex_R = e("Im", p), e("Re", p)
    q0 = -1e-4
    print(f"  phi = {p}: e_Im exakt {ex_I:.10f} vs LO {eI0(p):.10f};  e_Re exakt {ex_R:.10f} vs LO {eR0(p):.10f};  off_Im {off('Im', p):.6f}, off_Re {off('Re', p):.6f}")
Q = QS
q0 = Q

pI, pR = XL, XNU
print(f"\nDatenpunkt (LO): phi_Im = x_l = {pI:.10f}, phi_Re = x_nu = {pR}")
print("\nTeil A1  Kraefte am Datenpunkt (F = -e'), q = -0.0852 als Groesse der Kopplung")
FI = -num_d(eI0, pI)
FR = -num_d(eR0, pR)
FD, FS = (FI - FR) / 2, FI + FR
print(f"  F_Im = {FI:+.6f} (analytisch {3*q0*math.sin(math.pi/4-3*pI)*-1:+.6f}), F_Re = {FR:+.6f} (analytisch {-3*q0*math.cos(3*pR):+.6f})")
print(f"  F_Delta = (F_Im - F_Re)/2 = {FD:+.6f};  F_Sigma = F_Im + F_Re = {FS:+.6f}")
print(f"  d(phi_Re - phi_Im)/dt im Gradientenfluss = F_Re - F_Im = {FR - FI:+.6f} > 0: Abstand waechst" if FR > FI else
      f"  d(phi_Re - phi_Im)/dt = {FR - FI:+.6f}: Abstand schrumpft")
FI_c = -num_d(eI0, pR)
print(f"  zum Vergleich gemeinsamer Winkel bei phi = x_nu: F_Im = {FI_c:+.6f}, F_Re = {FR:+.6f} (Setzung phi_Im = phi_Re haelt sie nur durch Zwangskraft (F_Re - F_Im)/2 = {(FR-FI_c)/2:+.6f} zusammen)")

print("\nTeil A2  getrennte Minima in fuehrender Ordnung (analytisch: |cos(pi/4 - 3phi)| = 1 -> phi = pi/12; |sin 3phi| = 1 -> phi = pi/6, je mod pi/3)")
ph = np.linspace(0, math.pi / 3, 60001)
pIs = ph[np.argmin([eI0(p) for p in ph])]
pRs = ph[np.argmin([eR0(p) for p in ph])]
print(f"  phi_Im* = {pIs:.6f} (pi/12 = {math.pi/12:.6f}), phi_Re* = {pRs:.6f} (pi/6 = {math.pi/6:.6f}); Mittel = {(pIs+pRs)/2:.6f} (pi/8 = {math.pi/8:.6f})")
gap_end = abs(pRs - pIs)
print(f"  Endpunkt-Abstand |phi_Re* - phi_Im*| = {gap_end:.6f} (= pi/12; heute {abs(XNU - XL):.6f}, Faktor {gap_end/abs(XNU-XL):.0f})")
for sec, o in (("Im", pIs), ("Re", pRs)):
    m = masses(sec, o)
    d = (math.pi / 12 if sec == "Im" else math.pi / 6) - o
    print(f"  {sec}: delta = {d:+.6f}, m/m3 = {np.round(m/m[2], 6)}  (m1 = m2: entartet)")
for sec, o in (("Im", XL), ("Re", XNU)):
    m = masses(sec, o)
    print(f"  heute {sec}: m/m3 = {np.round(m/m[2], 6)}")
print(f"  Energien LO: Datenpunkt {eI0(pI)+eR0(pR):.6f}, gemeinsam pi/8 {eI0(math.pi/8)+eR0(math.pi/8):.6f}, getrennt {eI0(pIs)+eR0(pRs):.6f}")

print("\nTeil A2b  endliches q = -0.0852, exakte globale Minimierung (Bericht)")
ph2 = np.linspace(0, math.pi, 720, endpoint=False)
fin = {}
for sec in ("Im", "Re"):
    ev = np.array([e(sec, p) for p in ph2])
    out = []
    for i in range(len(ph2)):
        if ev[i] <= ev[i - 1] and ev[i] <= ev[(i + 1) % len(ph2)]:
            r = minimize_scalar(lambda t: e(sec, t), bracket=(ph2[i] - ph2[1], ph2[i], ph2[i] + ph2[1]), tol=1e-12)
            out.append((r.fun, r.x % math.pi))
    out.sort()
    uniq = []
    for v, p in out:
        if all(abs(p - u[1]) > 1e-5 for u in uniq):
            uniq.append((v, p))
    fin[sec] = uniq
    for v, p in uniq:
        d = dmin(sec, p)[1]
        m = np.sort(roots(fold(d)) ** 2)
        print(f"  {sec}: phi* = {p:.8f}, e = {v:.8f}, delta-Klasse = {fold(d):.6f}, m/m3 = {np.round(m/m[2], 6)}")
print(f"  Summe der getrennten Minima {fin['Im'][0][0] + fin['Re'][0][0]:.8f} gegen gemeinsames Minimum (pi/8) {e('Im', math.pi/8) + e('Re', math.pi/8):.8f}")
print(f"  Mittel der getrennten Winkel (Im, Re global) = {(fin['Im'][0][1] + fin['Re'][0][1])/2:.8f} mod pi/2 -> {((fin['Im'][0][1] + fin['Re'][0][1])/2) % (math.pi/2):.8f}")

print("\nTeil A3  Hesse in (Sigma, Delta) am LO-Endpunkt (Knick: |.|-Form, einseitige Kruemmung)")
h = 1e-4
for sec, f, p in (("Im", eI0, pIs), ("Re", eR0, pRs)):
    print(f"  {sec}: e''(phi*) = {(f(p+h) - 2*f(p) + f(p-h))/h**2:+.5f}  (analytisch -9 q = {-9*q0:+.5f})")
a = (eI0(pIs+h) - 2*eI0(pIs) + eI0(pIs-h))/h**2
b = (eR0(pRs+h) - 2*eR0(pRs) + eR0(pRs-h))/h**2
Hm = np.array([[a + b, (a - b) / 2], [(a - b) / 2, (a + b) / 4]])
print(f"  Eigenwerte {np.round(np.linalg.eigvalsh(Hm), 6)} -> stabil")
FDp = (-num_d(eI0, math.pi/8) + num_d(eR0, math.pi/8)) / 2
print(f"  gemeinsames Minimum pi/8, Delta freigegeben: F_Im = {-num_d(eI0, math.pi/8):+.6f}, F_Re = {-num_d(eR0, math.pi/8):+.6f},"
      f" F_Delta = {FDp:+.6f} (nicht null: pi/8 ist nur bei gebundenem Winkel ein Gleichgewicht)")

okA1 = abs(FD) > 1e-3
okA2 = gap_end > abs(XNU - XL)
verdict = "traegt" if okA1 and okA2 else ("traegt teilweise" if okA1 or okA2 else "widerlegt")
print(f"\nEntscheid A: |F_Delta| > 1e-3: {okA1};  Endpunkt-Abstand > heute: {okA2}  ->  {verdict}")

doI = doR = 1.0  # fuehrende Ordnung: off_S = phi_S

# ---- Teil B ----
print("\nTeil B1  Empfindlichkeiten am Datenpunkt (Ableitung nach phi_S, Kette ueber off_S)")
lme = num_d(lambda o: math.log(masses("Im", o)[0]), XL) * doI
lmume = num_d(lambda o: math.log(masses("Im", o)[1] / masses("Im", o)[0]), XL) * doI
lR = num_d(lambda o: math.log(R_of(o)), XNU) * doR
l21 = num_d(lambda o: math.log(masses("Re", o)[1] ** 2 - masses("Re", o)[0] ** 2), XNU) * doR
lS = num_d(lambda o: math.log(masses("Re", o).sum()), XNU) * doR
lS31 = num_d(lambda o: math.log(sum_fixed31(o)), XNU) * doR
print(f"  d ln m_e/d phi_Im = {lme:+.4f};  d ln(m_mu/m_e)/d phi_Im = {lmume:+.4f}")
print(f"  d ln R/d phi_Re = {lR:+.4f};  d ln dm21/d phi_Re = {l21:+.4f};  d ln Sum m_nu/d phi_Re = {lS:+.4f} (feste Skala), {lS31:+.4f} (fest dm31)")
print(f"  Sum m_nu (fest dm31) am Datenpunkt = {sum_fixed31(XNU)*1e3:.3f} meV, bei x_l = {sum_fixed31(XL)*1e3:.3f} meV")

print("\nTeil B2/B3  erlaubte Raten (Schranken gesetzt)")
T0 = 13.8e9
rI = 1e-16 / abs(lme)
rR_lab = 3.5e-3 / abs(l21)
rR_cos = math.log(72 / 59.3) / T0 / abs(lS31)
rR_cosS = math.log(72 / 59.3) / T0 / abs(lS)
rR = min(rR_lab, rR_cos)
print(f"  Im: |d phi_Im/dt| < {rI:.3e} /Jahr (Atomuhr 1e-16/Jahr)")
print(f"  Re: Labor |d phi_Re/dt| < {rR_lab:.3e} /Jahr; Kosmologie (fest dm31) < {rR_cos:.3e} /Jahr, (feste Skala) < {rR_cosS:.3e} /Jahr")
print(f"  Verhaeltnis erlaubte Re-Rate / Im-Rate = {rR / rI:.3e}  ->  Marke 'Re-Drift frei': {rR / rI >= 1e6}")
print(f"  Abstand x_nu - x_l in 10 Jahren bei maximaler Re-Rate: {rR * 10 * doR:.3e}  (JUNO sigma ~ 6e-4)")
print(f"  ueber das Weltalter bei maximaler Re-Rate: Delta phi_Re = {rR * T0:.4f} (heute Abstand {XNU - XL:.4f})")
print(f"  nur Laborschranke (feste Skala, Sum m_nu konstant): Abstand in 10 Jahren bis {rR_lab * 10:.2e} (JUNO-sichtbar: {rR_lab*10 > 6e-4})")
for lab, o in (("heute x_nu", XNU), ("x_l", XL), ("pi/8", math.pi/8), ("Endpunkt pi/6", math.pi/6 - 1e-9)):
    m = masses("Re", o)
    print(f"  Re bei phi_Re = {lab:14s}: Sum m_nu (fest dm31) = {sum_fixed31(o)*1e3:8.3f} meV, R = {R_of(o):.5f}")
print(f"  ueber das Weltalter bei maximaler Im-Rate: Delta phi_Im = {rI * T0:.3e}")

# ---- Teil C ----
print("\nTeil C  Rapiditaets-Drift (H271-Lesart), nicht blind")
MZ = 91.1880


def mw(v):
    b = math.atanh(v)
    g = (1 + b * b) / (1 - b * b)
    return MZ * g / math.sqrt(1 + g * g)


v0 = 0.5
print(f"  v = 1/2: beta = {math.atanh(v0):.9f}, d beta/dv = {1/(1-v0**2):.6f}, m_W = {mw(v0):.5f} GeV, d m_W/dv = {num_d(mw, v0):.4f} GeV")
print(f"  m_W-Messung 80,3625 +- 0,0077 GeV -> erlaubtes |Delta v| (2 sigma) ~ {2*0.0077/abs(num_d(mw, v0)):.2e}")
vc = math.tanh(1.0)
for v in (0.5, 0.6, 0.7, 0.75, 0.76, vc - 1e-6):
    print(f"   v = {v:.6f}: beta = {math.atanh(v):.6f}, m_W = {mw(v):.5f} GeV, m_W/m_Z = {mw(v)/MZ:.6f}")
print(f"  Grenze: beta -> 1 bei v = tanh 1 = {vc:.9f}; dort gamma_L -> unendlich, m_W -> m_Z = {MZ}")
print(f"  v -> 0: beta -> 0, gamma_L -> 1, m_W -> m_Z/sqrt2 = {MZ/math.sqrt(2):.5f} GeV")
