"""k683 (H453): Folgt die Re-Klasse j = 0 ohne Z5 aus H264 und dem Woerterbuch aus H430? Teile A-D gemaess Vorab_H453.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k683_klasse_j_h453.py > k683_out.txt
Importe (exec der Definitionen ohne deren Ausgaben, Muster k682/k660):
  k682 (../lesart_c1_begruenden_h452/): bis zur ersten print-Zeile des Hauptteils; daraus fields, Jcur, nprime, Kc, stF, exact, W_, field_params, cv_S, lage_of, classify_hit, rows_a, fmt_rows, z01, dadx, com, mul, G2, X.
     Wd, lagefun, sig_cfg wortgleich aus k682 Teil C (dort nicht im importierbaren Kopf).
  k660 (../versatz_woerterbuch_h430/): bis zum Kopf-Print; daraus autom, both, Imat, PSI, rot (k517), Aufbau von build/C6/analyse (hier fuer die Re-Strom-Kopien neu zusammengesetzt, gleiche Formeln).
Konventionen (wie H430/H447/H452):
  Re-Felder W_k = u(2 pi (pos_k + j)/3 - s_Re*delta, n_k), delta0 = pi/12 (m = 1), s_Re = +1 (S6 = +G), Richtungen tN = (e1,e2,e4), pos: Reihenfolge g: k, g^-1: -k.
  Re-Strom K_k = 1/2 [W_{k+1}, W_{k+2}] auf n'_k = n_{k+1} x n_{k+2} (H263/H264); Kopien-Phase (H325-Ablesung) bezueglich I wie k660.
  j_eff := Index j der Referenzkonfiguration bei m = 1 mit gleicher Strom-Signatur (k682 Teil C).
Neu in diesem Skript (benannte Setzungen, nicht aus dem Bestand):
  (N1) Generation g traegt die Phase 2 pi g/3 - s*delta und sitzt auf der Kopie sigma(g) = eps*g + t (t in Z3, eps = +-1); Versatz t und Orientierung eps sind die Zuordnung Generation -> Kopie.
       Aequivalent zu fields(.., order, j) mit j = -eps*t (eps = +1: Reihenfolge g, j = -t; eps = -1: Reihenfolge g^-1, j = +t). Die Gleichheit wird numerisch geprueft.
  (N2) Re-Analogon der H430-Regeln auf den Strom-Kopien: Spektrum von C'_X(x) = 1 + (1/sqrt2)(e^{Ix} X + inv) gleich den Kopien-Massen amp_k = 1 + sqrt2 cos(theta_k), Bahn K_k = tau^k K_0 (Orientierung),
       'Re-Generation auf der g-festen Richtung F' = Kopie c_F mit 1 + sqrt2 cos x = amp_{c_F}; S8-Vorzeichen in drei Varianten (R: Vorzeichen der Re-Ablesung der Kopie 0; Im: c>0 -> -1 wie H430; frei).
       Zweig '+' (x = theta_{c_F}) und Zweig '-' (x = -theta_{c_F}) getrennt.
"""
import contextlib, io, math, os, sys
from collections import Counter, defaultdict
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); base = os.path.join(HERE, "..")
P682 = os.path.join(base, "lesart_c1_begruenden_h452", "k682_c1_h452.py")
_s = open(P682).read(); _s = _s[:_s.index("print(HDR); print(\"H452 (k682)")]
ns = {"__name__": "k682pre", "__file__": P682}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(_s, "k682pre", "exec"), ns)
globals().update({k: v for k, v in ns.items() if not k.startswith("__")})
P660 = os.path.join(base, "versatz_woerterbuch_h430", "k660_klasse_woerterbuch_h430.py")
_s = open(P660).read(); _s = _s[:_s.index('print("=" * 110); print("H430 (k660)')]
n60 = {"__name__": "k660pre", "__file__": P660}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(_s, "k660pre", "exec"), n60)
n17 = n60["n17"]; Imat60 = n60["Imat"]; PSI = n60["PSI"]; both = n60["both"]; autom = n60["autom"]; u60 = n60["u"]; wrap60 = n60["wrap"]
R2 = math.sqrt(2.0)
np.set_printoptions(linewidth=220, suppress=True, precision=6, legacy="1.25")
PI = math.pi; HDR = "=" * 150
tN = N3                      # (e1,e2,e4), wie k682
assert all(np.allclose(tN[k][:8], n60["tN"][k][:8]) for k in range(3)), "Richtungstripel k660/k682 verschieden"

