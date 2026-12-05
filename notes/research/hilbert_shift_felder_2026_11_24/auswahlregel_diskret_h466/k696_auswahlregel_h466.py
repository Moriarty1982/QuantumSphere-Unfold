"""k696 (H466): Gibt es im Bestand eine Regel, die zwischen getrennten diskreten Wahlen auswaehlt?  Teile A-D gemaess Vorab_H466.md (OHNE Urteil).
Aufruf aus diesem Ordner im Repo: python3 k696_auswahlregel_h466.py > k696_out.txt
Importe (nichts kopiert, exec der Definitionen ohne deren Ausgaben): k691 (../hand_g_orientierung_h461/) bis vor dem Hauptteil
  (darin k690/k664/k517: u, rot, Gm, mul, cross, currents, resid_Y, loes, EDGES, Imat, autom, both, aut_defect, g_for, TRIPS, tN, G16, L8, R8, Cm, Re_f, Im_f, herm, Wsum, kern_dir, sedmul).
Bezeichnung wie H461-H465: eps = Drehsinn der Phase um das Tripel, sigma_rel = eps_R*eps_I (Bezug eps_I = +1), Re-Klasse j in Z3 (Phase 2 pi (eps m + j)/3 an der Richtung n_m),
  s = Zeitvorzeichen des Re-Sektors. (sigma_rel, j) ist die Beschreibung des relativen Elements sigma(g) = eps g + t der Zuordnung Generation -> Kopie (H454) durch Phasen an festen Richtungen:
  Re-Feld mit Phase 2 pi sigma(m)/3 an der Richtung n_m  <=>  Re_f(eps, j = t).  Zuordnung t <-> j ist die Lesart von H454 D (j_eff = 0 fuer t = 0); t = 1, 2 <-> j = 1, 2 in einer der beiden Reihenfolgen (S8-Lesart, H455/H456).
Wahlen:   D1 sigma_rel (2), D2 t bzw. j (3), D3 sign(c) (2), D4 Lage (N)/(G) (2), D5 Zweig pi/6 -/+ phi (2), D6 Hand von G (2).
Mechanismen: M1 Symmetrie-Aequivalenz, M2 Abschluss/Konsistenz, M3 Topologie, M4 Entscheidung am HC, M5 Energie, M6 Selbstkonsistenz/Fixpunkt.
"""
import contextlib, io, itertools, math, os, re, subprocess, time
import numpy as np
import scipy.linalg as sla
HERE = os.path.dirname(os.path.abspath(__file__)); base = os.path.join(HERE, "..")
t_start = time.time()
REPO = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=HERE, capture_output=True, text=True).stdout.strip()
RES = os.path.relpath(os.path.join(base), REPO)       # notes/research/hilbert_shift_felder_2026_11_24
np.set_printoptions(linewidth=200, suppress=True, precision=6, legacy="1.25")

def load_pre(path, marker, name):
    s = open(path).read(); s = s[:s.index(marker)]
    ns = {"__name__": name, "__file__": path}
    cwd = os.getcwd(); os.chdir(os.path.dirname(path))
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(s, name, "exec"), ns)
    os.chdir(cwd); return ns
n691 = load_pre(os.path.join(base, "hand_g_orientierung_h461", "k691_hand_g_orientierung_h461.py"), 'print(HDR); print("H461 (k691)', "k691pre")
n17 = n691["n17"]
for k in ("u", "rot", "Gm", "mul", "cross", "currents", "resid_Y", "loes", "EDGES", "Imat", "autom", "both", "aut_defect", "g_for", "TRIPS", "tN", "G16", "L8", "R8", "Cm",
          "Re_f", "Im_f", "herm", "Wsum", "kern_dir", "sedmul", "Imx", "PI", "DI", "orbit", "tau_ab", "U0_of", "H293", "PSI", "gN", "mx"):
    globals()[k] = n691[k] if k in n691 else n17[k]
HDR = "=" * 150
PHI = 0.0395773                      # Z3 (Messzahl)
DR = (PI / 6 - PHI) / 2              # Re-Winkel der Z01-Lesart (H462): (pi/6 - phi)/2
DRp = (PI / 6 + PHI) / 2             # anderer Zweig (D5): pi/6 + phi
OP = {"G": G16}
def pm(x): return f"{x:+d}"
def sh(path): return os.path.join(REPO, path)
FUND = {}                            # Fundstellen: Name -> "Datei:Zeile"
def cite(tag, rel, pattern, n=1, w=110, absolute=False):
    p = rel if absolute else os.path.join(REPO, rel)
    hits = []
    try:
        for i, line in enumerate(open(p, encoding="utf-8").read().split("\n"), 1):
            if re.search(pattern, line): hits.append((i, line))
    except FileNotFoundError:
        print(f"   [{tag}] DATEI FEHLT: {rel}"); FUND[tag] = "FEHLT"; return
    if not hits: print(f"   [{tag}] KEIN TREFFER: {rel} /{pattern}/"); FUND[tag] = "KEIN TREFFER"; return
    short = os.path.relpath(p, REPO) if not absolute else rel
    FUND[tag] = f"{short}:{hits[0][0]}"
    for i, line in hits[:n]:
        m = re.search(pattern, line); a = max(0, m.start() - 25)
        print(f"   [{tag}] {short}:{i}  | {line[a:a + w].strip()}")
R = RES
def pth(*a): return os.path.join(R, *a)

print(HDR); print("H466 (k696)  Gibt es im Bestand eine Regel, die zwischen getrennten diskreten Wahlen auswaehlt?  Teile A-D gemaess Vorab_H466.md (ohne Urteil)"); print(HDR)
print(f"Importzeit {time.time() - t_start:.0f} s; (N)-Tripel {len(TRIPS)}; kanonisch (e1,e2,e4); Baum delta_I = pi/12 = {np.degrees(DI):.4f} Grad; Re-Winkel DR = (pi/6 - phi)/2 = {DR:.6f}, DRp = (pi/6 + phi)/2 = {DRp:.6f}; Z3-Messzahl phi = {PHI}.")
N8 = [x[:8] for x in tN]
S3EL = [(e, j) for e in (+1, -1) for j in (0, 1, 2)]       # relatives Element (eps_R, j) bei eps_I = +1, s = +1: sigma_rel = eps_R
def name_el(e, j): return f"({'+' if e > 0 else '-'},j={j})"
def E0(J, Gam=1.0): return -math.sqrt(J * J + 4 * Gam * Gam)                    # H440-Form: H = -Gam (XI + IX) + J ZZ
def Wc(e, j, s=+1, d0=DR, d=DI, trip=tN, Op=G16): return Wsum(Re_f(e, j, s, d0, trip), Im_f(+1, d, trip), Op)

# ====================================================================================================================== Z  Aufbau-Kontrollen
print("\n" + HDR + "\nZ  Aufbau und Kontrollen (Reproduktion der Vorgaenger)\n" + HDR)
W0 = Wc(+1, 0)
print(f"Z1  W[G] fuer (eps_R = +1, j = 0, s = +1, d0 = DR, delta_I = pi/12), kanonisch: {W0.real:+.5f} {W0.imag:+.5f}i  (H462 C1: -0,02968 -1,49971i)  |W| = {abs(W0):.6f}")
Wm = [Wc(-1, j) for j in range(3)]
print(f"Z2  sigma_rel = -1: |W[G]| fuer j = 0, 1, 2: {[round(abs(w), 16) for w in Wm]} (H461/H462: 0)")
evs = np.sort(np.round(np.linalg.eigvals(G16).imag, 6)); print(f"Z3  Eigenwerte von G/i: {np.unique(evs, return_counts=True)[0].tolist()} mit Vielfachheiten {np.unique(evs, return_counts=True)[1].tolist()} (H247: +-3/2 einmal, +-1/2 siebenmal)")
E2 = sla.expm(2 * PI * G16); print(f"Z4  Holonomie exp(2 pi G) + 1: max |.| = {np.abs(E2 + np.eye(16)).max():.1e} (H247: S(2 pi) = -1)")
print(f"Z5  Cm = diag(1^8, -1^8): Cm G Cm + G = {np.abs(Cm @ G16 @ Cm + G16).max():.1e} (C G C = -G, H324); G = -L(e8)/2 - R(e8): {np.abs(G16 + 0.5 * L8 + R8).max():.1e}; [G, R(e8)] = {np.abs(G16 @ R8 - R8 @ G16).max():.1e}; [L(e8), R(e8)] = {np.abs(L8 @ R8 - R8 @ L8).max():.1e}")
Kf = np.diag([1.0] + [-1.0] * 7 + [-1.0] * 8)
print(f"Z6  volle Konjugation K = diag(1, -1^7, -1^8): K G K - (L(e8) + R(e8)/2) = {np.abs(Kf @ G16 @ Kf - (L8 + 0.5 * R8)).max():.1e} (H324: K G K = L(e8) + R(e8)/2, weder G noch -G)")
print("Fundstellen der Vorgaenger (Datei:Zeile, per Zeilensuche geprueft):")
cite("H460-Urteil", pth("psi_drehrichtung_h460", "Ergebnis_H460.md"), r"Urteil: widerlegt")
cite("H461-G1", pth("hand_g_orientierung_h461", "Ergebnis_H461.md"), r"Kernbefund \(G1\)")
cite("H462-W", pth("kopplung_w_h462", "Ergebnis_H462.md"), r"Zentraler Strukturbefund")
cite("H463-Urteil", pth("energiezweig_h463", "Ergebnis_H463.md"), r"Urteil: widerlegt")
cite("H464-Urteil", pth("woerterbuch_sektor_teilchen_h464", "Ergebnis_H464.md"), r"Urteil: widerlegt")
cite("H465-K3", pth("positive_energie_h465", "Ergebnis_H465.md"), r"K3 nicht erfüllt")
cite("H454-Bahn", pth("z5_zuordnung_h454", "Ergebnis_H454.md"), r"Bahn K_k = τᵏK₀")
cite("H455-Urteil", pth("t_null_sektor_transport_h455", "Ergebnis_H455.md"), r"Urteilsvorschlag \(Regel der Vorab-Notiz\): widerlegt")
cite("Seed-B4", "notes/research/Seed_Liste.md", r"^\| B4 \|")
cite("Seed-S4", "notes/research/Seed_Liste.md", r"^\| S4 \|")
cite("Seed-S6", "notes/research/Seed_Liste.md", r"^\| S6 \|")
cite("Seed-S10", "notes/research/Seed_Liste.md", r"^\| S10 \|")
cite("Seed-S11", "notes/research/Seed_Liste.md", r"^\| S11 \|")
cite("Seed-S3", "notes/research/Seed_Liste.md", r"^\| S3 \|")

