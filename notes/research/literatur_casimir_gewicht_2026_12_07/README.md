# Literatur: Warum zählt niemand mit dem Betrag √(j(j+1))? (Vorwissen-Prüfung, 07.12.2026)

Auftrag des Autors (07.12.2026): „suche mal nach Gründen, wieso noch niemand so ein Verhältnis benutzt haben sollte“.
Art: Erkundung, nur Literatur und Einordnung, keine Rechnung, keine H-Nummer. Seed-Liste unverändert (6 Zahlen, 1 Bit, 8 Setzungen).
Betroffener Eintrag: S2 (Zählregel) und Z1 (β_sym).

## 1. Die Voraussetzung der Frage stimmt nicht ganz

Die Zählregel S2 (Gewicht 2 je Spin, Casimir-Fläche √(j(j+1)), alle Spins) ist **genau** die U(1)-Zählung von
Domagala–Lewandowski und Meissner (2004) für Horizonte in der Schleifen-Quantengravitation (LQG):

1 = Σ_j 2 · exp(−2π γ √(j(j+1))),  γ_M = 0,2375329…

Die 2 steht dort für die beiden Endzustände m = ±j je Durchstoßpunkt. Die ältere Zählung von Ashtekar–Baez–Corichi–Krasnov
(ABCK, 1998/2000) nimmt nur j = ½ und gibt γ = ln 2/(π√3) = 0,1273840. Das Verhältnis ist 0,2375330/0,1273840 = 1,8646998 = γ_L.
Das ist im Repo seit v4.8.0-r03 bekannt (Wiki Forschungsstand, „Kritisch ist γ_M“; `notes/research/v4_10_0_r63_r64/llm/Ergebnis_H47_Zaehlregel_beta_sym.md`).

Den Betrag als Gewicht benutzt also eine ganze Forschungsrichtung. **Neu im Modell ist nur das Verhältnis der beiden γ und seine
Lesart als Frame-Faktor.**

## 2. Gründe, warum in der Literatur niemand dieses Verhältnis bildet

1. **γ ist dort eine einzige Konstante.** In der LQG wird γ (Barbero–Immirzi) so gewählt, dass die Zählung S = A/4 ergibt. Zwei
   Zählungen liefern zwei Kalibrierungen derselben Konstanten; höchstens eine kann stimmen. Ein Verhältnis zweier solcher Werte
   hat dort keine Bedeutung.
2. **ABCK gilt als Zählfehler.** Meissner schreibt, die ABCK-Zählung enthalte „a spurious constraint on admissible sequences“ und
   unterschätze die Zahl der Zustände. γ_L ist in der Sprache der Literatur also das Verhältnis „richtige Zählung / zu kleine
   Zählung“, kein physikalischer Faktor.
3. **Die Zählung selbst ist nicht eindeutig.** Der Wert hängt an Konventionen:
   - U(1)- gegen SU(2)-Randtheorie (Engle–Noui–Perez 2010, Agulló u. a.): γ ≈ 0,274;
   - alle m statt nur m = ±j (Ghosh–Mitra, Gewicht 2j + 1): ebenfalls γ ≈ 0,274;
   - unterscheidbare gegen ununterscheidbare Durchstoßpunkte (Alekseev–Polychronakos–Smedbäck 2000: Bose-Kondensation bei j = 1);
   - Ordnung des Flächenoperators √(j(j+1)) gegen j + ½ (s. Punkt 5).
   Alekseev–Polychronakos–Smedbäck sagen dazu ausdrücklich: „Since the Immirzi parameter is not fixed by the quantum theory, the
   different values of β₀ are of somewhat secondary importance.“ Mit γ = 0,274 wäre γ_L = 2,1515 statt 1,8647 (schon im Wiki).
   Die neuere Übersichtsliteratur (Barbero–Pranzetti 2022, im Repo zitiert) bevorzugt SU(2); die U(1)-Zählung gilt als leichte Überzählung.
4. **Gewicht 2 ist nicht basisunabhängig.** Eine Zustandssumme über eine Darstellung gibt die Spur, also die Entartung 2j + 1
   (Charakter). Nur m = ±j zu zählen braucht eine ausgezeichnete Achse. In der LQG liefert sie die Horizont-Normale (Reduktion
   SU(2) → U(1)); ohne solche Randbedingung ist die Auswahl nicht invariant. Das ist der Kern des Einwands von Ghosh–Mitra und
   ENP. (Im Modell: C1 in S2, H474/H475/H481/H482.)
5. **Halbklassisch ist j + ½ der natürliche Betrag.** Langer-Korrektur l(l+1) → (l+½)² (WKB, Maslov-Index; Hainz–Grabert 1999),
   Ponzano–Regge (Kantenlängen j + ½ in der Asymptotik der 6j-Symbole), Duflo-/Harish-Chandra-Quantisierung
   (Casimir + ¼ = (j+½)², Alekseev–Polychronakos–Smedbäck). √(j(j+1)) ist danach nur führende Ordnung. Gegenposition: Corichi
   (2004) hält das äquidistante Spektrum j + ½ in der LQG für nicht wohldefiniert (Fläche bei j = 0), √(j(j+1)) für robust.
   (Im Modell: H288/H360/H471, Casimir gegen glatt.)
6. **Statistische Gewichte kommen aus Energien.** In Zustandssummen steht exp(−βE). Für Drehungen ist E ∝ j(j+1) (starrer Rotor)
   oder linear in m (Zeeman). Der Betrag √(j(j+1)) wird nur dann Exponent, wenn die Fläche selbst die Rolle der Energie spielt
   (Flächen-Ensemble, Krasnov; Hagedorn-Bild bei APS). Außerhalb der Quantengravitation gibt es dafür keinen Anlass.
