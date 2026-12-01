"""k546: Test H323 (Vorab_H323_Beta_Lauf.md).  Laeuft beta_sym mit der Zeit?  Empfindlichkeiten (A), Laufgesetze je Epoche (B),
Drift gegen Grenzen je Kopplung (C), groesste zulaessige Laufrate (D), innere Vertraeglichkeit (E).
Aufruf: python k546_test_h323.py > k546_out.txt      Keine festen Pfade, keine Eingabedateien."""
import math
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad

BETA = 0.5494056410
ME, MMU = 0.51099895, 105.6583755
S13 = 0.02215
GSTRING = math.log(2) / (math.pi * math.sqrt(3))
K3 = np.arange(3)
T0 = 13.8e9                       # Jahre (Vorab)
H0 = 67.4 / 3.0856775814914e19 * 3.15576e7   # 1/Jahr
OM0, OR = BETA ** 2, 9.1e-5
OL = 1 - OM0 - OR
WIN = (0.549074, 0.549784)        # m_W-Fenster (2 sigma) in beta


def gL(b):
    return (1 + b * b) / (1 - b * b)


def cosW(b):
    return gL(b) / math.sqrt(1 + gL(b) ** 2)


def sin2W(b):
    return 1 / (1 + gL(b) ** 2)


def sin2thW(b):                   # sin(2 theta_W)
    return 2 * gL(b) / (1 + gL(b) ** 2)


def ratios(r2, th):
    s = 1 + 2 * np.sqrt(r2) * np.cos(th + 2 * np.pi * K3 / 3)
    m = np.sort(s ** 2)
    return m / m[1]


def mtau(bv):
    th = (math.pi / 4 - gL(bv) * GSTRING / 2) / 3
    r2 = brentq(lambda r: ratios(r, th)[0] - ME / MMU, 0.49, 0.52, xtol=1e-15)
    return ratios(r2, th)[2] * MMU


def dln(f, b=BETA, h=1e-5):
    return (math.log(f(b * (1 + h))) - math.log(f(b * (1 - h)))) / (2 * h)


# ------------------------------------------------------------------ Teil A
print("== Teil A: Empfindlichkeiten S_X = d ln X / d ln beta bei beta_sym ==")
g = gL(BETA)
sg = 4 * BETA ** 2 / (1 - BETA ** 4)
print(f"gamma_L = {g:.7f}; cos^2 theta_W = {cosW(BETA) ** 2:.6f}; sin^2 theta_W = {sin2W(BETA):.6f}; cos 2theta_W = {(g * g - 1) / (g * g + 1):.6f}")
A = [("gamma_L (auch gamma_M)", gL, sg),
     ("cos theta_W (m_W/m_Z)", cosW, sg * sin2W(BETA)),
     ("sin^2 theta_W", sin2W, -2 * sg * cosW(BETA) ** 2),
     ("sin 2theta_W", sin2thW, -sg * (g * g - 1) / (g * g + 1)),
     ("Omega_M = beta^2 (H96)", lambda b: b * b, 2.0),
     ("sin^2 theta_12 (H9)", lambda b: b * b / (1 - S13), 2.0),
     ("m_tau (H102)", mtau, None),
     ("Maske eps = artanh beta", math.atanh, BETA / ((1 - BETA ** 2) * math.atanh(BETA)))]
S = {}
for name, f, closed in A:
    num = dln(f)
    S[name] = num
    c = f"{closed:+.6f}" if closed is not None else "   (nur numerisch)"
    print(f"   {name:26s} numerisch {num:+.6f}   geschlossen {c}")
S_A, S_V = S["sin^2 theta_W"], S["sin 2theta_W"]
print(f"Kontrolle: m_tau(beta_sym) = {mtau(BETA):.3f} MeV (Register 1777,134)")

# ------------------------------------------------------------------ Teil B
print("\n== Teil B: Laufgesetze, heutige Rate x = d ln beta / d ln t und beta je Epoche ==")
E = lambda z: math.sqrt(OM0 * (1 + z) ** 3 + OR * (1 + z) ** 4 + OL)


def t_of_z(z):                    # Alter in Jahren (Modell), Substitution a = 1/(1+z)
    return quad(lambda a: 1 / (a * H0 * E(1 / a - 1)), 0, 1 / (1 + z), epsabs=0, epsrel=1e-11, limit=400)[0]