# ====================================================================================================================== A  Matrix
print("\n" + HDR + "\nA  Matrix Mechanismus x Wahl.  Rechnungen A1 (M1) ... A6 (M6), danach Zusammenfassung der 36 Zellen.\n" + HDR)

# ---------------------------------------------------------------------------------------------------------------------- A1 / M1 Symmetrie
print("\nA1  M1 Symmetrie-Aequivalenz.  Bestandssymmetrien, gemeinsam auf Re und Im angewandt: A (G2-Automorphismus n1 <-> n2, [A,G] = [A,I] = [A,psi] = 0, H460), Cm (C: G -> -G, H324),")
print("    psi (Phase +2 pi/3 auf beiden).  Kontrollen (keine Bestandssymmetrie, weil sie nur einen Sektor drehen): A nur auf Re, Cm nur auf Re, psi nur auf Re.")
print("    Je Symmetrie: Bild der Felder als Element der Familie (eps_R, j, s) bzw. (eps_I, delta-Zweig, Versatz k) bestimmt (Mengenvergleich der drei Felder, Rest < 1e-9),")
print("    Aenderung von sigma_rel und j, und der Invarianten (|W[G]|, Im W, |S_K|).")
def set_dist(Fs, fam):
    best = 9.0
    for p in itertools.permutations(range(3)):
        best = min(best, max(float(np.abs(Fs[k] - fam[p[k]]).max()) for k in range(3)))
    return best
def re_labels(Fs, trip, d0s):
    out = []
    for e in (1, -1):
        for j in range(3):
            for s in (1, -1):
                for d0 in d0s:
                    if set_dist(Fs, Re_f(e, j, s, d0, trip)) < 1e-9: out.append((e, j, s))
    return sorted(set(out))
def im_labels(Fs, trip, ds):
    out = []
    for e in (1, -1):
        for sg in (1, -1):
            for k in range(3):
                d = sg * ds - 2 * PI * k / 3
                if set_dist(Fs, Im_f(e, d, trip)) < 1e-9: out.append((e, sg, k))
    return sorted(set(out))
def invs(Rf, If):
    SK = sum(kern_dir(sedmul(Rf[m], If[m]))[0] for m in range(3))
    w = Wsum(Rf, If, G16); return abs(w), w.imag, abs(SK)
AA = both(autom((N8[0], N8[1], N8[2]), (N8[0], N8[2], N8[1])))
SYM = {"A": lambda x: AA @ x, "Cm": lambda x: Cm @ x, "psi": lambda x: PSI @ x}
print("    kanonisches Tripel, delta_I = pi/12, d0 = DR; Spalte Bild: (eps_R', j', s') des Re-Sektors; Im-Bild: (eps_I', Zweig, Versatz k):")
sym_rows = []
for nm, T in SYM.items():
    for mode in ("beide", "nur Re"):
        for (e, j) in S3EL:
            Rf = Re_f(e, j, +1, DR, tN); If = Im_f(+1, DI, tN)
            Rt = [T(x) for x in Rf]; It = [T(x) for x in If] if mode == "beide" else If
            lr = re_labels(Rt, tN, (DR,)); li = im_labels(It, tN, DI)
            i0 = invs(Rf, If); i1 = invs(Rt, It)
            er = lr[0] if lr else None; ei = li[0] if li else None
            srel0 = e * 1; srel1 = (er[0] * ei[0]) if (er and ei) else None
            dj = None if not er else (er[1] - j) % 3
            sym_rows.append((nm, mode, e, j, er, ei, srel0, srel1, dj, i0, i1))
            print(f"    {nm:3s} {mode:6s} Re {name_el(e, j)} s=+ -> Re-Bild {er}, Im-Bild {ei}; sigma_rel {pm(srel0)} -> {pm(srel1) if srel1 else '--'}; Delta j = {dj}; |W| {i0[0]:.4f} -> {i1[0]:.4f}, ImW {i0[1]:+.4f} -> {i1[1]:+.4f}, |S_K| {i0[2]:.4f} -> {i1[2]:.4f}")
# Zusammenfassung: Bestandssymmetrien (beide): welche (sigma_rel, j) werden identifiziert?
print("    Auswertung (Bestandssymmetrien = Zeilen 'beide'; Bild ohne Familienelement = Zeile mit '--' wird gezaehlt, aber nicht identifiziert):")
orb_srel = set(); orb_j = set(); preserved = True; chg_srel = 0; chg_j = 0; n_both = 0
for (nm, mode, e, j, er, ei, s0, s1, dj, i0, i1) in sym_rows:
    if mode != "beide": continue
    n_both += 1
    if s1 is not None and s1 != s0: chg_srel += 1
    if dj not in (None, 0): chg_j += 1
    preserved &= (abs(i0[0] - i1[0]) < 1e-9 and abs(abs(i0[1]) - abs(i1[1])) < 1e-9 and abs(i0[2] - i1[2]) < 1e-9)
print(f"    {n_both} Zeilen 'beide' (3 Symmetrien x 6 Elemente): sigma_rel geaendert in {chg_srel}, j geaendert in {chg_j}; |W|, |Im W|, |S_K| erhalten in allen: {preserved}")
ctrl_srel = sum(1 for r in sym_rows if r[1] == "nur Re" and r[7] is not None and r[7] != r[6]); ctrl_w = max(abs(r[9][0] - r[10][0]) for r in sym_rows if r[1] == "nur Re")
print(f"    Kontrollen 'nur Re': sigma_rel geaendert in {ctrl_srel} von {sum(1 for r in sym_rows if r[1] == 'nur Re')} Zeilen, groesste Aenderung von |W| = {ctrl_w:.4f} (also keine Symmetrie des Gesamtsystems: |W| aendert sich)")
# Wirkung auf j ueber psi beide: j -> j + 1 bei gleichzeitigem Versatz des Im-Baums
print("    psi auf beiden: Re (eps_R, j) -> j + 1, Im-Baum delta -> delta - 2 pi/3 (Versatz k), W bleibt (|W|, Im W erhalten).  Dann gilt: j ist relativ zum Im-Anker (k = 0, delta_I = pi/12, S3/H430) definiert:")
orbit_len = 0
for k in range(3):
    If = [PSI @ x for x in Im_f(+1, DI, tN)]; Rf = [PSI @ x for x in Re_f(+1, 0, +1, DR, tN)]
    for _ in range(k): If = [PSI @ x for x in If]; Rf = [PSI @ x for x in Rf]
    li = im_labels(If, tN, DI); lr = re_labels(Rf, tN, (DR,))
    print(f"      psi^{k}: Re-Bild {lr[0] if lr else None}, Im-Bild {li[0] if li else None}, |W| {abs(Wsum(Rf, If, G16)):.4f}, arg W {np.degrees(np.angle(Wsum(Rf, If, G16))):+.3f} Grad")
print("    Folge A1: keine Bestandssymmetrie bildet sigma_rel = +1 auf -1 ab (0 von 9 Zeilen 'beide'); keine bildet j auf j' ab, ohne den Im-Anker mitzuverschieben (psi) oder s zu kehren (Cm: (j, s) -> (-j, -s)).")
print("    Orbits unter {A, Cm, psi}: sigma_rel: 2 Klassen (nicht aequivalent); (j, s): Cm identifiziert (j, +) mit (-j, -): bei festem s = +1 bleiben 3 Klassen.")

