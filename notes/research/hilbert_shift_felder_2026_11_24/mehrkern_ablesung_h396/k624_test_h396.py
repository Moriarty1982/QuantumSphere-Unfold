"""k624 (Test H396): Mehrkern-Bilinearformen auf N Moden: Zerlegung a*J_N + b*1 + Rest, Spektrum, b/a, W-Punkt (N=4, b/a=-1).
Vorab: Vorab_H396.md. Exakt mit SymPy. Aufruf: python k624_test_h396.py > k624_out.txt
Die Gram-Matrizen der Kopien (H146, k329) sind als exakte Werte eingesetzt; sie wurden aus k329_massen_gram.py (gram()) gelesen."""
import sympy as sp
from sympy import Rational as R, Matrix, eye, ones, zeros, sqrt, symbols, simplify, sech, cosh, sinh

def decomp(M):
    N = M.shape[0]
    off = sum(M[i, j] for i in range(N) for j in range(N) if i != j) / (N * (N - 1))
    dia = sum(M[i, i] for i in range(N)) / N
    a = sp.simplify(off); b = sp.simplify(dia - off)
    rest = (M - a * ones(N, N) - b * eye(N)).applyfunc(sp.simplify)
    return N, a, b, rest

def report(name, M, N_expect=None, note=""):
    N, a, b, rest = decomp(M)
    rn = sp.simplify(sum(x*sp.conjugate(x) for x in rest))
    try:
        ev = M.eigenvals()
        ev = {sp.simplify(k): v for k, v in ev.items()}
    except Exception as e:
        ev = f"nicht exakt: {e}"
    ba = sp.simplify(b / a) if a != 0 else "a=0"
    W = bool(N == 4 and rest == zeros(N, N) and a != 0 and sp.simplify(b / a) == -1)
    print(f"--- {name}")
    if note: print("   ", note)
    print(f"    N={N}  Matrix={M.tolist()}")
    print(f"    a={a}, b={b}, b/a={ba}, Rest-Frobenius^2={rn}, S_N-invariant={rest == zeros(N, N)}")
    print(f"    Spektrum={ev}")
    print(f"    W-Punkt (N=4, Rest=0, b/a=-1): {'JA' if W else 'nein'}")
    return dict(name=name, N=N, a=a, b=b, ba=ba, rest0=(rest == zeros(N, N)), W=W)

rows = []
g, lam, h, th, eps, w, wp, chi, al = symbols('g lambda h theta epsilon omega omega_p chi alpha', real=True)
J = lambda n: ones(n, n)

print("=== B1: Austauschteil des Summenfelds, Eigenanteil abgezogen: |sum u_a|^2 - sum |u_a|^2 -> J_N - 1 ===")
for n in (2, 3, 4, 5, 6):
    rows.append(report(f"B1 N={n}", g * (J(n) - eye(n))))
print("\n=== B2: neutraler Skalar gleich gekoppelt (H147): lambda*J_N (Diagonale lambda = Selbstkopplung) ===")
for n in (3, 4):
    rows.append(report(f"B2 N={n}", lam * J(n)))
print("\nDiagonale B1 gegen B2 (N=4, lambda=g): B2 - B1 =", (g * J(4) - g * (J(4) - eye(4))).tolist(), "-> genau g*1 (Eigenanteil)")
print("Allgemein x*J + y*1: b/a = y/x. B1: y=-x (Eigenanteil abgezogen), B2: y=0 (Eigenanteil bleibt). Der Bestand (H147, v5-research-layers.tex:574) sagt nur 'gleiche Kopplung an alle vier Kopien, Staerke offen'.")
print("Diagonale legt in B2 die Selbstkopplung des Skalars an dieselbe Kopie fest (Skalar-Austausch zwischen a und a), in B1 die Konvention 'Eigenanteil abgezogen' (Normalordnung/Selbstenergie-Subtraktion). H344(b): Skalar mit Spurkopplung alpha gibt m_K=(1+alpha^2) m~: ein DIAGONALER Beitrag alpha^2 bleibt erhalten, nicht abgezogen.")
x = symbols('x', positive=True)
print("Spektrum x*J_4+y*1:", (x * J(4) + sp.Symbol('y') * eye(4)).eigenvals())

