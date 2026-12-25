# Vorab-Notiz H660 (k935): Legen die Zahlen der Kopien im Turm die Zählregel für β_sym fest?

**25.12.2026, vor jeder Rechnung festgeschrieben.** Wahl des Autors vom 25.12.2026 (Karte „OP1: Zählung mit Turm-Gewichten“,
Frage „was nun?“). Hypothese, Kriterien und Urteil: Claude Opus 5.5 (Modellweiche: Kombinatorik/Algebra). Rechnung: Python
(mpmath, 30 Stellen) und Wolfram als Gegenprobe. Geplante Runde v5-r175. Teilweise nicht blind: die Identitäten I1 bis I3 und
das Verhalten der doppelt exponentiellen Folgen in F1 und F4 sind vorab von Hand bekannt (unten genannt).

## Frage
Die Zählregel S2 (Zählpostulat) lautet Σ_{k ≥ 1} 2 · 2^(−γ c_k) = 1 mit k = 2j und c_k = √(k(k + 2)/3) (Casimir-Fläche in
Einheiten des Spin-½-Quants); daraus γ_L = 1,8646998 und β_sym = √((γ_L − 1)/(γ_L + 1)) = 0,5494056410. Das Gewicht 2 ist im
Bestand „zwei Zustände m = ±j“ (C1, H355, H474), in der Moran-Lesart „zwei Kopien je Skala“ (Moran-Erkundung, H610, H615).
Seit H637 bis H644 hat der Turm exakte Zahlen: Kopien 4^R − 1, oktonionische Kopien 3^R (R = 2^(n − 4)), Sorten 1, 2, 7, 111,
561 431 (H640), Automorphismen S₃^(n − 3) (H642). Frage: Ersetzen diese Zahlen, je Stufe auf die Spins gelegt, das Gewicht 2
(oder die Fläche) so, dass die Zählung β_sym oder ½ ln 3 ergibt, und ist ein Treffer mehr als Zufall?

## Hypothese
Die Zählregel ist eine Zählung von Kopien im Turm: Spin k gehört zu einer Stufe n(k), und die Zahl der Kopien (bzw. Sorten)
dieser Stufe tritt als Gewicht, als Information, als Fläche oder als Verzweigung in die Zählgleichung ein. Dann legt eine der
vorab zugelassenen Formen β_sym (oder ½ ln 3) streng fest, und zwar nicht nur über die Verdopplung der Dimension.

## Festlegungen (vorab, abschließend)

**Folgen je Stufe n** (keine weiteren):
- A: Kopien C_n = 4^R − 1, R = 2^(n − 4), n ≥ 4 (H638).
- B: oktonionische Kopien O_n = 3^R, n ≥ 4 (H638).
- C: Sorten T_n nach der Zählformel aus H640 (Funktion `formel` in `k915_kopien_turm_sorten.py`), exakt für n ≤ 16; für
  n ≥ 17 log₂ T_n = log₂(4^R − 1) − (n − 3)·log₂ 6 (nur der Term der Eins im Lemma von Burnside; relativer Fehler unter 4^(−R/2)·6^(n−3),
  für n ≥ 17 unter 10⁻²⁰⁰⁰). Werte 1, 2, 7, 111, 561 431 für n = 4 bis 8.
- D: Dimension d_n = 2^n, n ≥ 1.
- E: Ordnung der Gruppe Σ_n, g_n = 6^(n − 3), n ≥ 3 (H640, H642).
- F: Zahl der multikomplexen Komponenten R_n = 2^(n − 4), n ≥ 4.

A, B, C zählen Kopien bzw. Sorten (die eigentliche Frage); D, E, F sind Strukturzahlen des Turms zum Vergleich.

**Zuordnung Spin ↔ Stufe** (zwei, keine weiteren):
- M1: n = k + 3 (Spin ½ gehört zur ersten Stufe mit Kopien, HS(4)).
- M2: n = k (Lesart „Spin = Zahl der Verdopplungen“, r67.3, H356). Spins, deren Stufe vor dem Beginn der Folge liegt, tragen
  kein Glied (Gewicht 0).

