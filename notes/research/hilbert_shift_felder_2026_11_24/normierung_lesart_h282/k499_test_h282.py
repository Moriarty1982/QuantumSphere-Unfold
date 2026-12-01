"""k499 (Test H282): Welche Auslese/Normierung gilt fuer einen Erzeuger mit u^2 != 0? Sieben feste Auslesen an der Einbettung E2 aus H281.
Vorab: Vorab_H282_Normierung_der_Lesart.md (Commit 3ba0ede). Aufruf ohne Argumente; Ausgabe nach stdout (k499_out.txt)."""
import mpmath as mp
import numpy as np
import sympy as sp

mp.mp.dps = 40
LO, HI = mp.mpf("0.549074"), mp.mpf("0.549784")
MZ, SMZ = mp.mpf("91.1880"), mp.mpf("0.0020")
MW, SMW = mp.mpf("80.3625"), mp.mpf("0.0077")
BZ = mp.mpf("0.5494056")
P0 = mp.log(3) / 2
X = mp.pi / 12 - mp.mpf("0.2222220470731")
TOL = mp.mpf(10) ** -12

ONE = mp.matrix([[1, 0], [0, 1]])
J = mp.matrix([[1, 0], [0, -1]])
I = mp.matrix([[0, -1], [1, 0]])
K = J * I
EP, EM = (ONE + J) / 2, (ONE - J) / 2
FP, FM = (ONE + K) / 2, (ONE - K) / 2


def coef(m):
    """Koeffizienten (1, i, j, k) einer 2x2-Matrix."""
    return [(m[0, 0] + m[1, 1]) / 2, (m[1, 0] - m[0, 1]) / 2, (m[0, 0] - m[1, 1]) / 2, -(m[0, 1] + m[1, 0]) / 2]


def cplx(a, b):
    return a * ONE + b * I


def emb(name, phi_im, phi_re=None):
    phi_re = phi_im if phi_re is None else phi_re
    ci, cr = -1j * mp.e ** (-2j * phi_im), -mp.e ** (-2j * phi_re)
    CI, CR = cplx(ci.real, ci.imag), cplx(cr.real, cr.imag)
    return {"E2": CI + CR * J, "E2'": CI * J + CR, "E1": CI * EP + CR * EM}[name]


def tr(m):
    return m[0, 0] + m[1, 1]


def side_read(psi, pp, pm):
    own = tr(pp * psi * pp)
    t = pm * I * pp
    oth = tr((pm * psi * pp) * t.T) / tr(t * t.T)
    return own, oth


# Auslesen: name -> (psi0, Funktion psi -> (Zaehler, Nenner))
READ = {
    "P: i/1": (ONE, lambda m: (coef(m)[1], coef(m)[0])),
    "P: j/1": (ONE, lambda m: (coef(m)[2], coef(m)[0])),
    "P: k/1": (ONE, lambda m: (coef(m)[3], coef(m)[0])),
    "Seite e+ (j)": (EP, lambda m: side_read(m, EP, EM)[::-1]),
    "Seite e- (j)": (EM, lambda m: side_read(m, EM, EP)[::-1]),
    "Seite f+ (k)": (FP, lambda m: side_read(m, FP, FM)[::-1]),
    "Seite f- (k)": (FM, lambda m: side_read(m, FM, FP)[::-1]),
}


def slope(u, rd):
    psi0, f = rd
    num, _ = f(u * psi0)
    return num                                   # Nenner bei s = 0 ist 1


def reading(u, rd, p):
    lam = slope(u, rd)
    if abs(lam) < TOL:
        return None, lam
    psi0, f = rd
    num, den = f(mp.expm(u * (p / lam)) * psi0)
    if abs(den) < TOL:
        return mp.inf, lam                           # Nenner null: Lesart divergiert
    return num / den, lam


def mw(b):
    g = (1 + b**2) / (1 - b**2)
    m = MZ * g / mp.sqrt(1 + g**2)
    return m, (m - MW) / mp.sqrt(SMW**2 + (g / mp.sqrt(1 + g**2) * SMZ) ** 2)


def inside(b):
    return b is not None and mp.isfinite(b) and LO <= b <= HI


def fmt(b):
    return "   -   " if b is None else mp.nstr(b, 9)


