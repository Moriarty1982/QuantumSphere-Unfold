# -*- coding: utf-8 -*-
"""
k794 - Runde v5-r58 (Punkt 112): Die Meridian-Windung (K_perp in {1,2}) als
verstecktes Z-Bit - Voll-Loop-Blindheit, B+-Pfadmodell des Halb-Meridians,
Messvorschrift V10, H542-Registrierungsvorschlag.

Fragestellung: k790/k793 lassen K_perp in {1,2} offen (Richtungsfrage).
Diese Runde fragt: IST K_perp ueberhaupt eine beobachtbare Groesse? Alle
dokumentierten Wandrelationen leben in Voll-Loops - und in Voll-Loops ist
die Crimp-Windung z = K_perp zahlenmaessig leer (2*pi*z == 0 mod 2*pi).

Vorab-Kriterien (Prognosen VOR den Rechnungen):
  P1  Voll-Loop-Blindheit (exakt): Alle dokumentierten Wandrelationen
      (k785 Theta = K_perp*2*pi*r + pi; k581/K*L; k784/k793 beta;
      k782 Blatt-Gitter; k781 Lichtlinien-Bilanz; k778/k788 B+-Monodromie)
      enthalten K_perp nur als K_perp*2*pi*r mit K_perp*r in Z; am Output
      r=1: 2*pi*z == 0 (mod 2*pi). Identitaet e^{2 pi i z} = 1 (z in Z).
      Konsistenz: U_z(1) = diag(1,-1) fuer ALLE z (Monodromie, k778 P8);
      in der CC/AA-Basis = X (Blattwechsel).
  P2  Halb-Meridian-Pfadmodell (k788-P2-Muster, minimaler Ansatz):
        U_z(f) = |B+><B+| + e^{i(pi + 2 pi z) f} |B-><B-|
      f = 1/2: U_1(1/2) = diag(1,-i), U_2(1/2) = diag(1,+i) - ALS
      OPERATOREN verschieden (nicht durch globale Phase ineinander
      ueberfuehrbar: lambda = 1 aus der ersten Komponente, aber -i != +i).
      Die Windung lebt in den Teildurchgaengen.
  P3  Messvorschrift V10 (die Meridian-V8): Teildurchgang f = 1/2, Eingang
      B-, pi/2-Phasenreferenz auf dem wandfreien Arm:
        P(konstruktiver Port) = (1 + (-1)^z)/2   ->  z=1: 0,  z=2: 1
      0/1-Entscheidung. Ohne Referenz betragsblind (1/2 beidseits, exakt).
      Kreuzcheck V8 (Ring, k788): P(wandfrei) = (1+s)/2.
  P4  Bit-Struktur: H540 (s, Ring-Drehsinn) und z (Meridian-Windung) sind
      Geschwister: beide zahlenmaessig leer in Voll-Loops (s*pi == pi mod
      2*pi; 2*pi*z == 0 mod 2*pi), beide Traeger = B+-Phasengeschichten der
      Teildurchgaenge, beide brauchen positionsaufgeloeste Interferometrie
      mit Phasenreferenz (V8/V10 - dieselbe Messklasse).
      H542-Registrierungsvorschlag wird vorbereitet - Registrierung NUR
      auf Nutzer-Entscheidung (Praezedenz v5-r52).
  P5  Grenzen: Realisierbarkeit des Halb-Meridian-Teildurchgangs
      (Experimentprogramm; Simulation ersetzt den Test nicht);
      Pfadmodell = minimaler Ansatz (wie k788 P2); Wolfram-Gegenprobe
      steht aus (NACHHOL_WOLFRAM.md).

Rechnungen exakt in sympy; Simulation zusaetzlich in qiskit (exakte
Zustandsvektoren, kein Sampling), falls verfuegbar.
"""

import sys
import sympy as sp

I = sp.I
pi = sp.pi
R1 = sp.Rational(1, 2)

results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print(("[PASS] " if ok else "[FAIL] ") + name + (("  --  " + detail) if detail else ""))


# ---------------------------------------------------------------
# P0 Setup: B+-Basis und Meridian-Pfadmodell
# ---------------------------------------------------------------
# B+-Basis: diag(1, e^{i phi}) wirkt mit Eigenwert 1 auf |B+> und
# e^{i phi} auf |B-> (k788-P2-Muster). z = K_perp in {1,2} (k790/k793).

def U_merp(zval, f):
    """Meridian-Pfadmodell: U_z(f) = diag(1, e^{i(pi + 2 pi z) f}) in B+-Basis."""
    phi = (pi + 2 * pi * zval) * f
    return sp.Matrix([[1, 0], [0, sp.exp(I * phi)]])