**Formen der Zählgleichung** (fünf, keine weiteren), N_k := N_{n(k)}:
- F1 Gewicht: Σ_k N_k · 2^(−γ c_k) = 1.
- F2 Information: Σ_k log₂ N_k · 2^(−γ c_k) = 1.
- F3 Fläche aus dem Turm: Σ_k 2 · 2^(−γ a_k) = 1 mit a_k = log₂ N_k / log₂ N_{k*}, k* das erste Glied mit N > 1 (Gewicht 2 bleibt).
- F4 Verzweigung: Σ_k (N_{k+1}/N_k) · 2^(−γ c_k) = 1 (Zahl der Kopien auf der nächsten Stufe je Kopie).
- F5 Wachstum der Information: Σ_k (log N_{k+1} / log N_k) · 2^(−γ c_k) = 1.
In F2, F3 und F5 fallen Glieder mit N_k = 1 weg (log = 0 bzw. Division durch 0); in F4 und F5 braucht ein Glied beide Stufen.

Das sind 6 · 2 · 5 = 60 Kombinationen. Lösung: das γ mit Summe = 1; β = √((γ − 1)/(γ + 1)), nur γ > 1 zählt („keine Lösung in
(0, 1)“ sonst). Divergiert die Summe für alle γ, heißt die Kombination „keine Lösung“. Numerik: Summe über Logarithmen der
Gewichte bis zu einem k, ab dem der Rest unter 10⁻²⁵ liegt (bei exponentiellem Wachstum b^k ist die Summe nur für
γ > √3 · log₂ b endlich); Wurzel durch Bisektion auf 10⁻²⁵.

**Treffer:** streng heißt |β − β_sym| ≤ 2·10⁻⁵ oder |β − ½ ln 3| ≤ 2·10⁻⁵ (wie H651, ein Fünftel des Rests 9,95·10⁻⁵).
Fenster A = [0,549074; 0,549784] (2σ von m_W, k358) wird nur berichtet.

## Vorab bekannt (nicht blind, Handrechnung)
- **I1:** F4 mit D (beide Zuordnungen): N_{k+1}/N_k = 2 für alle k, also genau die Zählregel S2: β = β_sym exakt.
- **I2:** F4 mit F unter M1: R_{n+1}/R_n = 2, β = β_sym exakt.
- **I3:** F5 mit B unter M1: log O_{n+1}/log O_n = 2R/R = 2, β = β_sym exakt.
  Unter M2 beginnen F und B erst bei k = 4; dort fehlen die Spins ½ bis 3/2, I2 und I3 gelten nicht (diese zwei Kombinationen
  sind gewöhnliche Kombinationen). I1 bis I3 sind damit vier Kombinationen (I1 zweimal). Alle drei sind die Cayley-Dickson-Verdopplung (R ↦ 2R bzw. Dimension ↦ 2·Dimension), keine Zahl von Kopien.
- F1 und F4 mit A, B, C: das Gewicht wächst doppelt exponentiell (log N ~ 2^k), die Summe divergiert für jedes γ: keine Lösung.
- F4 mit E: konstantes Gewicht 6, das ist D_6 aus H615 (β = √((D_6 − 1)/(D_6 + 1)) mit D_6 = 3,037014 in Einheiten des T-Quants;
  hier in γ-Einheiten neu gerechnet, kein Treffer erwartet).
- F5 mit A und C: Verhältnis → 2 nur für große n; die ersten Glieder (A: log 15/log 3 = 2,465 bei M1) liegen über 2, erwartet
  β > β_sym, außerhalb der strengen Grenze.

## Kriterien
- **a (Turm gibt die 2, nicht blind).** Erfüllt, wenn I1, I2 und I3 numerisch mit Rest ≤ 10⁻²⁰ gelten. Zusatzfrage (berichtet):
  gibt eine der Kopien-Folgen A, B, C ohne Logarithmus (N_k selbst oder N_{k+1}/N_k) auf jeder Stufe genau 2? Erwartung: nein.
- **b (Zahl aus Turm-Gewichten, blind).** Erfüllt, wenn mindestens eine Kombination außerhalb von I1 bis I3 streng trifft und
  beide Zufallsraten ≤ 0,01 sind:
  - **Z1 (Dichte):** n_loc = Zahl der verschiedenen Lösungen außerhalb I1 bis I3 in [0,45; 0,65]; erwartete Trefferzahl
    λ = n_loc · 8·10⁻⁵/0,20; p₁ = P(Poisson(λ) ≥ beobachtete Treffer).
  - **Z2 (Nullmodell, Saat 660):** 2000 Ziehungen; in jeder wird jede der sechs Folgen auf jeder Stufe unabhängig mit e^u,
    u gleichverteilt in [−ln 2, ln 2], multipliziert (Logarithmen entsprechend verschoben), alle 56 Kombinationen außerhalb I1 bis I3
    neu gelöst (float64). p₂ = Anteil der Ziehungen mit mindestens einem strengen Treffer (Zufallsrate des ganzen Katalogs, mit
    „Suche an vielen Stellen“).
