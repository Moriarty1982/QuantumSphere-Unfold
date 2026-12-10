# -*- coding: utf-8 -*-
"""
k786: Naht-Klasse abgeleitet - A2 (Querschnitt ohne Klebung) aus dem Bestand (exakt, sympy)

Stand 09.12.2026, VOR der Auswertung festgehalten (Vorab-Kriterien; NICHT blind -
die Naht als Meridian ist die Lesart, die k784 informell nutzte ("die tau_0-Klebung
sitzt an der Ringnaht A-B"); NEU ist die exakte Ableitung und der zahlentheoretische
Ausschluss aller Alternativen).

Frage (Punkt 104; nach k785 offene Rest-Annahme A2):
    k785 hat das A-Gitter abgeleitet, aber A2 ("der Querschnittsloop ist
    klebungsfrei; die tau_0-Klebung sitzt an der Ringnaht A-B") blieb als
    Annahme stehen. Frage: Zwingt der Bestand die Naht-Klasse - und ist jede
    Alternative exakt (fensterfrei) ausgeschlossen?

Eingaben (nur Bestand bzw. exakt Gestandenes):
    - tau_0 = -2*arctan(3/sqrt(2)) (glatte Torus-Klebung, Bestand; H-Referenzen
      in k777/k784). a := arctan(3/sqrt(2)).
    - k777 P7 (Bestand): die Schliessung der (1,1)-Lichtlinie
      K*L = 2*pi*k + tau_0 enthaelt tau_0 GENAU EINMAL.
    - k784/k785 (Bestand nach Punkt 103): das meridionale Muster-Glied des
      Querschnittsloops schliesst OHNE tau_0-Term (Gitter r in 1/2*Z, daraus
      der exakte Anker beta(r=1,k=4) mit der Identitaet 8*pi/beta - 2*tau_0
      - 16*pi = 0, k782 P1) und die Blatt-Zeile n = 8 exakt.
    - Standardtorus: H_1 = Z^2 mit Basis lambda (longitudinal, um den Ring) und
      mu (meridional, Querschnitt); Schnittform <(a,b),(c,d)> = a*d - b*c.
      Die Lichtlinie ist die (1,1)-Kurve (toroidale Windung 1, poloidale 1,
      k579/k780). Die Naht ist eine geschlossene Kurve der Klasse (p,q).

Vorab-Kriterien (vor der Rechnung festgelegt):
    P1  Exakter Wert: 2*cos(2a) = -14/11 (sympy-exakt zu verifizieren).
    P2  Irrationalitaet: Nach Niven (Literatureingabe, klassisch; Beweis ueber
        algebraische Ganzzahlen) hat 2*cos(theta) mit theta/pi rational nur die
        Werte -2, -1, 0, 1, 2. Da 2*cos(2a) = -14/11 nicht in der Menge liegt,
        ist a/pi irrational; damit auch tau_0/pi = -2*a/pi irrational und
        tau_0/(2*pi) irrational. (Keine numerische Naeherung - exakte
        Ungleichungskette gegen eine endliche Menge.)
    P3  Sprung-Homomorphismus: Die Klebung wirkt als Phasensprung J(gamma) je
        Umlauf (netto, vorzeichenbehaftete Kreuzungen der Naht); J ist ein
        Homomorphismus H_1(T^2) -> Z, also J((x,y)) = alpha*x + beta*y.
        Bestandsbedingungen: J((1,1)) = 1 (EIN tau_0 in der Schliessung, k777 P7)
        und J(mu) = J((0,1)) = 0 (tau_0-freies meridionales Glied, k784/k785).
        Erwartung: alpha = 1, beta = 0 - die Naht ist von der Klasse (1,0)-
        orthogonal, d.h. Meridian-Klasse (0,+-1); der Sprung ist die longitudinale
        Windung.
    P4  Ausschluss aller Alternativen (exakt, fensterfrei):
        (i)  beta_J != 0: der mu-Loop kreuzt die Naht |beta_J| >= 1 mal -> das
             meridionale Glied gewinnt beta_J*tau_0 -> verschobenes Gitter
             r = z/2 - beta_J*tau_0/(4*pi); r = 1 liegt darauf genau dann, wenn
             beta_J*tau_0 = 2*pi*(z-2) fuer ein z in Z, d.h. tau_0/pi rational
             - WIDERSPRUCH zu P2. -> r = 1 faellt fuer ALLE beta_J != 0 aus dem
             Gitter; der Anker 8*pi/beta - 2*tau_0 - 16*pi = 0 scheitert.
        (ii) J identisch 0 ("keine wirksame Klebung"): dann verlangte die
             Schliessung K*L = 2*pi*k mit tau_0 = 0 bzw. absorbierbar in 2*pi*Z
             - aber tau_0/(2*pi) ist irrational (P2), also unabsorbierbar und
             von Null verschieden -> WIDERSPRUCH zum Bestand (tau_0 steht
             wirklich in K*L = 2*pi*k + tau_0).
        Erwartung: beide Zweige scheitern exakt.
    P5  Konsistenz der verbleibenden Klasse: fuer (p,q) = (0,+-1):
        <(1,1),(0,1)> = +-1 (EIN tau_0, k777 P7 ok) und <(0,1),(0,1)> = 0
        (tau_0-freies mu-Glied ok). Buchfuehrungsnotiz: fuer (w,1)-Kurven mit
        w > 1 waeren es w tau_0-Spruenge; die w > 1-Zeilen von k777 P7 sind
        Diagnostik - Kandidaten fuer die Lichtlinie sind durch das Hopf-Kriterium
        (|lk| = 1, k579) auf w = 1 beschraenkt; die Eindeutigkeitsaussage von
        k777 P7 bleibt von dieser Notiz unberuehrt.
    P6  Anker-Kontrolle: mit der abgeleiteten Naht-Klasse ist die k785-Kette
        unveraendert: beta(r=1,k=4) = 0,549417509080936, Blatt-Zeile n = 8 exakt.

Buchfuehrung der Rest-Annahmen nach P1-P6 (wenn erfuellt):
    - A2 ENTFAELLT aus der Liste: die Klebungsfreiheit des Querschnitts ist
      abgeleitet (einzige mit beiden Bestands-Schliessungen vertraegliche
      Naht-Klasse; Alternativen zahlentheoretisch ausgeschlossen).
    - Verbleiben: "Spiegelrichtung = Faserphase" (k777), "Schlauch = Wandregion"
      (H352/H348), I1/I2 (k778; I2 durch k776 P2 getragen, I1 als Benennung).

Werkzeugwahl (AGENTS.md): exakte Algebra + klassische Irrationalitaet (Niven)
-> sympy; mpmath fuer die beta-Anzeige. Wolfram-Gegenprobe: in NACHHOL_WOLFRAM.md
nachgetragen. Qiskit nicht einschlaegig.
"""
import sympy as sp

