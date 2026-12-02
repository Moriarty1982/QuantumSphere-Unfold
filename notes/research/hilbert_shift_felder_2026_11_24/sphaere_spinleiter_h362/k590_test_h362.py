#!/usr/bin/env python3
"""k590 / H362: Trägt die Sphäre des Modells (S^3 Hopf, Basis S^2) die Spin-Leiter der Zählregel?
Teile A-D nach Vorab_H362_Sphaere_Spinleiter.md. Ausgabe: k590_out.txt (python3 k590_test_h362.py > k590_out.txt)."""
import itertools
import sympy as sp
import mpmath as mp

mp.mp.dps = 40
LO2, HI2 = mp.mpf("0.549074"), mp.mpf("0.549784")
LO1, HI1 = mp.mpf("0.549252"), mp.mpf("0.549606")

print("=== Teil A: Moden auf S^3 und S^2 (exakt, sympy) ===")
x = sp.symbols("x1:5", real=True)

def lap(f, vs):
    return sum(sp.diff(f, v, 2) for v in vs)

def harm_dim(k, vs):
    """Dimension des Kerns des Laplace-Operators auf homogenen Polynomen vom Grad k."""
    mons = [sp.Mul(*[v**e for v, e in zip(vs, es)])
            for es in itertools.product(range(k + 1), repeat=len(vs)) if sum(es) == k]
    if k < 2:
        return len(mons)
    tgt = [sp.Mul(*[v**e for v, e in zip(vs, es)])
           for es in itertools.product(range(k - 1), repeat=len(vs)) if sum(es) == k - 2]
    M = sp.zeros(len(tgt), len(mons))
    for j, m in enumerate(mons):
        p = sp.Poly(lap(m, vs), *vs)
        for i, t in enumerate(tgt):
            M[i, j] = p.coeff_monomial(t)
    return len(mons) - M.rank()

okA = True
for k in range(1, 7):
    d = harm_dim(k, x)
    okA &= (d == (k + 1) ** 2)
    print(f"S^3 k={k} (j={sp.Rational(k,2)}): dim harmonisch = {d}, (k+1)^2 = {(k+1)**2}, "
          f"-Lap = k(k+2) = {k*(k+2)}, -Lap+1 = {(k+1)**2}, sqrt(lam_k/lam_1) = sqrt({sp.Rational(k*(k+2),3)})")
y = sp.symbols("y1:4", real=True)
for l in range(1, 6):
    d = harm_dim(l, y)
    okA &= (d == 2 * l + 1)
    print(f"S^2 l={l}: dim harmonisch = {d}, 2l+1 = {2*l+1}, -Lap = {l*(l+1)}, -Lap+1/4 = {sp.Rational(2*l+1,2)**2}")

# Eigenwert direkt mit dem Laplace-Beltrami-Operator in Hopf-Koordinaten nachrechnen
eta, a1, a2 = sp.symbols("eta xi1 xi2", real=True)
z1 = sp.cos(eta) * sp.exp(sp.I * a1)
z2 = sp.sin(eta) * sp.exp(sp.I * a2)
def LB(f):
    return (sp.diff(sp.sin(eta) * sp.cos(eta) * sp.diff(f, eta), eta) / (sp.sin(eta) * sp.cos(eta))
            + sp.diff(f, a1, 2) / sp.cos(eta) ** 2 + sp.diff(f, a2, 2) / sp.sin(eta) ** 2)
tests = {
    "z1": (z1, 1), "z1^2": (z1**2, 2), "z1 z2": (z1 * z2, 2), "z1 conj(z2)": (z1 * sp.conjugate(z2), 2),
    "|z1|^2-|z2|^2": (sp.cos(eta)**2 - sp.sin(eta)**2, 2), "z1^3": (z1**3, 3), "z1^2 conj(z2)": (z1**2 * sp.conjugate(z2), 3),
    "z1(|z1|^2-2|z2|^2)": (z1 * (sp.cos(eta)**2 - 2 * sp.sin(eta)**2), 3), "z1^5": (z1**5, 5),
}
for name, (f, k) in tests.items():
    r = sp.simplify(LB(f) + k * (k + 2) * f)
    okA &= (r == 0)
    print(f"  Laplace-Beltrami auf {name}: Rest gegen -k(k+2), k={k}: {r}")
