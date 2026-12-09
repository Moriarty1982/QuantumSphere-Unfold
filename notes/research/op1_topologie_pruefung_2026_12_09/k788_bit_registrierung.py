# -*- coding: utf-8 -*-
"""
k788: Registrierung des Bits (H540) - der Drehsinn als Vorhersage (Punkt 106, Runde v5-r52)

Stand 09.12.2026, VOR der Auswertung festgehalten (Vorab-Kriterien; NICHT blind - die
beiden Familien sind seit k787 exakt gerechnet; NEU ist die operationalle Trennung:
Welches Protokoll entscheidet das Bit, und welches kann es NICHT entscheiden?).

Anlass (Nutzer-Entscheidung, 09.12.2026): das letzte Bit der Wandkette (k787 P5 -
Sektorfolge = Klebungs-Orientierung = Sinn der Phase, identisch mit der I1-Face) wird
als Vorhersage H540 registriert. Diese Rechnung macht die Registrierung scharf.

Frage: H539 (der transversale π-Sprung) und H540 (der Drehsinn/das Bit) sind zwei
    Vorhersagen. Das H539-Protokoll (k779, V1-V6) misst den EINZELDURCHGANG. Kann es
    das Bit mitlesen - und wenn nein, welche Messvorschrift liest es?

Modell (nur Bestand - und zwar MINIMAL):
    - Paar-Qubit: |CC> = (1,0)^T, |AA> = (0,1)^T; B+-Eigenbasis von X (k778 P8-P11:
      Monodromie = Austausch CC <-> AA, B- traegt die Eigenphase -1).
    - DOKUMENTIERT und binding: der VOLLE Durchgang wirkt als X (exakt, beide Familien -
      k785 Q2 orientierungsunabhaengig); die Blatt-Phase laeuft kontinuierlich
      gleichsinnig/gegensinnig zum Umlauf (k777) - der SINN ist das Bit (k787 P5).
    - Minimales Pfadmodell, das beide Dokumentationen exakt erfuellt: in der B+-Eigenbasis
      U_s(f) = |B+><B+| + e^{i*s*pi*f} |B-><B-|  (Durchgangsbruchteil f in [0,1];
      B+-Zweig als Phasenreferenz, B--Phase linear mit Steigung s*pi - gleichsinnig
      s = +1 (+Familie, tau_0 = -2 arctan(3/sqrt 2), beta = 0.549417509080936...) bzw.
      gegensinnig s = -1 (konjugierte Familie, tau_0^- = -tau_0,
      beta^- = 0.458738627850603...)). Bei f = 1: U_s(1) = X EXAKT in beiden Familien.
      In CC/AA-Basis: U_s(f) = e^{i*s*pi*f/2} [ cos(pi*f/2) I - i sin(pi*f/2) X ].
    - Kontrolliertes Wand-Gate G_s(f) = |0><0| (x) I + |1><1| (x) U_s(f)
      (Weg-Qubit: |0> = wandfrei, |1> = Wand; k779-Schaltung).
    - Referenz-Shunt S = e^{i*pi/2} auf dem wandfreien Arm (feste Phase pi/2 - die
      Standard-Phasenreferenz der Interferometrie).

Vorab-Kriterien (vor der Rechnung festgelegt):
    P1  Bit-Blindheit des H539-Protokolls (exakt): U_s(1) = X fuer BEIDE Familien - nicht
        nur bis auf globale Phase, sondern ALS OPERATOR identisch. Also ist JEDES
        Einzeldurchgangs-Protokoll (auch mit Shunt) bit-blind; insbesondere sind die
        k779-Prognosen V1-V6 fuer s = +1 und s = -1 identisch (exakt fuer die Weg- und
        Port-Verteilungen mit Eingaengen B+, B-, CC). H539 entscheidet das |pi|, NICHT
        den Sinn. (Keine Schwaeche von H539 - die saubere Trennung der Vorhersagen.)
    P2  Der Traeger des Bits (exakt): die B--Phasengeschichte phi_-(f) = s*pi*f. Fuer
        f < 1 unterscheiden sich die Familien ALS OPERATOREN: U_{+1}(1/2) hat auf B- die
        Phase +i, U_{-1}(1/2) die Phase -i (nicht durch globale Phase ineinander
        ueberfuehrbar - exakt zu zeigen). Das Bit ist also nur POSITIONSAUFGELOEST
        (Teildurchgang) zugaenglich.
    P3  Messvorschrift und Prognosen (exakt hergeleitet, VOR dem Lauf fixiert):
        V7  voller Durchgang (f = 1), mit und ohne Shunt, Eingaenge B+/B-/CC:
            Verteilungen fuer s = +1 und s = -1 identisch (P1);
        V8  TEILDURCHGANG f = 1/2, Eingang B-, Shunt pi/2, Weg-Auslese:
            P(wandfrei) = (1+s)/2 - also 1 fuer s = +1 und 0 fuer s = -1 (exakt);
            OHNE Shunt: P(wandfrei) = 1/2 fuer beide s (die reine +-i-Phase ist
            betragsblind - die Phasenreferenz ist noetig; ehrlich dokumentiert);
        V9  Nullmodell (kein Wand-Gate, mit Shunt, Eingang B-): P(wandfrei) = 1/2 -
            unterscheidbar von V8.
        qiskit 2.6.2, exakte Zustandsvektoren (kein Sampling) bestaetigt V7/V8/V9.
    P4  Buchfuehrung: H540-Eintrag mit V8 als Entscheidungsprotokoll (Teildurchgang +
        Phasenreferenz); H539 unberuehrt. Realisierbarkeit des Teildurchgangs ist Teil
        des experimentellen Programms (wie bei H539: die Simulation ersetzt den
        physikalischen Test nicht).

Werkzeugwahl (AGENTS.md): exakte 4x4-Matrixalgebra -> sympy (P1, P2, P3-Herleitung);
qiskit 2.6.2 mit exakten Zustandsvektor-Wahrscheinlichkeiten (P3-Simulation). Die
Vorab-Prognosen stehen im Kopf; der Lauf passt nichts an.
"""
import sympy as sp
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, Operator