print("=" * 100)
print("Kontrollen")
print("=" * 100)
print(f"  i^2 = {coef(I*I)[0]}, j^2 = {coef(J*J)[0]}, k^2 = {coef(K*K)[0]}, k - ji = {mp.norm(K - J*I)}")
u0 = emb("E2", 0)
print(f"  E2 bei phi = 0: psi + (i + j) = {mp.nstr(mp.norm(u0 + I + J), 3)}, psi^2 = {mp.nstr(mp.norm(u0*u0), 3)}")
ux = emb("E2", X)
ux_pure = ux - coef(ux)[0] * ONE
worst = mp.mpf(0)
for nm, rd in READ.items():
    a, _ = reading(ux, rd, P0)
    b, _ = reading(ux_pure, rd, P0)
    if a is not None and b is not None:
        worst = max(worst, abs(a - b))
print(f"  skalarer Anteil faellt aus jeder Auslese heraus: groesster Unterschied {mp.nstr(worst, 3)}")

print("\n" + "=" * 100)
print("Teil A  Beziehung der Lesarten aus H276 (von P, k-Anteil/1) und H277 (von der Seite) fuer u = t i + m k")
print("=" * 100)
rng = np.random.default_rng(282)
worst = mp.mpf(0)
for _ in range(200):
    t, m, s = [mp.mpf(float(v)) for v in rng.uniform(-1.2, 1.2, 3)]
    u = t * I + m * K
    E = mp.expm(u * s)
    rP = coef(E)[3] / coef(E)[0]
    own, oth = side_read(E * EP, EP, EM)
    rp = oth / own
    own, oth = side_read(E * EM, EM, EP)
    rm = oth / own
    q2 = m * m - t * t
    q = mp.sqrt(q2) if q2 > 0 else mp.sqrt(-q2) * 1j
    T = (mp.tanh(q * s) / q).real
    worst = max(worst, abs(rP - m * T), abs(rp - (t - m) * T), abs(rm - (t + m) * T), abs(rP - (rm - rp) / 2))
print(f"  200 Zufallspunkte: von P = m T, von e+ = (t - m) T = A T, von e- = (t + m) T = B T, von P = (B T - A T)/2;  T = tanh(q s)/q, q^2 = m^2 - t^2")
print(f"  groesster Rest {mp.nstr(worst, 3)} (Schranke 1e-12); Vorzeichen der Seitenlesart nach der Konvention des Skripts (Anteil an P- i P+)")
ts, ms, ss = sp.symbols("t m s", real=True)
i_s, j_s = sp.Matrix([[0, -1], [1, 0]]), sp.Matrix([[1, 0], [0, -1]])
k_s = j_s * i_s
us = ts * i_s + ms * k_s
print(f"  symbolisch: u^2 = {sp.simplify(us*us)[0, 0]} (mal Einheit), u e+ -> Eintrag (2,1) = {sp.simplify((us*sp.Matrix([[1,0],[0,0]]))[1,0])}, u e- -> Eintrag (1,2) = {sp.simplify((us*sp.Matrix([[0,0],[0,1]]))[0,1])}")
for lab, t, m in (("reiner Spiegel (t=0, m=1)", 0, 1), ("u^2 = 0 mit Spiegel 1 (t=1, m=1)", 1, 1), ("u^2 = 0 mit Hinweg 1 (t=1/2, m=-1/2)", 0.5, -0.5), ("reine Verdrehung (t=1, m=0)", 1, 0)):
    u = mp.mpf(t) * I + mp.mpf(m) * K
    E = mp.expm(u * P0)
    rP = coef(E)[3] / coef(E)[0]
    rI = coef(E)[1] / coef(E)[0]
    own, oth = side_read(E * EP, EP, EM)
    own2, oth2 = side_read(E * EM, EM, EP)
    print(f"  {lab:38s} Tiefe (1/2)ln3 ungeeicht: von P k/1 = {mp.nstr(rP, 8):>12s}, i/1 = {mp.nstr(rI, 8):>12s}; von e+ = {mp.nstr(oth/own, 8):>12s}; von e- = {mp.nstr(oth2/own2, 8):>12s}")
print("  K1: erfuellt, wenn der Rest oben <= 1e-12:", worst <= TOL)