# ---------------------------------------------------------------------------------------------------------------------- A2 / M2 Abschluss
print("\nA2  M2 Abschluss/Konsistenz.  (a) Pruefgleichung [Y_e, Y_f] = lambda sigma_P (2G) Y_g im Sektor (H293, H460 B2), (b) Pruefgleichung ueber die Sektorgrenze (H461 G4: Y = cross(R_a, I_b)),")
print("    (c) Bahn K_k = tau^k K_0 (H430, H459), (d) Kantenstroeme.  Hier mit allen sechs relativen Elementen (eps_R, j) x s und neu mit der Klasse j.")
def pruef(Y): return loes(Y)
rows_a = []
for e in (1, -1):
    for j in range(3):
        for s in (1, -1):
            rows_a.append(((e, j, s), pruef(currents(Re_f(e, j, s, DI, tN)))))
print("    (a) im Re-Sektor, loesende sigma_P je (eps_R, j, s) [d0 = pi/12, kanonisch]:")
print("        " + "; ".join(f"{k}: {v}" for k, v in rows_a))
nsol_a = sum(1 for _, v in rows_a if v)
imrows = {e: pruef(currents(Im_f(e, DI, tN))) for e in (1, -1)}
print(f"        Im-Sektor eps_I = +1: {imrows[1]}; eps_I = -1: {imrows[-1]}.  Re-Faelle mit loesender sigma_P: {nsol_a} von {len(rows_a)}")
def crossY(Rf, If): return [cross(Rf[a], If[b]) for (a, b) in EDGES]
print("    (b) ueber die Sektorgrenze (Erweiterung der Pruefgleichung, neu gegenueber der Bestandsfassung), loesende sigma_P je (eps_R, j, s):")
rows_b = {}
for e in (1, -1):
    for j in range(3):
        for s in (1, -1):
            Y = crossY(Re_f(e, j, s, DI, tN), Im_f(+1, DI, tN)); rows_b[(e, j, s)] = (loes(Y), min(resid_Y(Y, q)[0] for q in (1, -1)))
for k, v in rows_b.items(): print(f"        (eps_R, j, s) = {k}: loest {v[0]}, kleinster Rest {v[1]:.4f}")
rows_bR = {}
for e in (1, -1):
    for j in range(3):
        Y = crossY(Re_f(e, j, 1, DR, tN), Im_f(+1, DI, tN)); rows_bR[(e, j)] = (loes(Y), min(resid_Y(Y, q)[0] for q in (1, -1)))
print("        Z01-Lesart (d0 = DR = (pi/6 - phi)/2 statt pi/12, s = +1): " + "; ".join(f"(eps_R, j) = {k}: loest {v[0]}, Rest {v[1]:.4f}" for k, v in rows_bR.items()))
print("        => die erweiterte Pruefgleichung gilt nur am Baumpunkt (gleiche Re- und Im-Phase, x = 0); bei x = phi (Z01) loest sie fuer keines der sechs Elemente (H455 T_b: Rest |cos 6 delta|).")
nb_pos = sum(1 for k, v in rows_b.items() if k[0] == +1 and v[0]); nb_neg = sum(1 for k, v in rows_b.items() if k[0] == -1 and v[0])
print(f"        Zaehlung: sigma_rel = +1: {nb_pos} von 6 (j, s) loesen; sigma_rel = -1: {nb_neg} von 6 loesen; j-Aufschluesselung bei sigma_rel = +1: {[sum(1 for k, v in rows_b.items() if k[0] == 1 and k[1] == jj and v[0]) for jj in range(3)]} (je 2 Werte von s)")
# alle Tripel
import collections
cnt_b = {+1: collections.Counter(), -1: collections.Counter()}
sub = TRIPS[::7]
for t in sub:
    for j in range(3):
        for e in (1, -1):
            Y = crossY(Re_f(e, j, +1, DI, t), Im_f(+1, DI, t)); cnt_b[e][(j, bool(loes(Y)))] += 1
print(f"        {len(sub)} Tripel (jedes 7.), s = +1, d0 = pi/12: sigma_rel = +1 (j, loest): {dict(cnt_b[1])}; sigma_rel = -1: {dict(cnt_b[-1])}")
# (c) Bahn: Rest des tau-Orbits gegen die Familie
print("    (c) Bahn: Rest der Bahn tau_(a,b)^k U_0 gegen die Im-Felder mit Etikett (H460 B1): tau = psi g (sigma = +1) und psi g^-1 (sigma = -1)")
g0 = gN
for (a, b) in ((1, 1), (1, -1)):
    F = orbit(tau_ab(a, b, g0), U0_of(DI, tN)); Uh = H293(DI, tN)
    print(f"        (a, b) = ({a:+d},{b:+d}): max Rest {max(mx(F[k], Uh[k]) for k in range(3)):.3e}")
print("        Re-Bahn: nur Reihenfolge g bestehen (H459 A1: 6,7e-16 gegen 1,50/1,73) -- wird unten zitiert.")
cite("H459-Bahn", pth("bahn_spiegel_h459", "Ergebnis_H459.md"), r"Re-Bahn|Reihenfolge g", n=1)
# (d) D4 Fano-Abschluss, D5 Gueltigkeitsbedingung: Zitate
print("    (e) Fundstellen M2 auf D4/D5/D6:")
cite("H416-F1", pth("selbststabilisierung_h416", "Ergebnis_H416.md"), r"Die einzige Zelle mit einer Wahl")
cite("H245-A", pth("z6_zweig_h245", "Ergebnis_H245_Z6_Zweig.md"), r"\| A \|")
cite("H245-B", pth("z6_zweig_h245", "Ergebnis_H245_Z6_Zweig.md"), r"\| B \|")
cite("H413-S11", pth("s3_s11_rand_h413", "Ergebnis_H413.md"), r"S11 bleibt eine eigene Setzung")
# D6: Hand in der Pruefgleichung (sigma_P absorbiert -G)
Gm_orig = n17["Gm"]
def loes_with(Gsign, Y):
    n17["Gm"] = Gsign * Gm_orig
    try: return loes(Y)
    finally: n17["Gm"] = Gm_orig
Yim = currents(Im_f(+1, DI, tN)); Yre = currents(Re_f(+1, 0, +1, DI, tN))
print(f"    M2 x D6: Pruefgleichung mit +G gegen -G (Gm -> -Gm in resid_Y), Im-Sektor eps_I = +1: loesende sigma_P (+G) {loes_with(+1, Yim)}, (-G) {loes_with(-1, Yim)}; Re (+,0,+): (+G) {loes_with(+1, Yre)}, (-G) {loes_with(-1, Yre)}")
print("        => die Hand von G wird in sigma_P absorbiert (sigma_P -> -sigma_P); die Pruefgleichung loest fuer beide Haende, sie waehlt die Hand nicht (Konvention, H405).")
# D4: assoziator
def assoc_norm(tr):
    a, b, c = (x[:8] for x in tr)
    f = lambda x, y: sedmul(np.concatenate([x, np.zeros(8)]), np.concatenate([y, np.zeros(8)]))[:8]
    return float(np.linalg.norm(f(f(a, b), c) - f(a, f(b, c))))
G3 = n17["G3"]; N3 = n17["N3"]
print(f"    M2/M3 x D4: Assoziator-Norm |[n0, n1, n2]| des Tripels: (N) kanonisch {assoc_norm(N3):.6f}, (G) {assoc_norm(G3):.6f}; alle 1344 (N)-Tripel: min {min(assoc_norm(t) for t in TRIPS):.6f}, max {max(assoc_norm(t) for t in TRIPS):.6f}")

# ---------------------------------------------------------------------------------------------------------------------- A3 / M3 Topologie
print("\nA3  M3 Topologie (ernsthaft).  A3a Z2-Holonomie, A3b Windungszahlen, A3c Hopf-Wert / Verschlingungszahl der G-Bahnen, A3d Z3-Ladung der Kopplung, A3e Z2 von Z6 (Gegenphase), A3f Assoziator.")
print("  A3a  Z2-Holonomie exp(2 pi G) = -1:")
Rf = Re_f(+1, 0, +1, DR, tN); If = Im_f(+1, DI, tN)
hol_rest = max(float(np.abs(E2 @ x + x).max()) for x in Rf + If)
print(f"       exp(2 pi G) x = -x fuer die Re- und Im-Felder: max Rest {hol_rest:.1e}; exp(-2 pi G) + 1: {np.abs(sla.expm(-2 * PI * G16) + np.eye(16)).max():.1e}; exp(4 pi G) - 1: {np.abs(sla.expm(4 * PI * G16) - np.eye(16)).max():.1e}")
Wref = Wsum(Rf, If, G16)
print(f"       Holonomie auf beiden Sektoren (R -> -R, I -> -I): W = {Wsum([-x for x in Rf], [-x for x in If], G16):.5f} gegen W = {Wref:.5f}: Rest {abs(Wsum([-x for x in Rf], [-x for x in If], G16) - Wref):.1e}; relative Holonomie Re/Im = (-1)(-1) = +1.")
print(f"       zum Vergleich nur ein Sektor (kein Bestandsvorgang): W(-R, I) = {Wsum([-x for x in Rf], If, G16):.5f} = -W (Rest {abs(Wsum([-x for x in Rf], If, G16) + Wref):.1e}).")
hol_all = []
for (e, j) in S3EL:
    Rq = Re_f(e, j, +1, DR, tN); hol_all.append(max(float(np.abs(E2 @ x + x).max()) for x in Rq))
