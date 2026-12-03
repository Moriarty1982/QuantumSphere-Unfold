"""H403 k631, Teil C (blind, rechnend): Was liefert Lesart (II) (M = L(e8)*G bzw. R(e8)*G auf S = Kern + drei Generationsebenen) an Groessen,
die als Ersatz fuer die Sondengroessen des W-Punkts (Gewichte 1/4,1/4,1/2; chi = sqrt2 g; z = 3g; Kern-45 Grad) in Frage kommen?  OHNE Urteil.
Aufruf: python3 k631_test_h403.py > k631_out.txt   (Pfade relativ; nur numpy, Standardbibliothek).
Definitionen wie k628/k630: Sedenionen (Cayley-Dickson), L8 = L(e8), R8 = R(e8), G = -L8/2 - R8; S = span{e0,e8 | e1,e9 | e2,e10 | e4,e12}
(Kern + drei Richtungsebenen, Lage N), komplex gelesen mit i := L8: Kern 1 komplexe Dimension, je Generationsebene 1."""
import itertools
from fractions import Fraction
import numpy as np
np.set_printoptions(linewidth=200, suppress=True, precision=6)

def conj(x):
    y = -x.copy(); y[0] = x[0]; return y
def mul_rek(x, y):
    n = len(x)
    if n == 1: return x * y
    h = n // 2; a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul_rek(a, c) - mul_rek(conj(d), b), mul_rek(d, a) + mul_rek(b, conj(c))])
def basis(i):
    v = np.zeros(16); v[i] = 1.0; return v
e = [basis(i) for i in range(16)]
L8 = np.array([mul_rek(e[8], e[i]) for i in range(16)]).T
R8 = np.array([mul_rek(e[i], e[8]) for i in range(16)]).T
G = -0.5 * L8 - R8
C = np.diag([1.0] * 8 + [-1.0] * 8); JB = L8 @ C
IDX = [0, 8, 1, 9, 2, 10, 4, 12]
Bm = np.zeros((8, 16))
for r, i in enumerate(IDX): Bm[r, i] = 1.0
def S(T): return Bm @ T @ Bm.T
KI, DI = [0, 1], [2, 3, 4, 5, 6, 7]
def sp(A): return np.sort(np.linalg.eigvals(A).real) if np.allclose(A, A.T) else np.sort_complex(np.linalg.eigvals(A))
def f(x): return "[" + ", ".join(f"{t:+.4f}" for t in x) + "]"
def mix(T): return np.linalg.norm(T[np.ix_(KI, DI)]) + np.linalg.norm(T[np.ix_(DI, KI)])

ML, MR = S(L8 @ G), S(R8 @ G)
print("=" * 110); print("H403 (k631) Teil C: Lesart (II) auf S = Kern + 3 Generationsebenen, Python (numpy)"); print("=" * 110)
for nm, M in (("M_L = L8*G", ML), ("M_R = R8*G", MR)):
    sym = np.allclose(M, M.T)
    print(f"\n--- {nm} auf S (8 reell = 4 komplex) ---")
    print(f"symmetrisch: {sym}; Spektrum (reell, je 2 fuer komplex): {f(sp(M))}")
    print(f"M|Kern = {np.round(M[np.ix_(KI,KI)],6).tolist()}, M|Richtungen diag = {np.unique(np.round(np.diag(M)[2:],6)).tolist()}, Kern<->Richtungen Mischblock = {mix(M):.1e}")
    tk, td = np.trace(M[np.ix_(KI, KI)]), np.trace(M[np.ix_(DI, DI)])
    print(f"Blockspuren (reell): Kern {tk:+.4f}, Richtungen {td:+.4f}, Gesamtspur {tk+td:+.4f}; Mittelwerte je reeller Dimension: Kern {tk/2:+.4f}, Richtungen {td/6:+.4f}")
    print(f"Quotient Kern:Richtungen der Eigenwerte (Mittelwert): signiert {tk/2/(td/6):+.4f}, unsigniert {abs(tk/2)/abs(td/6):.4f}; Verhaeltnis der Blockspuren Kern:Richtungen: {tk/td:+.4f}")
    print(f"Singulaerwerte: {f(np.sort(np.linalg.svd(M, compute_uv=False)))}; Verhaeltnis groesster:kleinster: {np.linalg.svd(M, compute_uv=False).max()/np.linalg.svd(M, compute_uv=False).min():.4f}")

