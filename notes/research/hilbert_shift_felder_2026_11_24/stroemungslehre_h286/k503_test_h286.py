"""H286 (k503): Folgt das gleiche Gewicht von Schub und Drehung aus der Stroemungslehre?
Vorab-Notiz: Vorab_H286_Stroemungslehre.md (Commit e790a0c). Aufruf ohne Argumente; Ausgabe nach stdout (abgelegt als k503_out.txt)."""
import itertools
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.linalg import eig

P0 = np.log(3) / 2
FENSTER = (0.549074, 0.549784)


def lesart(u2, p=P0):
    """Lesart t(p) des Flusses mit u^2 = u2 (H276/H277): tanh fuer u2 > 0, tan fuer u2 < 0, p fuer u2 = 0."""
    if u2 > 0:
        return np.tanh(np.sqrt(u2) * p) / np.sqrt(u2)
    if u2 < 0:
        return np.tan(np.sqrt(-u2) * p) / np.sqrt(-u2)
    return p


def im_fenster(b):
    return FENSTER[0] <= b <= FENSTER[1]


print("H286 (k503)  Stroemungslehre an der Wand")
print(f"p0 = ln(3)/2 = {P0:.9f}; Fenster beta [{FENSTER[0]}; {FENSTER[1]}]")

# ---------------------------------------------------------------- S1
print("\nTeil S1: Woerterbuch")
a, b, c = sp.symbols("a b c", real=True)
I2 = sp.eye(2)
jj = sp.Matrix([[1, 0], [0, -1]])
ii = sp.Matrix([[0, 1], [-1, 0]])
kk = jj * ii
u = a * ii + b * jj + c * kk
print("  k = j i =", kk.tolist(), "; i antisymmetrisch:", ii.T == -ii, "; j, k symmetrisch:", jj.T == jj and kk.T == kk)
print("  u = a i + b j + c k: Spur =", sp.trace(u), "; u^2 =", sp.simplify(u * u).tolist())
Om = (u - u.T) / 2
St = (u + u.T) / 2
omega = Om[1, 0] - Om[0, 1]            # Wirbelstaerke dv_y/dx - dv_x/dy
sig2 = sp.simplify(2 * (St * St).trace())  # (Verzerrungsrate)^2 = 2 S:S
Q = sp.simplify((omega**2 - sig2) / 4)
print("  Wirbelstaerke omega =", omega, "; Verzerrungsrate^2 = 2 S:S =", sig2, "; Q = (omega^2 - sigma^2)/4 =", Q,
      "; Q + u^2-Koeffizient =", sp.simplify(Q + (u * u)[0, 0]))


def killing(X, Y, basis):
    def ad(Z):
        cols = []
        for B in basis:
            C = Z * B - B * Z
            sol = sp.solve(list(sum((sp.Symbol(f"x{n}") * basis[n] for n in range(3)), sp.zeros(2)) - C), [sp.Symbol(f"x{n}") for n in range(3)], dict=True)[0]
            cols.append([sol[sp.Symbol(f"x{n}")] for n in range(3)])
        return sp.Matrix(cols).T
    return (ad(X) * ad(Y)).trace()


bas = [ii, jj, kk]
print("  Killing-Form: B(i,i) =", killing(ii, ii, bas), ", B(j,j) =", killing(jj, jj, bas), ", B(k,k) =", killing(kk, kk, bas),
      ", B(i,j) =", killing(ii, jj, bas), ", B(i,k) =", killing(ii, kk, bas), ", B(j,k) =", killing(jj, kk, bas))
print("  => genau eine Richtung mit negativer Killing-Form (i, kompakt: Wirbel), zwei mit positiver (j, k: Verzerrung). Die Zuordnung")
print("     Drehung <-> Wirbel, Schub/Spiegel <-> Verzerrung ist eine Eigenschaft der Algebra. Auf der Hoehenlinie (H285): V_i ohne reellen")
print("     festen Punkt (elliptisch), V_k mit zwei festen Punkten t = +-1 (hyperbolisch).")
print("  Typen der Stroemung x' = u x: u^2 < 0 geschlossene Bahnen (Wirbel ueberwiegt), u^2 > 0 Staupunkt mit Streckung, u^2 = 0 einfache")
print("     Scherstroemung (Couette): Wirbelstaerke = Verzerrungsrate, Q = 0.")