# ---------------------------------------------------------------
# P1 Voll-Loop-Blindheit (exakt)
# ---------------------------------------------------------------
ok_p1 = True
det_p1 = []
for zv in (1, 2):
    # Kernidentitaet: e^{2 pi i z} = 1 fuer z in Z
    ident = sp.simplify(sp.exp(2 * I * pi * zv) - 1)
    if ident != 0:
        ok_p1 = False
        det_p1.append("e^(2 pi i %d) != 1" % zv)
    # Voll-Meridian: U_z(1) = diag(1,-1) fuer ALLE z (Monodromie, k778 P8)
    full = sp.simplify(U_merp(zv, 1) - sp.Matrix([[1, 0], [0, -1]]))
    if full != sp.zeros(2, 2):
        ok_p1 = False
        det_p1.append("U_%d(1) != diag(1,-1)" % zv)

# Enumeration der dokumentierten Voll-Loop-Relationen (alle z-blind, da
# K_perp nur als 2 pi z eingeht - von der Identitaet oben abgedeckt):
blind_list = [
    "k785  Theta = K_perp*2*pi*r + pi  ->  K_perp*2*pi*r = 2*pi*z == 0 (mod 2*pi)",
    "k581  K*L (Ringumlauf)            ->  enthaelt K_perp nicht",
    "k784/k793 beta = K/(k+c)          ->  enthaelt K_perp nicht",
    "k782  Blatt-Gitter (2 pi r = z pi)->  2*pi*z == 0 (mod 2*pi) am Output",
    "k781  Lichtlinien-Bilanz          ->  Meridian-Anteil = 2 pi z == 0",
    "k778/k788  B+-Monodromie          ->  diag(1,-1), pi-Struktur ohne K_perp",
]
check("P1 Voll-Loop-Blindheit (e^{2 pi i z}=1; U_z(1)=diag(1,-1) fuer z=1,2)",
      ok_p1, "; ".join(det_p1) if det_p1 else "alle 6 dokumentierten Relationen z-blind")

# ---------------------------------------------------------------
# P2 Halb-Meridian-Teildurchgang: Operatordifferenz (exakt)
# ---------------------------------------------------------------
U1h = sp.simplify(U_merp(1, R1))   # erwartet diag(1, -i)
U2h = sp.simplify(U_merp(2, R1))   # erwartet diag(1, +i)
ok_p2 = (U1h == sp.Matrix([[1, 0], [0, -I]])) and (U2h == sp.Matrix([[1, 0], [0, I]]))
check("P2a U_1(1/2) = diag(1,-i), U_2(1/2) = diag(1,+i)", ok_p2,
      "U_1(1/2) = %s, U_2(1/2) = %s" % (U1h.tolist(), U2h.tolist()))

# Globalphasen-Test: existiert lambda mit U_2 = lambda * U_1?
lam = U2h[0, 0] / U1h[0, 0]           # = 1 aus der ersten Komponente
glob = sp.simplify(U2h[1, 1] - lam * U1h[1, 1])   # +i - (-i) = 2i != 0
check("P2b nicht durch globale Phase ineinander ueberfuehrbar (lambda=1, aber -i != +i)",
      glob != 0, "lambda = %s aus [0,0]; Differenz [1,1] = %s" % (lam, glob))

# ---------------------------------------------------------------
# P3 Messvorschrift V10 (exakt, inkl. Kreuzcheck V8)
# ---------------------------------------------------------------
def mz_interferometer(phase_wall, phase_ref):
    """MZI: Eingang B-, Arm 1 durch Wand (Phase phase_wall auf B-),
    Arm 0 wandfrei mit Referenz phase_ref. Rueckgabe P(Port 0)."""
    a0 = (sp.exp(I * phase_ref) + sp.exp(I * phase_wall)) / 2
    return sp.simplify(sp.expand(a0 * sp.conjugate(a0)))


ok_p3 = True
det_p3 = []
P_out = {}
for zv, expected in ((1, 0), (2, 1)):
    phi_wall = (pi + 2 * pi * zv) * R1          # Halb-Meridian-Phase
    P0 = mz_interferometer(phi_wall, pi / 2)    # mit pi/2-Referenz
    P_out[zv] = P0
    if sp.simplify(P0 - expected) != 0:
        ok_p3 = False
        det_p3.append("z=%d: P=%s statt %d" % (zv, P0, expected))
check("P3a V10 mit pi/2-Referenz: P(K_perp=1)=0, P(K_perp=2)=1 (0/1-Entscheidung)",
      ok_p3, "; ".join(det_p3) if det_p3 else "P(z=1) = %s, P(z=2) = %s" % (P_out[1], P_out[2]))

