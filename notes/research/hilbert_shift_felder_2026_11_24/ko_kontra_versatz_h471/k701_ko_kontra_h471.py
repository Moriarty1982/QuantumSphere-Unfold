"""k701 (Test H471): Casimir-/glatte Flaeche als ko-/kontravarianter Teil; Teil C/K4 Koide (Erkundung).
Vorab: Vorab_H471.md (Commits 44b60a5, 2d6c7a7). Aufruf aus diesem Ordner: python3 k701_ko_kontra_h471.py > k701_out.txt
Sedenion-Produkt wie k505 (H288), Waende g = -1."""
import numpy as np
import sympy as sp
import mpmath as mp


mp.mp.dps = 30
FENSTER = (0.549074, 0.549784)


def conj(x):
    y = -x.copy(); y[0] = x[0]; return y


def mul(x, y, gs):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    g = gs[-1]; inner = gs[:-1]
    return np.concatenate([mul(a, c, inner) + g * mul(conj(d), b, inner), mul(d, a, inner) + mul(b, conj(c), inner)])


def LR(gs):
    dim = 2 ** len(gs); E = np.eye(dim); T = np.zeros((dim, dim, dim))
    for i in range(dim):
        for j in range(dim):
            T[i, j] = mul(E[i], E[j], gs)
    return [np.einsum("i,ijk->kj", E[a], T) for a in range(dim)], [np.einsum("i,jik->kj", E[a], T) for a in range(dim)]


def beta_aus_flaechen(f, kmax=4000):
    """Zaehlregel S2: sum_{k>=1} 2 x^(f(k)/f(1)) = 1; gamma = -log2 x; beta = sqrt((gamma-1)/(gamma+1))."""
    a1 = f(1)
    def S(x):
        return sum(2 * x ** (f(k) / a1) for k in range(1, kmax)) - 1
    x = mp.findroot(S, mp.mpf('0.27'))
    gam = -mp.log(x, 2)
    return float(x), float(gam), float(mp.sqrt((gam - 1) / (gam + 1)))


print("=" * 110)
print("H471 (k701)  Casimir/glatt als ko-/kontravarianter Teil; Koide-Erkundung")
print("=" * 110)

# ---------------- Teil A
print("\nTeil A: Herkunft der zwei Teile (sympy exakt)")
x1, x2, x3, x4 = sp.symbols('x1:5', real=True)
r2 = x1**2 + x2**2 + x3**2 + x4**2
w0 = x1 + sp.I * x2
lap = lambda u: sum(sp.diff(u, v, 2) for v in (x1, x2, x3, x4))
euler = lambda u: sum(v * sp.diff(u, v) for v in (x1, x2, x3, x4))
for k in range(1, 6):
    u = w0**k
    kel = r2**(-(k + 1)) * w0**k          # Kelvin-Partner |x|^(2-d) u(x/|x|^2), d = 4
    r_h = sp.simplify(lap(u)); r_k = sp.simplify(lap(kel))
    e_u = sp.simplify(euler(u) / u); e_k = sp.simplify(euler(kel) / kel)
    print(f"  k={k}: Delta w0^k = {r_h}, Delta Kelvin = {r_k}, Euler-Exponenten {e_u}, {e_k}; Produkt -lam+lam- = {-e_u*e_k} = k(k+2) = {k*(k+2)}")
k, w, j = sp.symbols('k w j', positive=True)
lp, lm = k + w, -(k + 2 - w)
kontr = sp.expand(-lp * lm); halb = sp.simplify((lp - lm) / 2)
print(f"  allgemein (Gewicht w): Kontraktion -lam+ lam- = {sp.factor(kontr)} ; Rest gegen (k+1)^2-(1-w)^2: {sp.simplify(kontr-((k+1)**2-(1-w)**2))}")
print(f"  halber Abstand (lam+ - lam-)/2 = {halb}  (unabhaengig von w)")
print(f"  Spin-Einheiten j=k/2, durch 4: Kontraktion/4 = (j+1/2)^2 - ((1-w)/2)^2 ; Casimir j(j+1) <=> (1-w)^2 = 1 <=> w in {sp.solve(sp.Eq((1-w)**2,1), w)} (w=0 und 2)")
print("  Bestandsgewichte: w=0 roh (Euler, H365 a=0 flach), w=1 Kern als Skalar (H370, kubisch, glatt), w=3/2 Feld selbst (H371, Levi-Civita), w=2 Spiegelbild von 0")
for wv, name in [(0, "w=0 (Casimir)"), (1, "w=1 (glatt)"), (sp.Rational(3, 2), "w=3/2 (Feld, blind)"), (2, "w=2")]:
    f = lambda kk, wv=wv: mp.sqrt((kk + 1) ** 2 - (1 - mp.mpf(wv)) ** 2)
    xx, gam, be = beta_aus_flaechen(f)
    inside = FENSTER[0] <= be <= FENSTER[1]
    print(f"   {name:22s}: Flaeche(j) ~ sqrt((j+1/2)^2-{float(((1-wv)/2)**2):.4f});  x={xx:.9f}  gamma={gam:.7f}  beta={be:.7f}  im m_W-Fenster: {inside}")