# ---- wortgleich aus k682 Teil C
def Wd(d0, x, trip, sRe, order, j): return fields(sRe * (d0 - x / 2.0), trip, order, j)
def lagefun(level, d0, sRe, order, j, trip):
    cvf = cv_F if level == "F" else cv_S
    def cvv(x): return cvf(Wd(d0, x, trip, sRe, order, j), trip)
    c0 = cvv(0.0)
    return lambda x: lage_of(cvv(x) - c0)[0]
def sig_cfg(d0, sRe, order, j, trip):
    W = Wd(d0, 0.03, trip, sRe, order, j); K = Kc(W)
    return (tuple(np.round(np.concatenate(W), 7)), tuple(np.round(np.concatenate(K), 7)))
D0 = PI / 12
# Referenz fuer j_eff: m = 1 (delta0 = pi/12), Strom-Signatur
def sk_of(sRe, order, j): return sig_cfg(D0, sRe, order, j, tN)[1]
REFSK = {(sRe, order): {sk_of(sRe, order, j): j for j in range(3)} for sRe in (+1, -1) for order in ("g", "g^-1")}
def j_eff_of(d0, sRe, order, j, trip=tN):
    return REFSK[(sRe, order)].get(sig_cfg(d0, sRe, order, j, trip)[1], None)
def fam_k(a):
    dz = wrap(a - z01(X)); ks = [k for k in range(-1, 2) if abs(wrap(dz - 120 * k)) < 2e-6]
    return dz, (ks[0] if ks else None)
def sb_txt(a): return fmt_rows(rows_a(a, +1))
def sb_short(a):
    rs = rows_a(a, +1)
    return "keiner" if not rs else "; ".join(f"{r[0]:+d} ({r[1]})" for r in rs)

print(HDR); print("H453 (k683)  Folgt die Re-Klasse j = 0 ohne Z5 aus H264 und H430?  Teile A-D gemaess Vorab_H453.md (ohne Urteil)"); print(HDR)
print(f"x = phi = {X:.10f} rad = {deg(X):.5f} Grad; Z01(phi) = {z01(X):.6f} Grad; Re-Feldphase delta0 = pi/12 (m = 1), Richtungen tN = (e1,e2,e4); j_eff = Index der Referenz (m = 1) mit gleicher Strom-Signatur.")
print("Benannte Setzungen (N1), (N2): siehe Kopf der Datei.")

# ============================================================================================ A
print("\n" + HDR + "\nA  H264 uebersetzt (t, Orientierung) in die Strom-Klasse j_eff  (K1)\n" + HDR)
def gen_fields(t, eps, sRe, trip, delta):
    """Generation g (Phase 2 pi g/3 - sRe*delta) sitzt auf Kopie sigma(g) = eps*g + t. Rueckgabe: Feldliste je KOPIE c = sigma(g)."""
    out = [None] * 3
    for g in range(3):
        c = (eps * g + t) % 3; out[c] = u(2 * PI * g / 3 - sRe * delta, trip[c])
    return out
def tj(t, eps): return ("g", (-t) % 3) if eps == +1 else ("g^-1", t % 3)
print("A1  (N1): Generation g mit Phase 2 pi g/3 - s*delta auf Kopie sigma(g) = eps*g + t.  Aequivalenz zu fields(.., order, j) mit j = -eps*t, Reihenfolge g (eps = +1) bzw. g^-1 (eps = -1) (alle Faelle, s_Re = +-1, 1344 (N)-Tripel):")
mx = 0.0
for sRe in (+1, -1):
    for eps in (+1, -1):
        for t in range(3):
            order, j = tj(t, eps)
            for trip in casesN:
                for d in (D0, 0.3):
                    A_ = gen_fields(t, eps, sRe, trip, d); B_ = fields(sRe * d, trip, order, j)
                    mx = max(mx, max(float(np.abs(A_[c] - B_[c]).max()) for c in range(3)))
print(f"    max |Generations-Felder - fields(delta, order, j)| ueber 2 s_Re x 6 (t, eps) x 1344 Tripel x 2 delta = {mx:.1e}")
print("A2  H264 an den Generationen: J_g = 1/2 [G_{g+1}, G_{g+2}] (g-Folge, G_g = Feld der Generation g auf Kopie sigma(g)); liegt J_g in der Kopie sigma(g) (= dritte Kopie von sigma(g+1), sigma(g+2))? Richtung +-n'_{sigma(g)}, Betrag, Rest ausserhalb:")
npr = nprime(tN)
def gen_list(t, eps, sRe, trip, delta):
    return [u(2 * PI * g / 3 - sRe * delta, trip[(eps * g + t) % 3]) for g in range(3)]