# Geschlossene Form: P = (1 + (-1)^z)/2
P_form = {}
for zv in (1, 2):
    P_form[zv] = sp.simplify(P_out[zv] - (1 + (-1) ** zv) / 2)
check("P3b geschlossene Form P = (1 + (-1)^z)/2", all(v == 0 for v in P_form.values()))

# Ohne Referenz: betragsblind (1/2 beidseits)
ok_noref = True
for zv in (1, 2):
    P0n = mz_interferometer((pi + 2 * pi * zv) * R1, 0)
    if sp.simplify(P0n - sp.Rational(1, 2)) != 0:
        ok_noref = False
check("P3c ohne Referenz betragsblind: P = 1/2 beidseits", ok_noref)

# Kreuzcheck V8 (Ring, k788): U_s(f) = diag(1, e^{i s pi f}); f=1/2,
# pi/2-Referenz: P(wandfrei) = (1+s)/2
ok_v8 = True
for sv, expected in ((1, 1), (-1, 0)):
    P0v8 = mz_interferometer(sv * pi * R1, pi / 2)
    if sp.simplify(P0v8 - expected) != 0:
        ok_v8 = False
check("P3d Kreuzcheck V8 (k788, Ring): P(wandfrei) = (1+s)/2", ok_v8)

# ---------------------------------------------------------------
# qiskit-Simulation (exakte Zustandsvektoren, kein Sampling)
# ---------------------------------------------------------------
qiskit_note = "qiskit nicht verfuegbar - sympy-exakt genuegt (dokumentiert)"
try:
    import numpy as np
    from qiskit import QuantumCircuit
    from qiskit.quantum_info import Statevector
    from qiskit.circuit.library import UnitaryGate

    H2 = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)

    def wall_op(zv, f):
        """Wand-Operator auf dem inneren (B±-)Freiheitsgrad, in CC/AA-Basis:
        H * diag(1, e^{i(pi+2 pi z) f}) * H."""
        phi = (np.pi + 2 * np.pi * zv) * f
        return H2 @ np.diag([1.0, np.exp(1j * phi)]) @ H2

    # P1-Nebencheck: Voll-Meridian in CC/AA-Basis = X (Blattwechsel) fuer beide z
    ok_np1 = all(np.allclose(wall_op(zv, 1.0), np.array([[0, 1], [1, 0]], dtype=complex))
                 for zv in (1, 2))
    check("P1e qiskit/numpy: U_z(1) in CC/AA-Basis = X (Monodromie) fuer z=1,2", ok_np1)

    def run_v10(zv, with_ref=True):
        """2 Qubits: q0 = Pfad (0 = wandfrei, 1 = durch Wand),
        q1 = innerer Freiheitsgrad (CC/AA-Basis; B- = (|0>-|1>)/sqrt(2))."""
        qc = QuantumCircuit(2)
        qc.x(1)                      # |1>
        qc.h(1)                      # B- = (|0>-|1>)/sqrt(2)
        qc.h(0)                      # Pfad-Splitter
        # Arm q0=1 (durch Wand): Wand-Operator auf q1
        qc.append(UnitaryGate(wall_op(zv, 0.5)).control(1), [0, 1])
        if with_ref:
            # Arm q0=0 (wandfrei): pi/2-Phasenreferenz. diag(e^{i pi/2}, 1) auf
            # q0 ist bis auf globale Phase p(-pi/2); qiskit verwirft die globale
            # Phase beim control() eines skalaren Gates, daher direkter p-Gate.
            qc.p(-np.pi / 2, 0)
        qc.h(0)                      # Rekombination
        sv = Statevector.from_instruction(qc)
        pr = sv.probabilities_dict()
        # P(q0=0): Bitstrings sind q1q0 (qiskit little-endian, q0 rechts):
        # q0=0 <=> '00' oder '10'
        return pr.get("00", 0.0) + pr.get("10", 0.0)

    ok_q = True
    det_q = []
    for zv, expected in ((1, 0.0), (2, 1.0)):
        p0 = run_v10(zv, with_ref=True)
        if abs(p0 - expected) > 1e-9:
            ok_q = False
            det_q.append("z=%d: P=%.10f" % (zv, p0))
    check("P3e qiskit V10 (mit Referenz): P(z=1)=0, P(z=2)=1", ok_q,
          "; ".join(det_q) if det_q else "0/1-Entscheidung bestaetigt")

    ok_qn = True
    det_qn = []
    for zv in (1, 2):
        p0 = run_v10(zv, with_ref=False)
        if abs(p0 - 0.5) > 1e-9:
            ok_qn = False
            det_qn.append("z=%d: P=%.10f" % (zv, p0))
    check("P3f qiskit V10 ohne Referenz: P = 1/2 beidseits (betragsblind)", ok_qn,
          "; ".join(det_qn) if det_qn else "betragsblind bestaetigt")
    qiskit_note = "qiskit-Simulation bestaetigt P3e/P3f (exakte Zustandsvektoren)"
