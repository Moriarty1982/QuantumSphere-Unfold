"""k819 (H550): Folgt der Drehsinn der Wand (Bit H540) aus der Hand von G?  Rechnung nach Vorab_H550_Drehsinn_aus_der_Hand_von_G.md (Teile a-c, V0).
OHNE Urteil.  Aufruf aus beliebigem Ordner:  python k819_test_h550.py      (schreibt k819_out.txt neben das Skript)
Konventionen: Sedenionen-Aufbau, L8, R8, C, J_B, G, d(theta), S(t) wie k815 (../wandbit_sigma_rel_h546/k815_wandbit_sigma_rel.py, Schritt 6, Zeilen 252-265);
Ring-Geometrie, psi_A, psi_B, Gauss-Verschlingung wie ../gedankenexperiment_proben_2026_11_26/bilder_zwei_sonden/ring_klebungen_3d_bild.py und hopf_ring_h352/k579_test_h352.py."""
import os, re, subprocess, sys, math
import numpy as np, sympy as sp, mpmath as mp
from scipy.linalg import expm

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.abspath(os.path.join(HERE, ".."))          # notes/research
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
OUT = []
def P(*a):
    s = " ".join(str(x) for x in a); OUT.append(s); print(s)
HDR = "=" * 140
CHK = []                                                  # (Name, bool)
def check(name, ok, detail=""):
    CHK.append((name, bool(ok))); P(f"  [{'PASS' if ok else 'FAIL'}] {name} {detail}")
np.set_printoptions(linewidth=200, suppress=True, precision=6)

P(HDR); P("H550 (k819)  Drehsinn der Wand (H540) und Hand von G  (Rechnung ohne Urteil)"); P(HDR)
fr = subprocess.run(["free", "-g"], capture_output=True, text=True).stdout
P("RAM-Check vor dem Lauf (free -g):"); P(fr.rstrip())
try:
    avail = int(fr.splitlines()[1].split()[-1]); P(f"-> freier Arbeitsspeicher (available): {avail} GB (Schwelle 2 GB)")
except Exception as ex:
    P("RAM-Auswertung nicht moeglich:", ex)

# ============================================================ Aufbau Sedenionen (k815 Schritt 6)
def conj16(x): y = -x.copy(); y[0] = x[0]; return y
def mul16(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul16(a, c) - mul16(conj16(d), b), mul16(d, a) + mul16(b, conj16(c))])
Eb = np.eye(16)
L8 = np.array([mul16(Eb[8], Eb[k]) for k in range(16)]).T
R8 = np.array([mul16(Eb[k], Eb[8]) for k in range(16)]).T
G = -0.5 * L8 - R8
C16 = np.diag([1.0] * 8 + [-1.0] * 8)
JB = L8 @ C16
KC = np.diag([1.0] + [-1.0] * 15)                         # Konjugation x -> xbar (Anti-Automorphismus), nur zur Information
KER = [0, 8]; kb = lambda M: M[np.ix_(KER, KER)]
INV = lambda M: np.linalg.inv(M)
def d_(th, full=False): M = expm(-th * L8 / 2); return M if full else kb(M)
def S_(t, full=False): M = expm(t * G); return M if full else kb(M)
I16 = np.eye(16)

# ============================================================ V0
P("\n" + HDR + "\nV0  Kontrollen\n" + HDR)
mp.mp.dps = 40
c_ = -2 * mp.atan(3 / mp.sqrt(2)) / (2 * mp.pi)           # c = tau0/(2 pi)
bp = 2 / (4 + c_); bm = 2 / (4 - c_)
P(f"  c = tau0/(2pi) = {mp.nstr(c_, 20)};  beta+ = 2/(4+c) = {mp.nstr(bp, 20)};  beta- = 2/(4-c) = {mp.nstr(bm, 20)}")
check("beta+ = 0.549417509080936", abs(bp - mp.mpf("0.549417509080936")) < 1e-15, f"(Diff {mp.nstr(abs(bp-mp.mpf('0.549417509080936')),3)})")
check("beta- = 0.458738627850603", abs(bm - mp.mpf("0.458738627850603")) < 1e-15, f"(Diff {mp.nstr(abs(bm-mp.mpf('0.458738627850603')),3)})")
check("L8^2 = -1, R8^2 = -1, [L8,R8] = 0, C^2 = 1, J_B^2 = 1",
      max(np.abs(L8@L8+I16).max(), np.abs(R8@R8+I16).max(), np.abs(L8@R8-R8@L8).max(), np.abs(C16@C16-I16).max(), np.abs(JB@JB-I16).max()) < 1e-12)
check("Kern invariant (L8, R8, C, J_B, G); G|Kern = -(3/2) L8|Kern; L8|Kern = R8|Kern",
      all(np.abs(M[np.ix_([k for k in range(16) if k not in KER], KER)]).max() < 1e-12 and np.abs(M[np.ix_(KER, [k for k in range(16) if k not in KER])]).max() < 1e-12 for M in (L8, R8, C16, JB, G))
      and np.abs(kb(G) + 1.5 * kb(L8)).max() < 1e-12 and np.abs(kb(L8) - kb(R8)).max() < 1e-12)
ths = (0.3, 1.0, 2.5, -1.7)
r1 = max(np.abs(d_(t) - S_(t / 3)).max() for t in ths)
check("d(theta) = S(theta/3) auf dem Kern (Rest <= 1e-12)", r1 <= 1e-12, f"(max Rest {r1:.2e})")
r2 = max(np.abs(kb(C16) @ d_(t) @ kb(C16) - d_(-t)).max() for t in ths); r2f = max(np.abs(C16 @ d_(t, True) @ C16 - d_(-t, True)).max() for t in ths)
r3 = max(np.abs(kb(JB) @ d_(t) @ INV(kb(JB)) - d_(-t)).max() for t in ths); r3f = max(np.abs(JB @ d_(t, True) @ INV(JB) - d_(-t, True)).max() for t in ths)
check("C d(theta) C = d(-theta)  (Kern / ganz S^16)", max(r2, r2f) <= 1e-12, f"(Kern {r2:.1e}, voll {r2f:.1e})")
check("J_B d(theta) J_B^-1 = d(-theta)  (Kern / voll)", max(r3, r3f) <= 1e-12, f"(Kern {r3:.1e}, voll {r3f:.1e})")

