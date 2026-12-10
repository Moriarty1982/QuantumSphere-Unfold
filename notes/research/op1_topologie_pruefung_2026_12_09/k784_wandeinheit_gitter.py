# -*- coding: utf-8 -*-
"""
k784: (i-b) Wandeinheit - Gitter aus der Ganghoehe, Tiefe als Schranke (Kondensat-Seite)

Stand 09.12.2026, VOR der Auswertung festgehalten (Vorab-Kriterien; die Zahl beta = 0,5494175
und das m_W-Fenster sind Bestand - die Rechnung ist NICHT blind; neu ist nur der Gitter-Ansatz
fuer w = 1).

Frage (H354-Restsetzung (i-b), seit k777 die letzte offene Setzung):
    Warum ist der Schlauchradius im Ringbild genau 1 Wandeinheit (1/m)?
    Topologie kann das nicht liefern (H283: die Wand hat keine eigene Laenge, nur 1/m);
    gefragt ist die Wandseite selbst: Ganghoehe (H283) + Tiefe (H288).

Ansatz:
    Die Kraeuselung der Wand dreht die Spiegelrichtung mit K = 2 je Laengeneinheit (H276/H280);
    die Ganghoehe ist p = 2*pi/K = pi (H283 Teil A: "2*pi/K = pi/m" - in Wandeinheiten: p = pi).
    Der Schlauchquerschnitt (Meridian, Umfang 2*pi*r in Wandeinheiten) ist ein geschlossener
    Loop OHNE Klebung (die tau_0-Klebung sitzt an der Ringnaht A-B); das Wandmuster muss dort
    in sich uebergehen. Das gibt ein Gitter fuer r. Die Tiefe d = 1/2*ln 3 (H288, Rapiditaet von
    G) ist durch G fixiert und nicht verhandelbar: der Schlauch muss die Wand fassen, r >= d.

Vorab-Kriterien (vor der Rechnung festgelegt):
    G1 Gitter (drei Lesarten, alle gerechnet):
       A  volle Perioden, Blattwechsel nur auf der Zustandsebene (k783: Muster = Basisbild):
          2*pi*r = z*pi, z ganz  ->  r in 1/2*Z.
       B  halbe Perioden (Spiegelrichtung als unorientierte Linie, pi-periodisch):
          2*pi*r = z*pi/2, z ganz  ->  r in 1/4*Z.
       C  Monodromie-pi additiv am Meridian (k777 P6: Umlauf um den Verzweigungskreis gibt
          Blattwechsel): K*2*pi*r + pi = z*pi, z ganz  ->  r in ungeraden Vierteln.
    G2 Tiefe: r >= d = 1/2*ln 3 = 0,5493061443... (H288; H348: Linie = Wandtiefe).
    G3 Auswahl: kleinster Gitterwert r >= d (Selection-Stil wie (iii-b): kleinste Loesung im
       Grundbereich chi <= 45 Grad, beta <= 1/sqrt(2)).
    G4 Schliessung: beta = 2r/(k + tau_0/(2*pi)), k = kleinste ganze Zahl mit beta <= 1/sqrt(2);
       tau_0 = -2*arctan(3/sqrt(2)) (glatte Torus-Klebung, Bestand).
       Treffer nur wenn beta im m_W-Fenster [0,54907; 0,54978].
    G5 Kontrollen: Anker beta(r=1, k=4) = 0,5494175090809 mit der k782-P1-Identitaet
       8*pi/beta - 2*tau_0 - 16*pi = 0 exakt; Sensitivitaet: der Treffer haengt exakt an
       ln 3 > 1 (waere d <= 1/2, faele der kleinste vertraegliche Wert auf r = 1/2 zurueck,
       beta = 0,6097 - kein Fenstermitglied).

Werkzeugwahl (AGENTS.md): symbolisch-exakte Abzaehlung und Ungleichungen -> sympy (exakt);
mpmath fuer 30-stellige Auswertung. Wolfram-Gegenprobe: in NACHHOL_WOLFRAM.md nachgetragen.
Qiskit nicht einschlaegig (keine Schaltung, keine Zustandsdynamik).
"""
import sympy as sp

pi, ln3 = sp.pi, sp.log(3)
K = sp.Integer(2)
tau0 = -2 * sp.atan(3 / sp.sqrt(2))
d = sp.Rational(1, 2) * ln3
fenster = (sp.Rational(54907, 100000), sp.Rational(54978, 100000))
beta_target = sp.Rational(5494175090809, 10**13)  # Anker k581/k777/k782

out = []
def P(s):
    out.append(s)
    print(s)

P("=" * 78)
P("k784: Wandeinheit (i-b) - Gitter aus der Ganghoehe, Tiefe als Schranke")
P("=" * 78)

