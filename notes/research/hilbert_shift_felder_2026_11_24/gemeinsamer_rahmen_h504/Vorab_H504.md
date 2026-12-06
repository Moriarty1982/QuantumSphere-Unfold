# Vorab-Notiz H504 · Legt eine Regel des Bestands fest, dass beide Sektoren im selben Rahmen stehen, sodass das Tensor-Dublett wegfällt?

**Stand:** 06.12.2026, vor der Rechnung festgelegt. Teilweise nicht blind: K0 Kontrolle; K1 folgt aus H502 und H503 (Erwartung notiert); zu R1 bis R5
in K2 steht eine auf dem Papier gewonnene Erwartung von Fable. Blind ist R6 in K2 und K3. Anlass: Der Autor wählte am 06.12.2026 um 10:30 MEZ die Karte
„Gemeinsamer Rahmen der Sektoren? (H504)“. Hypothese, Kriterien, Vorwissen und Urteil: Fable. Rechnung, Gegenprobe, Fundstellen und Notizen: kleines
Modell. Skript `k735_gemeinsamer_rahmen_h504.py` (Python, sympy exakt, numpy; Bausteine aus k732, k733, k734, k731, k525), Gegenprobe
`k735b_gegenprobe.wl` (Wolfram).

## Frage
H503: Ströme S und Tensor-Dublett T sind dieselbe Kopplung in zwei Lagen der Sektoren zueinander (Lage 0 oder Viertelphase). Gesetzt blieb, dass der
Rahmen, in dem die Neutrino-Setzungen gelten, der Rahmen ist, in dem die Kopplung ein Strom ist. Gibt es im Bestand eine Regel, die das festlegt, ohne
„nur Ströme“ oder die Parität unter K schon vorauszusetzen?

## Prüfstein
Die Verschiebung ist nur eine Umbeschreibung: Das T-Modell im ursprünglichen Rahmen (Kopplung T, N̂ reell, dieselben Orte) und das S-Modell mit
verschobener Neutrino-Seite sind dasselbe Modell (H503 K2). Eine Regel legt den gemeinsamen Rahmen deshalb genau dann fest, wenn sie, so wie sie im
Bestand steht, vom S-Modell erfüllt und vom T-Modell im ursprünglichen Rahmen verletzt wird. Jede Regel wird so geprüft.

## Vorwissen geprüft
- H503 (`sektor_versatz_h503`): D_χ L_S(u) D_χ† = cos χ·L_S(u) + sin χ·L_T(R(90°)u); Neutrino-Setzungen lassen im Strom-Rahmen nur χ = 0; C ist eine
  andere Darstellung. H502: lineare Ortsspiegelung bildet L_S(Δo(φ)) exakt auf L_S(Δo(−φ)) ab, (g_j ohne K)(L_Z(u)) = e_Z·L_Z(R_j u) mit e_S = −1,
  e_T = e_C = +1. H501: Abschluss, drei Geraden; Prüfgleichung mit Umlauf-Anhang P_k = √2·j_(Kante k) für S. H500: äquivarianter Raum Dimension 3,
  G_sym zweidimensional.
- H261, H263, H265 (θ₁₂-Strang): P als Summe von Kantenströmen, Zuordnung Kopie k ↔ Kante gegenüber k. H258: äquivariante Kopplung in die Ströme.
  H264: Ströme ↔ Kommutatoren, antisymmetrisch in den Kanten. H272 B2: Kantenbeträge nur als Umschreibung.
- Seed-Liste: S8 (ℂ-lineares Wörterbuch), S11 (N̂ reell), S3 (Bäume mit gemeinsamem Versatz), B4 (relatives S₃-Element der Zuordnung).
- Auf dem Papier (Fable, nicht blind): Regeln, die nur Symmetrie, Reellität der Neutrino-Seite oder den Abschluss verlangen (R1 bis R5 unten), erfüllt
  das T-Modell im ursprünglichen Rahmen voraussichtlich ebenso wie das S-Modell; sie legen nichts fest.
- Das kleine Modell wiederholt die Stichwortsuche („Kante gegenüber“, „Träger“ der Kopplung, „Kantenbetrag“, „orientierte Kante“, „gemeinsamer
  Rahmen“, „gleiche Orte“) und trägt Fundstellen mit Wortlaut in `k735_fundstellen.md` ein; beantwortet ein Fund die Frage schon, wird das vor der
  Rechnung gemeldet.
- Gesamtbild: Mischung der Leptonen (OP4). Zurückgestellte Ideen: kein Auslöser.

