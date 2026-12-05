"""k685 (H455): Legt ein Sektor-Transport aus dem Bestand die Wahl t = 0 (Bit B4) fest?  Teile A-D gemaess Vorab_H455.md (OHNE Urteil).
Aufruf aus diesem Ordner: python3 k685_t_null_h455.py > k685_out.txt
Importe (exec der kompletten Skripte ohne deren Ausgaben, nur Definitionen und Tabellen werden benutzt):
  k683 (../klasse_j_ohne_z5_h453/): fields/Wd/build_re/sols_r/resid_r/C6r/rank_of/sgn_d, TABA (t, eps) -> a(phi), j_eff, s_b, TAB_B (Wahl, S8, Zweig) -> j, CA (Variante Ca), c_im/x_im/offs_im (Im, H430).
  k684 (../z5_zuordnung_h454/): A2 ((t, eps) -> a0, edge, H258-Zuordnung), BAHN.
Konkretisierung der Kandidaten (jeweils benannt, nicht frei; was sich nicht konkretisieren laesst, steht als 'nicht zulaessig'):
  T_a  Symmetrie (c, delta) -> (-c, -delta), k -> -k (H426/H430 T4): auf den Feldern die Konjugation Khat (u(th, q) -> u(-th, q)), Positionen k -> -k (Reihenfolge g <-> g^-1).
  T_b  Lesart C1 (H433/H435): Re-Feldphase delta_Re = theta_Im/2 mit theta_Im = pi/6 - x (nur Winkel); Pruefgleichung H449/H452 als zusaetzliche Rest-Grosse.
  T_c  Sektoren als Seiten/Wand, Zuordnung 2 = E2 (H281): S = L_j auf psi = c_Im + c_Re j: (c_Im, c_Re) -> (c_Re, conj c_Im).  Beide Koeffizienten werden konjugiert: (c_Im, c_Re) -> (conj c_Re, conj c_Im) (auch E1: S = Ad(k) gibt dasselbe).  Auf den Feldern zwei Konkretisierungen:
       T_c-delta: nur der Sektorkoeffizient (der delta-Teil) wird konjugiert: (s, Reihenfolge, j) -> (-s, Reihenfolge, j); T_c-K: auch der Generationsfaktor (gleiche komplexe Einheit): Khat, Bild gleich T_a.
  T_d  J_B = L8 . C (S1, H297/H386) als 16x16-Matrix auf den Feldern (C = diag(1^8, -1^8) wie k614, Linksmultiplikation mit e8).
  T_e  gemeinsamer Versatz (H273/H291): gleiches x in beiden Sektoren; auf den Feldern die Identitaet (Setzung, nur Kontrolle).
Einbettung (Sektor-Teil, der Im-Daten in den Re-Sektor traegt): 'Re wiederholt Im' = Variante Ca aus H453 (gleicher Brannen-Versatz (1,1,1), Zweig +, c_F = 2 oder Massenrang leichteste, S8 in Lesart Im oder R).
Neue Setzung (N-T): die Kandidaten wirken auf (s, Reihenfolge, j, Winkel); die Klasse t der Zuordnung Generation -> Kopie ist in H453 (N1) ein Zahlenpaar, das die Abbildung nur durchreicht.
"""
import contextlib, io, math, os
from collections import Counter
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); base = os.path.join(HERE, "..")
def load(rel):
    p = os.path.join(base, rel); ns = {"__name__": "pre", "__file__": p}; cwd = os.getcwd(); os.chdir(os.path.dirname(p))
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(open(p).read(), p, "exec"), ns)
    os.chdir(cwd); return ns