print("  Howe-sl(2) {Delta/2, r^2/2, E+d/2} auf harmonischen Polynomen Grad k in R^d: niedrigstes Gewicht kappa=(k+d/2)/2, Casimir kappa(kappa-1)")
for d in (4, 8, 16):
    kap = (k + sp.Rational(d, 2)) / 2
    cas = sp.expand(kap * (kap - 1))
    print(f"   d={d:2d}: Casimir = {sp.factor(cas)};  gleich j(j+1)=k(k+2)/4 fuer alle k: {sp.simplify(cas - k*(k+2)/4) == 0}")

# ---------------- Teil B
print("\nTeil B: Operationen auf der Ebene (1, J) (Sedenionen, alle Waende -1)")
L, R = LR([-1, -1, -1, -1]); I = np.eye(16); L8, R8 = L[8], R[8]
J = np.linalg.inv(L8) @ R8; g = 0.5 * I + J
G = -0.5 * L8 - R8; Gs = -(L8 + 0.5 * R8)   # Hand getauscht (H288 Nachtrag k505c)
print(f"  Rest J^2-1 = {np.abs(J@J-I).max():.1e};  [L8,R8] = {np.abs(L8@R8-R8@L8).max():.1e};  R8^-1 L8 - J = {np.abs(np.linalg.inv(R8)@L8 - J).max():.1e}")
print(f"  G  + L8 g      = {np.abs(G + L8@g).max():.1e}   (Hand 1, mit L8 ausgeklammert: Ebenenelement g = 1/2 + J)")
print(f"  G' + L8 (J g)  = {np.abs(Gs + L8@J@g).max():.1e}   (Hand 2, mit L8 ausgeklammert: J g = 1 + J/2, Komponenten vertauscht)")
print(f"  G' + R8 g      = {np.abs(Gs + R8@g).max():.1e}   (Hand 2, mit R8 ausgeklammert: wieder g = 1/2 + J)")
print("  => Der Handtausch ist L8 <-> R8 bei festem g; 'g -> J g' entsteht nur, wenn man in beiden Haenden L8 ausklammert (Wahl der Ausklammerung).")
# Invarianten (homogen Grad 1) numerisch
rng = np.random.default_rng(471)
kand = {
    "sqrt|a^2-b^2| (Casimir)": lambda a, b: np.sqrt(abs(a*a - b*b)),
    "|b| (glatt, J-Anteil)": lambda a, b: abs(b),
    "a+b (kontravariant j+1)": lambda a, b: a + b,
    "sqrt(a^2+b^2)": lambda a, b: np.hypot(a, b),
    "sqrt(|a b|)": lambda a, b: np.sqrt(abs(a*b)),
}
ops = {
    "Schub exp(pJ)": lambda a, b, p: (a*np.cosh(p) + b*np.sinh(p), a*np.sinh(p) + b*np.cosh(p)),
    "Tausch (a,b)->(b,a)": lambda a, b, p: (b, a),
    "Gewichtsverschiebung a->a+p": lambda a, b, p: (a + p, b),
}
print(f"  {'Kandidat':28s} | " + " | ".join(f"{o:28s}" for o in ops))
for kn, f in kand.items():
    row = []
    for on, op in ops.items():
        m = 0.0
        for _ in range(2000):
            a, b = rng.uniform(0.05, 3, 2); p = rng.uniform(-1, 1)
            if a >= b:   # nur Elemente wie g_j (J-Anteil > 1-Anteil); Schub bleibt im selben Bereich fuer kleine p
                a, b = b, a
            a2, b2 = op(a, b, p)
            if on.startswith("Schub") and not (b2 > abs(a2)):
                continue
            m = max(m, abs(f(a2, b2) - f(a, b)))
        row.append("invariant" if m < 1e-9 else f"nicht ({m:.2f})")
    print(f"  {kn:28s} | " + " | ".join(f"{x:28s}" for x in row))