7. **Nicht additiv beim Koppeln.** |J₁ + J₂| ≠ |J₁| + |J₂|. In der LQG stört das nicht, weil die Fläche über Durchstoßpunkte
   addiert wird (je Punkt ein Spin); für ein zusammengesetztes System ist der Betrag keine additive Größe.
8. **Keine Konvergenz- oder Renormierungsprobleme.** Σ 2 e^{−x√(j(j+1))} konvergiert für jedes x > 0; Σ = 1 legt x fest
   (Hagedorn-artig). Gegen die Regel spricht hier nichts Technisches. Ein Bezug zur Spin-Statistik besteht nur über die Frage der
   Unterscheidbarkeit der Durchstoßpunkte (Punkt 3).
9. **Die Debatte wurde später umgangen.** Frodden–Geiller–Noui–Perez (2012) setzen γ = ±i (selbstduale Variablen) und erhalten
   S = A/4 ohne Kalibrierung; damit verliert die genaue Zählung von √(j(j+1)) für den führenden Term an Gewicht.

## 3. Gegenbeispiele, wo der Betrag oder j + ½ doch als Gewicht steht

- **LQG-Horizonte:** ABCK, Domagala–Lewandowski, Meissner (√(j(j+1)), Gewicht 2); Ghosh–Mitra (√(j(j+1)), Gewicht 2j + 1); ENP (SU(2)).
- **Dreyer (2003):** Quasinormal-Moden geben ln 3; mit Gewicht 2 und linearem Spektrum folgt γ = ln 3/π, kleinster Schritt
  Fläche 4 ln 3 (Repo: Wiki Forschungsstand, Abschnitt Dreyer/Corichi/Polychronakos). Bezug zu ½ ln 3 (OP1) ist schon notiert.
- **Alekseev–Polychronakos–Smedbäck:** j + ½ mit Entartung, Hagedorn-Temperatur.
- **Vektormodell der Atomphysik:** √(j(j+1)) als Länge des Drehimpulses (Landé-Faktor), aber nie als Zählgewicht.

## 4. Einordnung für das Modell (ohne Rechnung)

- S2 ist keine neue Regel, sondern die DL/Meissner-Zählung. Der eigentliche Schritt des Modells ist, **beide** Zählungen als
  gültig in verschiedenen Frames zu lesen (DL → M, ABCK → T). Genau das schließt die Literatur aus, weil sie ein γ für alle
  Beobachter hat (auch Rovelli–Speziale: geboostete Beobachter sehen dasselbe Flächenspektrum; im Repo H121, OP1).
- Ehrliche Schwachstellen: (a) γ_L steht auf der U(1)-Zählung; mit SU(2)/Ghosh–Mitra wäre er 2,1515. (b) Die ABCK-Seite gilt
  in der Literatur als Zählfehler. (c) Casimir gegen j + ½ ist eine Ordnungsfrage, die die Literatur nicht entscheidet.
- Was das Modell der Literatur voraushat: eine eigene Begründung für m = ±j (C1, Gewicht 2 aus dem 2-dimensionalen Kern, H474)
  statt der Horizont-Randbedingung. Die Auswahl „nur die Kern-Moden“ bleibt gesetzt (H475).
- Seed-Liste: **Zahl gleich.** Kein Eintrag fällt, keiner kommt dazu.

## Quellen

- Ashtekar, Baez, Corichi, Krasnov, Quantum geometry and black hole entropy, PRL 80 (1998) 904, gr-qc/9710007.
- Domagala, Lewandowski, Black hole entropy from quantum geometry, CQG 21 (2004) 5233, [gr-qc/0407051](https://arxiv.org/abs/gr-qc/0407051).
- Meissner, Black hole entropy in loop quantum gravity, CQG 21 (2004) 5245, [gr-qc/0407052](https://arxiv.org/abs/gr-qc/0407052).
- Ghosh, Mitra, Counting of black hole microstates, [gr-qc/0603029](https://arxiv.org/abs/gr-qc/0603029); An improved estimate …, [gr-qc/0411035](https://arxiv.org/abs/gr-qc/0411035).
- Engle, Noui, Perez, Black hole entropy and SU(2) Chern–Simons theory, PRL 105 (2010), [0905.3168](https://arxiv.org/abs/0905.3168).
- Agulló, Barbero, Borja, Díaz-Polo, Villaseñor, The combinatorics of the SU(2) black hole entropy in LQG, [0906.4529](https://arxiv.org/abs/0906.4529).
- Frodden, Geiller, Noui, Perez, Black hole entropy from complex Ashtekar variables, [1212.4060](https://arxiv.org/abs/1212.4060).
- Alekseev, Polychronakos, Smedbäck, On area and entropy of a black hole, PLB 574 (2003) 296, [hep-th/0004036](https://arxiv.org/abs/hep-th/0004036).
- Corichi, Comments on area spectra in loop quantum gravity, [gr-qc/0402064](https://arxiv.org/abs/gr-qc/0402064).
- Dreyer, Quasinormal modes, the area spectrum, and black hole entropy, PRL 90 (2003) 081301, gr-qc/0211076.
- Hainz, Grabert, Centrifugal terms in the WKB approximation …, [quant-ph/9904103](https://arxiv.org/abs/quant-ph/9904103).
- Ponzano, Regge (1968); Roberts, Classical 6j-symbols and the tetrahedron, [math-ph/9812013](https://arxiv.org/abs/math-ph/9812013).
- Rovelli, Speziale, gr-qc/0205108 (Lorentz-Kontraktion des Flächenoperators).
- Wikipedia: [Immirzi parameter](https://en.wikipedia.org/wiki/Immirzi_parameter).