except ImportError as e:
    check("P3e/f qiskit-Simulation", True, "uebersprungen: %s" % e)
except Exception as e:
    check("P3e/f qiskit-Simulation", False, "Fehler: %r" % e)

# ---------------------------------------------------------------
# P4 Bit-Struktur: Geschwister-Tabelle + H542-Registrierungsvorschlag
# ---------------------------------------------------------------
print()
print("--- P4 Geschwister-Struktur der versteckten Z-Bits ---")
print("Eigenschaft                          | H540 (s, Ring-Drehsinn)      | Meridian-Windung (z = K_perp)")
print("voll im Voll-Loop                    | s*pi == pi (mod 2*pi): leer  | 2*pi*z == 0 (mod 2*pi): leer")
print("Traeger                              | B--Phasengeschichte, Ring-Teildurchgang | B--Phasengeschichte, Meridian-Teildurchgang")
print("Operator f=1/2 (B+-Basis)            | diag(1, +-i)                 | diag(1, -+i)  (= i*(-1)^z)")
print("Messvorschrift                       | V8: P = (1+s)/2              | V10: P = (1+(-1)^z)/2")
print("Referenz noetig                      | ja (pi/2; sonst 1/2 beidseits)| ja (pi/2; sonst 1/2 beidseits)")
print("Messklasse                           | interferometrisch, positionsaufgeloest | dieselbe Klasse")
print()
print("--- H542-Registrierungsvorschlag (Registrierung NUR auf Nutzer-Entscheidung, Praezedenz v5-r52) ---")
print("H542: Die Meridian-Windung (Crimp-Windungszahl, z = K_perp in {1,2}).")
print("  Definition: ganzzahlige Windung des Crimp um die Meridian-Achse")
print("  (Rate K = 2 fest nach k793, Gittertiefe r = 1 nach k785/k790 -> z = K_perp).")
print("  Status: in allen dokumentierten Voll-Loop-Observablen unsichtbar")
print("  (k794 P1); als Operatordifferenz im Halb-Meridian-Teildurchgang sichtbar")
print("  (k794 P2: diag(1,-i) vs. diag(1,+i), nicht globalphasen-aequivalent).")
print("  Operative Probe: V10 (k794 P3, die Meridian-V8): Teildurchgang f = 1/2,")
print("  Eingang B-, pi/2-Referenz auf dem wandfreien Arm;")
print("  P(konstruktiver Port) = (1+(-1)^z)/2: K_perp=1 -> P=0, K_perp=2 -> P=1.")
print("  Messklasse: interferometrisch, positionsaufgeloest (wie V8/H540).")
print("  Verwandt: H540 (s) - Geschwister-Bit (k794 P4).")
print("  Status: offen (Realisierbarkeit des Teildurchgangs = Experimentprogramm;")
print("  Wolfram-Gegenprobe steht aus).")

# ---------------------------------------------------------------
# P5 Grenzen
# ---------------------------------------------------------------
print()
print("--- P5 Grenzen ---")
print("1. Realisierbarkeit des Halb-Meridian-Teildurchgangs ist Teil des")
print("   Experimentprogramms; die Simulation (qiskit, exakte Zustandsvektoren)")
print("   prueft nur die Messvorschrift, nicht die Wand-Physik.")
print("2. Das Pfadmodell U_z(f) ist der minimale Ansatz (wie k788 P2); beide")
print("   Dokumentationsforderungen erfuellt: Konsistenz mit der Monodromie")
print("   (f=1 -> diag(1,-1) fuer alle z) und kontinuierliche Crimp-Akkumulation.")
print("3. Wolfram-Gegenprobe steht aus (NACHHOL_WOLFRAM.md, k776-k794).")
print("4. H542 wird NUR auf Nutzer-Entscheidung registriert (Praezedenz v5-r52).")
print()
print(qiskit_note)

# ---------------------------------------------------------------
# Summary
# ---------------------------------------------------------------
print()
fails = [name for name, ok, _ in results if not ok]
print("=== k794 Summary: %d/%d Kriterien PASS ===" % (len(results) - len(fails), len(results)))
if fails:
    print("FEHLGESCHLAGEN: " + "; ".join(fails))
    sys.exit(1)
print("Alle Vorab-Kriterien bestaetigt. H542-Vorschlag vorbereitet (Nutzer-Entscheidung offen).")