print("\n=== B3: Interferenzablesung K+^† M K- + K-^† M K+ ; K± = exp(±h σ_y)/sqrt(2 cosh 2h) ===")
sx = Matrix([[0, 1], [1, 0]]); sy = Matrix([[0, -sp.I], [sp.I, 0]]); C = Matrix([[1, 0], [0, -1]]); I2 = eye(2)
E = lambda s: (cosh(h) * I2 + s * sinh(h) * sy) / sqrt(2 * cosh(2 * h))
Kp, Km = E(1), E(-1)
dag = lambda A: A.H
b3 = {}
for nm, Mx in (("1", I2), ("C", C), ("σ_x", sx), ("σ_y", sy)):
    sep = (dag(Kp) * Mx * Kp + dag(Km) * Mx * Km).applyfunc(lambda e: sp.simplify(sp.rewrite(e, sp.exp)) if False else sp.simplify(e))
    itf = (dag(Kp) * Mx * Km + dag(Km) * Mx * Kp).applyfunc(sp.simplify)
    fs = sp.simplify((sep * Mx.inv())[0, 0]) if Mx.det() != 0 else None
    fi = sp.simplify((itf * Mx.inv())[0, 0])
    chk_s = sp.simplify((sep - fs * Mx).applyfunc(lambda e: sp.simplify(e.rewrite(sp.exp)))) ; chk_i = (itf - fi * Mx).applyfunc(lambda e: sp.simplify(e.rewrite(sp.exp)))
    print(f"  M={nm}: getrennt = {fs} * M, Interferenz = {fi} * M ; Reste {chk_s.tolist()} {chk_i.tolist()}")
    b3[nm] = (fs, fi)
print("  (erwartet: {1,σ_y}: (1, sech 2h); {C,σ_x}: (sech 2h, 1))")
print("  Paarmatrix ueber N identische Kerne: Eintrag (a,b) = K+^(a)† M K-^(b) + K-^(a)† M K+^(b) = fi*M fuer alle a,b -> Modenmatrix fi*J_N (mit Selbstterm) oder fi*(J_N-1) (nur a!=b).")
for n in (4,):
    rows.append(report(f"B3 N={n}, Paare a!=b, Faktor fi (skalar, M=1 -> sech 2h)", sp.sech(2 * h) * (J(n) - eye(n)), note="Diagonale ausgeschlossen = ZUSATZWAHL"))
    rows.append(report(f"B3 N={n}, alle (a,b) inkl. a=b", sp.sech(2 * h) * J(n), note="Selbstterm enthalten: b=0"))
    rows.append(report(f"B3 N={n}, getrennte Ablesung (nur a=b)", sp.eye(n), note="getrennt: nur Diagonale, a=0"))
print("  Gleichheit der Betraege folgt hier aus der Identitaet der Kerne (gleiches h, gleiche K±), nicht aus der Form. Bei verschiedenen h_a gaebe der Eintrag (a,b) einen h-abhaengigen Faktor.")
ha, hb = symbols('h_a h_b', real=True)
Ea = lambda s, hh: (cosh(hh) * I2 + s * sinh(hh) * sy) / sqrt(2 * cosh(2 * hh))
Tab = (dag(Ea(1, ha)) * Ea(-1, hb) + dag(Ea(-1, ha)) * Ea(1, hb)).applyfunc(sp.simplify)
print("  Eintrag (a,b) bei h_a != h_b, M=1:", Tab.tolist())