print("\n" + "=" * 100)
print("Teil B  Sieben Auslesen an E2 (psi_phi = -e^{-2i phi}(i + j)), geeicht mit Anschluss 1")
print("=" * 100)
adm = {}
resB = {}
for nm, rd in READ.items():
    lam0 = slope(u0, rd)
    lamx = slope(ux, rd)
    z1 = abs(lamx) > TOL and abs(lam0) > TOL
    z2 = False
    dev = None
    if abs(lam0) > TOL:
        dev = max(abs(reading(u0, rd, p)[0] - p) for p in (mp.mpf("0.1"), P0, mp.mpf(1)))
        z2 = dev <= TOL
    b, _ = reading(ux, rd, P0)
    adm[nm] = z1 and z2
    resB[nm] = b
    if b is not None:
        m_, z_ = mw(b)
        tail = f"beta(x) = {mp.nstr(b, 10)}, m_W = {mp.nstr(m_, 7)}, z = {mp.nstr(z_, 4)}, im Korridor: {'ja' if inside(b) else 'nein'}"
    else:
        tail = "beta(x) nicht definiert (Steigung 0)"
    print(f"  {nm:14s} Steigung phi=0: {mp.nstr(lam0, 6):>10s}, phi=x: {mp.nstr(lamx, 8):>12s}; Z1 {'ja' if z1 else 'nein':4s} Z2 {'ja' if z2 else 'nein':4s}"
          f" (Abw. bei phi=0: {mp.nstr(dev, 3) if dev is not None else 'nicht pruefbar'}); {tail}")
print("  Z3 und Z4 gelten fuer alle sieben nach Bauart (feste Einheiten, Verhaeltnis zweier linearer Koeffizienten).")
print("  Geschlossene Formen:")
t2 = mp.tan(2 * X)
cP = mp.tanh(P0 * t2) / t2
y = P0 * t2
print(f"    von P (i/1, j/1): tanh(p tan 2x)/tan 2x = {mp.nstr(cP, 10)}; q^2 = tan^2 2x = {mp.nstr(t2**2, 8)};  Differenz zur Rechnung: {mp.nstr(abs(cP - resB['P: i/1']), 3)}, {mp.nstr(abs(cP - resB['P: j/1']), 3)}")
for nm in ("Seite f+ (k)", "Seite f- (k)"):
    if resB[nm] is not None:
        c1, c2 = P0 * (1 - mp.e ** (-y)) / y, P0 * (mp.e ** y - 1) / y
        print(f"    {nm}: p(1 - e^-y)/y = {mp.nstr(c1, 10)}, p(e^y - 1)/y = {mp.nstr(c2, 10)}, y = p tan 2x = {mp.nstr(y, 8)}; Rechnung {mp.nstr(resB[nm], 10)}"
              f" (Differenzen {mp.nstr(abs(c1 - resB[nm]), 3)}, {mp.nstr(abs(c2 - resB[nm]), 3)})")
print(f"  zulaessig (Z1 bis Z4): {[n for n, a in adm.items() if a]}")

print("\n" + "=" * 100)
print("Teil C  Vergleichswerte ausserhalb der Wertung")
print("=" * 100)
c = coef(ux)
cm, ct = mp.sqrt(c[2] ** 2 + c[3] ** 2), abs(c[1])


def beta_q2(q2):
    q = mp.sqrt(abs(q2))
    return P0 if q == 0 else (mp.tanh(q * P0) / q if q2 > 0 else mp.tan(q * P0) / q)


for lab, q2, why in (("N1 (Betrag des Spiegelanteils / 1, von P)", 1 - ct**2 / cm**2, "Z4 (Betrag statt Koeffizient)"),
                     ("N3 (euklidischer Betrag aller Anteile / 1, von P)", (cm**2 - ct**2) / (cm**2 + ct**2), "Z4"),
                     ("N2 (Hinweg-Rate 1, Seiten senkrecht zum Spiegelanteil)", (cm - ct) / (cm + ct), "Z3 (Seiten drehen mit phi)")):
    b = beta_q2(q2)
    print(f"  {lab:58s} q^2 = {mp.nstr(q2, 8)}, beta = {mp.nstr(b, 10)}, z = {mp.nstr(mw(b)[1], 4)}, im Korridor: {'ja' if inside(b) else 'nein'}; verletzt {why}")