out = []
def P(s):
    out.append(s)
    print(s)

P("=" * 78)
P("k788: Registrierung des Bits (H540) - der Drehsinn als Vorhersage")
P("=" * 78)

# --- symbolisches Werkzeug (sympy, exakt) ---
X = sp.Matrix([[0, 1], [1, 0]])          # Austausch CC <-> AA (k778)
bP = sp.Matrix([1, 1]) / sp.sqrt(2)      # B+ (X-Eigenwert +1)
bM = sp.Matrix([1, -1]) / sp.sqrt(2)     # B- (X-Eigenwert -1)
H = sp.Matrix([[1, 1], [1, -1]]) / sp.sqrt(2)
s_plus, s_minus = sp.Integer(1), sp.Integer(-1)

def U(f, s):
    """Minimales Pfadmodell: B+-Referenz, B--Phase s*pi*f (exakt).
    Spektral: |B+><B+| + e^{i*s*pi*f}|B-><B-| = e^{i*s*pi*f/2}[cos(s*pi*f/2) I - i sin(s*pi*f/2) X]."""
    return sp.exp(sp.I * s * sp.pi * f / 2) * (sp.cos(s * sp.pi * f / 2) * sp.eye(2)
                                               - sp.I * sp.sin(s * sp.pi * f / 2) * X)

def gate4(f, s, shunt):
    """Kontrolliertes Wand-Gate (+ optionaler pi/2-Shunt auf dem wandfreien Arm),
    4x4 in der Basis (w0CC, w0AA, w1CC, w1AA)."""
    G = sp.zeros(4)
    e_sh = sp.exp(sp.I * sp.pi / 2) if shunt else sp.Integer(1)
    G[0, 0] = e_sh; G[1, 1] = e_sh
    Uu = U(f, s)
    G[2, 2] = Uu[0, 0]; G[2, 3] = Uu[0, 1]
    G[3, 2] = Uu[1, 0]; G[3, 3] = Uu[1, 1]
    return G

def verteilung(eingang, f, s, shunt):
    """k779-Schaltung exakt: H(weg) -> Gate -> H(weg); (P_wandfrei, P_Wand, P_CC, P_AA)."""
    psi = sp.kronecker_product(sp.Matrix([1, 1]) / sp.sqrt(2), eingang)
    psi = gate4(f, s, shunt) * psi
    psi = sp.kronecker_product(H, sp.eye(2)) * psi
    rho = psi * psi.H
    p_w0 = sp.nsimplify(sp.expand(sp.re(rho[0, 0] + rho[1, 1])))
    p_CC = sp.nsimplify(sp.expand(sp.re(rho[0, 0] + rho[2, 2])))
    return p_w0, 1 - p_w0, p_CC, 1 - p_CC