# ============================================================ Teil a
P("\n" + HDR + "\nTeil a  Schliessgleichung mit expliziten Vorzeichen (sympy)\n" + HDR)
sK, sT = sp.symbols("sigma_K sigma_tau", real=True)
n, Kr, L, tau0, w, beta = sp.symbols("n K L tau0 w beta", real=True)
P("Gleichung (Vorzeichen explizit):   sigma_K*K*L  =  2*pi*n + sigma_tau*tau0     (L = 2*pi*w/beta, K = 2, w = 1; n ganz)")
P("  sigma_K  = Drehsinn der Kraeuselphase entlang der Linie in positiver l-Richtung (+1 = Konvention des Bestands, K*l mit K > 0)")
P("  sigma_tau = Vorzeichen des Naht-Sprungs je Durchgang in positiver l-Richtung (+1 = Sprung tau0 = psi_A - psi_B = -2 arctan(3/sqrt 2) des Bestands; -1 = -tau0)")
eq = sp.Eq(sK * 2 * (2 * sp.pi) / beta, 2 * sp.pi * n + sT * tau0)
P("  eingesetzt:", sp.sstr(eq))
def beta_of(sk, st, nn):
    return sp.simplify(sp.solve(eq.subs({sK: sk, sT: st, n: nn}), beta)[0])
# n = 4*sigma_K macht beta > 0 (Windung in Richtung der Kraeuselung)
beta_gen = sp.simplify(sp.solve(eq.subs(n, 4 * sK), beta)[0])
P("  mit n = 4*sigma_K (positive Wicklung in Kraeuselrichtung):   beta =", beta_gen)
beta_s = sp.simplify(beta_gen.subs({sK**2: 1}))
P("  fuer sigma_K^2 = sigma_tau^2 = 1 vereinfacht:  beta = 4*pi/(8*pi + sigma_K*sigma_tau*tau0)  [Zeile oben ist dasselbe, symbolisch geprueft unten]")
b_s = 4 * sp.pi / (8 * sp.pi + sK * sT * tau0)
tau_ex = -2 * sp.atan(3 / sp.sqrt(2))
res_all = []
for sk in (1, -1):
    for st in (1, -1):
        b_ = sp.simplify(beta_gen.subs({sK: sk, sT: st}))
        b_c = sp.simplify(b_s.subs({sK: sk, sT: st}))
        v = sp.N(b_.subs(tau0, tau_ex), 18)
        res_all.append((sk, st, v, sp.simplify(b_ - b_c) == 0))
        P(f"  (sigma_K, sigma_tau) = ({sk:+d},{st:+d}):  s = {sk*st:+d};  beta = {v}   [Formel allgemein = 4pi/(8pi+s tau0): {sp.simplify(b_ - b_c) == 0}]")
check("beta haengt nur von s = sigma_K*sigma_tau  (4 Kombinationen: gleiches s -> gleiches beta, exakt)",
      all(r[3] for r in res_all) and sp.simplify(beta_gen.subs({sK: 1, sT: 1}) - beta_gen.subs({sK: -1, sT: -1})) == 0
      and sp.simplify(beta_gen.subs({sK: 1, sT: -1}) - beta_gen.subs({sK: -1, sT: 1})) == 0)
# l -> -l : Phase sigma_K*K*l -> -sigma_K ; Sprung in positiver Richtung der neuen Koordinate = Umkehrdurchgang -> -sigma_tau
subs_flip = {sK: -sK, sT: -sT}
lhs_minus_rhs = sK * 2 * L - 2 * sp.pi * n - sT * tau0
flipped = lhs_minus_rhs.subs({sK: -sK, sT: -sT, n: -n}, simultaneous=True)   # ganze Zahl n -> -n (Windungszaehlung folgt der Richtung)
sym1 = sp.simplify(flipped + lhs_minus_rhs) == 0
P("  l -> -l:  (sigma_K, sigma_tau) -> (-sigma_K, -sigma_tau).  (n -> -n mitgefuehrt)  Gleichungs-Differenz F = sigma_K K L - 2 pi n - sigma_tau tau0 geht in -F ueber:", sym1,
  "  =>  F = 0 und F in 2*pi*Z (mit n -> -n) bleiben dieselbe Bedingung (Familie erhalten)")
b1 = sp.simplify(beta_gen.subs(subs_flip, simultaneous=True) - beta_gen)
sym2 = (b1 == 0)
P("  beta(-sigma_K,-sigma_tau) - beta(sigma_K,sigma_tau) =", b1, " (exakt 0)")
Lsol = sp.simplify(sp.solve(sp.Eq(sK * 2 * L, 2 * sp.pi * 4 * sK + sT * tau0), L)[0]); Lsol_f = sp.simplify(Lsol.subs(subs_flip, simultaneous=True))
P("  Schliesslaenge L = 2 pi/beta:  L(sigma_K,sigma_tau) =", Lsol, ";  nach l -> -l:", Lsol_f, "  (L bleibt gleich:", sp.simplify(Lsol - Lsol_f) == 0, ")")
check("l -> -l erhaelt Gleichung, beta und Schliesslaenge (symbolisch exakt)", sym1 and sym2 and sp.simplify(Lsol - Lsol_f) == 0)
P("  Ergebnis Teil a: beta = 4*pi/(8*pi + s*tau0) mit s = sigma_K*sigma_tau; s = +1 -> beta+ = 0.549417509080936, s = -1 -> beta- = 0.458738627850603")
check("s=+1 -> beta+ (Vorgabe V0), s=-1 -> beta- (Vorgabe V0)",
      abs(mp.mpf(str(sp.N(beta_s.subs({sK: 1, sT: 1}).subs(tau0, tau_ex), 30))) - bp) < 1e-25 and abs(mp.mpf(str(sp.N(b_s.subs({sK: 1, sT: -1}).subs(tau0, tau_ex), 30))) - bm) < 1e-25)

# ============================================================ Teil b : numerische Bausteine
P("\n" + HDR + "\nTeil b  Bausteine (numerisch / exakt)\n" + HDR)
# b1: Kraeuselsinn sigma_K aus Ad_d(theta) auf (C, J_B) und aus dem Kern-Generator
def kern_gen_sign(Qk):                                    # Referenz Q0 = -L8/2 | Kern
    Q0 = -0.5 * kb(L8)
    return int(np.sign(Qk[1, 0] / Q0[1, 0]))