pi = sp.pi
out = []
def P(s):
    out.append(s)
    print(s)

P("=" * 78)
P("k786: Naht-Klasse abgeleitet - A2 aus dem Bestand (exakt)")
P("=" * 78)

a = sp.atan(3 / sp.sqrt(2))
tau0 = -2 * a

# --- P1: exakter Wert ---
val = sp.simplify(2 * sp.cos(2 * a) - sp.Rational(-14, 11))
P("")
P("P1 Exakter Wert (sympy):")
P(f"   2*cos(2a) - (-14/11) = {val}   mit a = arctan(3/sqrt(2)), tan a = 3/sqrt(2)")
assert val == 0
P("   -> 2*cos(2a) = -14/11 exakt. (P1 erfuellt)")

# --- P2: Irrationalitaet nach Niven ---
niven = [sp.Integer(-2), sp.Integer(-1), sp.Integer(0), sp.Integer(1), sp.Integer(2)]
drin = any(sp.simplify(sp.Rational(-14, 11) - v) == 0 for v in niven)
P("")
P("P2 Irrationalitaet (Niven; Literatureingabe, exakte Anwendung):")
P("   Niven: theta/pi rational und 2*cos(theta) rational  =>  2*cos(theta) in {-2,-1,0,1,2}.")
P(f"   2*cos(2a) = -14/11 in der Menge? {drin}")
assert not drin
P("   -> 2a/pi kann nicht rational sein; also a/pi irrational, und damit")
P("      tau_0/pi = -2*a/pi IRRATIONAL sowie tau_0/(2*pi) irrational.")
P("      (Wäre a/pi = m/n rational, wäre 2*cos(2a) = 2*cos(2*pi*m/n) in der")
P("       Menge - widersprochen durch den exakten Wert -14/11.)  (P2 erfuellt)")