print(f"       alle 6 relativen Elemente (eps_R, j): max Rest der Holonomie auf Re-Feldern {max(hol_all):.1e}  -> die Holonomie ist fuer jede Alternative von D1 und D2 dieselbe Zahl (-1); sie unterscheidet nichts.")
print("  A3b  Windungszahl der Phase um die Kopienschleife (m = 0 -> 1 -> 2 -> 0), Phase theta_m aus F_m = u(theta_m, n_m):")
def theta_of(F, n8):
    n = n8 / np.linalg.norm(n8); return math.atan2(float(F[8:] @ n), float(F[:8] @ n))
def wrap(x): return (x + PI) % (2 * PI) - PI
def winding(Fs):
    """Windungszahl der Phase um die Richtungsschleife n0 -> n1 -> n2 -> n0 (Feld nach Richtung geordnet, nicht nach Etikett)."""
    by = {}
    for F in Fs:
        k = int(np.argmax([abs(float(F[:8] @ (N8[i] / np.linalg.norm(N8[i])))) + abs(float(F[8:] @ (N8[i] / np.linalg.norm(N8[i])))) for i in range(3)]))
        by[k] = theta_of(F, N8[k])
    th = [by[k] for k in range(3)]
    return sum(wrap(th[(m + 1) % 3] - th[m]) for m in range(3)) / (2 * PI)
wI = {e: winding(Im_f(e, DI, tN)) for e in (1, -1)}
print(f"       Im-Sektor: w_I(eps_I = +1) = {wI[1]:+.6f}, w_I(-1) = {wI[-1]:+.6f}")
wtab = {}
for (e, j) in S3EL:
    wr = winding(Re_f(e, j, +1, DR, tN)); wtab[(e, j)] = wr
    print(f"       Re {name_el(e, j)}: w_R = {wr:+.6f}; w_R*w_I = {wr * wI[1]:+.6f} (= sigma_rel); w_R + w_I = {wr + wI[1]:+.3f}; w_R - w_I = {wr - wI[1]:+.3f}")
print(f"       j-Abhaengigkeit: w_R fuer j = 0, 1, 2 bei eps_R = +1: {[round(wtab[(1, jj)], 6) for jj in range(3)]} (gleich: j ist keine Windung, nur eine Gesamtphase); bei eps_R = -1: {[round(wtab[(-1, jj)], 6) for jj in range(3)]}")
wA = winding([AA @ x for x in Im_f(1, DI, tN)]); wAR = winding([AA @ x for x in Re_f(1, 0, 1, DR, tN)])
print(f"       A (n1 <-> n2) auf beiden Sektoren: w_I -> {wA:+.6f}, w_R -> {wAR:+.6f} (beide kehren sich um), Produkt w_R w_I = {wA * wAR:+.6f} bleibt +1.")
print("       Folge: die Windungszahl ist genau eps; w_R w_I = sigma_rel ist dieselbe Wahl in anderer Schreibweise.  Keine Windungsbedingung des Bestands ('Summe der Windungen = 0' oder 'alle gleich') ist im Bestand gesetzt;")
print("       'Summe 0' gaebe sigma_rel = -1 (gegen die Daten), 'Differenz 0' gaebe sigma_rel = +1: beide sind nur Umbenennungen von sigma_rel.")
print("  A3c  Hopf-Wert / Verschlingungszahl der G-Bahnen (gewichtete Hopf-Faserung der komplexen Ebene Kern + Richtung, komplexe Struktur I = +-R(e8), Fluss c h G):")
M_ = G16 + 0.31 * R8
w_, V_ = np.linalg.eig(M_)
def charges(Gop, Iop):
    """komplexe Struktur I = Iop (Eigenwert +i), Charge q = Eigenwert von Gop/i auf E_+ (Vielfachheiten)."""
    A = Gop + 0.31 * Iop; ev, V = np.linalg.eig(A)
    out = []
    for k in range(16):
        v = V[:, k]; v = v / np.linalg.norm(v)
        i_ev = (v.conj() @ Iop @ v).imag; g_ev = (v.conj() @ Gop @ v).imag
        if i_ev > 0.5: out.append(round(g_ev, 3))
    return sorted(out)
def link_number(q1, q2, N=900):
    """Gauss-Verschlingungszahl zweier Orbits (a e^{i q1 t}, b e^{i q2 t}) der gewichteten Hopf-Wirkung auf S^3 (stereographisch nach R^3)."""
    def curve(a, b, n):
        t = np.linspace(0, 2 * PI, n, endpoint=False); z1 = a * np.exp(1j * q1 * t); z2 = b * np.exp(1j * q2 * t)
        x1, x2, x3, x4 = z1.real, z1.imag, z2.real, z2.imag
        d = 1 - x4; return np.stack([x1 / d, x2 / d, x3 / d], 1)       # Projektion vom Punkt (0,0,0,1)
    c1 = curve(math.cos(0.5), math.sin(0.5), N); c2 = curve(math.cos(1.1), math.sin(1.1), N)
    d1 = np.roll(c1, -1, 0) - c1; d2 = np.roll(c2, -1, 0) - c2
    m1 = c1 + 0.5 * d1; m2 = c2 + 0.5 * d2
    r = m1[:, None, :] - m2[None, :, :]; nr = np.linalg.norm(r, axis=2) ** 3
    trip = np.einsum('ijk,ijk->ij', np.cross(d1[:, None, :], d2[None, :, :]), r)
    return float(np.sum(trip / nr) / (4 * PI))
CmR8Cm = Cm @ R8 @ Cm
print(f"       Cm R(e8) Cm = -R(e8): {np.abs(CmR8Cm + R8).max():.1e}; K R(e8) K = -L(e8): {np.abs(Kf @ R8 @ Kf + L8).max():.1e}; K L(e8) K = -R(e8): {np.abs(Kf @ L8 @ Kf + R8).max():.1e}")
LKT = {}
cases = [("G", G16, R8, "+R8"), ("G", G16, -R8, "-R8"), ("-G", -G16, R8, "+R8"), ("-G", -G16, -R8, "-R8"),
         ("C G C", Cm @ G16 @ Cm, Cm @ R8 @ Cm, "C R8 C"), ("K G K", Kf @ G16 @ Kf, Kf @ R8 @ Kf, "K R8 K = -L8"),
         ("G", G16, L8, "+L8"), ("G", G16, -L8, "-L8"), ("K G K", Kf @ G16 @ Kf, R8, "+R8"), ("K G K", Kf @ G16 @ Kf, -R8, "-R8")]
print("       Fluss, komplexe Struktur I -> Ladungen auf E_+ (alle gleichen Vorzeichens = positive Frequenz moeglich) und Gauss-Verschlingungszahl lk (N = 700, Diskretisierungsfehler ~3e-4):")
for nm, Gop, Iop, inm in cases:
    ch = charges(Gop, Iop); qk = [x for x in ch if abs(abs(x) - 1.5) < 1e-3]; qd = [x for x in ch if abs(abs(x) - 0.5) < 1e-3]
    uni = all(x < 0 for x in ch) or all(x > 0 for x in ch)
    lk = link_number(round(2 * qk[0]), round(2 * qd[0]), 700) if (qk and qd) else float("nan")
    LKT[(nm, inm)] = lk
    print(f"         {nm:6s} mit I = {inm:13s}: Kern {qk}, Richtungen {sorted(set(qd))} (x{len(qd)}); einheitliches Vorzeichen: {str(uni):5s}; lk = {lk:+.4f}")
print("       Folge: (1) Fuer die Struktur I = +-R(e8) (Einheit, S6/H404) ist die Spektralbedingung (alle Ladungen gleichen Vorzeichens) erfuellt, fuer I = +-L(e8) nicht (gemischte Vorzeichen).")
print("       (2) lk = +3 fuer G, -G und C G C (D3, Zeitvorzeichen); die Zeitvorzeichenwahl aendert den Hopf-Wert nicht.  (3) K G K mit I = +-R(e8) gibt -3: die Hand ist das Vorzeichen von lk (relativ zu I).")
print("       (4) Die globale Spiegelung (K G K, K R8 K = -L8) gibt wieder +3: die absolute Hand ist Konvention (H405), nur G relativ zu I ist ein Datum; und dieses ist durch S6 (I = R-Typ) und G = Erzeuger von D_theta (H345) festgelegt.")
print("  A3d  Z3-Ladung der Kopplung: relative Phase psi^a auf Re allein: W -> ?")
for a in (1, 2):
    for (e, j) in ((+1, 0), (-1, 0)):
        Rf_ = [np.linalg.matrix_power(PSI, a) @ x for x in Re_f(e, j, +1, DR, tN)]
        w1 = Wsum(Rf_, Im_f(+1, DI, tN), G16); w0 = Wc(e, j)
        print(f"       psi^{a} nur auf Re, Re {name_el(e, j)}: W' = {w1:.5f}, W = {w0:.5f}; |W'| = {abs(w1):.5f}; W'/W = {(w1 / w0 if abs(w0) > 1e-9 else float('nan')):.5f}")