# --- P1: Bit-Blindheit des H539-Protokolls (exakt) ---
P("")
P("P1 Das End-Gate ist familienunabhaengig (exakt):")
for s in (s_plus, s_minus):
    e1 = sp.simplify(U(1, s) - X)
    P(f"   U_s(f=1) - X = Nullmatrix (s = {int(s):+d}): {e1 == sp.zeros(2)}")
    assert e1 == sp.zeros(2)
P("   -> U_s(1) = X ALS OPERATOR in beiden Familien (nicht nur bis auf Phase): JEDES")
P("      Einzeldurchgangs-Protokoll - auch mit Shunt - ist bit-blind.  (P1 erfuellt)")

P("")
P("P1b k779-Verteilungen exakt fuer beide Familien (voller Durchgang):")
for name, e in (("B+", bP), ("B-", bM), ("CC", sp.Matrix([1, 0]))):
    for shunt in (False, True):
        a = verteilung(e, 1, s_plus, shunt)
        b = verteilung(e, 1, s_minus, shunt)
        gleich = all(sp.simplify(x - y) == 0 for x, y in zip(a, b))
        sh = "mit Shunt" if shunt else "ohne Shunt"
        P(f"   Eingang {name} ({sh}): (P_wandfrei, P_Wand, P_CC, P_AA) = "
          f"{tuple(sp.nsimplify(x) for x in a)}   s = -1 identisch: {gleich}")
        assert gleich, f"P1b FEHLGESCHLAGEN bei {name}, {sh}"
P("   -> V1-V6 (und jede Shunt-Variante) sind bit-blind (exakt, alle Eingaenge).")
P("      (P1b erfuellt)")

# --- P2: der Traeger des Bits (exakt) ---
def exakt_null(M):
    """Exakte Nulltest: expand + nsimplify (sympy simplify laesst exp(I*pi/4)-Reste stehen)."""
    return M.applyfunc(lambda e: sp.nsimplify(sp.expand(e))) == sp.zeros(*M.shape)

P("")
P("P2 Die B--Phasengeschichte traegt das Bit (exakt):")
for s in (s_plus, s_minus):
    P(f"   s = {int(s):+d}: U_s(1/2) auf B- = e^({int(s)*sp.Rational(1,2)}*pi*i)*B- "
      f"(Phase i*({int(s)})): "
      f"{exakt_null(U(sp.Rational(1,2), s) * bM - sp.exp(sp.I * s * sp.pi / 2) * bM)}")
    assert exakt_null(U(sp.Rational(1, 2), s) * bM - sp.exp(sp.I * s * sp.pi / 2) * bM)
    assert exakt_null(U(sp.Rational(1, 2), s) * bP - bP)   # B+-Referenz
U_half_p = U(sp.Rational(1, 2), s_plus)
U_half_m = U(sp.Rational(1, 2), s_minus)
nicht_global = True
for c in (sp.I, -sp.I, 1, -1):
    if exakt_null(c * U_half_p - U_half_m):
        nicht_global = False
P(f"   U_(+1)(1/2) und U_(-1)(1/2) durch globale Phase ineinander ueberfuehrbar: {nicht_global}")
assert nicht_global, "P2 FEHLGESCHLAGEN"
P("   -> Fuer f < 1 unterscheiden sich die Familien ALS OPERATOREN: das Bit ist nur")
P("      positionsaufgeloest (Teildurchgang) zugaenglich.  (P2 erfuellt)")

