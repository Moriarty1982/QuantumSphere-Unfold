"""k462 (Test H245): Z6 = Z3 x Z2 (Z2 = Gegenphase) und das Zweigvorzeichen.
Vorab Vorab_H245_Z6_Zweig.md (d9ab279). Maschinerie k370 unveraendert. Aufruf aus diesem Ordner: python3 k462_test_h245.py > k462_out.txt
"""
import itertools
import numpy as np

src = open("../mischung_h174/k370_test_h174.py").read().split('print("== Kontrolle')[0]
ns = {}; exec(src, ns)
T, Nhat, X_LEP, DSTAR = ns["T"], ns["Nhat"], ns["X_LEP"], ns["DSTAR"]
P = np.pi
w = np.exp(2j * P / 3)


def roots(d): return np.array([1 + np.sqrt(2) * np.cos(d + 2 * P * k / 3) for k in range(3)])


def fund(d):  # Spektralklasse: d -> -d, d -> d + 2pi/3; Fundamentalbereich [0, pi/3]
    d = d % (2 * P / 3); return 2 * P / 3 - d if d > P / 3 else d


def b2(d):  # wie Nhat in k370, aber ohne Klemmen
    l = sorted(roots(d), key=abs); c = l[0] - 1; return ((l[1] - l[2]) ** 2 - c ** 2) / 8


def koide_abs(d): r = abs(roots(d)); return (r ** 2).sum() / r.sum() ** 2


BR = {"Im": lambda f: {"Daten": P / 12 - f, "anderer": P / 4 + f}, "Re": lambda f: {"Daten": P / 6 - f, "anderer": P / 6 + f}}
print("=" * 96)
print("H245 (k462)  Z6 = Z3 x Z2 und das Zweigvorzeichen")
print("=" * 96)
print(f"Kontrolle: k370 DSTAR = pi/12 - x: {np.isclose(DSTAR, P/12 - X_LEP)};  Nhat(pi/6 - x) b = {Nhat(P/6 - X_LEP, 1)[0,1]:.6f}, sqrt(b2) = {np.sqrt(b2(P/6 - X_LEP)):.6f}")
ds = np.linspace(0, P / 3, 30001)
print("\nA (nicht blind): b^2 >= 0 im Fundamentalbereich")
okA = ds[np.array([b2(d) >= -1e-14 for d in ds])]
print(f"  b^2 >= 0 auf [{okA.min():.6f}, {okA.max():.6f}];  pi/6 = {P/6:.6f};  zusammenhaengend: {np.allclose(np.diff(okA), ds[1]-ds[0])}")
print("\nB (nicht blind): alle Wurzeln r_k >= 0 im Fundamentalbereich")
okB = ds[np.array([roots(d).min() >= -1e-14 for d in ds])]
print(f"  r_k >= 0 auf [{okB.min():.6f}, {okB.max():.6f}];  pi/12 = {P/12:.6f};  zusammenhaengend: {np.allclose(np.diff(okB), ds[1]-ds[0])}")
print("  Bei pi/12 verschwindet eine Wurzel:", np.round(roots(P / 12), 12), "(leichtestes Teilchen masselos am Rand)")

adm = {"Im": lambda d: roots(d).min() >= 0, "Re": lambda d: b2(d) >= 0}
print("\nC (nicht blind): zulaessige Zweige je Sektor (Im: Wurzeln >= 0; Re: N-hat reell)")
fs = np.round(np.concatenate([np.linspace(-0.06, -0.01, 6), np.linspace(0.01, 0.06, 6), [X_LEP]]), 10)
okC_pos, okC_neg = True, True
for f in fs:
    row = []
    for s in ("Im", "Re"):
        a = [n for n, d in BR[s](f).items() if adm[s](fund(d))]
        row.append(a)
    if f > 0 and not (row[0] == ["Daten"] and row[1] == ["Daten"]): okC_pos = False
    if f < 0 and row[0] != []: okC_neg = False
    tag = " (x)" if np.isclose(f, X_LEP) else ""
    print(f"  phi = {f:+.4f}{tag}: Im zulaessig {row[0]}, Re zulaessig {row[1]};  cos3d Daten Im/Re = {np.cos(3*fund(BR['Im'](f)['Daten'])):+.4f}/{np.cos(3*fund(BR['Re'](f)['Daten'])):+.4f}")
print(f"  phi > 0: genau Datenzweige in beiden Sektoren: {okC_pos};  phi < 0: Im ohne zulaessigen Zweig: {okC_neg}")
print("  Nur Bericht, verworfener Im-Zweig bei phi = x: Wurzeln", np.round(roots(fund(P/4 + X_LEP)), 6),
      f"Koide mit |r| = {koide_abs(fund(P/4 + X_LEP)):.6f} (Datenzweig {koide_abs(fund(P/12 - X_LEP)):.6f}, Messwert-Lesart 2/3)")