TM0 = t_of_z(0)
tau = lambda z: t_of_z(z) / TM0   # Zeitanteil t/t0
z_oklo = brentq(lambda z: tau(z) - (1 - 1.8e9 / T0), 0, 1)
EPO = [("Oklo", z_oklo), ("z = 1", 1.0), ("z = 2", 2.0), ("z = 3", 3.0), ("z = 1100", 1100.0), ("BBN z = 4e8", 4e8)]
print(f"Modellalter t(0) = {TM0 / 1e9:.4f} Mrd. Jahre (Vorab: t0 = 13,8; verwendet wird der Zeitanteil t/t0); H0 t0 = {H0 * TM0:.5f}")
print("Zeitanteile t/t0: " + "; ".join(f"{n}: {tau(z):.4g}" for n, z in EPO) + f"; Oklo bei z = {z_oklo:.5f}")
a3 = math.atanh(BETA)
xr = math.log(BETA / 0.527) / math.log(1 / tau(1100.0))
LAWS = {
    "G1 beta^2 = Omega_M(z)": (lambda z: math.sqrt(OM0 * (1 + z) ** 3) / E(z), -H0 * TM0 * 0.5 * (3 - 3 * OM0 - 4 * OR)),
    "G3 beta = tanh(a t)": (lambda z: math.tanh(a3 * tau(z)), a3 * (1 - BETA ** 2) / BETA),
    "G4 beta ~ t": (lambda z: BETA * tau(z), 1.0),
    "G5 beta ~ 1/t": (lambda z: BETA / tau(z), -1.0),
}
print(f"   {'Gesetz':24s} {'x heute':>9s}  " + " ".join(f"{n:>12s}" for n, _ in EPO))
for name, (f, x) in LAWS.items():
    print(f"   {name:24s} {x:+9.5f}  " + " ".join(f"{f(z):12.6g}" for _, z in EPO))
print(f"   {'G2 nur Endpunkte':24s} {'-':>9s}  beta(1100) = 0.527, heute {BETA:.4f}")
print(f"   Zusatz (nicht im Kriterium): Potenzgesetz durch die zwei Endpunkte von G2 haette x = {xr:+.5f} (unter 0,01)")
h = 1e-4
x1num = (math.log(LAWS['G1 beta^2 = Omega_M(z)'][0](h)) - math.log(LAWS['G1 beta^2 = Omega_M(z)'][0](0))) / (math.log(tau(h)))
print(f"   Kontrolle x(G1) numerisch aus Differenz: {x1num:+.5f}")
for name, (f, _) in LAWS.items():
    if f(1.0) >= 1 or f(1100.0) >= 1:
        zb = brentq(lambda z: f(z) - 1, 0, 1100)
        print(f"   {name}: beta erreicht 1 bei z = {zb:.4f} (t/t0 = {tau(zb):.4f}); davor ist das Gesetz nicht definiert")

# ------------------------------------------------------------------ Teil C
print("\n== Teil C: Drift gegen Grenze (Verhaeltnis |Vorhersage|/Grenze; ueber 10 = ausgeschlossen, unter 1 = vertraeglich) ==")
BND = {"S1 (g, v fest: alpha ~ sin^2 theta_W)": [
            ("Uhren alpha-Rate", "rate", sin2W, 1.0, 1e-17), ("Oklo alpha", z_oklo, sin2W, 1.0, 1e-7),
            ("Quasar alpha z=1", 1.0, sin2W, 1.0, 1e-5), ("Quasar alpha z=3", 3.0, sin2W, 1.0, 1e-5),
            ("CMB alpha", 1100.0, sin2W, 1.0, 1e-2), ("BBN alpha", 4e8, sin2W, 1.0, 5e-2)],
       "S2 (alpha, G_F fest)": [],
       "S3 (alpha, m_Z fest: v ~ sin 2theta_W)": [
            ("Uhren mu-Rate", "rate", sin2thW, -1.0, 1e-16), ("Quasar mu z=1", 1.0, sin2thW, -1.0, 1e-5),
            ("Quasar mu z=3", 3.0, sin2thW, -1.0, 1e-5), ("CMB m_e", 1100.0, sin2thW, 1.0, 1e-1),
            ("BBN G_F", 4e8, sin2thW, -2.0, 5e-2)]}