print("\n##### C1: Kernanteil des 3-Eigenvektors (M_L) #####")
w, V = np.linalg.eigh(ML)
i3 = [k for k in range(8) if abs(w[k] - 1.5) < 1e-9]
Pk = np.zeros((8, 8)); Pk[KI, KI] = 1.0
print(f"Eigenraum zu 3/2: Dimension {len(i3)}; Kernanteil ||P_Kern v||^2 je Basisvektor: {[round(float(np.linalg.norm(Pk@V[:,k])**2),6) for k in i3]}; jeder Vektor des Raums hat Kernanteil 1 (Projektor-Rest {np.linalg.norm(Pk@V[:,i3]@V[:,i3].T - V[:,i3]@V[:,i3].T):.1e})")
for ang, nm in ((0, "e0"), (45, "45 Grad (e0+e8)/sqrt2 = J_B-Eigenvektor +1"), (135, "135 Grad (e0-e8)/sqrt2 = J_B-Eigenvektor -1"), (30, "30 Grad")):
    v = np.zeros(8); v[0], v[1] = np.cos(np.radians(ang)), np.sin(np.radians(ang))
    print(f"  Kernrichtung {nm}: <v|M_L|v> = {v@ML@v:+.4f}, Rest ||M v - lambda v|| = {np.linalg.norm(ML@v-(v@ML@v)*v):.1e}")
print("  => Der Eigenraum ist der ganze Kern (Dimension 2, 1 komplex); jede Kernrichtung ist Eigenvektor, 45 Grad ist nicht ausgezeichnet (U(1)-Entartung); J_B waehlt 45/135 Grad nur ueber den Spiegel, nicht ueber M.")

print("\n##### C2: Gewichte bei Projektion auf eine Kernrichtung u + drei Generationsrichtungen g1,g2,g3 #####")
u = np.zeros(8); u[0] = 1.0
gens = []
for (a, b_) in ((2, 3), (4, 5), (6, 7)):
    g_ = np.zeros(8); g_[a] = 1.0; gens.append(g_)
Bv = np.array([u] + gens)
Mv = Bv @ ML @ Bv.T
print(f"M_L auf (u,g1,g2,g3): diag {np.round(np.diag(Mv),6).tolist()}, Offdiag-Norm {np.linalg.norm(Mv-np.diag(np.diag(Mv))):.1e}")
c = Bv.sum(0) / 2
print(f"Gleichvektor c = (u+g1+g2+g3)/2: Gewichte {np.round((Bv@c)**2,6).tolist()}; <c|M|c> = {c@ML@c:+.4f}; Gewicht im 3-Eigenraum {np.linalg.norm(Pk@c)**2:.4f}; Gewicht im -1/2-Raum {1-np.linalg.norm(Pk@c)**2:.4f}")
print("Natuerliche Gewichtssaetze ohne Wahl (4 komplexe Moden: Kern, g1, g2, g3):")
lam = np.array([1.5, -0.5, -0.5, -0.5])
sets = {"Dimensionsanteil": np.ones(4) / 4, "|lambda| / sum|lambda|": np.abs(lam) / np.abs(lam).sum(), "lambda^2 / sum lambda^2": lam**2 / (lam**2).sum()}
for nm, ws in sets.items():
    print(f"  {nm}: {np.round(ws,6).tolist()}  = {[str(Fraction(float(x)).limit_denominator(100)) for x in ws]}; Kern gegen Summe der Richtungen: {Fraction(float(ws[0])).limit_denominator(100)} : {Fraction(float(ws[1:].sum())).limit_denominator(100)}")
target = sorted([0.25, 0.25, 0.5])
def merged(ws):
    out = []
    for pair in itertools.combinations(range(4), 2):
        rest = [k for k in range(4) if k not in pair]
        out.append((pair, sorted([ws[pair[0]] + ws[pair[1]]] + [ws[k] for k in rest])))
    return out
for nm, ws in sets.items():
    hits = [(p, np.round(m, 4).tolist()) for p, m in merged(ws) if np.allclose(m, target)]
    print(f"  {nm}: Zusammenlegen EINES Paares (6 Moeglichkeiten) gibt (1/4,1/4,1/2) in {len(hits)} Faellen: {hits}")
