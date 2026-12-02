# Plan H365: Zählt M mit dem Laplace-Operator und die Spinor-Seite mit dem Dirac-Operator?

**Stand:** 2026-12-02. **Nur Plan, noch keine Rechnung.** Idee des Autors nach der Bilanz zu H364: „lass mich raten, der dirac
operator zählt einen anderen teil“, dann „schreibe das mal als plan rein“. Nummern vorgemerkt: H365, k593, k593b (gegen `main`,
offene PRs und Zweige geprüft). Vor der Rechnung wird aus diesem Plan eine Vorab-Notiz mit denselben Kriterien; wird daran
etwas geändert, steht die Änderung mit Grund in der Vorab-Notiz.

## Hypothese

Die zwei Flächen der Zählregel gehören zu zwei Operatoren auf derselben Sphäre, und jeder Operator gehört zu einem Frame:

- **M** zählt mit dem Laplace-Operator (Spin ganz, Betrag): Fläche √(j(j+1)), Casimir, Wert des Registers β_sym.
- **Die Spinor-Seite (T, oder der Lichtpunkt als Grenze)** zählt mit einem Dirac-Operator (Wurzel, Komponente): Fläche j + ½,
  glatte Regel, Hopf-Wert 1/√3.

Dann wäre „Betrag statt Komponente“ (C2 des Zählpostulats) keine eigene Setzung, sondern die Zuordnung Operator ↔ Frame.
Die Vermutung des Autors im engeren Sinn: Der Dirac-Operator zählt je Stufe einen **anderen Teil** der Moden als der
Laplace-Operator (nicht dieselben zwei Moden mit anderer Fläche).

## Vorwissen (vor der Rechnung nachzulesen und in der Vorab-Notiz zu belegen)

- **H288 (k505):** −G² = 2C + ¼, also |G| = j + ½; dort schon die Lesart „glatt oder Casimir = Dirac-artig oder Laplace-artig“,
  ausdrücklich ohne Herleitung. Der „Dirac-Kreis (2n + 1)“ als Fläche gab in H288 Teil C nichts in der Nähe.
- **H355/H356:** Gewicht 2; die glatte Regel ist die faire HC-Kette (Terme 2^(−k) = 1/dim), Hopf-Wert.
- **H358, H360:** Casimir = invarianter Betrag von g_j = ½ + (j+½)J, glatt = Komponente; Weg „(2k+1)/3“ gibt β = 0,538338
  (bereits bekannt, zählt in H365 nicht als blind).
- **H362:** Auf S³ ist −Δ = k(k+2) (Casimir) und −Δ + 1 = (k+1)² (glatt). **H363/H364:** Die gezählten Moden sind die zwei
  Moden größter G-Ladung; sie tragen Spin k/2 in jeder Dimension.
- **H359 (Thread δ_CP):** Die Erhaltungssätze der Feldgleichung geben den fairen HC, also die glatte Zählung.
- **r67 (C3):** T zählt nur j = ½ mit einem Bit. **r02.3, H297:** J_B tauscht M und T. **H247:** Feld als Spinor.
- **Lehrbuch (im Test nachzurechnen, hier nicht geprüft):** Auf der runden S³ hat der Dirac-Operator des Levi-Civita-
  Zusammenhangs die Beträge k + 3/2 (k = 0, 1, …); der Dirac-Operator zum linksinvarianten (flachen) Zusammenhang und der
  kubische Dirac-Operator nach Kostant haben ein Quadrat der Form Casimir + Konstante. Welcher davon genau (k+1)² gibt,
  ist Teil A. Auf S² hat der Dirac-Operator die Beträge j + ½ für halbzahliges j.
- Noch zu prüfen: `notes/research/predictions/`, r67.3/r67.4, Wiki „Gesamtbild“ (Einordnung in T1–T15),
  `Zurueckgestellte_Ideen.md` (Auslöser I1–I6).

## Was gerechnet würde (k593 Python, k593b Wolfram Language)

**Teil A (nicht blind): die Operatoren.** Spinoren auf S³ als Funktionen ⊗ ℂ² im linksinvarianten Rahmen. Drei Kandidaten:
D_LC (Levi-Civita), D_0 (flacher linksinvarianter Zusammenhang), D_K (kubisch, Kostant). Je Kandidat: Spektrum und
Vielfachheiten je Stufe, D² ausgedrückt durch den Laplace-Operator. Festzustellen: Welcher Kandidat erfüllt D² = −Δ + 1,
also |D| = k + 1 = 2(j + ½)? Derselbe Vergleich auf S² (mit Monopol q = ½).

**Teil B (blind): „ein anderer Teil“.** Je Stufe zerfällt Funktionen ⊗ ℂ² in Gesamtspin j + ½ und j − ½. Auszuzählen:
(i) Welche Spinor-Moden haben die größte G-Ladung (G wirkt auf Spinoren mit seinem Spin-Lift, H288)? Wie viele sind es je
Stufe, und liegen sie im Zweig j + ½, im Zweig j − ½ oder in beiden? (ii) Sind es die Kern-Moden aus H363 mal einem festen
Spinor, oder andere Moden? Das entscheidet die Vermutung des Autors.

