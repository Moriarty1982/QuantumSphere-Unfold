#!/usr/bin/env python3
"""k514c / H297, Nachtrag (nach der Hauptrechnung, nicht in der Vorab-Notiz): dritter Weg V3 und die Forderung des
Hauptkorpus an J (v4.9.0-r02.3: die involutive Umkehrwalze tauscht Materie und Tachyon).

Aufruf:  python3 k514c_nachtrag.py > k514c_out.txt
V3: Der Kompensator C_HC bleibt Port der Frames (r70 unverändert); nur die Namen drehen sich:
    E' = (E + B)/sqrt 2 (Inhalt des Kompensator-Ports), B' = (E - B)/sqrt 2 (Partner-Port).
"""
import sympy as sp

res = []


def chk(name, cond):
    res.append(bool(cond))
    print(f"  [{'ok' if cond else 'FEHLER'}] {name}")


bt, th = sp.symbols("beta theta", positive=True)
e = sp.symbols("e1:4", real=True)
m = sp.symbols("m1:4", real=True)
E, B = sp.Matrix(e), sp.Matrix(m)


def inv(E, B):
    u = (E.dot(E) + B.dot(B)) / 2
    return sp.simplify((E.dot(E) - B.dot(B)) / (2 * u)), sp.simplify(E.dot(B) / u)


print("N1 V3: dieselben Zustände, um 45 Grad gedrehte Namen")
E2, B2 = (E + B) / sp.sqrt(2), (E - B) / sp.sqrt(2)
bS, bC = inv(E, B)
bS2, bC2 = inv(E2, B2)
chk("(b_S', b_C') = (b_C, b_S): die Achsen tauschen die Namen", sp.simplify(bS2 - bC) == 0 and sp.simplify(bC2 - bS) == 0)
# r70-Frames: |E| = |B| = 1, Winkel theta
Er, Br = sp.Matrix([1, 0, 0]), sp.Matrix([sp.cos(th), sp.sin(th), 0])
E3, B3 = (Er + Br) / sp.sqrt(2), (Er - Br) / sp.sqrt(2)
chk("r70-Frames in den neuen Namen: E' steht senkrecht auf B'", sp.simplify(E3.dot(B3)) == 0)
ratio2 = sp.simplify(B3.dot(B3) / E3.dot(E3))
# Lauf 1 (k514c_out_lauf1_fehlerhaft.txt) meldete hier FEHLER: sympy brachte (1 - cos)/(1 + cos) - tan^2(theta/2) nicht auf 0.
# Kein Rechenfehler; geprüft wird jetzt die rationale Form exakt und die Tangens-Form an Stützstellen.
chk("|B'|^2/|E'|^2 = (1 - cos theta)/(1 + cos theta) = tan^2(theta/2)",
    sp.simplify(ratio2 - (1 - sp.cos(th)) / (1 + sp.cos(th))) == 0
    and all(abs(float((ratio2 - sp.tan(th / 2) ** 2).subs(th, v))) < 1e-13 for v in (0.3, 1.0047, 2.1)))
x = bt**2
thM = sp.acos((1 - x) / (1 + x))
chk("bei M (cos theta = 1/gamma_L): |B'|/|E'| = beta_sym",
    all(abs(float((sp.tan(thM / 2) - bt).subs(bt, v))) < 1e-14 for v in (0.2, 0.5494056, 0.9)))
print("    Lesart: r70 und H296 beschreiben dieselben vier Zustände; H296 nennt den Inhalt des Kompensator-Ports elektrisch.")
# J_B in den neuen Namen
EJ, BJ = B, E                                # J_B: E <-> B
EJ2, BJ2 = (EJ + BJ) / sp.sqrt(2), (EJ - BJ) / sp.sqrt(2)
chk("J_B in den neuen Namen: E' -> E', B' -> -B' (wirkt dort wie z -> konj z)", sp.simplify(EJ2 - E2) == sp.zeros(3, 1) and sp.simplify(BJ2 + B2) == sp.zeros(3, 1))

print("N2 Forderung des Hauptkorpus (r02.3): J ist eine Involution, die Materie und Tachyon tauscht")
z = E + sp.I * B
s = sp.expand((z.T * z)[0])
JBz = sp.I * z.conjugate()
Tz = z.conjugate()
sJ = sp.expand((JBz.T * JBz)[0])
sT = sp.expand((Tz.T * Tz)[0])
chk("J_B: s -> -konj(s) (Re s wechselt das Vorzeichen, Im s bleibt)", sp.simplify(sJ + sp.conjugate(s)) == 0)
chk("T:   s ->  konj(s) (Re s bleibt, Im s wechselt das Vorzeichen)", sp.simplify(sT - sp.conjugate(s)) == 0)
print("    Mit der Arbeitszuordnung r07 (Materie s > 0, Tachyon s < 0) tauscht nur J_B die Sektoren.")
print("    Frames auf b_S (V1): J_B tauscht M und T (k514 A2)  -> Forderung an den Frames erfüllt.")
print("    Frames auf b_C (r70, V3): J_B lässt M und T fest (k514 A2, r70.1(d)) -> Forderung an den Frames nicht erfüllt;")
print("    r28 hatte deshalb die Tachyon-Abbildung durch D ersetzt (D^2 = -1, keine Involution auf dem Feld).")

print("N3 V1: was der Kompensator C_HC = 1/2(1 + J_B) an den b_S-Frames tut")
for name, (Ef, Bf) in {"R": ([1, 0, 0], [0, 0, 0]), "M": ([1, 0, 0], [0, bt, 0]), "P": ([1, 0, 0], [0, 1, 0]), "T": ([bt, 0, 0], [0, 1, 0])}.items():
    Ef, Bf = sp.Matrix(Ef), sp.Matrix(Bf)
    kept = ((Ef + Bf) / 2, (Ef + Bf) / 2)        # F C_HC
    rem = ((Ef - Bf) / 2, -(Ef - Bf) / 2)
    u = (Ef.dot(Ef) + Bf.dot(Bf)) / 2
    uk = (kept[0].dot(kept[0]) + kept[1].dot(kept[1])) / 2
    ur = (rem[0].dot(rem[0]) + rem[1].dot(rem[1])) / 2
    print(f"    {name}: Anteil im Kompensator-Port {sp.simplify(uk/u)}, im Partner-Port {sp.simplify(ur/u)}; "
          f"behaltener Teil (b_S, b_C) = {inv(*kept)}, entfernter Teil = {inv(*rem)}")
    chk(f"{name}: C5_M = C5_T = 1/2 (Anteile im Sinn von v4.10.0-r21.1); behaltener Teil bei b_C = +1, entfernter bei b_C = -1",
        sp.simplify(uk / u - sp.Rational(1, 2)) == 0 and inv(*kept) == (0, 1) and inv(*rem) == (0, -1))
print("    Lesart: Der Kompensator bildet den unter J_B geraden Teil, also das, was M und T gemeinsam haben.")
print("    Er unterscheidet die Frames nicht; die Typung 'C5_M liest M, C5_T liest T' (v4.10.0-r21.1) gilt unter V1 nicht mehr,")
print("    die Anteile heißen dann 'J_B-gerade' und 'J_B-ungerade'. Die Sätze über 1/2(1 +- b_C) selbst bleiben.")
print(f"\nPrüfungen: {sum(res)}/{len(res)} ok")