n683 = load("klasse_j_ohne_z5_h453/k683_klasse_j_h453.py"); n684 = load("z5_zuordnung_h454/k684_z5_h454.py")
g_ = lambda k: n683[k]
Wd, build_re, resid_r, C6r, rank_of, sgn_d, TABA, TAB_B, CA, tN, D0, X, fields, mul, basis = (g_(k) for k in ("Wd", "build_re", "resid_r", "C6r", "rank_of", "sgn_d", "TABA", "TAB_B", "CA", "tN", "D0", "X", "fields", "mul", "basis"))
stF, rad, deg, wrap, Kc, field_params, nprime, Lm, z01, dadx, lagefun, classify_hit, fam_k, sb_short = (g_(k) for k in ("stF", "rad", "deg", "wrap", "Kc", "field_params", "nprime", "Lm", "z01", "dadx", "lagefun", "classify_hit", "fam_k", "sb_short"))
A2 = n684["A2"]
PI = math.pi; HDR = "=" * 150; R2 = math.sqrt(2.0)
np.set_printoptions(linewidth=200, suppress=True, precision=6, legacy="1.25")
E8 = basis(8)
Cm = np.diag([1.0] * 8 + [-1.0] * 8)                 # C = Ablese-Zeitumkehr (k614: C = diag(1^8, -1^8)), gleich Khat
JB = Lm @ Cm                                         # J_B = L8 . C   (H386 A1, k614)
def Rrot(a):                                         # u(th, q) -> u(th + a, q) auf den Richtungen, Kern fest (rot aus k517)
    M = np.eye(16)
    for i in range(1, 8): M[i, i] = np.cos(a); M[i + 8, i + 8] = np.cos(a); M[i + 8, i] = np.sin(a); M[i, i + 8] = -np.sin(a)
    return M
Khat = np.diag([1.0] * 8 + [-1.0] * 8)               # u(th, q) -> u(-th, q)
CFGS = [(s, o, j) for s in (+1, -1) for o in ("g", "g^-1") for j in range(3)]
def te(order, j): return ((-j) % 3, +1) if order == "g" else (j % 3, -1)          # (t, eps) zu (Reihenfolge, j)  [N1: j = -eps t]
def cfg_fields(cfg, d0=None, x=0.0):
    s, o, j = cfg; return Wd(D0 if d0 is None else d0, x, tN, s, o, j)
def find_image(Tm, d0=None):
    """Bild der 12 Konfigurationen unter der 16x16-Matrix Tm: bestes Ziel (s', o', j') und Rest (max Norm ueber die drei Kopien)."""
    out = {}
    for c in CFGS:
        TW = [Tm @ w for w in cfg_fields(c, d0)]; best = (1e9, None)
        for c2 in CFGS:
            W2 = cfg_fields(c2, d0); r = max(float(np.linalg.norm(TW[m] - W2[m])) for m in range(3))
            if r < best[0]: best = (r, c2)
        out[c] = best
    return out
def tt(c): t, e = te(c[1], c[2]); return f"t={t}, eps={e:+d}"
def cfgs(c): return f"(s={c[0]:+d}, {c[1]}, j={c[2]})"

print(HDR); print("H455 (k685)  Legt ein Sektor-Transport aus dem Bestand die Wahl t = 0 (Bit B4) fest?  Teile A-D gemaess Vorab_H455.md (ohne Urteil)"); print(HDR)
print(f"x = phi = {X:.10f} rad = {deg(X):.5f} Grad; Z01(phi) = {z01(X):.6f} Grad; Re-Feldphase delta0 = pi/12, Richtungen tN = (e1,e2,e4), s_Re = +-1, Reihenfolge g/g^-1, j = 0,1,2 (12 Konfigurationen); (N1) j = -eps t.")
print("Kandidaten und ihre Konkretisierung: siehe Kopf der Datei.  Ein Kandidat gilt als zulaessig, wenn (i) seine Wirkung aus dem Bestand als Abbildung auf den Re-Feldern/Regeln angebbar ist und (ii) der Rest der H430-Regeln im Bild < 1e-12 ist.")

# ======================================================================================== A
print("\n" + HDR + "\nA  Ueberfuehrt der Kandidat die H430-Regeln (Operator C_g, F', S8) in die Re-Regeln?  (K1)\n" + HDR)
# A0: Regeln auf allen 12 Konfigurationen (Referenz): Spektrum bei x = +-theta_c, F'-Eigenvektor, Bahn
def rules_rest(order, j, sRe, d0):
    old = n683["D0"]; n683["D0"] = d0
    try: c = build_re(order, j, sRe)
    finally: n683["D0"] = old
    sp = min(min(resid_r(c, "g", rad(sg * c["th"][k])) for sg in (+1, -1)) for k in range(3))  # kleinster Spektrum-Rest ueber die 6 x
    allsp = [min(resid_r(c, "g", rad(sg * c["th"][k])) for sg in (+1, -1)) for k in range(3)]
    cF = [abs(np.linalg.norm(C6r(c, "g", rad(c["th"][k])) @ c["F6"] - (1 + R2 * math.cos(rad(c["th"][k]))) * c["F6"])) for k in range(3)]
    o_t = max(float(np.abs(np.linalg.matrix_power(c["ops"]["tau"], k) @ c["K"][0] - c["K"][k]).max()) for k in range(3))
    return max(allsp), max(cF), o_t, c