# ---------------------------------------------------------------- S2
print("\nTeil S2: Haftbedingung")
x, y, z = sp.symbols("x y z", real=True)
f1, f2 = sp.Function("f1"), sp.Function("f2")
vx = y * f1(x, y)   # allgemeines glattes Feld mit v = 0 auf der Wand y = 0
vy = y * f2(x, y)
grad = sp.Matrix([[sp.diff(vx, x), sp.diff(vx, y)], [sp.diff(vy, x), sp.diff(vy, y)]]).subs(y, 0).doit()
print("  v = y (f1, f2) (verschwindet auf der Wand y = 0): Gradient an der Wand =", grad.tolist())
div = sp.simplify(grad.trace())
print("  Divergenz an der Wand =", div, "; mit Divergenz 0 (f2(x,0) = 0): Gradient^2 =",
      sp.simplify((grad.subs(f2(x, 0), 0)) ** 2).tolist())
print("  ohne Volumentreue: Gradient^2 - Divergenz * Gradient =", sp.simplify(grad**2 - div * grad).tolist())
t1, t2, t3, n1, n2, n3 = sp.symbols("t1 t2 t3 n1 n2 n3", real=True)
tau = sp.Matrix([t1, t2, t3]); nv = sp.Matrix([n1, n2, n3])
M3 = tau * nv.T
print("  drei Dimensionen, Gradient tau (x) n: M^2 - (n.tau) M =", sp.simplify(M3 * M3 - (nv.dot(tau)) * M3).tolist(), " => M^2 = 0 bei n.tau = 0")
print("  Umkehrung fuer lineare ebene Stroemungen: det u =", sp.factor(u.det()), "= -u^2; eine Linie ruhender Punkte (Kern) gibt es genau bei u^2 = 0.")
print("  Kern bei a = c, b = 0 (u = a (i + k)):", (ii + kk).nullspace()[0].T.tolist(), "; das ist H284 B (ruhender Zustand <=> u^2 = 0) in der")
print("  Sprache der Stroemung: 'die Stroemung haftet an einer Wand'. Neu ist nur der Grund der Haftung (Zaehigkeit); er ist nicht im Bestand.")

# ---------------------------------------------------------------- S3 a, b
print("\nTeil S3: gedrehte Verzerrung, Rayleigh-Kriterium, Relaxation auf den Rand")
m, K, s, Om_, S_ = sp.symbols("m K s Omega S", positive=True)
ueff = m * jj + K / 2 * ii
rot = sp.Matrix([[sp.cos(K * s / 2), -sp.sin(K * s / 2)], [sp.sin(K * s / 2), sp.cos(K * s / 2)]])
Mlab = m * (jj * sp.cos(K * s) + kk * sp.sin(K * s))
# mitgedrehte Koordinaten y = R(s)^-1 x: y' = (R^-1 M R - R^-1 R') y
cor2 = sp.simplify(rot.T * Mlab * rot - rot.T * sp.diff(rot, s))
print("  (a) Verzerrung der Staerke m, Hauptachsen drehen sich mit Winkelgeschwindigkeit K/2 (Erzeuger j cos Ks + k sin Ks):")
print("      im mitgedrehten Rahmen: y' =", cor2.tolist(), "y  (m j + (K/2) i =", ueff.tolist(), "); Differenz:", sp.simplify(cor2 - ueff).tolist())
print("      Quadrat:", sp.simplify(cor2 * cor2).tolist(), "=> u^2 = m^2 - K^2/4: Verzerrung gegen Drehung der Hauptachsen (H280 als Stroemung).")
A = sp.Matrix([[0, 2 * Om_], [-(2 * Om_ - S_), 0]])
print("  (b) Rayleigh: Stoerung in rotierender Scherstroemung, A =", A.tolist(), "; A^2 =", sp.factor((A * A)[0, 0]), "(mal Einheit) = -kappa^2")
aa = 2 * Om_ - S_ / 2; bb = S_ / 2
print("      A - (a i + b k) mit a = 2 Omega - S/2, b = S/2:", sp.simplify(A - (aa * ii + bb * kk)).tolist(), "; b^2 - a^2 + kappa^2 =",
      sp.simplify(bb**2 - aa**2 + 2 * Om_ * (2 * Om_ - S_)))
print("      Rand kappa^2 = 0: S = 2 Omega (a = b; keine absolute Wirbelstaerke, konstanter Drehimpuls) oder Omega = 0 (a = -b; reine Scherung).")
print("      Der Rayleigh-Rand ist u^2 = 0 mit a = Drehanteil, b = Scheranteil, also 'gleiches Gewicht' im Sinn von H285.")

# ---------------------------------------------------------------- S3 c
print("  (c) Relaxation: psi' = (m j + (K/2) i - nu) psi, m' = gamma (m0 - m) - eps psi^T j psi; K = 2, Lauf bis s = 20000")
jn = np.array([[1.0, 0.0], [0.0, -1.0]]); inn = np.array([[0.0, 1.0], [-1.0, 0.0]])
Kn = 2.0
SEND = 20000.0


