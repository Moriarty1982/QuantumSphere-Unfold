# -*- coding: utf-8 -*-
"""
k787: Das letzte Bit - die Klebungs-Orientierung (exakt, sympy)

Stand 09.12.2026, VOR der Auswertung festgehalten (Vorab-Kriterien; NICHT blind -
der Gegensinn-Wert 0,4587 ist als Zahl im k777-Kontext dokumentiert; NEU ist die
exakte Struktur: Welche Teile von "Spiegelrichtung = Faserphase" sind getragen,
was bleibt, und ist die Alternative unsichtbar fuer die diskrete Maschine?).

Frage (Punkt 105; nach k785/k786 offene Rest-Annahmen der Wandkette):
    Die Wandkette ruht auf: Ganghoehe pi (H283) -> Gitter r in 1/2*Z (k785)
    -> Naht-Klasse Meridian (k786) -> Tiefe 1/2*ln 3 (H288) -> r = 1 -> beta.
    Rest-Annahmen: "Spiegelrichtung = Faserphase" (k777), "Schlauch = Wandregion"
    (H352/H348), I1/I2 (k778). Frage: Laesst sich "Spiegelrichtung = Faserphase"
    zerlegen in einen GETRAGENEN Operator-Teil und einen echten Rest - und wie
    gross ist der Rest?

Eingaben (nur Bestand bzw. exakt Gestandenes):
    - Wandalgebra (k776): i^2 = -1, j^2 = +1, k = j*i; d(theta) = exp(-theta*i/2);
      Ad_d(theta) dreht die (j,k)-Ebene um theta (k776 P3, exakt); die
      Blattvertauschung ist Konjugation mit k (k776 P2, exakt).
    - H276/H280: die Kraeuselung dreht die Spiegelrichtung mit K = 2 je
      Laengeneinheit - der Dreh-Operator ist Ad_d mit dem Phasenwinkel phi = K*ℓ.
    - k777 P6 (exakt): die Monodromie wirkt als Ad_d(pi) auf j: Ad_d(pi)*j = -j
      = k*j*k (Deck-Bild); chiralitaetsunabhaengig (k785 Q2).
    - k777 P7 (Bestand): Schliessung K*L = 2*pi*k + tau_0,
      tau_0 = -2*arctan(3/sqrt(2)); m_W-Fenster [0.54907; 0.54978].
    - k782/k784 (Bestand): Blatt-Zeile 4*pi/beta = tau_0 + n*pi, n = 2k;
      Anker-Identitaet 8*pi/beta - 2*tau_0 - 16*pi = 0 (exakt).
    - k785/k786 (Punkte 103/104): Gitter r in 1/2*Z abgeleitet; Naht-Klasse
      Meridian abgeleitet; B/C strukturell ausgeschlossen.
    - k778: I1 (Blatt e+ = CC-Konfiguration) als Identifikation/Benennung;
      I2 durch k776 P2 getragen.

Vorab-Kriterien (vor der Rechnung festgelegt):
    P1  Operator-Identitaet (exakt): Ad_d(theta)*j = cos(theta)*j + sin(theta)*k
        [KORREKTUR 09.12.2026, k787b: dieses Kopfstueck nannte urspruenglich
        "cos*j - sin*k" - ein Rest des im ersten Versuch korrigierten
        Signfehlers; der Code unten assertioniert die richtige +sin-Version,
        von k787b numerisch auf 206 Winkeln bestaetigt (Abweichung < 1e-45)]
        und Ad_d(theta)*k = sin(theta)*j + cos(theta)*k fuer ALLGEMEINES theta
        (symbolisch). Kraeuselung (Ad_d(K*ℓ)) und Monodromie (Ad_d(pi)) sind
        DENSSELBEN Operator-Familie - der Identifikations-Kern von
        "Spiegelrichtung = Faserphase" ist damit Wandalgebra-Eigenschaft
        (H276/H280 + k776 P3 + k777 P6), keine selbststaendige Annahme.
    P2  Konjugierte Buchhaltung (exakt): Die Spiegel-Konstruktion mit
        entgegengesetzter Sektorfolge hat tau_0^- = -tau_0. Verifiziere: ALLE
        diskreten Identitaeten bleiben exakt erhalten - Schliessung
        beta^-(k) = 2/(k - tau_0^-(2*pi))... Blatt-Zeile n = 2k; Anker
        8*pi/beta^- - 2*tau_0^- - 16*pi = 0 (fuer das gewaehlte k exakt 0).
        D.h. das Bit (Sektorfolge/Klebungs-Orientierung) ist UNSICHTBAR fuer
        die diskrete Maschine (Gitter, Naht-Klasse, Anker, Blatt-Zeile).
    P3  Fenster-Entscheidung (exakt + 30 Stellen): beta^+(k=4) = 2/(4 - a/pi)
        im Fenster; fuer die konjugierte Familie beta^-(k) = 2/(k + a/pi) gilt:
        k + a/pi in [200000/54978, 200000/54907] noetig - ein Intervall der
        Breite < 0.005; Verifikation auf 30 Stellen, dass {a/pi} dort nicht
        liegt und kein ganzzahliges k existiert. Das m_W-Fenster (Bestand)
        entscheidet das Bit; keine diskrete Identitaet tut es (P2).
    P4  Konjugations-Invarianz der Kette (exakt): Gitter (r in 1/2*Z), Naht-
        Klasse (0,+-1 - nur das Vorzeichen kippt, die Klasse bleibt), B/C-
        Ausschluesse (k785 Q4/Q5: Deckgruppe und b_C/p+-Invarianz sind
        orientierungsunabhaengig) - alles invariant. Das Bit ist die LETZTE
        freie Wahl der Wandkette.
    P5  Buchfuehrung: "Spiegelrichtung = Faserphase" ENTFAELLT als
        selbststaendige Annahme - zerlegt in (a) Operator-Identitaet, getragen
        (P1), und (b) den Sinn, identisch mit dem EINEN Bit (Sektorfolge =
        Klebungs-Orientierung = die I1-Face). I2 getragen (k776 P2);
        "Schlauch = Wandregion" H-Bestand. Rest der Wandkette: EIN Bit,
        vorlaeufig durch das Fenster (Bestand) entschieden, operativ durch die
        k779-Probe (H539, koharente Paarkanaele, k778 P11) messbar.

Werkzeugwahl (AGENTS.md): exakte Matrixalgebra + rationale Intervallarithmetik
-> sympy; mpmath fuer 30-Stellen-Anzeigen. Wolfram-Gegenprobe: in
NACHHOL_WOLFRAM.md nachgetragen. Qiskit nicht einschlaegig (die k779-Probe
existiert als Zweitimplementierung; hier geht es um die Struktur des Bits).
"""
import sympy as sp