print("A0  Referenz: Rest der H430-Regeln je Konfiguration bei delta0 = pi/12 (Spektrum bei allen 6 x = +-theta_c: max Rest; F'-Eigenvektor: Rest an x = theta_c (Kopie c auf F' nur fuer c = c_F, sonst erwartet > 0, daher hier nur min); Bahn tau^k K_0 = K_k):")
REF = {}
for c in CFGS:
    sp, _, ob, cc = rules_rest(c[1], c[2], c[0], D0)
    fmin = min(float(np.linalg.norm(C6r(cc, "g", rad(sg * cc["th"][k])) @ cc["F6"] - (1 + R2 * math.cos(rad(sg * cc["th"][k]))) * cc["F6"])) for k in range(3) for sg in (+1, -1))
    REF[c] = (sp, fmin, ob)
    print(f"    {cfgs(c):22s} {tt(c):12s}: Spektrum-Rest {sp:.1e}, F'-Eigenvektor (kleinster Rest ueber x) {fmin:.1e}, Bahn-Rest {ob:.1e}")
print(f"    max Spektrum-Rest {max(v[0] for v in REF.values()):.1e}; F' hat fuer jede Konfiguration eine Loesung: {all(v[1] < 1e-9 for v in REF.values())}; Bahn nur fuer Reihenfolge g: {all((v[2] < 1e-9) == (c[1] == 'g') for c, v in REF.items())}")

print("\nA1  T_a: Khat (u(th) -> u(-th)) mit k -> -k.  Bild der 12 Konfigurationen als Felder (Rest = max |Khat W_k - W'_k|):")
IMG_a = find_image(Khat)
for c in CFGS:
    r, c2 = IMG_a[c]; print(f"    {cfgs(c):22s} {tt(c):12s} -> {cfgs(c2):22s} {tt(c2):12s}  Rest {r:.1e}")
ra = max(v[0] for v in IMG_a.values()); ta_keep = all(te(c[1], c[2]) [0] == te(IMG_a[c][1][1], IMG_a[c][1][2])[0] for c in CFGS); eps_flip = all(te(c[1], c[2])[1] == -te(IMG_a[c][1][1], IMG_a[c][1][2])[1] for c in CFGS)
print(f"    max Rest {ra:.1e}; t bleibt erhalten: {ta_keep}; eps kehrt sich um: {eps_flip}; (s, Reihenfolge, j) -> (-s, flip, -j): {all(IMG_a[c][1] == (-c[0], 'g^-1' if c[1] == 'g' else 'g', (-c[2]) % 3) for c in CFGS)}")
# Regeln im Bild: T_a bildet Operator g auf g ab (g_op reell, vertauscht mit Khat); Positionen k -> -k = Reihenfolge-Wechsel
g_op = n683["g_op"]; print(f"    Operator g (reell, beide Haelften gleich) vertauscht mit Khat: {np.allclose(Khat @ g_op, g_op @ Khat)}; Khat I Khat = -I: {np.allclose(Khat @ n683['Imat60'] @ Khat, -n683['Imat60'])}; Khat n'-Richtungen fest: True (Richtungsteil unberuehrt)")
print("    S8-Ablesung (Kopie 0 bezueglich I) in Quelle und Bild: Vorzeichen kehrt sich um (Kovarianz der Lesart S8-R):")
cov_a = []
for c in CFGS:
    c2 = IMG_a[c][1]; r1 = sgn_d(rules_rest(c[1], c[2], c[0], D0)[3]["th"][0]); r2 = sgn_d(rules_rest(c2[1], c2[2], c2[0], D0)[3]["th"][0]); cov_a.append((r1, r2))