def ad_sense(Qfull_kern, th=0.7):                         # Ad_d(th) C = cos C + s sin J_B (s = +-1 gemessen), d = exp(th Q)
    d = expm(th * Qfull_kern); Cb, Jb = kb(C16), kb(JB)
    ad = d @ Cb @ INV(d); x = np.array([np.sum(ad * Cb), np.sum(ad * Jb)]) / np.array([np.sum(Cb * Cb), np.sum(Jb * Jb)])
    return x[1] / math.sin(th), x[0] / math.cos(th)
s_ref, c_ref = ad_sense(-0.5 * kb(L8))
P(f"  Referenz: Ad_d(theta) C = {c_ref:+.3f} cos(theta) C {s_ref:+.3f} sin(theta) J_B  (d = exp(-theta L8/2), Kern)")
# Ladungen von G relativ zur komplexen Struktur I
def charges(Gm, I):
    out = []
    for v in (Eb[0], Eb[1]):                              # Kern (e0), Richtung (e1)
        Iv = I @ v; Gv = Gm @ v; a = (Iv @ Gv) / (Iv @ Iv); res = np.abs(Gv - a * Iv).max(); out.append((a, res))
    return out
def hand_str(ch):
    (a, ra), (b, rb) = ch
    if max(ra, rb) > 1e-12: return "G v != alpha*I v (nicht eigen)"
    return f"q_Kern={a:+.3f}, q_Richtung={b:+.3f}"
ch0 = charges(G, R8)
P("  Ladungen von G relativ zu I = R8 (S6, sign(c)=+):", hand_str(ch0), "  [G = alpha*I, alpha<0 <=> 'G = -I*P, P>0' (positive Frequenz, Setzung S6)]")
ch0L = charges(G, L8)
P("  Ladungen von G relativ zu I = L8:", hand_str(ch0L), "  (gemischte Vorzeichen: S6-Spektralbedingung verletzt, vgl. H466 Zeile 65)")
def rel(G1, G0):
    if np.abs(G1 - G0).max() < 1e-12: return "G' = +G"
    if np.abs(G1 + G0).max() < 1e-12: return "G' = -G"
    return "G' != +-G"
def conj_rel(X, M0, M1=None):
    A = X @ M0 @ INV(X)
    if np.abs(A - M0).max() < 1e-12: return "+"
    if np.abs(A + M0).max() < 1e-12: return "-"
    return "?"
def ident(A):
    for nm_, M in (("+L8", L8), ("-L8", -L8), ("+R8", R8), ("-R8", -R8), ("+G", G), ("-G", -G), ("+G'", Gswap0), ("-G'", -Gswap0)):
        if np.abs(A - M).max() < 1e-12: return nm_
    return "?"
Gswap0 = -0.5 * R8 - L8
P("  Operator-Beziehungen (voll, 16x16; G' = -1/2 R8 - L8):")
for nm, X in (("C", C16), ("J_B", JB), ("K (Konjugation xbar)", KC)):
    P(f"    {nm:22s} X L8 X^-1 = {ident(X @ L8 @ INV(X))}, X R8 X^-1 = {ident(X @ R8 @ INV(X))},  X G X^-1 = {ident(X @ G @ INV(X))}"
      f"   [Kern: X L8 X^-1|Kern = {'+L8' if np.abs(kb(X)@kb(L8)@INV(kb(X))-kb(L8)).max()<1e-12 else ('-L8' if np.abs(kb(X)@kb(L8)@INV(kb(X))+kb(L8)).max()<1e-12 else '?')}]")
P(f"    K L8 K + R8: {np.abs(KC@L8@KC + R8).max():.1e};  K R8 K + L8: {np.abs(KC@R8@KC + L8).max():.1e};  K G K + G': {np.abs(KC@G@KC + Gswap0).max():.1e}  (also K G K = -G'); det(C) = {np.linalg.det(C16):+.0f}, det(J_B) = {np.linalg.det(JB):+.0f}, det(K) = {np.linalg.det(KC):+.0f}")

# Operationen: (Name, Qkern', G', I)
Qk0 = -0.5 * kb(L8)
Gswap = -0.5 * R8 - L8                                    # Tausch L(e8) <-> R(e8) in G
Qk_swap = -0.5 * kb(R8)
OPS = [
    ("1 l -> -l",              None,                       G,     R8, "Koordinate l umgekehrt; Algebra-Objekte fest"),
    ("2 Konjugation mit C",    C16 @ Qk0 @ C16 if False else kb(C16) @ Qk0 @ kb(C16), C16 @ G @ INV(C16),  R8, ""),
    ("3 Konjugation mit J_B",  kb(JB) @ Qk0 @ INV(kb(JB)), JB @ G @ INV(JB), R8, ""),
    ("4 Tausch L(e8)<->R(e8)", Qk_swap,                    Gswap, R8, ""),
    ("5 Spiegelung Ring-S^3",  None,                       G,     R8, "Ring-Geometrie gespiegelt; Algebra nicht beruehrt"),
    ("6 G -> -G",              -Qk0,                       -G,    R8, ""),
    ("7 (c,delta)->(-c,-delta)", None,                     -G,   -R8, "Flussgenerator c*G -> -c*G (G selbst fest); I = sign(c)*R8 -> -R8 folgt"),
]
P("\n  Algebra-Teil je Operation (G' und Ladungen bei festem I = R8 bzw. folgendem I' = sign(c')R8):")
P(f"  {'Operation':26s}{'sigma_K (Kern-Generator)':26s}{'Ad_d: s_meas':14s}{'G\' gegen G':14s}{'Ladungen von G\' rel. I\'':44s}{'S6 (alle q<0 rel. I\')':24s}")
ALG = {}
for nm, Qk, Gp, Ip, note in OPS:
    if Qk is None:
        sK_ = {"1 l -> -l": -1, "5 Spiegelung Ring-S^3": None, "7 (c,delta)->(-c,-delta)": -1}[nm]
        sm = "n.d." if sK_ is None else f"{-s_ref if sK_ < 0 else s_ref:+.0f}"
        ks = "n.d. im Bestand" if sK_ is None else f"{sK_:+d}  (Koordinate/Fluss gedreht)"
    else:
        sK_ = kern_gen_sign(Qk); sm = f"{ad_sense(Qk)[0]:+.0f}"; ks = f"{sK_:+d}"
    ch = charges(Gp, Ip)
    s6 = all(c[0] < -1e-12 for c in ch) and max(c[1] for c in ch) < 1e-12
    ALG[nm] = dict(sK=sK_, G=rel(Gp, G), ch=ch, s6=s6)
    if nm in ("2 Konjugation mit C", "3 Konjugation mit J_B", "4 Tausch L(e8)<->R(e8)"):
        Xi = {"2 Konjugation mit C": C16, "3 Konjugation mit J_B": JB}.get(nm)
        Ic = (Xi @ R8 @ INV(Xi)) if Xi is not None else L8
        chc = charges(Gp, Ic); ALG[nm]["s6c"] = all(c[0] < -1e-12 for c in chc) and max(c[1] for c in chc) < 1e-12
        P(f"      -> (gehoert zur NAECHSTEN Zeile: {nm}) mit mitgefuehrtem I' = X R8 X^-1 ({ident(Ic)}): {hand_str(chc)}, S6 {'erfuellt' if ALG[nm]['s6c'] else 'verletzt'}")
    P(f"  {nm:26s}{ks:26s}{sm:14s}{rel(Gp, G):14s}{hand_str(ch):44s}{'erfuellt' if s6 else 'verletzt'}")