print("       Eine relative Z3-Symmetrie (psi auf Re allein) verlangt W' = W und verbietet W fuer jedes j und jedes sigma_rel (W' = e^{-2 pi i a/3} W); die Regel 'W != 0 <=> gleicher Z3-Charakter' (H462) ist")
print("       also nur eine Auswahl, wenn die Kopplung als vorhanden gesetzt ist, nicht aus der Topologie.")
print("  A3e  Z2 von Z6 (Gegenphase, H245) und Holonomie (H247):")
dir_idx = [i for i in range(16) if i not in (0, 8)]
rp = rot(PI)
print(f"       rot(pi) + 1 auf den 14 Richtungen: {np.abs((rp + np.eye(16))[np.ix_(dir_idx, dir_idx)]).max():.1e}; auf der Kernebene (0, 8): rot(pi) = {np.round(np.diag(rp)[[0, 8]], 3).tolist()} (bleibt +1), exp(2 pi G) = {np.round(np.diag(E2)[[0, 8]], 3).tolist()}")
print(f"       Auf den Feldern (nur Richtungen) ist die Holonomie die Gegenphase theta -> theta + pi: u(theta + pi, q) = -u(theta, q): {np.abs(u(0.3 + PI, N8[0]) + u(0.3, N8[0])).max():.1e}; sie unterscheidet sich von rot(pi) nur auf dem Kern.")
from numpy.linalg import eigvalsh
def Cop_(d, g16): X = rot(d) @ g16; return np.eye(16) + (X + X.T) / math.sqrt(2)
sp0f = np.unique(np.round(np.linalg.eigvalsh((Cop_(DI, gN) + Cop_(DI, gN).T) / 2), 5)); sp1f = np.unique(np.round(np.linalg.eigvalsh((Cop_(DI + PI, gN) + Cop_(DI + PI, gN).T) / 2), 5))
print(f"       Massenoperator C(d) = 1 + (X + X^T)/sqrt2, X = rot(d) g (ein Sektor), vollstaendige Spektren: d = pi/12: {sp0f.tolist()}; d = pi/12 + pi: {sp1f.tolist()}")
print("       Die Holonomie wirkt als Konjugation und laesst C fest (S C S^-1 = C); die Gegenphase d -> d + pi ersetzt X durch -X (anderes Spektrum): die Holonomie ist NICHT die Gegenphase des Operators;")
print("       das Z2 von Z6 bleibt eine Zweigwahl, die in H245 durch Gueltigkeit (Wurzeln >= 0; N^ reell = S11) festgelegt ist.")
print("  A3f  Assoziator/Lage: topologisch (G2-invariant) ist 'Tripel assoziativ ja/nein' (Z2), es trennt (N) von (G), waehlt aber nicht (D4).")

print("  A3g  Ist sigma_rel oder j topologisch geschuetzt?  Stetige Verformung der Re-Phasen (Felder u(phi_m, n_m), alle normiert, nie singulaer):")
def Re_cont(eps, chi, d0=DR, trip=tN): return [u(2 * PI * eps * m / 3 - d0 + chi, trip[m]) for m in range(3)]
print("       Pfad 1 (j-Richtung): Gesamtphase chi von 0 bis 4 pi/3 (j = 0 -> 2 liegt auf dem Pfad bei chi = 0, 2 pi/3, 4 pi/3, mit Re_f(+1, j, +1, DR) = Re_cont(+1, 2 pi j/3)):")
print(f"         Kontrolle Re_f = Re_cont: {max(mx(Re_f(1, j, 1, DR, tN)[m], Re_cont(1, 2 * PI * j / 3)[m]) for j in range(3) for m in range(3)):.1e}")
for chi in np.linspace(0, 4 * PI / 3, 9):
    Rf = Re_cont(1, chi); w = Wsum(Rf, Im_f(1, DI, tN), G16); Yp = loes(crossY(Re_cont(1, chi, d0=DI), Im_f(1, DI, tN))); Yr = min(resid_Y(crossY(Re_cont(1, chi, d0=DI), Im_f(1, DI, tN)), q)[0] for q in (1, -1))
    print(f"         chi = {np.degrees(chi):7.2f} Grad: Windung {winding(Rf):+.0f}, |W| {abs(w):.4f}, arg W {np.degrees(np.angle(w)):+8.2f}, |Im W| {abs(w.imag):.4f}, ov {sum(float(a @ b) for a, b in zip(Rf, Im_f(1, DI, tN))):+.4f}, Pruefgleichung ueber die Grenze (d0 = pi/12): {Yp}, Rest {Yr:.4f}")
print("         => entlang des ganzen Pfads sind Windung (+1), |W| (3/2) und Holonomie konstant; j = 0, 1, 2 sind drei Punkte auf einem Kreis, keine getrennten topologischen Klassen.")
print("            Einzige chi-abhaengige Groesse des Bestands: die auf gemischte Stroeme erweiterte Pruefgleichung (nur am Baumpunkt d0 = pi/12): sie loest bei chi = 60 Grad * n mit sigma_P = (-1)^n und nicht dazwischen;")
print("            bei fester Hand (sigma_P = +1) bleibt chi in {0, 120, 240} Grad = Z3 (j = 0, 1, 2), die ungeraden Vielfachen von 60 Grad gehoeren zur anderen Hand (sigma_P = -1).  Das erklaert Z3, waehlt aber unter den drei j nicht.")
print("       Pfad 2 (sigma_rel-Richtung): Drehsinn eps(lambda) = 1 - 2 lambda, Phasen phi_m = 2 pi eps m/3 - d0 (T^3 zusammenhaengend):")
for lam in np.linspace(0, 1, 11):
    e_ = 1 - 2 * lam; Rf = Re_cont(e_, 0.0); w = Wsum(Rf, Im_f(1, DI, tN), G16)
    ovv = sum(float(a @ b) for a, b in zip(Rf, Im_f(1, DI, tN)))
    print(f"         lambda = {lam:.1f} (eps = {e_:+.1f}): Windung {winding(Rf):+.0f}, |W| {abs(w):.4f}, ov {ovv:+.4f}, E0(F4) = {E0(abs(ovv)):.4f}")
print("         => |W| und ov laufen stetig von (+,0) nach (-,0) (E0 steigt von -3,605 auf -2,000, kein Maximum dazwischen); die Windung springt nur dort, wo eine Phasendifferenz durch pi geht (Schnitt der Zaehlung, kein Feldsingular).")
print("         Der Bestand fixiert die Werte eps = +-1 und j in Z3 durch psi^3 = g^3 = 1 (Z3-Quantisierung der Kopien), nicht durch eine topologische Schranke zwischen ihnen.")

# ---------------------------------------------------------------------------------------------------------------------- A4 / M4 HC
print("\nA4  M4 Entscheidung am HC (S10, H324, H359): Ausgang 1/2 : 1/2, z ein Martingal, die Ausgaenge sind Zeitumkehr-Bilder (C).")
zs = np.linspace(-0.95, 0.95, 39); ms = (0.1, 0.5, 0.9)
mart = 0.0; half = 0.0
for m in ms:
    for z in zs:
        wp, wm_ = (1 + m * z) / 2, (1 - m * z) / 2
        mart = max(mart, abs(wp * (z + m) / (1 + m * z) + wm_ * (z - m) / (1 - m * z) - z));
    half = max(half, abs((1 + m * 0) / 2 - 0.5))
print(f"    Martingal E[z'] = z: max Rest {mart:.1e} ueber {len(zs) * len(ms)} Punkte (z, m); Gewicht bei z = 0: 1/2 : 1/2 (Abweichung {half:.1e}).")
print("    Wirkung der zwei Ausgaenge (Bilder unter Cm, A1): sigma_rel unveraendert, j -> -j bei s -> -s (Teil A1, Cm 'beide'); also hat der Ausgang keine Wirkung auf D1, D2 (bei festem s); er wechselt nur Vorzeichen von Zeit/Ladung (D3).")
cite("H324-1zu1", pth("stoss_entscheidung_h324", "Ergebnis_H324_Stoss_Entscheidung.md"), r"Hand und Zeitrichtung sind zwei")

# ---------------------------------------------------------------------------------------------------------------------- A5 / M5 Energie
print("\nA5  M5 Energie/Stabilitaet.  Energie waehlt nur innerhalb eines Hamiltonoperators (H465).  Hier trotzdem die j-aufgeloeste Kopplungsenergie fuer alle sechs Elemente (neu: H462 hat nur sigma_rel gezeigt):")
def forms(e, j, s=+1, d0=DR, d=DI):
    Rf = Re_f(e, j, s, d0, tN); If = Im_f(+1, d, tN); w = Wsum(Rf, If, G16)
    ov = sum(float(a @ b) for a, b in zip(Rf, If))
    return {"F1 |W|": abs(w), "F2 |ReW|": abs(w.real), "F3 |ImW|": abs(w.imag), "F4 |ov|": abs(ov)}, w
tab = {}
for (e, j) in S3EL:
    f, w = forms(e, j); tab[(e, j)] = (f, w)
    print(f"    {name_el(e, j)}: W = {w.real:+.4f} {w.imag:+.4f}i; " + "; ".join(f"{k} = {v:.4f}" for k, v in f.items()))