## Aufbau
S, T, C, Zuordnung Z01, Orte, Kantenströme j_ab = i(|a⟩⟨b| − |b⟩⟨a|), Kantenbeträge s_ab = |a⟩⟨b| + |b⟩⟨a|, Ortsprojektoren Π_a, Neutrino-Seite wie
k732/k734/k525. Kantenbild einer Kopplung: P_k = L(e_k) (Kopien-Basisvektor, auf Σ = 0 projiziert), wie H501 K2.

## Hypothesen und Kriterien
- **K0 (Kontrolle, nicht blind):** S, T, C und P_k = √2·j_(Kante k) (mit Umlauf-Anhang) für S aus H501 werden reproduziert (Reste < 10⁻¹²).
- **K1 (Erwartung notiert): Spiegelbild.** Lineare Ortsvertauschung g_c (ohne K) zusammen mit θ → −θ (Kopien u ↦ R_c u, δ → −δ): Das S-Modell geht in
  das S-Modell mit P → −P über, T- und C-Modell gehen in sich über (exakt). Die Paarung „u ↦ −R_c u mit linearem g_c“ lässt genau S zu.
- **K2: Regeln des Bestands am Prüfstein.** Für jede Regel: erfüllt S, erfüllt T (ursprünglicher Rahmen), erfüllt C; exakter Rest.
  - R1: S8, ℂ-lineares Wörterbuch (Kopplung ℂ-linear in den komplexifizierten Amplituden beziehungsweise hermitesch und reell-linear, wie im Bestand).
  - R2: S11 mit Ein-Feld-Form und Spalte (1, 0, 1)/√2 der Neutrino-Seite.
  - R3: Äquivarianz unter der Zuordnung Z01 (H258, H500).
  - R4: Abschluss als Lie-Algebra mit dem Umlauf (H501).
  - R5: Prüfgleichung in Matrixform mit Umlauf-Anhang (H501 K2).
  - **R6 (blind): Träger auf der Kante.** Zuordnung „Kopie k ↔ Kante gegenüber k“ (H261/H265) als Bedingung an den Träger gelesen: Das Kantenbild
    P_k hat, bis auf einen Zirkulanten-Anteil, nur Einträge auf der Kante gegenüber k, liegt also in span{j_ab, s_ab, Π_a − Π_b} dieser Kante.
    Gemessen wird für S, T, C der Anteil von P_k außerhalb dieses Raums (minimiert über den Zirkulanten-Anteil), exakt. Zusätzlich wird der ganze
    Raum der äquivarianten Kopplungen mit Träger auf der Kante bestimmt (Dimension, Basis) und darin die Menge, die den Abschluss R4 erfüllt.
    Der Wortlaut der Zuordnung im Bestand wird zitiert; ob er den Träger meint oder nur die Benennung, wird als Lesart ausgewiesen.
- **K3 (blind): Zerlegung von T und C.** T und C in der Basis {Kantenbetrag (ohne Zirkulant), Ortsanteil Π_k (spurfrei)} des symmetrischen Teils:
  Anteile exakt. Frage: Ist T oder C eine reine Kantenbetrag-Kopplung, eine reine Orts-Kopplung oder eine Mischung? Folge für R6.

## Urteil, vorab festgelegt
- **trägt:** Eine Regel, so wie sie im Bestand steht, wird von S erfüllt und von T im ursprünglichen Rahmen verletzt, ohne dass sie „nur Ströme“ oder
  die Parität unter K voraussetzt und ohne neue Lesart.
- **trägt teilweise:** Eine Regel trennt S von T (oder von C), aber nur mit einer benannten Lesart des Wortlauts (zum Beispiel Zuordnung als Träger),
  oder sie trennt nur eine der beiden.
- **widerlegt:** Keine Regel trennt; jede wird vom T-Modell erfüllt oder setzt die Ströme voraus.
Tritt ein Fall auf, den die Regel nicht vorsieht, wird das offen gesagt und nach dem Sinn der Frage entschieden.

Was nicht folgt: Linearität, Stärke (Z4), Zuordnung (B4) und der Abschluss (H264-Lesart) bleiben gesetzt. Das Register bleibt unverändert.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Die Wahl „nur Ströme“ (nach H503: Darstellung und relative Lage der Sektoren) hat keinen eigenen Eintrag. Der
Test kann zeigen, dass die relative Lage aus einer geführten Regel folgt. Die Zahl der Einträge ändert der Test nicht.
