# Vorab-Notiz H324 (k551): Hat der erste Stoß zunächst 50 % in beide Richtungen, und wird die Richtung erst danach festgelegt?

Stand 01.12.2026, vor der Rechnung. **Überwiegend nicht blind** (siehe unten). Anlass, Autor 01.12.2026, 13:17 MEZ: „hast du geprüft ob der
initiale stoß erstmal eine 50% wahrscheinlichkeit in beide richtungen hat und erst danach festgelegt ist?“ Antwort auf die Frage selbst: Nein,
das ist in H317, H318 und H322 nicht ausdrücklich geprüft. Bezug: OP1 (Alternativlesart ½ ln 3), Vorzeichenbits (OP4-Umfeld).
Nummern H324 und k551 gegen `main`, den Zweig `claude/project-thread-7hlamb` und die offenen PRs geprüft (frei; k546 bis k549 liegen beim
Thread zu den β_sym-Grenzfällen).

## Frage
Ist eine Entscheidung zwischen +Stoß und −Stoß mit je 50 % im Bestand ein zulässiger Anfang (spontane Wahl der Zeitrichtung)? Was im Bestand
legt die Richtung danach fest (HC als Messung, das linkshändige G, eine Instabilität)? Und folgt daraus etwas, das bisher gesetzt ist
(Vorzeichenbit SÂ, Hand von G, s = 0, Materie gegen Antimaterie), oder ist es ein neuer Name für „der Drehsinn ist gesetzt“?

## Vorwissen geprüft
- **k253 (README Hilbert-Shift-Felder, Punkte 1 und 2):** HS(0) ist die Familie a = b von ψ = a·e^{iωt} + b·e^{−iωt}, zeitumkehrinvariant; die
  Zeitumkehr vertauscht a und b; Ladung Q = ω(a² − b²). Ein ungerader Stoß erzeugt a ≠ b. „Der Drehsinn bleibt gesetzt.“ Offen notiert:
  den Übergang HS(0) → HS(1) dynamisch machen (Schwelle am Drei-Mulden-Modell k248). Eine Wahrscheinlichkeit für den Drehsinn steht dort nicht.
- **H311 (k535):** HC-Projektor ½(1 + j) teilt ½ : ½. **H312 (k536):** R ist die stehende Welle (Gegenwelle 1 : 1), M hat die Gegenwelle
  (1 − β)/(1 + β) = 0,2908 (Energieanteil 7,80 %), P ist die reine laufende Welle; der HC läuft in beide Richtungen; einseitig ist nur der
  Sprungkanal n₊, mit exponentiellem Gesetz (keine lineare Ablesung). Damit ist „Entscheidung ⇒ s = 0 mit Verhältnis = Tiefe“ schon
  verneint; das wird hier nicht neu gerechnet, nur zitiert.
- **H317 (k541) A1:** Zeitumkehr Θ schickt u nach −u und lässt u² fest. **H322 (k550):** C (z ↦ z̄, w ↦ w̄) ist ein Automorphismus von 𝕊 mit
  C·G·C = −G und C·S(t)·C = S(−t).
- **H268:** Die Konjugation (δ_e, s) ↦ (−δ_e, −s) erhält die Mischungswinkel exakt; das Vorzeichenbit ist die relative Orientierung
  Brannen-Phase ↔ Kopien-Ströme, nicht das Vorzeichen von δ_CP. **H265:** N̂-Restwahl ≡ s_b mit δ_CP-Spiegel. Erwartung daraus: SÂ ist unter
  der Zeitumkehr gerade und kann vom Stoß nicht festgelegt werden (nicht blind).
- **H292, H294:** Kern und Richtungsphase sind scharf; das Spektrum der geladenen Leptonen ist keine Mischung. Das betrifft Mischungen
  verschiedener Phasen innerhalb eines Zweigs, nicht die Wahl zwischen einem Zweig und seinem Spiegelbild.
- **H232, H226:** spontaner Bruch des Sektortauschs für φ widerlegt; anderes Objekt.
- Suche nach „spontan“, „Antimaterie“, „50“, „Drehsinn“ unter `notes/research/` und `wiki/`: kein Vorbefund zur Wahrscheinlichkeit des Drehsinns.
- Zurückgestellte Ideen I1 bis I6: kein Auslöser trifft zu.

## Fassung der Idee
Ellipse ψ = a·e^{iωt} + b·e^{−iωt}, Achsenverhältnis ε = (a − b)/(a + b) ∈ (−1, 1). Zeitumkehr Θ: a ↔ b, ε ↦ −ε. Ein tangentialer Stoß der
Stärke ε₀ bei festem a + b führt HS(0) (ε = 0) nach ε = ±ε₀. In der Sprache von H312 ist ε die Geschwindigkeit β (Gegenwelle
b/a = (1 − ε)/(1 + ε)). Drei Fassungen von „50 % in beide Richtungen“:
- (F1) Überlagerung der Felder ψ₊ + e^{iχ}ψ₋ (die Gleichung ist linear);
- (F2) Gemisch: jede Richtung mit Wahrscheinlichkeit ½, jede Verwirklichung hat einen festen Drehsinn;
- (F3) Entscheidung durch den HC längs der Laufrichtung auf dem Dublett der zwei Drehsinne (Gewichte a² : b²), scharf oder mit Stärke m.

## Rechnung (k551 Python, k551b Wolfram exakt, Qiskit für F3)
- **Teil A (exakt, nicht blind).** A1: F1 symbolisch: Achsenverhältnis von ψ₊ + e^{iχ}ψ₋. A2: Q, Energie und ε² unter Θ; Energie E(ε) bei festem
  a + b; für eine Gleichung ψ̈ = −V′(|ψ|²)ψ mit beliebigem V hängt die Energie bei festem Umkehrpunkt nur von der Tangentialgeschwindigkeit im
  Quadrat ab (Krümmung bei ε = 0).