print("  analytisch: Schub+Tausch => f = c sqrt|N| (eindeutig); Tausch allein => a+b, sqrt(a^2+b^2), sqrt|ab|, sqrt|N| u.a.; Gewichtsverschiebung => |b|;")
print("  Tausch+Gewichtsverschiebung => nur f = 0.")
print("  g_j-Werte: j | a+b (kontra) | Casimir | glatt b | a (ko-Versatz)")
for jj in (sp.Rational(1, 2), 1, sp.Rational(3, 2), 2):
    a, b = sp.Rational(1, 2), jj + sp.Rational(1, 2)
    print(f"   {str(jj):4s} | {a+b} | {sp.sqrt(b**2-a**2)} | {b} | {a}")

# ---------------- Teil C / K4
print("\nTeil C / K4 (Erkundung, Frame-Zuordnung vorab: Spur <-> Spin-1/2-Term (T), Ganzes <-> alle Spins (M); K = (1+R)/3 = 1/(3 p_1/2))")
Ke, sKe = 0.666661, 0.000007   # PDG-Massen, Fehler ~ m_tau
mnu = np.array([0.379, 8.81, 50.11])
Knu = mnu.sum() / np.sqrt(mnu).sum()**2
print(f"  Messwerte: K_e = {Ke} +- {sKe} (aus m_e, m_mu, m_tau); K_nu (Register H227) = {Knu:.6f}")
gL = 1.8646998
p_cas = 2 ** (1 - gL); p_gl = 0.5
var = {
    "C1 glatt/glatt (nicht blind)": 1 / (3 * p_gl),
    "C2 Casimir/Casimir (blind)": 1 / (3 * p_cas),
    "C3 R=(1-p^M_Cas)/p^T_gl": (1 + (1 - p_cas) / p_gl) / 3,
    "C4 R=(1-p^T_gl)/p^M_Cas": (1 + (1 - p_gl) / p_cas) / 3,
    "C6 A^2=Casimir(j=1)=2": (1 + 2 / 2) / 3,
    "C6' A^2=glatt(j=1)^2=9/4": (1 + 9 / 8) / 3,
}
for n_, Kv in var.items():
    print(f"   {n_:30s}: K = {Kv:.6f};  R = {3*Kv-1:.6f};  (K-K_e)/sigma = {(Kv-Ke)/sKe:+.1f};  K-K_nu = {Kv-Knu:+.4f}")
print(f"  K4: R_Cas = (1-p)/p mit p = 2^(1-gamma_L) = {p_cas:.6f}: R = {(1-p_cas)/p_cas:.6f}; |R-1| = {abs((1-p_cas)/p_cas-1):.3e} (Schranke 1e-6) -> K4 {'erfuellt' if abs((1-p_cas)/p_cas-1)<1e-6 else 'nicht erfuellt'}")
print("  2x2-Tensor: Spur^2 = Rest^2 im Paar (ko, kontra) = (j, j+1): Spur (j+1/2)^2*2, Rest 2*(1/2)^2 -> gleich nur bei j = 0 (Spin 0)")
print("  Ebene (1,J): Spur^2 = Rest^2 <=> a^2 = b^2 <=> N = 0 (lichtartig) <=> Casimir 0 <=> j = 0: g_0 = 1/2 + J/2 = C = (1+J)/2 (Kernprojektor)")
C = 0.5 * (I + J)
print(f"   Probe: g_0 - C = {np.abs(0.5*I + 0.5*J - C).max():.1e}; C^2 - C = {np.abs(C@C - C).max():.1e}; Norm a^2-b^2 = {0.25-0.25}")
print("  C5 (Gewicht 2 als Z3-Paar): R = |Dublett|^2/|Singulett|^2 haengt an der Amplitude A, nicht an der Zahl 2 der Paarzustaende;")
print("     Gewicht 2 legt nur fest, dass der Rest aus zwei konjugierten Moden besteht (A^2/2 = R), R = 1 braucht A^2 = 2 zusaetzlich.")
print("\nEnde k701.")