P("  (Operation 1: Algebra-Objekte unveraendert, nur die Linienkoordinate l;  Operation 5: nicht auf die Algebra wirkend;  Operation 7: G fest, I = sign(c)*R8 folgt (S6-Definition).)")
P("  Zusatz: Wenn l proportional zur Flusszeit t von c*G (H546c-Lesart t = K*l/3) gesetzt wird, ist l -> -l = Zeitumkehr S(t) -> S(-t); dann ist S6 (positive Frequenz bei festem G, I) nicht erhalten.")

# b2: Ring-Geometrie: psi_A, psi_B, tau0 (exakt aus dem Bestands-Code) und gespiegelt
P("\n" + HDR + "\nTeil b  Ring-Geometrie (Konstruktion aus ring_klebungen_3d_bild.py: a, e1, e2, Lichtlinie lat = 45 deg t^3, lon = 90 deg t)\n" + HDR)
cc = 1 / np.sqrt(2); a = np.array([0, cc, cc]); e1 = np.array([1.0, 0, 0]); e2 = np.cross(a, e1)
P("  a =", a, " e1 =", e1, " e2 = a x e1 =", e2)
mp.mp.dps = 50
def psi_limit(t, mirror=False):
    t = mp.mpf(t); lat = mp.radians(45) * t**3; lon = mp.radians(90) * t
    kp = [mp.cos(lat) * mp.cos(lon), mp.cos(lat) * mp.sin(lon), mp.sin(lat)]
    ap = [0, mp.mpf(1) / mp.sqrt(2), mp.mpf(1) / mp.sqrt(2)]; e1p = [1, 0, 0]; e2p = [0, mp.mpf(1) / mp.sqrt(2), -mp.mpf(1) / mp.sqrt(2)]
    dot = lambda u, v: sum(x * y for x, y in zip(u, v))
    if mirror:                                            # ambiente Spiegelung e2 -> -e2
        d2 = dot(kp, e2p); kp = [kp[i] - 2 * d2 * e2p[i] for i in range(3)]
    return mp.atan2(dot(kp, e2p), dot(kp, e1p))
eps = mp.mpf("1e-18")
psiA, psiB = psi_limit(-1 + eps), psi_limit(1 - eps)
psiAm, psiBm = psi_limit(-1 + eps, True), psi_limit(1 - eps, True)
ex = -mp.atan(3 / mp.sqrt(2))
P(f"  psi_A = {mp.nstr(mp.degrees(psiA),15)} deg, psi_B = {mp.nstr(mp.degrees(psiB),15)} deg;  exakt -arctan(3/sqrt2) = {mp.nstr(mp.degrees(ex),15)} deg")
tau0n = psiA - psiB
P(f"  tau0 = psi_A - psi_B = {mp.nstr(mp.degrees(tau0n),15)} deg = {mp.nstr(tau0n,20)} rad;  -2 arctan(3/sqrt2) = {mp.nstr(-2*mp.atan(3/mp.sqrt(2)),20)}")
check("psi_A, psi_B, tau0 aus der Bestands-Geometrie (Limes t -> -+1) = -+arctan(3/sqrt2), -2 arctan(3/sqrt2)", abs(psiA - ex) < 1e-12 and abs(psiB + ex) < 1e-12 and abs(tau0n + 2 * mp.atan(3 / mp.sqrt(2))) < 1e-12,
      f"(Diff {mp.nstr(abs(tau0n + 2*mp.atan(3/mp.sqrt(2))),3)})")
P("  Gespiegelte Konstruktion (ambiente Spiegelung e2 -> -e2, Ebene (a, e1) fest; Lichtlinie (1,1) -> (1,-1)):")
P(f"    psi_A' = {mp.nstr(mp.degrees(psiAm),15)} deg, psi_B' = {mp.nstr(mp.degrees(psiBm),15)} deg;  tau0' = psi_A' - psi_B' = {mp.nstr(mp.degrees(psiAm-psiBm),15)} deg = {mp.nstr(psiAm-psiBm,20)} rad")
check("tau0' = -tau0 (Vorzeichenwechsel der Naht-Klebung unter Spiegelung)", abs((psiAm - psiBm) + tau0n) < 1e-12 and abs(psiAm - psiBm) > 1)
P("    l -> -l (A und B vertauscht, Durchgang in umgekehrter Richtung): Sprung in positiver Richtung psi_B - psi_A =", mp.nstr(mp.degrees(psiB - psiA), 12), "deg = -tau0")
check("l -> -l: Sprung in positiver Richtung = -tau0 (sigma_tau -> -sigma_tau)", abs((psiB - psiA) + tau0n) < 1e-12)