for eps in (+1, -1):
    for t in range(3):
        Gs = gen_list(t, eps, +1, tN, D0); row = []
        for g in range(3):
            J = 0.5 * com(Gs[(g + 1) % 3], Gs[(g + 2) % 3]); c = (eps * g + t) % 3
            thirdc = ({0, 1, 2} - {(eps * (g + 1) + t) % 3, (eps * (g + 2) + t) % 3}).pop()
            cc, ss = J[:8] @ npr[c][:8], J[8:] @ npr[c][:8]; rest = float(np.linalg.norm(J - np.concatenate([cc * npr[c][:8], ss * npr[c][:8]])))
            row.append(f"g={g}: Kopie {c} (dritte {thirdc}), Betrag {math.hypot(cc, ss):.4f}, Phase auf n'_{c} {wrap(deg(math.atan2(ss, cc))):+8.3f}, Rest {rest:.1e}")
        print(f"    eps = {eps:+d}, t = {t}: " + " | ".join(row))
print("    Lesart: die dritte Kopie ist fuer jede Permutation sigma die Kopie sigma(g) (H264 'unter k -> -k bleibt die dritte die dritte'); die Orientierung eps = -1 dreht das Vorzeichen des Kantenstroms (Kommutator antisymmetrisch).")
print("\nA3  Tabelle (t, Orientierung) -> (j, Reihenfolge) -> j_eff, Lage a(phi) (Ebene S), Abstand zu Z01, Familie, s_b.  (s_Re = +1: S6 = +G; zweiter Block s_Re = -1 nur zur Vollstaendigkeit)")
TABA = {}
for sRe in (+1, -1):
    print(f"  s_Re = {sRe:+d}:   t | eps | order j  | Strom-Phasen [Grad] (k = 0,1,2) bei delta0 | j_eff | a(phi)      | a - Z01   | Familie | da/dx   | Z01 exakt | s_b (Lage S)")
    for eps in (+1, -1):
        for t in range(3):
            order, j = tj(t, eps); W = Wd(D0, 0.0, tN, sRe, order, j); K = Kc(W)
            ph = [round(wrap(field_params(K[k], npr[k])[1]), 3) for k in range(3)]
            je = j_eff_of(D0, sRe, order, j); fS = lagefun("S", D0, sRe, order, j, tN); a = fS(X); dz, k_ = fam_k(a); hS = classify_hit(fS)[0]
            TABA[(sRe, t, eps)] = dict(order=order, j=j, je=je, a=a, dz=dz, k=k_, hit=hS, sb=sb_short(a), ph=ph)
            print(f"            {t} | {eps:+d}  | {order:4s} {j}  | {str(ph):28s} | {je}     | {a:+11.6f} | {dz:+9.4f} | {str(k_):7s} | {dadx(fS, X):+.4f} | {str(hS):9s} | {sb_short(a)}")
for sRe in (+1, -1):
    pairs = [(TABA[(sRe, t, e)]['order'], TABA[(sRe, t, e)]['je']) for e in (+1, -1) for t in range(3)]
    print(f"  Eindeutigkeit s_Re = {sRe:+d}: (t, eps) -> (Reihenfolge, j_eff) injektiv: {len(set(pairs)) == 6}; j_eff in {sorted(set(p[1] for p in pairs), key=str)}; kein None: {all(p[1] is not None for p in pairs)}")