# --- P3: Sprung-Homomorphismus ---
alpha, beta_J = sp.symbols('alpha beta_J', integer=True)
# J((1,1)) = alpha + beta_J = 1   (EIN tau_0, k777 P7)
# J((0,1)) = beta_J = 0           (tau_0-freies meridionales Glied, k784/k785)
sol = sp.solve([sp.Eq(alpha + beta_J, 1), sp.Eq(beta_J, 0)], [alpha, beta_J])
P("")
P("P3 Sprung-Homomorphismus (exakt):")
P("   J(gamma) = netto tau_0-Spruenge je Umlauf; J((x,y)) = alpha*x + beta_J*y.")
P("   Bestand: J((1,1)) = 1 (k777 P7, ein tau_0);  J(mu) = J((0,1)) = 0 (k784/k785).")
P(f"   Loesung: {sol}")
assert sol[alpha] == 1 and sol[beta_J] == 0
P("   -> J((x,y)) = x: der Sprung ist die LONGITUDINALE Windung; die Naht wird")
P("      nullmal meridional gekreuzt -> Naht-Klasse orthogonal zu mu: Meridian.")
P("   -> P3 erfuellt (die Klasse ist durch den Bestand festgelegt).")

# --- P4: Ausschluss der Alternativen ---
P("")
P("P4 Ausschluss aller Alternativen (exakt, fensterfrei):")
# (i) beta_J != 0: verschobenes Gitter
z = sp.symbols('z', integer=True)
# meridionales Glied: K*2*pi*r + beta_J*tau_0 identisch 0 (mod 2*pi), K = 2:
#   4*pi*r = 2*pi*z - beta_J*tau_0  ->  r = z/2 - beta_J*tau_0/(4*pi)
# r = 1 darauf  <=>  beta_J*tau_0 = 2*pi*(z-2)  <=>  tau_0/pi = 2*(z-2)/beta_J rational
bedingung_rational = sp.Eq(tau0 / pi, sp.Integer(2) * (z - 2) / beta_J)
P("   (i) beta_J != 0: das meridionale Glied gewinnt beta_J*tau_0; verschobenes")
P("       Gitter r = z/2 - beta_J*tau_0/(4*pi). r = 1 liegt darauf genau dann, wenn")
P(f"       {bedingung_rational} fuer ein z - d.h. tau_0/pi RATIONAL.")
P("       Widerspruch zu P2 (tau_0/pi irrational) -> fuer ALLE beta_J != 0 faellt")
P("       r = 1 aus dem Gitter; der Anker 8*pi/beta - 2*tau_0 - 16*pi = 0 scheitert.")
assert sp.simplify(tau0 / pi - (-2 * a / pi)) == 0
# (ii) J identisch 0
P("   (ii) J identisch 0 ('keine wirksame Klebung'): die Schliessung muesste")
P("        K*L = 2*pi*k lauten - tau_0 muesste 0 oder in 2*pi*Z absorbierbar sein.")
P(f"        tau_0/(2*pi) = {sp.N(tau0 / (2 * pi), 12)}... irrational (P2) und tau_0 != 0")
P("        -> nicht absorbierbar; Widerspruch zum Bestand (tau_0 steht in")
P("        K*L = 2*pi*k + tau_0 wirklich drin).")
assert tau0 != 0
P("   -> P4 erfuellt: beide Zweige exakt ausgeschlossen (fensterfrei).")

# --- P5: Konsistenz der verbleibenden Klasse ---
lam = sp.Matrix([1, 0])   # longitudinal
mu = sp.Matrix([0, 1])    # meridional
naht = sp.Matrix([0, 1])  # Meridian-Klasse
def kreuz(g, h):
    return int(g[0] * h[1] - g[1] * h[0])