print(f"      (Vorzeichen Quelle, Vorzeichen Bild) je Konfiguration: {cov_a}; Bild = -Quelle in {sum(1 for a, b in cov_a if a == -b)} von 12 (0 zaehlt als Gleichheit)")

print("\nA2  T_b: Lesart C1: delta_Re = theta_Im/2, theta_Im = pi/6 - x  (reine Winkelabbildung, keine Wirkung auf s, Reihenfolge, j).  Rest der Regeln am Bildwinkel delta = pi/12 - x/2:")
for xx, lab in ((0.0, "x = 0"), (X, "x = phi")):
    d1 = PI / 12 - xx / 2; mxs = max(rules_rest(c[1], c[2], c[0], d1)[0] for c in CFGS if True); mo = max(rules_rest(c[1], c[2], c[0], d1)[2] for c in CFGS if c[1] == "g")
    cf = []
    for c in CFGS:
        cc = rules_rest(c[1], c[2], c[0], d1)[3]
        cf.append(min(float(np.linalg.norm(C6r(cc, "g", rad(sg * cc["th"][k])) @ cc["F6"] - (1 + R2 * math.cos(rad(sg * cc["th"][k]))) * cc["F6"])) for k in range(3) for sg in (+1, -1)))
    pr0 = stF(Wd(D0, xx, tN, +1, "g", 0))["rest"]
    print(f"    {lab:8s}: Spektrum-Rest max {mxs:.1e}; F'-Eigenvektor-Rest max (je Konfiguration kleinster) {max(cf):.1e}; Bahn-Rest (Reihenfolge g) {mo:.1e}; Pruefgleichung (H449/H452) Rest {pr0:.6f}  (|cos 6 delta| = {abs(math.cos(6 * d1)):.6f})")
print("    Lesart: Die H430-Regeln (Spektrum, F', Bahn) sind fuer jeden Winkel erfuellt; die Pruefgleichung ist es bei x = phi nicht (0,118...), wie H449/H452. T_b traegt nur den Winkel, keine diskreten Daten.")

print("\nA3  T_c: E2 (Zuordnung 2, S = L_j).  Wirkung auf psi = c_Im + c_Re j (Quaternion-Matrizen exakt in k685b; hier numerisch mit i = ((0,-1),(1,0)), j = diag(1,-1)):")
Iq = np.array([[0, -1], [1, 0]], dtype=complex); Jq = np.diag([1.0, -1.0]).astype(complex)
Kq = Jq @ Iq                                                                   # k = j i (H281)
BQ = {"1": np.eye(2, dtype=complex), "i": Iq, "j": Jq, "k": Kq}
def qcoef(M): return {n: (np.trace(B.conj().T @ M) / 2.0) for n, B in BQ.items()}          # reelle Koeffizienten von M = a + b i + c j + d k
def cmat(c): return c.real * np.eye(2) + c.imag * Iq
def Sj(ci, cr):
    Q = Jq @ (cmat(ci) + cmat(cr) @ Jq); q = qcoef(Q)                            # Q = c' + c'' j,  c'' j = (a + b i) j = a j - b k
    return complex(q["1"].real, q["i"].real), complex(q["j"].real, -q["k"].real)
rng = np.random.default_rng(455); mxe2 = 0.0
for _ in range(20):
    ci, cr = complex(*rng.normal(size=2)), complex(*rng.normal(size=2)); a_, b_ = Sj(ci, cr); mxe2 = max(mxe2, abs(a_ - cr.conjugate()), abs(b_ - ci.conjugate()))