# Gauss-Verschlingung (Funktionen wie k579)
def gauss_link(X, Y):
    X2 = np.roll(X, -1, 0); Y2 = np.roll(Y, -1, 0)
    mx = (X + X2) / 2; my = (Y + Y2) / 2; dx = X2 - X; dy = Y2 - Y
    tot = 0.0
    for i in range(0, len(mx), 400):
        r = mx[i:i + 400, None, :] - my[None, :, :]
        cr = np.cross(dx[i:i + 400, None, :], dy[None, :, :])
        tot += np.sum(np.einsum("ijk,ijk->ij", cr, r) / np.linalg.norm(r, axis=2)**3)
    return tot / (4 * np.pi)
u = np.linspace(0, 2 * np.pi, 1200, endpoint=False)
def torus_kurve(p, q, d): return np.stack([(2 + np.cos(q * u + d)) * np.cos(p * u), (2 + np.cos(q * u + d)) * np.sin(p * u), np.sin(q * u + d)], -1)
lk11 = gauss_link(torus_kurve(1, 1, 0), torus_kurve(1, 1, np.pi)); lk1m = gauss_link(torus_kurve(1, -1, 0), torus_kurve(1, -1, np.pi))
P(f"  Kontrolle Gauss-Integral Standardtorus: lk((1,1),(1,1)') = {lk11:+.4f}, lk((1,-1),(1,-1)') = {lk1m:+.4f}")
P("  (Hinweis: k579_out.txt Zeilen 10-11 zeigt dieselben Vorzeichen -1/+1, obwohl dort 'erwartet p*q = 1/-1' steht: Orientierungskonvention des Gauss-Integrals; hier gilt lk((1,1)) = -lk((1,-1)), |lk| = 1.)")
check("Gauss-Kontrolle reproduziert k579_out.txt Z.10-11: lk(1,1) = -1, lk(1,-1) = +1 (|lk| = 1, entgegengesetzt)", abs(lk11 + 1) < 0.01 and abs(lk1m - 1) < 0.01)
# Ring mit Klebung (k579-Code); Spiegelung = ambiente Reflexion, und alternativ psi -> -psi, tau -> -tau (Gleichheit der Punktmengen)
K_, gam, rn = 4.0, 0.30, 0.17
rho = 2 * K_ / (2 * np.pi - gam); phiB = K_ / rho
psiA_ex = -np.degrees(np.arctan(3 / np.sqrt(2)))
def punkt(phi, r, psi):
    N = np.sin(phi)[..., None] * a + np.cos(phi)[..., None] * e1
    Cc = (rho * np.sin(phi))[..., None] * a + (rho * np.cos(phi) - rho)[..., None] * e1
    return Cc + r[..., None] * (np.cos(psi)[..., None] * N + np.sin(psi)[..., None] * e2)
t = np.linspace(-1, 1, 1601)
lat = np.radians(45) * t**3; lon = np.radians(90) * t
kp = np.stack([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)], -1)
ks = kp @ a
def ringlinie(tau_deg, delta=0.0, mirror=False):
    sg = -1.0 if mirror else 1.0
    kpsi = np.unwrap(np.arctan2(sg * (kp @ e2), kp @ e1))
    pA, pB = sg * np.radians(psiA_ex), -sg * np.radians(psiA_ex)
    tau = np.radians(sg * tau_deg)
    s = ks; phi = K_ * s / rho
    psi = np.where(np.abs(s) < 1, kpsi, 0) + tau * (s + 1) / 2
    psi[0] = pA; psi[-1] = pB + tau
    r = np.sqrt(np.clip(1 - s**2, 0, None) + rn**2)
    P1 = punkt(phi, r, psi + sg * delta)
    fh = np.linspace(phiB, 2 * np.pi - phiB, 400)[1:]
    psi_h = pB + tau
    P2 = punkt(fh, np.full_like(fh, rn), np.full_like(fh, psi_h + sg * delta))
    w = np.round((psi_h - pA) / (2 * np.pi)); rest = psi_h - (pA + 2 * np.pi * w)
    nb = max(2, int(abs(np.degrees(rest)) * 2))
    bo = np.linspace(psi_h, pA + 2 * np.pi * w, nb)[1:-1]
    P3 = punkt(np.full_like(bo, 2 * np.pi - phiB), np.full_like(bo, rn), bo + sg * delta)
    return np.concatenate([P1, P2, P3]), int(sg * w), np.degrees(rest)
tau_glatt = 2 * psiA_ex                                    # tau0 in Grad (-129.52)
P("  Ring mit Klebung (k579-Aufbau), glatt geschlossene Faelle; Spiegelbild (psi -> -psi, tau -> -tau) gegen ambiente Spiegelung der Punkte:")
for tau in (tau_glatt + 360, tau_glatt - 360):
    L0, w0, r0 = ringlinie(tau); L1, *_ = ringlinie(tau, np.pi / 2)
    M0, wm, rm = ringlinie(tau, mirror=True); M1, *_ = ringlinie(tau, np.pi / 2, mirror=True)
    refl = lambda X: X - 2 * (X @ e2)[:, None] * e2[None, :]
    dmax = np.abs(refl(L0) - M0).max()
    P(f"    tau = {tau:+9.3f} deg: Windung w = {w0:+d}, Knick {abs(r0):.3f} deg, lk(Original) = {gauss_link(L0, L1):+.4f};  gespiegelt: w' = {wm:+d}, lk = {gauss_link(M0, M1):+.4f};  max|Spiegel(Punkte) - gespiegelte Konstruktion| = {dmax:.1e}")
ring_lk = {}
for tau in (tau_glatt + 360,):
    L0, w0, r0 = ringlinie(tau); L1, *_ = ringlinie(tau, np.pi / 2); M0, wm, rm = ringlinie(tau, mirror=True); M1, *_ = ringlinie(tau, np.pi / 2, mirror=True)
    ring_lk = dict(orig=gauss_link(L0, L1), mir=gauss_link(M0, M1))
check("Ring: Spiegelung kehrt das Vorzeichen der Verschlingung um (|lk| = 1, lk' = -lk)", abs(ring_lk["orig"] + ring_lk["mir"]) < 0.02 and abs(abs(ring_lk["orig"]) - 1) < 0.02)