# --- P3: Messvorschrift und Prognosen (exakt hergeleitet) ---
P("")
P("P3 Messvorschrift V8 (Teildurchgang f = 1/2, Eingang B-), exakt hergeleitet:")
p_mit_p = verteilung(bM, sp.Rational(1, 2), s_plus, True)
p_mit_m = verteilung(bM, sp.Rational(1, 2), s_minus, True)
p_ohne_p = verteilung(bM, sp.Rational(1, 2), s_plus, False)
p_ohne_m = verteilung(bM, sp.Rational(1, 2), s_minus, False)
P(f"   MIT Shunt pi/2:    P(wandfrei) = {p_mit_p[0]} (s=+1) bzw. {p_mit_m[0]} (s=-1)")
P(f"      [Prognose P3: (1+s)/2 -> 1 bzw. 0]")
P(f"   OHNE Shunt:        P(wandfrei) = {p_ohne_p[0]} (s=+1) bzw. {p_ohne_m[0]} (s=-1)")
P(f"      [Prognose: 1/2 beidseits - die reine +-i-Phase ist betragsblind]")
assert p_mit_p[0] == 1 and p_mit_m[0] == 0, "P3 FEHLGESCHLAGEN (mit Shunt)"
assert p_ohne_p[0] == sp.Rational(1, 2) and p_ohne_m[0] == sp.Rational(1, 2), "P3 FEHLGESCHLAGEN (ohne Shunt)"
P("   -> MIT Phasenreferenz ist P(wandfrei) = (1+s)/2: 0/1-Entscheidung ueber das Bit;")
P("      OHNE Referenz betragsblind. Die Phasenreferenz ist noetig - ehrlich Teil der")
P("      Messvorschrift.  (P3-Herleitung erfuellt)")

# --- P3-Simulation (qiskit, blind - Prognosen stehen oben) ---
P("")
P("P3-Simulation (qiskit 2.6.2, exakte Zustandsvektoren, kein Sampling):")

def prep(eingang, qc):
    if eingang == "B+":
        qc.h(0)
    elif eingang == "B-":
        qc.x(0); qc.h(0)
    # CC: nichts

def qiskit_lauf(eingang, f_num, s, shunt):
    """U_s(f) als 4x4-Operator (exakt aus der Formel, numpy), k779-Schaltung."""
    th = s * np.pi * f_num
    Uh = np.exp(1j * th / 2) * (np.cos(th / 2) * np.eye(2) - 1j * np.sin(th / 2) * np.array([[0, 1], [1, 0]]))
    G = np.zeros((4, 4), dtype=complex)
    e_sh = np.exp(1j * np.pi / 2) if shunt else 1.0
    G[0, 0] = e_sh; G[1, 1] = e_sh
    G[2:4, 2:4] = Uh
    qc = QuantumCircuit(2)
    prep(eingang, qc)
    qc.h(1)
    st = Statevector.from_instruction(qc).evolve(Operator(G))
    qc2 = QuantumCircuit(2); qc2.h(1)
    st = st.evolve(Operator(qc2))
    p = np.abs(np.asarray(st.data)) ** 2
    return float(np.real(p[0] + p[1])), float(np.real(p[0] + p[2]))  # P_wandfrei, P_CC

ok7 = True
for name in ("B+", "B-", "CC"):
    for shunt in (False, True):
        a = qiskit_lauf(name, 1.0, +1, shunt)
        b = qiskit_lauf(name, 1.0, -1, shunt)
        gleich = abs(a[0] - b[0]) < 1e-12 and abs(a[1] - b[1]) < 1e-12
        ok7 = ok7 and gleich
        sh = "mit Shunt" if shunt else "ohne Shunt"
        P(f"   V7 {name} ({sh}): s=+1 -> P(wandfrei) = {a[0]:.12f}   s=-1 identisch: {gleich}")
assert ok7, "P3 V7 FEHLGESCHLAGEN"
P("   -> V7 bestaetigt P1: das H539-Protokoll (und jede Einzeldurchgangs-Variante) ist")
P("      bit-blind.")

v8_p = qiskit_lauf("B-", 0.5, +1, True)
v8_m = qiskit_lauf("B-", 0.5, -1, True)
P(f"   V8 (Teildurchgang 1/2, B-, mit Shunt): s=+1 -> P(wandfrei) = {v8_p[0]:.12f} [Prognose 1];"
  f"  s=-1 -> {v8_m[0]:.12f} [Prognose 0]")