print("  Nur Bericht, Re-Zweige bei phi = x: Wurzeln Daten", np.round(roots(fund(P/6 - X_LEP)), 6), " anderer", np.round(roots(fund(P/6 + X_LEP)), 6),
      f"; b^2 Daten {b2(fund(P/6 - X_LEP)):+.6f}, anderer {b2(fund(P/6 + X_LEP)):+.6f}")

print("\nZ2 = Spiegelung delta -> pi/3 - delta (= delta + pi/3 bis auf Klasse):")
for d in (0.1, 0.2, P / 12, P / 6):
    print(f"  d = {d:.4f}: cos3d = {np.cos(3*d):+.6f}, gespiegelt {np.cos(3*fund(d + P/3)):+.6f};  fund(d + pi/3) = {fund(d + P/3):.6f}, pi/3 - d = {P/3 - d:.6f}")
print("  Wurzeln unter d -> d + pi/3: r -> 2 - r (umsortiert):",
      np.allclose(np.sort(roots(0.2 + P / 3)), np.sort(2 - roots(0.2))), " => Positivitaet ist nicht spiegelinvariant, sie bricht das Z2")

print("\nD (nicht blind): J = Sektortausch (d, phi) -> (-d, pi/4 - phi)")
okD = True
for f in (0.01, 0.03, X_LEP, 0.06):
    for n in ("Daten", "anderer"):
        dIm = BR["Im"](f)[n]; dRe = BR["Re"](P / 4 - f)[n]
        same = np.isclose(fund(-dIm), fund(dRe)); inv = np.isclose(np.cos(3 * dIm), np.cos(-3 * dIm))
        okD &= same and inv
    print(f"  phi = {f:.4f}: J(Im Daten) = Re Daten bei pi/4 - phi: {np.isclose(fund(-BR['Im'](f)['Daten']), fund(BR['Re'](P/4-f)['Daten']))};"
          f" J(Im anderer) = Re anderer: {np.isclose(fund(-BR['Im'](f)['anderer']), fund(BR['Re'](P/4-f)['anderer']))}")
print(f"  J bildet Zweig auf gleichnamigen Zweig ab und laesst cos3d invariant: {okD}  => J traegt das Vorzeichen weiter, legt es nicht fest")

print("\nE (blind): Zufallskontrolle ueber 128 Bedingungsregeln")
pats = list(itertools.product([1, -1], repeat=3))
def rule_ok(sd, d, pat, real=False):
    r = np.sort(roots(d)); return all(np.sign(r) == np.array(pat)) and (b2(d) >= 0 if real else True)
hits = []; fpos = np.linspace(0.01, 0.06, 26); fneg = -fpos
for pi_ in pats:
    for pr in pats:
        for real in (False, True):
            good = True
            for f in fpos:
                aI = [n for n, d in BR["Im"](f).items() if rule_ok("Im", fund(d), pi_)]
                aR = [n for n, d in BR["Re"](f).items() if rule_ok("Re", fund(d), pr, real)]
                if aI != ["Daten"] or aR != ["Daten"]: good = False; break
            if good:
                for f in fneg:
                    aI = [n for n, d in BR["Im"](f).items() if rule_ok("Im", fund(d), pi_)]
                    aR = [n for n, d in BR["Re"](f).items() if rule_ok("Re", fund(d), pr, real)]
                    if aI and aR: good = False; break
            if good: hits.append((pi_, pr, real))
print(f"  Regeln: {len(pats)*len(pats)*2};  waehlen Datenzweige und schliessen phi < 0 aus: {len(hits)};  Anteil {len(hits)/128:.4f}")
for h in hits: print(f"    Im-Muster {h[0]}, Re-Muster {h[1]}, N-hat reell: {h[2]}")
print(f"  Regel H245 (Im (+,+,+), Re (-,+,+) + reell) darunter: {((1,1,1),(-1,1,1),True) in hits}")

print("\nF (nicht blind, H244): Belegungen unter Z2")
D = np.diag([1, -1, 1]); ev, V = np.linalg.eig(T); tk = [V[:, np.argmin(abs(ev - w**k))] for k in range(3)]; Tb = np.column_stack([v/np.linalg.norm(v) for v in tk])
for nm, z in (("(1,0,1) in Phase = v0", [1, 0, 1]), ("(1,0,-1) gegenphasig", [1, 0, -1])):
    z = np.array(z, float) / np.sqrt(2); a = abs(Tb.conj().T @ (D @ z)) ** 2; print(f"  {nm}: {np.round(a, 6)}")
print("\n" + "=" * 96)
print(f"A: [0, pi/6] {np.isclose(okA.max(), P/6, atol=2e-4)};  B: [0, pi/12] {np.isclose(okB.max(), P/12, atol=2e-4)};  C phi>0: {okC_pos};  C phi<0 ausgeschlossen: {okC_neg};  D: {okD};  E Anteil {len(hits)/128:.4f}")