# b3: Hopf-Haende auf S^3 in H (Links- gegen Rechtsmultiplikation mit imaginaerer Einheit)
P("\n" + HDR + "\nTeil b  Hand der Hopf-Faserung auf S^3 in H: Bahnen von exp(t L(i)), exp(t R(i)), exp(t G) (e = i), Gauss-Verschlingung nach stereographischer Projektion\n" + HDR)
def qm(p, q):
    a1, b1, c1, d1 = p.T; a2, b2, c2, d2 = q.T
    return np.stack([a1*a2 - b1*b2 - c1*c2 - d1*d2, a1*b2 + b1*a2 + c1*d2 - d1*c2, a1*c2 - b1*d2 + c1*a2 + d1*b2, a1*d2 + b1*c2 - c1*b2 + d1*a2], -1)
def qu(th):                                                # exp(i*th)
    return np.stack([np.cos(th), np.sin(th), 0 * th, 0 * th], -1)
def proj(Q): return Q[:, :3] / (1 - Q[:, 3:4])
q0 = np.array([0.55, 0.30, 0.50, 0.35]); q0 /= np.linalg.norm(q0)
q1 = np.array([0.20, -0.60, 0.45, -0.30]); q1 /= np.linalg.norm(q1)
N = 1400
def fibre(kind, q, N=N):
    if kind == "L": th = np.linspace(0, 2 * np.pi, N, endpoint=False); return qm(qu(th), np.tile(q, (N, 1)))
    if kind == "R": th = np.linspace(0, 2 * np.pi, N, endpoint=False); return qm(np.tile(q, (N, 1)), qu(th))
    if kind == "G":                                        # exp(tG) q = e^{-it/2} q e^{-it},  G = -1/2 L(i) - R(i), Periode 4 pi
        th = np.linspace(0, 4 * np.pi, N, endpoint=False); return qm(qm(qu(-th / 2), np.tile(q, (N, 1))), qu(-th))
LK = {}
for kind in ("L", "R", "G"):
    A, B = fibre(kind, q0), fibre(kind, q1)
    mx3 = max(A[:, 3].max(), B[:, 3].max())
    LK[kind] = gauss_link(proj(A), proj(B)); P(f"  {kind}: max x3 der Bahnen {mx3:.3f} (< 1: Pol nicht getroffen); lk(zwei Bahnen, orientiert in Flussrichtung t) = {LK[kind]:+.4f}")
# Kontrolle: Umkehr der Flussrichtung beider Bahnen aendert lk nicht; Umkehr nur einer kehrt um
A, B = fibre("L", q0), fibre("L", q1)
P(f"  Kontrolle: beide Bahnen umgekehrt: lk(L) = {gauss_link(proj(A[::-1]), proj(B[::-1])):+.4f};  nur eine umgekehrt: {gauss_link(proj(A[::-1]), proj(B)):+.4f}")
lkrev = gauss_link(proj(A[::-1]), proj(B[::-1]))
check("Hopf-Haende: lk(L(i)-Bahnen) = -lk(R(i)-Bahnen), |lk| = 1; lk(G-Bahnen) = Betrag 3 (H466 Zeile 65: +3,0003)",
      abs(LK["L"] + LK["R"]) < 0.02 and abs(abs(LK["L"]) - 1) < 0.02 and abs(abs(LK["G"]) - 3) < 0.05 and abs(lkrev - LK["L"]) < 1e-9)
P("  (Absolutvorzeichen haengt an der Orientierungskonvention von R^4 -> R^3; der Zusammenhang L gegen R gegenlaeufig ist konventionsfrei. lk(G) zeigt, mit welchem Vorzeichen G im Verhaeltnis zu L bzw. R steht.)")
LKsame_G_L = np.sign(LK["G"]) == np.sign(LK["R"]); P(f"  Vorzeichen lk(G) gleich lk(R): {LKsame_G_L};  gleich lk(L): {np.sign(LK['G']) == np.sign(LK['L'])}")
# Fluss exp(-t G) (G -> -G): beide Bahnen in Gegenrichtung -> lk unveraendert; Flussrichtung -t
Am, Bm = fibre("G", q0)[::-1], fibre("G", q1)[::-1]
P(f"  G -> -G (Bahnen in Gegenrichtung): lk = {gauss_link(proj(Am), proj(Bm)):+.4f} (unveraendert; die Hand der Faserung steckt im Verhaeltnis L/R-Gewicht, nicht im Vorzeichen des Flusses)")

# ============================================================ Teil b: Tabelle
P("\n" + HDR + "\nTeil b  TABELLE der sieben Operationen\n" + HDR)
def yn(b): return "ja" if b else "nein"
rows = []
# Spalten: Operation | sigma_K | sigma_tau | Hand G | Hand Hopf | s wechselt? (sigma_tau fest / gekoppelt) | G fest, S6 | Bestand
rows.append(("1 l -> -l", "-1 (Phase K*l kehrt um)", "-1 (Sprung in pos. Richtung = -tau0, gerechnet)", "G' = +G; q gleich",
             f"lk gleich (Bahnen beidseitig umgekehrt: {lkrev:+.2f})", "nein (beide kehren um: s = sK*sT fest)", "G fest: ja; S6 ja (falls l nur Linienkoordinate; nein, falls l ~ Flusszeit)",
             "Umbenennung/Koordinate; Hopf-Hand unveraendert"))
a2 = ALG["2 Konjugation mit C"]; a3 = ALG["3 Konjugation mit J_B"]; a4 = ALG["4 Tausch L(e8)<->R(e8)"]; a6 = ALG["6 G -> -G"]; a7 = ALG["7 (c,delta)->(-c,-delta)"]
rows.append(("2 Konj. mit C", f"{a2['sK']:+d} (C d(th) C = d(-th))", "nicht definiert im Bestand", f"{a2['G']}; {hand_str(a2['ch'])} rel. I=R8", "lk der Bahnen von +-L8 unveraendert (Familie auf sich, Richtung umgekehrt)",
             "sigma_tau fest: JA; gekoppelt: nein", f"G fest: {a2['G']}; S6 bei festem I=R8: {'ja' if a2['s6'] else 'nein'}; bei mitgefuehrtem I\' = C R8 C: {'ja' if a2['s6c'] else 'nein'}", "Symmetrie der Feldregel (Zeitumkehr, wiki/Forschungsstand.md:1386 'C*G*C = -G'), als Operation auf die Ring-Geometrie nicht definiert"))