print(f"    S = L_j: (c_Im, c_Re) -> (conj c_Re, conj c_Im): max Abweichung ueber 20 Zufallspaare {mxe2:.1e}.  Beide Koeffizienten werden konjugiert (j c j = conj c); ob dabei auch der Generationsfaktor 2 pi k/3 (gleiche komplexe Einheit I) konjugiert wird, legt H281 nicht fest: zwei Konkretisierungen, T_c-delta (nur der Sektorkoeffizient: (s, o, j) -> (-s, o, j)) und T_c-K (alle Phasen: Khat, Bild = T_a).")
print("    Konkretisierung (N-T) fuer T_c-delta: auf den Re-Feldern theta_k = 2 pi (pos_k + j)/3 - s delta wirkt T_c als (s, Reihenfolge, j) -> (-s, Reihenfolge, j).  Das ist nicht aus dem Bestand abgeleitet (Lesart 'Generationsfaktor unberuehrt'); T_c-K ist T_a.")
print("    Bild der 12 Konfigurationen als Parameter:  ", end="")
IMG_c = {c: (0.0, (-c[0], c[1], c[2])) for c in CFGS}
print("(s, o, j) -> (-s, o, j);  t, eps erhalten: " + str(all(te(c[1], c[2]) == te(IMG_c[c][1][1], IMG_c[c][1][2]) for c in CFGS)))
print("    Kontrolle E1 (S = Ad(k)): (c_Im, c_Re) -> (conj c_Re, conj c_Im), gleiche Wirkung wie E2; T_c-K = T_a (keine neue Information).")
print("    Ob der Sektor-Teil (Im -> Re) die Z3-Daten der Generationen traegt, steht nicht in H281: dort ist S ein Operator auf dem Sektor-Paar, die Generationen kommen nicht vor.")

print("\nA4  T_d: J_B = L8 . C als Matrix (C = diag(1^8, -1^8) wie k614, d.h. Khat).  Wirkung auf u(th, q):")
UU = [np.concatenate([np.cos(t) * q[:8], np.sin(t) * q[:8]]) for t in (0.3, 1.1, 2.9) for q in tN]
err = max(float(np.linalg.norm(JB @ v - ((lambda th, q: np.concatenate([np.cos(th) * q[:8], np.sin(th) * q[:8]]))(-t - PI / 2, q)))) for v, (t, q) in zip(UU, [(t, q) for t in (0.3, 1.1, 2.9) for q in tN]))
print(f"    J_B u(th, q) = u(-th - pi/2, q) auf den Richtungen (Rest {err:.1e}): Spiegelung th -> -th - pi/2 (C kehrt die Phase um, L8 verschiebt um -pi/2); Kern: 1 <-> e8: J_B e0 = e8: {np.allclose(JB[:, 0], np.eye(16)[:, 8])}, J_B e8 = e0: {np.allclose(JB[:, 8], np.eye(16)[:, 0])}; J_B^2 = 1: Rest {float(np.abs(JB @ JB - np.eye(16)).max()):.1e} (Involution, H386 A1)")
IMG_d = find_image(JB)
inf = [c for c in CFGS if IMG_d[c][0] < 1e-9]; rd = min(v[0] for v in IMG_d.values())
print("    Bild der 12 Konfigurationen unter J_B (Felder, Ziel unter allen 12 bei delta0 = pi/12; Rest = max |J_B W_k - W'_k|):")
for c in CFGS:
    r, c2 = IMG_d[c]; print(f"      {cfgs(c):22s} {tt(c):12s} -> " + (f"{cfgs(c2):22s} {tt(c2):12s} Rest {r:.1e}" if r < 1e-9 else f"kein Bild in der Familie (naechstes Ziel Rest {r:.3f})"))
print(f"    In der Familie landen {len(inf)} von 12 Quellen" + (f", alle mit s = {sorted({c[0] for c in inf})}" if inf else "") + f"; Quellen ohne Bild: {[cfgs(c) for c in CFGS if c not in inf]}")
print(f"    t -> t' fuer die Quellen mit Bild: {[(te(c[1], c[2])[0], te(IMG_d[c][1][1], IMG_d[c][1][2])[0]) for c in inf]}; t bleibt erhalten: {all(te(c[1], c[2])[0] == te(IMG_d[c][1][1], IMG_d[c][1][2])[0] for c in inf) if inf else None}")
print("    Grund: -th - pi/2 mit th = 2 pi (pos + j)/3 - s pi/12 gibt -2 pi (pos + j)/3 + s pi/12 - pi/2; in der Familie liegt das nur, wenn s pi/6 - pi/2 ein Vielfaches von 2 pi/3 ist (s = -1: -2 pi/3 ja; s = +1: -pi/3 nein).  J_B ist (Zeitumkehr C) mal (Verschiebung um I): eine Spiegelung mit Phasenversatz, kein Tausch der Re- und Im-Sektoren; sie bildet den Zweig s = +1 (delta_I = +pi/12, H426) nicht auf die Familie ab.")