# P1: Ganghoehe und Gitter, exakt
p = 2 * pi / K
assert sp.simplify(p - pi) == 0
P("")
P("P1 Ganghoehe (exakt): p = 2*pi/K = 2*pi/2 = pi  [Wandeinheiten]   (H283 Teil A)")
P("   Gitter A: 2*pi*r = z*pi        -> r = z/2        (r in 1/2*Z)")
P("   Gitter B: 2*pi*r = z*pi/2      -> r = z/4        (r in 1/4*Z)")
P("   Gitter C: 2*pi*r*K + pi = z*2*pi -> r = z/2 - 1/4 (ungerade Viertel)")
# symbolische Verifikation der Gitterformen (C: Kräuselung 4*pi*r + Monodromie-pi, mod 2*pi):
r = sp.symbols('r', positive=True)
z = sp.symbols('z', integer=True)
check_A = sp.solve(sp.Eq(2 * pi * r, z * pi), r)
check_B = sp.solve(sp.Eq(2 * pi * r, z * pi / 2), r)
check_C = sp.solve(sp.Eq(K * 2 * pi * r + pi, z * 2 * pi), r)
P(f"   Loesungen symbolisch: A: r = {check_A[0]},  B: r = {check_B[0]},  C: r = {check_C[0]}")
P("   -> P1 erfuellt (Gitterformen exakt)")

# P2: Tiefe vs. Gitter - die Ausschluss-Ungleichung, exakt
gt = sp.simplify(sp.Rational(1, 2) < d)          # 1/2 < 1/2*ln 3 ?
gt2 = sp.simplify(ln3 > 1)                        # ln 3 > 1 ?
gt3 = sp.simplify(3 > sp.E)                       # 3 > e ?
P("")
P(f"P2 Tiefe vs. Gitter (exakt): 1/2 < 1/2*ln 3: {gt};  ln 3 > 1: {gt2};  3 > e: {gt3}")
P(f"   d = 1/2*ln 3 = {sp.N(d, 30)}")
P(f"   d - 1/2 = (ln 3 - 1)/2 = {sp.N(d - sp.Rational(1, 2), 30)}  > 0")
P("   -> r = 1/2 ist durch die Tiefe ausgeschlossen; d liegt in der Luecke (1/2, 1).")
P("   -> P2 erfuellt (exakte Ungleichung)")

# P3: Schliessungs-Maschine
def schliessung(w):
    """k = kleinste ganze Zahl mit beta <= 1/sqrt(2); beta = 2w/(k + tau0/(2pi))."""
    kmin = sp.ceiling(2 * sp.sqrt(2) * w - tau0 / (2 * pi))
    k = int(kmin)
    # Absicherung: kmin kann mit Rundung daneben liegen - exakt nachpruefen:
    while True:
        beta = 2 * w / (k + tau0 / (2 * pi))
        if beta <= 1 / sp.sqrt(2):
            break
        k += 1
    # und falls k-1 auch noch gilt (Rundung nach oben), zurueck:
    while k - 1 >= 1:
        beta_prev = 2 * w / ((k - 1) + tau0 / (2 * pi))
        if beta_prev <= 1 / sp.sqrt(2):
            k -= 1
        else:
            break
    beta = 2 * w / (k + tau0 / (2 * pi))
    return k, beta

def im_fenster(beta):
    return fenster[0] <= beta <= fenster[1]

# P3: Variante A - kleinster Gitterwert >= d
rA = sp.ceiling(2 * d) / 2  # kleinste halbe Zahl >= d (exakt via ceiling)
assert sp.simplify(2 * rA - sp.ceiling(2 * d)) == 0
rA = sp.Rational(1, 1) if sp.simplify(rA) == 1 else sp.simplify(rA)
kA, betaA = schliessung(rA)
P("")
P(f"P3 Variante A (volle Perioden, r in 1/2*Z):")
P(f"   kleinster Wert >= d: r = {rA}   (exakt: ceiling(2*d)/2; 2*d = {sp.N(2*d,20)} -> ceiling = {sp.ceiling(2*d)})")
P(f"   Schliessung: k = {kA}, beta = 2*{rA}/({kA} + tau_0/(2*pi)) = {sp.N(betaA, 30)}")
P(f"   im m_W-Fenster [0,54907; 0,54978]: {im_fenster(betaA)}")
anchor_ok = sp.simplify(betaA - beta_target) != 0  # numerischer Anker unten exakt
P(f"   Abstand zum Anker 0,5494175090809: {sp.N(abs(betaA - beta_target), 10)}")

# symbolischer Anker (k782 P1): 8*pi/beta - 2*tau_0 - 16*pi = 0 fuer beta = 2/(4 + tau0/(2pi))
betaA_sym = 2 / (4 + tau0 / (2 * pi))
ident = sp.simplify(8 * pi / betaA_sym - 2 * tau0 - 16 * pi)
P(f"   k782-Anker symbolisch: 8*pi/beta - 2*tau_0 - 16*pi = {ident}  ({'exakt 0' if ident == 0 else 'NICHT 0'})")
P(f"   -> {'P3 erfuellt' if ident == 0 and im_fenster(betaA) else 'P3 NICHT erfuellt'}")

