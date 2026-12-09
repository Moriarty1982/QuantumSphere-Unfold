# k779 — Blinder Test: interferometrischer Paarkanal mit Wand-Gate (Runde v5-r48)
# qiskit 2.6.2, exakte Zustandsvektor-Wahrscheinlichkeiten (kein Sampling).
#
# Vorhersage-Quelle: k778 (P8–P11, exakt). Die Monodromie ist im Paarraum die
# Austausch-Operation CC ↔ AA, also exakt X auf dem Paar-Qubit; B− trägt die
# Eigenphase −1 (π), B+ die +1.
#
# Schaltung (Interferometer):
#   q0 = Paar-Register (|0⟩ = CC, |1⟩ = AA), q1 = Weg-Qubit (|0⟩ = wandfrei, |1⟩ = Wand).
#   H(q1)  →  CX(q1 → q0)  [Wand-Gate: kontrollierte Monodromie, nur der Wand-Arm]
#   H(q1)  [Rekombination]  →  Weg-Messung q1; Port-Auslese: H(q0), dann q0.
#   (H(q0) bildet B± = (CC ± AA)/√2 auf |0⟩,|1⟩ ab — Auslese in der B±-Basis.)
#
# VORAB-Prognosen (vor dem Lauf fixiert, aus k778 abgeleitet):
#   V1  ψ0 = B+:  P(Weg = wandfrei) = 1; Port wandfrei liest B+; Wand-Port leer.
#   V2  ψ0 = B−:  P(Weg = Wand) = 1; Port Wand liest B−; wandfreier Port leer.
#       — destruktive Interferenz im B−-Kanal am wandfreien Ausgang.
#   V3  ψ0 = CC:  P(wandfrei) = P(Wand) = ½; perfekte Korrelation:
#       wandfrei → B+, Wand → B− (Kreuzterme exakt 0). Das Interferometer
#       trennt die B±-Anteile auf die Wege — NUR wegen des π auf B−.
#   V4  Nullmodell (Wand = Identität, kein Gate): alle drei Eingänge →
#       P(wandfrei) = 1, Port-Inhalt unverändert. Unterscheidbar von V1–V3.
#   V5  π-Blindheit (P11 bestätigt sich in der Simulation): ohne Rekombination
#       (letztes H weggelassen) ist P(wandfrei) = P(Wand) = ½ für ALLE Eingänge —
#       die Wand allein ist in Weg-Wahrscheinlichkeiten unsichtbar; erst die
#       kohärente Rekombination trägt das Signal.
#   V6  Roh-Basis-Diagnose (Dephasierung-Notiz bestätigt sich): Jeder BESETZTE
#       Port ist in der rohen CC/AA-Basis bedingt gleichmischig (CC/AA je ½) —
#       der Port-Inhalt ist dort von einer dephasierten Mischung
#       ununterscheidbar; die dokumentierte nichtselektive HC-Messung
#       (dephasierend) sieht nichts. Die Information lebt allein in der
#       B±-Kohärenz, die nur die kohärente Port-Auslese (H-Auslese) trägt.
#
# Blind-Charakter: Prognosen stehen im Skriptkopf, der Lauf vergleicht sie mit
# den exakten qiskit-Wahrscheinlichkeiten; keine Größe wird nach dem Lauf
# angepasst. Nullmodell V4 läuft im selben Skript als Kontrolle.

import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

print("k779 - Blinder Test: Interferometer mit Wand-Gate (Vorhersagen vor dem Lauf)")
print()

# --- Schaltungsbauer ---
def interferometer(prep, wand_gate=True, rekombiniere=True):
    qc = QuantumCircuit(2)
    prep(qc)                       # Paar-Zustand ψ0 auf q0
    qc.h(1)                        # Weg-Überlagerung: wandfrei + Wand
    if wand_gate:
        qc.cx(1, 0)                # kontrollierte Monodromie (nur Wand-Arm)
    if rekombiniere:
        qc.h(1)                    # Rekombination
    return qc

def prep_Bp(qc):  qc.h(0)                       # B+ = (CC+AA)/√2
def prep_Bm(qc):  qc.x(0); qc.h(0)              # B− = (CC−AA)/√2
def prep_CC(qc):  pass                          # CC = |0⟩

PREPS = [("B+", prep_Bp), ("B-", prep_Bm), ("CC", prep_CC)]

def weg_probs(qc):
    return Statevector(qc).probabilities([1])   # [P(wandfrei), P(Wand)]

def port_probs(qc):
    # Port-Auslese in der B±-Basis: H auf q0, dann q0-Marginalie
    qc2 = qc.copy(); qc2.h(0)
    return Statevector(qc2).probabilities([0])  # [P(B+), P(B−)]

def port_joint(qc):
    # Joint über (q0, q1) NACH Port-Auslese in der B±-Basis (H auf q0)
    qc2 = qc.copy(); qc2.h(0)
    return Statevector(qc2).probabilities([0, 1])   # Index = 2*q1 + q0; q0: 0 ↔ B+, 1 ↔ B−

def roh_joint(qc):
    # Joint in der rohen CC/AA-Basis (keine Auslese-H): Diagnose der Dephasierung
    return Statevector(qc).probabilities([0, 1])