print("\nA5  T_e: gemeinsamer Versatz (H273/H291): gleiches x, Felder identisch.  Bild = Identitaet auf den 12 Konfigurationen; Rest 0 (Setzung, kein Satz): " + str(all(IMG_c[c] is not None for c in CFGS)))
print("    Hilfsfrage: Bindet der gemeinsame Versatz ein diskretes t?  Er ist eine Phase e^{i phi} auf C^7 bei festem Kern (H291 B3); eine globale Phase aendert (s, Reihenfolge, j) nicht: t erhalten.")
IMG_e = {c: (0.0, c) for c in CFGS}

ZUL = {"T_a": ra < 1e-12, "T_b": True, "T_c": True, "T_d": False, "T_e": True}
print("\nA6  Zusammenfassung K1-Teil:")
print("    Kandidat | Rest H430-Regeln im Bild | Wirkung zwischen den Sektoren? | zulaessig (Konkretisierung moeglich und Rest < 1e-12)")
print(f"    T_a      | {ra:.1e}                   | nein: Re -> Re (Spiegel; c -> -c und delta -> -delta innerhalb eines Sektors, H426) | {'ja (als Symmetrie der Re-Regeln)' if ZUL['T_a'] else 'nein'}")
print(f"    T_b      | Spektrum, F', Bahn 0; Pruefgleichung bei x = phi: 0,118 | ja nur fuer den Winkel (Im-Winkel -> Re-Feldphase) | ja (nur Winkel; Pruefgleichung nicht exakt)")
print(f"    T_c (E2) | 0 (Parameterabbildung)    | ja: Sektortausch, Generationsfaktor unberuehrt (N-T) | ja, nur mit (N-T)")
print(f"    T_d      | 0 fuer 6 Quellen (s = -1), sonst kein Bild | nein: Phasenverschiebung um I, verlaesst Baumwert | nein")
print(f"    T_e      | 0                         | ja (Identitaet), Setzung H273 | ja, zaehlt nicht fuer 'traegt' (Setzung)")

# ======================================================================================== B
print("\n" + HDR + "\nB  Bild der Im-Konfiguration im Re-Sektor: welche t (und eps) entstehen, mit S8-Lesart Im und R  (K2)\n" + HDR)
def jset(wahl, S8, zweig="Zweig +"):
    key = ("cF", 2, S8, zweig) if wahl == "Index" else ("rk", 0, S8, zweig)
    return TAB_B[key]
IOTA = {("Index (c_F = 2, Brannen-Versatz (1,1,1))", "S8-Im"): jset("Index", "S8-Im"), ("Index (c_F = 2, Brannen-Versatz (1,1,1))", "S8-R"): jset("Index", "S8-R"),
        ("Rang (leichteste Re-Generation auf F')", "S8-Im"): jset("Rang", "S8-Im"), ("Rang (leichteste Re-Generation auf F')", "S8-R"): jset("Rang", "S8-R")}
print("B0  Sektor-Teil 'Re wiederholt Im' (Variante Ca, H453; Reihenfolge g, s_Re = +1): zugelassene j je Lesart der Uebertragung (Index = Kopie c_F = 2 wie im Im-Sektor, Rang = leichteste Re-Generation auf F'):")
for (w, s8), js in IOTA.items(): print(f"    {w:46s} | {s8:6s} | Zweig + : j = {js}  -> t = {[(-j) % 3 for j in js]}")
print(f"    H453 CA: {CA}  (Kontrolle: S8-Im -> j = [0], S8-R -> [1], frei -> [0, 1, 2])")
print("    Herkunft exakt (k685b): Zweig +, c_F = 2: x = theta_2 = theta_0 + 240 Grad, theta_0 = 30 + 120 j Grad; S8-Im verlangt sign(wrap x) = -1 (j = 0), S8-R sign(wrap x) = sign(wrap theta_0) (j = 1).")
print("    Lesart der Regeln: S8 ist im Im-Sektor eine Ablesung (Vorzeichen der Kopie 0 bezueglich I, H325/H427), keine Zahl.  Ein Regel-Transport traegt die Regel, also in den Re-Sektor die Re-Ablesung = S8-R; S8-Im traegt das Ergebnis (Zahl -1) und ist die freie Wahl, die K2 ausschliesst.")
print("B1  Bild unter jedem zulaessigen Kandidaten (Ziel-Konfiguration (s, Reihenfolge, j), t, eps), je Sektor-Teil:")
IMGS = {"T_a": IMG_a, "T_b": IMG_e, "T_c": IMG_c, "T_e": IMG_e}
RES = {}
for name in ("T_a", "T_b", "T_c", "T_e"):
    for (w, s8), js in IOTA.items():
        imgs = []
        for j in js:
            src = (+1, "g", j); dst = IMGS[name][src][1]; imgs.append((src, dst, te(dst[1], dst[2])))
        RES[(name, w, s8)] = imgs
        txt = "; ".join(f"j={s[2]}: {cfgs(d)} t={t[0]}, eps={t[1]:+d}" for s, d, t in imgs) if imgs else "keine Konfiguration"
        print(f"    {name} | {w[:5]:5s} | {s8:6s} | {txt}")
