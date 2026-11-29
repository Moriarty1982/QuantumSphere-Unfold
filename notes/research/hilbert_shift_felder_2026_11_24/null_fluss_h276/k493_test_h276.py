"""k493 (Test H276): Feldregel psi' = u w psi an den Waenden des Turms; Null-Einheit und linearer Fluss.
Vorab: Vorab_H276_Feldregel_Lage_in_der_Wand.md (Commit b119f60). Aufruf ohne Argumente; Ausgabe nach stdout (k493_out.txt)."""
import itertools
import numpy as np
import mpmath as mp
from scipy.linalg import expm

mp.mp.dps = 30
rng = np.random.default_rng(276)
LO, HI = mp.mpf("0.549074"), mp.mpf("0.549784")


def conj(x):
    n = len(x)
    if n == 1:
        return x.copy()
    h = n // 2
    return np.concatenate([conj(x[:h]), -x[h:]])


def mul(x, y, gs):
    """Wandprodukt aus k452: (a,b)(c,d) = (ac + g conj(d) b, da + b conj(c)); gs = Vorzeichen je Wand, innen zuerst."""
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    g, rest = gs[-1], gs[:-1]
    return np.concatenate([mul(a, c, rest) + g * mul(conj(d), b, rest), mul(d, a, rest) + mul(b, conj(c), rest)])


def basis(n, k):
    e = np.zeros(n)
    e[k] = 1.0
    return e


def Lmat(u, gs):
    n = len(u)
    return np.array([mul(u, basis(n, k), gs) for k in range(n)]).T


def zaehl(g):
    return mp.nsum(lambda k: 2 ** (1 - g * mp.sqrt(k * (k + 2) / 3)), [1, mp.inf]) - 1


GL = mp.findroot(zaehl, 1.8647)
BS = mp.sqrt((GL - 1) / (GL + 1))
P0 = mp.log(3) / 2
print("H276 (k493)  Feldregel an den Waenden, Null-Einheit")
print(f"gamma_L = {mp.nstr(GL, 12)}  beta_sym = {mp.nstr(BS, 12)}  p0 = (1/2)ln3 = {mp.nstr(P0, 12)}")
print()

# ---------------- Teil A ----------------
print("Teil A: eine Wand, Regel psi(s) = exp(u s) psi0 mit psi0 = 1")
rA = rB = rC = 0
for s in rng.uniform(-2, 2, 200):
    for g, f in ((+1, np.tanh), (-1, np.tan)):
        psi = expm(Lmat(basis(2, 1), [g]) * s) @ basis(2, 0)
        rA = max(rA, abs(psi[1] / psi[0] - f(s))) if abs(np.cos(s)) > 0.05 else rA
    psi = expm(Lmat(basis(2, 1), [+1]) * s) @ basis(2, 0)
    em, ep = (psi[0] - psi[1]) / 2, (psi[0] + psi[1]) / 2  # Anteile an e_- und e_+
    rB = max(rB, abs(em / ep - np.exp(-2 * s)))
    b, x = psi[1] / psi[0], em / ep
    rC = max(rC, abs(x - (1 - b) / (1 + b)))
print(f"  Spiegel (j^2 = +1): j-Anteil/1-Anteil = tanh(s); Verdrehung (i^2 = -1): tan(s); max. Rest = {rA:.2e}")
print(f"  Spiegel: Anteil e_- / Anteil e_+ = exp(-2s), max. Rest = {rB:.2e};  Woerterbuch x = (1-b)/(1+b), max. Rest = {rC:.2e}")
etab = -mp.log(BS)
print(f"  Frame-Leiter (Portgewichte 1 : x, x = exp(-2 eta)): P eta = 0 (1:1, b = 0), M eta = -ln(beta_sym) = {mp.nstr(etab, 10)} (b = tanh eta = {mp.nstr(mp.tanh(etab), 10)}, 1/gamma_L = {mp.nstr(1 / GL, 10)}),"
      f" R eta -> inf (1:0, b = 1), T eta = {mp.nstr(-etab, 10)} (j -> -j)")