verdict = {}
for sname, rows in BND.items():
    print(f"-- {sname}")
    if not rows:
        print("   keine der Grenzen der Vorab-Notiz haengt in dieser Kopplung an beta: nicht gebunden (alle Gesetze)")
        for ln in list(LAWS) + ["G2 nur Endpunkte"]:
            verdict[(sname, ln)] = "nicht gebunden"
        continue
    print(f"   {'Gesetz':24s} " + " ".join(f"{r[0]:>17s}" for r in rows) + "   Urteil")
    for lname, (f, x) in list(LAWS.items()) + [("G2 nur Endpunkte", (None, None))]:
        cells, worst = [], 0.0
        for label, z, X, p, bound in rows:
            if f is None:
                if z != 1100.0:
                    cells.append(f"{'-':>17s}")
                    continue
                d = p * (math.log(X(0.527)) - math.log(X(BETA)))
            elif z == "rate":
                d = p * dln(X) * x / T0
            else:
                bz = f(z)
                if bz >= 1:
                    cells.append(f"{'beta >= 1':>17s}")
                    worst = math.inf
                    continue
                d = p * (math.log(X(bz)) - math.log(X(BETA)))
            r = abs(d) / bound
            worst = max(worst, r)
            cells.append(f"{d:+9.2e}/{r:7.1e}")
        v = "ausgeschlossen" if worst > 10 else ("vertraeglich" if worst < 1 else "Grenzbereich (1 bis 10)")
        verdict[(sname, lname)] = v
        print(f"   {lname:24s} " + " ".join(cells) + f"   {v}")
print("   (Zelle: vorhergesagte Aenderung / Verhaeltnis zur Grenze; Rate in 1/Jahr)")

# ------------------------------------------------------------------ Teil D
print("\n== Teil D: groesste zulaessige Laufrate |x| (Potenzgesetz beta ~ t^x um heute) ==")
for sname, rows in BND.items():
    if not rows:
        print(f"-- {sname}: keine Schranke an x aus den Grenzen der Vorab-Notiz")
        continue
    print(f"-- {sname}")
    best = math.inf
    for label, z, X, p, bound in rows:
        if z == "rate":
            xm = bound * T0 / abs(p * dln(X))
        else:
            L = abs(math.log(tau(z)))
            fn = lambda x: abs(p * (math.log(X(min(BETA * math.exp(-x * L), 0.999999))) - math.log(X(BETA)))) - bound
            xm = brentq(fn, 1e-15, 0.5 / L if fn(0.5 / L) > 0 else 5.0)
            xm = min(xm, brentq(lambda x: abs(p * (math.log(X(BETA * math.exp(x * L))) - math.log(X(BETA)))) - bound, 1e-15, 0.59 / L)) \
                if abs(p * (math.log(X(BETA * math.exp(0.59))) - math.log(X(BETA)))) > bound else xm
        best = min(best, xm)
        print(f"   {label:18s} |x| < {xm:.3e}   (Kriterium Faktor 10: {10 * xm:.3e})")
    print(f"   schaerfste Grenze: |x| < {best:.2e}; das Kriterium |x| >= 0,01 liegt um den Faktor {0.01 / best:.1e} darueber")

# ------------------------------------------------------------------ Teil E
print("\n== Teil E: innere Vertraeglichkeit ==")
f = lambda b: sum(2 ** (1 - gL(b) * math.sqrt(k * (k + 2) / 3)) for k in range(1, 400)) - 1
bz = brentq(f, 0.3, 0.8, xtol=1e-15)
print(f"E1 Zaehlpostulat: einzige Nullstelle in (0, 1): beta = {bz:.10f}; in der Gleichung steht keine Zeit, sie hat genau einen Wert")
print(f"E2 Tiefe 1/2 ln 3 = {0.5 * math.log(3):.10f}: reine Zahl, ebenfalls ohne Zeit")
dl = math.log(WIN[1] / WIN[0])
print(f"E3 m_W-Fenster in beta {WIN}: Breite d ln beta = {dl:.3e}. Bei Laufrate x bleibt beta nur waehrend d ln t = {dl:.3e}/|x| im Fenster:")
for name, (_, x) in LAWS.items():
    print(f"   {name:24s} x = {x:+.4f}: Zeitspanne {dl / abs(x) * T0 / 1e6:8.2f} Mio. Jahre")
print(f"   m_W ist aber eine Messung von heute; gebunden wird nur der heutige Wert, nicht der Lauf.")
print("E4 Vorzeichen: r17.1 verlangt bei Omega_M = beta^2 zu allen Epochen d beta/dt < 0.")
for name, (fz, x) in LAWS.items():
    b1 = fz(1.0) if fz(1.0) < 1 else float('nan')
    om1 = OM0 * 8 / E(1.0) ** 2
    print(f"   {name:24s} x {'< 0, Vorzeichen passt' if x < 0 else '> 0, Vorzeichen passt nicht'}; beta^2 bei z = 1: {b1 ** 2:.4f} gegen Omega_M(z=1) = {om1:.4f}")
print("\n== Zusammenfassung K2 ==")
for (s, l), v in verdict.items():
    print(f"   {s[:2]}  {l:24s} {v}")