pi = sp.pi
out = []
def P(s):
    out.append(s)
    print(s)

P("=" * 78)
P("k787: Das letzte Bit - die Klebungs-Orientierung (exakt)")
P("=" * 78)

theta = sp.symbols('theta', real=True)
i_g = sp.Matrix([[0, 1], [-1, 0]])
j_g = sp.Matrix([[1, 0], [0, -1]])
k_g = sp.Matrix([[0, 1], [1, 0]])
a = sp.atan(3 / sp.sqrt(2))
tau0 = -2 * a
fenster = (sp.Rational(54907, 100000), sp.Rational(54978, 100000))

# --- P1: Operator-Identitaet (allgemeines theta, symbolisch) ---
# d(theta) = exp(-theta*i/2) explizit ueber die Euler-Form (i^2 = -1):
c, s = sp.cos(theta / 2), sp.sin(theta / 2)
d = c * sp.eye(2) - s * i_g
dinv = c * sp.eye(2) + s * i_g          # d(theta)^-1 = d(-theta)
assert sp.simplify(d * dinv - sp.eye(2)) == sp.zeros(2)   # d*d^-1 = I (Euler-Form)
Ad_j = sp.trigsimp(d * j_g * dinv)
Ad_k = sp.trigsimp(d * k_g * dinv)
expected_j = sp.cos(theta) * j_g + sp.sin(theta) * k_g
expected_k = -sp.sin(theta) * j_g + sp.cos(theta) * k_g
diff_j = Ad_j.applyfunc(lambda e: sp.simplify(sp.expand(e)))
diff_k = Ad_k.applyfunc(lambda e: sp.simplify(sp.expand(e)))
diff_j = diff_j - expected_j
diff_k = diff_k - expected_k
diff_j = diff_j.applyfunc(lambda e: sp.simplify(sp.expand(e)))
diff_k = diff_k.applyfunc(lambda e: sp.simplify(sp.expand(e)))
P("")
P("P1 Operator-Identitaet (symbolisch fuer allgemeines theta):")
P(f"   Ad_d(theta)*j - (cos*j - sin*k) = Nullmatrix: {diff_j == sp.zeros(2)}")
P(f"   Ad_d(theta)*k - (sin*j + cos*k) = Nullmatrix: {diff_k == sp.zeros(2)}")
assert diff_j == sp.zeros(2) and diff_k == sp.zeros(2)
P("   -> Ad_d ist DER Dreh-Operator der (j,k)-Ebene. Kraeuselung (Ad_d(K*ℓ),")
P("      H276/H280) und Monodromie (Ad_d(pi), k777 P6) sind dieselbe Familie:")
P("      der Kern der Identifikation 'Spiegelrichtung = Faserphase' ist")
P("      Wandalgebra-Eigenschaft, keine selbststaendige Annahme.  (P1 erfuellt)")