def lauf(m0, gam, eps, nu, antrieb=True):
    def rhs(_, w):
        psi = w[:2]; mm = w[2]
        dpsi = (mm * jn + Kn / 2 * inn - nu * np.eye(2)) @ psi
        dm = (gam * (m0 - mm) if antrieb else 0.0) - eps * psi @ jn @ psi
        return [dpsi[0], dpsi[1], dm]
    sol = solve_ivp(rhs, (0, SEND), [1e-3, 1e-3, m0], method="LSODA", rtol=1e-10, atol=1e-14,
                    t_eval=np.linspace(0.9 * SEND, SEND, 4001))
    mm = sol.y[2]
    return mm.mean(), mm.max() - mm.min(), np.sqrt((sol.y[0] ** 2 + sol.y[1] ** 2).mean())


print("      Erhaltung ohne Antrieb und Daempfung (m0 = 2, eps = 1): ", end="")
def rhs0(_, w):
    psi = w[:2]; mm = w[2]
    dpsi = (mm * jn + Kn / 2 * inn) @ psi
    return [dpsi[0], dpsi[1], -1.0 * psi @ jn @ psi]
s0 = solve_ivp(rhs0, (0, 50), [1e-3, 1e-3, 2.0], method="DOP853", rtol=1e-12, atol=1e-14, dense_output=True)
E = lambda w: w[0] ** 2 + w[1] ** 2 + w[2] ** 2
ee = [E(s0.sol(t)) for t in np.linspace(0, 50, 201)]
mm0 = np.array([s0.sol(t)[2] for t in np.linspace(0, 50, 2001)])
print(f"|psi|^2 + m^2/eps schwankt um {max(ee) - min(ee):.1e}; m laeuft zwischen {mm0.min():.6f} und {mm0.max():.6f} (kein Stillstand am Rand m = 1)")

maxabw = 0.0; maxschw = 0.0; nlauf = 0
zeilen = []
for m0, gam, eps, nu in itertools.product([0.5, 1.2, 2.0, 5.0], [0.1, 1.0], [0.1, 1.0, 10.0], [0.3, 0.1, 0.03, 0.01]):
    ziel = np.sqrt(Kn**2 / 4 + nu**2)
    mend, schw, amp = lauf(m0, gam, eps, nu)
    nlauf += 1
    if m0 > ziel:
        maxabw = max(maxabw, abs(mend - ziel)); maxschw = max(maxschw, schw)
    zeilen.append((m0, gam, eps, nu, ziel, mend, schw, amp))
print("      m0    gamma  eps    nu     Schwelle sqrt(1+nu^2)   m_Ende        Schwankung  |psi|")
for zl in zeilen:
    if (zl[1], zl[2]) in ((0.1, 0.1), (1.0, 10.0)):
        print("      %-5g %-6g %-6g %-6g %-23.9f %-13.9f %-11.1e %.4e" % zl)
print(f"      ({nlauf} Laeufe; gezeigt sind die Ecken (gamma, eps) = (0.1, 0.1) und (1, 10); alle Zeilen in der Auswertung)")
unter = [zl for zl in zeilen if zl[0] < zl[4]]
print(f"      m0 ueber der Schwelle ({len(zeilen) - len(unter)} Laeufe): max |m_Ende - sqrt(K^2/4 + nu^2)| = {maxabw:.2e}; max Schwankung = {maxschw:.2e}")
print(f"      m0 unter der Schwelle ({len(unter)} Laeufe): max |m_Ende - m0| = {max(abs(zl[5] - zl[0]) for zl in unter):.2e}; max |psi| = {max(zl[7] for zl in unter):.1e}")
print("      u^2 im Endzustand = nu^2: nu = 0.3, 0.1, 0.03, 0.01 -> Lesart t(p0) =",
      ", ".join(f"{lesart(nu**2):.6f} ({'im' if im_fenster(lesart(nu**2)) else 'ausserhalb'} Fenster)" for nu in [0.3, 0.1, 0.03, 0.01]))
nug = np.sqrt(0.0042)
print(f"      Das Fenster verlangt nu/m <= {nug:.4f} (u^2/m^2 <= 0.0042); der Endzustand liegt bei B/A <= 0, das Zaehlpostulat bei B/A = +0.0018.")
print(f"      Anfachung ueber die Wandtiefe p0 bei m0 = 1.2, nu = 0.01: exp((sqrt(m0^2 - 1) - nu) p0) = {np.exp((np.sqrt(1.2**2 - 1) - 0.01) * P0):.3f};"
      f" Relaxationszeit des Modells >> p0 (Lauf 20000 = {20000 / P0:.0f} Wandtiefen).")