print("    Grundenergie E0 = -sqrt(J^2 + 4 Gam^2) (H440, Gam = 1; J = jeweilige Form); tiefstes Element je Form (Entartungen mit Toleranz 1e-9):")
data_el = (+1, 0); best = {}
for fk in ("F1 |W|", "F2 |ReW|", "F3 |ImW|", "F4 |ov|"):
    es = {el: E0(tab[el][0][fk]) for el in S3EL}; mn = min(es.values()); arg = [el for el, v in es.items() if v < mn + 1e-9]
    best[fk] = arg
    print(f"      {fk}: E0 = " + ", ".join(f"{name_el(*el)} {v:.5f}" for el, v in es.items()) + f"  -> tiefstes Element {[name_el(*a) for a in arg]}; Daten (+, j=0) {'getroffen' if data_el in arg and len(arg) == 1 else ('enthalten (Entartung)' if data_el in arg else 'verfehlt')}")
print("    Zweig positiver Energie (H443, Spinmittel 3:1, E++ - E++(J=0) = (3 d2(x) + d2(3x))/4 >= 0 mit x = J): hebt die Energie mit |J|, tiefstes Element = kleinste Form")
def dA_(M, x): d2 = lambda u_: u_ * u_ / (math.sqrt(M * M + u_ * u_) + M); return (3 * d2(x) + d2(3 * x)) / 4
for fk in ("F1 |W|", "F2 |ReW|", "F3 |ImW|", "F4 |ov|"):
    es = {el: dA_(2.0, tab[el][0][fk]) for el in S3EL}; mn = min(es.values()); arg = [el for el, v in es.items() if v < mn + 1e-9]
    print(f"      {fk}: tiefstes Element im Zweig ++ (M = 2): {[name_el(*a) for a in arg]}; Daten {'enthalten' if data_el in arg else 'verfehlt'}")
print("    Natuerliche hermitesche Kopplung: G ist antihermitesch bezueglich herm; der hermitesche Kopplungsoperator ist iG, Re<R, iG I> = -Im W (Form F3). Rechenprobe:")
a_, b_ = Re_f(1, 0, 1, DR, tN), Im_f(1, DI, tN)
print(f"      Re sum_m <R_m, (I G) I_m> mit der komplexen Struktur Imx (i G = Imx G auf dem Spann) = {sum(herm(a, Imx @ (G16 @ b)).real for a, b in zip(a_, b_)):+.5f} gegen Im W = {Wsum(a_, b_, G16).imag:+.5f} und Re W = {Wsum(a_, b_, G16).real:+.5f}")
print("    Kontinuierliche Relativphase chi (Josephson-artig, W -> e^{i chi} W): E1(chi) = -|W| cos(chi + arg W) ... Minimum bei chi = -arg W; Z3-Werte j = 0, 1, 2 bei arg W:")
for (e, j) in S3EL[:3]: print(f"      j = {j}: arg W = {np.degrees(np.angle(tab[(e, j)][1])):+.3f} Grad")
print("      Ohne Dissipation (H416, A6) wird kein Minimum angelaufen; chi ist unter dem gemeinsamen Fluss erhalten (A6).")

# ---------------------------------------------------------------------------------------------------------------------- A6 / M6 Fixpunkt
print("\nA6  M6 Selbstkonsistenz/Fixpunkt (H416: Selbststabilisierung widerlegt).  Gemeinsamer Fluss exp(t G) auf beiden Sektoren: Erhaltung von (|W|, arg W) fuer alle sechs Elemente:")
def flow(t): return rot(-t / 2.0)
dev = 0.0; fixed = 0
for (e, j) in S3EL:
    w0 = Wc(e, j); ok = True
    for t in (0.0, 0.7, 2.0, PI):
        F = flow(t); Rf = [F @ x for x in Re_f(e, j, +1, DR, tN)]; If = [F @ x for x in Im_f(+1, DI, tN)]
        w = Wsum(Rf, If, G16); dev = max(dev, abs(w - w0)); ok &= abs(w - w0) < 1e-9
    fixed += ok
print(f"    max |W(t) - W(0)| ueber 6 Elemente x 4 Zeiten: {dev:.1e}; als Fixpunkte des Flusses (|W|, arg W erhalten): {fixed} von 6 -> keine Alternative ist ausgezeichnet.")
print("    Linearisierung (H416): Fluss D_theta + cG reell antisymmetrisch, Multiplikatoren vom Betrag 1: kein Attraktor, daher keine Selbstwahl.")
Dth = G16 - G16.T; print(f"    Kontrolle: G reell antisymmetrisch: {np.abs(G16 + G16.T).max():.1e}; Eigenwerte rein imaginaer: max |Re| = {np.abs(np.linalg.eigvals(G16).real).max():.1e}")
# Gegenlaeufiger Fluss
Wg = [Wsum([flow(-t) @ x for x in Re_f(1, 0, 1, DR, tN)], [flow(t) @ x for x in Im_f(1, DI, tN)], G16) for t in (0.0, 0.7, 2.0)]
print(f"    gegenlaeufig (Re mit exp(-tG), Im mit exp(tG)): arg W = {[round(float(np.degrees(np.angle(w))), 3) for w in Wg]} (aendert sich: nur die Relativphase wandert; gemeinsame S6-Zeit haelt sie fest, H465 C).")

# ====================================================================================================================== Teil C Kopplungen
print("\n" + HDR + "\nC  Kopplungen zwischen Wahlen\n" + HDR)
print("C1  sigma_rel und t sind ein Objekt: (eps_R, j) <-> sigma(g) = eps g + t, ein Element von S3 (6).  |W[G]| je Klasse (kanonisch, 1344 Tripel, beide delta, beide Zweige d0):")
cls = {(e, j): [] for (e, j) in S3EL}
for t in TRIPS:
    for d in (DI, 0.3):
        for d0 in (DR, DRp):
            for (e, j) in S3EL: cls[(e, j)].append(abs(Wc(e, j, +1, d0, d, t)))
for (e, j) in S3EL: v = np.array(cls[(e, j)]); print(f"      {name_el(e, j)}: |W| min {v.min():.6f}, max {v.max():.6f} ({len(v)} Zeilen)")
print("    Struktur: Drehungen (eps_R = +1: t = 0, 1, 2) |W| = 3/2, Spiegelungen (eps_R = -1) |W| = 0: die Zahl der Fixpunkte von sigma als Zeichen ist nicht |W|, sondern |sum_m e^{2 pi i (sigma(m) - m)/3}|/2 (Z3-Charakter).")
print("    Das Element der Bahn-Wahl (H454): eps_R = -1 ist ausgeschlossen, wenn die Bahn K_k = tau^k K_0 in beiden Sektoren dieselbe Reihenfolge verlangt (H460: das ist dieselbe Orientierung, keine Herleitung).")
print("C2  sigma_rel an D3/D6: W[G] mit herm_c (komplexe Struktur c*Imx) und Operator h*G, alle vier Kombinationen (c, h): Re (eps_R = +1, j = 0) und Re (eps_R = -1):")
def herm_c(a, b, c): return complex(a @ b, c * ((Imx @ a) @ b))
for c in (+1, -1):
    for h in (+1, -1):
        w = sum(herm_c(a, h * (G16 @ b), c) for a, b in zip(Re_f(1, 0, 1, DR, tN), Im_f(1, DI, tN)))
        w2 = sum(herm_c(a, h * (G16 @ b), c) for a, b in zip(Re_f(-1, 0, 1, DR, tN), Im_f(1, DI, tN)))
        print(f"      c = {c:+d}, h = {h:+d}: W(sigma_rel = +1) = {w.real:+.5f} {w.imag:+.5f}i (|W| {abs(w):.4f}), W(sigma_rel = -1): |W| = {abs(w2):.1e}; sign(Im W) = {int(np.sign(w.imag)):+d}")
print("      => |W| und das Muster 3/2 gegen 0 haengen weder an c noch an h; nur das Vorzeichen von Im W haengt am Produkt c*h.  Hier ist h das Vorzeichen des Operators (G -> -G), nicht die Spiegelung K (Hand).")
print("      S6 (positive Frequenz): Fluss F = c G (D3: Vorzeichen von c), komplexe Struktur I = eta R(e8); die Frequenzen (Ladungen von F auf E_+) sind alle negativ (Konvention e^{-i omega t}, omega > 0) genau fuer eta = sign(c):")
for c in (+1, -1):
    sel = []
    for eta in (+1, -1):
        ch = charges(c * G16, eta * R8)
        if all(x < 0 for x in ch): sel.append(eta)
    print(f"      c = {c:+d}: eta mit positiver Frequenz {sel}; Fluss c G mit I = eta R(e8) ist das Cm-Bild von (-c) G mit (-eta) R(e8): {np.abs(Cm @ (c * G16) @ Cm - (-c) * G16).max():.1e}, {np.abs(Cm @ R8 @ Cm - (-R8)).max():.1e}")