- **c (Bestand, blind).** Erfüllt, wenn eine Fundstelle eine Zahl von Kopien oder Sorten im Turm (A, B, C oder die drei
  G₂-Kopien) als Gewicht, Fläche oder Verzweigung der Zählregel bzw. einer Zählung an der Wand führt. Bekannt und nicht
  ausreichend: H356 und r67.3 (Glieder 2^(−k) = 1/dim A_k, Lesart „Spin = Verdopplungen“: Dimension, nicht Kopien; H361: ohne
  Träger im Turm), H615 (keine Fundstelle liest die G₂-Kopien als Kopien je Skala), Moran-Erkundung und H610 (zwei Kopien je
  Skala als Lesart der 2, nicht als Turmzahl).
- **Kontrollen (zählen nicht):** K0: F1 mit N ≡ 2 gibt β_sym. K1: Σ_k 2·e^(−2ηk) = 1 gibt η = ½ ln 3. K2: Wolfram rechnet alle
  endlichen Lösungen nach (30 Stellen), Abweichung ≤ 10⁻¹⁵.

## Urteil
- **trägt:** b erfüllt und c erfüllt für die Form des Treffers.
- **trägt teilweise:** genau eines von beiden: b erfüllt ohne Bestandsstelle, oder c erfüllt ohne Treffer.
- **nur umbenannt:** b und c nicht erfüllt, a erfüllt (β_sym kommt nur über die Verdopplung, I1 bis I3).
- **widerlegt:** b und c nicht erfüllt und a nicht erfüllt.
Ein Treffer nur im Fenster A zählt nicht; ein strenger Treffer mit p₁ oder p₂ über 0,01 wird berichtet und zählt nicht.

**Erwartung:** nur umbenannt. Die Kopien wachsen doppelt exponentiell, die Zählregel braucht ein beschränktes Gewicht; die 2
gibt der Turm nur als Verdopplung.

## Was auch bei „trägt“ gesetzt bliebe
Die Form „Summe = 1“ (S2), die Casimir-Fläche c_k (außer in F3), die Zuordnung Spin ↔ Stufe, die Setzung „Kopie = O_v“ (H138),
die Ablesung β = √((γ − 1)/(γ + 1)).

## Vorwissen geprüft
- Moran-Erkundung `op1_moran_geometry_2026_11_17/`: Zählgleichung = Moran-Gleichung, „zwei Kopien je Skala“.
- H610 (Koch-Fläche trägt w = 2), H611 (Julia-Dimension), H615 (konstantes Gewicht w = 1 bis 6, nur w = 2 im Fenster; drei
  Kopien je Skala gibt β = 0,623; keine Fundstelle liest die G₂-Kopien als Zählgewicht).
- H355 (Gewicht 2, Hopf-Wert), H356 (glatte Regel = faire HC-Kette, Glieder 1/dim A_k), H361 (Turm trägt Spins nur bis 3),
  H363, H474 (die 2 in C1 aus den harmonischen Moden des Kerns), H475, H476.
- H637 bis H644 (Zählung 4^R − 1, 3^R, Sorten, Automorphismen; Absicherung in Lean), H649, H655 (Turm gegen B4).
- H651 (letzter OP1-Test: relationale Gewichte, widerlegt; Lehre: exakte Identitäten vorab als nicht blind listen,
  r67/H165 in die Suche nehmen), r67.3/H165 (Überlapp als Zählgewicht widerlegt).
- Neu: Kopien- und Sortenzahlen des Turms als Gewicht, Information, Fläche oder Verzweigung der Zählregel, mit festem Katalog
  und Zufallsrate über ein Nullmodell.

## Frame und Versatz
Werkzeug: Zählregeln (Matrixzeile `zaehlregeln`, Status belegt; Z1 Setzung). Rechen-Frame R, Vergleich in M, invariant ist die
Zustandszahl, übersetzt wird nichts; die Turmzahlen sind algebraisch und frame-frei. Verglichen wird nur β (Fenster A in M).

## Seed-Liste
Bei „trägt“ beträfe der Test S2 (Gewicht 2 je Spin) hinter Z1; ein Eintrag fiele nur mit c. Erwartet: Zahl gleich (6 Zahlen,
1 Bit, 8 Setzungen). Register v5.16.0 unverändert, OP1 bleibt offen.