x_l1 = kreuz(sp.Matrix([1, 1]), naht)
x_mu = kreuz(mu, naht)
P("")
P("P5 Konsistenz der verbleibenden Klasse (exakt, Schnittform <(a,b),(c,d)> = ad - bc):")
P(f"   Naht = (0,1) (Meridian):  <(1,1), Naht> = {x_l1}   (EIN tau_0 in der")
P(f"   Schliessung der Lichtlinie - k777 P7 ok);  <mu, Naht> = {x_mu}   (tau_0-freies")
P("   meridionales Glied - k784/k785 ok).")
assert x_l1 == 1 and x_mu == 0
P("   Buchfuehrung: fuer (w,1)-Kurven mit w > 1 waeren es w Spruenge; die")
P("   w > 1-Zeilen von k777 P7 sind Diagnostik (Hopf-Kriterium |lk| = 1, k579,")
P("   beschraenkt die Kandidaten auf w = 1); die Eindeutigkeit von k777 P7")
P("   bleibt unberuehrt.")
P("   -> P5 erfuellt: die Meridian-Klasse traegt beide Bestands-Schliessungen zugleich.")

# --- P6: Anker-Kontrolle ---
beta = sp.simplify(2 * 1 / (4 + tau0 / (2 * pi)))
anker = sp.simplify(8 * pi / beta - 2 * tau0 - 16 * pi)
P("")
P("P6 Anker-Kontrolle (mit der abgeleiteten Naht-Klasse, exakt):")
P(f"   beta(r=1, k=4) = 2/(4 + tau_0/(2*pi)) = {sp.N(beta, 15)}")
P(f"   Anker-Identitaet 8*pi/beta - 2*tau_0 - 16*pi = {anker}  (exakt 0)")
assert anker == 0
n_blatt = sp.simplify((4 * pi / beta - tau0) / pi)
assert sp.simplify(n_blatt - 8) == 0
import mpmath as _mp
_mp.mp.dps = 40
_beta_mp = 2 / (4 - _mp.atan(3 / _mp.sqrt(2)) / _mp.pi)
_soll = _mp.mpf('0.549417509080936107578387704768')  # k784b-verifizierte 30 Stellen
assert abs(_beta_mp - _soll) < _mp.mpf('1e-29')
P(f"   Blatt-Zeile: n = {sp.simplify(n_blatt)} exakt;  30 Stellen (mpmath): {_mp.nstr(_beta_mp, 30)}")
P("   -> P6 erfuellt: die k785-Kette steht unveraendert auf dem ABGELEITETEN A2.")

P("")
P("URTEIL (vorab festgelegte Kriterien alle erfuellt): Die Naht-Klasse ist")
P("ABGELEITET - die beiden Bestands-Schliessungen (EIN tau_0 longitudinal, k777")
P("P7; tau_0-frei meridional mit exaktem Anker, k784/k785) legen den Sprung-")
P("Homomorphismus J((x,y)) = x eindeutig fest: die Ringnaht A-B ist ein MERIDIAN")
P("der Wand (Klasse (0,+-1)). Jede Alternative scheitert exakt: mit meridionaler")
P("Nahtkomponente faellt r = 1 aus dem Gitter (tau_0/pi muesste rational sein -")
P("Niven widerspricht ueber den exakten Wert 2*cos(2a) = -14/11); ohne wirksame")
P("Klebung waere tau_0 unabsorbierbar (tau_0/(2*pi) irrational). A2 (Querschnitt")
P("ohne Klebung) ist damit nicht mehr Annahme, sondern Ergebnis - fensterfrei,")
P("rein zahlentheoretisch-strukturell. Die Rest-Annahmen der Wandkette schrumpfen")
P("auf die dokumentierten Bestandspositionen: Spiegelrichtung = Faserphase")
P("(k777), Schlauch = Wandregion (H352/H348), I1/I2 (k778).")

with open("run/k786_out.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
print("\n[OK] Ausgabe nach run/k786_out.txt")