print("  (Paar (1,2),(1,3),(2,3) = zwei Generationen; (0,k) = Kern + eine Generation. Jede Paarwahl ist eine Wahl; sie bricht die Gleichstellung der Generationen.)")
print("  Ohne Zusammenlegen sind die Gewichte (II) vierstellig: Dimensionsanteil (1/4,1/4,1/4,1/4); (1/4,1/4,1/2) ist dreistellig.")
# Kern gegen Summe der Richtungen als Zweikanal
print("  Zweikanal 'Kern : Summe der Richtungen' (Dimension 1 : 3 komplex): Dimensionsanteile 1/4 : 3/4; |lambda|-Gewichte 1/2 : 1/2 (Blockspuren 3 : -3, spurfrei); lambda^2-Gewichte 3/4 : 1/4.")

print("\n##### C3: Quotient fuer L und R, signiert/unsigniert #####")
for nm, M in (("L", ML), ("R", MR)):
    kern = M[0, 0]; dirs = np.unique(np.round(np.diag(M)[2:], 6))
    print(f"  {nm}: Kern {kern:+.4f}, Richtungen {dirs.tolist()}; signierter Quotient Kern/Richtungen = {kern/dirs[0]:+.4f}; unsigniert {abs(kern/dirs[0]):.4f}; Gesamtspur {np.trace(M):+.4f} ({'spurfrei' if abs(np.trace(M))<1e-9 else 'nicht spurfrei'})")
Gs = S(G)
print(f"  zum Vergleich G auf S (antisymmetrisch): G|Kern = -3/2 L8|Kern, G|Richtungen = +1/2 L8|Richtungen: Faktoren -3/2 : +1/2 -> -3 (L-Hand); in der R-Hand ergibt R8*G die Faktoren +3/2 : +1/2 -> +3")
print(f"  Verschiebung beider Faktoren um s (G + s*1 ist kein Erzeuger): nur der unsignierte Betrag 3 ist von L/R unabhaengig, das Vorzeichen haengt an L gegen R.")

print("\n##### C4: Zweikanal-Ablesung Kern gegen Summe der Richtungen, Schur-Bedingung #####")
Hk = ML[np.ix_(KI, KI)]; Hd = ML[np.ix_(DI, DI)]; Hkd = ML[np.ix_(KI, DI)]
print(f"  Kopplungsblock Kern<->Richtungen in M_L: ||H_kd|| = {np.linalg.norm(Hkd):.1e}; auch L8, R8, G, C, J_B, J_L, M_R: " + ", ".join(f"{n} {mix(S(T)):.1e}" for n, T in (("L8", L8), ("R8", R8), ("G", G), ("C", C), ("J_B", JB), ("M_R", R8 @ G))))
for zz in (3.0, 3.0 * 0.5, 2.0):
    sch = Hkd @ np.linalg.inv(zz * np.eye(6) - Hd) @ Hkd.T
    print(f"  Schur-Term der Richtungen auf den Kern bei z = {zz}: {np.round(sch,6).tolist()}  (verlangt: v^2/(z - eps) = 2g > 0; hier 0)")
print("  Dreisonden-Eigenwert (H = {{0,g,g},{g,0,g},{g,g,eps}}, z = 3g genau bei eps = 2g): in (II) gibt es keine Diagonalenergie eps und keine Kopplung g zwischen Kern und Richtungen -> nicht ausdrueckbar.")
print("  z = 3g als Eigenwert: W = 2g*M hat auf dem Kern den Eigenwert 3g (g = halbe Skala von M, in (II) frei); dass g zugleich die direkte Sondenkopplung ist (Lesart (I)), folgt nicht.")
print("  Die Streckung g ist in (II) eine freie Skala (G + s*1 ist kein Erzeuger, Spektrum nur bis auf den Faktor festgelegt); z = 3g ist daher nur das Verhaeltnis 3, kein Arbeitspunkt relativ zu einer zweiten Groesse.")