print("\n=== B4: H = 3S12+3S13-3S14-S23-S24-S34 ===")
c = {(1, 2): 3, (1, 3): 3, (1, 4): -3, (2, 3): -1, (2, 4): -1, (3, 4): -1}
Cm = zeros(4, 4)
for (i, j), v in c.items(): Cm[i - 1, j - 1] = v; Cm[j - 1, i - 1] = v
rows.append(report("B4 Modenmatrix C_ij=c_ij (Diagonale 0)", Cm, note="Lesart 1: Koeffizienten als Paarkopplungen der vier Moden"))
print("    Mittel c_ij =", sp.Rational(sum(c.values()), 6), " (Koeffizient von g*(J_4-1) im S_4-invarianten Anteil)")
print("    Kreuzblock (1,2)x(3,4):", Matrix([[c[(1, 3)], c[(1, 4)]], [c[(2, 3)], c[(2, 4)]]]).tolist(), "Rang", Matrix([[3, -3], [-1, -1]]).rank())
# Lesart 2: Operator auf (C^2)^{⊗4}
from itertools import product
def swap_op(i, j):
    Mx = zeros(16, 16)
    for s in product((0, 1), repeat=4):
        t = list(s); t[i], t[j] = t[j], t[i]
        Mx[int(''.join(map(str, t)), 2), int(''.join(map(str, s)), 2)] = 1
    return Mx
S = {k: swap_op(k[0] - 1, k[1] - 1) for k in c}
Hop = sum((v * S[k] for k, v in c.items()), zeros(16, 16))
Sall = sum(S.values(), zeros(16, 16))
ev = Hop.eigenvals()
print("    Lesart 2 (16x16 Tauschoperator): Spektrum H =", dict(sorted(ev.items(), key=lambda t: float(t[0]))))
print("    Spektrum sum_{i<j} S_ij =", dict(sorted(Sall.eigenvals().items(), key=lambda t: float(t[0]))))
# S4-Mittel von H ueber Konjugation: = mean(c) * Sall
from itertools import permutations
def perm_op(p):
    Mx = zeros(16, 16)
    for s in product((0, 1), repeat=4):
        t = [0] * 4
        for k in range(4): t[p[k]] = s[k]
        Mx[int(''.join(map(str, t)), 2), int(''.join(map(str, s)), 2)] = 1
    return Mx
avg = zeros(16, 16)
for p in permutations(range(4)):
    P = perm_op(p); avg += P * Hop * P.T
avg = avg / 24
print("    S_4-Mittel von H == mean(c)*sum S_ij ?", (avg - R(0) * Sall) == zeros(16, 16), " (mean c = 0, S_4-Mittel = Nullmatrix:", avg == zeros(16, 16), ")")
print("    -> H enthaelt den W-Punkt g(J_4-1) NICHT (S_4-invarianter Anteil 0); H ist voll 'Rest'. W-Punkt braucht alle c_ij gleich.")
print("    Allgemein sum c_ij S_ij: S_4-Anteil = mean(c)*sum S_ij; Modenmatrix-Lesart: a=mean(c), b=0 (Diagonale 0 per Konstruktion; b/a=0, nicht -1).")
print("    HINWEIS Lesart 2: ein Tausch S_ij auf Kernfaktoren entspricht im Moden-Bild g*(E_ij+E_ji) nur formal; die Lesarten sind nicht aequivalent.")