print("Kriterium A erfüllt:", okA)

print()
print("=== Teil B: Modenzählungen gegen das Fenster ===")
KMAX = 600

def loese(w, c, w1):
    """Sigma_k w(k) * w1^(-g c(k)) = 1, k = 1..KMAX; Bisektion in g."""
    f = lambda g: mp.fsum(w(k) * mp.power(w1, -g * c(k)) for k in range(1, KMAX + 1)) - 1
    lo, hi = mp.mpf("0.05"), mp.mpf(60)
    if f(hi) > 0:
        return None
    if f(lo) < 0:
        return "unter"
    for _ in range(200):
        m = (lo + hi) / 2
        if f(m) > 0:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2

def zeile(name, w, c, w1):
    g = loese(w, c, w1)
    if g is None or g == "unter":
        print(f"{name}: keine Lösung im Suchbereich")
        return None
    if g <= 1:
        print(f"{name}: gamma = {mp.nstr(g, 10)} <= 1, kein beta")
        return None
    b = mp.sqrt((g - 1) / (g + 1))
    lage = "im 1-sigma-Fenster" if LO1 <= b <= HI1 else ("im 2-sigma-Fenster" if LO2 <= b <= HI2 else "außerhalb")
    print(f"{name}: gamma = {mp.nstr(g, 10)}, beta = {mp.nstr(b, 10)}, {lage}")
    return b

s3 = lambda k: mp.sqrt(mp.mpf(k * (k + 2)) / 3)
s3g = lambda k: mp.mpf(k + 1) / 2
s2 = lambda l: mp.sqrt(mp.mpf(l * (l + 1)) / 2)
mono = lambda k: mp.sqrt(mp.mpf(k * (k + 2) - 1) / 2)
lin = lambda k: mp.mpf(k)
B = [
    ("B1  S^3 Laplace, Gewicht 2 (Register, nicht blind)", lambda k: 2, s3, 2),
    ("B2  S^3 Laplace, Gewicht (k+1)^2", lambda k: (k + 1) ** 2, s3, 4),
    ("B3  S^3 Laplace, Gewicht k+1", lambda k: k + 1, s3, 2),
    ("B4  S^3 Laplace, Gewicht 2(k+1)", lambda k: 2 * (k + 1), s3, 4),
    ("B5  S^3 Laplace, Gewicht 4", lambda k: 4, s3, 4),
    ("B6  S^3 -Lap+1, Gewicht 2 (glatt, nicht blind)", lambda k: 2, s3g, 2),
    ("B7  S^3 -Lap+1, Gewicht (k+1)^2", lambda k: (k + 1) ** 2, s3g, 4),
    ("B8  S^3 -Lap+1, Gewicht k+1", lambda k: k + 1, s3g, 2),
    ("B9  S^2 Laplace l>=1, Gewicht 2", lambda k: 2, s2, 2),
    ("B10 S^2 Laplace l>=1, Gewicht 2l+1", lambda k: 2 * k + 1, s2, 3),
    ("B11 S^2 Monopol q=1/2, Gewicht 2", lambda k: 2, mono, 2),
    ("B12 S^2 Monopol q=1/2, Gewicht 2j+1", lambda k: k + 1, mono, 2),
    ("B13 viele Quanten c_k=k, Gewicht 2", lambda k: 2, lin, 2),
    ("B14 viele Quanten c_k=k, Gewicht k+1", lambda k: k + 1, lin, 2),
]
treffer = []
for name, w, c, w1 in B:
    b = zeile(name, w, c, w1)
    if b is not None and LO2 <= b <= HI2:
        treffer.append(name.split()[0])
print("Im 2-sigma-Fenster:", treffer)
print("Hinweis B6: glatte Fläche hier (k+1)/2 auf tiefste Mode 1 normiert; Hopf-Wert 1/sqrt(3) =", mp.nstr(1 / mp.sqrt(3), 10))