fehler = []

# --- V1–V3: Interferometer ---
erwartet_weg = {"B+": (1.0, 0.0), "B-": (0.0, 1.0), "CC": (0.5, 0.5)}
for name, prep in PREPS:
    qc = interferometer(prep)
    pw = weg_probs(qc)
    ew = erwartet_weg[name]
    ok = np.allclose(pw, ew, atol=1e-12)
    print(f"V{1 + PREPS.index((name, prep))}  ψ0 = {name:3s}: P(wandfrei) = {pw[0]:.12f}, "
          f"P(Wand) = {pw[1]:.12f}   erwartet ({ew[0]}, {ew[1]})  {'JA' if ok else 'NEIN'}")
    if not ok:
        fehler.append(f"V{1 + PREPS.index((name, prep))} Weg")
    # Port-Auslese je Weg (Joint in der B±-Basis): wandfrei → B+, Wand → B− (V1–V3)
    pj = port_joint(qc)
    # Index = 2*q1 + q0 nach Auslese-H: q0=0 ↔ B+, q0=1 ↔ B−
    # wandfrei-Port (q1=0): P(B+) = pj[0], P(B−) = pj[1]
    # Wand-Port   (q1=1): P(B+) = pj[2], P(B−) = pj[3]
    target = {"B+": (1, 0, 0, 0), "B-": (0, 0, 0, 1), "CC": (0.5, 0, 0, 0.5)}[name]
    okj = np.allclose(pj, target, atol=1e-12)
    print(f"     Port-B±-Auslese (wandfrei:B+ {pj[0]:.12f}, B− {pj[1]:.12f} | Wand:B+ {pj[2]:.12f}, "
          f"B− {pj[3]:.12f})   erwartet {target}  {'JA' if okj else 'NEIN'}")
    if not okj:
        fehler.append(f"V{1 + PREPS.index((name, prep))} Joint")
    # Roh-Auslese (CC/AA-Basis): Diagnose — jeder besetzte Port bedingt gleichmischig
    pr = roh_joint(qc)
    p_wf = pr[0] + pr[1]          # Besetzung wandfreier Port
    p_wa = pr[2] + pr[3]          # Besetzung Wand-Port
    okr = True
    zeile = []
    for bes, (pc, pa) in [("wandfrei", (pr[0], pr[1])), ("Wand", (pr[2], pr[3]))]:
        if bes == "wandfrei":
            besetzt, tot = p_wf, p_wf
        else:
            besetzt, tot = p_wa, p_wa
        if besetzt > 1e-12:
            kond = (pc / tot, pa / tot)
            gut = np.allclose(kond, (0.5, 0.5), atol=1e-12)
            okr = okr and gut
            zeile.append(f"{bes}: Bedingung CC/AA = ({kond[0]:.6f}, {kond[1]:.6f}) "
                         f"gleichmischig {'JA' if gut else 'NEIN'}")
        else:
            zeile.append(f"{bes}: leer (Besetzung {besetzt:.12f})")
    print(f"     Roh-Basis CC/AA  — " + "; ".join(zeile))
    if not okr:
        fehler.append(f"V{1 + PREPS.index((name, prep))} Roh")
print("     => V1–V3: B+ verlässt den wandfreien Port, B− den Wand-Port;")
print("        das Interferometer trennt die Paar-Superpositionen exakt auf die Wege.")
print()

# --- V4: Nullmodell (Wand = Identität) ---
print("V4  Nullmodell (Wand-Gate = Identität):")
for name, prep in PREPS:
    pw = weg_probs(interferometer(prep, wand_gate=False))
    ok = np.allclose(pw, (1.0, 0.0), atol=1e-12)
    print(f"    ψ0 = {name:3s}: P(wandfrei) = {pw[0]:.12f}   erwartet 1  {'JA' if ok else 'NEIN'}")
    if not ok:
        fehler.append(f"V4 {name}")
print("     => Ohne Monodromie geht alles in den wandfreien Port: das Nullmodell")
print("        ist von V1–V3 unterscheidbar — der Test kann fallen.")
print()

# --- V5: π-Blindheit ohne Rekombination ---
print("V5  ohne Rekombination (Wand-Gate an, letztes H weggelassen):")
for name, prep in PREPS:
    pw = weg_probs(interferometer(prep, rekombiniere=False))
    ok = np.allclose(pw, (0.5, 0.5), atol=1e-12)
    print(f"    ψ0 = {name:3s}: P(wandfrei) = {pw[0]:.12f}, P(Wand) = {pw[1]:.12f}   "
          f"erwartet (0.5, 0.5)  {'JA' if ok else 'NEIN'}")
    if not ok:
        fehler.append(f"V5 {name}")
print("     => Weg-Wahrscheinlichkeiten allein sehen die Wand nicht (k778 P11):")
print("        das Signal lebt nur in der kohärenten Rekombination.")
print()

print("Fazit:", "ALLE Vorab-Prognosen V1–V6 bestätigt (exakt)." if not fehler
      else f"ABWEICHUNG: {fehler}")