print("      => S6 fixiert I = sign(c) R(e8) und damit je c genau eine Struktur; die beiden Faelle c = +-1 sind Bilder voneinander unter Cm (C: G -> -G, R8 -> -R8).  D3 (sign c) ist eine Konvention bis auf den Ausgang des HC (M4);")
print("         |W|, das Muster 3/2 gegen 0 und lk = +3 sind unabhaengig von c; nur sign(Im W) kehrt sich (Tabelle oben).  D6 (absolute Hand) ist die Wahl zwischen (G, R8) und seiner globalen Spiegelung (K G K, K R8 K): lk = +3 in beiden (A3c), also Konvention (H405).")
cite("H405-Kon", pth("hand_konvention_h405", "Ergebnis_H405.md"), r"absolute\*\* Hand ist Konvention", n=1)
cite("H426-Sym", pth("vorzeichen_c_h426", "Ergebnis_H426.md"), r"Symmetrie der Kette", n=1)
cite("H404-Einheit", pth("s6_s7_eine_wahl_h404", "Ergebnis_H404.md"), r"[Ee]indeutig", n=1)
cite("H247-Holonomie", pth("spin_lift_kreis_h247", "Ergebnis_H247_Spin_Lift_Kreis.md"), r"A2 Holonomie", n=1)
cite("H324-Martingal", pth("stoss_entscheidung_h324", "Ergebnis_H324_Stoss_Entscheidung.md"), r"Martingal", n=1)
cite("H430-Bahn", pth("versatz_woerterbuch_h430", "Ergebnis_H430.md"), r"Bahn", n=1)
print("C3  t an D4/D5 (S8-Lesart, Zweig im Re-Sektor): Fundstellen H455-H458")
cite("H455-S8", pth("t_null_sektor_transport_h455", "Ergebnis_H455.md"), r"Index \+ S8-Im: t = 0")
cite("H456-Ablesung", pth("s8_re_sektor_h456", "Ergebnis_H456.md"), r"Ablesung")
cite("H457-Setzung", pth("strom_feld_ablesung_h457", "Ergebnis_H457.md"), r"echte Setzung")
cite("H458-t2", pth("feld_lesart_t2_h458", "Ergebnis_H458.md"), r"t = 2")
cite("H459-Bahn", pth("bahn_spiegel_h459", "Ergebnis_H459.md"), r"g⁻¹")
print("    Zweig D5 und |W|/arg W: Re-Winkel DR (pi/6 - phi)/2 gegen DRp (pi/6 + phi)/2, kanonisch (eps_R = +1):")
for j in range(3):
    wa, wb = Wc(+1, j, +1, DR), Wc(+1, j, +1, DRp)
    print(f"      j = {j}: |W| {abs(wa):.5f} / {abs(wb):.5f}; arg W {np.degrees(np.angle(wa)):+.3f} / {np.degrees(np.angle(wb)):+.3f} Grad; Differenz {np.degrees(np.angle(wb / wa)):+.3f} Grad (= phi = {np.degrees(PHI):.3f} Grad)")
print("      => D5 (Zweig) aendert |W| nicht (sigma_rel unberuehrt) und verschiebt arg W um phi; die Klasse j (120-Grad-Raster) bleibt unterscheidbar, D5 und D2 koppeln nur ueber die Lage a(phi) = -a0 - edge x/2 (H454), nicht ueber |W|.")
def b2(d): return math.cos(d) * (math.cos(d) - math.sqrt(3) * math.sin(d)) / 2
print(f"      D5 und Gueltigkeit (H245 A): b^2(pi/6 - phi) = {b2(PI / 6 - PHI):+.4f}, b^2(pi/6 + phi) = {b2(PI / 6 + PHI):+.4f} (nur der Zweig pi/6 - phi ist reell; H245: +0,0350 gegen -0,0335); Spiegelung delta -> pi/3 - delta bildet die Zweige ineinander ab: {abs((PI / 3 - (PI / 6 - PHI)) - (PI / 6 + PHI)):.1e}")
print("C4  D4 an D1/D2: (G)-Tripel (G3 aus k517) gegen (N): W, S_K, Pruefgleichung ueber die Sektorgrenze")
for nm, tr in (("(N)", N3), ("(G)", G3)):
    res = []
    for (e, j) in S3EL:
        w = Wc(e, j, +1, DR, DI, tr); res.append(round(abs(w), 4))
    print(f"      {nm}: |W| fuer (eps_R, j) = {S3EL}: {res}")
print("      => D4 koppelt nicht an D1/D2 (|W| gleich); die Lage trennt (N)/(G) nur ueber den Assoziator und die Spektren (H416, S4).")

# ====================================================================================================================== Teil D Kontrollen
print("\n" + HDR + "\nD  Kontrollen\n" + HDR)
print("D1  H460: sigma in einem Sektor Konvention.  A bildet die sigma = +1-Felder des Im-Sektors auf die sigma = -1-Felder ab:")
Fp = orbit(tau_ab(1, 1, gN), U0_of(DI, tN)); Fm = orbit(tau_ab(1, -1, gN), U0_of(DI, tN))
print(f"    A F^(+,+)_k - F^(+,-)_k: max {max(mx(AA @ Fp[k], Fm[k]) for k in range(3)):.1e}; A g A^-1 = g^-1: {np.abs(AA @ gN @ AA.T - gN.T).max():.1e}; [A, G] = {np.abs(AA @ G16 - G16 @ AA).max():.1e}; Bahnrest sigma = -1 gegen H293-Felder: {max(mx(Fm[k], H293(DI, tN)[k]) for k in range(3)):.3f} (H460 B1: 0,966)")
print("D2  H454: Bahn schliesst eps = - aus (dieselbe Reihenfolge in beiden Sektoren): Re-Bahn nur aus H459 zitiert; Im-Seite oben (Rest 0 gegen 0,966).")
print("D3  H405: Hand von G Konvention: C G C = -G (Rest oben, Z5); Pruefgleichung absorbiert die Hand in sigma_P (A2 M2 x D6); |W|, |Im W| unabhaengig von h (C2).")
print("D4  H324: 1/2 : 1/2 und Martingal (A4).")
print("D5  Kontrolle H461: |W| unter gemeinsamem A (jedes 3. der 1344 Tripel, beide eps_R):")
mA = 0.0; mR = 0.0
for t in TRIPS[::3]:
    n8_ = [x[:8] for x in t]; A_ = both(autom((n8_[0], n8_[1], n8_[2]), (n8_[0], n8_[2], n8_[1])))
    for e in (1, -1):
        w0_ = Wsum(Re_f(e, 0, 1, DI, t), Im_f(1, DI, t), G16)
        w1_ = Wsum([A_ @ x for x in Re_f(e, 0, 1, DI, t)], [A_ @ x for x in Im_f(1, DI, t)], G16)
        mA = max(mA, abs(abs(w0_) - abs(w1_)))
print(f"    max ||W| - |W_A|| ueber {len(TRIPS[::3])} Tripel x 2: {mA:.1e} (H461: <= 2,2e-16 fuer gemeinsames A und Umbenennen)")