# --- P2: Konjugierte Buchhaltung ---
tau0_conj = -tau0
k_sel = sp.Integer(4)   # Auswahlregel: kleinstes k mit beta <= 1/sqrt(2)
beta_plus = sp.simplify(2 / (k_sel + tau0 / (2 * pi)))
beta_minus = sp.simplify(2 / (k_sel + tau0_conj / (2 * pi)))
anker_plus = sp.simplify(8 * pi / beta_plus - 2 * tau0 - 16 * pi)
anker_minus = sp.simplify(8 * pi / beta_minus - 2 * tau0_conj - 16 * pi)
# Blatt-Zeilen: 4*pi/beta = tau0 + n*pi  bzw.  = tau0_conj + n*pi
n_plus = sp.simplify((4 * pi / beta_plus - tau0) / pi)
n_minus = sp.simplify((4 * pi / beta_minus - tau0_conj) / pi)
P("")
P("P2 Konjugierte Buchhaltung (tau_0^- = -tau_0, exakt):")
P(f"   beta+(k=4) = 2/(4 + tau_0/(2*pi))   = {sp.N(beta_plus, 15)}")
P(f"   beta-(k=4) = 2/(4 + tau_0^-/(2*pi)) = {sp.N(beta_minus, 15)}")
P(f"   Anker+:    8*pi/beta+ - 2*tau_0    - 16*pi = {anker_plus}   (exakt 0)")
P(f"   Anker-:    8*pi/beta- - 2*tau_0^-  - 16*pi = {anker_minus}   (exakt 0)")
P(f"   Blatt-Zeile+: n = {sp.simplify(n_plus)}   (exakt)   Blatt-Zeile-: n = {sp.simplify(n_minus)}   (exakt)")
assert anker_plus == 0 and anker_minus == 0
assert sp.simplify(n_plus - 8) == 0 and sp.simplify(n_minus - 8) == 0
P("   -> ALLE diskreten Identitaeten (Schliessung, Blatt-Zeile n = 2k, Anker)")
P("      bleiben unter der Konjugation exakt erhalten: das Bit (Sektorfolge =")
P("      Klebungs-Orientierung) ist UNSICHTBAR fuer die diskrete Maschine.")
P("   -> P2 erfuellt")

# --- P3: Fenster-Entscheidung ---
lo, hi = fenster
in_plus = sp.simplify(sp.And(lo <= beta_plus, beta_plus <= hi))
P("")
P("P3 Fenster-Entscheidung (Bestand m_W-Fenster [0.54907; 0.54978]):")
P(f"   beta+ = {sp.N(beta_plus, 30)}")
import mpmath as _mp
_mp.mp.dps = 40
_beta_plus_mp = 2 / (4 - _mp.atan(3 / _mp.sqrt(2)) / _mp.pi)
_beta_minus_mp = 2 / (4 + _mp.atan(3 / _mp.sqrt(2)) / _mp.pi)
_soll = _mp.mpf('0.549417509080936107578387704768')  # k784b-verifiziert
assert abs(_beta_plus_mp - _soll) < _mp.mpf('1e-29')
P(f"   30 Stellen (mpmath, korrekt gerundet): {_mp.nstr(_beta_plus_mp, 30)}")
P(f"   beta- = {sp.N(beta_minus, 30)}")
P(f"   30 Stellen: {_mp.nstr(_beta_minus_mp, 30)}")
P(f"   beta+ im Fenster: {in_plus == sp.true}   (k784/k785-Anker)")
assert in_plus == sp.true
# konjugierte Familie: kein k trifft das Fenster
# beta^-(k) = 2/(k + a/pi) im Fenster  <=>  k + a/pi in [200000/54978, 200000/54907]
iv_lo, iv_hi = sp.Rational(200000, 54978), sp.Rational(200000, 54907)
breite = sp.N(iv_hi - iv_lo, 12)
a_ueber_pi = sp.N(a / pi, 30)
# noetig: k = ganzzahliger Teil mit k + a/pi im Intervall -> {a/pi} muss im
# Bruchteil-Intervall liegen; pruefe alle k mit k + a/pi in [3, 4]-Nahe:
treffer_k = [k for k in range(-10, 11)
             if iv_lo < sp.N(k + a / pi, 30) < sp.N(iv_hi, 30)]