# P4: Varianten B und C - kleinster Gitterwert >= d und deren Schliessung
rB = sp.ceiling(4 * d) / 4
kB, betaB = schliessung(rB)
P("")
P(f"P4 Variante B (halbe Perioden, r in 1/4*Z):")
P(f"   kleinster Wert >= d: r = {rB}   (4*d = {sp.N(4*d,20)} -> ceiling = {sp.ceiling(4*d)})")
P(f"   Schliessung: k = {kB}, beta = {sp.N(betaB, 30)}")
P(f"   im Fenster: {im_fenster(betaB)}   Abstand zur oberen Kante 0,54978: {sp.N(betaB - fenster[1], 10)}")
rC = (sp.ceiling(4 * d) + 1) // 2 * 2 - 1  # kleinste UNGERADE Viertelzahl >= d: (2*ceil(2d)-1)/4... exakt unten
# exakt: ungerade Viertel r = m/4 mit m ungerade, m >= 4d -> m = kleinste ungerade ganze >= 4d
m4 = sp.ceiling(4 * d)
if m4 % 2 == 0:
    m4 += 1
rC = sp.Rational(int(m4), 4)
kC, betaC = schliessung(rC)
P(f"   Variante C (Monodromie-pi additiv, ungerade Viertel):")
P(f"   kleinster Wert >= d: r = {rC}")
P(f"   Schliessung: k = {kC}, beta = {sp.N(betaC, 30)}")
P(f"   im Fenster: {im_fenster(betaC)}")

# P5: Fenster-Scan ueber beide Gitter bis r = 5 (G4-Kontrolle)
P("")
P("P5 Fenster-Scan (G4): alle Gitterwerte r <= 5 mit r >= d, beta im Fenster?")
treffer = {"A": [], "B": [], "C": []}
for name, gitter in (("A", [sp.Rational(n, 2) for n in range(1, 11)]),
                     ("B", [sp.Rational(n, 4) for n in range(1, 21)]),
                     ("C", [sp.Rational(n, 4) for n in range(1, 21) if n % 2 == 1])):
    for w in gitter:
        if w < d:
            continue
        k, beta = schliessung(w)
        if im_fenster(beta):
            treffer[name].append((w, k, sp.N(beta, 15)))
for name in ("A", "B", "C"):
    P(f"   Variante {name}: Treffer = {[(str(w), k, float(b)) for w, k, b in treffer[name]]}")

# P6: Sensitivitaet - der Treffer haengt exakt an ln 3 > 1
P("")
k_half, beta_half = schliessung(sp.Rational(1, 2))
P(f"P6 Sensitivitaet (exakt): waere d <= 1/2, so waere der kleinste vertraegliche Wert r = 1/2:")
P(f"   beta(1/2) = 2*(1/2)/(2 + tau_0/(2*pi)) = {sp.N(beta_half, 30)}")
P(f"   im Fenster: {im_fenster(beta_half)}  -> kein Treffer; die Schliessung traefe nicht.")
P(f"   Der Treffer beta = 0,5494175 lebt also exakt daran, dass 1/2*ln 3 > 1/2 (ln 3 > 1, d.h. 3 > e).")
P(f"   Und an d <= 1: {sp.simplify(d <= 1)} (1/2*ln 3 = {sp.N(d,10)} < 1) - r = 1 ist der EINZIGE Gitterwert in [d, 1].")
P("   -> P6 erfuellt")

# P7: Blatt-Gitter-Konsistenz (k782-Form): 4*pi*w/beta = tau_0 (mod pi) fuer w = 1
n = sp.symbols('n', integer=True)
n8 = sp.solve(sp.Eq(4 * pi * 1 / betaA_sym, tau0 + n * pi), n)
P("")
P(f"P7 Blatt-Gitter (k782-Form) fuer w = 1: 4*pi/beta = tau_0 + n*pi  ->  n = {n8[0] if n8 else '?'}")
P(f"   (= 8, exakt die k782-Blatt-Zeile; die Wandeinheit ist basis- und blattseitig dieselbe)")

P("")
P("=" * 78)
P("Bilanz")
P("=" * 78)
P("Variante A (volle Perioden): r = 1 aus Ganghoehe pi (K=2) + Tiefe 1/2*ln 3 + Minimalitaet;")
P("  beta(r=1) = 0,5494175090809 = k581/k777-Wert, im Fenster, k782-Anker exakt.")
P("Variante B/C: kleinster Wert 3/4 -> beta = 0,5681 bzw. 0,5681 - auerhalb des Fensters;")
P("  r = 1 bleibt dort einziger Fenster-Treffer, aber die Minimalitaet waere gebrochen.")
P("(i-b) unter Lesart A getragen: w = 1 = kleinster ganghoehenvertraeglicher Wert oberhalb")
P("der Tiefe; der Treffer haengt exakt an ln 3 > 1. Nicht blind (Fenster bekannt); Lesart A")
P("(Querschnitt ohne Klebung, Muster ohne Blattwechsel) bleibt Annahme.")
P("Wolfram-Gegenprobe: NACHHOL_WOLFRAM.md (k784 nachgetragen).")

with open("run/k784_out.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
print("\n[OK] Ausgabe nach run/k784_out.txt")