assert abs(v8_p[0] - 1) < 1e-12 and abs(v8_m[0]) < 1e-12, "P3 V8 FEHLGESCHLAGEN"
P("   -> V8 bestaetigt die Herleitung: 0/1-Entscheidung ueber das Bit.")
v8o_p = qiskit_lauf("B-", 0.5, +1, False)
v8o_m = qiskit_lauf("B-", 0.5, -1, False)
P(f"   V8 ohne Shunt: s=+1 -> {v8o_p[0]:.12f};  s=-1 -> {v8o_m[0]:.12f}  [Prognose 1/2 beidseits]")
assert abs(v8o_p[0] - 0.5) < 1e-12 and abs(v8o_m[0] - 0.5) < 1e-12, "P3 V8o FEHLGESCHLAGEN"
qc9 = QuantumCircuit(2)
qc9.x(0); qc9.h(0); qc9.h(1)
st9 = Statevector.from_instruction(qc9).evolve(Operator(np.diag([np.exp(1j * np.pi / 2)] * 2 + [1, 1])))
st9 = st9.evolve(Operator(QuantumCircuit(2)))  # kein Wand-Gate
qcH = QuantumCircuit(2); qcH.h(1)
st9 = st9.evolve(Operator(qcH))
p9 = np.abs(np.asarray(st9.data)) ** 2
P(f"   V9 Nullmodell (kein Gate, mit Shunt, B-): P(wandfrei) = {float(np.real(p9[0] + p9[1])):.12f} [Prognose 1/2]")
assert abs(float(np.real(p9[0] + p9[1])) - 0.5) < 1e-12, "P3 V9 FEHLGESCHLAGEN"
P("   -> V9 unterscheidbar von V8.  (P3-Simulation erfuellt)")

# --- P4: Buchfuehrung / H540-Eintrag ---
P("")
P("P4 Buchfuehrung - der H540-Eintrag (Registrierung):")
P("   H540 (Drehsinn/Klebungs-Orientierung, das Bit der Wandkette):")
P("   AUSSAGE: Die Klebungs-Orientierung der Wand (Sektorfolge = I1-Face) ist die der")
P("   +Familie: die Blatt-Phase laeuft GLEICHSINNIG zum Umlauf (Drehsinn s = +1;")
P("   Schliessung K*L = 2*pi*4 + tau_0 mit tau_0 = -2*arctan(3/sqrt(2));")
P("   beta = 0.549417509080936...). Die konjugierte Familie (entgegengesetzte")
P("   Sektorfolge, tau_0^- = -tau_0, beta^- = 0.458738627850603..., Gegensinn) ist")
P("   nicht verwirklicht.")
P("   VORLAEUFIG entschieden: durch das m_W-Fenster (Bestand: beta+ im Fenster, beta-")
P("   fuer kein k - k787 P3).")
P("   OPERATIV entscheidend: positionsaufgeloeste Interferometrie V8 (k788 P3):")
P("   TEILDURCHGANG f = 1/2, Eingang B-, pi/2-Phasenreferenz auf dem wandfreien Arm:")
P("   P(wandfrei) = (1+s)/2 - s = +1 gibt 1, s = -1 gibt 0. OHNE Referenz betragsblind")
P("   (1/2 beidseits); mit VOLLEM Durchgang bit-blind (U_s(1) = X exakt beidseits).")
P("   Das dokumentierte H539-Protokoll (V1-V6) bleibt unberuehrt - es entscheidet H539.")
P("   WIDERLEGT_WENN: die V8-Messung liefert die s = -1-Verteilung (Gegensinn) bzw. die")
P("   Schliessung beta^- = 0.458738627850603 wird als realisiert verifiziert.")
P("   VORAB-Commits: e6f506b8 (k787, beide Familien exakt) + dieser Commit (k788,")
P("   Pfadmodell, Messvorschrift und Prognosen vor jedem physikalischen Test).")
P("   Realisierbarkeit des Teildurchgangs ist Teil des experimentellen Programms (wie")
P("   bei H539: die Simulation ersetzt den physikalischen Test nicht).")

P("")
P("URTEIL (vorab festgelegte Kriterien alle erfuellt): H540 ist registriert. Die")
P("Registrierung trennt sauber: H539 = der Endwert des Durchgangs (U_s(1) = X exakt in")
P("beiden Familien - JEDES Einzeldurchgangs-Protokoll ist bit-blind, P1/P1b/V7); H540 =")
P("die B--Phasengeschichte (das Bit, nur positionsaufgeloest mit Phasenreferenz lesbar:")
P("P(wandfrei) = (1+s)/2 unter V8, P2/P3/V8). Die vorlaeufige Entscheidung bleibt beim")
P("m_W-Fenster (+Familie); die operative Entscheidung ist nun als Protokoll fixiert.")

with open("run/k788_out.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
print("\n[OK] Ausgabe nach run/k788_out.txt")