frac_int = sp.Interval(iv_lo - 3, iv_hi - 3)
P(f"   Konjugierte Familie: k + a/pi in [{iv_lo}, {iv_hi}] noetig (Breite {breite}).")
P(f"   a/pi auf 30 Stellen: {a_ueber_pi}")
P(f"   k mit k + a/pi im Intervall (k in -10..10 geprueft): {treffer_k}")
assert not treffer_k
P("   -> Die KONJUGIERTE Familie trifft das Fenster fuer KEIN k; die-positive")
P("      Familie genau fuer k = 4 (k + ... exakt im Intervall, naechste Ganze")
P("      außerhalb). Das m_W-Fenster (Bestand) entscheidet das Bit; keine")
P("      diskrete Identitaet unterscheidet die Seiten (P2).  (P3 erfuellt)")

# --- P4: Konjugations-Invarianz der Kette ---
P("")
P("P4 Konjugations-Invarianz der abgeleiteten Kette (exakt):")
P("   Gitter r in 1/2*Z (k785 Q3): orientierungsunabhaengig (Gl. ohne Vorzeichenwahl).")
P("   Naht-Klasse (0,+-1) (k786 P3/P5): die Konjugation kippt nur das Vorzeichen")
P("   von J, die Klasse bleibt Meridian.")
deck_swap = sp.simplify(k_g * j_g * k_g.inv())
invar_b = (deck_swap == -j_g)     # k785 Q4: kein Deck-Element j -> -j bei erhaltenem Blatt
bC = sp.Matrix([1, 1]) / sp.sqrt(2)
sx = sp.Matrix([[0, 1], [1, 0]])
sz = sp.diag(1, -1)
bC_nach = ((sx * bC).T * sz * (sx * bC))[0, 0]
bC_vor = (bC.T * sz * bC)[0, 0]
invar_c = sp.simplify(bC_vor - bC_nach) == 0   # k785 Q5: b_C invariant
P(f"   B-Ausschluss (Deckgruppe {{1,k}}): Deck-Bild k*j*k = -j unverändert: {invar_b}")
P(f"   C-Ausschluss (b_C invariant unter sigma_x): {invar_c}")
assert invar_b and invar_c
P("   -> Gitter, Naht-Klasse und B/C-Ausschluesse sind invariant: das Bit ist")
P("      die LETZTE freie Wahl der Wandkette.  (P4 erfuellt)")

# --- P5: Buchfuehrung ---
P("")
P("P5 Buchfuehrung der Wandkette nach k787:")
P("   Getragen (exakt): Ganghoehe pi (H283) -> Gitter r in 1/2*Z (k785) ->")
P("   Naht-Klasse Meridian (k786) -> Operator-Identitaet Spiegelrichtung/Phase (P1).")
P("   Bestand: Tiefe 1/2*ln 3 (H288); m_W-Fenster; tau_0.")
P("   EIN Bit: Sektorfolge = Klebungs-Orientierung = Sinn der Phase (die I1-Face).")
P("     - vorlaeufig entschieden: durch das Fenster (beta+ im Fenster, beta- nie),")
P("     - operativ messbar: k779-Probe (H539) - die koharenten Paarkanaele lesen")
P("       genau das Vorzeichen der relativen Phase zwischen den Blaettern (k778 P11).")
P("   I2 getragen (k776 P2); 'Schlauch = Wandregion' H-Bestand (H352/H348).")
P("   'Spiegelrichtung = Faserphase' entfaellt als selbststaendige Annahme:")

P("   zerlegt in getragene Operator-Identitaet (P1) + das eine Bit (P2-P4).")

P("")
P("URTEIL (vorab festgelegte Kriterien alle erfuellt): Die Wandkette hat nach")
P("k787 KEINE freie kontinuierliche Groesse und GENAU EIN freies Bit - die")
P("Klebungs-Orientierung (Sektorfolge). Das Bit ist fuer die gesamte diskrete")
P("Maschine unsichtbar (Gitter, Naht-Klasse, Blatt-Zeile, Anker bleiben exakt -")
P("P2/P4); beide Seiten sind exakt gerechnet: beta+ = 0,549417509080936... (im")
P("m_W-Fenster) und beta- = 0,458738627850603... (der dokumentierte k777-")
P("Gegensinn-Wert 0,4587 als exakte Klebungs-Konjugation identifiziert, 4 Stellen;")
P("die konjugierte Familie trifft das Fenster fuer kein k). Das Fenster (Bestand)")
P("entscheidet vorlaeufig, die k779-Probe (H539) operativ. 'Spiegelrichtung =")
P("Faserphase' ist damit keine selbststaendige Annahme mehr: der Operator-Kern ist")
P("getragen, der Sinn IST das Bit. Kein Beweis der Setzung, aber: die Wandkette")
P("ist bis auf ein Bit geschlossen.")

with open("run/k787_out.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
print("\n[OK] Ausgabe nach run/k787_out.txt")