**Teil C (blind): Zählungen.** Σ w·2^(−γ c) = 1 mit den Flächen |D| der drei Kandidaten (auf die tiefste Mode normiert) und
den Gewichten aus Teil B, dazu Gewicht 2 und die volle Vielfachheit; jeweils β gegen den Hopf-Wert 1/√3 und gegen das
m_W-Fenster [0,549074; 0,549784]. Bekannt und nicht blind: Fläche (k+1)/2 mit Gewicht 2 gibt 1/√3; (2k+1)/3 gibt 0,538338.

**Teil D (Zuordnung zum Frame).** Prüfen, ob der Bestand die Zuordnung festlegt: Tauscht J_B (H297, r02.3) den
Laplace-Operator auf Funktionen mit dem Dirac-Quadrat auf Spinoren? Konkret: Ist J_B D² J_B⁻¹ auf dem gezählten Teil gleich
−Δ (oder umgekehrt), oder vertauscht J_B mit beiden? Und: Gibt der Dirac-Operator für T die Regel C3 (nur die tiefste
Mode, ein Bit), etwa weil genau eine Mode ausgezeichnet ist (Nullmode, kleinster Betrag)?

## Kriterien (vorab festgelegt)

- **K1 (Operator):** Ein Dirac-Operator des Bestands (aus G oder D_θ gebaut, nicht nur aus dem Lehrbuch gewählt) hat auf den
  gezählten Moden exakt den Betrag proportional zu j + ½.
- **K2 (anderer Teil):** Teil B gibt eine eindeutige Auswahl ohne neue Regel, und sie ist entweder nachweislich ein anderer
  Teil als bei M oder nachweislich derselbe. Beides ist ein Befund; unentschieden ist kein Befund.
- **K3 (Zuordnung):** Der Tausch der Frames (J_B oder Tausch J aus S1) bildet die Laplace-Zählung auf die Dirac-Zählung ab,
  ohne dass die Zuordnung „M bosonisch, T Spinor“ gesetzt wird.

## Kontrollgröße (blind, vorab benannt)

Die Zählung von T. Das Postulat sagt für T: nur j = ½, ein Bit (C3). Trägt die Hypothese, muss die Dirac-Zählung auf der
T-Seite ohne Anpassung zwei Dinge liefern: (a) den Hopf-Wert 1/√3 für die volle Dirac-Leiter (das ist die glatte Regel,
bekannt) **und** (b) einen Grund, warum T nur die tiefste Mode zählt (blind). Zweite Kontrolle: Die Dirac-Zählung darf nicht
ebenfalls im m_W-Fenster landen; sonst unterscheidet der Operator die Frames nicht. Dritte Kontrolle (Gegenprobe wie in
H364): dieselbe Rechnung mit einem Operator ohne Bezug zu G; trägt der genauso, kommt die Aussage nicht aus dem Bestand.

## Urteil nach Regel (für die spätere Vorab-Notiz)

- trägt: K1, K2 und K3 erfüllt, Kontrolle (b) erfüllt.
- trägt teilweise: K1 erfüllt (die glatte Fläche ist exakt ein Dirac-Betrag des Bestands), aber die Zuordnung zum Frame
  bleibt gesetzt (K3 nicht erfüllt) oder Kontrolle (b) fällt.
- widerlegt: Kein Dirac-Operator des Bestands gibt j + ½ auf den gezählten Moden, oder die Dirac-Zählung liegt selbst im
  m_W-Fenster.

Offen gesagt, vor jeder Rechnung: K1 halte ich für wahrscheinlich (H288 und H362 zeigen die Form (j+½)² schon), K3 für
offen. Ohne K3 wäre es die sechste Umbenennung derselben Setzung (Bilanz H360 bis H364); der Test lohnt nur wegen K3 und der
Kontrolle an T.

## Seed-Liste

Betroffen: **S2**, Teil C2 (Fläche = Casimir) und die Zuordnung der Zählungen zu M und T (r67.P). Bei „trägt“ fiele die
Wahl „Betrag statt Komponente“ als eigene Setzung weg; S2 bliebe mit C1 (Gewicht 2, nur die ausgezeichneten Moden) und dem
Modenbild bestehen. Die Zahl der Einträge sinkt also auch bei „trägt“ nur, wenn zusätzlich C3 (T zählt nur j = ½) aus dem
Dirac-Operator folgt und S2 damit auf einen kleineren Eintrag schrumpft; ein ganzer Eintrag fällt nach heutigem Stand nicht.
Z1 (β_sym) bleibt gesetzt, solange S2 steht. Nichts wird an Messwerte angepasst; kein Vergleich mit φ.

## Werkzeugwahl und Grenzen

sympy/numpy (Operatoren auf Polynom-Moden wie k590 bis k592), Wolfram Language als exakte Gegenprobe (Spektren,
Kommutatoren). Qiskit kommt in Frage für Teil B, falls die Auswahl als Messung an Spin ½ ⊗ Spin j formuliert wird (kleine
Register); sonst nicht einschlägig. Das Modenbild selbst ist eine Einordnung ohne Feldgleichung auf der Sphäre (Grenze aus
H362 bis H364) und bleibt es auch hier. Register unverändert, OP1 offen.

## Status

Vorgemerkt, nicht begonnen. Start nur auf Wort des Autors (der Strang H360 bis H364 ist zum Anhalten vorgelegt).