print("\n=== Bestandsformen aus A ===")
G4l = Matrix([[1, R(1, 4), R(5, 8), R(5, 8)], [R(1, 4), 1, R(5, 8), R(5, 8)], [R(5, 8), R(5, 8), 1, R(1, 4)], [R(5, 8), R(5, 8), R(1, 4), 1]])
G4c = Matrix([[1, -R(1, 2), R(1, 4), R(1, 4)], [-R(1, 2), 1, R(1, 4), R(1, 4)], [R(1, 4), R(1, 4), 1, -R(1, 2)], [R(1, 4), R(1, 4), -R(1, 2), 1]])
rows.append(report("G1 H146 Gram 4 Kopien (H142-Relation), Lepton q=0,1", G4l, note="k329; Nullvektor c=(-1,-1,1,1): Spektrum {0,3/4,3/4,5/2}"))
rows.append(report("G1 H146 Gram 4 Kopien, Farbe q=1/3,2/3", G4c, note="k329; Spektrum {0,1,3/2,3/2}"))
cvec = Matrix([-1, -1, 1, 1]); print("    G c (Lepton) =", (G4l * cvec).T.tolist(), " G c (Farbe) =", (G4c * cvec).T.tolist())
rows.append(report("G2 H146a Gram 3 Kopien (Sedenion-Tripel 0,1,2), Lepton", R(1, 4) * J(3) + R(3, 4) * eye(3), note="k329: sqrt m=(3/4,3/4,3/2)"))
rows.append(report("G2 H146a Gram 3 Kopien, Farbe", -R(1, 2) * J(3) + R(3, 2) * eye(3), note="k329: sqrt m=(0,3/2,3/2)"))
rows.append(report("G3 H261 Zug 120°: G_kl=w_k·w_l (Gesamtnorm |sum o_k w_k|^2 = o^T G o)", -R(1, 2) * J(3) + R(3, 2) * eye(3), note="v4100:11277, Rahmen sum w w^T = 3/2"))
Dm = sp.diag(1, sp.exp(2 * sp.pi * sp.I / 3), sp.exp(4 * sp.pi * sp.I / 3))
Qm = sp.diag(1, 0, 0)  # (1+D+D^2)/3 = diag(1,0,0), da 1+w^k+w^2k = 3 fuer k=0 und 0 sonst
Rm = J(3) / 3
a_, b_ = symbols('a_ b_', real=True)
rows.append(report("G4 r14.3 H=-(aQ+bR), Q=diag(1,0,0), R=J_3/3, a=b=1", -(Qm + Rm), note="3 Slots (Generationsraum), keine Kerne; v4100:1827-1829"))
s = sp.sech(2 * h)
rows.append(report("G5 H359 Gram der zwei Tiefenzeiger (N=2)", Matrix([[1, s], [s, 1]]), note="Erkundung HC-Viertelphase; a=sech 2h, b=1-sech 2h"))
rows.append(report("G6 r28.1(c) Tausch zweier Kerne ↔ Modenmatrix σ_x = J_2-1 (nur N=2)", g * (J(2) - eye(2)), note="v490:4001-4012; partieller Tausch exp(-iθS) mit Eigenspektrum ±"))
rows.append(report("G7 Ω_△ (Triade 1,2,⊥) skalare Reduktion, Ω_1=Ω_2=ω, g_Y T=g, χ T=χ", Matrix([[w, g, chi], [g, w, chi], [chi, chi, wp]]), note="v470/10_sphaera_and_physics.tex:2174-2192; symbolisch"))
rows.append(report("G7' Ω_△ mit ω=ω_⊥=0, χ=g", g * (J(3) - eye(3)), note="Spezialfall, von Hand gewaehlt, N=3"))
rows.append(report("G8 OP5 Zwei-Sonden M=g σ_y", g * sy, note="analysis/OP5_Two_Probe_Exchange_First_Jet.md:7; antisymmetrisch/hermitesch"))
rows.append(report("G8' OP5 symmetrische Reduktion g σ_x", g * sx, note="Erkundung_W_Vermittler 'Direkter OP5-Tausch' (Modell, nicht Bestand)"))
rows.append(report("G9 Dreisondenmodell {{0,g,g},{g,0,g},{g,g,ε}}", Matrix([[0, g, g], [g, 0, g], [g, g, eps]]), note="Erkundung_W_Vermittler 'Arbeitspunkt' (Modell)"))
Cc = sp.diag(1, 1, *([0] * 14))
rows.append(report("G10 H270 Kompensator C=(1+J)/2 (rang 2) auf 16 Komponenten", Cc, note="v4100:11598 (r79.1c); Einzelfeld, kein Kopien-Austausch"))
A3 = Matrix([[0, 2, -2], [-2, 0, 2], [2, -2, 0]])
rows.append(report("G11 H263 Kopien-Kommutator [u_a,u_b] Koeffizient 2, zyklisch (N=3, antisymmetrisch)", A3, note="v4100:11344-11349"))
print("    hermitesche Form i*A3: Spektrum", (sp.I * A3).eigenvals())
print("\n=== C: Tabelle Form x (im Bestand? | N | a, b | b/a=-1? | Zusatzwahl) ===")
tab = [
 ("B1 Summenfeld ohne Eigenanteil", "nein (nur Hypothese; kein Fundort)", "frei (n=2..6 gleich gueltig)", "a=g, b=-g", "ja", "N=4; Eigenanteil abziehen; Summenfeld; Zuordnung Moden"),
 ("B2 neutraler Skalar (H147)", "ja als Aussage (v5:574, v4100:8141), keine Matrix", "4 Kopien", "a=λ, b=0", "nein (0)", "Diagonale/Normalordnung; Staerke λ offen"),
 ("B3 Interferenz K+†MK-+h.c.", "Teil: Kernoperatoren im Bestand (H359), Paarung ueber Kerne nein", "frei", "a=sech2h(M=1,σ_y) bzw. 1(C,σ_x), b=0 oder -a", "nur ohne Selbstterm", "identische Kerne; Selbstterm weglassen; N; M"),
 ("B4 H=3S12+..", "nein (Erkundung, rueckwaerts gebaut)", "4", "a=0 (Mittel), b=0", "nein", "nicht S_4-symmetrisch; Rest=H"),
 ("G1 H146 Gram 4 Kopien", "ja (k329, v4100:8130)", "4", "Lepton a=1/2,b=1/2 (b/a=1); Farbe a=0,b=1", "nein", "Rest nicht null (2+2-Block)"),
 ("G2/G3 Gram 3 Kopien / H261", "ja", "3", "a=1/4,b=3/4 bzw. a=-1/2,b=3/2", "nein (b/a=3 bzw. -3)", "N=3, nicht 4"),
 ("G4 r14.3 Q,R", "ja (Generationsraum)", "3", "R=J_3/3, Q=diag", "nein", "keine Kerne"),
 ("G5 H359 Zeiger-Gram", "ja", "2", "a=sech2h, b=1-sech2h", "nein", "N=2"),
 ("G6 r28.1(c) Tausch", "ja (Messmodell)", "2", "a=1,b=-1 (σ_x)", "ja, aber N=2", "N=2 statt 4"),
 ("G7 Ω_△ triadisch", "ja (v470 Prop., symbolisch)", "3", "a nur bei g=χ", "nur im Spezialfall", "Eintraege nicht festgelegt"),
 ("G8-G9 OP5-Sonden", "Bestand: M=gσ_y; Erkundungsmodelle σ_x, Dreisonden", "2/3", "g(J-1) bei N=2/ε=0,N=3", "ja bei N=2 bzw. N=3,ε=0", "ε, N=3"),
 ("G10 H270", "ja", "16 (1 Feld)", "a=0", "nein", "kein Austausch"),
 ("G11 H263", "ja", "3", "a=0 (antisymm.)", "nein", "Orientierung offen"),
]
for r in tab: print(" | ".join(r))
print("\n(Die Zeile G1 'a' wird oben exakt ausgegeben; die Tabelle nennt die Zerlegung nur verkuerzt, massgeblich sind die Einzelzeilen oben.)")
print("\nN aus dem Bestand: 2 (r28.1, H359, OP5), 3 (Kopien H138/H261, triadisch, Dreisonden), 4 (H147 Skalar, H146 Gram mit H142-Relation, Erkundung 2 Paare = 4 Hilfskerne), 5 (H143). Keine Form legt N=4 durch die Form selbst; N=4 steht in H147/H146 (vier Kopien) bzw. Erkundung (2x2 Hilfskerne).")