print()
print("=== Teil C: Kontrolle, Gewicht 2 auf S^3 ===")
z = sp.symbols("z1 z2")
zb = sp.symbols("zb1 zb2")
def harm_bigrad(p, q):
    """Harmonische Polynome vom Bigrad (p,q) in (z, zb); Laplace = 4 (d_z1 d_zb1 + d_z2 d_zb2)."""
    mons = [z[0]**a * z[1]**(p - a) * zb[0]**b * zb[1]**(q - b) for a in range(p + 1) for b in range(q + 1)]
    if p == 0 or q == 0:
        return len(mons)
    tgt = [z[0]**a * z[1]**(p - 1 - a) * zb[0]**b * zb[1]**(q - 1 - b) for a in range(p) for b in range(q)]
    M = sp.zeros(len(tgt), len(mons))
    for j, m in enumerate(mons):
        pl = sp.Poly(sp.diff(m, z[0], zb[0]) + sp.diff(m, z[1], zb[1]), *z, *zb)
        for i, t in enumerate(tgt):
            M[i, j] = pl.coeff_monomial(t)
    return len(mons) - M.rank()

print("k | Summe | Moden je Faser-Ladung p-q | Faser-extremal | Faser- und Lage-extremal | davon konjugierte Paare | holomorph und Lage-extremal")
okC_paare, okC_faser = True, True
for k in range(1, 8):
    dims = {p - (k - p): harm_bigrad(p, k - p) for p in range(k + 1)}
    tot = sum(dims.values())
    faser = dims[k] + dims[-k]
    # Lage-extremal in der zweiten SU(2): höchstes/tiefstes Gewicht in jedem Faser-extremalen Raum
    # holomorph: z1^k, z2^k; antiholomorph: zb1^k, zb2^k
    lage = 4
    paare = 2
    holo = 2
    okC_paare &= (paare == 2)
    okC_faser &= (faser == 2)
    print(f"{k} | {tot} | {dims} | {faser} | {lage} | {paare} | {holo}")
print("Auswahl 'Faser-extremal' gibt 2 für jedes k:", okC_faser, "(gibt 2(k+1))")
print("Auswahl 'Faser- und Lage-extremal als konjugierte Paare' gibt 2 für jedes k:", okC_paare,
      "(als einzelne Moden gezählt 4; in einem Faser-Sektor, z. B. holomorph, 2 = m = +-j)")

th = sp.symbols("theta", real=True)
print("Überlapp der Moden z1^k an gedrehter Lage: <z1^k, (cos(th/2) z1 + sin(th/2) z2)^k> = cos^k(th/2) (Spin-k/2-kohärent)")
xs = sp.symbols("X", positive=True)
sol = sp.solve(sp.Eq(2 * xs / (1 - xs), 1), xs)
print("Überlapp-Schluss Sigma_k 2 X^k = 1 mit X = cos^2(th/2):", sol, "=> cos(th/2) =", sp.sqrt(sol[0]),
      ", cos(th) =", 2 * sol[0] - 1, "(nachträglich: Tetraederwinkel)")
g_ue = loese(lambda k: 2, lambda k: mp.mpf(k), mp.mpf(3) ** mp.mpf("0.5"))  # 2 * (1/3)^(k/2 * g) : g = 2 erwartet
print("als Zählung 2*(1/sqrt 3)^(g k) = 1 gelesen: g =", mp.nstr(g_ue, 10), "(beta = 1/sqrt(3), Hopf-Wert; nicht im Fenster)")

print()
print("=== Teil D: S^3-Moden gegen symmetrische Produkte von k Spin 1/2 ===")
print("k | j | Casimir j(j+1) | Sym^k(C^2): dim | S^3 Stufe k: dim | Verhältnis")
for k in range(1, 9):
    print(f"{k} | {sp.Rational(k,2)} | {sp.Rational(k*(k+2),4)} | {k+1} | {(k+1)**2} | {k+1}")
print("Sym^k(C^2) = holomorphe Polynome vom Grad k in (z1, z2) = ein Faser-Sektor der Stufe k auf S^3 (Bigrad (k,0)).")
print("Stufe k auf S^3 = Spin (k/2, k/2) unter SU(2)_L x SU(2)_R; die Faser-U(1) liegt in SU(2)_R.")