- **Teil B (Entscheidung durch den HC).** Kraus-Operatoren K± = √((1 ± m·σ_z)/2) auf dem Dublett. B1: Gewichte für HS(0) für m ∈ {0,1; …; 1};
  Zustände nach dem Ausgang, ihr ε, Θ-Bild. B2: welches m gibt ε = ½ und ε = β_sym (Zählpostulat) bzw. tanh(½ ln 3)…; steht dieses m im
  Bestand? B3: wiederholter schwacher HC (m = 0,1; 20 000 Verläufe je Startwert, Start ε ∈ {0; ½; β_sym}): Anteil der Verläufe, die bei +1
  enden, gegen das Born-Gewicht a²/(a² + b²). B4 (Qiskit): die Schaltung „Drehung, HC mit Stärke m über ein Hilfs-Qubit“ für HS(0), exakte
  Gewichte aus dem Zustandsvektor.
- **Teil C (legt G die Richtung fest? 𝕊, Objekte wie k550).** Abbildungen: C (Zeitumkehr, Automorphismus), K (volle Konjugation x ↦ x̄,
  Antiautomorphismus; tauscht L und R), J-Konjugation, ψ (Phase der Richtungen), X_T. Für jedes Wort aus C, K, ψ bis Länge 3: Bild von
  G = −½L(e₈) − R(e₈), von L(e₈), J, g = ½ + J und von D_θ; geprüft wird, ob G auf ±G geht. Frage: Ist die Feldregel ψ′ = Gψ unter Θ mit
  x₈ ↦ −x₈ symmetrisch (dann bevorzugt G keine Stoßrichtung), und welche Abbildung bricht G (Hand)?
- **Teil D (Zweige, Registerzeilen).** Modell k525 (alle Zahlenzeilen des Registers) im Zweig und im Θ-Spiegel: β ↦ −β, δ ↦ −δ in allen
  Brannen-Phasen, P ↦ P̄ in der Mischung. Je Zeile die relative Abweichung; dazu das Vorzeichen von δ_CP in beiden Zweigen und mit
  umgeklapptem SÂ (s = −1): Ist SÂ unter Θ gerade?
- **Teil E (Sichtung, keine Rechnung).** Tabelle der gesetzten Zweier-Wahlen des Bestands (Drehsinn u = ±i, Vorzeichen von δ_CP, SÂ bzw. Lage,
  Hand von G, Zweigvorzeichen H245, Seite der Wand/Frame-Tausch J, s_b): Θ-ungerade oder gerade, und ob die Feldgleichung sie an den Stoß bindet.

## Entscheidungskriterien (fest)
- **K1 (zulässig):** Für HS(0) sind die Gewichte der zwei Ausgänge für jedes m gleich ½ (Rest ≤ 10⁻¹²), die Zustände nach den Ausgängen sind
  Θ-Bilder voneinander, und alle Betragszeilen des Registers stimmen in beiden Zweigen überein (relative Abweichung ≤ 10⁻⁹; Zeilen mit
  numerischer Nullstellensuche ≤ 10⁻⁷). Weicht eine Zeile ab, ist die Richtung von innen messbar und die 50:50-Fassung nicht symmetrisch.
- **K2 (festgelegt wodurch):** Erfüllt, wenn der Bestand eine Richtung auszeichnet: G oder D_θ ist unter Θ (mit x₈ ↦ −x₈) **nicht** kovariant
  (ausdrücklicher Bruch, dann wären es nicht 50 %), oder HS(0) ist instabil (Energie bei ε = 0 nicht minimal). Nicht erfüllt, wenn beides
  nicht gilt: Dann legt nur die Entscheidung selbst die Richtung fest, als Anfangsbedingung.
- **K3 (Neues):** Erfüllt, wenn mindestens eine bisher gesetzte Wahl (SÂ/Lage, Hand von G, s = 0, Zweigvorzeichen) Θ-ungerade ist **und** durch
  die Feldgleichung an das Vorzeichen des Stoßes gebunden wird, sodass die Zahl der gesetzten Stücke sinkt, oder wenn eine Zahl folgt.
- **Urteil:** *trägt*, wenn K1 und K3 erfüllt sind. *Trägt teilweise*, wenn K1 erfüllt ist und K3 nicht: Dann ist die 50:50-Entscheidung
  zulässig und widerspruchsfrei, aber „Drehsinn gesetzt“ heißt nur neu „Ausgang der Entscheidung“. *Widerlegt*, wenn K1 scheitert.

## Was nicht blind ist
Teil A, B1 und B3 stehen analytisch fest (lineare Gleichung, Born-Regel, Martingal). C·G·C = −G ist aus k550 bekannt, die Geradheit von SÂ aus
H268. **Blind** sind: die vollständige Liste in Teil C (insbesondere das Bild von G unter K und den gemischten Wörtern), die Zeilen von k525 im
Spiegelzweig (Teil D), die Zahlen in B2. **Erwartung des Prüfers: trägt teilweise** (K1 ja, K2 nein, K3 nein).

## Folge, vorab festgelegt
Register unverändert, OP1 offen, keine neue Vorhersage und keine Companion-Runde aus diesem Test. Bei „trägt“ wird die gebundene Wahl benannt
und ein Folgetest vorgeschlagen. Bei „trägt teilweise“ kommt eine Zeile in die Bilanz der Setzungen (Drehsinn: gesetzt → Ausgang einer
Entscheidung), und der Strang bleibt angehalten. Ergebnis-Notiz mit Bilanz nach der Regel in `AGENTS.md`.