print(f"  gamma_L = (1+x)/(1-x) = coth(eta_b): {mp.nstr(mp.coth(etab), 12)}")
print(f"  Drei lineare Parameter desselben Frames M: eta_b = -ln(beta) = {mp.nstr(etab, 10)} (Spiegel, von P), alpha = arctan(beta) = {mp.nstr(mp.atan(BS), 10)} (Verdrehung, von R),"
      f" eps = artanh(beta) = {mp.nstr(mp.atanh(BS), 10)} (Schub, von R)")
print()

# ---------------- Teil B ----------------
print("Teil B: zwei Waende (g1, g2), Einheiten e1, e2, e3 = e1 e2; Null-Einheit und linearer Fluss")
for gs in itertools.product((+1, -1), repeat=2):
    sq = [mul(basis(4, k), basis(4, k), list(gs))[0] for k in (1, 2, 3)]
    anti = max(np.abs(mul(basis(4, a), basis(4, b), list(gs)) + mul(basis(4, b), basis(4, a), list(gs))).max() for a, b in ((1, 2), (1, 3), (2, 3)))
    # Assoziator
    ass = 0
    for _ in range(50):
        x, y, z = rng.normal(size=(3, 4))
        ass = max(ass, np.abs(mul(mul(x, y, list(gs)), z, list(gs)) - mul(x, mul(y, z, list(gs)), list(gs))).max())
    pos = [k for k, q in zip((1, 2, 3), sq) if q > 0]
    neg = [k for k, q in zip((1, 2, 3), sq) if q < 0]
    line = f"  (g1, g2) = ({gs[0]:+d}, {gs[1]:+d}): e1^2, e2^2, e3^2 = {[int(q) for q in sq]}; Antikommutator-Rest {anti:.1e}; Assoziator-Rest {ass:.1e}"
    if pos and neg:
        u = basis(4, pos[0]) + basis(4, neg[0])
        L = Lmat(u, list(gs))
        u2 = np.abs(mul(u, u, list(gs))).max()
        r1 = r2 = 0
        for s in rng.uniform(-3, 3, 100):
            E = expm(L * s)
            r1 = max(r1, np.abs(E - (np.eye(4) + L * s)).max())
            psi = E @ basis(4, 0)
            r2 = max(r2, abs(psi[pos[0]] / psi[0] - s), abs(psi[neg[0]] / psi[0] - s))
        line += f"; Null-Einheit u = e{pos[0]} + e{neg[0]}: |u^2| = {u2:.1e}, exp(L_u s) - (1 + L_u s): {r1:.1e}, Verhaeltnis - s: {r2:.1e}"
    else:
        line += "; keine Null-Einheit (alle Quadrate gleich)"
    print(line)
print()

# ---------------- Teil C ----------------
print("Teil C: Klassifikation ueber alle Wandmuster (1 bis 3 Waende)")
print("   Muster (innen ... aussen)   #(e^2=+1)  #(e^2=-1)  u^2 skalar (Rest)  L_u^2 = u^2 (Rest)  Null-Kegel")
for nw in (1, 2, 3):
    n = 2**nw
    for gs in itertools.product((+1, -1), repeat=nw):
        gl = list(gs)
        sq = [mul(basis(n, k), basis(n, k), gl)[0] for k in range(1, n)]
        npos, nneg = sum(1 for q in sq if q > 0), sum(1 for q in sq if q < 0)
        rs = rl = 0
        for _ in range(40):
            u = np.concatenate([[0.0], rng.normal(size=n - 1)])
            uu = mul(u, u, gl)
            q = sum(c * c * s for c, s in zip(u[1:], sq))
            rs = max(rs, np.abs(uu - q * basis(n, 0)).max())
            L = Lmat(u, gl)
            rl = max(rl, np.abs(L @ L - q * np.eye(n)).max())
        cone = f"ja, Dimension {n - 2}" if npos and nneg else "nein"
        print(f"   {str(tuple(f'{g:+d}' for g in gs)):28s} {npos:6d} {nneg:10d} {rs:16.1e} {rl:18.1e}     {cone}")
print("   reiner Divisionsturm = alle -1; reiner Spiegelturm = alle +1")
print()