print("\n##### C5: chi = sqrt2 g und Richtung 45 Grad #####")
print("  chi/g = sqrt2 ist in (I) das Verhaeltnis Dreier-Kopplung : direkte Kopplung. In (II) gibt es keine Kopplung zwischen Kern und Richtungen (alle G-vertraeglichen Operatoren blockdiagonal, Mischblock 0), also kein chi.")
print(f"  Singulaerwertverhaeltnis des Kreuzblocks M={{{{3,-3}},{{-1,-1}}}} der Erkundung: 3sqrt2 : sqrt2 = 3 : 1; in (II): Singulaerwerte von M_L {f(np.sort(np.linalg.svd(ML, compute_uv=False)))} -> 3/2 (x2) und 1/2 (x6); Verhaeltnis 3 : 1 gleich, aber Eigenwert-/Blockverhaeltnis, nicht Kreuzblock.")
print("\n##### TEIL D: Verwendung x (innerhalb/ausserhalb der W-Kette) | verlangte Groesse | (II) liefert? | nur mit L? #####")
print("(Zeilen aus k631_katalog.md; Spalte 'liefert (II)' aus Teil C oben; keine Wertung.)")
rows = [
 ("1 Spektrum W = 2g M = (3,-1,-1,-1)g (H400; v5-r10-Seed-Zeilen)", "innerhalb", "Spektrum, Spurfreiheit", "ja: M_L (3/2, -1/2 x3 komplex), spurfrei", "ja; M_R gibt (3/2,1/2,1/2,1/2), Spur 6"),
 ("2 signierter Zweikanalquotient (3g,-g), Quotient -3 (Erkundung W-Vermittler; H379/H380 uebernommen)", "innerhalb", "Quotient signiert -3", "ja: -3 fuer L", "ja; R gibt +3"),
 ("3 Kanalstaerken 3:1 (Singulaerwerte 3sqrt2 : sqrt2, 'gegen 3:1 pruefen', Erkundung Z. 62)", "innerhalb", "Quotient unsigniert 3", "ja: 3 fuer L und R (Eigenwert-/Singulaerwertverhaeltnis); Kreuzblock-Form nicht", "nein"),
 ("4 Arbeitspunkt z = 3g im Sondenblock: Schur v^2/(z-eps) = 2g; det(3g-H) = 8g^2(2g-eps) (Erkundung, H381, H382)", "innerhalb", "Schur-Term, eps, Kopplung Kern<->Richtungen", "nein: Mischblock 0, Schur-Term 0, kein eps; nur Eigenwert 3g auf dem Kern bei freier Skala g", "-"),
 ("5 chi = sqrt2 g, eps = g (H382, H394)", "innerhalb", "chi/g, eps/g", "nein (keine Kopplung zwischen Kern und Richtungen)", "-"),
 ("6 Gewichte v = (1,1,sqrt2)/2 = (1/4,1/4,1/2) (H382(d), H383, H397)", "innerhalb", "dreistellige Gewichte", "nein: (II) gibt (1/4 x4); (1/4,1/4,1/2) nur nach Zusammenlegen eines Paares (6 Moeglichkeiten, Wahl); |lambda|- und lambda^2-Gewichte nie", "-"),
 ("7 Richtung Kern-45 Grad (H384, H395)", "innerhalb", "ausgezeichnete Richtung 45 Grad", "nein: ganzer Kern ist Eigenraum (jede Richtung); 45 Grad nur durch J_B", "-"),
 ("8 Wiedergabe in Wiki, Paper, Seed-Liste, Uebergabe, AGENTS.md (17 Dateien: 8 Wiki-Seiten, 6 Paper-Dateien, Seed_Liste, Uebergabe, AGENTS.md)", "ausserhalb (nur Wiedergabe)", "keine eigene: Berichtsform von 1-7", "wie 1-7", "wie 1-7"),
 ("9 OP5-Triadenblock mit Symbol chi (v470/10_sphaera_and_physics.tex, OP5_QAM_Residual_Lift.tex, OP5_Common_Operator_Representation.md u. a.)", "ausserhalb (vor W)", "keine: chi nur als Symbol, kein Wert", "-", "-"),
 ("10 OP5_QAM_Residual_Lift.tex:6836-6852, H = g [[0,0,1],[0,0,1],[1,1,0]], Frequenz sqrt2 g", "ausserhalb (kein W)", "Frequenz sqrt2 g (Spektrum +-sqrt2 g, 0)", "nicht W-Spektrum", "-"),
 ("11 3:1 von G (H267, H278, H288, H275, H375, H376, H325, H341, H363, ...)", "ausserhalb (kein W; Beruehrung nur ueber H400)", "unsigniert 3:1 bzw. signiert -3:1 (Hand L)", "ja (G, L8*G)", "signiert -3: ja nur L (R: +3, H267 Lesart A/B)"),
]
for r in rows: print(" | ".join(r))
print("\nAlle Zahlen ohne Urteil; Gegenprobe in Wolfram: k631b_gegenprobe.wl.")