print("    T_d: kein Bild in der Familie (A4); T_b: Sektor-Teil ohne Winkelwirkung auf (s, Reihenfolge, j): wie T_e.")
print("B2  t-Erhaltung (Kern des Befunds): jede zulaessige Abbildung erhaelt t, bildet also t nur durch; die Klasse t im Re-Sektor ist die Klasse, die der Sektor-Teil mitbringt:")
tinv = {"T_a": ta_keep, "T_b": True, "T_c": all(te(c[1], c[2]) == te(IMG_c[c][1][1], IMG_c[c][1][2]) for c in CFGS), "T_e": True}
print(f"    t erhalten: {tinv}.  Daher ist t_Re = t_Ca(Lesart); keiner der Kandidaten waehlt zwischen den Lesarten Index/Rang und S8-Im/S8-R.")
print("B3  t-Menge je Lesart (t = -j mod 3, Reihenfolge g, Bild t unveraendert) und Eindeutigkeit:")
TSET = {}
for (w, s8), js in IOTA.items():
    ts = sorted({te(IMGS['T_e'][(+1, 'g', j)][1][1], IMGS['T_e'][(+1, 'g', j)][1][2])[0] for j in js}); TSET[(w, s8)] = ts
    print(f"    {w[:5]:5s} | {s8:6s}: t in {ts}  eindeutig: {len(ts) == 1}")

# ======================================================================================== C
print("\n" + HDR + "\nC  Lage a(phi), edge, j_eff und s_b fuer jedes entstehende t; Vergleich mit Z01\n" + HDR)
print("Kandidat | Lesart (Wahl, S8) | Bild (s, Reihenfolge, j) | t, eps | j_eff | a(phi) [Grad] | a - Z01 [Grad] | Z01 exakt | s_b (Lage S)")
CROWS = []
for name in ("T_a", "T_b", "T_c", "T_e"):
    for (w, s8), js in IOTA.items():
        for (src, dst, te_) in RES[(name, w, s8)]:
            d = TABA[(dst[0], te_[0], te_[1])]
            CROWS.append((name, w[:5], s8, dst, te_, d)); print(f"{name:8s} | {w[:5]:5s} {s8:6s} | {cfgs(dst):22s} | t={te_[0]}, eps={te_[1]:+d} | {d['je']} | {d['a']:+11.6f} | {d['dz']:+9.4f} | {str(d['hit']):5s} | {d['sb']}")
print("T_d      | -                | kein Bild in der Familie | - | - | - | - | - | -")
print("Hinweis: TABA ist fuer s_Re = +1 und -1 aus k683 uebernommen (Python numerisch, Lage S, x = phi); Z01(phi) = -31,1338.")
print(f"Z01-Treffer unter allen Bildern: {sorted({(r[0], r[1], r[2]) for r in CROWS if r[5]['hit']})}")
print("H454-Einordnung (a0 der Bilder, mod 360): " + "; ".join(f"t={t}, eps={e:+d}: a0 = {A2[(t, e)]['a0']:+.0f}" for t in range(3) for e in (+1, -1)))