rows.append(("3 Konj. mit J_B", f"{a3['sK']:+d} (J_B d(th) J_B^-1 = d(-th))", "nicht definiert im Bestand", f"{a3['G']}; {hand_str(a3['ch'])} rel. I=R8", "wie 2",
             "sigma_tau fest: JA; gekoppelt: nein", f"G fest: {a3['G']}; S6 bei festem I=R8: {'ja' if a3['s6'] else 'nein'}; bei mitgefuehrtem I\' = J_B R8 J_B^-1: {'ja' if a3['s6c'] else 'nein'}", "Symmetrie der Feldregel mit Zeitumkehr (wiki/Forschungsstand.md:731 'J_B G J_B^-1 = -G auf ganz S')"))
rows.append(("4 Tausch L(e8)<->R(e8)", f"{a4['sK']:+d} auf dem Kern (L8|Kern = R8|Kern)", "nicht definiert im Bestand", f"{a4['G']}; {hand_str(a4['ch'])} rel. I=R8", f"lk wechselt (lk(L) = {LK['L']:+.2f}, lk(R) = {LK['R']:+.2f})",
             "nein auf dem Kern (sK fest); Hopf-Hand wechselt", f"G fest: {a4['G']}; S6 bei festem I=R8: {'ja' if a4['s6'] else 'nein (gemischte Ladungen)'}; bei mitgefuehrtem I\' = L8: {'ja' if a4['s6c'] else 'nein'}", "Tausch ist im Bestand nur ueber K (xbar: K L8 K = -R8) belegt, nicht als Umbenennung L<->R; naiver Tausch = andere Hand von G (H363, H466)"))
rows.append(("5 Spiegelung Ring-S^3 (1,1)->(1,-1)", "nicht definiert im Bestand (an Geometrie nicht gebunden; Bestand koppelt gleichsinnig unter k777-Annahme)", "-1 (tau0' = -tau0, gerechnet)", "nicht definiert im Bestand",
             f"lk wechselt (Ring: {ring_lk['orig']:+.2f} -> {ring_lk['mir']:+.2f})", "sigma_K fest: JA; sigma_K mitlaufend (k777): nein", "G nicht beruehrt; S6 nicht beruehrt", "nicht als Symmetrie des Bestands belegt (H352: 'Vorzeichen haengt an der Orientierung der Einbettung')"))
rows.append(("6 G -> -G", f"{a6['sK']:+d}", "nicht beruehrt (nicht definiert im Bestand als Abbildung auf die Geometrie)", f"{a6['G']}; {hand_str(a6['ch'])} rel. I=R8", "lk der Bahnen unveraendert (Familie L/R-Gewicht fest)",
             "sigma_tau fest: JA; gekoppelt: nein", f"G fest: nein (G' = -G); S6 {'ja' if a6['s6'] else 'nein (bei festem I=R8: q > 0)'}", "H546c: gleichwertig zu l -> -l fuer d(th); als Symmetrie nur zusammen mit I -> -I (Operation 7)"))
rows.append(("7 (c,delta)->(-c,-delta)", f"{a7['sK']:+d} (Fluss von c*G kehrt um)", "nicht definiert im Bestand", f"G selbst fest; Flussgenerator -G rel. I' = -R8: {hand_str(a7['ch'])}", "lk unveraendert",
             "sigma_tau fest: JA; gekoppelt: nein", f"G fest: ja (nur Flussgenerator c*G -> -c*G); S6 {'ja' if a7['s6'] else 'nein'} (i = sign(c)R(e8) folgt)", "exakte Symmetrie laut Bestand (Seed_Liste.md:40, H419, H426)"))
for r in rows:
    P(f"\n  [{r[0]}]")
    for lab, v in zip(("sigma_K", "sigma_tau", "Hand von G", "Hand Hopf-Faserung", "s wechselt?", "G fest / S6", "Bestand"), r[1:]):
        P(f"      {lab:20s}: {v}")
P("\n  Kompakt (Spalte 'wechselt s?' in den zwei Lesarten der Zuordnung):")
P(f"  {'Operation':36s}{'sK':>6s}{'st':>14s}{'s (st fest)':>14s}{'s (st gekoppelt)':>20s}")
P(f"  {'1 l -> -l':36s}{'-1':>6s}{'-1':>14s}{'nein':>14s}{'nein':>20s}")
for nm, key in (("2 Konj. mit C", "2 Konjugation mit C"), ("3 Konj. mit J_B", "3 Konjugation mit J_B"), ("4 Tausch L<->R", "4 Tausch L(e8)<->R(e8)"), ("6 G -> -G", "6 G -> -G"), ("7 (c,delta)->(-c,-delta)", "7 (c,delta)->(-c,-delta)")):
    sk = ALG[key]["sK"]; flips = (sk == -1)
    P(f"  {nm:36s}{sk:>+6d}{'n.d.':>14s}{yn(flips):>14s}{'nein':>20s}")
P(f"  {'5 Spiegelung Ring-S^3':36s}{'n.d.':>6s}{'-1':>14s}{'ja (sK fest)':>14s}{'nein (sK folgt)':>20s}")
P("  Lesart: s = sigma_K*sigma_tau wechselt genau dann, wenn nur EIN Faktor kehrt. Welche Operation welchen Faktor trifft, haengt an der Zuordnung Algebra <-> Ring-Geometrie (Teil c).")
P("  Einzige Operationen der Liste, die G selbst fest lassen (G' = +G): 1 (nur Koordinate l), 5 (beruehrt die Algebra nicht) und 7 (G fest, Flussgenerator c*G und I = sign(c)R8 folgen); 1 laesst s fest, 5 laesst s nur bei mitlaufendem sigma_K fest, 7 kehrt sigma_K allein.")

# ============================================================ Teil c
P("\n" + HDR + "\nTeil c  Suche im Bestand: Hopf-Fasern der Ring-Konstruktion = Bahnen von exp(t L(e8)) bzw. Faserphase = Fluss von G ?  (Zitate wortgetreu aus den Dateien)\n" + HDR)
def cite(rel, ln, hi=None, pat=None, maxc=700):
    path = os.path.join(REPO, rel)
    try:
        lines = open(path, encoding="utf-8").read().split("\n")
    except Exception as ex:
        P(f"  {rel}:{ln}  (nicht lesbar: {ex})"); return
    hi = hi or ln
    for k in range(ln, hi + 1):
        s = lines[k - 1]
        if len(s) > maxc:
            i = s.find(pat) if pat and pat in s else 0
            st = max(0, i - 100); s = ("..." if st else "") + s[st:st + maxc] + "..."
        P(f"  {rel}:{k}:  {s.strip()}")