# ---------------------------------------------------------------- S4
print("\nTeil S4: Beltrami-Stroemung")
mB, KB = sp.symbols("m K", positive=True)
v = sp.Matrix([mB * sp.cos(KB * z), mB * sp.sin(KB * z), 0])
curl = sp.Matrix([sp.diff(v[2], y) - sp.diff(v[1], z), sp.diff(v[0], z) - sp.diff(v[2], x), sp.diff(v[1], x) - sp.diff(v[0], y)])
print("  v = m (cos Kz, sin Kz, 0): rot v + K v =", sp.simplify(curl + KB * v).T.tolist(), "; v x rot v =", sp.simplify(v.cross(curl)).T.tolist(),
      "; Helizitaetsdichte v.rot v =", sp.simplify(v.dot(curl)))
G3 = v.jacobian([x, y, z])
print("  Gradient^2 =", sp.simplify(G3 * G3).tolist(), "(nilpotent fuer jedes m und K)")
print("  => stationaere Loesung fuer jedes Paar (m, K); keine Bedingung, die K an m bindet. Die Helizitaet -K m^2 hat kein Extremum bei K = 2m.")

# ---------------------------------------------------------------- S5
print("\nTeil S5: Kelvin-Helmholtz an der Wand U = tanh(m s), m = 1")
al = sp.Symbol("alpha", positive=True)
U = sp.tanh(y); psi = 1 / sp.cosh(y)
rest = sp.simplify((U * (sp.diff(psi, y, 2) - al**2 * psi) - sp.diff(U, y, 2) * psi).subs(al, 1).rewrite(sp.exp))
print("  Rayleigh-Gleichung bei c = 0, alpha = 1, psi = sech y: Rest =", rest)


def anfachung(alpha, L=12.0, N=801):
    yy = np.linspace(-L, L, N); h = yy[1] - yy[0]
    Ui = np.tanh(yy[1:-1]); Upp = -2 * np.tanh(yy[1:-1]) / np.cosh(yy[1:-1]) ** 2
    n = N - 2
    D2 = (np.diag(np.ones(n - 1), 1) - 2 * np.eye(n) + np.diag(np.ones(n - 1), -1)) / h**2
    Bm = D2 - alpha**2 * np.eye(n)
    Am = np.diag(Ui) @ Bm - np.diag(Upp)
    w = eig(Am, Bm, right=False)
    return alpha * np.max(w.imag)


als = np.arange(0.30, 0.61, 0.02)
gr = np.array([anfachung(a_) for a_ in als])
i0 = gr.argmax()
pf = np.polyfit(als[i0 - 2:i0 + 3], gr[i0 - 2:i0 + 3], 2)
amax = -pf[1] / (2 * pf[0])
print(f"  groesste Anfachung (finite Differenzen, L = 12, N = 801): alpha_max = {amax:.4f}, Rate alpha c_i = {np.polyval(pf, amax):.4f}"
      f"; Kontrolle am Rand: Rate bei alpha = 0.98: {anfachung(0.98):.4f}, bei alpha = 1.05: {anfachung(1.05):.1e}")
for name, Kv in (("K = alpha_c = 1", 1.0), ("K = 2 alpha_c = 2", 2.0), (f"K = alpha_max = {amax:.4f}", amax), (f"K = 2 alpha_max = {2 * amax:.4f}", 2 * amax)):
    bl = lesart(1 - Kv**2 / 4)
    print(f"  {name:28s}: u^2 = {1 - Kv**2 / 4:+.6f}, Lesart t(p0) = {bl:.6f}, im Fenster: {im_fenster(bl)}")
print("  Nur K = 2 alpha_c liegt im Fenster; der Faktor 2 ist nach der Vorab-Notiz eine Wahl und zaehlt als gesetzt.")

# ---------------------------------------------------------------- Pruefgroessen
print("\nPruefgroessen K1: Q + u^2 = 0 exakt:", sp.simplify(Q + (u * u)[0, 0]) == 0, "; Killing-Form trennt i von j, k:",
      killing(ii, ii, bas) < 0 and killing(jj, jj, bas) > 0 and killing(kk, kk, bas) > 0)
print(f"Pruefgroessen K2: S3 (c) auf dem Gitter ueber der Schwelle |m_Ende - sqrt(K^2/4 + nu^2)| < 1e-4: {maxabw < 1e-4} (max {maxabw:.2e});"
      " S2 exakt fuer jede volumentreue Stroemung mit Haftung")
print("Pruefgroessen K3 (Feststellung, keine Rechnung): Zutaten (Zaehigkeit bzw. Antrieb, Rueckwirkung, Daempfung) im Bestand: nein (Suche in der Vorab-Notiz);"
      " Mechanismus bei Tiefe p0: nein (Anfachung ueber p0 klein, Relaxation braucht viele Wandtiefen)")