ang = mp.atan2(-c[3], -c[2])
print(f"  Richtung des Spiegelanteils von psi_x in der (j, k)-Ebene: {mp.nstr(ang, 8)} rad = 2x = {mp.nstr(2*X, 8)} ({mp.nstr(mp.degrees(ang), 5)} Grad)")
kk = -mp.sin(2 * X) * J + mp.cos(2 * X) * K           # Spiegeleinheit senkrecht zum Spiegelanteil
for sg in (1, -1):
    pp, pm = (ONE + sg * kk) / 2, (ONE - sg * kk) / 2
    num = tr((pm * (ux * pp) * pp) * (pm * I * pp).T) / tr((pm * I * pp) * (pm * I * pp).T)
    E = mp.expm(ux * (P0 / num)) * pp
    own, oth = side_read(E, pp, pm)
    b = oth / own
    print(f"  mitgedrehte Seiten (Vorzeichen {sg:+d}): Steigung {mp.nstr(num, 8)}, geeichte Lesart {mp.nstr(b, 10)}; tanh(p tan x)/tan x = {mp.nstr(mp.tanh(P0*mp.tan(X))/mp.tan(X), 10)},"
          f" tanh(p cot x)/cot x = {mp.nstr(mp.tanh(P0/mp.tan(X))*mp.tan(X), 10)}")

print("\n" + "=" * 100)
print("Teil D  (blind) Fenster fuer phi; Kontrolle an E2' (Tauschpartner) und E1")
print("=" * 100)
for nm, rd in READ.items():
    if not adm[nm]:
        continue
    f = lambda p, rd=rd: reading(emb("E2", p), rd, P0)[0]
    out = []
    for lab, target in (("untere Grenze", LO), ("obere Grenze", HI)):
        roots = []
        for start in (mp.mpf("0.03"), mp.mpf("-0.03"), mp.mpf("0.005"), mp.mpf("-0.005")):
            try:
                r = mp.findroot(lambda p: f(p) - target, start)
                if abs(mp.im(r)) < 1e-20 and abs(r) < 0.2 and abs(f(mp.re(r)) - target) < 1e-15:
                    roots.append(mp.re(r))
            except Exception:
                pass
        roots = sorted({mp.nstr(r, 8) for r in roots}, key=lambda v: float(v))
        out.append(f"{lab} bei phi = {roots if roots else 'keine Loesung nahe 0'}")
    print(f"  {nm:14s} beta(0) = {mp.nstr(f(mp.mpf(0)), 10)}; " + "; ".join(out) + f"; x = {mp.nstr(X, 8)}")
for en in ("E2'", "E1"):
    print(f"  Kontrolle {en}:")
    for nm, rd in READ.items():
        b, lam = reading(emb(en, X), rd, P0)
        lam0 = slope(emb(en, 0), rd)
        z2 = abs(lam0) > TOL and max(abs(reading(emb(en, 0), rd, p)[0] - p) for p in (mp.mpf("0.1"), P0, mp.mpf(1))) <= TOL
        print(f"     {nm:14s} Steigung {mp.nstr(lam, 8):>12s}, Z2 bei phi=0: {'ja' if z2 else 'nein':4s}, beta(x) = {fmt(b)}, im Korridor: {'ja' if inside(b) else 'nein'}")

print("\n" + "=" * 100)
print("Urteil nach den vorab festen Kriterien")
print("=" * 100)
al = [n for n, a in adm.items() if a]
ins = [inside(resB[n]) for n in al]
print(f"  K1 {worst <= TOL};  K2 (mindestens eine zulaessige Auslese): {bool(al)} -> {al}")
for n in al:
    print(f"     {n}: beta = {mp.nstr(resB[n], 10)}, z = {mp.nstr(mw(resB[n])[1], 4)}, im 2-sigma-Korridor: {'ja' if inside(resB[n]) else 'nein'}, |z| > 3: {'ja' if abs(mw(resB[n])[1]) > 3 else 'nein'}")
if not al:
    print("  Gesamt: ungueltig")
else:
    print("  Gesamt:", "traegt" if all(ins) else ("widerlegt" if not any(ins) else "traegt teilweise"))