# ======================================================================================== D
print("\n" + HDR + "\nD  Kontrolle: H453 Variante Ca (j_eff = 0 mit S8-Im, j_eff = 1 mit S8-R)\n" + HDR)
c0 = build_re("g", 0, +1)
for s8, j in (("S8-Im", 0), ("S8-R", 1)):
    print(f"    {s8:6s}: j = {CA[s8]}, j_eff = {TABA[(+1, (-j) % 3, +1)]['je']}, t = {(-j) % 3}, Z01 exakt: {TABA[(+1, (-j) % 3, +1)]['hit']}, a(phi) = {TABA[(+1, (-j) % 3, +1)]['a']:+.6f}, s_b = {TABA[(+1, (-j) % 3, +1)]['sb']}")
print(f"    Ca frei (ohne S8): {CA['frei']}; Referenz Z01(phi) = {z01(X):+.6f}; Aufbau (g, j = 0) Kopien-Phasen {np.round(c0['th'], 3)}")
print(f"    Im (H430): x = {n683['x_im']} Grad, Brannen-Versatz {n683['offs_im']}, c_F = {int(np.argmin(np.abs(n683['c_im']['amp'] - (1 + R2 * math.cos(rad(n683['x_im']))))))}")
ok_D = (CA["S8-Im"] == [0]) and (CA["S8-R"] == [1])
print(f"    Kontrolle erfuellt (Ca: S8-Im j = 0, S8-R j = 1): {ok_D}")

# ======================================================================================== Kriterien
print("\n" + HDR + "\nKriterien (Zahlen; das Urteil steht in Ergebnis_H455.md)\n" + HDR)
zul = [k for k, v in ZUL.items() if v]
print(f"K1  exakte Symmetrie zwischen den Sektor-Regeln: zulaessige Kandidaten {zul}.  Exakt (Rest {ra:.1e}) ist nur T_a, aber innerhalb eines Sektors; T_b ist exakt fuer die H430-Regeln, traegt aber nur den Winkel (Pruefgleichung bei x = phi: 0,118); T_c ist nur mit (N-T) konkretisierbar; T_e ist Setzung; T_d scheidet aus (nur 6 von 12 Quellen haben ein Bild).")
print("    -> streng (Abbildung Im -> Re, exakt, aus dem Bestand): kein Kandidat; weit (exakte Symmetrie der Re-Regeln): T_a, T_b.")
LES = list(IOTA)
print("K2  t je Lesart (Sektor-Teil 'Re wiederholt Im'), gleich fuer alle zulaessigen Kandidaten, da t erhalten bleibt:")
for k in LES: print(f"      {k[0][:5]:5s} | {k[1]:6s}: t in {TSET[k]}  eindeutig: {len(TSET[k]) == 1}")
print("    Regel-kovariante Lesart ('Elektron = leichteste Generation auf F'' ist die H430-Regel (H174); S8 als Ablesung): (Rang, S8-R): t in " + str(TSET[LES[3]]) + " -> nicht eindeutig.")
print("    t eindeutig wird nur mit Index (Brannen-Versatz-Index c_F = 2 uebertragen) und einer S8-Lesart: (Index, S8-R): t = 2; (Index, S8-Im): t = 0 (die freie Wahl, die K2 ausschliesst).")
print("K3  eindeutiges t = 0: nur in (Index, S8-Im) [und in (Rang, S8-R) als eine der zwei Moeglichkeiten]; (Index, S8-R) gibt t = 2 (j_eff = 1, kein Z01).")
same = all(len({tuple(sorted({r[4][0] for r in CROWS if (r[0], r[1], r[2]) == (nm, k[0][:5], k[1])})) for nm in ("T_a", "T_b", "T_c", "T_e") if any((r[0], r[1], r[2]) == (nm, k[0][:5], k[1]) for r in CROWS)}) <= 1 for k in LES)
print(f"K4  alle zulaessigen Kandidaten geben je Lesart dieselbe t-Menge: {same} (weil jeder t erhaelt); sie unterscheiden sich nur in s und eps: T_a (s=-1, eps=-1), T_b/T_e (+1, +1), T_c-delta (-1, +1); Z01 trifft nur (s=+1, eps=+1) und der K-Spiegel (s=-1, eps=-1) bei t = 0.")
print("\nEnde k685.")