H = "notes/research/hilbert_shift_felder_2026_11_24"; OP1 = "notes/research/op1_topologie_pruefung_2026_12_09"; GE = "notes/research/gedankenexperiment_proben_2026_11_26"
P("\n  (A) Fundstellen, die in Richtung 'Fasern/Hopf <-> L(e), R(e), G' weisen:")
cite(f"{H}/gewicht_zwei_g_h363/Vorab_H363_Gewicht_Zwei_G.md", 10, 13)
cite(f"{H}/gewicht_zwei_g_h363/Ergebnis_H363_Gewicht_Zwei_G.md", 43)
cite(f"{H}/sphaere_spinleiter_h362/Ergebnis_H362_Sphaere_Spinleiter.md", 15, 17)
cite(f"{H}/sphaere_spinleiter_h362/Ergebnis_H362_Sphaere_Spinleiter.md", 65, 66)
cite(f"{H}/auswahlregel_diskret_h466/Ergebnis_H466.md", 65, pat="Hopf-Wert / Verschlingungszahl")
P("\n  (B) Fundstellen zur Vorab-Annahme 'Spiegelrichtung = Faserphase' (k777) und ihrer Zerlegung (k787):")
cite(f"{OP1}/k777_drehsinn_monodromie.py", 8, 11)
cite(f"{OP1}/k777_drehsinn_monodromie.py", 73, 81)
cite(f"{GE}/drehung_ring_h354/Vorab_H354_Drehung_um_den_Ring.md", 13)
cite(f"{OP1}/k787_letztes_bit.py", 40, 45)
cite(f"{OP1}/k787_letztes_bit.py", 63, 67)
cite(f"{OP1}/k787_letztes_bit.py", 209, 215)
cite(f"{OP1}/README.md", 373, pat="P1 Operator-Identität")
cite(f"{OP1}/README.md", 377)
P("\n  (C) Fundstellen, die GEGEN eine Gleichsetzung bzw. fuer 'Lesart / nicht belegt' sprechen:")
cite(f"{H}/gewicht_zwei_g_h363/Ergebnis_H363_Gewicht_Zwei_G.md", 43)
cite(f"{H}/sphaere_spinleiter_h362/Ergebnis_H362_Sphaere_Spinleiter.md", 75, 76)
cite(f"{GE}/hopf_ring_h352/Ergebnis_H352_Hopf_Ring.md", 6, 8)
cite(f"{GE}/hopf_ring_h352/Ergebnis_H352_Hopf_Ring.md", 22, 24, pat="Kontrolle an exakten")
cite(f"{GE}/hopf_ring_h352/Ergebnis_H352_Hopf_Ring.md", 56, 57)
cite(f"{OP1}/k791_faserphase_meridianrate.py", 15, 21)
cite(f"{OP1}/k780_hopf_band_r_p3.py", 12, 14)
P("\n  (D) Randbefunde zur Hand von G / Zeitrichtung (Symmetrie-Belege fuer Teil b):")
cite("wiki/Forschungsstand.md", 731, pat="J_B G J_B")
cite("wiki/Forschungsstand.md", 1386, pat="Nichts im Bestand legt die Richtung fest")
cite("notes/research/Seed_Liste.md", 40)
cite(f"{H}/auswahlregel_diskret_h466/Ergebnis_H466.md", 59, pat="D1 (σ_rel)")
P("\n  Grep-Ergebnis (Suchwoerter 'Hopf' zusammen mit 'L(e8)', 'L8', 'Linksmultiplikation', 'Faser' in notes/research und wiki):")
cmd = (f"cd {REPO} && grep -rIn -E 'L\\(e₈\\)|L\\(e_8\\)|\\bL8\\b|Linksmultiplikation|L_8' notes wiki --include=*.md 2>/dev/null | "
       f"grep -i -E 'hopf|faser' | grep -v wandkette_restannahmen | cut -c1-200")
g = subprocess.run(cmd, shell=True, capture_output=True, text=True).stdout.strip().split("\n")
for line in g:
    if line: P("   ", line)
P("  -> Zeilen mit Hopf + L(e8)/L8 + Faser gleichzeitig: siehe oben (H367-Vorab nennt Gamma_8 = L(e8) und H362 'Laplace-Moden der Hopf-Sphaere' nur als Aufzaehlung; H466 Zeile 65 'G-Bahnen in der gewichteten Hopf-Faserung', I = +-R(e8)).")
P("  Befund zur Fragestellung: Eine Aussage 'Hopf-Fasern der Ring-Konstruktion = Bahnen von exp(t L(e8))' bzw. 'Faserphase der Ring-Konstruktion = Fluss von G' wurde NICHT gefunden. Gefunden wurden (i) eine Aussage zur Hopf-Faserung auf der Wandalgebra-Sphaere (H363: L(e), R(e) einzeln Hopf-Faserungen, Fluss von G nicht; H466: 'gewichtete Hopf-Faserung' fuer G-Bahnen), (ii) die Ring-Hopf-Zuordnung (H352: (1,1)-Kurven, Hopf-stabil 'bis auf Isotopie', 'nur lokale topologische Ordnung', k791: Ringkern = Faser ueber unendlich, h = z1/z2), (iii) die Vorab-Annahme k777 'Spiegelrichtung = Faserphase', die in k787 P1 zu einer Operator-Identitaet (Ad_d) und einem 'Sinn = Bit' zerlegt wird; die beiden S^3 (Wandalgebra bzw. Ring) werden in den gefundenen Stellen nicht gleichgesetzt.")

# ============================================================ Zusammenfassung
P("\n" + HDR + "\nKontrollen (Zusammenfassung)\n" + HDR)
for nm, ok in CHK: P(f"  [{'PASS' if ok else 'FAIL'}] {nm}")
P(f"  Gesamt: {sum(1 for _, o in CHK if o)} von {len(CHK)} PASS")
with open(os.path.join(HERE, "k819_out.txt"), "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(OUT) + "\n")
print("\n[OK] Ausgabe nach k819_out.txt")