print("  Strom-Signaturen der 6 (t, eps) paarweise verschieden (s_Re = +1): " + str(len({sk_of(+1, TABA[(+1, t, e)]['order'], TABA[(+1, t, e)]['j']) for e in (+1, -1) for t in range(3)}) == 6))
print("  Kontrolle Z01-Treffer (s_Re = +1): " + str([(t, e) for e in (+1, -1) for t in range(3) if TABA[(+1, t, e)]['hit']]) + "   (Erwartung H447/H452: nur (t = 0, eps = +1))")
print("  Aequivalenz S2 (andere m = 1 mod 4, g, s_Re = +1): j_eff aus der Strom-Signatur; erwartet j_eff = (j + (m-1)/4) mod 3:")
okS2 = True
for m in (1, 5, 9, 13, 17, 21):
    r = [j_eff_of(m * PI / 12, +1, "g", j) for j in range(3)]; okS2 &= all(r[j] == (j + (m - 1) // 4) % 3 for j in range(3))
    print(f"      m = {m:2d}: j = 0,1,2 -> j_eff {r}")
print(f"      Erwartung erfuellt fuer alle m: {okS2}")
print("  Lesart: bei delta0 = pi/12 ist t (mit eps) die gesamte Re-Klasse; j_eff = j (Reihenfolge g: j = -t; Reihenfolge g^-1: j = +t).")
print("  Nur t = 0, eps = +1 ist Z01 (Z5/H263: Kopie k <-> Generation k, gleiche Laufrichtung). Alle anderen Zuordnungen liegen auf Z01 + 120 k oder, bei eps = -1, auf der Spiegel-Lage (a - Z01 ~ +-117,7 / +2,3 / 122,3).")

# ============================================================================================ B
print("\n" + HDR + "\nB  H430-Regeln im Re-Sektor (Re-Strom-Kopien als 'Kopien', Operator aus g, Elektron-Analogon auf der g-festen Richtung F, S8)  (K2)\n" + HDR)
n8 = [x[:8] for x in tN]
g_op = both(autom((n8[0], n8[1], n8[2]), (n8[1], n8[2], n8[0])))
PSIB = n17["rot"](-2 * PI / 3)
def build_re(order, j, sRe=+1):
    W = W_(D0, tN, sRe, order, j); K = Kc(W); np_ = nprime(tN)
    B = np.array([x for n in np_ for x in (n, np.concatenate([np.zeros(8), n[:8]]))]).T
    F = (np_[0] + np_[1] + np_[2]) / math.sqrt(3.0)
    I6 = B.T @ Imat60 @ B
    th = [math.atan2(K[k] @ (Imat60 @ u60(0.0, np_[k])), K[k] @ u60(0.0, np_[k])) for k in range(3)]
    amp = np.array([1 + R2 * math.cos(x) for x in th])
    ops = {"g": g_op, "g^-1": g_op.T, "tau": PSI @ g_op, "tau^-1": (PSI @ g_op).T}
    return dict(K=K, np=np_, B=B, F=F, F6=B.T @ F, I6=I6, th=np.array(deg(th)) % 360.0, amp=amp, ops=ops, M={k: B.T @ v @ B for k, v in ops.items()},
                leak={k: float(np.abs(v @ B - B @ (B.T @ v @ B)).max()) for k, v in ops.items()})
def C6r(c, X, x):
    R = math.cos(x) * np.eye(6) + math.sin(x) * c["I6"]; A = R @ c["M"][X]
    return np.eye(6) + (A + A.T) / R2
def resid_r(c, X, x):
    w = np.sort(np.linalg.eigvalsh(C6r(c, X, x))); return float(np.abs(w - np.sort(np.repeat(c["amp"], 2))).max())
def sols_r(c, X, step=5.0, tol=1e-8): return [float(x) for x in np.arange(0, 360, step) if resid_r(c, X, rad(x)) < tol]
def rank_of(c, k):
    o = np.argsort(c["amp"] ** 2); return int(np.where(o == k)[0][0])        # 0 = leichteste (kleinstes amp^2), 2 = schwerste
RANKN = ["leichteste", "mittlere", "schwerste"]
def sgn_d(x): return 0 if abs(wrap(x)) < 1e-9 or abs(abs(wrap(x)) - 180) < 1e-9 else (1 if wrap(x) > 0 else -1)
def wrapd(a): return (a + 180.0) % 360.0 - 180.0
c00 = build_re("g", 0)
print(f"B0  Aufbau (Re, g, j = 0, s_Re = +1, delta0 = pi/12): Strom-Kopien K_k = u(theta_k, n'_k): Phasen [Grad] {np.round(c00['th'], 4)}, Betrag-Rest {max(float(np.linalg.norm(c00['K'][k] - u60(rad(c00['th'][k]), c00['np'][k]))) for k in range(3)):.1e}")
print(f"    amp_k = 1 + sqrt2 cos(theta_k) = {np.round(c00['amp'], 5)}; amp^2 = {np.round(c00['amp'] ** 2, 5)}; Rang (0 = leichteste) je Kopie k = 0,1,2: {[rank_of(c00, k) for k in range(3)]}")
print(f"    n'_k (Index der groessten Komponente mit Vorzeichen, e_i): {[(int(np.argmax(np.abs(v[:8]))), int(np.sign(v[int(np.argmax(np.abs(v[:8])))]))) for v in c00['np']]}   (Wolfram k683b: {(6, 1), (5, -1), (3, 1)}, gleich)")
print(f"    g n'_k = n'_(k+1): {all(np.allclose(g_op @ c00['np'][k], c00['np'][(k + 1) % 3]) for k in range(3))}; Spann (n'_k, I n'_k) invariant unter g, tau: Rest {c00['leak']['g']:.1e}, {c00['leak']['tau']:.1e}; g F' = F': {np.allclose(g_op @ c00['F'], c00['F'])}")
print("B1  Bahn (Orientierung, H430 T3): K_k = X^k K_0 fuer X = tau (k -> +k) bzw. mit k -> -k fuer tau^-1; je Konfiguration (order, j), s_Re = +1:")
for order in ("g", "g^-1"):
    for j in range(3):
        c = build_re(order, j); Kn = c["K"]
        o_t = max(float(np.abs(np.linalg.matrix_power(c["ops"]["tau"], k) @ Kn[0] - Kn[k]).max()) for k in range(3))
        o_ti = max(float(np.abs(np.linalg.matrix_power(c["ops"]["tau^-1"], k) @ Kn[0] - Kn[(-k) % 3]).max()) for k in range(3))
        o_g = max(float(np.abs(np.linalg.matrix_power(c["ops"]["g"], k) @ Kn[0] - Kn[k]).max()) for k in range(3))
        print(f"    {order:4s} j = {j}: Orbit-Rest tau^k K_0 = K_k: {o_t:.2e}; tau^-k K_0 = K_(-k): {o_ti:.2e}; g^k K_0 = K_k (ohne psi): {o_g:.2e}   -> Bahn mit Ortsreihenfolge k -> +k: {'ja' if o_t < 1e-9 else 'nein'}")
print("    (Ergebnis: tau^k K_0 = K_k gilt genau fuer die Reihenfolge g, fuer jede Klasse j; g^-1 gibt die Bahn nur mit k -> -k = H430 'T <-> g^-1 nein'. Die Klasse j geht in die Bahn nicht ein: j verschiebt nur die Phase von K_0.)")

print("\nB2  Spektrum-Loesungen x des Operators C_g(x) auf den Re-Strom-Kopien (Spektrum = Kopien-Massen), Kopie c_F auf der g-festen Richtung F', Zweig, S8-Vorzeichen.")
print("    Spalten: order j | Kopien-Phasen theta_k | x [Grad] | F'-Eigenwert 1+sqrt2 cos x | c_F (Rang) | Zweig (+: x = theta_cF, -: x = -theta_cF) | Vorz. x | S8-R (Vorz. = Ablesung Kopie 0) | S8-Im (Vorz. = -1) | C_tau(x-120) = C_g(x)")
ROWS = []
for order in ("g", "g^-1"):
    for j in range(3):
        c = build_re(order, j); S = sols_r(c, "g")
        rd = sgn_d(c["th"][0])
        for x in S:
            lam = 1 + R2 * math.cos(rad(x)); Cx = C6r(c, "g", rad(x)); eigF = float(np.abs(Cx @ c["F6"] - lam * c["F6"]).max())
            cF = int(np.argmin(np.abs(c["amp"] - lam)))
            br = "+" if abs(wrapd(x - c["th"][cF])) < 1e-6 else ("-" if abs(wrapd(x + c["th"][cF])) < 1e-6 else "?")
            idt = float(np.abs(C6r(c, "tau", rad(x - 120.0)) - Cx).max())
            ROWS.append(dict(order=order, j=j, x=x, cF=cF, rk=rank_of(c, cF), br=br, sg=sgn_d(x), sR=(sgn_d(x) == rd), sI=(sgn_d(x) == -1), th=c["th"], eigF=eigF, idt=idt))
            print(f"    {order:4s} {j} | {str(np.round(c['th'], 1)):22s} | {x:6.1f} | {lam:+8.4f} (F'-Rest {eigF:.0e}) | {cF} ({RANKN[rank_of(c, cF)]:10s}) | {br} | {sgn_d(x):+d} | {'ja ' if sgn_d(x) == rd else 'nein'} | {'ja ' if sgn_d(x) == -1 else 'nein'} | {idt:.1e}")
print(f"    Anzahl Loesungen je Konfiguration: {dict(Counter((r['order'], r['j']) for r in ROWS))}; alle Zweige '+' oder '-': {all(r['br'] in '+-' for r in ROWS)}; max F'-Rest {max(r['eigF'] for r in ROWS):.1e}; max |C_tau(x - 120) - C_g(x)| {max(r['idt'] for r in ROWS):.1e}")
print("    Lesart: Fuer jede Kopie c gibt es genau zwei Loesungen x = +-theta_c, bei denen c auf F' liegt; die Klasse j verschiebt nur, welche Kopie welche Masse traegt.")

# --- B3 Tabelle: welche t (j) lassen die Regeln zu, je Wahl
print("\nB3  Welche Klassen t (Reihenfolge g: j = -t; die Bahn B1 schliesst eps = -1 aus) lassen die H430-Regeln im Re-Sektor zu, je Wahl?")
print("    Regeln: Spektrum (alle j), Bahn (eps = +1), Elektron-Analogon = die gewaehlte Re-Generation liegt auf F' (Wahl), S8-Vorzeichen (Variante), Zweig (Variante). Wahl nach Kopien-Index c_F oder nach Massenrang (Re-Generation = leichteste/mittlere/schwerste).")
def adm(order, cond):
    return sorted({r['j'] for r in ROWS if r['order'] == order and cond(r)})
S8V = {"frei": lambda r: True, "S8-R": lambda r: r['sR'], "S8-Im": lambda r: r['sI']}
BRV = {"beide Zweige": lambda r: True, "Zweig +": lambda r: r['br'] == "+", "Zweig -": lambda r: r['br'] == "-"}
TAB_B = {}
print("    (a) ohne Wahl der Re-Generation (es genuegt, dass irgendeine Kopie auf F' liegt): zugelassene j (Reihenfolge g) -> t = -j mod 3")
for sv, sf in S8V.items():
    for bv, bf in BRV.items():
        js = adm("g", lambda r: sf(r) and bf(r)); TAB_B[("ohne", sv, bv)] = js
        print(f"        {sv:6s} | {bv:12s}: j = {js}  -> t = {[(-j) % 3 for j in js]}  -> j_eff = {js}; eindeutig: {len(js) == 1}")
for lab, key, vals in (("Kopien-Index c_F", 'cF', range(3)), ("Massenrang der Re-Generation auf F'", 'rk', range(3))):
    print(f"    (b) mit Wahl {lab}: zugelassene j je Wahl (Reihenfolge g):")
    for sv, sf in S8V.items():
        for bv, bf in BRV.items():
            cells = []
            for v in vals:
                js = adm("g", lambda r: sf(r) and bf(r) and r[key] == v); TAB_B[(key, v, sv, bv)] = js
                cells.append(f"{(('c_F = %d' % v) if key == 'cF' else RANKN[v]):10s}: j {str(js):10s}")
            print(f"        {sv:6s} | {bv:12s} | " + " | ".join(cells))
n_unique = sum(1 for k, v in TAB_B.items() if k[0] != "ohne" and len(v) == 1)
print(f"    Anzahl (Wahl, S8, Zweig)-Kombinationen mit genau einer zugelassenen Klasse: {n_unique} von {sum(1 for k in TAB_B if k[0] != 'ohne')}; davon j_eff = 0: {sum(1 for k, v in TAB_B.items() if k[0] != 'ohne' and v == [0])}")
print("    Ohne Wahl (a) ist die Klasse nie eindeutig, ausser (S8 und Zweig) schraenken ein; siehe Zeilen oben. Mit Wahl ist sie in den ausgewiesenen Zellen eindeutig; welche Zelle gilt, legt der Bestand fuer den Re-Sektor nicht fest (H174 nennt nur das Elektron).")
print("    Zellen mit genau einer zugelassenen Klasse (Wahl | S8 | Zweig -> j, j_eff):")
for k, v in TAB_B.items():
    if k[0] != "ohne" and len(v) == 1: print(f"        {k[0]} = {k[1]}  | {k[2]} | {k[3]} -> j = {v[0]} (t = {(-v[0]) % 3}), j_eff = {v[0]}")
nowahl_unique = [k for k, v in TAB_B.items() if k[0] == "ohne" and len(v) == 1]
print(f"    Ohne Wahl der Re-Generation: eindeutige Klasse in {len(nowahl_unique)} von 9 (S8, Zweig)-Varianten.")

# ============================================================================================ C
print("\n" + HDR + "\nC  Variante: ein Versatz fuer beide Sektoren (Zuordnung Generation -> Kopie gehoert den Generationen); t aus H430 (Im) in den Re-Sektor uebertragen\n" + HDR)
c_im = n60["build"](tN, 15.0)
sel_im = [x for x in n60["spec_solutions"](c_im, "g") if abs(n60["analyse"](c_im, "g", rad(x))["eF"] - 1) < 1e-6 and int(np.sign(wrap60(x))) == int(np.sign(c_im["read0"]))]
x_im = sel_im[0]
def brannen_b(amp, x):
    out = []
    for k in range(3):
        bs = [b for b in range(3) if abs(1 + R2 * math.cos(rad(x + 120 * b)) - amp[k]) < 1e-7]; out.append(bs[0] if len(bs) == 1 else None)
    return out
b_im = brannen_b(c_im["amp"], x_im); offs_im = [(b_im[k] - k) % 3 for k in range(3)]
print(f"C0  Im (H430, kanonisch c > 0, delta_R = 15 Grad): Kopien-Phasen {np.round(c_im['th'], 1)}, amp {np.round(c_im['amp'], 5)}, gewaehlte g-Phase x = {x_im} Grad (Spektrum + Elektron auf F + S8), Brannen-Index b_k der Kopie k (amp_k = 1 + sqrt2 cos(x + 120 b)) = {b_im}, Versatz b_k - k = {offs_im}  (H430: j = k + 1)")
cF_im = int(np.argmin(np.abs(c_im["amp"] - (1 + R2 * math.cos(rad(x_im))))))
print(f"    Elektron-Kopie auf F: c_F = {cF_im}, Zweig '+' (x = theta_cF = {c_im['th'][cF_im]:.1f}): {abs(wrapd(x_im - c_im['th'][cF_im])) < 1e-6}; Allgemein im Zweig '+': b_k = k - c_F, Versatz b_k - k = -c_F mod 3 = {(-cF_im) % 3}.")
print("C1  Re: Brannen-Versatz b_k - k je Loesung x der Tabelle B2 (Reihenfolge g); im Zweig '+' einheitlich -c_F, im Zweig '-' nicht einheitlich:")
OFFS = {}
for order in ("g",):
    for j in range(3):
        c = build_re(order, j)
        for x in sols_r(c, "g"):
            b = brannen_b(c["amp"], x); off = [(b[k] - k) % 3 for k in range(3)]; OFFS[(j, x)] = off
            cF = int(np.argmin(np.abs(c["amp"] - (1 + R2 * math.cos(rad(x))))))
            if x in (30.0, 150.0, 270.0, 210.0, 330.0, 90.0) and j == 0: print(f"      j = {j}, x = {x:5.1f}: c_F = {cF}, b = {b}, Versatz {off}")
uni = {k: v for k, v in OFFS.items() if len(set(v)) == 1}
print(f"    Einheitlicher Versatz bei {len(uni)} von {len(OFFS)} Loesungen; davon Zweig '+': {sum(1 for r in ROWS if r['order'] == 'g' and r['br'] == '+')} (alle einheitlich: {all((r['j'], r['x']) in uni for r in ROWS if r['order'] == 'g' and r['br'] == '+')}); Versatz = -c_F: {all(uni[(r['j'], r['x'])][0] == (-r['cF']) % 3 for r in ROWS if r['order'] == 'g' and r['br'] == '+')}")
print("C2  Variante Ca (gleicher einheitlicher Brannen-Versatz wie Im, b_k - k = (1,1,1), Zweig '+'): zugelassene j je S8-Variante (Reihenfolge g):")
CA = {}
for sv, sf in S8V.items():
    js = sorted({r['j'] for r in ROWS if r['order'] == 'g' and r['br'] == '+' and r['cF'] == (-offs_im[0]) % 3 and sf(r)}); CA[sv] = js
    print(f"      {sv:6s}: j = {js}  (c_F = {(-offs_im[0]) % 3} = Kopie 2)")
print("C3  Weitere Lesarten der Uebertragung von t (Im -> Re) und ihre Folge (Zeilen aus A3, s_Re = +1):")
C_ROWS = []
def crow(lab, t, eps):
    r = TABA[(+1, t, eps)]; C_ROWS.append((lab, t, eps, r)); print(f"      {lab:78s} (t = {t}, eps = {eps:+d}) -> {r['order']:4s} j = {r['j']}: j_eff {r['je']}, a(phi) = {r['a']:+10.4f}, a - Z01 = {r['dz']:+9.4f}, Z01 exakt {str(r['hit']):5s}, s_b {r['sb']}")
crow("Cb  Platz -> Kopie nach Rang im Im-Sektor (e, mu, tau) -> (2, 1, 0) = sigma(g) = -g + 2", 2, -1)
crow("Cc  Klasse der Im-Kette j = 0 (Kopie k <-> Generation k, gleiche Laufrichtung) als t = 0", 0, +1)
crow("Cd  Brannen-Versatz +1 (H430, j = k + 1) als Versatz t = +1 der Zuordnung", 1, +1)
crow("Ce  Brannen-Versatz +1 als t = -1 (gegenlaeufige Konvention)", 2, +1)
print("      (Ca siehe C2: j-Menge je S8-Variante; mit S8-Im ist es j = 0 und j_eff = 0, mit S8-R j = 1 und j_eff = 1.)")

# ============================================================================================ D
print("\n" + HDR + "\nD  Kontrolle: t = 0, Orientierung + (Reihenfolge g, j = 0, s_Re = +1) gegen H449/H452\n" + HDR)
W0 = Wd(D0, 0.0, tN, +1, "g", 0); W1 = Wd(D0, X, tN, +1, "g", 0); s0, s1 = stF(W0), stF(W1)
fS = lagefun("S", D0, +1, "g", 0, tN); hS, mvS, mdS = classify_hit(fS); aS = fS(X); dd = D0 - X / 2
print(f"  x = 0: Pruefgleichung Rest {s0['rest']:.1e}, lam {s0['lam']:+.4f}; x = phi: Rest {s1['rest']:.6f} (= |cos 6 delta(phi)| = {abs(math.cos(6 * dd)):.6f}; H449/H452: 0,118); Lage S a(phi) = {aS:+.8f} (Z01 = {z01(X):+.8f}), da/dx = {dadx(fS, X):+.6f}, Treffer {hS} (max Abw. {mvS:.1e}/{mdS:.1e}); s_b: {fmt_rows(rows_a(aS, +1))}")
print(f"  Referenz-Signatur (g, +1, j = 0) = Signatur von A3 (t = 0, eps = +1): {sk_of(+1, 'g', 0) == sk_of(+1, TABA[(+1, 0, +1)]['order'], TABA[(+1, 0, +1)]['j'])}; j_eff = {TABA[(+1, 0, +1)]['je']}")
n36 = n72 = 0
for trip in (tN, tG, tGm):
    for d0 in (PI / 12, PI / 6):
        for order in ("g", "g^-1"):
            for sRe in (+1, -1):
                for j in range(3):
                    n72 += 1; n36 += exact(stF(fields(sRe * d0, trip, order, j)))
print(f"  H449-Zaehlung (72 Konfigurationen): Pruefgleichung exakt in {n36} (H449: 36 von 72, alle bei pi/12)")
hits = [(sRe, order, j) for sRe in (+1, -1) for order in ("g", "g^-1") for j in range(3) if classify_hit(lagefun("S", D0, sRe, order, j, tN))[0]]
print(f"  Z01-Treffer unter den 12 Konfigurationen (s_Re, Reihenfolge, j) auf Ebene S bei delta0 = pi/12: {hits}  (H452: (+1, g, 0) und der K-Spiegel (-1, g^-1, 0))")

# ============================================================================================ Kriterien
print("\n" + HDR + "\nKriterien (Zahlen; das Urteil steht in Ergebnis_H453.md)\n" + HDR)
inj = all(len({(TABA[(sRe, t, e)]['order'], TABA[(sRe, t, e)]['je']) for e in (+1, -1) for t in range(3)}) == 6 for sRe in (+1, -1))
print(f"K1  (t, eps) -> j_eff eindeutig (numerisch): injektiv auf 6 Klassen fuer s_Re = +-1: {inj}; Generations-Felder = fields(): {mx:.1e}; Strom-Klassen j_eff (eps = +1, t = 0, 2, 1): {[TABA[(+1, t, +1)]['je'] for t in (0, 2, 1)]}")
print(f"K2  Re-Regeln ohne Wahl der Re-Generation eindeutig: {len(nowahl_unique)} von 9 (S8, Zweig)-Varianten; mit Wahl eindeutig in {n_unique} von 54 Zellen, davon j = 0 in {sum(1 for k, v in TAB_B.items() if k[0] != 'ohne' and v == [0])}; Bahn schliesst eps = -1 aus (alle j).")
print(f"K3  Zellen mit eindeutigem t und j_eff = 0: " + str([(k[0], k[1], k[2], k[3]) for k, v in TAB_B.items() if k[0] != 'ohne' and v == [0]]) + f"; Variante Ca: {CA}; Cb: j_eff {TABA[(+1, 2, -1)]['je']}; Cc: j_eff 0; Cd/Ce: j_eff {TABA[(+1, 1, +1)]['je']}/{TABA[(+1, 2, +1)]['je']}")
print("\nEnde k683.")