# ---------------- Teil D ----------------
print("Teil D: Familie u = c_m j + c_t i, q^2 = c_m^2 - c_t^2; rho(p) = tanh(q p)/q bzw. tan(|q| p)/|q|, Steigung 1 bei p = 0")


def rho(q2, p):
    q2 = mp.mpf(q2)
    if q2 > 0:
        q = mp.sqrt(q2)
        return mp.tanh(q * p) / q
    if q2 < 0:
        q = mp.sqrt(-q2)
        return mp.tan(q * p) / q
    return p


# numerische Kontrolle der Familie am 2-Wand-Produkt (+1, -1): e1 Spiegel, e2 Verdrehung
rD = 0
for _ in range(100):
    cm, ct, s = rng.uniform(0.1, 1.5), rng.uniform(0.1, 1.5), rng.uniform(0.05, 0.8)
    u = cm * basis(4, 1) + ct * basis(4, 2)
    psi = expm(Lmat(u, [+1, -1]) * s) @ basis(4, 0)
    r = np.hypot(psi[1], psi[2]) / psi[0] / np.hypot(cm, ct)  # Auslenkung je Einheitsrichtung
    rD = max(rD, abs(r - float(rho(cm**2 - ct**2, s))))
print(f"  Kontrolle am Wandprodukt (+1, -1), 100 Proben: max. Rest = {rD:.2e}")
q2lo = mp.findroot(lambda q2: rho(q2, P0) - LO, 0.004)
q2hi = mp.findroot(lambda q2: rho(q2, P0) - HI, -0.008)
q2z = mp.findroot(lambda q2: rho(q2, P0) - BS, -0.002)
print(f"  p = (1/2)ln3: rho im 2-sigma-Korridor fuer q^2 in [{mp.nstr(q2hi, 6)}; {mp.nstr(q2lo, 6)}]  (q^2 = 0: rho = {mp.nstr(P0, 10)})")
print(f"  Zaehlpostulat braeuchte q^2 = {mp.nstr(q2z, 6)} (Verdrehung leicht staerker, c_t^2/c_m^2 - 1 in dieser Groessenordnung)")
for q2 in (1, 0.25, 0.01, 0, -0.01, -0.25, -1):
    print(f"     q^2 = {q2:6}: rho(p0) = {mp.nstr(rho(q2, P0), 10)}")
print()

# ---------------- Teil E ----------------
print("Teil E: drei Lesarten derselben Tiefe (Liste vorab fest)")
print(f"  p = (1/2)ln3: Spiegel tanh p = {mp.nstr(mp.tanh(P0), 12)}, Null p = {mp.nstr(P0, 12)}, Verdrehung tan p = {mp.nstr(mp.tan(P0), 12)}")
print(f"  im Korridor: Spiegel {'ja' if LO <= mp.tanh(P0) <= HI else 'nein'}, Null {'ja' if LO <= P0 <= HI else 'nein'}, Verdrehung {'ja' if LO <= mp.tan(P0) <= HI else 'nein'}")
print(f"  umgekehrt, Tiefe = beta_sym (Null-Lesart): Spiegel-Lesart tanh(beta_sym) = {mp.nstr(mp.tanh(BS), 10)}  (Korridor [{mp.nstr(mp.tanh(LO), 8)}; {mp.nstr(mp.tanh(HI), 8)}]),"
      f" Verdrehungs-Lesart tan(beta_sym) = {mp.nstr(mp.tan(BS), 10)}")
print("  Bestandsgroessen von M zum Vergleich mit 1/2: "
      f"1/gamma_L = {mp.nstr(1 / GL, 8)}, p1 = 2^(1-gamma_L) = {mp.nstr(2 ** (1 - GL), 8)}, arctan(beta_sym) = {mp.nstr(mp.atan(BS), 8)}, x = {mp.nstr(BS**2, 8)}, sin^2(theta_W) = {mp.nstr(1 / (1 + GL**2), 8)}")
st = {"1/gamma_L": 1 / GL, "p1": 2 ** (1 - GL), "arctan(beta_sym)": mp.atan(BS), "x": BS**2}
tl, th = mp.tanh(LO), mp.tanh(HI)
print("  davon im Korridor der Spiegel-Lesart: " + (", ".join(k for k, v in st.items() if tl <= v <= th) or "keine"))