# ====================================================================================================================== Zusammenfassung der Matrix
print("\n" + HDR + "\nZ2  Matrix Mechanismus x Wahl (36 Zellen). Spalten: Urteil (wirkt / wirkt nicht / bedingt), Alternativen vorher -> nachher (physikalisch verschieden), verbucht/neu, Beleg.\n" + HDR)
srel_pos = [r for r in rows_b if r[0] == 1 and rows_b[r][0]]; srel_neg = [r for r in rows_b if r[0] == -1 and rows_b[r][0]]
def lk_(a, b): return f"{LKT[(a, b)]:+.2f}"
CELLS = [
 ("M1", "D1", "wirkt nicht", "2 -> 2", "verbucht (H460, H461 K1); Zeilen neu",
  f"{n_both} Symmetrie-Zeilen (A, Cm, psi beide), sigma_rel geaendert in {chg_srel}; Kontrolle 'nur Re': {ctrl_srel} von 18 aendern sigma_rel, aber |W| 1,5 -> 0,5/0 (keine Symmetrie)"),
 ("M1", "D2", "wirkt nicht", "3 -> 3", "verbucht (H455 T_a, H430); psi-Anker neu",
  "Cm: (j, s) -> (-j, -s), psi: j -> j+1 nur mit Anker-Versatz k; bei festem s = + und Anker k = 0 keine Identifizierung (|W|, arg W invariant, Zeilen oben)"),
 ("M1", "D3", "wirkt (Konvention)", "2 -> 1", "verbucht (H426, H404, S6)",
  "Cm bildet (c, I = c R8) auf (-c, -c R8) ab (Rest 0); |W|, lk gleich; nur sign(Im W) haengt an c"),
 ("M1", "D4", "wirkt nicht", "2 -> 2", "verbucht (H416 S4, H295)",
  f"Assoziator-Norm {assoc_norm(N3):.3f} gegen {assoc_norm(G3):.3f} (G2-invariant): keine Symmetrie bildet (N) auf (G) ab; alle 1344 (N)-Tripel gleich"),
 ("M1", "D5", "wirkt nicht", "2 -> 2", "verbucht (H245 A)",
  f"Spiegelung delta -> pi/3 - delta tauscht die Zweige, ist aber keine Symmetrie der Gueltigkeit: b^2 {b2(PI / 6 - PHI):+.4f} gegen {b2(PI / 6 + PHI):+.4f}"),
 ("M1", "D6", "wirkt (Konvention)", "2 -> 1", "verbucht (H405, S5 entfallen)",
  f"globale Spiegelung (K G K, K R8 K) gibt lk {lk_('K G K', 'K R8 K = -L8')} wie (G, R8) {lk_('G', '+R8')}; relativ zu I ist die Hand durch S6 + H345 festgelegt"),
 ("M2", "D1", "bedingt", "2 -> 1", "verbucht (H461 G4); j, s neu",
  f"Pruefgleichung im Sektor: {nsol_a} von {len(rows_a)} Re-Faellen loesen (beide eps_R); ueber die Grenze (Erweiterung): sigma_rel = +1 {len(srel_pos)} von 6, sigma_rel = -1 {len(srel_neg)} von 6; Erweiterung ist neue Regel"),
 ("M2", "D2", "wirkt nicht", "3 -> 3", "verbucht (H454 K3, H455); Z3-Quantisierung und j-Aufloesung neu",
  f"erweiterte Pruefgleichung (Baumpunkt) loest bei chi = 60 Grad n mit sigma_P = (-1)^n: bei fester Hand Z3; j-Aufschluesselung der loesenden (j, s) bei sigma_rel = +1: {[sum(1 for k in srel_pos if k[1] == jj) for jj in range(3)]}, 192 Tripel: alle j loesen; Bahn schliesst nur eps = -1 aus (Rest 0 gegen 0,966); bei x = phi (Z01) loest kein Element"),
 ("M2", "D3", "wirkt nicht", "2 -> 2", "verbucht (S6, H404)",
  "positive Frequenz legt I = sign(c) R(e8) fest (C2), nicht c selbst"),
 ("M2", "D4", "wirkt (gegen Daten)", "2 -> 1", "verbucht (H416 F1)",
  "Fano-Abschluss F1 waehlt (G), also gegen die Daten (nicht blind, H298)"),
 ("M2", "D5", "wirkt", "2 -> 1", "verbucht (H245 A/B, H413, S11)",
  "Im: Wurzeln >= 0 (herleitbar); Re: N^ reell = Setzung S11; b^2 nur bei pi/6 - phi reell"),
 ("M2", "D6", "wirkt nicht", "2 -> 2", "verbucht (H405)",
  "Pruefgleichung loest mit +G (sigma_P = +1) und -G (sigma_P = -1): die Hand wird in sigma_P absorbiert"),
 ("M3", "D1", "wirkt nicht", "2 -> 2", "neu (Rechnung); Windung = eps verbucht (H460)",
  f"Holonomie exp(2 pi G) = -1 gleich ({hol_rest:.0e}); Windung w_R w_I = sigma_rel (Umschreibung); Pfad 2: |W|, E0 stetig, kein topologischer Schutz; Z3-Neutralitaet (W != 0) nur bei gesetzter Kopplung"),
 ("M3", "D2", "wirkt nicht", "3 -> 3", "neu",
  "Windung, Holonomie, lk, |W| und Pruefgleichung ueber die Grenze entlang des j-Pfads (chi 0..4 pi/3) konstant: j ist ein Punkt auf einem Kreis, kein topologisches Merkmal"),
 ("M3", "D3", "wirkt nicht", "2 -> 2", "neu",
  f"Hopf-Wert lk = {lk_('G', '+R8')} (I = +R8), {lk_('G', '-R8')} (I = -R8), {lk_('-G', '+R8')} (-G): Zeitvorzeichen aendert ihn nicht"),
 ("M3", "D4", "wirkt nicht", "2 -> 2", "neu (Zahl), inhaltlich verbucht (S4)",
  "Assoziator (Z2-Klasse) trennt (N) von (G), waehlt nicht; |W|, Windung, Holonomie gleich fuer beide (C4)"),
 ("M3", "D5", "wirkt nicht", "2 -> 2", "neu",
  "Holonomie = Gegenphase theta + pi nur auf den Feldern, nicht als Operatorparameter: C(d) und C(d + pi) haben verschiedene Spektren; der Zweig bleibt M2"),
 ("M3", "D6", "wirkt nicht (stuetzt Konvention)", "2 -> 1", "neu",
  f"lk(G, R8) = {lk_('G', '+R8')}, lk(K G K, R8) = {lk_('K G K', '+R8')}: relative Hand ist Datum, absolute (globale Spiegelung {lk_('K G K', 'K R8 K = -L8')}) Konvention"),
 ("M4", "D1", "wirkt nicht", "2 -> 2", "verbucht (H324); Zeilen neu",
  "Ausgaenge 1/2 : 1/2 (Martingal, Rest 2e-16) sind Cm-Bilder; sigma_rel unter Cm erhalten (A1)"),
 ("M4", "D2", "wirkt nicht", "3 -> 3", "verbucht (H455 T_a)",
  "Cm: (j, s) -> (-j, -s), t = 0 <-> j = 0 bleibt"),
 ("M4", "D3", "wirkt (statistisch)", "2 -> Ausgang", "verbucht (H324, S10)",
  "der HC-Ausgang ist die Wahl sign(c) bzw. des Zweigs, 1/2 : 1/2, kein Grund fuer eine Seite"),
 ("M4", "D4", "wirkt nicht", "2 -> 2", "verbucht (H324: SÂ gerade)", "Lage unter Cm gerade (H324 Ergebnis Z. 38 ff.)"),
 ("M4", "D5", "wirkt nicht", "2 -> 2", "neu (nicht eigens gerechnet; aus A1 abgeleitet)", "Cm vertauscht die Zweige nicht (|W|, arg-W-Differenz phi unveraendert, C3)"),
 ("M4", "D6", "wirkt nicht", "2 -> 2", "verbucht (H324: Hand unter C gerade)", f"lk(C G C, R8) = {lk_('C G C', 'C R8 C')}"),
 ("M5", "D1", "bedingt", "2 -> 1 (Grundzustand, F3/F4)", "teils verbucht (H462 C1, H463, H465); j-aufgeloest neu",
  f"Grundzustand: sigma_rel = +1 tiefer (E0 -2,5/-3,6 gegen -2,0); Zweig ++ (H443): sigma_rel = -1 tiefer; Bestand nennt keinen Zweig fuer (Re, Im)"),
 ("M5", "D2", "bedingt", "3 -> 1 (F3, F4), 3 -> 1 (F2: j = 2), 3 -> 3 (F1)", "neu",
  "j-aufgeloeste Grundenergie: F4/F3 tiefstes Element (+, j = 0) allein, F2 (+, j = 2), F1 entartet; Form und Zweig nicht aus dem Bestand"),
 ("M5", "D3", "wirkt nicht", "2 -> 2", "verbucht (H465)", "Energie invariant unter Cm (|W|, |Im W|)"),
 ("M5", "D4", "wirkt nicht", "2 -> 2", "verbucht (H416 F1-F3)", "Funktionale gleich fuer beide (G ueber Abschluss F1 nur)"),
 ("M5", "D5", "wirkt nicht", "2 -> 2", "neu", "|W| = 1,5 fuer beide Zweige (C3); nur arg W verschiebt um phi"),
 ("M5", "D6", "wirkt nicht", "2 -> 2", "verbucht (H405)", "Spektren aller Q-Varianten gleich (H405)"),
 ("M6", "D1", "wirkt nicht", "2 -> 2", "verbucht (H416, H465 C); j neu",
  f"Fluss erhaelt (|W|, arg W): {fixed} von 6 Elementen Fixpunkt, max Abw. {dev:.0e}; Multiplikatoren Betrag 1"),
 ("M6", "D2", "wirkt nicht", "3 -> 3", "verbucht (H416); j neu", "dieselbe Rechnung: j ist unter dem gemeinsamen Fluss erhalten"),
 ("M6", "D3", "wirkt nicht", "2 -> 2", "verbucht (H416, H324)", "kein Attraktor, keine spontane Brechung"),
 ("M6", "D4", "wirkt nicht", "2 -> 2", "verbucht (H416: neutral stabil, F1 waehlt (G))", "siehe H416 Teil A"),
 ("M6", "D5", "wirkt nicht", "2 -> 2", "verbucht (H416 F1-F3)", "gleich fuer beide Zweige"),
 ("M6", "D6", "wirkt nicht", "2 -> 2", "verbucht (H405, H416)", "Hand Konvention"),
]
print(f"{'Zelle':8s} | {'Urteil':30s} | {'vorher -> nachher':36s} | {'Status':58s} | Beleg")
for (m, d, v, a, st, ev) in CELLS: print(f"{m + ' x ' + d:8s} | {v:30s} | {a:36s} | {st:58s} | {ev}")
from collections import Counter as _C
cv = _C(v.split(" (")[0] for (_, _, v, _, _, _) in CELLS); cst = _C(("neu" if st.startswith("neu") else "verbucht") for (_, _, _, _, st, _) in CELLS)
print(f"Zaehlung: {dict(cv)}; Status: {dict(cst)}; Zellen D1/D2 (12): " + str(_C(v.split(' (')[0] for (_, d, v, _, _, _) in CELLS if d in ('D1', 'D2'))))

print(f"\nLaufzeit {time.time() - t_start:.0f} s.")
print("\nFUNDSTELLEN (geprueft):")
for k, v in FUND.items(): print(f"  {k:14s} {v}")
